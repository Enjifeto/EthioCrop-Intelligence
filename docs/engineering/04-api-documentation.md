# API documentation — v0.1

All endpoints use the same origin as the served frontend. FastAPI provides an interactive OpenAPI page at `/docs`.

| Method | Path | Purpose |
|---|---|---|
| GET | `/api/health` | Service status |
| GET | `/api/crops` | Candidate crops and evidence coverage |
| GET | `/api/problems?crop_id=maize` | Encoded candidate problems; optional crop filter |
| GET | `/api/problems/{problem_id}` | Problem details, symptom evidence, and source metadata |
| GET | `/api/symptoms?crop_id=maize` | Symptom IDs and labels currently encoded for a crop |
| POST | `/api/predictions` | Rank supported candidates and persist the result |
| GET | `/api/predictions/history?limit=20` | Most recent local checks; limit 1–100 |
| GET | `/api/predictions/{prediction_id}` | Retrieve a saved check by ID |

Prediction request:

```json
{"crop_id":"maize","symptom_ids":["elongated_brown_lesions"],"absent_symptom_ids":[],"notes":null}
```

The response contains an ID, status, plain-language message, ranked matches, source metadata, matched and explicitly reported absent evidence, limitations, and next steps. Unselected symptoms remain unknown. `match_count` counts matched symptom terms; it is not a probability. Empty observed-symptom input returns `insufficient_information`. A crop without encoded symptom evidence returns `no_supported_match`. Unknown crop IDs return 404; unknown symptom IDs or a symptom listed as both observed and absent return 422.
