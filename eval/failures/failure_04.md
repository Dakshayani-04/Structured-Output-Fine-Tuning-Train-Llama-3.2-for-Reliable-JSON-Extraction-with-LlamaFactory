# Failure 04

## Source Document Text

Buyer: Acme Retail
Supplier: Global Supplies
PO#: PO-7821
Date: 2025-02-22
Delivery: 2025-03-05
Currency: USD
Marker box - Qty 25 @ 8.0
Total: 200.0

## Expected JSON

```json
{
  "buyer": "Acme Retail",
  "supplier": "Global Supplies",
  "po_number": "PO-7821",
  "date": "2025-02-22",
  "delivery_date": "2025-03-05",
  "currency": "USD",
  "total": 200.0,
  "items": [{ "item_name": "Marker box", "quantity": 25, "unit_price": 8.0 }]
}
```

## Model Output

```json
{
  "buyer": "Acme Retail",
  "supplier": "Global Supplies",
  "po_id": "PO-7821",
  "date": "2025-02-22",
  "delivery_date": "2025-03-05",
  "currency": "USD",
  "total": 200.0,
  "items": [{ "item_name": "Marker box", "quantity": 25, "unit_price": 8.0 }]
}
```

## What Went Wrong

Schema key drift: used `po_id` instead of required `po_number`.

## Why It Likely Failed

Training set likely includes weak key-name regularization for PO identifiers under varied heading styles (`PO#`, `PO No.`, `Order ID`).

## Data-Centric Fix

Add adversarial PO samples that vary label text (`PO#`, `Order ID`) while preserving required output key `po_number`.
