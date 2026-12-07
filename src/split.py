import json
import random
import os

random.seed(7)

rows = [json.loads(l) for l in open("data/raw_200.jsonl")]

# The 4 templates we hold out for testing
test_templates = {
    "{item} {color} {q}{u} ka price kya hai bhai",
    "mujhe {q}{u} {item} {color} chahiye kal tak",
    "bhai {item} {color} available hai {q}{u}?",
    "bhai {q}{u} {item_typo} {color} chahye rate kya"
}

test_pool = []
train_pool = []

for r in rows:
    if r["template"] in test_templates:
        test_pool.append(r)
    else:
        train_pool.append(r)

# 1. Take EXACTLY 20 for test
test_rows = test_pool[:20]

# 2. Take EXACTLY 200 for train
train_rows = train_pool[:200]

os.makedirs("data", exist_ok=True)

with open("data/train.jsonl", "w") as f:
    for r in train_rows:
        f.write(json.dumps(r) + "\n")

with open("data/test.jsonl", "w") as f:
    for r in test_rows:
        f.write(json.dumps(r) + "\n")

print(f"Total raw generated: {len(rows)}")
print(f"Train size: {len(train_rows)}")
print(f"Test size: {len(test_rows)}")

# Sanity check
train_templates = {r["template"] for r in train_rows}
assert not (train_templates & test_templates), "LEAKAGE DETECTED!"
print("Leakage check passed.")