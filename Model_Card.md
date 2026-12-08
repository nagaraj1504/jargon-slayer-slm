# Model Card: Jargon Slayer SLM (LoRA Adapter)

## Model Details
- **Base Model:** Qwen/Qwen2.5-1.5B-Instruct (Apache 2.0 License)
- **Adapter Type:** LoRA (Low-Rank Adaptation)
- **Trainable Parameters:** 2.1M (0.14% of total weights)
- **Hardware:** Google Colab Free Tier (NVIDIA T4)
- **Repository:** [Link to your GitHub repo]

## Intended Use
- **Primary Use:** Extracting structured JSON records from noisy, code-mixed (Hinglish) text messages for inventory/order management.
- **Out-of-Scope:** Do not use this model for medical, legal, or safety-critical extraction. It is trained specifically on textile distributor jargon.

## Training Data
- 180 synthetic Hinglish messages.
- 4 Intent families (Price Check, Order, Availability, Typos).
- 50 messages manually hand-verified against the schema.

## Evaluation
- **Metric:** Exact Match (Strict JSON schema adherence).
- **Test Set:** 20 unseen messages (held out by template).
- **Base Model Score:** 75.00%
- **Fine-Tuned Score:** 75.00%

## Limitations & Biases
- **Multi-word Entities:** The model struggles to extract multi-word items (e.g., it extracts "poly" instead of "poly cotton").
- **Null vs. Empty String:** Occasionally outputs `""` instead of `null` for missing fields.
- **Synthetic Bias:** Because the training data was synthetic, the model may struggle with extreme real-world typos or highly colloquial slang not present in the templates.

## How to Load
```python
from peft import PeftModel
from transformers import AutoModelForCausalLM

base = AutoModelForCausalLM.from_pretrained("Qwen/Qwen2.5-1.5B-Instruct")
model = PeftModel.from_pretrained(base, "path/to/jargon-lora")
