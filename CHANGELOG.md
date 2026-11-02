# Vault Reorganization: Changelog

Branch: `claude/vault-reorg` · Backup of the untouched vault: branch `backup/vault-pre-reorg-2026-11-01` · Date: 2026-11-01

## Summary
- 170 clinical pages: 96 Procedure, 48 Pathology, 25 Consult, 1 Reference (168 complete, 2 draft, 0 stubs), each with a short form and a long form (340 pages, all long forms complete)
- Every page follows its type's template (0 checker errors: `python3 Anki/_ClaudeProject/scripts/verify_page.py --all`)
- 105 original pages preserved in full in `Notes/_Archive/Long Form/` and linked from each page's Related
- Nothing deleted; obsolete notes moved to `Notes/_Archive/`

## Phase 2: Structure and Naming
- New folders: `00 Inbox`, `10 Clinical/<Region>`, `20 Research/{Papers,Projects}`, `30 Admin`, `40 Career`, `80 Dashboards`, `90 System`, `_Archive`
- Grabb chapter folders removed; chapter is now the `source` property
- Titles: `Name (Pathology|Procedure|Consult|Reference|Paper)`; old names kept as `aliases`; all links rewritten (table links escaped)
- Retyped consult → procedure (bedside): Central Line Placement, Line Removal, Hand Steroid Injection, Local Anesthesia and Nerve Blocks, Hand Splinting, Negative Pressure Wound Therapy, Nasal Fracture Reduction
- Renames of note: Lesion Removal → Congenital Nevus Excision; IV Infiltrate → Extravasation Injury (Consult); Hernia Repair → Abdominal Wall Reconstruction; Finger Amputation and Debridement → Revision Amputation; Craniomaxillofacial Fracture ORIF → Facial Fracture ORIF; Facial Injuries → Facial Trauma. Full map: `Notes/90 System/rename-map.json`
- `(0) Sort`: Cleft Lip, Cleft Lip Repair, Dermoid Cyst, Dermoid Cyst Excision → `10 Clinical/Craniofacial`; CuTS Therapy M1 → `20 Research/Projects/Hammert`; its PDF → Attachments
- Properties on clinical pages: `type, region, status, setting, created, updated, aliases, source, attendings, tags`; 17 empty research fields removed from clinical pages
- Research project notes keep their own `Type/Status/Project` schema (adding lowercase `type`/`status` would collide in Obsidian); `Created`/`Date Created` normalized to `created`
- `created`: all 139 clinical pages have it (from the old `Date Created`). 262 research, admin, career, and template notes have none; see Manual Steps 2
- Dashboards (Bases): Pathology, Procedures, Consults, References, Papers, Worklist (Inbox, Stubs, Drafts), Attendings, Research Products
- Settings: new notes → `00 Inbox`; attachments → `90 System/Attachments`; `_Archive` excluded from search and graph; bookmarks point to dashboards

