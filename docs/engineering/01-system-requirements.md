# System requirements - prototype milestone

## User need

Help a farmer or extension worker organize visible symptoms for selected cereal crops, compare them with traceable reference evidence, and decide what information to bring to an agricultural expert. The system is not intended to make a confirmed diagnosis.

## Functional requirements

| ID | Requirement | Status |
|---|---|---|
| FR-01 | Serve a responsive observation form and results view from the API application. | Implemented |
| FR-02 | List candidate crops and state which crops have encoded evidence. | Implemented |
| FR-03 | List problem candidates and canonical symptoms for a selected crop. | Implemented |
| FR-04 | Accept symptoms explicitly marked seen, not seen, or unsure. | Implemented |
| FR-05 | Rank only problems with one or more matching observed symptoms. | Implemented |
| FR-06 | Return matched symptom evidence, source citation, limitations, and investigation steps. | Implemented |
| FR-07 | Return an insufficient-evidence or no-supported-match status when appropriate. | Implemented |
| FR-08 | Persist and retrieve local prediction history. | Implemented |
| FR-09 | Allow users to inspect problem-level source and symptom details. | Implemented |
| FR-10 | Show evidence-backed management actions for each problem. | Not implemented; no locally reviewed recommendations are encoded |
| FR-11 | Use weather, soil, or location data to improve ranking. | Not implemented; no environmental measurements are fetched or inferred |
| FR-12 | Train and evaluate a supervised model. | Not implemented; a suitable labeled and representative dataset has not been adopted |

## Nonfunctional requirements

- **Traceability:** Each encoded disease symptom claim maps to a source and page.
- **Uncertainty:** A match count is not presented as a probability or confirmed diagnosis.
- **Missing data:** Unknown symptoms remain unknown unless a user explicitly marks them not observed.
- **Maintainability:** Route handling, ranking, source data, and database access have separate responsibilities.
- **Reproducibility:** The JSON knowledge source is validated and seeded into SQLite by repeatable code.
- **Privacy:** The first version is local-only; the interface advises users not to enter identifying details.
- **Accessibility:** Form controls use labels and grouped radio inputs; responsive layout supports small screens.

## User and geography assumptions

The intended user and first demonstration area remain provisional. Current symptom evidence is selected from a 2017 Ethiopia-focused QPM maize manual (R18), a second-draft wheat project report for Oromia (R19), and a 2021 teff disease review (R16). This does not establish coverage across Ethiopian varieties, regions, or seasons.
