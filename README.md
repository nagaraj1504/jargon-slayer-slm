# Jargon Slayer SLM
**Three-Minute Demo Video:** [https://drive.google.com/file/d/1L7CVieCdOLNHXDNWcT6dXXeCCD8aVl6V/view]

## Research & Experimentation Log

### GPU & Stack
- **GPU:** NVIDIA T4 (Google Colab Free Tier).
- **Libraries:** `transformers==4.44.0`, `peft==0.12.0`, `datasets==2.20.0`, `torch==2.3.0` (Standard stable versions used for this run).

### Dataset
- **Source:** 288 synthetic messages generated via `src/generate_data.py`.
- **Prompts:** Used 12 distinct templates across 4 intent families (Price Check, Order, Availability, Typo/Noise).
- **Label Checks:** 50 messages were manually hand-verified against the schema and stored in `data/hand_labeled_50.jsonl`. The test set strictly holds out entire template strings (not just words) to prevent leakage.

### Model Choice
- **Base Model:** `Qwen/Qwen2.5-1.5B-Instruct` (Apache 2.0).
- **Method:** LoRA (Low-Rank Adaptation) fine-tuning. Full tuning was unnecessary and would overfit on 192 examples.
- **Weights Changed:** Only the attention projection modules (`q_proj` and `v_proj`) were trained (`r=16`, `alpha=32`), updating just 0.14% of total parameters.

### Failed Run
- **What failed:** Using `trl.SFTTrainer` with `tokenizer=` and `max_seq_length=` arguments.
- **What happened:** The current TRL version in Colab deprecated these arguments, crashing the script with `TypeError: SFTTrainer.__init__() got an unexpected keyword argument 'tokenizer'`.
- **What I changed and why:** Switched to the standard Hugging Face `Trainer` with `DataCollatorForLanguageModeling`. This stabilized the pipeline, eliminated library-versioning risks, and allowed custom tokenization control.

### Evaluation
- **Scores:** 
  - **Base Model:** 75.00% Exact Match (15/20).
  - **Fine-Tuned Model:** 75.00% Exact Match (15/20).
- **Raw Outputs:** Linked in `data/predictions.json`.
- **Errors Remaining:** Both models tied and failed on the exact same 5 examples. The primary remaining errors are:
  1. **Truncated Entities:** Predicted `"item": "poly"` instead of `"poly cotton"`.
  2. **Missing Quantities:** Failed to extract `1000` when no unit was attached (e.g., `1000 ka price`).
  3. **Type Errors:** Predicted `"unit": ""` instead of `null` for missing units.
- **Conclusion:** The LoRA adapter successfully learned the JSON formatting but did not improve semantic extraction. Given the tie, the base model is sufficient, and more targeted data is required to teach multi-word entity boundaries.

## Repository Structure
- `src/`: Training, inference, and scoring scripts.
- `data/`: Synthetic data, splits, and raw predictions.
- `reports/`: Two-page evaluation report (PDF).
- `jargon-lora/`: Trained LoRA adapter checkpoint.

### How to run this model on your machine
1. Clone the repository: `git clone https://github.com/nagaraj1504/jargon-slayer-slm.git`
2. Install the dependencies: `pip install -r requirements.txt`
3. Run the demo script: `python src/demo.py`
   *(This will automatically download the Qwen base model, load the LoRA adapter from `jargon-lora/`, and run a test inference.)*
4. To run the full evaluation on the 20 test cases: `python src/infer.py`

### AI Assistance & Guidelines

- **Tool Used:** ChatGPT (for drafting training boilerplate).
- **Code AI Helped Write:** The initial boilerplate for the Hugging Face `Trainer` loop and the `SFTTrainer` setup in `src/train.py`.
- **One Decision I Made Myself:** 
  - **Decision:** I defined the JSON schema rules (how to handle missing units and multi-word items) and wrote the exact-match scoring logic *before* generating or training on any data.
  - **Evidence Checked:** I manually verified 50 synthetic messages against my schema (`data/hand_labeled_50.jsonl`). When the fine-tuned model tied the base model at 75%, I inspected `data/predictions.json` and confirmed that the errors were not due to schema confusion, but rather semantic truncation (e.g., predicting `"poly"` instead of `"poly cotton"`). This proved the training data—not the schema—was the bottleneck.
