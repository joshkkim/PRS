# Phase 1 Audit — Medicine Vault
2026-11-01 · read-only · no files changed

Scope read: 832 notes (`Vault/Medicine`, excluding `.trash`, `.backups`, `.obsidian`). All 106 clinical pages were parsed section by section (frontmatter, headers, attendings, citations, links); a sample read in full. The 678 research and 18 career notes were parsed for properties and structure, not edited.

## 1. Current tree

```
Vault/Medicine/                                   832 notes
├── Notes/
│   ├── Notes.md                                  empty folder note
│   ├── (0) Sort/                                 6  + 1 PDF
│   ├── (1) Research/                             1  + !Database.base (research products view)
│   ├── (2) Repository/Notes/
│   │   ├── Attachments/                          0  (82 images/PDFs)
│   │   ├── Career/                               18
│   │   ├── Miscellaneous/                        2  (Duke admin)
│   │   ├── Research/<23 PI folders>/             672 (Djalilian 245, Li 120, Medairos 47 …)
│   │   ├── Research/_Inbox/                      6
│   │   └── Templates/                            11
│   ├── (3) Textbooks/Grabb and Smith/Part 1–9/   104 (clinical pages, 1 per Grabb chapter folder)
│   │   ├── Part 1 Principles                     19
│   │   ├── Part 2 Skin                           7
│   │   ├── Part 3 Congenital/Peds                10
│   │   ├── Part 4 Head & Neck                    17
│   │   ├── Part 5 Aesthetic                      3
│   │   ├── Part 6 Breast                         6
│   │   ├── Part 7 Body Contouring                1
│   │   ├── Part 8 Hand                           29
│   │   └── Part 9 Trunk & LE                     12
│   └── (4) Administrative/                       2
├── Tags/Tags.md                                  empty
├── .trash/                                       15 (incl. old "Laceration Repair", "!Database")
└── .backups/procedures-20260621-150306/          old page copies
```

**Clinical pages by current `page_type`:** 62 operative · 29 pathology · 15 consult (106 incl. 1 redirect stub).

**Plugins (installed):** Dataview, **Bases (core, on)**, Templater, Obsidian Git, QuickAdd, Make.md, Admonition, Omnisearch, Smart Connections, Periodic Notes, Tasks. **Linter is not installed.** Core **Sync is on** (Obsidian Sync) alongside Obsidian Git.

**Key findings**
- Every clinical page already follows your current *Clinical Page Standard* exactly (19–20 identical H2s per type). Conversion to the new templates is therefore systematic.
- **Length is the main gap.** Median ~3,500 words; range 1,435–16,211. Your 2-minute phone target is ~400–600 words. Phase 3 means cutting ~85% of each page.
- **Textbook coverage:** Grabb cited on 96/105 pages, Janis 46, Op Tech 31, **Green's only 16** (of 29 hand pages), **Neligan 4, Dallas 0** (Rhinoplasty), **Ellis 2** (of ~8 facial fracture pages), Flaps & Recon 8. Zero textbook cites: Line Removal, Morel-Lavallée Lesion, Morel-Lavallée Debridement.
- **My Notes is empty on every page** (template prompt only). Nothing personal is at risk there.
- **Attending Deviations** present on ~45 pages: Humphries 31 rows, Davis 21, Hoppe 15, McIntyre 5, Lewis 4, Arnold 4, Walker 1 (flagged on-page as not on the clinical roster). No entries are dated.
- **83 unresolved link targets** across clinical pages (e.g. Hand Pathology ×10, Hand Infections ×6, Laceration Repair ×5, Craniomaxillofacial Fracture ORIF ×5, Fibula Free Flap ×4, Osteomyelitis ×4, Lymphedema ×4, Fasciotomy, Flexor Tenosynovitis, Burns).
- **No paper-summary notes exist.** `Research/` holds your own project notes (manuscripts, abstracts, meeting notes; Notion import). Evidence currently lives only as footnotes on clinical pages.
- **Dates:** 138 notes have `Date Created`, 416 have Notion `Created`, **280 have neither**. File dates in this copy are all 2026-11-01 (git clone), so they are unusable here; Obsidian Sync has likely reset them on secondary devices too. Only the original Mac's file birth dates are trustworthy.
- ~~`verify_page.py` missing~~ Correction: it exists (my listing was truncated). The old version is kept as `scripts/verify_page.v1-old-standard.py`; `verify_page.py` is rewritten for the new standard.

