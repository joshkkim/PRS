---
Title: Clinical Page Standard
Purpose: Superseded 2026-11-01; points to the modular vault instructions
Date Created: 2026-07-14
Date Modified: 2026-11-01
tags:
  - ClaudeProject
  - Instructions
---

# Clinical Page Standard (superseded)

As of **2026-11-01** the vault uses a new structure, page standard, and intake workflow. The rules now live **inside the vault** so every tool (Claude Code, Cowork, a Claude Project) reads the same files:

| Read | For |
|---|---|
| `Vault/Medicine/Notes/90 System/Instructions/00 Vault Instructions.md` | Entry point, standing rules, quick prompts |
| `01 Structure and Naming.md` | Folders, `Title (Type)` names, properties, tags |
| `02 Page Standard.md` | Sections per type, Steps format, style, Attending Preferences, Related, Sources |
| `03 Note Intake.md` | Integrating stream-of-consciousness notes |
| `04 Sourcing.md` | Textbooks, `texts.py`, `[verify]`, papers |
| `05 Sync and Delivery.md` | Getting changes to the devices |

In Cowork the vault mounts at `$HOME/mnt/Vault/Medicine/`; in a git checkout it is `Vault/Medicine/`.

Checkers: `python3 scripts/verify_page.py --all` (page standard) and `python3 scripts/audit_sources.py` (every cited book contributes a footnote). The pre-2026-11 checker is `scripts/verify_page.v1-old-standard.py`.

Still in force from the old rules: accuracy above all (a blank beats a plausible falsehood); no PHI; supplement before creating; residents (`CK*`, `SEI*`, `AE*`, `GOOGE*`, `CF*`) are never Attending Preferences; Anki cards follow `Card Instructions`.

The previous full text is in `_archive/2026-11-01/Clinical Page Standard.md`.
