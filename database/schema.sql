PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS sources (
    id TEXT PRIMARY KEY, authors TEXT NOT NULL, year INTEGER NOT NULL,
    title TEXT NOT NULL, publisher TEXT NOT NULL, url TEXT NOT NULL, scope_note TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS crops (
    id TEXT PRIMARY KEY, name TEXT NOT NULL UNIQUE, evidence_scope TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS symptoms (
    id TEXT PRIMARY KEY, label TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS problems (
    id TEXT PRIMARY KEY, crop_id TEXT NOT NULL REFERENCES crops(id),
    name TEXT NOT NULL, description TEXT NOT NULL,
    source_id TEXT NOT NULL REFERENCES sources(id), source_pages TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS problem_symptoms (
    problem_id TEXT NOT NULL REFERENCES problems(id) ON DELETE CASCADE,
    symptom_id TEXT NOT NULL REFERENCES symptoms(id), evidence_note TEXT NOT NULL,
    PRIMARY KEY (problem_id, symptom_id)
);
CREATE TABLE IF NOT EXISTS recommendations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    problem_id TEXT NOT NULL REFERENCES problems(id),
    source_id TEXT NOT NULL REFERENCES sources(id),
    recommendation TEXT NOT NULL, scope_note TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS prediction_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT, crop_id TEXT NOT NULL,
    symptom_ids_json TEXT NOT NULL,
    absent_symptom_ids_json TEXT NOT NULL DEFAULT '[]', notes TEXT,
    status TEXT NOT NULL, results_json TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_problems_crop ON problems(crop_id);
CREATE INDEX IF NOT EXISTS idx_problem_symptoms_symptom ON problem_symptoms(symptom_id);
CREATE INDEX IF NOT EXISTS idx_history_created ON prediction_history(created_at);