## 2. Proposed structure

### Folders (by region; type lives in the title + property)
```
Notes/
├── 00 Inbox/                 replaces (0) Sort — intake landing
├── 10 Clinical/
│   ├── Hand/                 29
│   ├── Craniofacial/         19  (trauma, cleft, cranio, peds)
│   ├── Head & Neck/          10  (onc recon, scalp, ear, facial paralysis)
│   ├── Breast/               6
│   ├── Trunk/                8   (chest, AWR, pressure, perineum, body)
│   ├── Lower Extremity/      5
│   ├── Skin/                 9   (lesions, scars, vascular anomalies)
│   ├── Aesthetic/            3
│   └── General/              16  (wounds, grafts, microsurgery, anesthesia, lines)
├── 20 Research/
│   ├── Papers/               new (Paper) notes
│   └── Projects/<PI>/        existing research, moved intact
├── 30 Admin/                 (4) Administrative + Duke/WashU admin notes
├── 40 Career/
├── 80 Dashboards/            Bases: Dx · Op · Consult · Papers · Stubs · Inbox
├── 90 System/
│   ├── Templates/
│   └── Attachments/
└── _Archive/
    ├── Long Form/            full pre-condensation page versions (linked from each page's Sources)
    └── …                     obsolete / duplicates
```
Grabb chapter folders go away; the chapter becomes a `source` property instead, so nothing is lost and Bases can still group by chapter.

### Naming
`Title Case Name (Type)` with parentheses. **Square brackets break wikilinks in Obsidian**, so `[Pathology]` cannot be used in a filename.

| Type | Suffix | Example |
|---|---|---|
| Pathology | `(Dx)` | Carpal Tunnel Syndrome (Dx) |
| Procedure | `(Op)` | Carpal Tunnel Release (Op) |
| Consult | `(Consult)` | Distal Radius Fracture (Consult) |
| Paper | `(Paper)` | Graham 2008 CTS-6 and Electrodiagnostics (Paper) |
| Reference | `(Ref)` | Preoperative Optimization (Ref) |

The unsuffixed name is kept as an `alias`, so search and typing `[[Carpal Tunnel Syndrome` still work. Links are rewritten as `[[Carpal Tunnel Syndrome (Dx)|Carpal Tunnel Syndrome]]`.

### Properties (lowercase; same on every clinical note)
```yaml
type: dx            # dx | op | consult | paper | ref | admin | project | career
region: hand        # hand | craniofacial | head-neck | breast | trunk | lower-extremity | skin | aesthetic | general
status: draft       # stub | draft | complete
created: 2026-07-05
updated: 2026-09-27
aliases: [Carpal Tunnel Syndrome, CTS]
source: [Grabb 82, OpTech 26]
attendings: [Davis]                 # filled from Attending Preferences, so Bases can filter by attending
setting: bedside                    # op/consult only: bedside | or | both
tags: [hand/nerve]
```
Paper adds `authors`, `year`, `journal`, `doi`, `pmid`, `topic: [[Carpal Tunnel Syndrome (Dx)]]`.

The 17 empty research-style fields on clinical pages (Authors, Month, Publisher, Event, PMID …) are removed. Old `page_type` / `Clinical/*` tags are replaced by `type`. Research project notes keep their existing fields; they only gain `type: project`.

### Tags (topic only, ≤2 levels; type and region are properties, not tags)
`hand/tendon` `hand/nerve` `hand/fracture` `hand/infection` · `cmf/fracture` `cmf/cleft` `cmf/cranio` · `breast/recon` `breast/aesthetic` · `flap/free` `flap/local` · `wound` `trauma` `peds` `onc` `burn`

## 3. Rename / merge / move

### `(0) Sort` (6 notes + 1 PDF)
| Note | Action |
|---|---|
| Cleft Lip | → `10 Clinical/Craniofacial/Cleft Lip (Dx)` |
| Cleft Lip Repair | → `Craniofacial/Cleft Lip Repair (Op)` |
| Dermoid Cyst | → `Craniofacial/Dermoid Cyst (Dx)` |
| Dermoid Cyst Excision | → `Craniofacial/Dermoid Cyst Excision (Op)` |
| CuTS Therapy M1 + PDF | research manuscript (Project: Cubital Tunnel Therapy) → `20 Research/Projects/` (PI folder to confirm), PDF → Attachments |
| (0) Sort.md | empty folder note → `_Archive/` |

