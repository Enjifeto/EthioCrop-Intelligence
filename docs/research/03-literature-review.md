# Initial literature and data review

**Review status:** preliminary desk review, 4 December 2026. This is a source map and scope justification, not a systematic review. Search strategy and inclusion rules are documented in [methodology](05-research-methodology.md). Full citations and access details are in the [reference register](../presentation/references.md).

## Ethiopian crop relevance

The ESS Meher-season report for 2021/22 presents maize, wheat, and teff as the top three cereal contributors by production. It is useful for prioritizing a bounded prototype, but the survey coverage excluded Tigray and it is a single-season snapshot. Crop scope should be revisited for a user-selected region. (R1)

## Wheat disease evidence

Zerihun et al. (2023), from EIAR's Kulumsa Agricultural Research Center, report field monitoring in southeastern Ethiopia in 2022 and identify yellow rust, Fusarium head blight, bacterial black chaff, and stem rust among important observed constraints. The authors describe variation by growth stage and cultivar. These findings justify studying stage and variety as possible context fields, but must not be generalized to every Ethiopian production system. (R4)

Meyer et al. (2021) analyze Ethiopian field surveillance data for stem, stripe, and leaf rust over 2010–2019. Their paper reports surveillance attributes including survey date, coordinates, altitude, field size, crop stage, variety, and disease incidence/severity; it also provides data and scripts through a linked repository. This is a promising source for studying environmental/context representation and spatial/temporal evaluation, subject to inspecting the actual data, access terms, missingness, and unit of observation. These records are not the same as labeled close-up images or farmer-entered symptom reports. (R3)

Getachew's Mendeley record (2021) describes a Holeta wheat leaf image dataset with 208 stripe-rust, 102 healthy, and 97 Septoria images, labeled with pathologist assistance and licensed CC BY 4.0. The record reports 90% test accuracy for one published experiment. That number is the contributor's reported result, not a reproduced or transferable project result. The sample is small and class counts are unequal. OPIA also lists 407 LeafW images, but its metadata differs: 1.5 GB rather than Mendeley's 1.41 GB, and Canon EOS 6D Mark III rather than Mendeley's Canon EOS 5D Mark III. OPIA points to a Kaggle dataset URL and states its platform is free for academic use only. These metadata do not establish whether the files are identical or what terms apply to a Kaggle copy. The project has not downloaded either archive; see the [metadata and provenance gate](07-holeta-wheat-dataset-audit.md). (R2, R12)

## Maize and teff disease evidence

Kusa, Dore, and Regassa (2025) describe a 2020–2022 assessment of 143 farms in Buno Bedele, Ilu Aba Bor, and Jimma zones. It records multiple maize diseases (including Turcicum leaf blight, gray leaf spot, maize lethal necrosis, and smuts) and three teff diseases (head smudge, leaf rust, and zonate eye spot). This supports an initial candidate list and highlights the need to treat location, season, crop stage, and incidence/severity as context. It does not establish a labeled symptom/image dataset or countrywide prevalence. (R5)

The Ministry of Agriculture's maize production package lists Turcicum leaf blight, gray leaf spot, common rust, maize streak virus, maize lethal necrosis, and smuts. It is a relevant source for extending disease-specific literature searches and potential management claims. The available search extract is partly in Amharic; technical terminology and recommendations should be checked against the full document and, where possible, EIAR or regional research sources before being encoded. (R7)

The EIAR-hosted record on emerged plant virus diseases discusses maize lethal necrosis and other viruses, and explicitly states that local epidemiological studies are needed for sustainable management. Its record lists no license. Use it as a bibliographic lead and evidence for research context; do not redistribute its content or assume its linked report is open-licensed. (R6)

Adege et al. (2026) report a maize leaf image study and link a Mendeley dataset record. The Mendeley page lists one 6.55 GB ZIP, CC BY 4.0, eight disease classes, and multiple-source African maize images, but no per-image source metadata. The linked paper describes images from Ethiopian field work combined with public datasets. The paper's reported performance is not a project result. (R13)

