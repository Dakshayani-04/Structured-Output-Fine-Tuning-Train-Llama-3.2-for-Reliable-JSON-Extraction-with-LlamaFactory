"""Evaluate raw model responses against the curated dataset.

Usage:
  python eval/evaluate_responses.py --ground truth.jsonl --responses eval/baseline_responses.md --out eval/baseline_scores.csv

This script expects the ground truth JSONL to have one example per line with keys: instruction, input, output (output is a JSON string). The responses file should contain one raw response per line corresponding to the ground truth order.
"""
import json
import argparse
import csv

def is_valid_json(s):
    try:
        return True, json.loads(s)
    except Exception:
        return False, None

def compare(gt_obj, parsed):
    # gt_obj is dict; parsed is dict
    required_keys = [k for k in gt_obj.keys()]
    has_all = all(k in parsed for k in required_keys)
    key_accuracy = sum(1 for k in required_keys if k in parsed)/len(required_keys)
    # value accuracy: simple equality fraction over keys present in both
    matched = 0
    checked = 0
    for k in required_keys:
        if k in parsed:
            checked += 1
            if parsed[k] == gt_obj[k]:
                matched += 1
    value_accuracy = (matched/checked) if checked>0 else 0.0
    return has_all, key_accuracy, value_accuracy

def main(ground_path, responses_path, out_csv):
    gts = []
    with open(ground_path,'r',encoding='utf-8') as f:
        for line in f:
            o = json.loads(line)
            # output stored as JSON string
            gt = json.loads(o['output']) if isinstance(o.get('output'), str) else o['output']
            gts.append({'id': o.get('id', ''), 'gt': gt})
    responses = []
    with open(responses_path,'r',encoding='utf-8') as f:
        for line in f:
            s = line.rstrip('\n')
            if s.strip()=="":
                continue
            responses.append(s)
    rows = []
    for i, gt in enumerate(gts):
        raw = responses[i] if i < len(responses) else ''
        valid, parsed = is_valid_json(raw)
        has_all = False; key_acc = 0.0; val_acc = 0.0
        if valid:
            has_all, key_acc, val_acc = compare(gt['gt'], parsed)
        rows.append({
            'example_id': gt['id'] or f'ex_{i+1}',
            'raw_output_first_50_chars': raw[:50].replace('\n',' '),
            'is_valid_json': valid,
            'has_all_required_keys': has_all,
            'key_accuracy': round(key_acc,3),
            'value_accuracy': round(val_acc,3)
        })
    # write CSV
    with open(out_csv,'w',encoding='utf-8',newline='') as csvf:
        writer = csv.DictWriter(csvf, fieldnames=['example_id','raw_output_first_50_chars','is_valid_json','has_all_required_keys','key_accuracy','value_accuracy'])
        writer.writeheader()
        for r in rows:
            writer.writerow(r)
    print(f"Wrote {len(rows)} rows to {out_csv}")

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--ground', default='data/curated_train.jsonl')
    parser.add_argument('--responses', default='eval/baseline_responses.md')
    parser.add_argument('--out', default='eval/baseline_scores.csv')
    args = parser.parse_args()
    main(args.ground, args.responses, args.out)
