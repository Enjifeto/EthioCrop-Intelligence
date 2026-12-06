# EthioCrop Intelligence

EthioCrop Intelligence is a research prototype for helping users investigate crop health observations in Ethiopia. It compares reported symptoms with a small, cited knowledge base and returns candidate problems, matched evidence, uncertainty, and practical next investigation steps. It is not a diagnostic service.

## Current working slice

- Responsive browser interface for entering crop observations.
- FastAPI endpoints for health, crops, problems, symptoms, predictions, and history detail.
- A transparent symptom-overlap baseline for five maize problem candidates, sourced to an Ethiopian extension manual (R18 in the source register).
- A source-controlled evidence file at `data/knowledge_base/maize.json`, validated and seeded into SQLite tables for crops, problems, symptoms, sources, and problem-symptom evidence. Prediction history is also stored in SQLite.
- Users can state that a symptom was seen, not seen, or are unsure. Unselected symptoms remain unknown.
- Wheat and teff are listed as future candidate crops, but their symptom knowledge is not encoded yet.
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

The tests check API responses, source-linked ranking, insufficient evidence, explicit missing symptoms, input validation, database migration and seeding. The knowledge validator checks the structured evidence file. These checks do not measure agricultural diagnostic accuracy or field usefulness.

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

Current symptom descriptions are based on one 2017 Ethiopian QPM extension manual and are not validated against field observations. The ranking is a count of matching symptom terms, not a model confidence score. Similar diseases can share symptoms, and the evidence set is incomplete. Next work is to review authoritative symptom and safe referral guidance for each condition, involve local agricultural expertise, then expand the knowledge set and evaluate cases before considering supervised models.
