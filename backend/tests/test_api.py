"""Endpoint and ranking checks for the first prototype."""

import tempfile
import unittest
from pathlib import Path

from fastapi.testclient import TestClient

from backend.app import database
from backend.app.main import app


class PrototypeApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        database.DB_PATH = Path(self.temp_dir.name) / "test.sqlite3"
        self.client_context = TestClient(app)
        self.client = self.client_context.__enter__()

    def tearDown(self) -> None:
        self.client_context.__exit__(None, None, None)
        self.temp_dir.cleanup()

    def test_health_and_crop_list(self) -> None:
        self.assertEqual(self.client.get("/api/health").json()["status"], "ok")
        crops = self.client.get("/api/crops").json()
        self.assertEqual([crop["id"] for crop in crops], ["maize", "wheat", "teff"])

    def test_symptom_match_returns_source_and_is_not_probability(self) -> None:
        response = self.client.post("/api/predictions", json={
            "crop_id": "maize", "symptom_ids": ["elongated_brown_lesions"]
        })
        self.assertEqual(response.status_code, 200)
        body = response.json()
        self.assertEqual(body["results"][0]["name"], "Turcicum leaf blight")
        self.assertEqual(body["results"][0]["source"], "R18, pp. 23")
        self.assertIn("not a probability", body["limitations"][1])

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
