# Project defense outline - current prototype

## Problem

Farmers and extension workers observe symptoms, while similar visible symptoms may have different causes. A useful decision-support prototype should organize those observations, show the evidence behind a short list of possibilities, and make uncertainty clear.

## Objective

Implement and evaluate a small, explainable workflow for investigating selected symptoms across maize, wheat, and teff using traceable Ethiopian references.

## Method and architecture

The prototype uses a structured symptom-to-problem knowledge base, not a trained machine-learning model. A deterministic overlap baseline ranks candidates by the count of reported symptom matches. The web page calls a FastAPI service; SQLite stores source and knowledge entities plus prediction history. Every candidate shows its matched evidence and citation.

## Demonstration

1. Select maize, wheat, or teff and review the evidence scope shown for that crop.
2. Mark observations as seen, not seen, or unsure.
3. Review ranked symptom overlaps and the cited pages.
4. Review limitations and suggested expert-investigation steps.
5. Reopen a recent saved check from history.

## Evaluation completed

Fourteen automated software tests cover endpoint responses, validation, uncertainty behavior, source detail, absent observations, database migration/repeatable seeding, and evaluator behavior. The structured knowledge validator reports three sources, three crops, 17 symptom labels, 11 problem records, and 18 evidence links. The local API and frontend assets were smoke-checked.

These checks do not measure agricultural diagnostic accuracy, calibration, or farmer usefulness. No model-performance result is claimed.

## Limitations and next research

- Eleven selected conditions and 17 symptom labels are encoded from three sources: five maize conditions, three wheat conditions, and three teff conditions.
- Wheat symptom claims use a project report scoped to Oromia; teff claims use a literature review. No crop has been validated against an expert-labelled diagnostic case set.
- There is no expert-annotated case set, environmental integration, image diagnosis, or validated treatment recommendation.
- Future evaluation should involve agricultural experts and geographically appropriate observations, define a safe referral policy, and assess false negatives and class-level behavior before expansion.