A file-level audit published 27 November 2026 independently examined a public copy of this same Mendeley archive. It reports 30,121 extracted files: 29,075 non-augmented files, 1,045 augmentations, and one TIFF; 25,067 of the non-augmented files had unique SHA-256 contents. The archive contains eight disease/pest folders plus a healthy folder, so its operational label count differs from the Mendeley page's wording. In the audit's reconstructed nine-class corpus, seven classes came from one source component, and source alone determined the label for 1,001 of 1,719 internal test images. A post-hoc pixel audit found exact transformed copies crossing original partitions, while plant/field/campaign identities remained unresolved. The audit is retrospective and has its own limits, but it gives enough evidence to reject this 6.55 GB archive as the first supervised benchmark: its source-class association and split dependencies prevent a defensible claim of Ethiopia-specific generalization. Do not spend the prototype's data budget downloading it for model training. (R17)

Two Tanzania maize dataset records provide possible external comparison data, not Ethiopian validation data. A 2025 Zenodo record from TARI lists healthy maize and images for maize lethal necrosis, Exserohilum turcicum, and maize streak virus; it is CC BY 4.0 and lists files totaling about 851 MB. A separate 2025 Tanzania dataset record describes 243,539 labeled images across healthy, maize lethal necrosis, and maize streak virus, lists CC BY 4.0, and has about 39.7 GB of files. These archives are costly to download and process for a four-week prototype. Both require annotation and image-quality checks and cannot stand in for Ethiopian field evaluation. (R14, R15)

Degete (2021), affiliated with EIAR's Debre Zeit Agricultural Research Center, reviews teff diseases and provides symptom and management descriptions for leaf rust and head smudge. The review describes teff rust as localized and season-dependent, and notes that field yield loss was not known in the source it cites. It discusses early planting and early-maturing varieties as cultural measures for teff rust, with chemical management dependent on context. For head smudge, it lists tolerant genotypes, residue management, crop rotation, and disease-free seed. These are literature-reported options, not universal instructions; verify current regional recommendations and cultivar constraints before display. The review does not establish national prevalence or a validated diagnostic model. (R16)

## Dataset landscape and implications

The Ethiopian Agricultural Datahub is a useful discovery catalog, but catalog entries must be filtered by actual study location and intended task. A search result can be associated with a CIMMYT Ethiopia collection while describing data from Nigeria. The catalog is not itself a diagnosis dataset. (R8)

Candidate data leads are complementary rather than interchangeable:

1. Wheat leaf images from Holeta: small, three classes, possible image-classification experiment, with a copy/license discrepancy to resolve.
2. Wheat rust surveillance records: spatial and temporal observations with severity/incidence and crop context, potential epidemiology/ranking research.
3. Maize images: the recent mixed-source Mendeley collection has a published file-level audit documenting strong class/source confounding and split dependencies; exclude it as the first supervised benchmark. Tanzania datasets remain possible external/domain comparison data only.
4. Southwestern Oromia cereal disease survey: local prevalence/incidence/severity evidence, but not identified here as a machine-readable observation dataset.
5. Teff: disease literature is available, but no labeled Ethiopian teff image dataset was identified in this search pass. This does not prove that none exists.

Do not pool these sources into a single classifier without reconciling labels, units, sampling frame, rights, and target. Keep source datasets separate and preserve the originals. No dataset has been downloaded or accepted into `data/raw/`. The Mendeley maize archive is rejected for the first supervised benchmark on provenance/split-quality grounds, despite the page's CC BY 4.0 listing; the individual source components and their rights still need independent review for any other reuse.

## Methodological consequence

The initial prediction engine should be a transparent evidence-ranking baseline. It can be evaluated for correctness of evidence retrieval, missing-information handling, and expert review of case rankings. The current maize image candidate is unsuitable as the initial supervised benchmark. Supervised ML remains conditional on a completed audit of a different dataset, such as a rights-cleared wheat archive or structured wheat rust surveillance records. Any model must be tested by source/location and limited to the classes and acquisition conditions actually represented. No project performance result is claimed in this review.
