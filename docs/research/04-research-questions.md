# Research questions and measurable objectives

## Primary research question

How can a small, source-traceable agricultural knowledge base rank possible crop problems from incomplete user observations while communicating evidence and uncertainty clearly?

## Supporting questions

1. Which reported symptoms and crop-stage/context fields have reliable, locally relevant sources for the selected wheat, maize, and teff candidate problems?
2. How should the system rank candidates when symptoms overlap, observations conflict, or information is missing?
3. Which environmental or geographic inputs have sourced definitions and enough provenance to be useful, and which should remain outside the first prototype?
4. Can a knowledge-based ranking baseline produce explanations that an agricultural reviewer can trace to the input and source record?
5. Do available Ethiopian datasets have labels, provenance, geographic coverage, licensing, and sample structure suitable for any supervised experiment?
6. What failure cases should trigger an insufficient-evidence message or referral to an agricultural expert?

## Objectives and evidence of completion

| Objective | Evidence of completion |
|---|---|
| Justify a limited crop/problem scope | Scope table tied to ESS and local disease literature, with region and season limitations recorded. |
| Represent observations and knowledge transparently | A reviewed data dictionary and claim-to-source links; no claim enters the knowledge base without a source. |
| Handle missingness and uncertainty | Written rules and evaluation cases demonstrating that unknown is not treated as absent and that insufficient evidence is possible. |
| Compare the baseline with an ML method only if data permits | Dataset audit first; if adequate, predeclared split and comparison protocol, otherwise a documented reason not to train. |
| Assess explanation usefulness | Structured review of whether a reviewer can trace a candidate ranking to input evidence and cited claims. User study claims require actual participant research and appropriate consent. |

## Evaluation measures

For a labeled problem-ranking evaluation, report top-1 and top-k accuracy only when case labels and sampling are defensible, together with per-class precision, recall, F1, and a confusion matrix. For imbalanced data, do not rely on accuracy alone. If scores are presented as probabilities, add calibration evaluation; otherwise label them as ranking scores.

For the knowledge baseline, also evaluate source coverage, unsupported-claim rate (target zero), evidence-trace completeness, missing-input behavior, and the rate of cases correctly routed to insufficient evidence/referral. Define the case set, reviewers, disagreements, and adjudication process before reporting any figures. Do not invent evaluation statistics.
