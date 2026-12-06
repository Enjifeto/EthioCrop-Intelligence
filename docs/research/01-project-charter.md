# EthioCrop Intelligence: project charter

## Purpose

EthioCrop Intelligence is a research prototype for investigating possible crop health problems from farmer- or extension-worker-reported observations. It will rank evidence-supported possibilities, show which observations influenced the ranking, identify useful missing information, and point to traceable sources for any guidance shown.

The prototype is decision support. It is not a laboratory diagnosis, an official pest alert, a pesticide prescription, or a replacement for an agricultural expert.

## Proposed first scope

The working crop scope is wheat, maize, and teff. These are candidates, not a claim of coverage across all Ethiopian crops. The Ethiopian Statistics Service's 2021/22 Meher report identifies maize, wheat, and teff as the three largest cereal contributors by production in that season. Its survey coverage excluded Tigray, so this evidence is not a complete national picture. See [ESS (2026 page; 2021/22 survey)](../presentation/references.md#r1).

The initial disease shortlist contains ten candidates:

| Crop | Candidate problems | Local evidence used to shortlist |
|---|---|---|
| Wheat | Stripe rust, Septoria, Fusarium head blight | A Holeta image-dataset record covers stripe rust and Septoria; an EIAR survey in southeastern Ethiopia reports yellow rust and Fusarium head blight among important diseases. |
| Maize | Turcicum leaf blight, gray leaf spot, maize lethal necrosis, common smut | A 2020–2022 survey across 143 farms in three southwestern Oromia zones records maize diseases including these candidates; the Ministry of Agriculture maize production package also lists key maize diseases. |
| Teff | Leaf rust, head smudge, zonate eye spot | The same southwestern Oromia survey reports these three teff diseases. |

These candidates require per-condition source review before knowledge-base inclusion. The survey evidence is regional and does not establish prevalence or diagnostic coverage elsewhere.

## Implemented evidence slice

The current prototype encodes 11 selected problems: five maize conditions sourced to R18, three wheat conditions sourced to R19, and three teff conditions sourced to R16. This working set includes common maize leaf rust from R18 while the original common-smut candidate remains unencoded pending symptom-specific review. The wheat source is an Oromia project report and the teff source is a 2021 review; neither establishes nationwide diagnostic validity. These records are candidates for investigation, not confirmed diagnoses.

## Intended users and geographic boundary

For planning, assume an Ethiopia-wide classroom prototype for extension workers. This is an unconfirmed planning assumption, not a validated user requirement. The first research evidence is geographically uneven: wheat evidence includes Holeta and southeastern Ethiopia; the maize/teff field survey covers Buno Bedele, Ilu Aba Bor, and Jimma zones. A national user interface must not imply nationwide validation. Narrow the region if user research or project constraints identify a specific location.

## Objectives

1. Build a small, traceable agricultural knowledge base for the selected crop/problem candidates.
2. Represent symptoms and optional context so unknown observations are not treated as absent symptoms.
3. Implement an explainable ranking baseline before considering supervised machine learning.
4. Audit candidate datasets, licensing, labels, geography, and quality before any model-training decision.
5. Evaluate software behavior and reasoning transparently, without presenting unmeasured performance as a result.

## Initial deliverables

- A source register and evidence notes (see [references](../presentation/references.md)).
- A candidate scope with explicit evidence and geographic limits.
- A dataset inventory and quality report before data is adopted.
- A knowledge-based ranking baseline with evidence and uncertainty fields.
- A documented test/evaluation plan. Any performance result must come from a completed, reproducible evaluation.

## Out of scope for the first milestone

- A claim that the system diagnoses all Ethiopian crops or regions.
- Automatic pesticide prescriptions, chemical rates, or treatment schedules.
- A trained multi-crop image classifier absent suitable labeled, licensed, representative data.
- Fabricated temperature, rainfall, soil, or location values.

## Decisions still open

- Confirm the intended user and first geographic region.
- Confirm which of the ten candidate problems have adequate symptom and management evidence.
- Confirm the wheat archive's file identity, accessibility, license, integrity, class labels, and usable split strategy using the [metadata and provenance gate](07-holeta-wheat-dataset-audit.md).
- Keep the 6.55 GB mixed-source maize archive out of the first supervised benchmark due to the published file-level audit's class/source confounding and split-dependency findings; reconsider only for a separately scoped domain-shift analysis.
- Decide whether the first demonstration is symptom-only, image-assisted, or both after the data audit.
