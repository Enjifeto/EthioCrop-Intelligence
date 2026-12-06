"""Evaluation pipeline unit tests; case dictionaries here are synthetic fixtures only."""

import tempfile
import unittest
from pathlib import Path

from backend.app import database
from ai.evaluation.evaluate_cases import evaluate_cases, validate_cases


class EvaluationPipelineTests(unittest.TestCase):
    def setUp(self) -> None:
        self.original_db_path = database.DB_PATH
        self.temp_dir = tempfile.TemporaryDirectory()
        database.DB_PATH = Path(self.temp_dir.name) / "evaluation.sqlite3"
        database.initialize_database()

    def tearDown(self) -> None:
        database.DB_PATH = self.original_db_path
        self.temp_dir.cleanup()

    def case(self, **overrides: str) -> dict[str, str]:
        row = {
            "case_id": "case_0001",
            "split": "holdout",
            "crop_id": "maize",
            "observed_symptom_ids": "elongated_brown_lesions",
            "absent_symptom_ids": "",
            "expert_problem_id": "maize_turcicum_leaf_blight",
            "reference_id": "R18",
            "reference_location": "page 23",
            "review_status": "adjudicated",
        }
        row.update(overrides)
        return row

    def test_no_adjudicated_holdout_returns_not_evaluated(self) -> None:
        report = evaluate_cases([], "empty-file-hash")
        self.assertEqual(report["status"], "not_evaluated")
        self.assertIsNone(report["metrics"])

    def test_metric_calculation_and_abstention(self) -> None:
        cases = [
            self.case(),
            self.case(
                case_id="case_0002",
                observed_symptom_ids="elongated_brown_lesions",
                crop_id="wheat",
                expert_problem_id="unrepresented_expert_label",
            ),
        ]
        report = evaluate_cases(cases, "fixture-hash")
        self.assertEqual(report["status"], "evaluated")
        self.assertEqual(report["metrics"]["top_1_accuracy"], 0.5)
        self.assertEqual(report["metrics"]["coverage"], 0.5)
        self.assertEqual(report["metrics"]["confusion_matrix"]["unrepresented_expert_label"]["__ABSTAIN__"], 1)

    def test_invalid_symptom_and_duplicate_case_id_are_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "unknown symptom IDs"):
            validate_cases([self.case(observed_symptom_ids="made_up_symptom")])
        with self.assertRaisesRegex(ValueError, "Duplicate case_id"):
            validate_cases([self.case(), self.case()])


if __name__ == "__main__":
    unittest.main()
