"""Transparent symptom overlap ranking; intentionally not a probability model."""

from .knowledge import PROBLEMS


def rank_problems(crop_id: str, observed_symptoms: list[str]) -> dict[str, object]:
    observed = set(observed_symptoms)
    candidates = []
    for problem in PROBLEMS:
        if problem["crop_id"] != crop_id:
            continue
        supported = sorted(observed.intersection(problem["symptoms"]))
        if supported:
            symptom_labels = [
                symptom_id.replace("_", " ") for symptom_id in supported
            ]
            candidates.append({
                "problem_id": problem["id"],
                "name": problem["name"],
                "matched_symptoms": symptom_labels,
                "evidence_note": problem["evidence_note"],
                "source": problem["source"],
                "match_count": len(supported),
            })
    candidates.sort(key=lambda item: (-int(item["match_count"]), str(item["name"])))
    if not observed:
        status = "insufficient_information"
        message = "Select one or more observed symptoms to compare with the evidence base."
    elif not candidates:
        status = "no_supported_match"
        message = "No currently encoded maize problem matches the selected symptoms. Ask an agricultural expert to assess the crop."
    else:
        status = "candidates_found"
        message = "These are symptom overlaps for investigation, not diagnoses. Similar problems may share symptoms."
    return {
        "status": status,
        "message": message,
        "results": candidates,
        "limitations": [
            "Ranking counts matches to a small, 2017 Ethiopian QPM extension manual (R18); it has not been clinically or field validated.",
            "A symptom match is not a probability or confidence estimate and cannot confirm a disease.",
            "This first symptom set covers selected maize conditions only; wheat and teff evidence has not yet been encoded.",
        ],
        "next_steps": [
            "Record when symptoms began and whether they are spreading across plants.",
            "Photograph the whole plant and close views of affected leaves for an extension worker.",
            "Consult a local agricultural expert before taking disease-control action.",
        ],
    }
