# Failure 05

## Source Document Text

Zenith Supplies
Invoice: INV-4025
Date: 2025-02-23
Due: 2025-03-25
Currency: USD
Bearing set | Qty: 4 | Unit: 55.0
Bearing grease | Qty: 2 | Unit: 30.0
Subtotal: 280.0
Tax: 14.0
Total: 294.0

## Expected JSON

```json
{
  "vendor": "Zenith Supplies",
  "invoice_number": "INV-4025",
  "date": "2025-02-23",
  "due_date": "2025-03-25",
  "currency": "USD",
  "subtotal": 280.0,
  "tax": 14.0,
  "total": 294.0,
  "line_items": [
    { "description": "Bearing set", "quantity": 4, "unit_price": 55.0 },
    { "description": "Bearing grease", "quantity": 2, "unit_price": 30.0 }
  ]
}
```

## Model Output

```json
{
  "vendor": "Zenith Supplies",
  "invoice_number": "INV-4025",
  "date": "2025-02-23",
  "due_date": "2025-03-25",
  "currency": "USD",
  "subtotal": 280.0,
  "tax": 14.0,
  "total": 294.0,
  "line_items": [
    { "description": "Bearing set", "quantity": 4, "unit_price": 55.0 }
  ]
}
```

## What Went Wrong

Dropped one line item from a multi-item invoice.

## Why It Likely Failed

Model underfit for short, two-line-item invoices where second item appears after a similar prefix pattern.

## Data-Centric Fix

Add more 2-4 line-item invoices with near-duplicate item prefixes and enforce exact item count in targets.
