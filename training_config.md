# Training Configuration and LlamaFactory Run Notes

## 1) Goal and Run Setup

Objective: fine-tune Llama-3.2-3B-Instruct to improve reliable, machine-parseable JSON extraction for invoices and purchase orders.

Training dataset: data/curated_train.jsonl

- Total examples: 80
- Invoice examples: 50
- Purchase order examples: 30
- Output target: strict JSON schema with consistent keys and typed values

## 2) Model and Fine-Tuning Method

Base model: Llama-3.2-3B-Instruct

Fine-tuning strategy: Supervised Fine-Tuning (SFT) with LoRA adapters.

Why LoRA:

- Parameter-efficient updates reduce memory and compute requirements.
- Appropriate for small, high-quality task-specific datasets.
- Preserves base model behavior while specializing output format constraints.

## 3) Hyperparameters (Chosen)

LoRA rank (r): 16

- Reason: balanced capacity for format-learning and schema consistency without over-parameterizing a small dataset.

LoRA alpha: 32

- Reason: standard practical setting at ~2x rank to preserve stable adaptation scaling.

LoRA dropout: 0.05

- Reason: mild regularization to reduce overfitting risk on 80 examples while retaining learnability.

Learning rate: 2e-4

- Reason: within common LoRA SFT range for 3B models, aggressive enough for format alignment but usually stable with short runs.

Epochs: 3

- Reason: enough passes to teach consistent schema/format behavior while limiting memorization risk.

Batch size:

- Global batch target: 8
- Per-device batch: set to maximum stable value for available hardware (typical 1-4), with gradient accumulation used to reach effective global batch.
- Reason: stability and reproducibility across constrained hardware.

Sequence length:

- Use a context window that safely fits full document text + JSON output (for this dataset, 2048 is generally sufficient).

Optimizer and scheduler:

- Use default LlamaFactory-recommended optimizer/scheduler unless hardware constraints force changes.

## 4) LlamaFactory UI Steps

1. Launch UI:
   - Command: llamafactory-cli webui
2. Open Fine-Tune tab.
3. Select base model: Llama-3.2-3B-Instruct.
4. Load dataset: data/curated_train.jsonl.
5. Set method to LoRA and apply hyperparameters listed above.
6. Verify prompt template/instruction formatting is preserved (no markdown in target output).
7. Capture screenshot before training:
   - screenshots/training_config.png
8. Start training and monitor loss curve.
9. Capture end-of-run loss screenshot:
   - screenshots/loss_curve.png

## 5) Loss Curve Observation Checklist

Record observations after run:

- Does training loss decline smoothly over steps?
- Is there a plateau around late epoch 2 or epoch 3?
- Is there a suspicious rapid collapse to near-zero loss (potential overfit)?

Interpretation guide:

- Smooth decline + mild plateau: healthy fitting for structured extraction.
- Sharp early collapse and unstable inference behavior: likely overfitting or too-high effective LR.

## 6) If a Re-run Is Needed

Preferred tuning adjustments:

1. If overfitting signs appear:
   - Reduce epochs (3 -> 2) or lower LR (2e-4 -> 1.5e-4).
2. If schema consistency is still weak:
   - Keep epochs at 3 and increase rank (16 -> 32) only if memory allows.
3. If training is unstable:
   - Lower LR and increase gradient accumulation for smoother updates.

Document each rerun in this section:

- Run ID:
- Changes made:
- Why changed:
- Outcome summary:

## 7) Evaluation Alignment Requirement

For fair before-vs-after comparison:

- Use the exact same held-out 20 documents for baseline and fine-tuned evaluations.
- Use the exact same extraction prompt in both runs.
- Store verbatim outputs in:
  - eval/baseline_responses.md
  - eval/finetuned_responses.md

## 8) Current Status

Dataset prepared and validated.
This config is ready to run in LlamaFactory UI.
Screenshot files are present at:

- screenshots/training_config.png
- screenshots/loss_curve.png

Important: current screenshot files are placeholders and should be replaced with real LlamaFactory captures after training.
