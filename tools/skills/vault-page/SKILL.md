---
name: vault-page
description: Create, expand, or reformat a clinical page (Pathology, Procedure, Consult, Reference) in its short or long form, or a Paper note in the plastic surgery Obsidian vault, sourced from the textbook cache. Use for "make a page for…", "flesh out the stub…", "write the consult guide for…".
---

# Vault Page

1. Locate the vault: `$HOME/mnt/Vault/Medicine` (Cowork) or `Vault/Medicine` in the git checkout.
2. Read `Notes/90 System/Instructions/00 Vault Instructions.md`, `01 Structure and Naming.md`, `02 Page Standard.md`, `04 Sourcing.md`.
3. Search the vault (file names and `aliases`) for an existing page; supplement it if one exists.
4. Every clinical page has a short form (`10 Clinical/<Region>/<Title> (<Type>).md`) and a long form (`10 Clinical/<Region>/Long Form/<Title> (<Type>, Long Form).md`, templates `c<Type>Long`); follow `01 Structure and Naming.md` (Short and Long Forms) and the Long Form section of `02 Page Standard.md`. The long form must be detailed enough to perform the operation or run the consult from the page alone; it contains every fact on the short form with the same footnote and embeds the short form's Attending Preferences (and, for procedures, Personal Prep and Postop Plan).
5. Procedure short forms carry a blank `## Personal Prep` checklist before Setup, a blank `#### Postop Plan` text block in Postop, and an `## Attending Preferences` section whose `### By Step` list (one line per step an attending does differently; none when no preferences are recorded) sits at the top; after scaffolding, `longform.py link` adds any missing sections. Never fill Personal Prep or Postop Plan yourself; craniofacial skeletal cases get only `- [ ] Print CT head/face with 3D reconstructions, all views`.
5. New page: copy the template from `Notes/90 System/Templates/` (`cPathology`, `cProcedure`, `cConsult`, `cReference`, `rPaper`), fill properties by hand (Templater code is not run outside Obsidian), save as `Notes/10 Clinical/<Region>/<Title> (<Type>).md`.
6. Source from the textbook cache (`Anki/_ClaudeProject/scripts/texts.py`); list every relevant chapter in Sources and use a footnote from each listed book (keys and format in `04 Sourcing.md`); flag source conflicts inline; mark anything unconfirmed `[verify]`. Headings 1–4 words, qualifiers on an italic line beneath; no footnotes inside callouts. Short form: only what matters for doing the case or consult (the user has Anki decks); long form: comprehensive.
7. Link both ways in Related, including short ↔ long (`- Long form:` / `- Short form:`), and set `long:` on the short page.
8. Run `python3 Anki/_ClaudeProject/scripts/verify_page.py "<path>"` and `python3 Anki/_ClaudeProject/scripts/audit_sources.py "<path>"`; fix until both report 0.