### Merges and splits
| Current | Proposal |
|---|---|
| Velopharyngeal Insufficiency (typed op, 9.3k words, 6 operations) | **Split** → `Velopharyngeal Insufficiency (Dx)` + `VPI Surgery (Op)` |
| Hernia Repair (AWR + inguinal tracks) | `Abdominal Wall Reconstruction (Op)`; inguinal tracks → `Inguinal Hernia Repair (Op)` |
| Breast Implant (Prosthetic Reconstruction), 16k words | `Implant-Based Breast Reconstruction (Op)`; expander-exchange track merges into `Tissue Expander Exchange (Op)` |
| CRPP Track F (Kapandji distal radius) | move into `Distal Radius ORIF (Op)` as an alternative |
| CRPP Tracks C–D vs Metacarpal Fracture Management A–B | duplicate technique; keep in `Metacarpal Fracture Fixation (Op)`, link from CRPP |
| Scalp SCC Excision and Reconstruction (redirect stub) | → `_Archive/` |
| Laceration Repair (in `.trash`, 5 steps) | content seeds the new `Laceration Repair (Consult)` in Phase 4 |
| Empty folder notes (`Notes.md` ×2, `(3) Textbooks.md`, `Templates.md`, `Tags/Tags.md`) | → `_Archive/` once folders are renamed |
| Career/Research duplicates (Joh, Dan (2)(3)(4); Emovon (2)(3); Mithani (1)(2); Sisk "Geoffroy/Geoffrey"; Hurst; Tua-Caraccia; Phillips) | **flag only.** Notion export duplicates, outside the clinical scope; merge later if you want |

