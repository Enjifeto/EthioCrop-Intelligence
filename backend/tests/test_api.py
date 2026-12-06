"""Endpoint and ranking checks for the first prototype."""

import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from fastapi.testclient import TestClient

from backend.app import database
from backend.app.knowledge import load_knowledge, validate_knowledge
from backend.app.main import app


class PrototypeApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.original_db_path = database.DB_PATH
        self.temp_dir = tempfile.TemporaryDirectory()
        database.DB_PATH = Path(self.temp_dir.name) / "test.sqlite3"
        self.client_context = TestClient(app)
        self.client = self.client_context.__enter__()

    def tearDown(self) -> None:
        self.client_context.__exit__(None, None, None)
        database.DB_PATH = self.original_db_path
        self.temp_dir.cleanup()

    def test_health_and_crop_list(self) -> None:
        self.assertEqual(self.client.get("/api/health").json()["status"], "ok")
        crops = self.client.get("/api/crops").json()
        self.assertEqual({crop["id"] for crop in crops}, {"maize", "wheat", "teff"})
        self.assertEqual(len(self.client.get("/api/problems?crop_id=maize").json()), 5)
        self.assertEqual(len(self.client.get("/api/problems?crop_id=wheat").json()), 3)
        self.assertEqual(len(self.client.get("/api/problems?crop_id=teff").json()), 3)
        detail = self.client.get("/api/problems/maize_gray_leaf_spot")
        self.assertEqual(detail.status_code, 200)
        self.assertIn("bounded by leaf veins", detail.json()["symptoms"][0]["label"])
        self.assertEqual(detail.json()["source_id"], "R18")
        self.assertEqual(self.client.get("/api/problems/not-a-problem").status_code, 404)

    def test_symptom_match_returns_source_and_is_not_probability(self) -> None:
        response = self.client.post("/api/predictions", json={
            "crop_id": "maize", "symptom_ids": ["elongated_brown_lesions"]
        })
        self.assertEqual(response.status_code, 200)
        body = response.json()
        self.assertEqual(body["results"][0]["name"], "Turcicum leaf blight")
        self.assertEqual(body["results"][0]["source"]["id"], "R18")
        self.assertEqual(body["results"][0]["source"]["pages"], "23")
        self.assertIn("not a probability", body["limitations"][1])

    def test_wheat_and_teff_candidates_are_source_linked(self) -> None:
        wheat = self.client.post("/api/predictions", json={
            "crop_id": "wheat", "symptom_ids": ["yellow_stripe_blisters"]
        }).json()
        self.assertEqual(wheat["results"][0]["name"], "Wheat stripe rust")
        self.assertEqual(wheat["results"][0]["source"]["id"], "R19")
        teff = self.client.post("/api/predictions", json={
            "crop_id": "teff", "symptom_ids": ["dark_teff_head_smudge"]
        }).json()
        self.assertEqual(teff["results"][0]["name"], "Teff head smudge")
        self.assertEqual(teff["results"][0]["source"]["id"], "R16")

    def test_explicit_absence_is_context_and_history_detail_is_retrievable(self) -> None:
        response = self.client.post("/api/predictions", json={
            "crop_id": "maize",
            "symptom_ids": ["elongated_brown_lesions"],
            "absent_symptom_ids": ["lesions_coalesce"],
        })
        self.assertEqual(response.status_code, 200)
        result = response.json()["results"][0]
        self.assertEqual(result["reported_absent_symptoms"][0]["symptom"], "Leaf lesions merge into larger dead areas")
        detail = self.client.get(f"/api/predictions/{response.json()['id']}")
        self.assertEqual(detail.status_code, 200)
        self.assertEqual(detail.json()["absent_symptom_ids"], ["lesions_coalesce"])
        self.assertEqual(self.client.get("/api/predictions/9999").status_code, 404)

    def test_same_symptom_cannot_be_both_present_and_absent(self) -> None:
        response = self.client.post("/api/predictions", json={
            "crop_id": "maize",
            "symptom_ids": ["stunting"],
            "absent_symptom_ids": ["stunting"],
        })
        self.assertEqual(response.status_code, 422)

    def test_knowledge_seed_is_idempotent(self) -> None:
        database.initialize_database()
        database.initialize_database()
        self.assertEqual(len(self.client.get("/api/problems?crop_id=maize").json()), 5)

    def test_knowledge_file_and_documented_sql_schema_are_valid(self) -> None:
        knowledge = load_knowledge()
        self.assertEqual(len(knowledge["sources"]), 3)
        self.assertEqual(len(knowledge["problems"]), 11)
        schema_path = Path(__file__).resolve().parents[2] / "database" / "schema.sql"
        with closing(sqlite3.connect(":memory:")) as connection:
            connection.executescript(schema_path.read_text(encoding="utf-8"))
            table_names = {
                row[0] for row in connection.execute(
                    "SELECT name FROM sqlite_master WHERE type='table'"
                )
            }
        self.assertTrue({"sources", "crops", "problems", "symptoms", "problem_symptoms"}.issubset(table_names))

    def test_knowledge_validator_rejects_duplicate_ids(self) -> None:
        knowledge = load_knowledge()
        knowledge["symptoms"].append(dict(knowledge["symptoms"][0]))
        with self.assertRaisesRegex(ValueError, "Duplicate IDs in symptoms"):
            validate_knowledge(knowledge)

    def test_existing_history_schema_is_migrated_without_losing_records(self) -> None:
        self.client_context.__exit__(None, None, None)
        with database.connection_scope() as connection:
            connection.execute("DROP TABLE prediction_history")
            connection.execute("""CREATE TABLE prediction_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT, crop_id TEXT NOT NULL,
                symptom_ids_json TEXT NOT NULL, notes TEXT, status TEXT NOT NULL,
                results_json TEXT NOT NULL, created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )""")
            connection.execute("""INSERT INTO prediction_history
                (crop_id, symptom_ids_json, notes, status, results_json)
                VALUES ('maize', '[\"stunting\"]', NULL, 'candidates_found', '[]')""")
        database.initialize_database()
        self.assertEqual(database.get_history_item(1)["symptom_ids"], ["stunting"])
        self.assertEqual(database.get_history_item(1)["absent_symptom_ids"], [])
        self.client_context = TestClient(app)
        self.client = self.client_context.__enter__()

    def test_empty_and_unsupported_observations_preserve_uncertainty(self) -> None:
        empty = self.client.post("/api/predictions", json={"crop_id": "maize"}).json()
        self.assertEqual(empty["status"], "insufficient_information")
        unsupported = self.client.post("/api/predictions", json={
            "crop_id": "wheat", "symptom_ids": ["elongated_brown_lesions"]
        }).json()
        self.assertEqual(unsupported["status"], "no_supported_match")
        self.assertEqual(unsupported["results"], [])

    def test_history_is_persisted_and_unknown_symptoms_are_rejected(self) -> None:
        self.client.post("/api/predictions", json={
            "crop_id": "maize", "symptom_ids": ["orange_leaf_pustules"]
        })
        history = self.client.get("/api/predictions/history").json()
        self.assertEqual(len(history), 1)
        self.assertEqual(history[0]["status"], "candidates_found")
        invalid = self.client.post("/api/predictions", json={
            "crop_id": "maize", "symptom_ids": ["not_a_real_symptom"]
        })
        self.assertEqual(invalid.status_code, 422)


if __name__ == "__main__":
    unittest.main()
