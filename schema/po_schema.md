# Purchase Order (PO) JSON Schema

This document specifies the required, typed JSON schema for purchase orders used in the training dataset. For any field missing in the source document, use `null` (explicit null) to indicate absence. All dates must use `YYYY-MM-DD` format.

- `buyer` (string): The organization placing the order; `null` if absent or illegible.
- `supplier` (string): The vendor/supplier fulfilling the PO; `null` if absent.
- `po_number` (string): Purchase order identifier as printed on the PO; `null` if absent.
- `date` (string YYYY-MM-DD): PO issue date; `null` if absent or unparseable.
- `delivery_date` (string YYYY-MM-DD or null): Expected delivery date; `null` when absent.
- `currency` (string, 3-letter ISO): Currency code for amounts (e.g., `USD`); `null` if unspecified.
- `total` (number): Total order value; `null` if absent.
- `items` (array of objects): Each item object contains:
  - `item_name` (string): Name or description of the ordered item; empty string if illegible.
  - `quantity` (integer): Ordered quantity; `null` if missing.
  - `unit_price` (number): Unit price; `null` if missing.

All keys listed above must appear in every example's output JSON. Use `null` for missing numeric or date values; for text fields prefer `null` for missing critical identifiers and empty string only for very short illegible descriptions.
