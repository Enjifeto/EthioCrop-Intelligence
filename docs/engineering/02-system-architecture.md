# System architecture — first runnable slice

The browser page in `frontend/index.html` sends same-origin JSON requests to FastAPI. Routes validate the crop and symptom IDs, call the separate overlap-ranking service, write each request/result to SQLite, and return a structured explanation. `knowledge.py` contains the small source-linked evidence set. No weather service or external dataset is called.

```text
Browser form → FastAPI routes → input schema → ranking service → cited knowledge
                                      └──────────────→ SQLite history
Browser results ← JSON response (matches + limits + next steps)
```

The first evidence set encodes selected maize symptoms from the Ethiopia-focused QPM extension manual, source R18. Wheat and teff are visible as intended candidate crops but return an explicit no-supported-match status until their symptom evidence has been reviewed and encoded. This prevents a silent fallback to unrelated evidence.

## Runtime components

- `main.py`: HTTP routing and application lifespan.
- `schemas.py`: input validation and response shape.
- `knowledge.py`: crop, symptom, problem, and source associations.
- `reasoning.py`: deterministic symptom-overlap ranking; no probability output.
- `database.py`: local SQLite history persistence.
- `frontend/index.html`: responsive form, result rendering, and history display.

For the prototype, SQLite initializes its single history table on application startup. It is easy to run locally and needs no separate server. Future knowledge tables and migrations should replace the current in-code knowledge module before production use.
