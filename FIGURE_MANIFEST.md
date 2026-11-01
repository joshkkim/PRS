# Figure manifest

_Regenerated 2026-11-01 04:21 by `scripts/figmanifest.py` from the working collection. It is rebuilt after every `upd.py build`._

**306 of 6670 !Plastic Surgery notes have no image.** 311 of them sit in the 42 Grabb chapters below (a note tagged to two chapters is counted in both), 0 carry no Grabb chapter tag.
Figure reruns built: 27 of 42 chapters (3, 4, 5, 6, 9, 10, 11, 19, 21, 22, 23, 26, 40, 49, 62, 72, 75, 78, 80, 86, 88, 105, 108, 109, 110, 112, 113).

## What counts as missing

- **No image:** no field of the note holds an image. These are counted and listed by GUID in `figures/missing/chNNN.tsv`.
- **Not comprehensive:** a note that has an image may still lack figures or tables that are relevant to it. That cannot be read off the note. It is settled per chapter by a figure rerun, which places every figure and table of the chapter's scope on every card it is relevant to. Until a chapter's status is COMPLETE or CORE DONE, treat all of its cards as possibly lacking a relevant figure.
- **Open figures and tables** are the numbered figures and tables of the chapter's scope that are on no card and have not been omitted with a reason. The scope is the Grabb chapter plus the chapters of the other books listed in `figures/chapter_scopes.json`. That list is a proposal: a rerun confirms or edits it first.

## How to run one chapter

Say **`/anki-update figures 17`** (or "figure rerun for chapter 17"). One chapter per run is the safe unit. The run follows Card Instructions section U.9: figures and tables only, no new cards, no Text or Extra change, one package in `Cards/packages/`, and this manifest is ticked off by the build.
`/anki-update figures` with no number takes the next chapter in the order of the table below: chapters IN PROGRESS are finished before a PENDING chapter is begun. `/anki-update figures 17 core` limits the run to Grabb, Janis and Michigan.

## Chapters, most notes without an image first

