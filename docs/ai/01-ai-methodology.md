# AI methodology — first baseline

## Method

Because an audited, representative labeled dataset has not been adopted, the first baseline is deterministic knowledge-based ranking. For each crop-eligible problem, it intersects user-reported observed symptom IDs with the source-linked symptom list and sorts by the number of matches. A user can separately state a symptom was not observed; that is shown as context and is not used to rule out a condition. Unselected symptoms remain unknown. Ties use problem name for deterministic output.

## Explanation and uncertainty

Each result includes matched observations, per-symptom evidence notes, source pages and URL, and explicitly reported absent symptoms. The response states that this is not a diagnosis and gives no probability. With no observed symptoms it asks for more information; with no supported matches it recommends expert assessment. Selected problems across maize, wheat, and teff use sources R16, R18, and R19. The mappings have not been evaluated against farmer cases.

## Evaluation boundary

Software tests verify deterministic behavior and API/data handling. They do not establish sensitivity, specificity, accuracy, calibration, or farmer utility. These metrics require a separately sourced, expert-verified dataset with an appropriate held-out evaluation. A supervised classifier should not be selected until licensing, provenance, geography, label validity, leakage, and sample adequacy are reviewed.
