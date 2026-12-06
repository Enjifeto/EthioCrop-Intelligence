"""SQLite persistence for prediction request history."""

import json
import os
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Iterator

from .knowledge import CROPS, PROBLEMS, SOURCES, SYMPTOMS
from .schemas import PredictionInput

DEFAULT_PATH = Path(__file__).resolve().parents[2] / "ethiocrop.sqlite3"
DB_PATH = Path(os.environ.get("ETHIOCROP_DB_PATH", str(DEFAULT_PATH)))


def connect() -> sqlite3.Connection:
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


@contextmanager
def connection_scope() -> Iterator[sqlite3.Connection]:
    connection = connect()
    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def initialize_database() -> None:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with connection_scope() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS prediction_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                crop_id TEXT NOT NULL,
                symptom_ids_json TEXT NOT NULL,
                absent_symptom_ids_json TEXT NOT NULL DEFAULT '[]',
                notes TEXT,
                status TEXT NOT NULL,
                results_json TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)
        history_columns = {
            row["name"] for row in connection.execute("PRAGMA table_info(prediction_history)")
        }
        if "absent_symptom_ids_json" not in history_columns:
            connection.execute(
                "ALTER TABLE prediction_history ADD COLUMN absent_symptom_ids_json TEXT NOT NULL DEFAULT '[]'"
            )
        connection.executescript("""
            CREATE TABLE IF NOT EXISTS sources (
                id TEXT PRIMARY KEY,
                authors TEXT NOT NULL,
                year INTEGER NOT NULL,
                title TEXT NOT NULL,
                publisher TEXT NOT NULL,
                url TEXT NOT NULL,
                scope_note TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS crops (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL UNIQUE,
                evidence_scope TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS symptoms (
                id TEXT PRIMARY KEY,
                label TEXT NOT NULL UNIQUE
            );
            CREATE TABLE IF NOT EXISTS problems (
                id TEXT PRIMARY KEY,
                crop_id TEXT NOT NULL REFERENCES crops(id),
                name TEXT NOT NULL,
                description TEXT NOT NULL,
                source_id TEXT NOT NULL REFERENCES sources(id),
                source_pages TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS problem_symptoms (
                problem_id TEXT NOT NULL REFERENCES problems(id) ON DELETE CASCADE,
                symptom_id TEXT NOT NULL REFERENCES symptoms(id),
                evidence_note TEXT NOT NULL,
                PRIMARY KEY (problem_id, symptom_id)
            );
            CREATE TABLE IF NOT EXISTS recommendations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                problem_id TEXT NOT NULL REFERENCES problems(id),
                source_id TEXT NOT NULL REFERENCES sources(id),
                recommendation TEXT NOT NULL,
                scope_note TEXT NOT NULL
            );
            CREATE INDEX IF NOT EXISTS idx_problems_crop ON problems(crop_id);
            CREATE INDEX IF NOT EXISTS idx_problem_symptoms_symptom ON problem_symptoms(symptom_id);
            CREATE INDEX IF NOT EXISTS idx_history_created ON prediction_history(created_at);
        """)
        for source in SOURCES:
            connection.execute(
                """INSERT INTO sources
                   (id, authors, year, title, publisher, url, scope_note)
                   VALUES (?, ?, ?, ?, ?, ?, ?)
                   ON CONFLICT(id) DO UPDATE SET authors=excluded.authors, year=excluded.year,
                   title=excluded.title, publisher=excluded.publisher, url=excluded.url,
                   scope_note=excluded.scope_note""",
                (source["id"], source["authors"], source["year"], source["title"],
                 source["publisher"], source["url"], source["scope_note"]),
            )
        for crop in CROPS:
            connection.execute(
                """INSERT INTO crops (id, name, evidence_scope) VALUES (?, ?, ?)
                   ON CONFLICT(id) DO UPDATE SET name=excluded.name,
                   evidence_scope=excluded.evidence_scope""",
                (crop["id"], crop["name"], crop["evidence_scope"]),
            )
        for symptom in SYMPTOMS:
            connection.execute(
                """INSERT INTO symptoms (id, label) VALUES (?, ?)
                   ON CONFLICT(id) DO UPDATE SET label=excluded.label""",
                (symptom["id"], symptom["label"]),
            )
        for problem in PROBLEMS:
            connection.execute(
                """INSERT INTO problems
                   (id, crop_id, name, description, source_id, source_pages)
                   VALUES (?, ?, ?, ?, ?, ?)
                   ON CONFLICT(id) DO UPDATE SET crop_id=excluded.crop_id, name=excluded.name,
                   description=excluded.description, source_id=excluded.source_id,
                   source_pages=excluded.source_pages""",
                (problem["id"], problem["crop_id"], problem["name"],
                 problem["description"], problem["source_id"], problem["source_pages"]),
            )
            connection.execute("DELETE FROM problem_symptoms WHERE problem_id = ?", (problem["id"],))
            for relation in problem["symptoms"]:
                connection.execute(
                    """INSERT OR REPLACE INTO problem_symptoms
                       (problem_id, symptom_id, evidence_note) VALUES (?, ?, ?)""",
                    (problem["id"], relation["symptom_id"], relation["evidence_note"]),
                )