### Full clinical rename table
Region/type assignments are listed below. "Retype" means it changes from the current `page_type`.
| Region | Type | Current | Proposed | Words | Note |
|---|---|---|---|---|---|
| - | - | Scalp SCC Excision and Reconstruction | → _Archive/ | 48 | redirect stub → _Archive |
| Aesthetic | Op | Blepharoplasty | Blepharoplasty (Op) | 7140 |  |
| Aesthetic | Op | Fat Grafting | Fat Grafting (Op) | 8128 |  |
| Aesthetic | Op | Rhinoplasty | Rhinoplasty (Op) | 6496 |  |
| Breast | Op | Breast Augmentation | Breast Augmentation (Op) | 3071 |  |
| Breast | Op | Breast Implant (Prosthetic Reconstruction) | Implant-Based Breast Reconstruction (Op) | 16211 | 16k words; tracks B and E overlap Tissue Expander Exchange |
| Breast | Op | Breast Reduction | Breast Reduction (Op) | 4429 |  |
| Breast | Op | DIEP Flap Breast Reconstruction | DIEP Flap (Op) | 5144 |  |
| Breast | Op | Mastectomy | Mastectomy (Op) | 10462 |  |
| Breast | Op | Mastopexy | Mastopexy (Op) | 4115 |  |
| Craniofacial | Dx | Cleft Lip | Cleft Lip (Dx) | 1639 | from (0) Sort |
| Craniofacial | Dx | Craniosynostosis | Craniosynostosis (Dx) | 3824 |  |
| Craniofacial | Dx | Dermoid Cyst | Dermoid Cyst (Dx) | 3535 | from (0) Sort |
| Craniofacial | Dx | Facial Injuries | Facial Trauma (Dx) | 3581 | umbrella; has PPT placeholder |
| Craniofacial | Dx | Mandibular Fracture | Mandible Fracture (Dx) | 6080 |  |
| Craniofacial | Dx | Orbital Wall Fractures | Orbital Fracture (Dx) | 1967 |  |
| Craniofacial | Dx | Velopharyngeal Insufficiency | Velopharyngeal Insufficiency (Dx) | 9284 | SPLIT: Dx + "VPI Surgery (Op)" (6 tracks) |
| Craniofacial | Op | Accessory Tragus Excision | Accessory Tragus Excision (Op) | 2068 |  |
| Craniofacial | Op | Alveolar Bone Graft | Alveolar Bone Graft (Op) | 3190 |  |
| Craniofacial | Op | Cleft Lip Repair | Cleft Lip Repair (Op) | 6631 | from (0) Sort |
| Craniofacial | Op | Cleft Palate Repair | Cleft Palate Repair (Op) | 4522 |  |
| Craniofacial | Op | Cleft Rhinoplasty | Cleft Rhinoplasty (Op) | 3553 |  |
| Craniofacial | Op | Craniomaxillofacial Fracture Open Reduction and Internal Fixation | Facial Fracture ORIF (Op) | 3575 | 5 links point to "Craniomaxillofacial Fracture ORIF" |
| Craniofacial | Op | Cranioplasty | Cranioplasty (Op) | 3539 |  |
| Craniofacial | Op | Dermoid Cyst Excision | Dermoid Cyst Excision (Op) | 3810 | from (0) Sort |
| Craniofacial | Op | Mandibular Fixation | Mandible ORIF and MMF (Op) | 8685 |  |
| Craniofacial | Op | Nasal Fracture Fixation | Nasal Fracture Reduction (Op) | 3087 | retype consult→op (bedside) |
| Craniofacial | Op | Posterior Cranial Vault Reconstruction | Posterior Vault Remodeling (Op) | 3487 |  |
| Craniofacial | Op | Zygomaticomaxillary Complex Fracture ORIF | ZMC Fracture ORIF (Op) | 4995 |  |
| General | Consult | IV Infiltrate | Extravasation Injury (Consult) | 3879 | = Phase 4 extravasation consult; alias IV Infiltrate |
| General | Dx | Cellulitis | Cellulitis (Dx) | 1435 |  |
| General | Dx | Chronic Wound | Chronic Wound (Dx) | 2965 |  |
| General | Op | Bone Grafting | Bone Graft (Op) | 4549 |  |
| General | Op | Central Venous Catheter | Central Line Placement (Op) | 3279 | retype consult→op (bedside) |
| General | Op | Free Flap Debulking and Revision | Free Flap Debulking (Op) | 6590 |  |
| General | Op | Free Flap Take-Back and Microvascular Salvage | Free Flap Take-Back (Op) | 7136 |  |
| General | Op | Hardware Removal | Hardware Removal (Op) | 6369 |  |
| General | Op | Line Removal | Line Removal (Op) | 2395 | retype consult→op (bedside) |
| General | Op | Necrotizing Soft Tissue Infection Debridement and Reconstruction | NSTI Debridement (Op) | 4910 | alias: Necrotizing Soft Tissue Infection |
| General | Op | Nerve Blocks and Local Anesthesia | Local Anesthesia and Nerve Blocks (Op) | 6896 | retype consult→op (bedside) |
| General | Op | Regenerative Peripheral Nerve Interface | Regenerative Peripheral Nerve Interface (Op) | 2875 | alias RPNI |
| General | Op | Skin Graft | Skin Graft (Op) | 4380 |  |
| General | Op | Tissue Expander | Tissue Expander Placement (Op) | 3531 |  |
| General | Op | Tissue Expander Removal - Exchange | Tissue Expander Exchange (Op) | 4029 |  |
| General | Op | Wound Vacuum | Negative Pressure Wound Therapy (Op) | 3325 | retype consult→op (bedside); alias Wound Vac |
| General | Ref | Preoperative Optimization | Preoperative Optimization (Ref) | 2866 | does not fit Dx |
| Hand | Consult | Extremity Ischemia | Extremity Ischemia (Consult) | 3382 |  |
| Hand | Consult | Finger Laceration | Finger Laceration (Consult) | 3543 |  |
| Hand | Dx | Carpal Tunnel Syndrome | Carpal Tunnel Syndrome (Dx) | 2453 |  |
| Hand | Dx | Carpometacarpal Osteoarthritis | Thumb CMC Arthritis (Dx) | 2764 | alias Carpometacarpal Osteoarthritis |
| Hand | Dx | Compartment Syndrome | Compartment Syndrome (Dx) | 3825 |  |
| Hand | Dx | Cubital Tunnel Syndrome | Cubital Tunnel Syndrome (Dx) | 3008 |  |
| Hand | Dx | Distal Phalanx Fracture | Distal Phalanx Fracture (Dx) | 3202 |  |
| Hand | Dx | Distal Radius Fracture | Distal Radius Fracture (Dx) | 3250 |  |
| Hand | Dx | Dupuytren's Disease | Dupuytren Disease (Dx) | 3291 |  |
| Hand | Dx | Mallet Finger | Mallet Finger (Dx) | 2614 |  |
| Hand | Dx | Metacarpal Fracture | Metacarpal Fracture (Dx) | 2482 |  |
| Hand | Dx | Rheumatoid Arthritis | Rheumatoid Arthritis (Dx) | 3599 |  |
| Hand | Dx | Septic Arthritis | Septic Arthritis (Dx) | 3410 |  |
| Hand | Dx | Triangular Fibrocartilage Complex Injury | TFCC Injury (Dx) | 4057 | alias full name |
| Hand | Dx | Trigger Finger | Trigger Finger (Dx) | 2042 |  |
| Hand | Dx | de Quervain's Tenosynovitis | De Quervain Tenosynovitis (Dx) | 1854 |  |
| Hand | Op | Carpal Tunnel Release | Carpal Tunnel Release (Op) | 4419 |  |
| Hand | Op | Closed Reduction and Percutaneous Pinning (CRPP) | Hand Fracture CRPP (Op) | 7426 | alias CRPP; Track F (Kapandji) belongs with Distal Radius |
| Hand | Op | Corticosteroid Injection | Hand Steroid Injection (Op) | 4384 | retype consult→op (bedside) |
| Hand | Op | Digital Nerve Repair | Digital Nerve Repair (Op) | 3489 |  |
| Hand | Op | Distal Bicep Rupture Repair | Distal Biceps Repair (Op) | 4098 |  |
| Hand | Op | Distal Radius Fracture Open Reduction and Internal Fixation | Distal Radius ORIF (Op) | 4021 |  |
| Hand | Op | Finger Amputation and Debridement | Revision Amputation (Op) | 6567 | alias Finger Amputation |
| Hand | Op | Metacarpal Fracture Management | Metacarpal Fracture Fixation (Op) | 3669 | overlaps CRPP tracks C–D |
| Hand | Op | Splinting | Hand Splinting (Op) | 4814 | retype consult→op (bedside) |
| Hand | Op | Thenar Flap | Thenar Flap (Op) | 3270 |  |
| Hand | Op | Trigger Finger Release | Trigger Finger Release (Op) | 2596 |  |
| Hand | Op | de Quervain's Release | De Quervain Release (Op) | 2018 |  |
| Head & Neck | Consult | Auricular Hematoma | Auricular Hematoma (Consult) | 2580 |  |
| Head & Neck | Consult | Facial Laceration | Facial Laceration (Consult) | 3793 |  |
| Head & Neck | Consult | Scalp Laceration | Scalp Laceration (Consult) | 2471 |  |
| Head & Neck | Consult | Tongue Laceration | Tongue Laceration (Consult) | 1782 |  |
| Head & Neck | Op | Chimeric Osseous Scapular Free Flap | Scapular Free Flap (Op) | 7999 |  |
| Head & Neck | Op | Earlobe Complex Closure | Earlobe Repair (Op) | 1785 |  |
| Head & Neck | Op | Fascia Lata Graft for Oral Commissure Suspension | Fascia Lata Commissure Suspension (Op) | 7857 |  |
| Head & Neck | Op | Post-Auricular Mass Excision | Postauricular Mass Excision (Op) | 2397 |  |
| Head & Neck | Op | Scalp Reconstruction | Scalp Reconstruction (Op) | 7211 |  |
| Head & Neck | Op | Supercharged Jejunal Flap | Supercharged Jejunal Flap (Op) | 3105 |  |
| Lower Extremity | Consult | Lower Extremity Coverage Consult | Lower Extremity Coverage (Consult) | 8895 |  |
| Lower Extremity | Dx | Morel-Lavallee Lesion | Morel-Lavallée Lesion (Dx) | 1933 |  |
| Lower Extremity | Op | Gastrocnemius Muscle Flap | Gastrocnemius Flap (Op) | 3845 |  |
| Lower Extremity | Op | Morel-Lavallee Lesion Debridement | Morel-Lavallée Debridement (Op) | 2293 |  |
| Lower Extremity | Op | Soleus Muscle Flap | Soleus Flap (Op) | 3368 |  |
| Skin | Dx | Cutaneous Squamous Cell Carcinoma | Cutaneous Squamous Cell Carcinoma (Dx) | 6554 | alias cSCC |
| Skin | Dx | Keloids | Keloid (Dx) | 2290 |  |
| Skin | Dx | Scar | Scar (Dx) | 2884 |  |
| Skin | Op | Cyst Resection | Cyst Excision (Op) | 3002 |  |
| Skin | Op | DermaClose Exchange | DermaClose Placement (Op) | 2419 |  |
| Skin | Op | Lesion Removal | Congenital Nevus Excision (Op) | 3579 | content is CMN, title is generic |
| Skin | Op | Melanocytic Lesion Excision | Melanocytic Lesion Excision (Op) | 4529 |  |
| Skin | Op | Nevus Sebaceus of Jadassohn | Nevus Sebaceus Excision (Op) | 6085 | op page under a Dx title |
| Skin | Op | Vascular Malformation Excision | Vascular Malformation Excision (Op) | 3782 |  |
| Trunk | Dx | Pressure Injury | Pressure Injury (Dx) | 3415 |  |
| Trunk | Op | Abdominoplasty and Panniculectomy | Abdominoplasty and Panniculectomy (Op) | 4066 |  |
| Trunk | Op | Bilateral Inferior Gluteal Artery Perforator Flap for Perineal Reconstruction | IGAP Flap Perineal Reconstruction (Op) | 4507 |  |
| Trunk | Op | Hernia Repair | Abdominal Wall Reconstruction (Op) | 3978 | tracks C–D (inguinal) split to "Inguinal Hernia Repair (Op)" |
| Trunk | Op | Paraspinous Flap | Paraspinous Flap (Op) | 6227 |  |
| Trunk | Op | Pectoralis Flap | Pectoralis Major Flap (Op) | 6675 |  |
| Trunk | Op | Sacral Decubitus Ulcer Debridement | Pressure Injury Debridement (Op) | 2726 |  |
| Trunk | Op | Vertical Rectus Abdominis Myocutaneous flap | VRAM Flap (Op) | 3595 |  |

