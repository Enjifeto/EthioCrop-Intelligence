# AI evaluation plan

## Current state

There are no expert-labelled field cases in the repository. `data/samples/expert_case_template.csv` is header-only. No diagnostic accuracy, recall, precision, F1, or farmer-utility result is claimed.

## Reproducible evaluator

`ai/evaluation/evaluate_cases.py` accepts a de-identified CSV with explicit `development` or `holdout` split and `pending` or `adjudicated` review status. It validates crop/symptom identifiers, present-versus-absent contradictions, unique pseudonymous case IDs, and source citations. Only adjudicated holdout cases enter metrics. The evaluator reports the input SHA-256, excluded development/pending counts, top-1 accuracy, top-3 hit rate, coverage, selective accuracy, per-class precision/recall/F1, and a confusion matrix. No-match predictions count as abstentions.

Run it with:

```powershell
python ai/evaluation/evaluate_cases.py --cases data/processed/expert_cases.csv
```

Without adjudicated holdout cases it returns `not_evaluated` and null metrics. Test fixtures validate metric arithmetic only and are never stored as agricultural observations.

## Case collection requirements

Follow [the expert case protocol](../research/06-expert-case-evaluation-protocol.md). Obtain applicable consent and approvals, keep direct identifiers out of the evaluation file, cite the evidence used for adjudication, and freeze holdout cases before changing symptom mappings. Group records from the same field, plant, image burst, or visit in the same split. A narrow holdout cannot establish nationwide performance.
