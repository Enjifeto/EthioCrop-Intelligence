# Initial literature and data review

**Review status:** preliminary desk review, 4 December 2026. This is a source map and scope justification, not a systematic review. Search strategy and inclusion rules are documented in [methodology](05-research-methodology.md). Full citations and access details are in the [reference register](../presentation/references.md).

## Ethiopian crop relevance

The ESS Meher-season report for 2021/22 presents maize, wheat, and teff as the top three cereal contributors by production. It is useful for prioritizing a bounded prototype, but the survey coverage excluded Tigray and it is a single-season snapshot. Crop scope should be revisited for a user-selected region. (R1)

## Wheat disease evidence

Zerihun et al. (2023), from EIAR's Kulumsa Agricultural Research Center, report field monitoring in southeastern Ethiopia in 2022 and identify yellow rust, Fusarium head blight, bacterial black chaff, and stem rust among important observed constraints. The authors describe variation by growth stage and cultivar. These findings justify studying stage and variety as possible context fields, but must not be generalized to every Ethiopian production system. (R4)

Meyer et al. (2021) analyze Ethiopian field surveillance data for stem, stripe, and leaf rust over 2010–2019. Their paper reports surveillance attributes including survey date, coordinates, altitude, field size, crop stage, variety, and disease incidence/severity; it also provides data and scripts through a linked repository. This is a promising source for studying environmental/context representation and spatial/temporal evaluation, subject to inspecting the actual data, access terms, missingness, and unit of observation. These records are not the same as labeled close-up images or farmer-entered symptom reports. (R3)

Getachew's Mendeley record (2021) describes a Holeta wheat leaf image dataset with 208 stripe-rust, 102 healthy, and 97 Septoria images, labeled with pathologist assistance and licensed CC BY 4.0. The record reports 90% test accuracy for one published experiment. That number is the contributor's reported result, not a reproduced or transferable project result. The sample is small, class counts are unequal, and the archive must be inspected for duplicates, acquisition grouping, labels, and split leakage before experimentation. (R2)

## Maize and teff disease evidence

Kusa, Dore, and Regassa (2025) describe a 2020–2022 assessment of 143 farms in Buno Bedele, Ilu Aba Bor, and Jimma zones. It records multiple maize diseases (including Turcicum leaf blight, gray leaf spot, maize lethal necrosis, and smuts) and three teff diseases (head smudge, leaf rust, and zonate eye spot). This supports an initial candidate list and highlights the need to treat location, season, crop stage, and incidence/severity as context. It does not establish a labeled symptom/image dataset or countrywide prevalence. (R5)

The Ministry of Agriculture's maize production package lists Turcicum leaf blight, gray leaf spot, common rust, maize streak virus, maize lethal necrosis, and smuts. It is a relevant source for extending disease-specific literature searches and potential management claims. The available search extract is partly in Amharic; technical terminology and recommendations should be checked against the full document and, where possible, EIAR or regional research sources before being encoded. (R7)

The EIAR-hosted record on emerged plant virus diseases discusses maize lethal necrosis and other viruses, and explicitly states that local epidemiological studies are needed for sustainable management. Its record lists no license. Use it as a bibliographic lead and evidence for research context; do not redistribute its content or assume its linked report is open-licensed. (R6)

## Dataset landscape and implications

The Ethiopian Agricultural Datahub is a useful discovery catalog, but catalog entries must be filtered by actual study location and intended task. A search result can be associated with a CIMMYT Ethiopia collection while describing data from Nigeria. The catalog is not itself a diagnosis dataset. (R8)

The strongest candidate data leads found so far are complementary rather than interchangeable:

1. Wheat leaf images from Holeta: small, three classes, potential image-classification experiment.
2. Wheat rust surveillance records: spatial/temporal observations with severity/incidence and crop context, potential epidemiology/ranking research.
3. Southwestern Oromia cereal disease survey: local prevalence/incidence/severity evidence, but not identified here as a machine-readable observation dataset.

Do not pool these sources into a single classifier without reconciling labels, units, sampling frame, and target. Keep source datasets separate and preserve the originals.

## Methodological consequence

The initial prediction engine should be a transparent evidence-ranking baseline. It can be evaluated for correctness of evidence retrieval, missing-information handling, and expert review of case rankings. Supervised ML is conditional on a completed data audit. A wheat image experiment, if undertaken, should be explicitly limited to the classes and acquisition conditions represented in that archive. No performance result is claimed in this review.
