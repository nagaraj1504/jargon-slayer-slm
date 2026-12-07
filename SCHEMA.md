# Jargon Slayer SLM — Schema & Labeling Rules

## Target JSON
{
  "item": string | null,
  "quantity": integer | null,
  "unit": string | null,
  "color": string | null,
  "intent": "order" | "price_check" | "availability" | "other"
}

## Rules

1. Units: Extract the number into `quantity` (integer) and the unit into `unit`.
   - "500m" -> quantity: 500, unit: "m"
   - "2 kg"  -> quantity: 2,   unit: "kg"
   - "500" (no unit) -> quantity: 500, unit: null

2. Missing fields: Use `null`, never omit the key. Every record has all 5 keys.

3. Item normalization: lowercase, trim. "Poly Cotton" -> "poly cotton"

4. Color: lowercase, null if unspecified.

5. Intent enum:
   - "order"        -> wants to buy/dispatch ("chahiye", "bhejo", "dispatch")
   - "price_check"  -> asking rate/price ("rate kya hai", "kitna")
   - "availability" -> asking if in stock ("hai kya", "available")
   - "other"        -> anything else

6. If a message has BOTH price and order cues ("rate kya hai, 500 chahiye"),
   intent = "price_check" (the question dominates).

7. Quantity must be an INT. "500m" is 500, not "500".