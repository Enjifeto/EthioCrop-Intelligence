# Holeta wheat image dataset: metadata and provenance gate

**Review date:** 6 December 2026

**Status:** metadata review only; archive not downloaded or inspected.

## Candidate records compared

| Record | Reported details | Access and license statement |
|---|---|---|
| [Mendeley Data, Wheat Leaf Dataset v1](https://data.mendeley.com/datasets/wgd66f8n6h/1) (R2) | 407 JPEG images: 208 stripe rust, 102 healthy, 97 Septoria; Holeta wheat farm; archive listed as 1.41 GB; Canon EOS 5D Mark III. | Dataset record lists CC BY 4.0. |
| [OPIA, LeafW record](https://ngdc.cncb.ac.cn/opia/dataset/datasets?dataId=16) (R12) | 407 labeled images; archive listed as 1.5 GB; Ethiopia; Canon EOS 6D Mark III. It cites a Kaggle URL as the dataset URL. | OPIA states its platform is free for academic use only. The record does not establish that its files are identical to Mendeley's release or independently clarify those files' license. |

The shared count and disease classes suggest a relationship, but the different camera model and archive size mean the records cannot be treated as verified copies of the same release. The OPIA record's Kaggle pointer adds another distribution path. This review compared published metadata only; it did not inspect archive bytes, file contents, or the terms shown by Kaggle.

## Adoption decision

Do not use an OPIA or Kaggle copy for model training or redistribute any copy based on the current metadata alone. If the project later considers the Mendeley v1 release, retrieve only that DOI/version, retain its license and attribution, record the downloaded archive's SHA-256 and exact URL, and inspect the archive before extracting files into a working copy. Confirm the archive's contents, class folders, image counts, camera/provenance notes, duplicates, and whether any plant/field grouping supports a defensible holdout split. Preserve the downloaded original under `data/raw/`; record any transformed data separately.

Even if the Mendeley release passes integrity and license checks, its 407 images and three image classes would support only a small wheat-leaf image classification experiment for those acquisition conditions. It would not validate the existing symptom-ranking workflow, represent all Ethiopian wheat regions, or justify a general farmer-facing image diagnosis. Do not interpret the contributor-reported 90% result as a project result.

## Remaining checks before a dataset experiment

1. Confirm the precise archive, version, attribution requirements, and license for the copy to be used.
2. Check storage capacity before download; compute and record SHA-256 before extraction.
3. List archive members and reject unsafe paths or unexpected file types before extraction.
4. Reconcile extracted counts and labels against the dataset record; document corrupt, duplicate, and unreadable images without silently deleting them.
5. Check exact and near duplicates and seek plant, field, and capture-session identifiers. If group identities are unavailable, state that limitation and avoid claiming an independent field-level test.
6. Decide whether the research question and class labels match the application scope before training any model.

## Sources

- R2, Getachew (2021), Mendeley Data v1; see [the source register](../presentation/references.md#r2).
- R12, OPIA, LeafW record and platform terms; see [the source register](../presentation/references.md#r12).
