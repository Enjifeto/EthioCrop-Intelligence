# AI methodology — first baseline

## Method

Because an audited, representative labeled dataset has not been adopted, the first baseline is deterministic knowledge-based ranking. For each crop-eligible problem, it intersects user-reported symptom IDs with the source-linked symptom list and sorts by the number of matches. Unreported symptoms are unknown, not absent. Ties use problem name for deterministic output.

## Explanation and uncertainty

Each result includes matched observations, an evidence note, and a reference ID. The response states that this is not a diagnosis and gives no probability. With no selected symptoms it asks for more information; with no supported matches it recommends expert assessment. The first symptom vocabulary is limited to selected maize conditions from source R18 and has not been evaluated against farmer cases.

## Evaluation boundary

Software tests verify deterministic behavior and API/data handling. They do not establish sensitivity, specificity, accuracy, calibration, or farmer utility. These metrics require a separately sourced, expert-verified dataset with an appropriate held-out evaluation. A supervised classifier should not be selected until licensing, provenance, geography, label validity, leakage, and sample adequacy are reviewed.
