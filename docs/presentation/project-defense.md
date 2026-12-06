# Project defense outline - current prototype

## Problem

Farmers and extension workers observe symptoms, while similar visible symptoms may have different causes. A useful decision-support prototype should organize those observations, show the evidence behind a short list of possibilities, and make uncertainty clear.

## Objective

Implement and evaluate a small, explainable workflow for investigating selected maize leaf symptoms using a traceable Ethiopian agricultural reference.

## Method and architecture

The prototype uses a structured symptom-to-problem knowledge base, not a trained machine-learning model. A deterministic overlap baseline ranks candidates by the count of reported symptom matches. The web page calls a FastAPI service; SQLite stores source and knowledge entities plus prediction history. Every candidate shows its matched evidence and citation.

## Demonstration

1. Select maize.
2. Mark observations as seen, not seen, or unsure.
3. Review ranked symptom overlaps and the cited pages.
4. Review limitations and suggested expert-investigation steps.
5. Reopen a recent saved check from history.

## Evaluation completed

Nine automated software tests cover endpoint responses, validation, uncertainty behavior, source detail, absent observations, database migration and repeatable seeding. The structured knowledge validator reports one source, three candidate crops, seven symptom labels, five maize problem records, and eight evidence links. The local API and frontend assets were smoke-checked.

These checks do not measure agricultural diagnostic accuracy, calibration, or farmer usefulness. No model-performance result is claimed.

## Limitations and next research

- Only five selected maize conditions and seven symptom labels are encoded, based on one 2017 QPM extension manual.
- Wheat and teff are candidate crops only; the prototype has no symptom evidence for them.
- There is no expert-annotated case set, environmental integration, image diagnosis, or validated treatment recommendation.
- Future evaluation should involve agricultural experts and geographically appropriate observations, define a safe referral policy, and assess false negatives and class-level behavior before expansion.
