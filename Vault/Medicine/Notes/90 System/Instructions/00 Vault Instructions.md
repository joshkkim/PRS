---
type: system
status: complete
created: 2026-11-01
updated: 2026-11-01
tags:
- system/instructions
---
# Vault Instructions

Entry point for any Claude session (Claude Code, Cowork, or a Claude Project) that edits this vault. Read the modules you need; each stands alone.

| Module | Use when |
|---|---|
| [[01 Structure and Naming]] | Creating, moving, or renaming any note |
| [[02 Page Standard]] | Writing or editing any clinical page, short or long form |
| [[03 Note Intake]] | The user hands over stream-of-consciousness notes to file |
| [[04 Sourcing]] | Adding clinical facts or citations |
| [[05 Sync and Delivery]] | Getting changes onto the user's devices |

## Standing Rules
- **No PHI, ever.** No names, ages, dates of service, MRNs, room numbers, or case identifiers of any patient. Generalize to the problem.
- **Never delete a note.** Obsolete or duplicate → `Notes/_Archive/`.
- **Never overwrite existing content with new notes.** Conflicts are flagged (see [[03 Note Intake]]).
- **Do not invent clinical specifics** (doses, thresholds, classifications, protocols). Uncertain → `[verify]` or `[verify: what to check]`.
- **Attendings vs residents:** attendings are Hoppe, Humphries, McIntyre, Davis, Lewis, Lentskevich, Arnold (Walker signs as attending; confirm). **Kuhrau (`CK*`), Islam (`SEI*`), Elver (`AE*`), Googe (`GOOGE*`), `CF*` are residents**; their dictations are service technique, never Attending Preferences.
- The user has Anki decks for the textbooks. Pages carry the most relevant points for doing the case or consult, not every fact.

## Quick Prompts
Intake (paste after the notes):
```
Read Notes/90 System/Instructions/00 Vault Instructions.md and 03 Note Intake.md, then integrate these notes into the vault.
```
New page (both forms):
```
Read Notes/90 System/Instructions/00 Vault Instructions.md, 01 Structure and Naming.md, 02 Page Standard.md, and 04 Sourcing.md, then create the short and long form pages for: <topic>
```
Long form for an existing page:
```
Read Notes/90 System/Instructions/00 Vault Instructions.md, 02 Page Standard.md (Long Form), and 04 Sourcing.md, then write the long form for: <page title>
```

## Checker
- `python3 Anki/_ClaudeProject/scripts/verify_page.py --all` (or a path): properties, section order, links, footnotes, filler phrases
- `python3 Anki/_ClaudeProject/scripts/audit_sources.py` (or a path): every book in `source` contributes a footnote
- Run both before finishing; both should report 0 errors
