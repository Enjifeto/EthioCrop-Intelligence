"""Evaluate the symptom-overlap baseline on expert-adjudicated holdout cases."""

import argparse
import csv
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

from backend.app.database import initialize_database, list_crops, list_all_symptom_ids
from backend.app.reasoning import rank_problems

EXPECTED_COLUMNS = (
    "case_id",
    "split",
    "crop_id",
    "observed_symptom_ids",
    "absent_symptom_ids",
    "expert_problem_id",
    "reference_id",
    "reference_location",
    "review_status",
)
CASE_ID_PATTERN = re.compile(r"^case_[0-9]{1,8}$")


def parse_ids(value: str, field_name: str, case_id: str) -> list[str]:
    values = [item.strip() for item in value.split(";") if item.strip()]
    if len(values) != len(set(values)):
        raise ValueError(f"Case {case_id} has duplicate IDs in {field_name}")
    return values


def load_case_file(path: Path) -> tuple[list[dict[str, str]], str]:
    raw_bytes = path.read_bytes()
    digest = hashlib.sha256(raw_bytes).hexdigest()
    with path.open(encoding="utf-8-sig", newline="") as case_file:
        reader = csv.DictReader(case_file)
        if reader.fieldnames is None or tuple(reader.fieldnames) != EXPECTED_COLUMNS:
            raise ValueError(
                "CSV columns must exactly match the de-identified evaluation template"
            )
        rows = list(reader)
    return rows, digest


def validate_cases(rows: list[dict[str, str]]) -> None:
    crop_ids = {crop["id"] for crop in list_crops()}
    symptom_ids = list_all_symptom_ids()
    seen_case_ids: set[str] = set()
    for row_number, row in enumerate(rows, start=2):
        case_id = row["case_id"].strip()
        if not CASE_ID_PATTERN.fullmatch(case_id):
            raise ValueError(f"Row {row_number}: case_id must use the form case_0001")
        if case_id in seen_case_ids:
            raise ValueError(f"Duplicate case_id: {case_id}")
        seen_case_ids.add(case_id)
        if row["split"] not in {"development", "holdout"}:
            raise ValueError(f"Case {case_id}: split must be development or holdout")
        if row["review_status"] not in {"pending", "adjudicated"}:
            raise ValueError(f"Case {case_id}: review_status must be pending or adjudicated")
        if row["crop_id"] not in crop_ids:
            raise ValueError(f"Case {case_id}: unknown crop_id")

        observed = parse_ids(row["observed_symptom_ids"], "observed_symptom_ids", case_id)
        absent = parse_ids(row["absent_symptom_ids"], "absent_symptom_ids", case_id)
        unknown_ids = (set(observed) | set(absent)) - symptom_ids
        if unknown_ids:
            raise ValueError(f"Case {case_id}: unknown symptom IDs: {sorted(unknown_ids)}")
        if set(observed).intersection(absent):
            raise ValueError(f"Case {case_id}: a symptom cannot be both observed and absent")

        if row["review_status"] == "adjudicated":
            if not row["expert_problem_id"].strip():
                raise ValueError(f"Case {case_id}: adjudicated rows need expert_problem_id")
            if not row["reference_id"].strip() or not row["reference_location"].strip():
                raise ValueError(f"Case {case_id}: adjudicated rows need a reference and page/section")
            if not observed:
                raise ValueError(f"Case {case_id}: adjudicated rows need at least one observed symptom")
        elif row["expert_problem_id"].strip():
            raise ValueError(f"Case {case_id}: pending labels must not be scored as ground truth")


def evaluate_cases(rows: list[dict[str, str]], input_sha256: str) -> dict[str, Any]:
    validate_cases(rows)
    holdouts = [
        row for row in rows
        if row["split"] == "holdout" and row["review_status"] == "adjudicated"
    ]
    excluded_development = sum(row["split"] == "development" for row in rows)
    excluded_pending = sum(row["review_status"] == "pending" for row in rows)
    counts = {
        "rows_total": len(rows),
        "adjudicated_holdout": len(holdouts),
        "development_excluded": excluded_development,
        "pending_excluded": excluded_pending,
    }
    if not holdouts:
        return {
            "status": "not_evaluated",
            "reason": "No adjudicated holdout cases are available.",
            "method": "deterministic symptom-overlap baseline",
            "input_sha256": input_sha256,
            "counts": counts,
            "metrics": None,
        }

    actual: list[str] = []
    predicted: list[str] = []
    top_three_hits = 0
    for row in holdouts:
        result = rank_problems(
            row["crop_id"],
            parse_ids(row["observed_symptom_ids"], "observed_symptom_ids", row["case_id"]),
            parse_ids(row["absent_symptom_ids"], "absent_symptom_ids", row["case_id"]),
        )
        ranked_ids = [candidate["problem_id"] for candidate in result["results"]]
        gold = row["expert_problem_id"].strip()
        actual.append(gold)
        predicted.append(ranked_ids[0] if ranked_ids else "__ABSTAIN__")
        top_three_hits += int(gold in ranked_ids[:3])

    classes = sorted(set(actual) | set(predicted))
    confusion = {gold: {guess: 0 for guess in classes} for gold in classes}
    per_class: dict[str, dict[str, float | int | None]] = {}
    for gold, guess in zip(actual, predicted):
        confusion[gold][guess] += 1
    for label in classes:
        true_positive = confusion[label][label]
        support = sum(confusion[label].values())
        predicted_count = sum(confusion[gold][label] for gold in classes)
        precision = true_positive / predicted_count if predicted_count else None
        recall = true_positive / support if support else None
        f1 = (
            2 * precision * recall / (precision + recall)
            if precision is not None and recall is not None and precision + recall > 0
            else (0.0 if support else None)
        )
        per_class[label] = {
            "support": support,
            "predicted_count": predicted_count,
            "precision": precision,
            "recall": recall,
            "f1": f1,
        }

    covered = sum(label != "__ABSTAIN__" for label in predicted)
    correct = sum(gold == guess for gold, guess in zip(actual, predicted))
    metrics = {
        "top_1_accuracy": correct / len(holdouts),
        "top_3_hit_rate": top_three_hits / len(holdouts),
        "coverage": covered / len(holdouts),
        "selective_accuracy": (
            sum(gold == guess for gold, guess in zip(actual, predicted) if guess != "__ABSTAIN__") / covered
            if covered else None
        ),
        "per_class": per_class,
        "confusion_matrix": confusion,
    }
    return {
        "status": "evaluated",
        "method": "deterministic symptom-overlap baseline",
        "input_sha256": input_sha256,
        "counts": counts,
        "metrics": metrics,
        "warning": "Metrics describe only this adjudicated holdout file and do not establish nationwide performance.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", required=True, type=Path, help="Expert case CSV")
    args = parser.parse_args()
    try:
        initialize_database()
        rows, digest = load_case_file(args.cases)
        report = evaluate_cases(rows, digest)
    except (OSError, ValueError, KeyError, csv.Error) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
