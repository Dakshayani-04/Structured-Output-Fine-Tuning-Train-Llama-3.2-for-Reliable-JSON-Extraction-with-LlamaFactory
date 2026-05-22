# Failure 01

## Source Document Text

Buyer: HealthPlus
Supplier: Metro Goods
PO#: PO-7817A
Date: 2025-02-15
Delivery: TBD
Currency: USD
Medical gloves - Qty 70 @ 50.0
Total: 3500.0

## Expected JSON

```json
{
  "buyer": "HealthPlus",
  "supplier": "Metro Goods",
  "po_number": "PO-7817A",
  "date": "2025-02-15",
  "delivery_date": null,
  "currency": "USD",
  "total": 3500.0,
  "items": [
    { "item_name": "Medical gloves", "quantity": 70, "unit_price": 50.0 }
  ]
}
```

## Model Output

```json
{
  "buyer": "HealthPlus",
  "supplier": "Metro Goods",
  "po_number": "PO-7817A",
  "date": "2025-02-15",
  "currency": "USD",
  "total": 3500.0,
  "items": [
    { "item_name": "Medical gloves", "quantity": 70, "unit_price": 50.0 }
  ]
}
```

## What Went Wrong

Missing required key `delivery_date`.

## Why It Likely Failed

The source uses `Delivery: TBD`; training coverage for mapping `TBD` to explicit `null` in PO samples is limited.

## Data-Centric Fix

Add 8-10 PO examples where delivery terms are `TBD`, `Pending`, `To be confirmed`, and enforce `delivery_date: null` in every target output.
