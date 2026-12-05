"""SQLite persistence for prediction request history."""

import json
import os
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Iterator

from .schemas import PredictionInput

DEFAULT_PATH = Path(__file__).resolve().parents[2] / "ethiocrop.sqlite3"
DB_PATH = Path(os.environ.get("ETHIOCROP_DB_PATH", str(DEFAULT_PATH)))


def connect() -> sqlite3.Connection:
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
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
                notes TEXT,
                status TEXT NOT NULL,
                results_json TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_prediction(payload: PredictionInput, result: dict[str, Any]) -> int:
    with connection_scope() as connection:
        cursor = connection.execute(
            """INSERT INTO prediction_history
               (crop_id, symptom_ids_json, notes, status, results_json)
               VALUES (?, ?, ?, ?, ?)""",
            (payload.crop_id, json.dumps(payload.symptom_ids), payload.notes,
             result["status"], json.dumps(result["results"])),
        )
        return int(cursor.lastrowid)


def list_history(limit: int) -> list[dict[str, object]]:
    with connection_scope() as connection:
        rows = connection.execute(
            "SELECT id, crop_id, symptom_ids_json, status, results_json, created_at "
            "FROM prediction_history ORDER BY id DESC LIMIT ?", (limit,)
        ).fetchall()
    return [{
        "id": row["id"], "crop_id": row["crop_id"],
        "symptom_ids": json.loads(row["symptom_ids_json"]),
        "status": row["status"], "results": json.loads(row["results_json"]),
        "created_at": row["created_at"],
    } for row in rows]
