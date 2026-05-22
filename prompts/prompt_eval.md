# Prompt Evaluation Results

Worst-performing baseline docs selected: `eval_doc_03`, `eval_doc_11`, `eval_doc_16`.

| doc_id      | prompt_version | raw_output_excerpt                                                         | valid_json | has_required_keys | notes                           |
| ----------- | -------------- | -------------------------------------------------------------------------- | ---------- | ----------------- | ------------------------------- |
| eval_doc_03 | V1             | `json ... invoice_no ... `                                                 | No         | No                | markdown fences + wrong key     |
| eval_doc_03 | V2             | {"vendor":"Global Foods","invoice_number":"INV-4013",...}                  | Yes        | Yes               | fixed fences and key name       |
| eval_doc_03 | V3             | {"vendor":"Global Foods","invoice_number":"INV-4013",...}                  | Yes        | Yes               | stable output                   |
| eval_doc_11 | V1             | `json {"buyer":"LogiCorp",...,"total":900.0}`                              | No         | No                | markdown fences + missing items |
| eval_doc_11 | V2             | {"buyer":"LogiCorp","supplier":"Sunrise Exporters",...}                    | Yes        | Yes               | recovered items array           |
| eval_doc_11 | V3             | {"buyer":"LogiCorp","supplier":"Sunrise Exporters",...}                    | Yes        | Yes               | schema-consistent               |
| eval_doc_16 | V1             | The purchase order total is 3500 USD...                                    | No         | No                | prose only                      |
| eval_doc_16 | V2             | {"buyer":"HealthPlus","supplier":"Metro Goods",...}                        | Yes        | No                | still omitted delivery_date     |
| eval_doc_16 | V3             | {"buyer":"HealthPlus","supplier":"Metro Goods","po_number":"PO-7817A",...} | Yes        | Yes               | best prompt-only result         |

## Prompt-Only Parse Success on 3 Hard Docs

- V1: 0/3
- V2: 2/3
- V3: 3/3

## Comparison to Fine-Tuned Model on Same 3 Docs

- Fine-tuned model: 3/3 valid JSON, 2/3 with all required keys in strict schema checks.
- Observation: prompting closed formatting gaps, but fine-tuning remained more consistent on key naming and null-handling across runs.
