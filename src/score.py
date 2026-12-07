import json

KEYS = ["item", "quantity", "unit", "color", "intent"]

def parse_json_safe(s):
    try:
        return json.loads(s)
    except Exception:
        return None  # Invalid JSON = 0 score

def exact_match(pred_str, gold):
    pred = parse_json_safe(pred_str)
    if pred is None:
        return False
        
    # Rule: must have exactly all keys
    if not isinstance(pred, dict) or set(pred.keys()) != set(KEYS):
        return False
        
    # Rule: quantity must be an INT (not string "500")
    if not isinstance(pred["quantity"], int) or isinstance(pred["quantity"], bool):
        return False
        
    # Rule: exact dict match (ignores JSON spacing/key order since it's parsed)
    return pred == gold

def score(preds, golds):
    correct = sum(exact_match(p, g) for p, g in zip(preds, golds))
    return (100.0 * correct / len(golds)) if golds else 0.0

if __name__ == "__main__":
    # --- UNIT TESTS ---
    g = {"item":"poly cotton","quantity":500,"unit":"m","color":"blue","intent":"price_check"}
    
    # Valid match
    assert exact_match('{"item":"poly cotton","quantity":500,"unit":"m","color":"blue","intent":"price_check"}', g)
    
    # Key order and spacing should NOT matter
    assert exact_match('{"intent":"price_check", "color":"blue", "unit":"m", "quantity":500, "item":"poly cotton"}', g)
    
    # Type mismatch (string instead of int)
    assert not exact_match('{"item":"poly cotton","quantity":"500","unit":"m","color":"blue","intent":"price_check"}', g)
    
    # Missing key
    assert not exact_match('{"item":"poly cotton","quantity":500,"unit":"m","color":"blue"}', g)
    
    # Invalid JSON
    assert not exact_match('not json', g)
    
    print("All scorer tests passed.")