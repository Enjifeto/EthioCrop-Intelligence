# Holdout evaluation for the symptom-ranking baseline

This folder defines evaluation for expert-adjudicated observations that were not used to write or revise the knowledge base. A blank CSV template is in `data/samples/expert_case_template.csv`; it contains headers only and no fabricated observations.

Run when de-identified, permissioned, expert-reviewed holdout cases are available:

```powershell
python ai/evaluation/evaluate_cases.py --cases data/processed/expert_cases.csv
```

The evaluator reports top-1 and top-3 hit rate, coverage, selective accuracy, per-class precision/recall/F1, and a confusion matrix. Unsupported inputs count as abstentions. If there are no adjudicated holdout cases, it reports `not_evaluated` and null metrics. Unit-test fixtures are software checks, not agricultural evidence or performance results.

Do not include names, phone numbers, precise farm coordinates, or other direct identifiers. Record the expert's supporting source and location in that source. Keep development observations out of the holdout set. Split related observations from the same field, plant, image burst, or visit together to reduce leakage.