## 4. Name collisions (topic clusters)
| Topic | Pages after rename |
|---|---|
| Carpal tunnel | Carpal Tunnel Syndrome (Dx) · Carpal Tunnel Release (Op) · Steroid Injection (Op). No paper notes yet. `CuTS Therapy M1` is *cubital* tunnel. |
| Distal radius | Distal Radius Fracture (Dx) · Distal Radius ORIF (Op) · **new** Distal Radius Fracture (Consult) · CRPP Track F |
| Metacarpal / phalanx | Metacarpal Fracture (Dx) · Distal Phalanx Fracture (Dx) · Metacarpal Fracture Fixation (Op) · Hand Fracture CRPP (Op) · dead link "ORIF Hand Fractures" · **new** consult |
| Mandible | Mandible Fracture (Dx) · Mandible ORIF and MMF (Op) · Facial Fracture ORIF (Op) |
| Facial trauma | Facial Trauma (Dx, umbrella) · Orbital Fracture (Dx) · ZMC Fracture ORIF (Op) · Nasal Fracture Reduction (Op) · Facial Fracture ORIF (Op) · Facial Laceration (Consult) · **new** Facial Fractures (Consult) |
| Lacerations | Facial · Scalp · Tongue · Finger Laceration (Consult) · **new** Laceration Repair (Consult) as the parent |
| Fingertip | Revision Amputation (Op) · Thenar Flap (Op) · **new** Fingertip Injury (Consult) · **new** Nail Bed Injury (Consult) |
| Tissue expansion | Tissue Expander Placement (Op) · Tissue Expander Exchange (Op) · DermaClose Placement (Op) · Implant-Based Breast Reconstruction (Op) |
| Skin lesions | Congenital Nevus Excision (Op; currently titled "Lesion Removal") · Melanocytic Lesion Excision (Op) · Cyst Excision (Op) · Postauricular Mass Excision (Op) · Dermoid Cyst Excision (Op) · Nevus Sebaceus Excision (Op) |
| Pressure | Pressure Injury (Dx) · Pressure Injury Debridement (Op) · **new** consult |
| NSTI | NSTI Debridement (Op) · **new** Necrotizing Soft Tissue Infection (Consult) |
| Compartment | Compartment Syndrome (Dx) · dead link Fasciotomy · **new** consult |
| Extravasation | IV Infiltrate is the Phase 4 extravasation consult → `Extravasation Injury (Consult)`, not a second page |
| Morel-Lavallée | (Dx) + Debridement (Op). Neither cites a textbook |
| Consult (word) | `Intraoperative Consult` and `Lower Extremity Coverage Consult` carry "Consult" in the name; suffix makes it redundant |

