# AI-card audit and remediation — final report (2026-09-06)

All changes were applied **to the working copy** of the profile at `~/Documents/Anki/joshkikm/collection.anki2` (the protected `Anki2` folder could not be shared). Nothing was deleted. No new media files were added — only crops already in `collection.media` were propagated. To carry the work into the live profile, either quit Anki and copy `collection.anki2` over the live one, or replay the 14 `audit/chNNN_remediation.tsv` files (`anki_tools.py import --apply`) and 14 `chNNN_suspend.txt` lists (`anki_tools.py suspend --tag "!!PSU::Proposed.Delete" --apply`) onto a fresh copy; both are idempotent by GUID. Then run Tools → Check Database, Tools → Check Media, and **Tools → Empty Cards** (11 ch062 notes lost cloze indices, listed below).

## Scope and what was left alone

- **Audited: 2,580 notes** in 14 chapters — the 2,004 notes written by the July–September chapter runs (ch 003, 017, 009, 004, 049, 080, 087, 086, 026) plus the 576 June-import notes that carry `[Book Ch. N]` citation tokens (ch 080 earlier batch, 078, 072, 109, 092, 062). Membership came from the archival TSVs / GUID lists, not from chapter tags.
- **Reference standard, never edited: 1,347 hand-written notes.** 1,304 with Anki-native GUIDs from the 2026-07-06 import, 6 written by hand after that date (`MyiJ]p65yb`, `ow&*L/O!lo`, `bqp8#kXIJR`, `QfI,;[5f:K`, `v:3m?^J`lY`, `p9X,Jpf)-w`), and **37 notes that the base64-GUID heuristic had wrongly classed as AI** (10 tissue-expansion notes under Grabb (010) and 27 scattered under (006)/(007)/(035)/(063)/(022)/(012)/(075)/(112)/(004)/(005)/(067)/(108)). Those 37 have pasted screenshots with source links, the user's `<u>` habit and typos, and no citation token in any resource field — they are yours. They were removed from the audit set before any edit; nothing was written to them.
- **Hand-written notes that AI runs had updated in place** (18 in ch086, 20 in ch009, 28 in ch004, 3 in ch003): only the AI-added resource fields were inspected; none needed changes beyond what the earlier chapters already recorded.

## Headline numbers

| | Count |
|---|---|
| Notes audited | 2,580 |
| Edited (stem, Extra, tags or figure) | 1,158 |
| Normalized only (range form, terminal period) | 44 |
| Left alone (passed the rubric as written) | 1,082 |
| Suspended + `!!PSU::Proposed.Delete` | 296 (151 duplicates, 134 trivia, 11 other) |
| Split | 0 — no new notes were created (ground rule); over-long stems were trimmed or the qualifier moved to Extra instead |
| Merged | 26 keeper notes absorbed a unique Extra detail, figure or tag from a duplicate before the duplicate was suspended (ch080: 7, ch072: 5, ch049: 4, ch004: 3, others: 7); the other duplicates added nothing the keeper lacked |
| Figure placements added (existing crops propagated) | 164 |
| `!!PSU::Needs.Figure::<Topic>` (no crop exists) | 69 (Hand 48, Craniofacial 12, Scars 4, Skin 2, Peripheral.Nerve 3) |
| `!!PSU::Needs.Review` notes in the audited set | 64 (60 new flags from this pass — 22 of them the unsourced ch026 notes — and 4 pre-existing run flags kept) |

Edit reasons across the 1,202 edited/normalized notes (a note can carry several): Extra rewritten to fragments 240+ · stems over 160 characters 213 · duplicates 151 · trivia 134 · figure added or flagged 126 · book/author named in the stem 124 · landmark authorship cards 103 · narration in Extra 100 · semicolons/parentheticals 52+ · en-dash ranges 15 · guessable clozes 10.

## Criteria that were not mechanically applicable (judgment calls)

- **A2 explanatory tail, A3 hedges, A6 terminology, B4 guessability, B6 trivia, B7 duplicate, D1 figure category, F1 accuracy** were read card by card; the counters only find the mechanical subset (length, indices, punctuation, symbols).
- **B2 ≤ 3 cloze indices** could not be satisfied without removing indices on 11 dense ch062 notes (4–6 clozes each). Those were reduced anyway; the orphaned card templates are now empty and need **Tools → Empty Cards** once: `WjNXWnNJRI`, `nQJfm6cRYT`, `wzfThRBqmF`, `TmEUqUbFQ0`, `n4EQBuFpbI`, `TtxZvGBrPq`, `xZw39GRsG0`, `MgbMZHuCb2`, `omLCbd72g7`, `WJIE9T4Rce`, `7SRqpDmvtC`. Every other chapter kept its index set intact.
- **D1 figures** could only be propagated where a crop already existed. No crops exist for Grabb ch 86, 87, 92 (or Janis 73–76, 82) or for the ch026 craniometric points, so those cards carry `Needs.Figure` tags rather than images. The 20 `[FIGURE — manual crop]` placeholders in ch078/ch092 source fields were removed (ch078: replaced by the real crop; ch092: tagged).
- **§8b landmark cards:** authorship-only cards were suspended only when the finding is carded elsewhere (the reason names the keeper GUID); cards holding a unique finding were re-clozed on the finding with the author as plain text.
- **F1 unsupported cards:** the 22 fontanelle/craniometric notes in ch026 (added 2026-07-22) have no source text in any field, so they received only mechanical fixes and a `Needs.Review` tag; nothing was rewritten from memory. Three ch062 `Board.Recall` split cards and two ch062 landmark cards are in the same state.

## Verification run after the last apply

All 2,580 audited notes re-read from the collection: 0 stems over 160 rendered characters among edited notes, 0 notes with more than 3 indices, 0 `<img>` references to files missing from `collection.media`, 0 placeholders left, first-field checksums match Anki's algorithm on every edited note, and all 296 suspended notes have every card at `queue = -1` with the `Proposed.Delete` tag. Per-chapter `remediation` blocks are in `CHAPTER_STATUS.json`; the full before/after tables are `audit/chNNN_before_after.md`.

## Per-chapter counts

| Chapter | Notes audited | Edited | Normalized only | Left alone | Suspended (Proposed.Delete) | Figure placements added | Needs.Figure | Needs.Review |
|---|---|---|---|---|---|---|---|---|
| 003 Management of Scars | 190 | 89 | 0 | 73 | 28 | 15 | 4 | 5 |
| 017 Benign and Malignant Dermatologic Condit | 513 | 185 | 11 | 277 | 40 | 15 | 2 | 16 |
| 009 Management of Neuroma Pain | 306 | 132 | 13 | 133 | 28 | 16 | 3 | 0 |
| 004 Principles of Flap Design and Applicatio | 290 | 168 | 0 | 109 | 13 | 68 | 0 | 8 |
| 049 Fat Grafting in Plastic Surgery | 256 | 111 | 0 | 108 | 37 | 0 | 0 | 4 |
| 080 Hand Infections | 282 | 52 | 5 | 122 | 103 | 7 | 0 | 1 |
| 087 Management of Wrist Fractures and Disloc | 143 | 47 | 10 | 80 | 6 | 0 | 31 | 0 |
| 086 Management of Hand Fractures and Fractur | 117 | 44 | 1 | 68 | 4 | 0 | 6 | 0 |
| 026 Nonsyndromic Craniosynostosis and Deform | 23 | 23 | 0 | 0 | 0 | 0 | 12 | 22 |
| 078 Functional Anatomy of the Upper Extremity | 104 | 52 | 1 | 46 | 5 | 34 | 0 | 0 |
| 072 Nipple-Areolar Reconstruction | 103 | 67 | 0 | 12 | 24 | 0 | 0 | 0 |
| 109 Abdominal Wall Reconstruction | 93 | 61 | 2 | 28 | 2 | 9 | 0 | 3 |
| 092 Tendon Transfers | 92 | 65 | 1 | 25 | 1 | 0 | 11 | 0 |
| 062 Augmentation Mammoplasty and Mastopexy | 68 | 62 | 0 | 1 | 5 | 0 | 0 | 5 |
| **Total** | **2580** | **1158** | **44** | **1082** | **296** | **164** | **69** | **64** |

## Needs.Figure tags by topic

- `!!PSU::Needs.Figure::Hand`: 48
- `!!PSU::Needs.Figure::Craniofacial`: 12
- `!!PSU::Needs.Figure::Scars`: 4
- `!!PSU::Needs.Figure::Peripheral.Nerve`: 3
- `!!PSU::Needs.Figure::Skin`: 2

## Needs.Review notes (64)

| Ch | GUID | Reason | Stem |
|---|---|---|---|
| 003 | `b6x6DeXQrE` | Needs.Review stays (collagen-ratio direction conflict); stem passes | The type I to type III collagen ratio is 3.5:1 in normal scar, 2:1 in hypertrophic scar, a |
| 003 | `KwcS4JNnWq` | A1 attribution; Needs.Review stays (timing conflict with your KCfTSGz>2A) | Silicone application starts 1 to 2 weeks after surgery and continues for at least 3 months |
| 003 | `CFa4B0p8fA` | Needs.Review stays (recurrence-rate conflict) | Superficial radiation immediately after keloid resection reduces recurrence to rates as lo |
| 003 | `LIjTwMIo06` | A1 attribution; Needs.Review stays | Adjuvant keloid radiation is typically a 3-day course and is well tolerated. |
| 003 | `n2YWlD+jDp` | E1 ranges; fig 3.2; Needs.Review stays | Keloid recurrence is 50-80% after excision alone, 40-50% with added steroid, and 10-30% wi |
| 017 | `/aLg7d7F6+` | A1 attribution; Needs.Review stays | Langerhans cells, macrophages, mast cells, and fibroblasts derive from mesoderm. |
| 017 | `D5SPzQXf+Y` | Needs.Review stays (pyridine vs pyrimidine) | Shorter UVB penetrates the epidermis and is the most carcinogenic, damaging DNA by forming |
| 017 | `MDuoA9RjWh` | A1 attribution; A4 em dash; Needs.Review stays | Nevus sebaceous of Jadassohn has a 2.5% rate of malignant transformation, 1.1% to basal ce |
| 017 | `6iKLF0XitD` | A1 attribution; Needs.Review stays | High-risk, larger basal cell carcinomas of the trunk or extremities get 10 mm margins. |
| 017 | `gGInjCLwuk` | A1 attribution; Needs.Review stays | Actinic keratosis transforms to squamous cell carcinoma in 0.60% at 1 year and 2.57% at 4  |
| 017 | `w9Pnvx20D+` | A1 attribution; Needs.Review stays | Average latency from wound to diagnosis of Marjolin ulcer is 29 years. |
| 017 | `fgx16gh1Ze` | Needs.Review stays | Melanoma is the least likely skin cancer to develop (5%) but causes the majority of skin c |
| 017 | `6FKJJgLAAB` | A1 attribution; Needs.Review stays | A congenital nevus carries a 6% lifetime melanoma risk, depending on size. |
| 017 | `Wv586jDe2x` | Needs.Review stays | Desmoplastic melanoma is rare and aggressive locally but does not easily metastasize. |
| 017 | `lPMpynWl8A` | A1 "per Janis"; Needs.Review stays | Full-thickness biopsy is not required in subungual melanoma, as it offers no prognostic in |
| 017 | `F/DEjeb61S` | A1 attribution; Needs.Review stays | Melanoma wide local excision margins are 1 cm for lesions up to 1 mm and 2 cm for lesions  |
| 017 | `N29olQNaWm` | Needs.Review stays; B1 trim | Merkel cell carcinoma gets a wide 1- to 2-cm excision to fascia or pericranium, regardless |
| 017 | `AtbCy08zpG` | A1 "in Grabb"; Needs.Review stays | Dermatofibrosarcoma protuberans gets a 2- to 4-cm lateral margin with excision of the inve |
| 017 | `nm4P5vVT58` | C2 Extra narration; Needs.Review stays | Sunscreen SPF values were developed to block UVB, wavelength 290 to 320 nm. |
| 017 | `O19UmeOcm6` | pre-existing run flag kept (see CHAPTER_STATUS needs_review) | Elastin interdigitates with collagen, is important in skin recoil, and is composed of the  |
| 017 | `u73u+lBsAK` | pre-existing run flag kept (see CHAPTER_STATUS needs_review) | Squamous cell carcinoma in situ is also called Bowen disease and is a flat, scaling, pink  |
| 004 | `yu4MVfuMVX` | Needs.Review stays | Early flaps were designed with the tenet that flap length could not be greater than 1.5 ti |
| 004 | `W5Dos839mT` | A1 attribution; Needs.Review stays; fig 4-1 | The random-flap limit of three times the base width is the 3:1 rule. |
| 004 | `xGPklQWdN8` | A1 attribution; Needs.Review stays | Random pattern flap length is limited to about 2:1 in the lower extremity and up to 4:1 in |
| 004 | `b8caKhzYgu` | A1 attribution; Needs.Review stays | Mathes and Nahai type II muscles include the soleus, gracilis, rectus femoris, and biceps  |
| 004 | `6jCWbtKcLj` | C1 Extra to bracket; Needs.Review stays | A prefabricated flap can be raised on its new vasculature after approximately 6 to 8 weeks |
| 004 | `zHOSjZT26P` | A1 attribution; Needs.Review stays | Aeromonas hydrophila is resistant to amoxicillin-clavulanate and all cephalosporin generat |
| 004 | `j+hD6O/gOM` | A1 attribution; Needs.Review stays | The interval between delay and the definitive procedure is usually 2 weeks. |
| 004 | `/xthuh+hzr` | A1 exam attribution; Needs.Review stays | Balancing delay against ingrowth from the recipient bed, the optimal delay duration is 7 d |
| 049 | `bnMwphSa/D` | A1 "In Grabb"; Needs.Review stays | The wet technique uses a 1:1 ratio of infiltrate to fat harvest, the superwet technique 3: |
| 049 | `iDfCueVOfj` | Needs.Review stays | Some surgeons overfill the recipient site by up to 20% to compensate for resorption, but t |
| 049 | `8mXSYwDk0z` | pre-existing run flag kept (see CHAPTER_STATUS needs_review) | In irradiated tissue, fat grafting reduces epidermal thickening, dampens fibrosis, and res |
| 049 | `xsYtTwkXop` | pre-existing run flag kept (see CHAPTER_STATUS needs_review) | In irradiated breast skin, fat grafting decreases collagen deposition, attenuates the thic |
| 080 | `dLsEzjdaGD` | Needs.Review stays (LRINEC OCR) | On the LRINEC score, a composite of >=8 indicates a high likelihood of necrotizing infecti |
| 026 | `4LD0E9hsHa` | C2 "Common trap" narration in Extra; F1 no source text in any field; unverifiable against Grabb/Janis ch26 | Fontanelles are the membranous gaps between converging cranial sutures; on closure each be |
| 026 | `gzqpfakwXC` | F1 no source text in any field; unverifiable against Grabb/Janis ch26 | The anterior (bregmatic) fontanelle closes into the bregma. |
| 026 | `kCA2u03v0q` | F1 no source text in any field; unverifiable against Grabb/Janis ch26 | The posterior (lambdoid) fontanelle closes into the lambda. |
| 026 | `rEh2daTU8h` | C1 Extra; F1 no source text in any field; unverifiable against Grabb/Janis ch26 | The sphenoidal (anterolateral) fontanelle closes into the pterion. |
| 026 | `aM9gbIRvwd` | C1 Extra; F1 no source text in any field; unverifiable against Grabb/Janis ch26 | The mastoid (posterolateral) fontanelle closes into the asterion. |
| 026 | `JEC/OYZZ1q` | F1 no source text in any field; unverifiable against Grabb/Janis ch26 | The anterior fontanelle lies where the metopic, sagittal, and both limbs of the coronal su |
| 026 | `tl//71j+sj` | F1 no source text in any field; unverifiable against Grabb/Janis ch26 | The posterior fontanelle lies where the sagittal suture meets both limbs of the lambdoid s |
| 026 | `oDr0csZkXe` | C2 narration in Extra; F1 no source text in any field; unverifiable against Grabb/Janis ch26 | The pterion is the confluence of the coronal, sphenofrontal, sphenoparietal, and sphenosqu |
| 026 | `oQft9gPx3L` | F1 no source text in any field; unverifiable against Grabb/Janis ch26 | The asterion is where the lambdoid, occipitomastoid, and parietomastoid sutures converge. |
| 026 | `pF1NH/1VoE` | E1 en dash; A4 parenthetical to Extra; F1 no source text in any field; unverifiable against Grabb/Janis ch26 | The anterior fontanelle closes at 9 to 18 months. |
| 026 | `6z6eB9pJuT` | E1 en dash; F1 no source text in any field; unverifiable against Grabb/Janis ch26 | The posterior fontanelle closes at 1 to 3 months. |
| 026 | `T8NLCmHoUM` | A5 tilde; F1 no source text in any field; unverifiable against Grabb/Janis ch26 | The sphenoidal fontanelle closes at about 6 months. |
| 026 | `bQCHXZTpsW` | E1 en dash; F1 no source text in any field; unverifiable against Grabb/Janis ch26 | The mastoid fontanelle closes at 6 to 18 months. |
| 026 | `w2T5NC4eI/` | F1 no source text in any field; unverifiable against Grabb/Janis ch26 | The metopic suture is the only major calvarial suture that physiologically fuses in infanc |
| 026 | `TSc+Pd6GFJ` | E1 en dashes; A5 tilde; F1 no source text in any field; unverifiable against Grabb/Janis ch26 | The metopic suture physiologically fuses at 3 to 9 months, radiographically complete by 8  |
| 026 | `e+dVsEtJcp` | A5 tilde; C2 narration in Extra; F1 no source text in any field; unverifiable against Grabb/Janis ch26 | Metopic suture persistence into adulthood, metopism, is a normal variant in about 10%. |
| 026 | `9SHrD330wT` | F1 no source text in any field; unverifiable against Grabb/Janis ch26 | Premature fusion of the metopic suture with a ridged forehead produces trigonocephaly. |
| 026 | `189dj1HdyY` | F1 no source text in any field; unverifiable against Grabb/Janis ch26 | The pterion is the thinnest part of the lateral skull. |
| 026 | `O162m47JLW` | C1 Extra; F1 no source text in any field; unverifiable against Grabb/Janis ch26 | The pterion overlies the anterior division of the middle meningeal artery. |
| 026 | `Ql06TBVFrf` | E1 en dash; F1 no source text in any field; unverifiable against Grabb/Janis ch26 | The asterion overlies the transverse-sigmoid sinus junction. |
| 026 | `dNpn+jqAOc` | C1 Extra; F1 no source text in any field; unverifiable against Grabb/Janis ch26 | The asterion is the surface landmark for retrosigmoid burr holes. |
| 026 | `9pM68aUpjY` | C2 narration in Extra; F1 no source text in any field; unverifiable against Grabb/Janis ch26; B1 trim | A bulging anterior fontanelle signals raised intracranial pressure, a sunken one volume de |
| 109 | `JFW4fqBsAk` | F1 no source text in any field | Intrinsic factors for hernias include collagen disorders and neurologic diseases. |
| 109 | `+vED8iu4gJ` | Needs.Review stays; C1 Extra | Lateral to the semilunar line, the two deepest muscular/fascial layers are the transversal |
| 109 | `ZPGj6wzcWC` | Needs.Review stays; C1 Extra | Midweight meshes tend to have the most favorable long-term complication profile, balancing |
| 062 | `omLCbd72g7` | B2 four indices; A4 parenthetical; B1; F1 no source text in any field | The High Five system of Tebbetts and Adams (2005) uses five measurements for five augmenta |
| 062 | `7SRqpDmvtC` | §8b cloze the finding; F1 no source text in any field | Fourth and fifth generation saline and silicone implants rupture at about 1% per year (Cal |
| 062 | `VWmsluumfl` | F1 no source text in any field (Board.Recall split card) | Submuscular breast implant placement has lower capsular contracture rates than subglandula |
| 062 | `0FsZag3KBQ` | F1 no source text in any field (Board.Recall split card) | Circumareolar mastopexy tends to widen the breast and decrease projection. |
| 062 | `BGlagcoxTj` | F1 no source text in any field (Board.Recall split card) | An implant insertion sleeve is protective against capsular contracture, not a risk factor. |

## Proposed.Delete — suspended notes (296)

| Ch | GUID | Reason |
|---|---|---|
| 003 | `2Giw4Wt3yF` | B7 duplicate: hypertrophic-within / keloid-beyond pair already exists as your cards iJx8J:hcD$ and H9DtY~-77# |
| 003 | `HmwSHwDMdK` | B6 trivia + A1 attribution: "behaves like a benign skin tumor" is a figure of speech, not a testable fact |
| 003 | `9GtRsBaWnM` | B7 duplicate of your H&HS|bS2^p (scarless first two trimesters) and Qgjt53/lLW |
| 003 | `y2oFEJCpj1` | B6 trivia: etymology (Greek chele) |
| 003 | `4L2lS3rBDy` | B7 duplicate of OhqtSqMKS+ (adult scars lack appendages) and B4 guessable (examples name the answer) |
| 003 | `mVTcVj082E` | B7 duplicate: max VSS score 13 lives in y3ufSYz+tl Extra |
| 003 | `1rl7IJCSHP` | B6 trivia: validation-study detail (which items drive the overall opinion) |
| 003 | `Zh/mJ/eDrf` | B6 trivia: validation-study detail |
| 003 | `m7gRLlT75W` | B6 no testable fact ("studies are small and underpowered") |
| 003 | `Ea6rAJ2Sr2` | B7 merged into 6VwOSf34o9 (radiation timing after excision); discrepancy recorded there |
| 003 | `XqpRs6/f1c` | B7 duplicate of n2YWlD+jDp (50-80%) and your jG`99+`qP! (multimodal therapy) |
| 003 | `iSJpHbx4pV` | B7 duplicate of CClE/B/iSi and Ptw98e5RHP (ablative CO2 laser for hypertrophic scar) |
| 003 | `rB28yYN0zf` | B6 landmark card tests "who published" not a finding; finding lives in ZYKm28NzVo |
| 003 | `BgAPOMvbv5` | B6 landmark card tests "who published"; no finding |
| 003 | `/YoAsPeak0` | B6 low-yield grouping of risk factors from a review |
| 003 | `9GQPH/jzJo` | B6 landmark card tests "who published"; VSS facts live in y3ufSYz+tl |
| 003 | `qCyxx8omFd` | B6 landmark card tests authorship of a Cochrane review |
| 003 | `FGrfRFFkeG` | B6 trivia: risk ratio from a review |
| 003 | `xRg5jSVMp/` | B6 landmark card tests authorship of a review |
| 003 | `054HmpcZmk` | B6 landmark card tests authorship of a review |
| 003 | `SVcL0mvTI+` | B6 landmark card tests a paper title |
| 003 | `RMKf0yk4iB` | B6 landmark card with no finding |
| 003 | `L6U/Kb+l+v` | B6 landmark card with no finding |
| 003 | `vjjM+GnnrN` | B6 landmark card tests authorship of a review |
| 003 | `7D72p6v9qX` | B6 landmark card tests authorship of a review |
| 003 | `FISeZPtNXT` | B7 duplicate of 3JeaFnEHkU (pressure garment mechanism) |
| 003 | `Awm54Ix1u/` | B7 duplicate of uIJHqAzyhZ (keloid collagen disorganized vs hypertrophic parallel); Extra merged there |
| 003 | `vmq5t1WDJ8` | B7 duplicate of your jG`99+`qP! (keloids require multimodal therapy) |
| 017 | `/CB6+2wmVw` | B6 trivia: skin as 16% of body weight; Extra is etymology |
| 017 | `ZUhOgQB/hW` | B6 trivia: embryologic week of periderm |
| 017 | `7Z7ZBC7T52` | B6 trivia: embryologic week of intermediate layer |
| 017 | `vgtJTzOHoB` | B6 trivia: embryologic week |
| 017 | `UTkhrkvR+U` | B6 trivia: embryologic week of epidermal ridges |
| 017 | `UVNHJMjss0` | B6 trivia: embryology narrative, no board fact |
| 017 | `yznUgVXZZ2` | B6 trivia: embryology of hair papillae |
| 017 | `NMU1O7QkmF` | B6 trivia: embryology of sebaceous buds |
| 017 | `0dGL6f/jMn` | B6 trivia: embryology of sweat gland buds |
| 017 | `9u8g7ID8eP` | B6 trivia: dermis 30x thicker |
| 017 | `ei3T/8QvCW` | B6 trivia: literature-review percentage; adulthood fact lives in GRf0IU/15z |
| 017 | `YpChi7KAH7` | B7 duplicate of 4dexZkIMNs (4 mm low-risk BCC margin); tags moved there |
| 017 | `+FMeMqPEhh` | B6 trivia: "more than 26 subtypes" |
| 017 | `R0XIzNltiv` | B6 trivia: 38.5% mixed histologic patterns |
| 017 | `2ze/HJWzez` | B6 landmark card tests a year/author; Queyrat eponym lives in 2SRxz1jwzH |
| 017 | `erEC1SI1VU` | B6 trivia: guideline year; categories live in Ys5zq4mxPK |
| 017 | `VZe6c3fJXZ` | B6 trivia: which AJCC edition first staged cSCC |
| 017 | `7ey4WcdzF0` | B6 trivia: annual incidence growth |
| 017 | `CLD5zNX8LA` | B6 trivia: 2016 case count |
| 017 | `PiEYmUCHZP` | B6 trivia: rank of melanoma among cancers in women |
| 017 | `wXEfVCAZDV` | B6 trivia: lifetime odds by sex |
| 017 | `E9AuIufp9m` | B6 trivia: incidence crossover by age and sex |
| 017 | `teHuI07kPK` | B6 trivia: hair-color risk multipliers |
| 017 | `ZG8myCnplh` | B6 no testable fact ("diagnosed through histopathology") |
| 017 | `IU7JUg8XCP` | B6 trivia: AJCC edition year |
| 017 | `3OjOP0zETf` | B7 duplicate of I7HQXVcAdc (liver metastasis worst prognosis) |
| 017 | `XsIkNWV7PC` | B6 trivia: failed vaccine names |
| 017 | `41SN/pQfKI` | B6 no testable fact (origin unknown) |
| 017 | `xZfiy0p/h0` | B6 weak: "may be construed as a cyst" |
| 017 | `g7JjKtLNcQ` | B6 landmark card tests authorship only |
| 017 | `TW8aZ3k7MN` | B6 landmark card tests authorship only |
| 017 | `Dr4oyueMAP` | B6 landmark card tests authorship only |
| 017 | `M+PMBQoFUj` | B6 landmark card tests authorship only |
| 017 | `SSnuRo8ovz` | B6 landmark card tests authorship only |
| 017 | `sdr6jRRaRl` | B6 landmark card tests authorship only |
| 017 | `r/Pfawvfwb` | B6 landmark card tests authorship only |
| 017 | `g0EaZEhWP8` | B6 landmark card tests authorship only |
| 017 | `pDmXDcF8ij` | B6 landmark card tests authorship only |
| 017 | `J69gmSwK0Z` | B6 landmark card tests authorship only |
| 017 | `MKWAL7osyg` | B7 duplicate of pKU78z4rZz (BCC arises in stratum basale) |
| 009 | `m53EFeXjWW` | B6 no board fact (quality of life, healthcare costs) |
| 009 | `oXb4fzAHG5` | B6 weak ("not all neuromas are symptomatic"); covered by fotPoVD8kY |
| 009 | `azlrT6H0c3` | B6 no testable fact (pathobiology unclear) |
| 009 | `Cu/2BIaTl/` | B6 no testable fact (workup begins with history) |
| 009 | `LRsGNc1IrJ` | B6 trivia: study enrollment numbers; recovery rate lives in v7hBubE4os |
| 009 | `hn3QMiuHph` | B6 low-yield cost comparison |
| 009 | `jECtoRD0+S` | B6 weak (implantation is simple) |
| 009 | `t6zNnfYtre` | B6 historical statement, no testable fact |
| 009 | `YVpBJABdy2` | B6 historical statement, no testable fact |
| 009 | `rhhY/sg4rk` | B7 duplicate of 4OpvGSdzgt (traction neurectomy is passive) |
| 009 | `lcoCWBKRyO` | B6 no testable fact (limited applications, mixed results) |
| 009 | `If4meeBgDj` | B6 landmark card tests authorship only |
| 009 | `v/0AF/JREm` | B6 animal-model statement |
| 009 | `tTDt83d+OM` | B6 no testable fact (outcomes still desired) |
| 009 | `2rMiztLhId` | B6 animal-model statement |
| 009 | `wmsgGz68eO` | B6 no testable fact (cost and reimbursement) |
| 009 | `GHRbKJGugy` | B6 product statement, no fact |
| 009 | `7Yu5FniirZ` | B6 landmark card tests authorship; silicone-cap fact lives in CBwZUw6YHD |
| 009 | `lKl1bTylP7` | B6 landmark card tests authorship only |
| 009 | `8jAML7gtbU` | B6 landmark card tests authorship only |
| 009 | `mEBBUr+Znw` | B6 trivia: sevenfold efficiency statistic |
| 009 | `6wklNbSpjD` | B6 landmark card tests authorship only |
| 009 | `SCLEK5G0kX` | B6 landmark card tests authorship only (animal model) |
| 009 | `eybdrreSVm` | B7 duplicate of hqVul/fdl4 (RPNI or TMR at the time of amputation) |
| 009 | `az7uhMGWsw` | B7 duplicate of TRa1tRU5h7 and ujVgx6axF8 |
| 009 | `QkOdzVoxYZ` | B6 landmark card tests authorship only |
| 009 | `GCLk/1KQ+Z` | B7 duplicate of mhOzIcLlWm (TMR randomized evidence) |
| 009 | `E385CjkKk9` | B7 duplicate: 80% figure lives in JiYJEJ9ole Extra |
| 004 | `FKkYbxzZ8t` | B7 duplicate: "Father of Plastic Surgery" lives in +FKy/+xPPT Extra |
| 004 | `PRkh7MFHFx` | B6 trivia: creeper-leaf template |
| 004 | `1MAAqIstJS` | B6 trivia: century the Indian method reached Europe |
| 004 | `a0hh18d2Lv` | B6 landmark card tests authorship only (Milton porcine flaps) |
| 004 | `+4MDg2jRJR` | B6 trivia: decade of the operative microscope |
| 004 | `KIG6BY5MdX` | B6 trivia: aphorism |
| 004 | `yauMXwzGvD` | B6 trivia: count of identified perforators |
| 004 | `EzLskHAZQr` | B7 duplicate of NPo+TlvVqL (type IV examples); external oblique added there |
| 004 | `F+zhyZziCB` | B7 duplicate of PR5EiSXmWy (type V examples); fibula and internal oblique added there |
| 004 | `6ZsEVy0y9u` | B6 trivia: Latin etymology |
| 004 | `4h+uys2U0m` | A5 "some surgeons argue"; no testable fact |
| 004 | `fyvTbkFlg6` | B7 duplicate of your Hartrampf/Holm and Saint-Cyr cards (G:C#)bv:DN, FSJ;G,Tn{a) |
| 004 | `+LnIDVl5G1` | B7 duplicate of your Ol~cN~Ip%? (90-degree Z-plasty 120%), which already carries the Needs.Review conflict |
| 049 | `xSCQfcg0Ep` | B6 no testable fact (no consensus on technique) |
| 049 | `JbdzgzBZrw` | B6 history trivia (Meulen 1889) |
| 049 | `Ajg0rfXcjY` | B6 history trivia (Neuber 1893) |
| 049 | `K2hLofg72L` | B6 history trivia (Brunning) |
| 049 | `bVaHRnIE0+` | B6 history trivia (Miller metal cannula) |
| 049 | `Hsuh5Yi/xF` | B6 history trivia (Hollander 1912) |
| 049 | `sJl2UA8te4` | B6 history trivia (1980s report) |
| 049 | `hBmGMRSH3C` | B6 trivia: five macroscopic adipose types |
| 049 | `36PdY3gfYV` | B6 trivia: adipocyte share of subcutaneous cells |
| 049 | `PvYsR+zJiK` | B6 animal-model study detail |
| 049 | `Qfwhu3O+a1` | B6 trivia: cannula torque breaking syringe tips |
| 049 | `iqEcb+ZuCB` | B6 no testable fact (area of greatest debate) |
| 049 | `mhOtQxT9Fk` | B7 duplicate of QtPU7sHM9d (4-hour viability limit) |
| 049 | `LoKYvve90H` | B7 duplicate of YhlFDK5MlQ (Coleman 2006) |
| 049 | `kqLrYp39ts` | B6 trivia: society definition |
| 049 | `g+vTTGK+N+` | B6 lab trivia: doubling time, media changes |
| 049 | `L5TG13a167` | B6 lab trivia: collagenase isolation protocol |
| 049 | `TbbNhowmv2` | B6 lab trivia: Oil Red O stain |
| 049 | `rnG1UXlfAp` | B6 trivia: bone master genes, off-topic |
| 049 | `FeUE/XSD5c` | B6 trivia: marrow adipocyte-osteoblast relationship |
| 049 | `FDYT3y7C39` | B7 duplicate of 2f4eE6tPiu (Eto spherical graft replacement) |
| 049 | `xOr5h8DG1y` | B6 landmark card tests authorship/enrollment only |
| 049 | `HNawqvDu/y` | B6 landmark card tests authorship/enrollment only |
| 049 | `72NhrHtf2u` | B7 duplicate of pqiGU6CzQE (Kurita 1200 g) |
| 049 | `Rudy5Vvm+X` | B7 duplicate of sbtchZO2qk (expansion-vibration lipofilling) |
| 049 | `SZ7HZDOiKH` | B7 duplicate of lCa4a5Ji9/ (lift-and-fill facelift) |
| 049 | `TVJ+7iV8yw` | B6 landmark card tests authorship only |
| 049 | `OFV1G8ogIE` | B7 duplicate of PnVqjoUr36 (40% at 1.5 mm); Carpaneda named there |
| 049 | `w7XEQF1/lQ` | B6 landmark card tests authorship only |
| 049 | `oKMmYYAsxE` | B7 duplicate of RjK8tSkYtS (Hanson 2022) |
| 049 | `N3AI2ACwSe` | B7 duplicate of Ub2+6pcaAy and g3TIg4lTgQ (aponeurotomy and lipografting) |
| 049 | `D2Asa4b470` | B6 landmark card tests authorship only |
| 049 | `gPuIDNqXht` | B6 landmark card tests authorship only |
| 049 | `QOrjHNVhpo` | B6 landmark card tests authorship only |
| 049 | `+onYk5ZU3Y` | B6 landmark card tests authorship only |
| 049 | `0TF8UNdBTo` | B7 duplicate of mBJ4SmwlJC (1 to 2 mm parcels) |
| 049 | `2Fjq6uLXph` | B6 landmark card tests authorship only |
| 080 | `E1KYO9PO5Y` | B7 duplicate of run card nicD+dNYGm |
| 080 | `lwjBwZI5XH` | B7 duplicate of run card 94B8kbrP7F |
| 080 | `7YJ0iascZi` | B7 duplicate of run card jP6xGbqNhl (itself suspended as trivia) |
| 080 | `62nFiYhMrr` | B7 duplicate of run card NxzJSSA31h |
| 080 | `PByw9zCIOO` | B7 duplicate of run card qnFB3mrVM1 |
| 080 | `SvZPuJtmYw` | B7 duplicate of run card RZfeux8Xau |
| 080 | `tQuZtpMAwX` | B7 duplicate of run card p8jv3j0ZEE |
| 080 | `kVaj1i5mxR` | B7 duplicate of run card bMGVViVGbb |
| 080 | `fbF3SjjnTo` | B7 duplicate of run card 8Rv2AtTAZV |
| 080 | `4qGYktOQNa` | B7 duplicate of run card FSNfHURpeq |
| 080 | `cMTRuzIs5P` | B7 duplicate of run card gg1EIoSgeF and +bb5gzo5Uy |
| 080 | `oSc9dti1oi` | B7 duplicate of run card 0Zawc/Kj2H |
| 080 | `i03yH3d8S7` | B7 duplicate of run card tsu50/RG1m and tLLcbKRrlX |
| 080 | `2taD0AxQuw` | B7 duplicate of run card VnY5Pt1x4I |
| 080 | `7nt9ymd4k2` | B7 duplicate of run card TbPh25WxQF |
| 080 | `v84Vq6RlIn` | B7 duplicate of run card +bb5gzo5Uy |
| 080 | `YzporTekN6` | B7 duplicate of run card VB0KUYIv+g |
| 080 | `8yULUqs7ga` | B7 duplicate of run card Tx8XS/7AL8 |
| 080 | `eIZ9deBvbs` | B7 duplicate of run card 7WXuBKl6FP |
| 080 | `BkRIPMpFzE` | B7 duplicate of run card xL00qLoI6Q and J7LV2GINQH |
| 080 | `Zh4lEr3oYR` | B7 duplicate of run card 0ywgEnPDuC and b+LirtDLEL |
| 080 | `miqYtDmVGz` | B6 trivia: onychomycosis prevalence |
| 080 | `GGsHacvpRa` | B7 duplicate of run card 8JJ/lgDZVC |
| 080 | `QxJxkqq1Ca` | B7 duplicate of run card +mzsqM0Amu (KOH point-of-care added there) |
| 080 | `dSRk1fNucY` | B7 duplicate of run card rSXz8MUvKw and Qsery3t4Ha |
| 080 | `rbaMVAa5rf` | B7 duplicate of run card atEkZniogP |
| 080 | `st7q59XlXR` | B7 duplicate of run card m6QN4VruUW |
| 080 | `Yukq0XcH5B` | B7 duplicate of run card QG5/XmU2iu, tnk/MQJ3rQ, /hEatnNCmU |
| 080 | `rhdRXQG5Rx` | B7 duplicate of run card MAOWRDscqM |
| 080 | `nYJN2TC2Af` | B7 duplicate of run card 21Oduvu3pe |
| 080 | `sItzin10Rr` | B7 duplicate of run card KZCVu53hkH |
| 080 | `Wyu8ap1KG2` | B7 duplicate of run card zp0yh9iq3H |
| 080 | `ujgEM5WNmX` | B7 duplicate of run card prnne1hCeY |
| 080 | `u0sDMChpaj` | B7 duplicate of run card fdms/6PHkb |
| 080 | `lilTCFTDZj` | B7 duplicate of run card SZ5FW5qQCq |
| 080 | `k0Pi1U8i5M` | B7 duplicate of run card OZvH90g0d/ |
| 080 | `XMNV0maCum` | B7 duplicate of run card I0aTAqrkJJ (figure 80.1 already there) |
| 080 | `SM9086ekfA` | B7 duplicate of run card GJoUGPSYHZ and PO5dslJIut |
| 080 | `AivKXo3W9o` | B7 duplicate of run card LOSgYOFoCt |
| 080 | `Qp5kZaimtw` | B7 duplicate of run card 3t5AOzNDSp |
| 080 | `Le8Gx6NVEj` | B7 duplicate of run card qlopGtV2r7 |
| 080 | `1II7W3kUTx` | B7 duplicate of run card Q7ku3YoC85 |
| 080 | `dw2mjY1UMm` | B7 duplicate of run card h6qZF2ISIa (acute carpal tunnel added there) |
| 080 | `0HP2fKoxYp` | B7 duplicate of run card 8/+hJZMm0k and 5YRaOxbrFZ (figures 95.2/95.3 there) |
| 080 | `tjGDvcFCPb` | B7 duplicate of run card wCFB0MNWyU |
| 080 | `2488bFNVs4` | B7 duplicate of run card W5GGp7pMSJ |
| 080 | `zsGgXNhx01` | B7 duplicate of run card oqSTKehzDY |
| 080 | `2bPeWxruiC` | B7 duplicate of run card rbm8t2ea2I |
| 080 | `vQvLugvc0u` | B7 duplicate of run card 9/IJ23Zq3k |
| 080 | `4A07IYb1tr` | B7 duplicate of run card gW7XAgMDwJ |
| 080 | `jgzsqJjbHh` | B7 duplicate of run card 52FbbcALJG |
| 080 | `55Py4f1VJV` | B7 duplicate of run card 4aFvaEtaW1 (6 to 12 month course added there) |
| 080 | `vM7dV8yYRG` | B7 duplicate of run card Ag5bajGQkT and NNkbvgdrt+ |
| 080 | `y9XRPlnUaF` | B7 duplicate of run card tvRgvLWQj4 |
| 080 | `AFgy9PFbHB` | B7 duplicate of run card DD1l7I67Pv |
| 080 | `uKNl2TxmAp` | B7 duplicate of run card 02JmWXOoPg and I9sCgIzSTa |
| 080 | `DYH78zVqN0` | B7 duplicate of run card KCXe1dR/11 |
| 080 | `KpGAbz9B9j` | B7 duplicate of run card SXOmFLYPGx |
| 080 | `Jog3ZzkSoB` | B7 duplicate of run card /PqFo2tIxE |
| 080 | `xxhqYJVWKY` | B7 duplicate of run card d1P8YG+4pX and goJUMTiC+u |
| 080 | `ZTYnC6FXn9` | B7 duplicate of run card 7QIdR2rVLn |
| 080 | `TfP2fHURzK` | B7 duplicate of run card 480BNWiTbQ and 89jiwVF0wo |
| 080 | `IpRuAws4nE` | B7 duplicate of run card dLsEzjdaGD |
| 080 | `sEzLQMq0YW` | B7 duplicate of run card YC5yW63Pld |
| 080 | `sLwENv9cEk` | B7 duplicate of run card lJnOnSb/Yy |
| 080 | `v2HuVYwBQd` | B7 duplicate of run card VVccsw/PwJ and UmYgh3eL7O |
| 080 | `OIkdgAnJG6` | B7 duplicate of run card V/ts+sJdCc and wIxv/sdI2U |
| 080 | `Btd29tNulh` | B7 duplicate of run card XWV7c0ZzRY |
| 080 | `4Z93xgmeBH` | B7 duplicate of run card 5rAR6nW1xK and Dc8fyXNc75 |
| 080 | `AoXSvDgi4a` | B7 duplicate of run card sycROs+eOE |
| 080 | `oJzH2R6fAG` | B7 duplicate of run card tLB6bs0Hkk and s8LrBtiy3s |
| 080 | `VTN8loIyss` | B7 duplicate of run card vDDN8hIc7C and cdjvTnlFNE |
| 080 | `uwh7JvFVWQ` | B7 duplicate of run card PBaXUxZBoS |
| 080 | `o4wuC2e63r` | B7 duplicate of run card iVIcHN87Z3 (treatment added there) |
| 080 | `Kdl4DoTX17` | B6 authorship trivia (Kanavel 1939 textbook) |
| 080 | `0mq0pXbgfb` | B6 landmark card tests authorship only |
| 080 | `bo463sISQG` | B7 duplicate of run card eU4nfy282R |
| 080 | `8K9RvEsm0k` | B7 duplicate of run card AzaKjtW8sY, 6vAzdC82Hc, 7WXuBKl6FP |
| 080 | `dmbSYzEdju` | B7 duplicate of run card Qsery3t4Ha |
| 080 | `38Fu8uQKmW` | B7 duplicate of run card kreUGbCfR8 |
| 080 | `zJby1T23dM` | B7 duplicate of run card QG5/XmU2iu and /hEatnNCmU |
| 080 | `aPmZuJZPFt` | B7 duplicate of run card GYhajo83fD (16-gauge catheter added to I0aTAqrkJJ) |
| 080 | `LEx5zRIrYo` | B7 duplicate of run card +oFGSKUzY+ |
| 080 | `Ezx7oGdGty` | B7 duplicate of run card PO5dslJIut |
| 080 | `MQ2KIOVdbo` | B7 duplicate of run card 5YRaOxbrFZ |
| 080 | `Q0ZYHnx936` | B7 duplicate of run card HfJeDrc2V6 |
| 080 | `JVRCpqJg5y` | B7 duplicate of run card HJ6Kr6vz+B |
| 080 | `o1W4loyG3x` | B7 duplicate of run card qGLzIB7B1T |
| 080 | `x307aTeCwN` | B7 duplicate of run card s8LrBtiy3s and tLB6bs0Hkk |
| 080 | `l8xwOITVO5` | B7 duplicate of run card cdjvTnlFNE |
| 080 | `GXTChelf3x` | B7 duplicate of run card 5p7cuELBS1 (6 to 8 week course added there) |
| 080 | `f6uKKH54S9` | B7 duplicate of run card TVSylzPkZG |
| 080 | `BAj5Agxfkf` | B7 duplicate of run card TWy0upqxUt |
| 080 | `d63GY23yfp` | B6 landmark card tests authorship only |
| 080 | `I9GGL0ZjD4` | B6 landmark card tests authorship only (Pang named in LOSgYOFoCt) |
| 080 | `FqtpxSfwoB` | B6 landmark card tests authorship only (Tosti named in VB0KUYIv+g) |
| 080 | `bR9UdtM7zC` | B6 landmark card tests authorship only |
| 080 | `pZuZSw9CyP` | B6 landmark card tests authorship only |
| 080 | `LM4i1XO3I2` | B7 duplicate of run card ORic94HpZ3 |
| 080 | `rLQJ9Xw40y` | B6 landmark card tests authorship only |
| 080 | `jP6xGbqNhl` | B6 trivia: single-center annual MRSA increase |
| 080 | `JKHpPBq6Dy` | B7 duplicate of run card tLLcbKRrlX |
| 080 | `OiWZkG+YZC` | B6 authorship trivia; Kanavel eponym lives in 21Oduvu3pe |
| 087 | `0m/gp+t0HE` | B6 trivia: population incidence per 100,000 person-years |
| 087 | `nJT0CBuhAz` | B6 landmark card tests authorship only; Mayfield stages live in xVeSiN0Ay7 |
| 087 | `XUTHE/c0jp` | B6 landmark card tests authorship only; Herbert and Fisher named in sfJFjU0j8r |
| 087 | `GAOlpRNW38` | B6 landmark card tests authorship only; Dumontier named in q2qx70BDhE |
| 087 | `wfPozfKPhZ` | B6 landmark card tests authorship only; retrograde supply carded in 3zWGRYXsxN |
| 087 | `W6HGhUXt5n` | B6 landmark card tests authorship only; 25% missed rate carded in fa9VXq7gKh |
| 086 | `CTrz2MV22N` | B7 duplicate goal card; merged into cAgQm0QBP2 |
| 086 | `4dKdAmO7uV` | B6 trivia: national ED-visit statistics |
| 086 | `bcUFGsIw22` | B6 trivia: age-distribution statistic |
| 086 | `Eyl8/MR0NB` | B6 trivia: pediatric ED-visit statistic |
| 078 | `h2jLU2QKvx` | B6 non-testable truism (confirm hemostasis before closure) |
| 078 | `08Ygf0zLFy` | B6 non-testable (WALANT "has increased in popularity") |
| 078 | `TTyQs1WqqX` | B6 landmark card tests authorship only; 15% PL absence carded in ObAcPHGcMD |
| 078 | `N3AQQ09RSS` | B6 landmark card tests authorship only; Kaplan line distances carded in FXeyiSuLKs |
| 078 | `YD5isGSr6g` | B6 landmark card tests authorship only; Mayfield stages carded in ch87 xVeSiN0Ay7 |
| 072 | `9CbJLerX1f` | B6 trivia: number of published flap designs |
| 072 | `bo2yM55vQu` | B6 year clozes; Losken and Bostwick kept in FKg7y4p5bn |
| 072 | `EIF8EJcQAy` | B7 duplicate of eJqoTHkp3t (overcorrection) |
| 072 | `kDiyMekMuh` | B6 landmark card tests authorship only; S flap carded in gmnET5rjTq |
| 072 | `lugZexzMNw` | B6 landmark card tests authorship only; Bell flap carded in EF2t52qXpO |
| 072 | `tBmI1TlQDb` | B7 duplicate of lCXv7XYCar (double-opposing tab flap) |
| 072 | `UHDlV2iqQH` | B7 duplicate of 3IVyOcEUs9 (MDOT vs star projection) |
| 072 | `NcT9bCVX1S` | B7 duplicate of Ho1O2ALbw2 (Shestak flattening) |
| 072 | `gx3nJJ1Tu8` | B6 landmark card with no finding (Few 1999) |
| 072 | `otyFzP1S0m` | B6 series-size trivia; Cordeiro modification carded in ES0IUkFAsM |
| 072 | `7KRvWjYWqi` | B7 duplicate of k0qrqobeIM (Hammond purse-string) |
| 072 | `nGr1ORmxeX` | B6 landmark card: nomenclature history (Eskenazi modified star) |
| 072 | `NTrFMq61mw` | B6 landmark card with no finding (Spear and Arias tattoo experience) |
| 072 | `HBRnDDCbbl` | B7 duplicate of 5qEHPqtR6F (3D tattoo) |
| 072 | `5gBdvYQk4F` | B7 duplicate of w4bqnccWlY (Draper 22%) |
| 072 | `BJQbfaXMc3` | B7 duplicate of U381KbuxNI (Sanuki 1.3 cm) |
| 072 | `dhN9Yp7M9k` | B7 duplicate of yCGnYD4Am1 (Valdatta 32%) |
| 072 | `SltmdyoCOQ` | B7 duplicate of NY8816IStH (satisfaction) |
| 072 | `fJgwYVqoxN` | B7 duplicate of NY8816IStH (satisfaction) |
| 072 | `wob3JjHHKi` | B6 non-testable (reasons patients decline) |
| 072 | `3lnIyjzZHC` | B6 non-testable ("optimal result") |
| 072 | `uaEFO8euel` | B6 landmark card tests authorship only; nipple sharing carded in oOLvmQnnjS |
| 072 | `t8nt6IYCSi` | B6 landmark card with no finding (Egan 2021) |
| 072 | `Tr1NHVGJp3` | B7 duplicate of G1JlOnqMIo (S flap over a scar) |
| 109 | `4ydQqxick+` | B6 landmark card tests authorship only; TAR carded in Wi7p3ol1Fh |
| 109 | `qQFWCDlp9H` | B7 duplicate of Vo2vKaZXY3 (bridged mesh highest recurrence) |
| 092 | `pXUC2Zhjhe` | B6 landmark card tests authorship only (review article, no finding) |
| 062 | `cyKZX2wXVM` | B7 duplicate of UiCOTFBVeQ (15-30% contracture incidence) |
| 062 | `8z6rzezMzk` | B7 duplicate of UiCOTFBVeQ and PXA39gyG62 |
| 062 | `BFlt1QTaTO` | B7 duplicate of dsrMN9dgI1 (Tebbetts dual plane) |
| 062 | `OQbVZyi4xP` | B7 duplicate of ZUVDGyzZBO (Regnault ptosis) |
| 062 | `Uq7xAU7wRL` | B7 duplicate of EcKjudzDU0 (skin pattern vs pedicle) |

## Keep reasons

- 1067: passes
- 2: passes (has fig 21.7)
- 2: Needs.Review stays
- 1: passes (your pxon~?5O2k covers tension/flexor; knees/ankles are new)
- 1: Needs.Review stays (collagen-ratio direction conflict); stem passes
- 1: passes ("may" is the source wording)
- 1: passes (discrepancy bracket is the approved form)
- 1: Needs.Review stays (recurrence-rate conflict)
- 1: passes (tail is the tested reason)
- 1: Needs.Review stays (pyridine vs pyrimidine)
- 1: eponymous technique (Dellon and Mackinnon muscle implantation)
- 1: eponymous technique
