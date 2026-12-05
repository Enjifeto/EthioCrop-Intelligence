# Database design — prototype

The current implementation uses a local SQLite `prediction_history` table:

| Column | Type | Meaning |
|---|---|---|
| id | INTEGER PRIMARY KEY | Prediction record ID |
| crop_id | TEXT NOT NULL | Crop identifier submitted by the user |
| symptom_ids_json | TEXT NOT NULL | JSON list of observed symptom IDs |
| notes | TEXT | Optional short user note |
| status | TEXT NOT NULL | `candidates_found`, `insufficient_information`, or `no_supported_match` |
| results_json | TEXT NOT NULL | JSON snapshot of candidates, matches, and source details |
| created_at | TEXT NOT NULL | SQLite UTC timestamp |

The current reviewed knowledge base is held in Python constants (`knowledge.py`) so source descriptions stay easy to audit while the evidence set is small. The future normalized design should add `crops`, `problems`, `symptoms`, `problem_symptoms`, `sources`, `recommendations`, and `prediction_results`, with foreign keys from problem-symptom/source links and prediction results. Adopt migrations before multi-user deployment. The current prototype is local-only, and notes/history are not designed for personally identifying data.
