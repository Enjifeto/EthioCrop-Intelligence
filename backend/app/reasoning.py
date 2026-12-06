"""Transparent evidence overlap ranking; this does not estimate probability."""

from .database import list_problems


def rank_problems(
    crop_id: str,
    observed_symptoms: list[str],
    absent_symptoms: list[str] | None = None,
) -> dict[str, object]:
    observed = set(observed_symptoms)
    reported_absent = set(absent_symptoms or [])
    candidates = []
    for problem in list_problems(crop_id):
        symptom_by_id = {item["id"]: item for item in problem["symptoms"]}
        matched_ids = observed.intersection(symptom_by_id)
        absent_ids = reported_absent.intersection(symptom_by_id)
        if not matched_ids:
            continue
        candidates.append({
            "problem_id": problem["id"],
            "name": problem["name"],
            "description": problem["description"],
            "matched_symptoms": [
                symptom_by_id[item]["label"] for item in sorted(matched_ids)
            ],
            "supporting_evidence": [
                {
                    "symptom": symptom_by_id[item]["label"],
                    "note": symptom_by_id[item]["evidence_note"],
                }
                for item in sorted(matched_ids)
            ],
            "reported_absent_symptoms": [
                {
                    "symptom": symptom_by_id[item]["label"],
                    "note": symptom_by_id[item]["evidence_note"],
                }
                for item in sorted(absent_ids)
            ],
            "match_count": len(matched_ids),
            "source": {
                "id": problem["source_id"],
                "title": problem["source_title"],
                "pages": problem["source_pages"],
                "url": problem["source_url"],
            },
        })
    candidates.sort(key=lambda item: (-int(item["match_count"]), str(item["name"])))

    if not observed:
        status = "insufficient_information"
        message = (
            "Select one or more symptoms you observed. Symptoms marked not observed "
            "do not identify a problem on their own."
        )
    elif not candidates:
        status = "no_supported_match"
        message = (
            "No currently encoded problem matches the observed symptoms. "
            "Ask an agricultural expert to assess the crop."
        )
    else:
        status = "candidates_found"
        message = (
            "These are evidence overlaps to investigate, not diagnoses. "
            "Similar problems may share symptoms."
        )

    return {
        "status": status,
        "message": message,
        "results": candidates,
        "limitations": [
            "The ranking uses selected symptoms from an Ethiopian maize manual (R18), "
            "an Oromia wheat project report (R19), and a teff disease review (R16); "
            "it has not been validated against field cases.",
            "A match count is not a probability and cannot confirm a disease.",
            "The evidence set is small and geographically uneven; it does not establish "
            "prevalence or coverage across Ethiopian varieties and regions.",
            "A symptom marked not observed is shown as reported context; unselected "
            "symptoms remain unknown.",
        ],
        "next_steps": [
            "Record when symptoms began and whether they are spreading across plants.",
            "Photograph the whole plant and close views of affected leaves for an extension worker.",
            "Consult a local agricultural expert before taking disease-control action.",
        ],
    }
