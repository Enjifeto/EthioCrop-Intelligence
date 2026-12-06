# EthioCrop Intelligence

EthioCrop Intelligence is a research prototype for helping users investigate crop health observations in Ethiopia. It compares reported symptoms with a small, cited knowledge base and returns candidate problems, matched evidence, uncertainty, and practical next investigation steps. It is not a diagnostic service.

## Current working slice

- Responsive browser interface for entering crop observations.
- FastAPI endpoints for health, crops, problems, symptoms, predictions, and history detail.
- A transparent symptom-overlap baseline for 11 selected conditions across maize, wheat, and teff, with symptom claims linked to sources R16, R18, or R19.
- Source-controlled crop evidence files in `data/knowledge_base/`, validated and seeded into SQLite tables for crops, problems, symptoms, sources, and problem-symptom evidence. Prediction history is also stored in SQLite.
- Users can state that a symptom was seen, not seen, or are unsure. Unselected symptoms remain unknown.
- The wheat evidence uses an Oromia project report; teff evidence uses an Ethiopian disease review. These do not represent all production regions or seasons.
- No trained ML model, measured accuracy, calibrated probability, pesticide prescription, or claim of national validation.

## Technology

Python 3.10+, FastAPI, Uvicorn, Pydantic, SQLite, and plain HTML/CSS/JavaScript. This prototype uses simple symptom overlap because verified, representative labeled training data is not yet available. The API documents its uncertainty and exposes the evidence record for each result.

## Run on Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn backend.app.main:app --reload
```

Open <http://127.0.0.1:8000>. Interactive API documentation is at <http://127.0.0.1:8000/docs>.

## Verify

```powershell
python -m unittest discover -s backend/tests -v
python scripts/prepare_data.py
node --check frontend/app.js
```

The tests check API responses, source-linked ranking, insufficient evidence, explicit missing symptoms, input validation, database migration/seeding, and evaluation-metric behavior. The knowledge validator checks the structured evidence files. These checks do not measure agricultural diagnostic accuracy or field usefulness.

## Expert case evaluation

`data/samples/expert_case_template.csv` contains headers only. Do not treat software-test fixtures as agricultural cases. When permissioned, de-identified, expert-adjudicated cases are available, evaluate the reserved holdout split with:

```powershell
python ai/evaluation/evaluate_cases.py --cases data/processed/expert_cases.csv
```

The evaluator reports top-1/top-3 hit rates, coverage, selective accuracy, per-class metrics, and a confusion matrix. Without adjudicated holdout cases, it returns `not_evaluated` with null metrics.

## Data and local storage

Original datasets belong under `data/raw/` and are excluded from Git. The SQLite file is created as `backend/ethiocrop.sqlite3`; set `ETHIOCROP_DB_PATH` to change its location. No external weather, location, or soil data is fetched or fabricated. Prediction notes and selected symptoms are stored in the local history database; do not enter personal identifiers.

## Project structure

- `backend/app/`: API routes, schemas, knowledge validation, symptom ranking, and SQLite persistence.
- `backend/tests/`: endpoint and reasoning behavior checks.
- `database/`: SQLite relational schema.
- `data/knowledge_base/`: structured, source-linked agricultural evidence; `data/` also holds pipeline areas and the data dictionary.
- `docs/research/`: project scope, problem analysis, literature, questions, and method.
- `docs/engineering/`, `docs/ai/`: system and methodology documentation.
- `docs/presentation/references.md`: traceable source register.
- `frontend/`: responsive single-page interface and its API client script.

## Limitations and next work

Current symptom descriptions come from three sources with different scopes: a 2017 Ethiopian QPM maize manual, a wheat project report for Oromia, and a teff disease review. They have not been validated against cases. The ranking is a count of matching symptom terms, not a model confidence score. Similar diseases can share symptoms, and evidence is incomplete. The candidate Holeta wheat image dataset has not been downloaded; its public records differ in archive size, camera metadata, and distribution terms ([provenance review](docs/research/07-holeta-wheat-dataset-audit.md)). Next work is to review condition mappings with local agricultural experts and gather expert-labelled cases before claiming diagnostic performance or considering supervised models.
