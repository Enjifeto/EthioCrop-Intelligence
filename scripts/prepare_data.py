"""Validate the source-controlled agricultural knowledge file without mutation."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from backend.app.knowledge import load_knowledge


def main() -> None:
    knowledge = load_knowledge()
    problem_count = len(knowledge["problems"])
    symptom_links = sum(len(problem["symptoms"]) for problem in knowledge["problems"])
    print("Knowledge base validation passed")
    print(f"Sources: {len(knowledge['sources'])}")
    print(f"Crops: {len(knowledge['crops'])}")
    print(f"Symptoms: {len(knowledge['symptoms'])}")
    print(f"Problems: {problem_count}")
    print(f"Problem-symptom evidence links: {symptom_links}")


if __name__ == "__main__":
    main()
