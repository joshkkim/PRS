---
type: system
status: complete
created: 2026-11-01
updated: 2026-11-01
tags:
- system/instructions
---
# Structure and Naming

## Folders
| Folder | Holds |
|---|---|
| `Notes/00 Inbox/` | Raw notes waiting for intake; new notes with no template |
| `Notes/10 Clinical/<Region>/` | Pathology, Procedure, Consult, Reference pages (short form) |
| `Notes/10 Clinical/<Region>/Long Form/` | The long form of each page in that region |
| `Notes/20 Research/Papers/` | Paper summaries |
| `Notes/20 Research/Projects/<PI>/` | The user's research projects (own schema; leave as is) |
| `Notes/30 Admin/` | Workflow and administrative pages |
| `Notes/40 Career/` | Career and mentorship notes |
| `Notes/80 Dashboards/` | Bases views |
| `Notes/90 System/` | Templates, Attachments, Instructions, Intake Log, rename map |
| `Notes/_Archive/` | Obsolete, duplicate, pre-2026-11 originals (`Pre-2026-11 Versions`), processed intake notes (excluded from search) |

Regions (folder → `region` value): Hand `hand` · Craniofacial `craniofacial` · Head & Neck `head-neck` · Breast `breast` · Trunk `trunk` · Lower Extremity `lower-extremity` · Skin `skin` · Aesthetic `aesthetic` · General `general`.
- Craniofacial: facial fractures, cleft, craniosynostosis, pediatric craniofacial
- Head & Neck: oncologic and soft-tissue reconstruction, scalp, ear, facial paralysis, facial soft-tissue consults
- General: wounds, grafts, microsurgery, anesthesia, lines, principles

## Titles
- `Title Case Name (Type)`; type is a full word: **(Pathology)**, **(Procedure)**, **(Consult)**, **(Reference)**, **(Paper)**
- Parentheses, never square brackets (brackets break wikilinks)
- Concise: the name a resident would search; standard abbreviations allowed when they are how the topic is said (TFCC, ZMC, NSTI, DIEP)
- Same topic, different types collide on purpose and are told apart by suffix: `Carpal Tunnel Syndrome (Pathology)`, `Carpal Tunnel Release (Procedure)`
- Papers: `FirstAuthor Year Short Title (Paper)`, e.g. `Graham 2008 CTS-6 Electrodiagnosis (Paper)`
- Put the unsuffixed name and common synonyms in `aliases`
- Long form: same title with `, Long Form` inside the parentheses: `Carpal Tunnel Release (Procedure, Long Form)`; aliases get ` Long Form` appended (`Carpal Tunnel Release Long Form`), never the bare name

## Short and Long Forms
Every Pathology, Procedure, Consult, and Reference page exists in two forms:

| | Short form | Long form |
|---|---|---|
| File | `10 Clinical/<Region>/<Title> (<Type>).md` | `10 Clinical/<Region>/Long Form/<Title> (<Type>, Long Form).md` |
| Purpose | Read on the phone minutes before the case or consult | Study the night before; detailed enough to perform the operation, run the consult, or manage the condition from the page alone |
| Length | As short as the case allows | As long as the topic needs |
| Attending Preferences | **Live here** (intake writes here) | Embedded from the short form: `![[<Title> (<Type>)#Attending Preferences]]` |
| Personal Prep, Postop Plan (procedures) | **Live here** (you fill them in) | Embedded: `![[<Title> (Procedure)#Personal Prep]]`, `![[<Title> (Procedure)#Postop Plan]]` |
| Properties | `long: "[[<Title> (<Type>, Long Form)]]"` | `form: long`, `short: "[[<Title> (<Type>)]]"` |

- The short form is a strict subset of the long form: every fact on the short page is also on the long page, with the same footnote
- Each links to the other in Related (`- Long form: [[…]]` / `- Short form: [[…]]`)
- Section standard for each: [[02 Page Standard]]

## Properties
Clinical pages:
```yaml
type: pathology | procedure | consult | reference
form: long                          # long form only; omit on short pages
region: hand
status: stub | draft | complete
setting: or | bedside | both        # procedure and consult only
created: YYYY-MM-DD                 # never change after creation
updated: YYYY-MM-DD                 # Linter updates on save
aliases: [Name Without Suffix, Synonym]
source: [Grabb 82, Green's 28, Janis 92, OpTech P6-26]
attendings: [Davis]                 # every attending under Attending Preferences
tags: [hand/nerve]                  # topic only, ≤2 levels
```
Papers: `type: paper`, `region`, `status`, `created`, `updated`, `authors`, `year`, `journal`, `doi`, `pmid`, `topic: [[Page (Type)]]`, `tags`.
Research projects keep their own `Type` / `Status` / `Project` schema and are not given `type`.
Admin and career notes: `type: admin` or `type: career`.

Status: **stub** = template and sources only · **draft** = partly written or has open `[verify]` items that matter · **complete** = every applicable section written and sourced.

## Tags
Topic only. Type and region are properties, not tags.
`hand/tendon` `hand/nerve` `hand/fracture` `hand/infection` `hand/soft-tissue` `hand/arthritis` `hand/vascular` `hand/trauma` `hand/wrist` · `cmf/trauma` `cmf/cleft` `cmf/cranio` · `head-neck/recon` `head-neck/scalp` `head-neck/facial-paralysis` · `breast/recon` `breast/aesthetic` · `aesthetic/nose` `aesthetic/eyelid` `aesthetic/fat` · `trunk/chest` `trunk/abdomen` `trunk/perineum` · `wound` `wound/pressure` `burn` `skin/lesion` `skin/vascular-anomaly` · `microsurgery` `nerve` `graft` `expansion` `anesthesia` `periop` `lower-extremity` `ear` `body`

## Creating a Page
- Use the Templater template (`90 System/Templates/cPathology`, `cProcedure`, `cConsult`, `cReference`, `rPaper`); it names, files, and dates the note
- Without Templater (e.g., Claude editing files): copy the template body, fill properties by hand, save in `10 Clinical/<Region>/`
- Search the vault first (file names and `aliases`); add to an existing page when one covers the topic

## Moving and Renaming
- Inside Obsidian: rename in Obsidian so links update automatically
- Outside Obsidian (scripts, Claude): rewrite every `[[Old Name]]`, `[[Old Name#…]]`, `[[Old Name|…]]` across the vault; inside tables escape the pipe as `\|`
- Record moves in `90 System/rename-map.json` when done in bulk
