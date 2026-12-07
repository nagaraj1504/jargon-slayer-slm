import json
import torch
from datasets import Dataset
from transformers import AutoModelForCausalLM, AutoTokenizer, TrainingArguments
from peft import LoraConfig, get_peft_model
from trl import SFTTrainer

# 1. Load Data
print("Loading data...")
train_rows = [json.loads(l) for l in open("data/train.jsonl")]
test_rows  = [json.loads(l) for l in open("data/test.jsonl")]

# 2. Format into Prompts
def format_prompt(r):
    # We teach the model the exact format we want
    system_prompt = "You are a helpful assistant. Extract the data into JSON with keys: item, quantity, unit, color, intent. If a field is missing, use null."
    user_prompt = f"Message: {r['text']}"
    assistant_prompt = json.dumps(r['label'])
    
    # Qwen2.5 uses the ChatML format
    text = f"<|im_start|>system\n{system_prompt}<|im_end|>\n<|im_start|>user\n{user_prompt}<|im_end|>\n<|im_start|>assistant\n{assistant_prompt}<|im_end|>"
    return {"text": text}

train_dataset = Dataset.from_list([format_prompt(r) for r in train_rows])

# 3. Load Base Model & Tokenizer
model_id = "Qwen/Qwen2.5-1.5B-Instruct"
print(f"Loading {model_id}...")
tokenizer = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForCausalLM.from_pretrained(
    model_id, 
    torch_dtype=torch.bfloat16,
    device_map="auto"
)

# 4. Configure LoRA
lora_config = LoraConfig(
    r=16,
    lora_alpha=32,
    target_modules=["q_proj", "v_proj"], # Only train attention projections
    lora_dropout=0.05,
    bias="none",
    task_type="CAUSAL_LM"
)
model = get_peft_model(model, lora_config)
model.print_trainable_parameters() # Shows how few parameters we are training

# 5. Training Arguments
training_args = TrainingArguments(
    output_dir="./jargon-lora",
    per_device_train_batch_size=4,
    gradient_accumulation_steps=2,
    learning_rate=2e-4,
    num_train_epochs=3,
    logging_steps=10,
    save_strategy="epoch",
    bf16=True, # Use bfloat16 for T4
    report_to="none"
)

# 6. Train
trainer = SFTTrainer(
    model=model,
    processing_class=tokenizer,
    train_dataset=train_dataset,
    dataset_text_field="text",
    max_seq_length=256,
    args=training_args,
)

print("Starting training...")
trainer.train()

# 7. Save Adapter
print("Saving LoRA adapter...")
trainer.save_model("./jargon-lora")