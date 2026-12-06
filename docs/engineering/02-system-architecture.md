# System architecture — first runnable slice

The browser page in `frontend/index.html` sends same-origin JSON requests to FastAPI. Routes validate the crop and symptom IDs, call the separate overlap-ranking service, write each request/result to SQLite, and return a structured explanation. `data/knowledge_base/maize.json` is the source-controlled knowledge input; startup validates and seeds normalized SQLite source, crop, problem, symptom, and relationship tables. No weather service or external dataset is called.

```text
Browser form → FastAPI routes → input schema → ranking service → SQLite knowledge
                                      └──────────────→ SQLite history
Browser results ← JSON response (matches + limits + next steps)
```

The first evidence set encodes selected maize symptoms from the Ethiopia-focused QPM extension manual, source R18. Wheat and teff are visible as intended candidate crops but return an explicit no-supported-match status until their symptom evidence has been reviewed and encoded. Explicitly reported absent symptoms appear as context; unchecked symptoms remain unknown.

## Runtime components

- `main.py`: HTTP routing and application lifespan.
- `schemas.py`: input validation and response shape.
- `data/knowledge_base/maize.json`: reviewed crop, symptom, problem, and source associations; `knowledge.py` validates the file.
- `reasoning.py`: deterministic symptom-overlap ranking; no probability output.
- `database.py`: SQLite knowledge repositories, idempotent seed, and prediction history persistence.
- `frontend/index.html`: responsive form, result rendering, and history display.

For the prototype, SQLite creates its knowledge and history tables on application startup. It is easy to run locally and needs no separate server. Formal schema migrations are still needed before production use.
