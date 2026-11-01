---
name: vault-page
description: Create, expand, or reformat a clinical page (Pathology, Procedure, Consult, Reference) or a Paper note in the plastic surgery Obsidian vault, sourced from the textbook cache. Use for "make a page for…", "flesh out the stub…", "write the consult guide for…".
---

# Vault Page

1. Locate the vault: `$HOME/mnt/Vault/Medicine` (Cowork) or `Vault/Medicine` in the git checkout.
2. Read `Notes/90 System/Instructions/00 Vault Instructions.md`, `01 Structure and Naming.md`, `02 Page Standard.md`, `04 Sourcing.md`.
3. Search the vault (file names and `aliases`) for an existing page; supplement it if one exists.
4. New page: copy the template from `Notes/90 System/Templates/` (`cPathology`, `cProcedure`, `cConsult`, `cReference`, `rPaper`), fill properties by hand (Templater code is not run outside Obsidian), save as `Notes/10 Clinical/<Region>/<Title> (<Type>).md`.
5. Source from the textbook cache (`Anki/_ClaudeProject/scripts/texts.py`); list every relevant chapter in Sources; mark anything unconfirmed `[verify]`. Keep only what matters for doing the case or consult; the user has Anki decks for detail.
6. Link both ways in Related.
7. Run `python3 Anki/_ClaudeProject/scripts/verify_page.py "<path>"` to zero errors.
