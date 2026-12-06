# Research methodology

## Current stage and scope

This document records the initial desk-research and scoping method. The working scope is wheat, maize, and teff, with ten candidate diseases. Intended user and region remain unconfirmed; Ethiopia-wide extension-worker use is only a planning assumption. The scope is not a claim of national representativeness.

## Literature search and evidence selection

The initial search prioritized Ethiopian government/statistics sources, EIAR and agricultural research sources, peer-reviewed field studies, and dataset records with an identifiable publisher and license. Search terms combined Ethiopia/Ethiopian with crop names, disease names, field survey, surveillance, dataset, symptoms, and management. Search engines and repository catalogs were used to discover records; they are not themselves evidence for an agricultural claim.

For every knowledge claim, record: claim text; crop and candidate problem; source author/institution, title, date, URL/DOI; relevant geography, season, and crop stage; source type; license/access terms; and reviewer notes. Separate four evidence types: published claim, project assumption, dataset metadata, and project experiment. Do not turn a localized survey into a national-prevalence claim.

Prefer locally relevant sources. When sources disagree, preserve the disagreement and avoid making a stronger recommendation than the evidence supports. For actionable management guidance, seek current Ethiopian MoA/EIAR or regional research guidance; record the target region, cultivar/stage constraints, publication date, and whether chemical registration/use instructions are present. Until those checks are complete, show investigation/referral steps rather than a pesticide recommendation.

## Dataset audit protocol

Before copying a dataset into project data directories, record the landing page, contributor, publication/version date, DOI or persistent ID, license, access date, format, geography, dates/seasons, unit of observation, class/field definitions, collection and labeling methods, and known restrictions.

Inspect a separate working copy while preserving the original. Check:

- archive integrity and file inventory;
- record/image counts and label distribution;
- missing, invalid, or inconsistent fields and units;
- exact and near duplicates, repeated plants/fields, and source grouping;
- geography, season, acquisition setting, and class coverage;
- annotator qualifications and label provenance;
- train/test leakage risks and whether a group- or location-held-out test is possible.

Do not use a random image split if related images from the same plant, plot, field, or acquisition session could cross partitions. Do not combine image, surveillance, and farm-survey targets without a documented harmonization plan. The Holeta wheat image archive remains a candidate pending the [copy and license gate](07-holeta-wheat-dataset-audit.md) and file inspection. Exclude the 6.55 GB mixed-source maize Mendeley archive from the first supervised benchmark: an independent file-level audit reports strong class/source association and transformed image copies across partitions. Tanzania maize archives may be considered for external comparison only, not Ethiopian validation. Surveillance data and regional disease surveys are separate evidence sources with different units and labels. No archive has been downloaded to the project.

## Knowledge-based baseline

Represent sourced claims as crop/problem/symptom/context relationships with source identifiers and qualifiers. A user-reported presence can support a candidate; a user-reported absence can count against it only where the symptom is expected and the user explicitly says it is absent. An unanswered field is unknown. Avoid treating literature frequency or a heuristic score as a probability of diagnosis.

Return ranked candidates with matched evidence, explicitly reported contradictions, unknown/missing details, a plain-language uncertainty statement, and a next observation or referral step. Keep management recommendations in a separately reviewed, source-linked relation. Do not display unverified chemical instructions.

## Evaluation design

First evaluate the baseline on a documented set of constructed or expert-reviewed cases. Mark constructed cases as design/evaluation fixtures, not observed farmer data. Ask a qualified agricultural reviewer to assess candidate ranking, evidence traceability, and referral behavior if such a reviewer is available. Report reviewer count and protocol; do not claim farmer utility without actual user evaluation.

Only if data passes the audit, define the target and unit, preserve a held-out test set, group by source plant/field/location/time as appropriate, compare a simple interpretable model with the rule baseline, and report per-class precision/recall/F1, confusion matrix, and relevant calibration. Record random seeds, preprocessing, model settings, versions, and limitations. Do not select a model based on its test-set score.

## Ethics and practical constraints

Do not fabricate user observations or environmental data. Do not issue diagnosis or pesticide guidance beyond reviewed evidence. Obtain appropriate permission and consent before collecting identifiable farm/user data or carrying out a human-participant study. Follow dataset licenses and preserve source attribution.
