# System architecture — first runnable slice

The browser page in `frontend/index.html` sends same-origin JSON requests to FastAPI. Routes validate the crop and symptom IDs, call the separate overlap-ranking service, write each request/result to SQLite, and return a structured explanation. Crop-grouped files in `data/knowledge_base/` are the source-controlled knowledge input; startup validates and seeds normalized SQLite source, crop, problem, symptom, and relationship tables. No weather service or external dataset is called.

```text
Browser form → FastAPI routes → input schema → ranking service → SQLite knowledge
                                      └──────────────→ SQLite history
Browser results ← JSON response (matches + limits + next steps)
```

The evidence set encodes selected maize symptoms from the Ethiopia-focused QPM extension manual (R18), selected wheat symptoms from a Ministry project report scoped to Oromia (R19), and selected teff symptoms from an Ethiopian disease review (R16). Explicitly reported absent symptoms appear as context; unchecked symptoms remain unknown. This source mix does not provide nationwide or seasonal validation.

## Runtime components

- `main.py`: HTTP routing and application lifespan.
- `schemas.py`: input validation and response shape.
- `data/knowledge_base/*.json`: crop-grouped symptom, problem, and source associations; `knowledge.py` validates and combines the files.
- `reasoning.py`: deterministic symptom-overlap ranking; no probability output.
- `database.py`: SQLite knowledge repositories, idempotent seed, and prediction history persistence.
- `frontend/index.html`: responsive form, result rendering, and history display.

For the prototype, SQLite creates its knowledge and history tables on application startup. It is easy to run locally and needs no separate server. Formal schema migrations are still needed before production use.
