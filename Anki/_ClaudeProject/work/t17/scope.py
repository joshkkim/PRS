FIGSCOPE = ["grabb 17", "janis 16", "janis 20", "janis 23", "michigan 13", "michigan 14", "neligan V1-29", "neligan V1-30", "neligan V3-30",
            "review_prs 24", "review_prs 25", "prs_essentials 7", "greens 58", "optech P6-76", "netter BP1"]
TBLSCOPE = ["grabb 17", "janis 16", "janis 20", "janis 23", "michigan 13", "michigan 14", "neligan V1-29", "neligan V1-30", "neligan V3-30",
            "review_prs 24", "review_prs 25", "prs_essentials 7", "greens 58", "optech P6-76"]
FIGUSED = {
 "neligan5_1:V1-29:29.2": "GrabbSmith9_ch17_fig17.1.png",     # Grabb Fig 17.1 is the same drawing, reprinted from Neligan
 "neligan5_1:V1-29:29.66": "GrabbSmith9_ch17_fig17.5.png",    # Grabb Fig 17.5 is the same photograph, reprinted from Neligan
 "review_prs:24:24.1": "Neligan_V1_chV1-29_fig29.8.png", "review_prs:25:25.5": "Neligan_V1_chV1-29_fig29.8.png",
 "review_prs:24:24.3": "Neligan_V1_chV1-29_fig29.7.png", "review_prs:24:24.11": "Neligan_V1_chV1-29_fig29.14.png",
 "review_prs:25:25.2": "Neligan_V1_chV1-29_fig29.22.png", "review_prs:25:25.4": "Neligan_V1_chV1-29_fig29.59.png",
 "review_prs:25:25.6": "GrabbSmith9_ch17_fig17.5.png",
}
FIGSKIP = {
 "review_prs:24:24.10": "clinical photograph of chondrodermatitis nodularis of the helix; no card in the collection covers chondrodermatitis and it is not a skin tumor, so no card of this chapter can carry it (a card gap, not placed)",
}
TBLUSED = {}
TBLSKIP = {
 "michigan2:13:tbl13.4": "AJCC melanoma staging system (1998): superseded thresholds (T1 under 0.75 mm, Clark levels inside the T category); beside the AJCC 8th edition staging cards it would teach outdated cut-offs",
 "neligan5_1:V1-30:tbl30.6": "modern neoadjuvant trials for stage III melanoma: phase II results of experimental neoadjuvant regimens (patient numbers, pathologic response rates); no card tests neoadjuvant therapy and experimental therapies are outside the deck's scope",
}
NOTES += [
 "Figure rerun 2026-10-09 under Card Instructions v15, figures and tables only: no new cards, no Text or Extra change. Every one of the 293 chapter notes and the 213 unfiled skin and melanoma notes that the manifest assigns to this chapter now carries at least one image.",
 "Scope: Grabb 17, Janis 16, 20, 23, Michigan 13, 14, Neligan V1 29, V1 30, V3 30, Review of PRS 24, 25, PRS Essentials 7, Green's 58, Operative Techniques P6-76 and Netter plate BP 1, as proposed in chapter_scopes.json.",
 "Seven Review of PRS figures and two Neligan figures are reprints of a figure already placed (the same photograph or drawing under another book's number). They are recorded in FIGUSED against the placed file so no card shows the same picture twice. Neligan Fig 29.33 (sclerosing hemangioma) is the same photograph as Review of PRS Fig 24.12 (dermatofibroma), which is the one placed.",
 "Figures outside the scope placed because they show a card's fact better: Grabb Fig 101.13 (Marjolin ulcer), Neligan V2 Fig 20.24 (rhinophyma shaving), Review of PRS Fig 16.9 (glomus tumor with MRI), Green's Fig 3.10 (pyoderma gangrenosum) and Operative Techniques P7-42 Tech Fig 4 (hidradenitis excision).",
 "Neligan figures not in the figure index (29.16, 29.18, 29.24, 29.30, 29.36, 29.37, 29.52, 29.56, 29.65, 29.68) and Neligan Table 30.4 (NCCN imaging) were met on the page and placed all the same.",
 "Lesion photographs with no card of their own anywhere in the collection (epidermal nevus, dermoid cyst, apocrine cystadenoma, chondroid syringoma, steatocystoma, lentigo simplex, schwannoma, juvenile xanthogranuloma, lipomas, exostosis, accessory auricle, foreign-body granulomas, arteriovenous malformation, oral mucous cyst, infantile digital fibroma, porokeratosis) are placed on FLP7R1duZJ, the card that classifies skin tumors by embryonic origin. Each is a card gap for a later update run.",
 "Keloid, hypertrophic scar, port-wine stain, hemangioma, venous malformation and epidermal inclusion cyst photographs are placed on the existing cards of chapters 1, 3, 21 and 96 that test those lesions.",
 "Generated diagrams (no textbook figure, and web figures cannot be downloaded from either shell): purpura fulminans, aspirin before dermatologic surgery, cherry angiomas, cylindroma/spiradenoma/trichoepithelioma with Brooke-Spiegler syndrome, cutis laxa. Every label is a phrase of the card's own source sentence; the notes are tagged Generated.Figure.",
 "UV, sunscreen and SPF cards carry topic-level figures only (Janis aging-skin histology, Netter skin cross section); the H-zone cards carry BCC photographs and the risk table, as no book in scope draws the H zone.",
 "Tables are typed from the page images and keep the book's own characters, including en dashes and comparison symbols. Printed oddities kept as printed: Janis Table 16.2 'mwelanocytes'; Janis Table 16.3 'hydroxyzine' throughout the structure column (the book's misprint, likely hydroxylysine/hydroxyproline; not corrected); Janis Table 20.2 low-risk cheek size '≥10 mm'; Janis Table 20.4 'Stage NIC' (IIIC) and N0 in the metastasis column for stage 0; Review of PRS Table 25.1 'lactase dehydrogenase'.",
 "Janis Table 20.3 prints 'Melanoma in situ <1.0 mm' on the T1 row and leaves Tis blank, a layout shift; the words are split back to Tis and T1 as the existing card already had them.",
 "The Table 20.2 already on SkjssyAuKi (from an earlier run) omits the rows 'Rapidly growing' and 'Lymphovascular invasion'; resource fields are only appended to in a rerun, so that copy is unchanged and the complete table is placed on the other notes.",
 "Grabb Table 17.2 already on YpK8Z3AJE/ and EMIZx8mBqO is a rearranged two-column version; it stays, and the single-column page version is placed on the other Mohs cards.",
]