| Ch | Chapter | Status | Notes | No image | Hand-written of those | Scope figures | On a card | Open | Open tables | Open by book |
|---|---|---|---|---|---|---|---|---|---|---|
| 92 | Tendon Transfers | IN PROGRESS 2026-10-26 | 182 | 3 | 1 | 129 | 127 | 0 | 0 of 22 |  |
| 35 | Facial Trauma | IN PROGRESS 2026-10-26 | 316 | 2 | 0 | 444 | 348 | 16 | 0 of 15 | Neligan 16 |
| 87 | Wrist Fractures and Dislocations | IN PROGRESS 2026-10-26 | 155 | 1 | 0 | 307 | 264 | 18 | 1 of 23 | Neligan 18 |
| 17 | Benign and Malignant Skin Conditions | IN PROGRESS 2026-10-09 | 509 | 1 | 1 | 173 | 172 | 0 | 0 of 34 |  |
| 2 | Wound Healing and Chronic Wounds | IN PROGRESS 2026-10-20 | 242 | 0 | 0 | 27 | 19 | 1 | 0 of 8 | Neligan 1 |
| 1 | Fundamental Principles | PENDING | 105 | 79 | 35 | 75 | 7 | 68 | 5 of 8 | Grabb 3, Janis 9, Mich 1, Neligan 44, Other 11 |
| 71 | Secondary Breast Reconstruction | PENDING | 57 | 44 | 0 | 15 | 0 | 15 | 3 of 3 | Janis 2, Neligan 13 |
| 67 | Optimizing Autologous Breast Reconstruction | PENDING | 54 | 42 | 7 | 80 | 1 | 79 | 10 of 10 | Janis 8, Neligan 45, OpTech 5, Flaps 21 |
| 63 | Breast Reduction | PENDING | 131 | 41 | 4 | 91 | 3 | 88 | 1 of 1 | Grabb 11, Janis 13, Neligan 46, OpTech 18 |
| 7 | Muscle and Fasciocutaneous Flaps | PENDING | 158 | 38 | 7 | 354 | 0 | 354 | 3 of 5 | Flaps 354 |
| 66 | Prosthetic Breast Reconstruction | PENDING | 43 | 38 | 0 | 167 | 3 | 164 | 13 of 13 | Grabb 2, Janis 4, Mich 6, Neligan 110, OpTech 19, Other 23 |
| 68 | Autologous Breast Flap Options | PENDING | 56 | 16 | 0 | 235 | 7 | 228 | 8 of 8 | Grabb 5, Neligan 125, OpTech 69, Flaps 29 |
| 8 | Nerve Repair and Reconstruction | PENDING | 95 | 6 | 0 | 134 | 24 | 110 | 27 of 32 | Grabb 2, Mich 4, Neligan 11, Green's 32, OpTech 27, Flaps 19, Other 15 |
| 12 | Lasers | PENDING | 17 | 0 | 0 | 4 | 0 | 4 | 0 of 0 | Grabb 4 |
| 70 | Breast Cancer-Related Lymphedema | PENDING | 81 | 0 | 0 | 16 | 16 | 0 | 0 of 2 |  |
| 22 | Cleft Lip and Palate Treatment | CORE DONE 2026-10-24 | 209 | 0 | 0 | 512 | 194 | 184 | 3 of 18 | Neligan 65, OpTech 119 |
| 6 | Skin Grafts and Substitutes | CORE DONE 2026-10-08 | 135 | 0 | 0 | 73 | 31 | 42 | 4 of 10 | Neligan 38, OpTech 4 |
| 11 | Local and Regional Anesthesia | CORE DONE 2026-10-21 | 90 | 0 | 0 | 108 | 70 | 38 | 11 of 42 | Janis 3, Neligan 6, Green's 7, OpTech 22 |
| 5 | Microsurgery | CORE DONE 2026-10-28 | 65 | 0 | 0 | 114 | 57 | 29 | 2 of 5 | Neligan 29 |
| 40 | Lip and Cheek Reconstruction | CORE DONE 2026-10-31 | 111 | 0 | 0 | 127 | 102 | 10 | 0 of 2 | Neligan 10 |
| 108 | Chest and Trunk Reconstruction | CORE DONE 2026-10-31 | 68 | 0 | 0 | 189 | 165 | 8 | 1 of 13 | Neligan 8 |
| 112 | Lymphedema | CORE DONE 2026-10-13 | 467 | 0 | 0 | 143 | 106 | 3 | 0 of 21 | Neligan 3 |
| 10 | Tissue Expansion | CORE DONE 2026-10-19 | 241 | 0 | 0 | 35 | 31 | 0 | 2 of 3 |  |
| 3 | Management of Scars | COMPLETE 2026-10-14 | 189 | 0 | 0 | 20 | 19 | 0 | 0 of 6 |  |
| 4 | Flap Design and Application | COMPLETE 2026-10-10 | 429 | 0 | 0 | 278 | 207 | 0 | 0 of 27 |  |
| 9 | Neuroma Pain | COMPLETE 2026-10-09 | 302 | 0 | 0 | 94 | 77 | 0 | 0 of 24 |  |
| 19 | Burn Reconstruction | COMPLETE 2026-10-22 | 77 | 0 | 0 | 151 | 132 | 0 | 0 of 39 |  |
| 21 | Lasers | COMPLETE 2026-10-28 | 89 | 0 | 0 | 39 | 31 | 0 | 0 of 9 |  |
| 23 | Cleft Embryology and Genetics | COMPLETE 2026-11-01 | 85 | 0 | 0 | 66 | 66 | 0 | 0 of 11 |  |
| 26 | Craniosynostosis and Plagiocephaly | COMPLETE 2026-10-26 | 113 | 0 | 0 | 181 | 114 | 0 | 0 of 11 |  |
| 49 | Fat Grafting | COMPLETE 2026-10-10 | 223 | 0 | 0 | 97 | 93 | 0 | 0 of 5 |  |
| 62 | Augmentation and Mastopexy | COMPLETE 2026-10-22 | 175 | 0 | 0 | 216 | 167 | 0 | 0 of 20 |  |
| 72 | Nipple-Areolar Reconstruction | COMPLETE 2026-10-20 | 82 | 0 | 0 | 44 | 40 | 0 | 0 of 0 |  |
| 75 | Liposuction Abdominoplasty Belt Lipectomy | COMPLETE 2026-10-22 | 115 | 0 | 0 | 234 | 135 | 0 | 0 of 30 |  |
| 78 | Functional Anatomy Upper Extremity | COMPLETE 2026-10-23 | 301 | 0 | 0 | 309 | 298 | 0 | 0 of 15 |  |
| 80 | Hand Infections | COMPLETE 2026-10-25 | 243 | 0 | 0 | 139 | 115 | 0 | 0 of 23 |  |
| 86 | Hand Fractures | COMPLETE 2026-10-19 | 240 | 0 | 0 | 239 | 233 | 0 | 0 of 9 |  |
| 88 | Distal Radius and Forearm Fractures | COMPLETE 2026-10-23 | 165 | 0 | 0 | 178 | 160 | 0 | 0 of 8 |  |
| 105 | Rheumatoid and Inflammatory Arthritis | COMPLETE 2026-10-26 | 73 | 0 | 0 | 135 | 132 | 0 | 0 of 23 |  |
| 109 | Abdominal Wall Reconstruction | COMPLETE 2026-10-09 | 199 | 0 | 0 | 106 | 87 | 0 | 0 of 4 |  |
| 110 | Lower Extremity Reconstruction | COMPLETE 2026-10-28 | 84 | 0 | 0 | 437 | 246 | 0 | 0 of 35 |  |
| 113 | Pressure Injury | COMPLETE 2026-10-25 | 97 | 0 | 0 | 62 | 59 | 0 | 0 of 11 |  |

