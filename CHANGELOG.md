# Vault Reorganization: Changelog

Branch: `claude/vault-reorg` · Backup of the untouched vault: branch `backup/vault-pre-reorg-2026-11-01` · Date: 2026-11-01

## Summary
- 139 clinical pages: 69 Procedure, 28 Pathology, 22 Consult, 1 Reference complete or draft; 18 new stubs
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

## Not Done Yet
- Pages are 15–25% shorter, not condensed further; the largest (Implant-Based Breast Reconstruction, Mastectomy, VPI Surgery, Fat Grafting) would benefit from a manual trim
- Textbook **citations** are complete per page; **new content** from the gap books (Green's on hand pages, Dallas on Rhinoplasty, Ellis on facial approaches, Neligan on breast and aesthetic) was added to the consult guides only; existing pages still mostly carry their original sources
- 18 stubs need writing; Facial Trauma still has the PPT placeholder
- Some converted headings (track names) are longer than 2 words
- Correction to the Phase 1 report: `verify_page.py` did exist; my listing was truncated

## Manual Steps
1. **Bring the changes over** (pick one)
	- Vault is the git checkout on your Mac: quit Obsidian on the Mac → `git fetch origin` → merge `claude/vault-reorg` into `main` (or open a PR) → `git pull` → reopen Obsidian. Let Obsidian Sync push to the phone; don't edit on the phone until it finishes
	- Vault is a separate folder: quit Obsidian, zip the vault as a backup, replace its `Notes/` and `.obsidian/` with the repo's `Vault/Medicine/Notes/` and `.obsidian/`, reopen. Notes you created after you pushed: drop them in `00 Inbox` and run intake
2. **Created dates (optional, before step 1):** on the Mac, `git show origin/claude/vault-reorg:tools/export_birthtimes.py > /tmp/eb.py && python3 /tmp/eb.py "<vault path>" > ~/birthtimes.json`; after step 1, `python3 tools/apply_created.py "<vault path>" ~/birthtimes.json`. Fills only empty `created` values. Obsidian Sync has likely reset file dates on the phone, so use the Mac
3. **Install Linter** (Community plugins). Settings are pre-written; check YAML Timestamp: created key `created`, modified key `updated`, format `YYYY-MM-DD`, "Force date created key value retention" on, lint on save on
4. **Templater:** Settings → template folder `Notes/90 System/Templates`, "Trigger Templater on new file creation" on. Make a new note from a template with the command "Templater: Create new note from template"
5. **Optional:** turn on core plugin *Properties view*; re-index Smart Connections; reset Make.md folder icons
6. **Skills:** upload the two `SKILL.md` files at claude.ai → Settings → Skills
7. **Review:** open `80 Dashboards/Worklist` (stubs, drafts) and search `[verify]`
