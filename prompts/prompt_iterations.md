# Prompt Iterations

## Prompt V1 (Baseline Single-Shot)

Extract all invoice fields and return ONLY a valid JSON object.
No explanation, no markdown, no code fences.
Required keys:
vendor, invoice_number, date, due_date, currency, subtotal, tax, total, line_items.

## Prompt V2 (Few-Shot + Schema Anchoring)

Task: Convert the input invoice text into strict JSON.
Rules:

1. Output exactly one JSON object.
2. Use only these keys: vendor, invoice_number, date, due_date, currency, subtotal, tax, total, line_items.
3. Use null for missing due_date or tax.
4. line_items must be an array of objects with description, quantity, unit_price.
5. No markdown or extra text.

Example Input:
Acme Corp\nInvoice: INV-0001\nDate: 2025-01-01\nDue: N/A\nCurrency: USD\nBolt | Qty: 2 | Unit: 10\nSubtotal: 20\nTotal: 20

Example Output:
{"vendor":"Acme Corp","invoice_number":"INV-0001","date":"2025-01-01","due_date":null,"currency":"USD","subtotal":20.0,"tax":null,"total":20.0,"line_items":[{"description":"Bolt","quantity":2,"unit_price":10.0}]}

Now extract JSON for the given input.

## Prompt V3 (Hard Constraint + Error Avoidance)

You are a data extraction engine.
Return ONLY raw JSON (no prose, no code block).
If a field is missing, use null.
Never rename keys.
Never output extra keys.
Enforce number types for subtotal/tax/total and unit_price.
Enforce integer types for quantity.
Required output schema:
{"vendor":string|null,"invoice_number":string|null,"date":string|null,"due_date":string|null,"currency":string|null,"subtotal":number|null,"tax":number|null,"total":number|null,"line_items":[{"description":string,"quantity":integer|null,"unit_price":number|null}]}
