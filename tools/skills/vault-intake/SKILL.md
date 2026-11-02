---
name: vault-intake
description: Integrate stream-of-consciousness clinical notes (rounds, OR, clinic, attending preferences) into the plastic surgery Obsidian vault. Use when the user pastes notes or says "file these notes", "add this to the vault", or "integrate my notes".
---

# Vault Intake

1. Locate the vault: `$HOME/mnt/Vault/Medicine` (Cowork) or `Vault/Medicine` in the git checkout.
2. Read `Notes/90 System/Instructions/00 Vault Instructions.md` and `03 Note Intake.md` in full, plus `02 Page Standard.md` for section names.
3. Save the raw notes to `Notes/00 Inbox/YYYY-MM-DD Intake.md` first.
4. Follow `03 Note Intake.md` step by step: strip PHI, split into items, place each in the right page and section, clinical facts in full on the long form (and one line on the short form if it changes what you do), attending preferences only on the short form under `### Dr. Name` → `#### date` plus, on procedure pages, a one-line `- **<Step> <label>** · <Attending>: <short version>` in the `### By Step` list (only steps that vary; in case order), stubs for new topics, conflict callouts instead of overwriting, bump `updated`, log in `Notes/90 System/Intake Log.md`.
5. Run `python3 Anki/_ClaudeProject/scripts/verify_page.py` and `audit_sources.py` on every page touched; fix errors.
6. Move the raw note to `Notes/_Archive/Intake/`.
7. Report: pages changed, stubs created, conflicts flagged, unplaced items.
