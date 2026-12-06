# Persistent project instructions

- Keep this a research prototype; never imply diagnosis, national coverage, or validated accuracy without evidence.
- Tie each agricultural claim to a source in `docs/presentation/references.md`; distinguish source-backed facts, assumptions, and project evaluation results.
- Unknown observations are not negative findings. Never fabricate environmental inputs.
- Keep prediction logic separate from API routes and keep SQLite access in `backend/app/database.py`.
- Treat `data/knowledge_base/*.json` as the reviewed source-of-truth seed; validate it with `python scripts/prepare_data.py`.
- The current ranking is symptom overlap only. Do not call its score confidence or probability.
- Track only explicitly reported present / absent observations; unselected observations remain unknown.
- Do not add pesticide rates or treatment schedules without current, locally applicable reviewed sources.
- Preserve originals under `data/raw/`; do not overwrite or commit them.
- Use small, readable modules and type hints for Python interfaces.
- Before claiming a milestone works, run the relevant unittest suite and start the API at least once.
- Update README and engineering / AI documentation when behavior or design changes.
- Store local prediction history only; do not request personally identifying farmer details.
