# Expert case evaluation protocol

## Purpose

Measure how the deterministic symptom-overlap baseline ranks independently adjudicated crop-problem observations. This evaluates the current rule-based prototype; it is not a machine-learning training pipeline.

## Case requirements

- Each case must represent a real observation reviewed by a qualified crop-health expert.
- Record only a pseudonymous case token, crop, explicitly observed symptoms, explicitly absent symptoms, expert problem label, reference identifier/location, review status, and split.
- Do not enter farmer names, phone numbers, precise coordinates, or other direct identifiers in the evaluation CSV.
- Obtain the permissions, informed consent, and institutional or local approvals required for collecting and using any real observations.
- If the expert cannot distinguish a condition, keep the case pending or define an adjudicated `unknown` outcome in a future protocol revision; do not force a known label.
- The expert's supporting reference and page/section must be recorded for adjudicated cases.

## Split discipline

Use `development` cases to inspect and revise symptom mappings. Do not report these as evaluation evidence. Reserve `holdout` cases before changing the knowledge base or ranking rules. Keep related observations from the same field, plant, image burst, or visit in the same split. Evaluation should be run only after holdout labels and observations have been adjudicated and frozen.

## Data format and execution

Start with the header-only template at `data/samples/expert_case_template.csv`. Separate multiple symptom IDs with semicolons. The evaluator rejects unknown symptom IDs, duplicate case IDs, invalid splits, conflicting present/absent states, missing case citations, and rows with identifying-style case IDs.

```powershell
python ai/evaluation/evaluate_cases.py --cases data/processed/expert_cases.csv
```

When no adjudicated holdout cases are present, the script returns `not_evaluated` with null metrics. It never substitutes demo or synthetic records.

## Metrics

- Top-1 accuracy: the highest-ranked problem matches the expert label.
- Top-3 hit rate: the expert label appears among the first three ranked problems.
- Coverage: fraction of cases for which at least one problem is returned.
- Selective accuracy: top-1 accuracy among covered cases.
- Per-class precision, recall, and F1, plus the confusion matrix; no-match cases are counted as abstentions.

Report the input file SHA-256, number of adjudicated holdouts, excluded development/pending counts, and these metrics together. A small or geographically narrow holdout cannot support a nationwide performance claim. Software unit-test fixtures are not agricultural evidence and must never appear in the expert case CSV.
