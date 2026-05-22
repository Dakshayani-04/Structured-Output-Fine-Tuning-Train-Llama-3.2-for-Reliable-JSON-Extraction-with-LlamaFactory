# Failure 02

## Source Document Text

Acme Corp
Invoice: INV-4023
Date: 2025-02-20
Due: N/A
Currency: USD
Tube connector | Qty: 11 | Unit: 70.0
Subtotal: 770.0
Tax: 38.5
Total: 808.5

## Expected JSON

```json
{
  "vendor": "Acme Corp",
  "invoice_number": "INV-4023",
  "date": "2025-02-20",
  "due_date": null,
  "currency": "USD",
  "subtotal": 770.0,
  "tax": 38.5,
  "total": 808.5,
  "line_items": [
    { "description": "Tube connector", "quantity": 11, "unit_price": 70.0 }
  ]
}
```

## Model Output

```json
{
  "vendor": "Acme Corp",
  "invoice_number": "INV-4023",
  "date": "2025-02-20",
  "due_date": "N/A",
  "currency": "USD",
  "subtotal": 770.0,
  "tax": 38.5,
  "total": 808.5,
  "line_items": [
    { "description": "Tube connector", "quantity": 11, "unit_price": 70.0 }
  ]
}
```

## What Went Wrong

Value type/format mismatch for `due_date` (`"N/A"` string instead of `null`).

## Why It Likely Failed

Insufficient training variety for explicit non-date placeholders (`N/A`, `NA`, `Not provided`) mapped to null.

## Data-Centric Fix

Add invoice examples with due-date placeholders and keep output normalized to `due_date: null`.
