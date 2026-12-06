# Local prototype deployment

## Requirements

- Python 3.10 or newer
- Network access for the first dependency install

## Windows PowerShell

From the repository root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000`. The SQLite database is initialized from the JSON files in `data/knowledge_base/` at startup. Set `ETHIOCROP_DB_PATH` to choose another database path. The API documentation is at `/docs`.

## Verification

```powershell
python -m unittest discover -s backend/tests -v
python scripts/prepare_data.py
node --check frontend/app.js
python ai/evaluation/evaluate_cases.py --cases data/samples/expert_case_template.csv
```

## Deployment boundary

This is a local classroom prototype. It has no authentication, authorization, backup, multi-user isolation, formal migration framework, or operational monitoring. Do not expose it publicly or store identifying farmer data. Add those controls and independent agricultural review before any real farmer-facing deployment.
