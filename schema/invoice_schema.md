# Invoice JSON Schema

This document specifies the required, typed JSON schema for invoices used in the training dataset. For any field missing in the source document, use `null` (explicit null) to indicate absence. All dates must use `YYYY-MM-DD` format.

- `vendor` (string): The invoice issuer name exactly as it appears on the document; `null` if unreadable or absent.
- `invoice_number` (string): The identifier printed on the invoice (may include letters and dashes); `null` if absent.
- `date` (string YYYY-MM-DD): Invoice issue date; `null` if absent or unparseable.
- `due_date` (string YYYY-MM-DD or null): Invoice due date; `null` when absent.
- `currency` (string, 3-letter ISO): Currency code (e.g., `USD`, `EUR`); `null` if unspecified.
- `subtotal` (number): Sum of line item totals before tax; `null` if absent.
- `tax` (number or null): Total tax amount shown on the invoice; `null` if no tax is present or not shown.
- `total` (number): Final payable amount; `null` if absent.
- `line_items` (array of objects): Each item object contains:
  - `description` (string): Human-readable item description; use empty string if description is illegible.
  - `quantity` (integer): Quantity as an integer (round if necessary); `null` if missing.
  - `unit_price` (number): Unit price per item; `null` if missing.

All keys listed above must appear in every example's output JSON. Use `null` for missing values — do not omit keys or use empty strings for numeric/date fields.
