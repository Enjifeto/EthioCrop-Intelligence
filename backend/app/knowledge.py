"""Load and validate the reviewed, version-controlled starter knowledge data."""

import json
from pathlib import Path
from typing import Any

KNOWLEDGE_PATH = Path(__file__).resolve().parents[2] / "data" / "knowledge_base" / "maize.json"


def load_knowledge() -> dict[str, list[dict[str, Any]]]:
    with KNOWLEDGE_PATH.open(encoding="utf-8") as source_file:
        knowledge = json.load(source_file)
    symptom_ids = {item["id"] for item in knowledge["symptoms"]}
    problem_ids = set()
    for problem in knowledge["problems"]:
        if problem["id"] in problem_ids:
            raise ValueError(f"Duplicate problem ID: {problem['id']}")
        problem_ids.add(problem["id"])
        if problem["crop_id"] not in {crop["id"] for crop in knowledge["crops"]}:
            raise ValueError(f"Unknown crop for problem {problem['id']}")
        if problem["source_id"] not in {source["id"] for source in knowledge["sources"]}:
            raise ValueError(f"Unknown source for problem {problem['id']}")
        for relation in problem["symptoms"]:
            if relation["symptom_id"] not in symptom_ids:
                raise ValueError(f"Unknown symptom for problem {problem['id']}")
    return knowledge


KNOWLEDGE = load_knowledge()
CROPS = KNOWLEDGE["crops"]
SYMPTOMS = KNOWLEDGE["symptoms"]
PROBLEMS = KNOWLEDGE["problems"]
SOURCES = KNOWLEDGE["sources"]