Totals: 6868 chapter notes, 311 without an image, 1459 open figures and 94 open tables across all scopes.

Status: PENDING = no figure rerun yet. IN PROGRESS = a rerun plan exists but a note has no image or a core figure is open. CORE DONE = every note has an image and the scope the rerun declared is closed, with figures of the wider proposed scope still open. COMPLETE = nothing open.

## Notes with no Grabb chapter tag

137 notes, 0 without an image (`figures/missing/unfiled.tsv`). A chapter rerun reaches them only if it lists them: the rerun of the chapter shown after the arrow takes them in (its scope holds that book chapter). Groups by first resource tag:


## Scope of each chapter

- **1 Fundamental Principles**: grabb 1, janis 3, janis 17, michigan 2, prs_essentials 4, review_prs 2, neligan V1-1, neligan V1-2, neligan V1-7
- **2 Wound Healing and Chronic Wounds**: grabb 2, janis 1, janis 2, janis 10, michigan 1, neligan V1-15, review_prs 21, prs_essentials 5
- **3 Management of Scars**: grabb 3, janis 18, neligan V1-16
- **4 Flap Design and Application**: grabb 4, janis 4, janis 5, michigan 4, michigan 5, neligan V1-23, neligan V1-24, flaps 1, flaps 2, flaps 3, flaps 26, flaps 27, flaps 62, review_prs 26, prs_essentials 6, optech P5-37, optech P7-42, optech P7-51
- **5 Microsurgery**: grabb 5, janis 8, michigan 6, neligan V1-25, prs_essentials 22, flaps 25, flaps 28, flaps 29, flaps 30, neligan V1-8, neligan V1-32, neligan V1-34, neligan V6-41
- **6 Skin Grafts and Substitutes**: grabb 6, janis 19, michigan 3, neligan V1-17, optech P8-23, netter BP1, neligan V1-19, neligan V1-20, optech P2-10
- **7 Muscle and Fasciocutaneous Flaps**: grabb 7, flaps 31, flaps 32, flaps 33, flaps 34, flaps 35, flaps 36, flaps 37, flaps 38, flaps 39, flaps 40, flaps 41, flaps 42, flaps 43, flaps 44, flaps 45, flaps 46, flaps 47, flaps 49, flaps 52, flaps 53, flaps 54, flaps 55, flaps 56, flaps 59, flaps 60, flaps 61
- **8 Nerve Repair and Reconstruction**: grabb 8, janis 94, michigan 42, neligan V1-21, neligan V6-22, greens 30, review_prs 13, optech P6-30, optech P7-19, optech P7-27, optech P7-41, optech P8-48, flaps 24, flaps 68
- **9 Neuroma Pain**: grabb 9, janis 84, janis 87, neligan V4-6.1, neligan V4-6.2, neligan V4-6.3, neligan V6-31, greens 53, greens 50, neligan V6-40, netter BP12, netter 405, netter 406, netter 473, netter 474
- **10 Tissue Expansion**: grabb 10, janis 6, michigan 8, neligan V1-26, optech P3-05, optech P3-26, optech P5-36, optech P8-18, netter 10, netter 54, netter BP1, netter 253
- **11 Local and Regional Anesthesia**: grabb 11, janis 12, michigan 10, neligan V2-5, neligan V2-6, optech P6-01, netter 9, netter 59, netter 61, netter 140, netter 180, netter 197, netter 260, netter 261, netter 420, netter 452, netter 456, netter 459, netter 462, netter 465, janis 13, neligan V1-10, neligan V2-4, neligan V6-4, greens 1, review_prs 1, optech P3-01, optech P7-01, optech P7-02, optech P7-03, optech P7-04
- **12 Lasers**: grabb 12
- **17 Benign and Malignant Skin Conditions**: grabb 17, janis 16, janis 20, janis 23, michigan 13, michigan 14, neligan V1-29, neligan V1-30, neligan V3-30, review_prs 24, review_prs 25, prs_essentials 7, greens 58, optech P6-76, netter BP1
- **19 Burn Reconstruction**: grabb 19, grabb 18, janis 21, michigan 54, michigan 55, michigan 56, michigan 57, neligan V4-18, neligan V4-19, neligan V4-20, neligan V4-21, greens 57, review_prs 23, prs_essentials 24, optech P7-49, optech P7-50, optech P8-22, optech P8-24, optech P8-25, optech P8-26, optech P8-27, optech P8-31, optech P8-32
- **21 Lasers**: grabb 21, janis 11, michigan 11, neligan V2-8.4, prs_essentials 20, optech P1-16, neligan V2-39, optech P8-30
- **22 Cleft Lip and Palate Treatment**: grabb 22, grabb 23, janis 29, janis 30, janis 31, michigan 25, michigan 26, review_prs 7, prs_essentials 10, neligan V3-19.1, neligan V3-19.2, neligan V3-19.3, neligan V3-19.4, neligan V3-20, neligan V3-21.1, neligan V3-21.2, neligan V3-21.3, neligan V3-21.4, neligan V3-21.5, neligan V3-21.6, neligan V3-21.7, neligan V3-21.8, neligan V3-21.9, neligan V3-21.10, neligan V3-21.11, optech P8-01, optech P8-02, optech P8-03, optech P8-04, optech P8-05, optech P8-06, optech P8-07, optech P8-08, optech P8-09, optech P8-10, optech P8-11, optech P8-12, optech P8-13, optech P8-14, optech P8-15, neligan V3-28
- **23 Cleft Embryology and Genetics**: grabb 23, janis 24, neligan V3-18, michigan 25, michigan 26, janis 29, janis 30, review_prs 7, prs_essentials 10
- **26 Craniosynostosis and Plagiocephaly**: grabb 26, janis 26, michigan 27, neligan V3-25.1, neligan V3-25.2, neligan V3-25.3, neligan V3-25.4, review_prs 6, optech P2-01, optech P2-02, optech P2-03, optech P2-04, optech P2-05, optech P2-06, optech P2-07, optech P2-08, optech P2-09, optech P2-15
- **35 Facial Trauma**: grabb 35, janis 34, janis 35, janis 36, michigan 28, neligan V3-1, neligan V3-22, review_prs 5, ellis 1, ellis 2, ellis 3, ellis 4, ellis 5, ellis 6, ellis 7, ellis 8, ellis 9, ellis 10, ellis 11, ellis 12, ellis 13, ellis 14, optech P2-48, optech P2-49, optech P2-50, optech P2-51, optech P2-52, optech P2-53, optech P2-54, optech P2-55, optech P2-56, optech P2-57, optech P2-58, optech P2-59, optech P2-60, optech P2-61, optech P2-62, optech P2-63, optech P2-64, optech P2-65, optech P2-66, optech P2-67, optech P2-68, optech P2-69, optech P2-70, optech P2-71, optech P2-72, optech P2-73, optech P2-74, optech P2-75, optech P2-76, optech P3-02, optech P3-14, optech P8-71, netter 9, netter 10, netter 11, netter 13, netter 24, netter 25, netter 42, netter 45, netter 50, netter 52, netter 54, netter 55, netter 57, netter 61, netter 73, netter 94, netter 95, netter 97, netter 98, netter 134, neligan V3-5
- **40 Lip and Cheek Reconstruction**: grabb 40, janis 42, janis 44, michigan 21, netter 31, neligan V3-10, neligan V3-11, optech P3-15, optech P3-16, optech P3-17, optech P3-18, optech P3-19, optech P3-25, optech P3-26, optech P3-27, optech P3-28
- **49 Fat Grafting**: grabb 49, janis 107, michigan 9, neligan V1-22, neligan V2-16, neligan V5-4, optech P1-15, optech P4-32, optech P4-33, optech P1-36, optech P1-38, flaps 7
- **62 Augmentation and Mastopexy**: grabb 62, janis 49, janis 51, janis 52, janis 53, michigan 36, review_prs 11, prs_essentials 18, netter 194, netter 416, neligan V5-1, neligan V5-2, neligan V5-3, neligan V5-5, neligan V5-6, neligan V5-7, neligan V5-10, neligan V5-11, neligan V5-12, neligan V5-13, neligan V5-14, optech P4-01, optech P4-02, optech P4-03, optech P4-04, optech P4-06
- **63 Breast Reduction**: grabb 63, janis 54, neligan V5-8, neligan V5-9, optech P4-07, optech P4-08, optech P4-09
- **66 Prosthetic Breast Reconstruction**: grabb 66, janis 58, michigan 37, neligan V5-17, neligan V5-18, neligan V5-19, neligan V5-20, neligan V5-21, neligan V5-22, neligan V5-23, neligan V5-24, neligan V5-25, neligan V5-26, review_prs 10, prs_essentials 12, optech P4-13, optech P4-14, optech P4-15, optech P4-16, optech P4-17
- **67 Optimizing Autologous Breast Reconstruction**: grabb 67, janis 57, neligan V5-27, neligan V5-38, neligan V5-39, neligan V5-40, neligan V5-41, neligan V5-42, flaps 16, optech P4-24, neligan V5-48
- **68 Autologous Breast Flap Options**: grabb 68, neligan V5-28, neligan V5-29, neligan V5-30, neligan V5-31, neligan V5-32, neligan V5-33, neligan V5-34, neligan V5-35, neligan V5-36, neligan V5-37, neligan V5-49, flaps 57, flaps 58, optech P4-18, optech P4-19, optech P4-20, optech P4-21, optech P4-22, optech P4-23, optech P4-25, optech P4-26, optech P4-27, optech P4-28
- **70 Breast Cancer-Related Lymphedema**: grabb 70, neligan V5-47
- **71 Secondary Breast Reconstruction**: grabb 71, janis 59, neligan V5-43, neligan V5-50
- **72 Nipple-Areolar Reconstruction**: grabb 72, janis 60, neligan V5-51, optech P4-29, optech P4-30, optech P4-31, netter 188, netter 189
- **75 Liposuction Abdominoplasty Belt Lipectomy**: grabb 75, grabb 74, janis 118, janis 120, janis 122, michigan 33, neligan V2-25.1, neligan V2-25.2, neligan V2-25.3, neligan V2-26, neligan V2-27, neligan V2-28, neligan V2-29, neligan V2-31, neligan V2-32, neligan V2-33, neligan V2-34, review_prs 30, prs_essentials 19, optech P5-12, optech P5-13, optech P5-14, optech P5-15, optech P5-16, netter 529
- **78 Functional Anatomy Upper Extremity**: grabb 78, janis 70, janis 71, michigan 38, neligan V6-1, neligan V6-2, neligan V6-3, primus 1, primus 2, primus 3, primus 4, primus 5, primus 6, primus 7, primus 8, primus 9, netter 421, netter 422, netter 423, netter 424, netter 425, netter 426, netter 427, netter 428, netter 431, netter 432, netter 433, netter 434, netter 435, netter 436, netter 437, netter 438, netter 440, netter 449, netter 450, netter 457, netter 458, netter 461, netter 463, netter 464, netter 468
- **80 Hand Infections**: grabb 80, janis 95, michigan 48, michigan 52, neligan V6-15, greens 2, greens 52, review_prs 22, optech P6-04, netter 451, netter 453, greens 3
- **86 Hand Fractures**: grabb 86, janis 76, janis 77, neligan V6-5, neligan V6-7, greens 7, greens 8, review_prs 17, optech P6-05, optech P6-06, optech P6-07, optech P6-08, optech P6-09, optech P6-10, optech P6-11, optech P6-12
- **87 Wrist Fractures and Dislocations**: grabb 87, janis 73, janis 74, netter 442, netter 443, netter 444, netter 445, netter 447, greens 13, greens 16, optech P6-14, optech P6-15, optech P6-16, optech P6-17, optech P6-18, optech P6-19, optech P6-20, optech P6-21, optech P6-22, neligan V6-8
- **88 Distal Radius and Forearm Fractures**: grabb 88, janis 75, michigan 39, netter 429, netter 430, netter 439, netter 441, netter 460, optech P6-23, greens 15, greens 21
- **92 Tendon Transfers**: grabb 92, janis 82, greens 31, review_prs 20, neligan V6-25, optech P6-31, optech P6-32, optech P6-33, optech P6-34, netter 420, netter 462, netter 466, netter 467, netter 469
- **105 Rheumatoid and Inflammatory Arthritis**: grabb 105, janis 98, michigan 43, neligan V6-19, greens 55, optech P6-24, netter 448, netter 454, netter 455
- **108 Chest and Trunk Reconstruction**: grabb 108, janis 61, janis 63, michigan 49, neligan V4-10, neligan V4-11, neligan V4-12, flaps 11, flaps 17, review_prs 12, prs_essentials 13, optech P5-01, optech P5-02, optech P5-03, optech P5-04, optech P5-05, optech P5-06, optech P5-32, optech P5-33, optech P5-34, optech P5-35, neligan V3-32
- **109 Abdominal Wall Reconstruction**: grabb 109, janis 62, neligan V4-13, flaps 18, optech P5-07, optech P5-08, optech P5-09, optech P5-10, optech P5-11, optech P8-65, optech P8-66, netter 252, netter 253, netter 254, netter 255, netter 256, netter 258, netter 259, netter 260
- **110 Lower Extremity Reconstruction**: grabb 110, janis 67, janis 68, michigan 51, neligan V4-1, neligan V4-2, neligan V4-4, neligan V4-5, neligan V4-7, neligan V4-8, neligan V4-9.1, neligan V4-9.2, neligan V4-9.3, flaps 13, flaps 22, flaps 48, flaps 50, flaps 51, review_prs 14, prs_essentials 16, optech P7-05, optech P7-11, optech P7-12, optech P7-13, optech P7-14, optech P7-15, optech P7-16, optech P7-18, optech P7-20, optech P7-24, optech P7-25, optech P7-26, optech P7-32, optech P7-33, optech P7-43, optech P7-44, netter 482, netter 483, netter 485, netter 490, netter 491, netter 492, netter 496, netter 503, netter 507, netter 508, netter 509, netter 510, netter 511, netter 512, netter 513, netter 514, netter 520, netter 521, netter 522, netter 523, netter 524, netter 525, netter 527, netter 529, netter 531, netter 532, netter 533
- **112 Lymphedema**: grabb 112, grabb 70, janis 69, prs 26, neligan V1-28, neligan V4-3.1, neligan V4-3.2, neligan V4-3.3, neligan V4-3.4, neligan V4-3.5, neligan V5-47, optech P4-34, optech P7-45, optech P7-46, optech P7-47, optech P7-48, flaps 8, netter 7, netter 407, netter 475, neligan V4-3.6
- **113 Pressure Injury**: grabb 113, janis 66, michigan 50, neligan V4-16, prs_essentials 14, optech P5-29, optech P5-30, optech P5-31, optech P8-28, optech P8-29, netter 334, netter 484, netter 493, netter 494