## Phase 3: Templates and Style
- Sections remapped to the new templates; same headers, same order per type
- Overviews (Pathology) and Urgency (Consult) rewritten as bullets; remaining paragraphs split into bullets
- Steps: numbered, sub-bullets, ⚠ pitfall on the step; Endpoint lines dropped
- Merged and de-duplicated: Critical Steps + Pearls + Exam Points → Pitfalls (Procedure) or Pearls (Pathology); Outcomes → Postop or Management; Evaluation + Equipment + OR/Bedside Setup → Setup; Differential → Workup; Epidemiology and Pathophysiology → Overview
- History sections and the Contents block dropped (kept in Long Form)
- Added beyond your template: **Complications** in Procedure (every op page had large tables); **Sources** in every type; **Staffing Checklist** in Consult → Decision
- Em-dash explanations, bolded lead-ins, and filler phrases removed; uncertainty flags normalized to `[verify]` (109 flags open)
- Attending Deviations tables → `## Attending Preferences` → `### Dr. Name` → `#### date` (date = page's last-modified date before reorg); attending-specific setup lines moved there; "Attending input" questions → `### Open Questions`
- Related rebuilt for every page, grouped by type, bidirectional
- Sources: every relevant chapter of Grabb 9e, Green's 8e, Neligan 5e, Janis 3e, Operative Techniques 3e, Flaps & Reconstructive Surgery 2e, Dallas 4e, Ellis 3e, Michigan 2e listed on each page (map in `tools/vault-reorg/sources_map.py`); unused footnotes kept as Further Reading
- Splits: Velopharyngeal Insufficiency (Pathology) + VPI Surgery (Procedure); Inguinal Hernia Repair (Procedure) split from AWR
- Templates rewritten: `cPathology`, `cProcedure`, `cConsult`, new `cReference`, new `rPaper` (Templater: prompts for name and region, adds suffix, files into the region folder, stamps `created`). Old templates in `_Archive/Templates (Pre-2026-11)`

## Phase 4: Consult Guides
New, sourced to Janis, Grabb, Michigan, Green's, Op Tech, Neligan, Ellis, Dallas:
Laceration Repair · Distal Radius Fracture · Fingertip Injury · Nail Bed Injury · Flexor Tendon Laceration · Extensor Tendon Laceration · Hand Fracture · Hand Infection (FTS, abscess, bites) · Facial Fracture (nasal, orbital, ZMC, mandible) · Necrotizing Soft Tissue Infection · Compartment Syndrome · Burns · Pressure Injury · Wound Dehiscence (incl. sternal)
- Existing Extravasation Injury, Facial/Scalp/Tongue/Finger Laceration, Auricular Hematoma, Extremity Ischemia, Lower Extremity Coverage: Staffing Checklist added
- Stubs (sources filled, ready to write): Lymphedema, Osteomyelitis, Boutonnière Deformity, Swan-Neck Deformity, Craniofacial Clefts, Facial Paralysis, Melanoma, Basal Cell Carcinoma (Pathology); Fibula, ALT, Radial Forearm Free Flaps, Latissimus Dorsi Flap, Gracilis Flap, Nipple-Areolar Reconstruction, Fasciotomy, Z-Plasty, Flexor Tendon Repair, Extensor Tendon Repair (Procedure)

### Suggested Consults for Later Phases
Free flap compromise (flap check) · Postoperative hematoma (breast, face) · High-pressure injection injury · Replantation call · Hand or face dog bite in a child · Eyelid and lip laceration · Ear laceration and avulsion · Mangled upper extremity · Gunshot wound to hand or face · Frostbite · SJS/TEN · Hidradenitis flare · Infected breast implant or expander · Seroma after body contouring · Scalp avulsion · Open abdomen closure

## Phase 5: Intake and Instructions
- Modular rules in the vault: `Notes/90 System/Instructions/00–05` (structure, page standard, intake, sourcing, sync)
- Intake log: `Notes/90 System/Intake Log.md`; raw notes kept in `_Archive/Intake/`
- `Anki/_ClaudeProject/Clinical Page Standard.md`, `Procedure Page Creation — Instructions.md`, `Procedure Page Prompt.md` now point to the vault modules (old text in `Anki/_ClaudeProject/_archive/2026-11-01/`), so `/procedure-page` keeps working
- `scripts/verify_page.py` rewritten for the new standard; old checker kept as `scripts/verify_page.v1-old-standard.py`
- Skills to upload: `tools/skills/vault-intake/SKILL.md`, `tools/skills/vault-page/SKILL.md`

## Phase 7: Follow-up (Top-10 Pages and Remaining Items)
#### New Pages (31)
- **Stubs written in full (18):** Lymphedema, Osteomyelitis, Boutonnière Deformity, Swan-Neck Deformity, Craniofacial Clefts, Facial Paralysis, Melanoma, Basal Cell Carcinoma; Fibula, ALT, Radial Forearm Free Flaps, Latissimus Dorsi Flap, Gracilis Flap, Nipple-Areolar Reconstruction, Fasciotomy, Z-Plasty, Flexor and Extensor Tendon Repair
- **Hand:** Dupuytren Fasciectomy, Thumb CMC Arthroplasty, Cubital Tunnel Release (Procedure); Ganglion Cyst, Scaphoid Fracture (Pathology)
- **Craniofacial:** Cleft Palate, Le Fort Fracture, NOE Fracture, Frontal Sinus Fracture (Pathology); Orbital Floor Repair (Procedure)
- **Head & Neck:** Microtia (Pathology); Otoplasty, Paramedian Forehead Flap, Local Facial Flaps, Lip Reconstruction, Eyelid Reconstruction (Procedure)
- **Breast:** Gynecomastia, Capsular Contracture, BIA-ALCL, Macromastia (Pathology); Breast Hematoma (Consult)
- **Aesthetic and Body:** Facelift, Brow Lift, Neurotoxin Injection, Filler Injection, Liposuction, Brachioplasty (Procedure); Filler Vascular Occlusion (Consult)
- **Lower Extremity:** Reverse Sural Flap (Procedure)
- **Skin:** Hidradenitis Suppurativa (Pathology)
- **General:** Flap Compromise (Consult)
- Not created because an existing page already covers the topic in depth (avoids duplication): Ventral Hernia → Abdominal Wall Reconstruction; Sternal Wound → Wound Dehiscence; Open Tibial Fracture → Lower Extremity Coverage; Diabetic Foot → Chronic Wound; Infantile Hemangioma and Vascular Malformation → Vascular Malformation Excision

#### Trims
- **Implant-Based Breast Reconstruction:** Device Selection and Prior Augmentation condensed; thrombophilia section moved to [[Preoperative Optimization (Reference)]]; hematoma technique moved to [[Breast Hematoma (Consult)]]; complications now link to Capsular Contracture, BIA-ALCL, Breast Hematoma
- **Mastectomy, VPI Surgery, Fat Grafting:** Pitfalls rewritten without repeats of the step ⚠ items; trivia gathered under `#### High-Yield`; duplicated outcomes merged
- 293 long headings shortened (1–4 words, Title Case); service phrases, sources, and qualifiers moved to an italic line under the heading; anchor links updated
- Footnotes moved out of callouts vault-wide (`*Sources:*` line under the callout)

#### Gap-Book Content
- **Green's 8e:** content added to every hand page (33 pages had none); one footnote per chapter
- **Dallas 4e:** Rhinoplasty (analysis, TXA, aftercare)
- **Ellis 3e:** Orbital Fracture, Orbital Floor Repair, Facial Fracture ORIF, NOE, Le Fort, Mandible Fracture (incision levels, nerve landmarks, safe zones)
- **Neligan 5e:** Breast Reduction, Augmentation, DIEP, Mastopexy, Latissimus, Nipple-Areolar Reconstruction, Gynecomastia, Blepharoplasty, Facelift, Brow Lift, Filler Injection
- Source conflicts flagged inline, not overwritten (e.g. MABC piercing point Janis vs Grabb; Leddy I timing; HS pathophysiology Michigan vs Grabb)

#### Other
- Facial Trauma placeholder replaced: deck found on Drive (*Principles of Facial Trauma*, Songcharoen); unique pearls added with a footnote
- `[verify]` flags: 202 open (search `[verify]` or open `80 Dashboards/Worklist`)

## Phase 8: Full Textbook Coverage and Export
#### Content From Every Cited Book
- Rule: every book listed in a page's `source` must contribute at least one footnoted statement. Before: 489 page-book gaps (Neligan 140, Michigan 126, Op Tech 88, Grabb 62, Janis 51, Flaps 9, Green's 6, Ellis 4, Dallas 3). After: 15
- 160 clinical pages gained ~1,180 sourced lines, placed in Pearls (Pathology), Pitfalls (Procedure), or Decision (Consult), one footnote per chapter (`neliganv2-12`, `optechp1-20`, `michigan34`, …)
- Facts already on the page were skipped; disagreements between books are flagged inline (e.g. frontal sinus fracture force, giant nevus melanoma risk, nevus sebaceus BCC risk, macromastia definition, spring removal timing, safe-position MP angle)
- The 15 remaining gaps are chapters that do not cover the page's topic (left listed; remove if you prefer):

