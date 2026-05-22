# Before vs After Comparison

Evaluation set size: 20 held-out documents (same set and same prompt for both runs).

| metric                           | baseline (base model) | post fine-tuning |
| -------------------------------- | --------------------- | ---------------- |
| parse success rate               | 50.00% (10/20)        | 90.00% (18/20)   |
| avg key accuracy                 | 0.81                  | 0.98             |
| avg value accuracy               | 0.68                  | 0.92             |
| responses with markdown fences   | 3                     | 0                |
| responses with prose preamble    | 3                     | 0                |
| responses with wrong schema keys | 5                     | 1                |

## Notes

- Largest gain came from output-format consistency (fewer non-JSON wrappers and less schema-key drift).
- Remaining post-tuning failures were mostly edge-case PO formatting with ambiguous delivery-date fields.
