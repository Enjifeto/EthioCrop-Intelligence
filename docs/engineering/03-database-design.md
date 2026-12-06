# Database design — prototype

The local SQLite database stores normalized source and knowledge records alongside prediction history. `database/schema.sql` documents the schema; startup validates and seeds the crop-grouped JSON files in `data/knowledge_base/` idempotently.

| Table | Purpose |
|---|---|
| sources | Citation metadata and evidence scope |
| crops | Crop identifiers and evidence coverage |
| problems | Source-linked candidate agricultural problems |
| symptoms | Canonical symptom IDs and user-facing labels |
| problem_symptoms | Problem-symptom links and claim-specific evidence notes |
| recommendations | Reserved for reviewed, sourced guidance; currently empty |
| prediction_history | User inputs and result snapshots |

The prediction history table:

| Column | Type | Meaning |
|---|---|---|
| id | INTEGER PRIMARY KEY | Prediction record ID |
| crop_id | TEXT NOT NULL | Crop identifier submitted by the user |
| symptom_ids_json | TEXT NOT NULL | JSON list of observed symptom IDs |
| absent_symptom_ids_json | TEXT NOT NULL | Explicitly reported absent symptom IDs; all others remain unknown |
| notes | TEXT | Optional short user note |
| status | TEXT NOT NULL | `candidates_found`, `insufficient_information`, or `no_supported_match` |
| results_json | TEXT NOT NULL | JSON snapshot of candidates, matches, and source details |
| created_at | TEXT NOT NULL | SQLite UTC timestamp |

The structured JSON is the editable source of truth and runtime tables are refreshed from it on startup. Seeding updates known IDs and does not erase prediction history. Adopt formal migrations before multi-user deployment. The current prototype is local-only, and notes/history are not designed for personally identifying data.
