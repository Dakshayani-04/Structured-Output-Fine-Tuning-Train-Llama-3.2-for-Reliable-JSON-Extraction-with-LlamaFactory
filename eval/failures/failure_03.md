# Failure 03

## Source Document Text

Global Foods
Invoice: INV-4024
Date: 2025-02-21
Due: 2025-03-23
Currency: GBP
Packaging roll | Qty: 14 | Unit: 70.0
Subtotal: 980.0
Tax: 49.0
Total: 1029.0

## Expected JSON

```json
{
  "vendor": "Global Foods",
  "invoice_number": "INV-4024",
  "date": "2025-02-21",
  "due_date": "2025-03-23",
  "currency": "GBP",
  "subtotal": 980.0,
  "tax": 49.0,
  "total": 1029.0,
  "line_items": [
    { "description": "Packaging roll", "quantity": 14, "unit_price": 70.0 }
  ]
}
```

## Model Output

```json
{
  "vendor": "Global Foods",
  "invoice_number": "INV-4024",
  "date": "2025-02-21",
  "due_date": "2025-03-23",
  "currency": "USD",
  "subtotal": 980.0,
  "tax": 49.0,
  "total": 1029.0,
  "line_items": [
    { "description": "Packaging roll", "quantity": 14, "unit_price": 70.0 }
  ]
}
```

## What Went Wrong

Wrong value in `currency` (`USD` hallucinated/defaulted instead of `GBP`).

## Why It Likely Failed

USD-heavy distribution in training examples caused defaulting when the model was uncertain.

## Data-Centric Fix

Increase non-USD invoice examples (GBP/EUR/INR/JPY) and include near-identical layouts with different currencies.
