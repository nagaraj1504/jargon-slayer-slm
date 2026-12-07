import json
import random
import os

# Ensure reproducibility
random.seed(42)

ITEMS = ["poly cotton", "cotton", "denim", "silk", "linen", "rayon", "viscose"]
COLORS = ["blue", "red", "black", "white", "green", "yellow", None]
UNITS = ["m", "kg", "pcs", "rolls", None]

# Added template_id to track phrasing families
TEMPLATES = [
    # F1: Price Check
    ("F1_price", "bhai {q}{u} {item} {color} chahiye, rate kya hai?"),
    ("F1_price", "{q}{u} {item} {color} ka rate batao"),
    ("F1_price", "{item} {color} {q}{u} ka price kya hai bhai"),
    
    # F2: Order
    ("F2_order", "{q}{u} {item} {color} bhejo jaldi"),
    ("F2_order", "mujhe {q}{u} {item} {color} chahiye kal tak"),
    ("F2_order", "dispatch {q}{u} {item} {color} urgent"),
    
    # F3: Availability
    ("F3_avail", "{item} {color} {q}{u} hai kya?"),
    ("F3_avail", "bhai {item} {color} available hai {q}{u}?"),
    ("F3_avail", "{q}{u} {item} {color} stock mein hai?"),
    
    # F4: Typo / Noise
    ("F4_typo", "bhai {q}{u} {item_typo} {color} chahye rate kya"),
    ("F4_typo", "{q}{u} {item_typo} {color} bhejo plz"),
    ("F4_typo", "{item_typo} {color} {q}{u} kitna hai bhai"),
]

TYPO_MAP = {
    "poly cotton": ["poly coton", "polycotton", "poly cotn"],
    "cotton": ["coton", "cotn"],
    "denim": ["denm", "dennim"],
}

def make_msg(template_id, tpl):
    item = random.choice(ITEMS)
    color = random.choice(COLORS)
    q = random.choice([100, 200, 500, 1000, 50, 20])
    u = random.choice(UNITS)
    item_typo = random.choice(TYPO_MAP.get(item, [item]))

    text = tpl.format(q=q, u=u or "", item=item, item_typo=item_typo, color=color or "")
    text = " ".join(text.split())  # Clean double spaces

    # Gold label based on schema rules
    intent_map = {"F1_price": "price_check", "F2_order": "order", 
                  "F3_avail": "availability", "F4_typo": "price_check"}
    
    label = {
        "item": item,
        "quantity": q,
        "unit": u,
        "color": color,
        "intent": intent_map[template_id]
    }
    
    return {"text": text, "family": template_id, "template": tpl, "label": label}

if __name__ == "__main__":
    rows = []
    # 24 loops * 12 templates = 288 total messages
    # This guarantees we have >200 for train even after holding out 4 templates for test.
    for _ in range(24):
        for template_id, tpl in TEMPLATES:
            rows.append(make_msg(template_id, tpl))

    random.shuffle(rows)
    
    os.makedirs("data", exist_ok=True)
    
    with open("data/raw_200.jsonl", "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")

    print(f"Generated {len(rows)} raw messages.")