| Page | Book (chapter) |
|---|---|
| Accessory Tragus Excision | Janis 32, Neligan V3-4 |
| Alveolar Bone Graft | Janis 30 |
| Auricular Hematoma, Earlobe Repair | Neligan V3-4 |
| Central Line Placement | Neligan V1-9 |
| Line Removal | Neligan V1-9, Grabb 13 |
| Distal Biceps Repair | Grabb 91 |
| Gynecomastia | Michigan 36 |
| Extravasation Injury | Michigan 55 |
| Cyst Excision | Michigan 14 |
| DermaClose Placement | Michigan 8 |
| Abdominal Wall Reconstruction | Michigan 49 |
| Inguinal Hernia Repair | Op Tech P5-07 |

#### Instructions Updated
- `02 Page Standard`: heading rules (1–4 words, qualifiers on an italic line), `#### High-Yield`, no footnotes in callouts, no repeated facts across sections, per-book coverage rule
- `04 Sourcing`: footnote key table, inline source-conflict format, coverage check
- `00 Vault Instructions`, `03 Note Intake`, `05 Sync and Delivery` (export section); both skills; `Anki/_ClaudeProject/Clinical Page Standard.md`
- New checker: `Anki/_ClaudeProject/scripts/audit_sources.py` (`--vault PATH` works on any copy)