def list_crops() -> list[dict[str, str]]:
    with connection_scope() as connection:
        rows = connection.execute(
            "SELECT id, name, evidence_scope FROM crops ORDER BY name"
        ).fetchall()
    return [dict(row) for row in rows]


def list_symptoms(crop_id: str) -> list[dict[str, str]]:
    with connection_scope() as connection:
        rows = connection.execute(
            """SELECT DISTINCT s.id, s.label FROM symptoms s
               JOIN problem_symptoms ps ON ps.symptom_id = s.id
               JOIN problems p ON p.id = ps.problem_id
               WHERE p.crop_id = ? ORDER BY s.label""", (crop_id,)
        ).fetchall()
    return [dict(row) for row in rows]


def list_all_symptom_ids() -> set[str]:
    with connection_scope() as connection:
        rows = connection.execute("SELECT id FROM symptoms").fetchall()
    return {row["id"] for row in rows}


def list_problems(crop_id: str | None = None) -> list[dict[str, Any]]:
    with connection_scope() as connection:
        if crop_id:
            problem_rows = connection.execute(
                "SELECT p.*, s.title AS source_title, s.url AS source_url "
                "FROM problems p JOIN sources s ON s.id=p.source_id "
                "WHERE p.crop_id=? ORDER BY p.name", (crop_id,)
            ).fetchall()
        else:
            problem_rows = connection.execute(
                "SELECT p.*, s.title AS source_title, s.url AS source_url "
                "FROM problems p JOIN sources s ON s.id=p.source_id ORDER BY p.name"
            ).fetchall()
        results = []
        for row in problem_rows:
            record = dict(row)
            record["symptoms"] = _problem_symptoms(connection, record["id"])
            results.append(record)
    return results


def get_problem(problem_id: str) -> dict[str, Any] | None:
    with connection_scope() as connection:
        row = connection.execute(
            "SELECT p.*, s.title AS source_title, s.url AS source_url "
            "FROM problems p JOIN sources s ON s.id=p.source_id WHERE p.id=?",
            (problem_id,),
        ).fetchone()
        if row is None:
            return None
        record = dict(row)
        record["symptoms"] = _problem_symptoms(connection, problem_id)
    return record


def _problem_symptoms(connection: sqlite3.Connection, problem_id: str) -> list[dict[str, str]]:
    rows = connection.execute(
        """SELECT s.id, s.label, ps.evidence_note FROM problem_symptoms ps
           JOIN symptoms s ON s.id=ps.symptom_id WHERE ps.problem_id=? ORDER BY s.label""",
        (problem_id,),
    ).fetchall()
    return [dict(row) for row in rows]


def save_prediction(payload: PredictionInput, result: dict[str, Any]) -> int:
    with connection_scope() as connection:
        cursor = connection.execute(
            """INSERT INTO prediction_history
               (crop_id, symptom_ids_json, absent_symptom_ids_json, notes, status, results_json)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (payload.crop_id, json.dumps(payload.symptom_ids),
             json.dumps(payload.absent_symptom_ids), payload.notes,
             result["status"], json.dumps(result["results"])),
        )
        return int(cursor.lastrowid)


def list_history(limit: int) -> list[dict[str, object]]:
    with connection_scope() as connection:
        rows = connection.execute(
            "SELECT id, crop_id, symptom_ids_json, absent_symptom_ids_json, status, results_json, created_at "
            "FROM prediction_history ORDER BY id DESC LIMIT ?", (limit,)
        ).fetchall()
    return [{
        "id": row["id"], "crop_id": row["crop_id"],
        "symptom_ids": json.loads(row["symptom_ids_json"]),
        "absent_symptom_ids": json.loads(row["absent_symptom_ids_json"]),
        "status": row["status"], "results": json.loads(row["results_json"]),
        "created_at": row["created_at"],
    } for row in rows]


def get_history_item(prediction_id: int) -> dict[str, object] | None:
    with connection_scope() as connection:
        row = connection.execute(
            "SELECT id, crop_id, symptom_ids_json, absent_symptom_ids_json, status, results_json, created_at "
            "FROM prediction_history WHERE id=?", (prediction_id,)
        ).fetchone()
    if row is None:
        return None
    return {
        "id": row["id"], "crop_id": row["crop_id"],
        "symptom_ids": json.loads(row["symptom_ids_json"]),
        "absent_symptom_ids": json.loads(row["absent_symptom_ids_json"]),
        "status": row["status"], "results": json.loads(row["results_json"]),
        "created_at": row["created_at"],
    }
