# Jargon Slayer SLM

Small language model that turns noisy Hinglish WhatsApp messages into JSON records.

## Research & Experimentation Log

### GPU & stack
- Hardware: Colab T4 (free tier)
- Libraries: transformers X.X, peft X.X, trl X.X (fill in)

### Dataset
- 200 synthetic messages via `src/generate_data.py` (4 template families)
- 50 hand-labeled; 20 reserved as unseen test before training
- Split: by template ID to prevent phrasing leakage (see `src/split.py`)

### Model choice
- Base: Qwen/Qwen2.5-1.5B-Instruct (license: Apache-2.0)
- Method: LoRA (r=16, alpha=32, q_proj/v_proj), 3 epochs, lr=2e-4
- Weights changed: attention q/v projections only

### Failed run
- (Fill in: what setting failed, sample output, what you changed)

### Evaluation
- Exact match, n=20 unseen test messages
- Base: 75% | Fine-tuned: 75%
- Raw predictions: `data/predictions.json`
- Remaining errors: (fill in)

## Repo layout
...

## Setup
pip install -r requirements.txt
python src/generate_data.py
python src/split.py
python src/score.py          # runs unit tests
# training runs on Colab, see src/train.py
