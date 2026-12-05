"""Small, source-linked starter knowledge base; claims cite references.md."""

CROPS = [
    {"id": "maize", "name": "Maize", "evidence_scope": "Ethiopian extension manual; QPM context"},
    {"id": "wheat", "name": "Wheat", "evidence_scope": "Candidate crop; symptom knowledge not yet encoded"},
    {"id": "teff", "name": "Teff", "evidence_scope": "Candidate crop; symptom knowledge not yet encoded"},
]

SYMPTOMS = [
    {"id": "elongated_brown_lesions", "label": "Long, brown leaf lesions"},
    {"id": "narrow_vein_limited_lesions", "label": "Narrow lesions bounded by leaf veins"},
    {"id": "orange_leaf_pustules", "label": "Small orange or brown raised spots"},
    {"id": "pale_vein_parallel_streaks", "label": "Pale streaks running parallel to leaf veins"},
    {"id": "leaf_chlorotic_mottling", "label": "Yellow mottling on leaves"},
    {"id": "stunting", "label": "Plant growth appears stunted"},
    {"id": "lesions_coalesce", "label": "Leaf lesions merge into larger dead areas"},
]

PROBLEMS = [
    {
        "id": "maize_turcicum_leaf_blight", "crop_id": "maize", "name": "Turcicum leaf blight",
        "symptoms": ["elongated_brown_lesions", "lesions_coalesce"], "source": "R18, pp. 23",
        "evidence_note": "The Ethiopian QPM manual describes small diamond-shaped lesions elongating, with light-brown centers and reddish-brown borders; lesions can merge.",
    },
    {
        "id": "maize_gray_leaf_spot", "crop_id": "maize", "name": "Gray leaf spot",
        "symptoms": ["narrow_vein_limited_lesions"], "source": "R18, pp. 23",
        "evidence_note": "The manual describes pale-brown, gray-to-tan, narrow rectangular lesions restricted by veins.",
    },
    {
        "id": "maize_common_leaf_rust", "crop_id": "maize", "name": "Common leaf rust",
        "symptoms": ["orange_leaf_pustules"], "source": "R18, pp. 24",
        "evidence_note": "The manual describes small round-to-oval brown or orange pustules on the upper leaf surface.",
    },
    {
        "id": "maize_streak_virus", "crop_id": "maize", "name": "Maize streak virus",
        "symptoms": ["pale_vein_parallel_streaks", "stunting"], "source": "R18, pp. 24",
        "evidence_note": "The manual describes pale streaks parallel to leaf veins and notes stunting in affected plants.",
    },
    {
        "id": "maize_lethal_necrosis", "crop_id": "maize", "name": "Maize lethal necrosis (candidate)",
        "symptoms": ["leaf_chlorotic_mottling", "stunting"], "source": "R18, pp. 25–26",
        "evidence_note": "The manual describes chlorotic mottling and stunting among MLN symptoms. These signs are not specific enough to diagnose MLN.",
    },
]