#### Export
- `tools/build_vault_export.sh [OUTDIR]` builds `Vault-Medicine-export-YYYY-MM-DD.zip`: `Notes/`, `.obsidian/` (minus workspace files), `IMPORT.md`, `CHANGELOG.md`, `Claude/skills/`, `Claude/checkers/`
- `.smart-env/` is not included (Smart Connections rebuilds it); no API keys are stored in the plugin settings
- Link check: 0 broken links or heading anchors in clinical pages; 61 unresolved links in research, admin, and career notes predate the reorganization (their targets never existed)

## Phase 9: Long Forms
- Every clinical page now has two forms: the short form (unchanged; read on the phone before the case) and a long form in `10 Clinical/<Region>/Long Form/<Title> (<Type>, Long Form).md`, detailed enough to perform the operation, run the consult, or manage the condition from the page alone
- Long forms contain every fact on the short form with the same footnote, plus textbook-depth tracks (OpTech, Grabb, Neligan, Green's, Flaps, Janis, Michigan, Ellis, Dallas); source conflicts are flagged inline, never overwritten
- Attending Preferences live only on the short form; the long form embeds them
- Built with `tools/vault-reorg/longform.py` (`scaffold`, `merge`, `link`); the per-page additions are kept in `tools/vault-reorg/longform-additions/` so any long form can be rebuilt after its short form changes
- Checker: `verify_page.py` knows the long-form section orders and warns when a short-form footnote or embed is missing on the long form

## Phase 10: Case Prep, Postop Plan, Attending Preferences by Step
- Every procedure short form has three new places for you to write:
	- `## Personal Prep` (before Setup): a blank checklist for your own to-dos before the case
	- `#### Postop Plan` (in Postop, before Outcomes): a blank `text` code block; Obsidian shows a copy button, so you can paste it straight into the note or orders
	- `### By Step` (top of Attending Preferences): a list of only the steps an attending does differently, one line each: `- **A12 Closure** · Davis: 3-0 PDS + 4-0 Monocryl, no drain`. Pages with no recorded preferences have none. The dated `### Dr. Name` entries stay below it for detail (replaced the original blank step × attending table; see Phase 10b)
- Long forms embed all three, so you only ever edit the short form
- Craniofacial skeletal cases have `- [ ] Print CT head/face with 3D reconstructions, all views` in Personal Prep: Cranioplasty, Facial Fracture ORIF, Mandible ORIF and MMF, Nasal Fracture Reduction, Orbital Floor Repair, Posterior Vault Remodeling, ZMC Fracture ORIF, Alveolar Bone Graft, Dermoid Cyst Excision, Fibula Free Flap, Scapular Free Flap
- `tools/vault-reorg/add_case_sections.py` adds the sections to any procedure page that lacks them (`longform.py link` runs it); templates, instructions (01, 02, 03), and both skills updated; intake writes attending preferences into the By Step list as well as the dated entry
- Facelift short form rewritten for detail: 11 steps (incision design by region, flap plane and extent, SMAS flap, SMASectomy, plication, neck, drains, closure order with sutures), fuller setup, postop protocol, complications (OpTech P1-42); misplaced Pitfalls facts moved to Anatomy, Preop, and Outcomes. The long form adds the full deep-plane track
- Coronal (stealth) incision tracks in the Posterior Vault Remodeling, Facial Fracture ORIF, and ZMC Fracture ORIF long forms: zigzag design and why, placement, hair, local, cutting in segments, edge bleeding without alopecia, planes, frontal branch anatomy, closure and galeal scoring (OpTech P2-01, P2-03, P2-04, P2-05, P2-46, P2-56, P2-57, P2-61; Ellis Ch 6)
- Deeper step-by-step technique in the thinnest long forms: Liposuction, Reverse Sural Flap, Otoplasty, Brachioplasty, Radial Forearm Free Flap, Latissimus Dorsi Flap, Orbital Floor Repair, Paramedian Forehead Flap
- `longform.py merge` accepts `## Section !prepend` to put a track first

## Phase 10b: By Step as a List
- The 96 By Step tables (all blank, ~3,300 lines) are gone; By Step is now a list of only the steps with an attending preference, one line per attending per step, in case order
- Filled from the existing dated entries on the 21 pages that have them (87 lines); the dated `### Dr. Name` entries are unchanged
- Template (`cProcedure`), `02 Page Standard`, `03 Note Intake`, both skills, `add_case_sections.py` (no longer adds a table), and `verify_page.py` (warns when a page has dated entries but no By Step list, or a line breaks the format) updated

## Not Done Yet
- Correction to the Phase 1 report: `verify_page.py` did exist; my listing was truncated
- 190 `[verify]` flags open on short forms (249 on long forms, which repeat the short-form flags and add their own)
- Personal Prep and Postop Plan are blank for you to fill

## Manual Steps
1. **Bring the changes over** (pick one; the export zip's `IMPORT.md` has the same steps)
	- Vault is the git checkout on your Mac: quit Obsidian on the Mac → `git fetch origin` → merge `claude/vault-reorg` into `main` (or open a PR) → `git pull` → reopen Obsidian. Let Obsidian Sync push to the phone; don't edit on the phone until it finishes
	- Vault is a separate folder: quit Obsidian, zip the vault as a backup, replace its `Notes/` and `.obsidian/` with the repo's `Vault/Medicine/Notes/` and `.obsidian/`, reopen. Notes you created after you pushed: drop them in `00 Inbox` and run intake
2. **Created dates (optional, before step 1):** on the Mac, `git show origin/claude/vault-reorg:tools/export_birthtimes.py > /tmp/eb.py && python3 /tmp/eb.py "<vault path>" > ~/birthtimes.json`; after step 1, `python3 tools/apply_created.py "<vault path>" ~/birthtimes.json`. Fills only empty `created` values. Obsidian Sync has likely reset file dates on the phone, so use the Mac
3. **Install Linter** (Community plugins). Settings are pre-written; check YAML Timestamp: created key `created`, modified key `updated`, format `YYYY-MM-DD`, "Force date created key value retention" on, lint on save on
4. **Templater:** Settings → template folder `Notes/90 System/Templates`, "Trigger Templater on new file creation" on. Make a new note from a template with the command "Templater: Create new note from template"
5. **Optional:** turn on core plugin *Properties view*; re-index Smart Connections; reset Make.md folder icons
6. **Skills:** upload the two `SKILL.md` files at claude.ai → Settings → Skills
7. **Review:** open `80 Dashboards/Worklist` (stubs, drafts) and search `[verify]`
