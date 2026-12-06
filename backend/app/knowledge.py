"""Load and validate the reviewed, version-controlled starter knowledge data."""

import json
from pathlib import Path
from typing import Any

KNOWLEDGE_DIRECTORY = Path(__file__).resolve().parents[2] / "data" / "knowledge_base"


def load_knowledge() -> dict[str, list[dict[str, Any]]]:
    knowledge: dict[str, list[dict[str, Any]]] = {
        "sources": [], "crops": [], "symptoms": [], "problems": []
    }
    knowledge_paths = sorted(KNOWLEDGE_DIRECTORY.glob("*.json"))
    if not knowledge_paths:
        raise ValueError(f"No knowledge JSON files found in {KNOWLEDGE_DIRECTORY}")
    for path in knowledge_paths:
        with path.open(encoding="utf-8") as source_file:
            crop_knowledge = json.load(source_file)
        for collection_name in knowledge:
            knowledge[collection_name].extend(crop_knowledge[collection_name])
    return validate_knowledge(knowledge)


def validate_knowledge(knowledge: dict[str, list[dict[str, Any]]]) -> dict[str, list[dict[str, Any]]]:
    for collection_name in ("sources", "crops", "symptoms", "problems"):
        records = knowledge[collection_name]
        ids = [record["id"] for record in records]
        if len(ids) != len(set(ids)):
            raise ValueError(f"Duplicate IDs in {collection_name}")
    symptom_ids = {item["id"] for item in knowledge["symptoms"]}
    crop_ids = {item["id"] for item in knowledge["crops"]}
    source_ids = {item["id"] for item in knowledge["sources"]}
    for problem in knowledge["problems"]:
        if problem["crop_id"] not in crop_ids:
            raise ValueError(f"Unknown crop for problem {problem['id']}")
        if problem["source_id"] not in source_ids:
            raise ValueError(f"Unknown source for problem {problem['id']}")
        linked_symptoms = [relation["symptom_id"] for relation in problem["symptoms"]]
        if not linked_symptoms or len(linked_symptoms) != len(set(linked_symptoms)):
            raise ValueError(f"Problem {problem['id']} must have unique symptom evidence links")
        for relation in problem["symptoms"]:
            if relation["symptom_id"] not in symptom_ids:
                raise ValueError(f"Unknown symptom for problem {problem['id']}")
            if not relation["evidence_note"].strip():
                raise ValueError(f"Missing evidence note for problem {problem['id']}")
    return knowledge


KNOWLEDGE = load_knowledge()
CROPS = KNOWLEDGE["crops"]
SYMPTOMS = KNOWLEDGE["symptoms"]
PROBLEMS = KNOWLEDGE["problems"]
SOURCES = KNOWLEDGE["sources"]