## 5. Notes that don't fit the new templates
- **Bedside procedures typed `consult`** (7): Central Venous Catheter, Line Removal, Corticosteroid Injection, Nerve Blocks and Local Anesthesia, Splinting, Wound Vacuum, Nasal Fracture Fixation. These describe *doing a procedure*, not answering a consult, so retype as (Op) with `setting: bedside`.
- **Op template has no Complications or Pearls.** All 62 op pages have large Complications tables and Pearls/Exam Points.
- **Dx template has no Epidemiology, Pathophysiology, Differential, Outcomes, History.**
- **Multi-track mega pages** can't meet 2 minutes without splitting: Breast Implant (16.2k), Mastectomy (10.5k), VPI (9.3k), LE Coverage Consult (8.9k), Mandibular Fixation (8.7k), Fat Grafting (8.1k), Scapular Free Flap (8.0k), CRPP (7.4k, 64 steps).
- **Steps depth:** your Standard requires 10–15 steps with Endpoint + Pitfall each; pages carry 9–64 numbered steps. Incompatible with 2 minutes as written.
- **Preoperative Optimization** (typed pathology): a principles page. Proposed `(Ref)`.
- **Facial Injuries:** umbrella page with `[PLACEHOLDER — PPT content to follow]`.
- **Admin pages** (Clinical Administrative Workflow, Intraoperative Consult, Duke/WashU admin): outside templates → `type: admin`, structure untouched.
- **Templates `cCases` / `cPatient`:** patient-case system (Dataview on `#Clinical/Patient`); no patient notes exist. Keep, but it is a PHI risk on a synced vault.
- **Research (678) and Career (18):** no Paper template fits. They're project notes; only `type` is added.
- **The new consult template has no Anatomy or Steps.** Existing consult pages (Facial Laceration etc.) carry both; Steps maps to `Procedure`, Anatomy folds into Exam.

