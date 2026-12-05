# Problem analysis and candidate scope

## Problem statement

Crop symptoms are observations, not diagnoses. Similar visible changes can have different causes, while a user may not know a symptom name, growth stage, or local environmental measurement. A useful prototype should collect observations in plain language, compare them with sourced crop-specific evidence, preserve uncertainty, and tell the user what to investigate next.

The first system should rank plausible candidates and expose its reasoning. It should allow an insufficient-evidence outcome. Missing temperature, rainfall, or soil observations remain unknown; the system must not infer or fabricate them.

## Why begin with three crops

ESS reports that maize, wheat, and teff produced 107.5, 58.1, and 56.1 million quintals respectively in the 2021/22 Meher season. This provides a quantitative starting rationale for studying these crops. The report uses private peasant holding survey data, excludes Tigray, and refers to one season; it cannot by itself establish current importance in every region. (See [R1](../presentation/references.md#r1).)

Local disease evidence adds feasibility:

- A southeastern Ethiopia wheat survey reports yellow rust, Fusarium head blight, bacterial black chaff, and stem rust among major observed wheat problems. It is geographically bounded and from 2022 field monitoring. (See [R4](../presentation/references.md#r4).)
- A 2020–2022 southwestern Oromia study reports assessment across 143 farms and records seven maize diseases and three teff diseases. It supports candidate selection for those surveyed zones, not countrywide prevalence. (See [R5](../presentation/references.md#r5).)
- The Ministry of Agriculture's maize production package lists foliar diseases and maize lethal necrosis. It is a national crop-production package, but each management claim must still be checked for its context, date, and applicability before display. (See [R7](../presentation/references.md#r7).)

## Candidate conditions (not yet approved knowledge-base diagnoses)

| Crop | Candidate | Evidence for inclusion | Evidence limit / follow-up |
|---|---|---|---|
| Wheat | Stripe rust | Local wheat image dataset from Holeta; national-scale surveillance literature studies wheat rust. | Image set is small (208 stripe-rust images per its record). Mendeley and OPIA records show different platform terms; reconcile the copy and license before use. |
| Wheat | Septoria | Holeta image dataset includes a Septoria class. | Dataset record does not establish broad field representativeness or disease taxonomy equivalence. |
| Wheat | Fusarium head blight | EIAR-affiliated southeastern Ethiopia survey reports it among economically important observed diseases; MoA wheat documents include FHB. | Head symptoms differ from leaf image task. Need sourced symptom and management entries. |
| Maize | Turcicum leaf blight | Listed by MoA maize production package and recorded in southwestern Oromia survey; maize image datasets also include this class. | Survey is regional; available images include Tanzania or mixed-source African data. Assess domain shift and visually similar leaf lesions. |
| Maize | Gray leaf spot | Listed in MoA maize package and recorded in the southwestern Oromia survey. | Need verify field symptom descriptions and distinguishing signs against authoritative sources. |
| Maize | Maize lethal necrosis | EIAR record describes MLN among important emerging plant viruses; survey records it; MoA package lists it; image datasets include the class. | Suspected viral disease can warrant expert confirmation. Avoid treatment or destruction instructions without validated local guidance. |
| Maize | Common smut | Listed in MoA maize package and recorded in the southwestern Oromia survey. | Confirm standard terminology and sourced symptoms; distinguish common from head smut. |
| Teff | Leaf rust | Recorded in the southwestern Oromia survey; an EIAR-affiliated review describes symptoms and cultural management options. | Review describes localized/season-dependent occurrence; confirm current regional guidance and cultivar constraints. |
| Teff | Head smudge | Recorded in the southwestern Oromia survey; an EIAR-affiliated review describes symptoms and cultural management options. | Do not generalize trial findings or chemical advice; confirm current local guidance. |
| Teff | Zonate eye spot | Recorded in the southwestern Oromia survey. | Need additional independent Ethiopian source and sourced symptom/differential details. |

The candidate table is a literature-search boundary, not an assertion that the system can distinguish all ten conditions. If a candidate cannot be supported by clear, traceable symptoms and safe follow-up guidance, remove it or represent it only as an expert-referral concern.

## User observations for the first workflow

Collect crop, optional variety and growth stage, selected or described symptoms, onset/progression, number/distribution of affected plants, visible pest activity, and any user-known field conditions. Treat each field as optional when possible. Store a value's unit and source when supplied. Ask users to distinguish an observed condition from an estimate.

## What constitutes a useful result

For each candidate, return matched evidence, relevant absent or contradictory evidence only when the user explicitly reports it absent, unknown fields, why the ranking is limited, and a next investigation step. Management information appears only when linked to a source applicable to the crop and context. Otherwise return an expert-referral step rather than inventing treatment advice.
