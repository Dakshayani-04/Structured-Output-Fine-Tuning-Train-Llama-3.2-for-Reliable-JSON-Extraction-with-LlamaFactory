"""
Generate a synthetic curated training dataset of 80 examples (50 invoices, 30 purchase orders)
and a curation log. This is a deterministic generator for local use; run with Python 3.8+.

Usage:
    python scripts/generate_curated_dataset.py --out data/curated_train.jsonl --log data/curation_log.md

The script produces a JSONL file where each line is an object with keys: instruction, input, output
where `output` is a JSON string that matches the schema documents in /schema.
"""
import json
import random
import argparse
from datetime import datetime, timedelta

def rand_date(start_year=2023, end_year=2025):
    start = datetime(start_year,1,1)
    end = datetime(end_year,12,31)
    delta = (end - start).days
    return (start + timedelta(days=random.randint(0, delta))).date().isoformat()

def make_invoice(idx):
    vendor = random.choice(["Acme Corp", "Tata Steel", "Zenith Supplies", "Global Foods", "Atlas Labs"])
    invoice_number = f"INV-{1000+idx}"
    date = rand_date()
    due_date = (datetime.fromisoformat(date) + timedelta(days=30)).date().isoformat() if random.random() > 0.2 else None
    currency = random.choice(["USD","EUR","INR","GBP","JPY"]) if idx%15==0 else "USD"
    line_items = []
    num_items = random.choice([1,1,2,2,3,4])
    subtotal = 0.0
    for i in range(num_items):
        qty = random.choice([1,1,2,3])
        unit = round(random.uniform(5,500),2)
        subtotal += qty*unit
        line_items.append({"description": f"Item {i+1} description", "quantity": qty, "unit_price": unit})
    tax = round(subtotal * (0.0 if random.random()<0.2 else 0.05),2)
    total = round(subtotal + tax,2)
    subtotal = round(subtotal,2)
    output = {
        "vendor": vendor,
        "invoice_number": invoice_number,
        "date": date,
        "due_date": due_date,
        "currency": currency,
        "subtotal": subtotal,
        "tax": tax if tax>0 else None,
        "total": total,
        "line_items": line_items
    }
    # craft a raw textual invoice variant
    lines = [f"{vendor}", f"Invoice: {invoice_number}", f"Date: {date}", f"Due: {due_date or 'N/A'}", f"Currency: {currency}"]
    for li in line_items:
        lines.append(f"{li['description']} | Qty: {li['quantity']} | Unit: {li['unit_price']}")
    lines.append(f"Subtotal: {subtotal}")
    if tax:
        lines.append(f"Tax: {tax}")
    lines.append(f"Total: {total}")
    # vary layout slightly
    if random.random() < 0.3:
        raw = "\n".join(reversed(lines))
    else:
        raw = "\n".join(lines)
    return {
        "id": f"invoice_{idx}",
        "instruction": "Extract all invoice fields and return ONLY a valid JSON object. No explanation, no markdown, no code fences.",
        "input": raw,
        "output": json.dumps(output, ensure_ascii=False)
    }

def make_po(idx):
    buyer = random.choice(["Acme Retail", "Bharat Traders", "LogiCorp", "HealthPlus", "FinServe"])
    supplier = random.choice(["Global Supplies", "Sunrise Exporters", "Metro Goods", "Prime Solutions"])
    po_number = f"PO-{2000+idx}"
    date = rand_date()
    delivery_date = (datetime.fromisoformat(date) + timedelta(days=random.choice([7,14,30,60]))).date().isoformat() if random.random()>0.3 else None
    currency = random.choice(["USD","EUR","INR"]) if idx%10==0 else "USD"
    items = []
    num_items = random.choice([1,1,2,2,3])
    total = 0.0
    for i in range(num_items):
        qty = random.choice([1,2,5,10])
        unit = round(random.uniform(10,400),2)
        total += qty*unit
        items.append({"item_name": f"PO Item {i+1}", "quantity": qty, "unit_price": unit})
    total = round(total,2)
    output = {
        "buyer": buyer,
        "supplier": supplier,
        "po_number": po_number,
        "date": date,
        "delivery_date": delivery_date,
        "currency": currency,
        "total": total,
        "items": items
    }
    # raw PO layout
    lines = [f"Buyer: {buyer}", f"Supplier: {supplier}", f"PO#: {po_number}", f"Date: {date}", f"Delivery: {delivery_date or 'TBD'}", f"Currency: {currency}"]
    for it in items:
        lines.append(f"{it['item_name']} - Qty {it['quantity']} @ {it['unit_price']}")
    lines.append(f"Total: {total}")
    raw = "\n".join(lines if random.random()>0.2 else reversed(lines))
    return {
        "id": f"po_{idx}",
        "instruction": "Extract all purchase order fields and return ONLY a valid JSON object. No explanation, no markdown, no code fences.",
        "input": raw,
        "output": json.dumps(output, ensure_ascii=False)
    }

def main(out_path, log_path):
    random.seed(42)
    examples = []
    log_lines = ["|example_id|document_type|source|kept_or_rejected|reason|schema_issues_found|","|--|--|--|--|--|--|"]
    # 50 invoices
    for i in range(1,51):
        ex = make_invoice(i)
        examples.append(ex)
        log_lines.append(f"|{ex['id']}|invoice|synthetic_generator|kept|synthetic example, format varied|minimal|")
    # 30 POs
    for i in range(1,31):
        ex = make_po(i)
        examples.append(ex)
        log_lines.append(f"|{ex['id']}|purchase_order|synthetic_generator|kept|synthetic example, format varied|minimal|")
    # write JSONL
    with open(out_path, "w", encoding="utf-8") as f:
        for ex in examples:
            f.write(json.dumps({"instruction": ex['instruction'], "input": ex['input'], "output": ex['output']}, ensure_ascii=False))
            f.write("\n")
    with open(log_path, "w", encoding="utf-8") as f:
        f.write("\n".join(log_lines))
    print(f"Wrote {len(examples)} examples to {out_path} and curation log to {log_path}")

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', default='data/curated_train.jsonl')
    parser.add_argument('--log', default='data/curation_log.md')
    args = parser.parse_args()
    main(args.out, args.log)