## 6. Decisions needed before Phase 2
See chat.

## Appendix: section mapping (old Standard → new templates)
**Dx:** Overview ← Overview + Epidemiology + Pathophysiology · Anatomy · Embryology (new, only where relevant) · Presentation ← Presentation (history half) · Physical Exam ← Presentation (exam half) · Workup ← Workup + Differential · Classification ← Classification & Decision Making · Management · Complications · Pearls ← Pearls + Exam Points · Attending Preferences ← "Attending input" callouts · Related ← Links · Sources ← footnotes. Outcomes → Management/Pearls (key numbers) or a Paper note. History → `_Archive/Long Form`.

**Op:** Indications ← Overview + Indications + Classification & Decision Making · Contraindications · Anatomy · Setup ← Evaluation + Equipment + OR/Bedside Setup · Steps ← Steps + Critical Steps (critical step flagged ⚠ inline) · Pitfalls ← Pearls + Exam Points + step pitfalls · Postop ← Postoperative Care + Complications · Attending Preferences ← Attending Deviations (+ attending-specific setup) · Related ← Links · Sources (proposed addition, so footnotes have a home).

**Consult:** Urgency ← Overview + Contraindications threshold · History / Exam ← Evaluation ("on the phone" + examination) + Anatomy · Workup ← Studies · Decision ← Indications + Classification & Decision Making · Procedure ← Steps (bedside) · Supplies ← Equipment + Bedside Setup · Dispo & Follow-up ← Disposition & Follow-Up · Note Template ← SmartPhrase if one exists · Attending Preferences · Related.
