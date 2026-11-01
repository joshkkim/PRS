# Plastic Surgery Anki — Card Creation Instructions

_The single authoritative rulebook **and** runner for generating `!Plastic Surgery` note-type cards from Grabb and Smith's Plastic Surgery, 9th Edition, cross-referenced against Janis Essentials, the Michigan Manual, and Operative Techniques in Plastic Surgery, and all other textbooks._
_Last updated: 2026-10-31 (v16 — collection maintenance, Kim's decisions of 2026-10-31: (0) **tag naming standard** (§5.2): every `!!PSU` tag segment is Title Case with small words lower, book chapter tags carry a concise topic name instead of the full title, split chapters carry two decimals `(008.04)`, `(021.10)`; applied to the whole collection by `scripts/anki_console_2026-10-31.py`, with Kim's filtered decks re-pointed; (1) **imports never create a deck** — every package puts its cards in `!Plastic Surgery`; the build returns exported cards from Kim's filtered study decks to their home deck in the working copy before export, and the test import reports any deck the package would create (§1, §D.6); (2) **Neligan topic tags** — every note carries `!!PSU::Resources::Neligan::Volume.<Roman>::(<NNN>)_Title` for the Neligan 5e chapter(s) that cover its topic, from the Grabb–Neligan crosswalk `NELIGAN_CROSSWALK.md` (§5.1); (3) the manifest lists every Grabb chapter that has cards, with a verification column, and chapters added outside the original queue carry a priority (§U.1). No card-writing rule changed. v15 as it stood on 2026-10-31 is kept as `Card Instructions.v15-final.md`. Prior: 2026-10-07 (v15 — the FIGURE MANIFEST and the single-chapter FIGURE RERUN (§U.9, user decision 2026-10-07): `FIGURE_MANIFEST.md` lists every chapter with its notes that have no image and the open figures and tables of its scope; `figures/chapter_scopes.json` proposes the scope of each chapter; a figure rerun (`/anki-update figures <ch>`) closes one chapter per run with the tools in `scripts/figrun.py`; a note counts as missing figures when it has no image, or when its chapter has not yet had a figure rerun. No card-writing rule changed. v14 is kept as `Card Instructions.v14.md`. Prior v14 (2026-10-06) — the table mandate (user decision 2026-10-06): every numbered table of every textbook chapter in a run's scope is recreated in Anki as a table and placed on every card it is relevant to, or omitted with a logged reason (§6.1); the table index and ledger `scripts/tblidx.py`; plan variables `TBLSCOPE`, `TBLSKIP`, `TBLUSED` and the build's table gate (§U.3, §11.10 T). Attribution is restated in one place (§6A), and the source of a web or journal figure now sits in superscript directly beneath the figure as a citation with the site linked (§6A.2). Applies to new runs and to any chapter the user asks to rerun. v13 is kept as `Card Instructions.v13.md`. Prior v13 (2026-10-06) — the figure mandate (user decision 2026-10-06): every new card carries a figure (§7.0), sourced textbook first, then a landmark or scientific paper, then a generated diagram; every figure in every textbook chapter in a run's scope is placed on the cards it is relevant to or omitted with a logged reason (§7.5); the figure index and ledger `scripts/figidx.py`; plan variables `FIGSCOPE`, `FIGSKIP`, `FIGUSED` and the build's figure gate (§U.3, §11.10 D). Applies to new runs and to any chapter the user asks to rerun; chapters built before v13 are not reopened on their own. v12 is kept as `Card Instructions.v12.md`. Prior v12 (2026-10-05): adds the GAP-CHECK pass for chapters that already have a full card set (§U.6), the `isegap.py` in-service coverage reader, the figure-viewing and Janis crop procedure for the device shell (§U.7), and the lessons of the October gap-check run (§U.8). No card-writing rule changed: §0, §10 and the §11.10 gate are as in v11. Prior v11 (2026-10-04): the UPDATE-RUN workflow (§U) with a resumable chapter manifest and logged changes to existing cards; .apkg delivery (§D.6); the essential-and-board-relevant volume rule; the all-resources rule; figure extraction by embedded image with contact-sheet verification (§7.1a); a Michigan crosswalk. v11 is kept as `Card Instructions.v11.md`, v10 as `Card Instructions.v10.md`.)_

> **This document is authoritative and self-contained.** Read it in full before generating any card. When any prior prompt, template, or habit conflicts with a rule here, this file wins. **The user's own hand-written cards are the reference standard** (§10): every card you write must be indistinguishable from them.

---

## STANDING PREFERENCES (do not re-ask)

These are the user's confirmed defaults for every chapter run. Do not ask about any of them; apply them automatically unless the user overrides them **for a specific run**.

- **Scope: essential and board-relevant (user decision 2026-10-04).** Card what a resident would be expected to know on the in-service or at the table: in-service-tested facts, numbers and thresholds, classifications, decision rules, named anatomy, complications and their management. Leave out minor detail, epidemiology, product lists, experimental therapies and anything that fails the §11.10 trivia test. Typical yield is 30 to 70 new cards per chapter; a chapter the user has already carded well may need 10. Never two cards per fact (§E). `Scope: every testable fact` remains available as a per-run override.
- **Use every resource, card each fact once.** A board-relevant fact that is not in Grabb is still carded — from Janis, Michigan, Review of PRS, PRS Essentials, Neligan, Green's, Operative Techniques, the in-service decks and rationales, or the Hoppe review — and filed under the Grabb chapter it belongs with. Grabb and Smith is the organizational backbone. Janis, Michigan Manual, Green's, Operative Techniques, Primus Manus and any other available textbook are fair game as the *source* of a card when the fact is not in Grabb — cited to that book and tagged with its cross-reference tag. A fact that is in Grabb gets one card with the other books' wording in their source columns, not a second card per book.
- **No redundancy.** Never create a card the collection already has. Run the §E dedupe pass before drafting and again before writing; improve the existing note instead of adding a near-duplicate.
- **Figures: every card carries one, and every textbook figure is accounted for (user decision 2026-10-06, §7.0 and §7.5).** Each new card has at least one image. Textbook figures go on every card relevant to their chapter or topic, ordered on the card by relevance to the fact it tests. When no textbook has a suitable figure, find one online — a landmark paper first, then a peer-reviewed paper — and only then generate a diagram, every label of which comes from the source text. All figures of all textbook chapters in the run's scope are placed or omitted; a figure may be omitted only when it has no board-relevant content, and the omission is logged with its reason. `!!PSU::Needs.Figure::<Topic>` is the last resort after all three tiers, never a shortcut.
- **Tables: every relevant card carries the table, and every textbook table is accounted for (user decision 2026-10-06, §6.1).** A numbered table in any textbook chapter in the run's scope is recreated in Anki as a real table, cell for cell, and placed on every card relevant to its topic. A table may be omitted only when it has no board-relevant content, and the omission is logged with its reason. A table never replaces the card's figure.
- **Attribution: one form per kind of source (§6A).** Nothing in the stem. A `[Book Ch. NN]` token ends every source sentence. A textbook figure or table is attributed by its caption and its column. A web or journal figure carries its caption above and, directly beneath the image, a superscript line with the citation and the site linked to the exact page.
- **Landmark papers: the finding, not the bibliography.** A landmark card clozes what the paper found; the author is named in the stem and the year is plain text (§8b). Never a card whose only content is who published what, and never a PubMed-only card with no source sentence in a resource field.
- **In-service material is in scope.** Mine `Inservice/` for the chapter's prior questions and rationales; each discrete pearl becomes its own card tagged `Board.Recall` (§8c) — with no "board point" narration anywhere on the card.
- **Existing cards, including hand-written ones, may be corrected — every Text or Extra change is logged (user decision 2026-10-04).** Additive changes (fill an empty resource field, add a figure or table, add a cross-tag) need no justification. A change to Text or Extra needs a source-backed reason and is written to the chapter change log with before and after (§U.4). Do not restyle a hand-written card that is correct: the house voice is the user's, and a rewrite for taste is not a correction.
- **Output: an `.apkg` the user imports (§D.6), plus the archival TSV in `Cards/`.** macOS will not let the live profile folder (`Library/Application Support/Anki2`) be mounted, so the working source is the copy the user places at `Documents/Anki/joshkikm/collection.anki2`; that copy is read, never written. Direct write (§D.1–D.3) applies only in a session where `Anki2/joshkikm` is really mounted — check with `ls`, do not assume from the folder list. Do not ask where to put the output.
- **Figures and tables on updates and reruns.** The figure mandate applies to every run from v13 on, the table mandate and the §6A attribution form to every run from v14 on, and all three to a finished chapter when the user asks for it to be rerun. On a rerun every table of the scope is placed on the existing notes it is relevant to as well (additive), and web figures placed in the older form are converted to the superscript line. On a rerun, every existing note of the chapter gets a figure too (additive, so hand-written notes are included), and the chapter's figure scope is brought to zero open figures. Chapters built before v13 are not reopened unless the user names them.
- **Tags: 3-digit chapter numbers** — `(007)`, `(062)`, `(110)` (§5).
- **Neligan topic tag on every note (Kim, 2026-10-31, §5.1).** Every new card gets the Neligan 5e chapter tag(s) of its topic, whether or not Neligan text is on the card. Use `figures/neligan_crosswalk.json` to find the chapter and its exact tag spelling.
- **One deck (Kim, 2026-10-31, §1).** Every card of the `!Plastic Surgery` note type has `!Plastic Surgery` as its home deck; the chapter decks are Kim's filtered study decks. A package or TSV never names another deck, and a package must not create a deck on import.

---

## B. Starting a Session (short prompt — everything below is assumed)

The user starts a run with a short prompt, e.g. **"Make Anki cards for Grabb and Smith Chapter 62."** (or via the `/anki-cards` skill). That short prompt carries all of the following implicitly — treat every line as if the user had typed it:

1. **Read this file in full first** and follow it exactly — especially §0 (accuracy), §10 (voice) and §11.10 (the gate). The STANDING PREFERENCES are settled: do **not** re-ask about scope, cross-referencing, figure workflow, the table mandate, attribution form, landmark papers, in-service mining, output destination, or tag format.
2. **Check `_ClaudeProject/chapters/CHAPTER_STATUS.json`.** If the chapter is `COMPLETE`, stop and say so (offer a refresh/gap pass instead). If `IN_PROGRESS`, resume from the `cursor` — do not regenerate existing cards. If absent, add it as `IN_PROGRESS` and start fresh.
3. **Pull the chapter text yourself** from the pre-extracted cache — `python3 scripts/texts.py chapter grabb <N>` (or `scripts/rd.py src grabb <N>` for a whitespace-compacted read; `rd.py ise <regex>` prints the in-service question decks, `rd.py hoppe <heading>` the Hoppe review section, `scripts/q.py <regex>…` searches existing card text for dedupe) — plus every corresponding cross-reference chapter (Janis, Michigan, Green's, Neligan, Flaps, Operative Techniques, …) per the §12 crosswalk and the `*_toc.json` maps (`texts.py toc <book> <regex>`, `texts.py find <regex>`). See `Textbook Cache — README.md`. Nothing is pasted by the user.
4. **Run the §E no-redundancy pass** against the live collection before drafting.
5. **Follow the §A workflow**, checkpoint every 10 cards, run the §11.10 gate on every card, write via §D, and **report every `Needs.Review`, `Needs.Figure` and `Proposed.Delete` flag** at the end.
6. **Use `AskUserQuestion` only for what is genuinely unspecified** — e.g. an ambiguous chapter/edition match, or a per-run figure subset. Never for the settled defaults above. (The project's standing instruction to ask before a discrete task still holds: ask what is open, not what is settled here.)

**Per-run overrides** the user may append: `Figures: none this run` · `Cards only, no figure crops` · `Figures: Grabb, Janis and Michigan only` (narrows the §7.5 scope for one run) · `Tables: Grabb, Janis and Michigan only` (narrows the §6.1 scope for one run) · `Tables: none this run` · `Scope: <section>` · `Skip in-service` · `TSV only, don't write to the collection` · `Resume` · `Refresh existing cards`.

---

## 0. Accuracy Is the Prime Directive

**A wrong card is worse than no card.** Every other rule in this file (stem length, cloze count, caption style, tagging) is subordinate to factual accuracy. When formatting and truth conflict, truth wins and the card gets flagged (§0.2) — never distorted to fit a format. Accuracy is critical for a surgical trainee.

### 0.1 Anti-confabulation rules (non-negotiable)
- **Assert only what the provided source text states.** Do not add facts from memory, "common knowledge," or inference. If a number, mechanism, classification, or eponym is not in the extracted Grabb/Janis/Michigan text, it does not go on the card.
- **Every card carries its evidence.** At least one resource field (col 8/9/10, or col 12 for other books) holds the source sentence the cloze tests, ending in its `[Book Ch. NN]` token (§6.0). A card with no source text in any field cannot be verified and must not be written; if you find one, tag it `!!PSU::Needs.Review::<Topic>` with the reason `no source text` rather than back-filling from memory.
- **No invented cross-references.** If a cross-reference book's text was not provided (or says "NOT COVERED"), leave that book's field and tag empty. Never write a plausible-sounding Janis/Michigan statement you did not read. Absence of a source is not permission to generate one.
- **Preserve numbers exactly.** Never round, convert, average, or paraphrase a numeric value, range, or unit. Copy it as the source gives it. If two provided sources give different numbers, keep both and record the discrepancy in Extra in the §11.7 form — do not pick one silently.
- **Quote-cleaning must not change meaning.** You may trim a verbatim sentence to a terse stem, but trimming, collapsing an ellipsis (`…`), or removing a clause must never alter, reverse, or overstate the claim. If you cannot shorten it without risking meaning, keep it slightly longer or split the card — do not distort.
- **Uncertain? Mark it, don't guess.** If you are not sure a fact is correct or correctly attributed, add `[VERIFY: <what to check>]` on its own line in Extra (col 5) and tag the card `!!PSU::Needs.Review::<Topic>`. A flagged card is a success; a confident wrong card is the failure this deck exists to avoid.

### 0.2 Rule-Conflict Flagging Protocol (REQUIRED)
Sometimes two rules cannot both be satisfied for one fact — e.g., the fact is atomic (§11.1) but cannot fit the 160-character stem ceiling; or a required `[Book Ch. NN]` citation has no chapter number derivable from the tags; or a figure belongs on a card but its source book/column is unclear. **Never resolve such a conflict by silently dropping a rule or inventing the missing piece.** Instead:

1. **Do the safe thing first.** Prefer the resolution that cannot introduce an inaccuracy — e.g., split one over-long card into two atomic cards; move the qualifying clause to Extra; leave an unknown citation number blank rather than guessing it.
2. **If no safe resolution fully satisfies both rules, flag the card.** Add a one-line marker to Extra (col 5) and a filterable tag:
   ```
   [CONFLICT: <one line: which rules collide and what you did>]
   ```
   ```
   !!PSU::Needs.Review::<Topic>
   ```
   Example Extra line: `[CONFLICT: threshold and its condition cannot be separated; stem kept at 178 chars]`
3. **Keep the card usable in the meantime.** A flagged card still imports and studies — the flag is a note to the user, not a broken row. Never emit a placeholder that breaks the 15-column shape or the cloze syntax.
4. **Report flags at the end of a run.** When you finish a chapter, list every GUID you tagged `Needs.Review` (with the one-line reason) so the user can resolve them. Do not bury conflicts silently in the file.

`!!PSU::Needs.Review::<Topic>` and the `[VERIFY: …]` / `[CONFLICT: …]` markers are the deck's escape valve: they let generation continue without ever committing an unverified or rule-violating claim as if it were clean. They are the **only** bracketed narration allowed in Extra, and each is a single line.

> **Accuracy boundary:** generate cards only from the text you extracted (§A). If a field is "NOT COVERED" or a figure list is empty, leave the corresponding card fields/tags empty — do not supply that content from memory.

---

## A. How to Run a Chapter (workflow)

Work section by section, checkpointing every 10 cards. The process is resume-safe: if interrupted, progress is saved to the WIP file and you continue in a new session from the cursor.

1. **Read this file in full** and follow it exactly — especially §0, §10 and §11.10.
2. **Read `_ClaudeProject/chapters/CHAPTER_STATUS.json`** (create it if absent). If this chapter is `COMPLETE`, report and stop. If `IN_PROGRESS`, load its WIP file and resume from the `cursor` — do not regenerate existing cards. If absent, add it with `status: IN_PROGRESS` and start fresh.
3. **Pull the chapter text** with `python3 scripts/texts.py chapter <book> <N>` — the `*_toc.json` maps now carry each chapter's PDF page range (`start`/`end`) and the text is pre-extracted in `Texts/_work/`. Use `pdftoppm -f/-l` on the PDF only for figure crops. See `Textbook Cache — README.md`.
4. **Cross-reference every text.** Find the corresponding chapters in Janis, Michigan, Green's, Operative Techniques, Primus Manus, Netter, and anything else in `Texts/`; use the `*_toc.json` maps and the §12 crosswalk. Grabb is the organizational backbone, but any book may be the *source* of a card. One card per fact across all books (§E).
5. **Mine `Inservice/`** for the chapter's prior in-service questions, rationales, and Hoppe review material. Verify the fact is still current, then card it and tag it `!!PSU::Board.Recall::<Topic>` (§8c).
6. **Run the §E no-redundancy pass** against the live collection: know what already exists for this chapter before drafting, and decide per fact — new card, update existing note, or skip.
7. **Draft cloze cards** section by section (content priorities, §C) in the house voice (§10), updating the `cursor` in CHAPTER_STATUS.json after each section and appending to the WIP file every 10 cards.
8. **Populate source fields** (cols 8/9/10) with the source sentence the cloze tests; end every prose statement with `[Book Ch. NN]` (§6.0).
9. **Figures (mandatory, §7.0 and §7.5):** list the figure scope first (`figidx.py cov <book> <ch> …` for the Grabb chapter and every corresponding chapter of every other book). Decide for each figure from its caption, and by looking at it when the caption is not enough: place or omit. Extract or crop each placed figure (§7.1–7.2), verify it on a contact sheet, and put it on every card it is relevant to, most relevant first on each card. Then check that every card has an image; for a card with none, go to the web tier and then the generated tier (§7.0). Log a manifest row per new file (§7.4).
9a. **Tables (mandatory, §6.1):** list the table scope (`tblidx.py cov <book> <ch> …`, the same chapters as the figure scope). Decide for each table: place or omit. Recreate each placed table as HTML from the page itself, check it cell by cell against the page, and put it on every card it is relevant to.
10. **Assign tags** (§5): primary Grabb tag + a tag for every other book actually cited on the note — 3-digit chapter numbers.
11. **GUIDs** (§8): mint new ones for new notes; reuse the existing GUID when updating an existing note so the write UPDATES rather than duplicates.
12. **Run the §11.10 gate** against every card, **report all flags** (§0.2), then write the chapter with §D: move the WIP file to `Cards/ch<NNN>_<title>.txt`, dry-run the writer, apply it to the live collection, copy media, and mark the chapter `COMPLETE`.

### Per-chapter parameters (derive these yourself — the user does not paste them)
```
Chapter:      <NNN> — <Chapter Title>
Part:         <Roman numeral, from grabb_toc.json or the PDF ToC>
Primary tag:  !!PSU::Resources::Grabbs.Smith::Part.<Roman>::(<NNN>)_<Chapter_Title_In_Underscores>
Page range:   Grabb vol <I/II/III> p<first>–p<last>   (verify against the PDF's internal index)
Cross-refs:   Janis ch <N> · Michigan ch <N> · Green's ch <N> · OpTech vol/ch · Inservice years
Figures:      every figure a §7.0 card needs, unless the user limits them this run
```

### File locations (resume-safe)
- **Incomplete chapter (in progress):** `_ClaudeProject/chapters/ch<NNN>_<title>_WIP.txt`
- **Completed chapter (archival TSV):** `Cards/ch<NNN>_<title>.txt`
- **Staged figures:** source pages in `Cards/figure_pdfs/`, cropped PNGs in `Cards/media/` → copied to `collection.media` at write time (§D).
- **Chapter progress tracker:** `_ClaudeProject/chapters/CHAPTER_STATUS.json`
- **Live collection:** `Anki2/joshkikm/collection.anki2` · media `Anki2/joshkikm/collection.media/` · writer `_ClaudeProject/scripts/anki_tools.py`
- **Audit rubric and remediation tooling:** `_ClaudeProject/audit/01_rubric_proposal.md`, `scripts/build_remediation.py`, `scripts/remediate_chapter.sh` (§D.5)

Append new cards to the WIP file — never overwrite. Do not place a file in `Cards/` until the chapter and its cross-references are complete. A chapter is not complete until: (a) all sections covered, (b) Janis cross-ref attempted, (c) Michigan cross-ref attempted, (d) other texts and `Inservice/` attempted, (e) every card carries a figure and the figure scope has no open figure (§7.5) — each one placed or omitted with a reason, (e2) the table scope has no open table (§6.1), (f) the §E dedupe pass run, (g) the notes written into the live collection (§D) or the reason they were not is stated.

#### CHAPTER_STATUS.json format
```json
{
  "chapters": {
    "01": {
      "title": "Wound Healing and Tissue Repair",
      "part": "I",
      "status": "IN_PROGRESS",
      "cards_done": 18,
      "cards_total_estimate": 45,
      "cursor": "Section 3.2 — Proliferative Phase",
      "wip_file": "_ClaudeProject/chapters/ch01_Wound_Healing_WIP.txt",
      "cross_refs_done": ["Janis_ch1"],
      "cross_refs_pending": ["Michigan_ch2"],
      "last_updated": "2026-06-21"
    },
    "02": {
      "status": "COMPLETE",
      "output_file": "Cards/ch02_Flap_Classification.txt",
      "cards_total": 38,
      "last_updated": "2026-06-21"
    }
  }
}
```

---

## C. Content Priorities

Cover in order: (1) definitions, (2) classifications, (3) anatomy and spatial relationships, (4) numbers, thresholds and timing, (5) surgical pearls, decision rules and failure modes, (6) complications (incidence, risk factors, prevention, management), (7) evidence explicitly cited in the chapter, as findings (§8b).

**Skip** (do not card — the audit suspended 134 of these as trivia): author biographies and priority disputes; publication years and edition numbers as the tested fact; series sizes and single-institution statistics; national epidemiology that is not a board-testable number; "there is no consensus" / "has increased in popularity" / "reasons patients decline" sentences; procedural truisms ("confirm hemostasis before closure"); review questions unless the answer is a high-yield fact.

---

## 1. Note Type and Deck

**Note type:** `!Plastic Surgery`  
**Deck:** `!Plastic Surgery`  
All text cards live in the top-level deck. Subdeck organization is done exclusively via tags.

> **Imports never create a deck (Kim, 2026-10-31).** Every package puts its cards in `!Plastic Surgery`. Kim's chapter decks (`(004) Flap Design`, `#(112) Lymphedema`, `!!Due` and the rest) are **filtered study decks** built from tag searches; every `!Plastic Surgery` card's home deck is `!Plastic Surgery` already. Never move cards out of them and never "consolidate" them. The danger is the export: a card exported while it sits in a filtered deck makes Anki's importer create a normal deck named `<filtered deck> <timestamp>` (found 2026-10-31). So `upd.py build` (and any other export) first returns the exported notes' cards to their home deck in the working copy (`upd._home_cards`), and the test import lists any deck the package would create (`new_decks`); a package with a non-empty `new_decks` is not delivered. The import leaves the user's existing cards, and so his filtered decks, where they are.

> **Leech and marked tags.** An export without scheduling strips the `leech` and `marked` tags, so a package that updates such a note removes them on import. Leave those notes out of the package and list the change for Kim to make by hand.

> **Column 3 (deck) must be EXACTLY `!Plastic Surgery`** — never a chapter name (`(35) Facial Soft Tissue`) and never a `::`-path (`!Plastic Surgery::Surgical Instruments`). A `::` or chapter-named deck value makes Anki spawn subdecks on import. Topic/chapter grouping belongs in tags, not the deck field.

---

## 2. Field Names (verified 2026-07-26 against the live `joshkikm` collection)

The `!Plastic Surgery` note type (id `1743885539698`, single `Cloze` template) has **11 fields**, in order. The deck is `!Plastic Surgery`, id `1730238700099`.

| # | Field name | Purpose |
|---|-----------|---------|
| 1 | **Text** | Main cloze content. Rendered on front and back. Never holds an image (§7). |
| 2 | **Extra** | Always shown on back. Fragments only (§11.7): clarifiers, mnemonics, discrepancies. |
| 3 | **Lecture Notes** | Hint button. Content from lecture slides or course notes. |
| 4 | **Missed Questions** | Hint button. Notes on previous exam mistakes. |
| 5 | **Michigan Manual** | Hint button. Cross-reference from the Michigan Manual. (The field is spelled "Manual"; the *tag* namespace is the older `Michigan.Manuel` — keep both as they are.) |
| 6 | **Grabbs and Smith** | Hint button. Source sentence, figures and tables from Grabb and Smith 9th. |
| 7 | **Janis Essentials** | Hint button. Cross-reference from Janis Essentials. |
| 8 | **Netter Anatomy** | Hint button. Netter plate references. |
| 9 | **Additional Resources** | Hint button. Other books (Green's, Operative Techniques, Review of PRS…), web images, journal figures, landmark citations with URLs. |
| 10 | **One by one** | Cloze-one-by-one control field. Leave blank unless overriding behavior. |
| 11 | **ankihub_id** | AnkiHub sync id (populated on AnkiHub-sourced notes only). **Preserve verbatim — never blank it when updating an existing note.** Leave empty on brand-new cards. |

---

## 3. Tab-Separated Import Format (15 columns — the TRUE format)

This is the deck's real export/import shape. Tags are **column 15**. The canonical, lossless format is 15 columns, and updates must use it so the 11th field is preserved.

**File header (once, at the top of the output block):**
```
#separator:tab
#html:true
#guid column:1
#notetype column:2
#deck column:3
#tags column:15
```

**Row shape (⇥ = tab):**
```
[GUID]⇥!Plastic Surgery⇥!Plastic Surgery⇥[Text]⇥[Extra]⇥[Lecture Notes]⇥[Missed Questions]⇥[Michigan Manuel]⇥[Grabbs and Smith]⇥[Janis Essentials]⇥[Netter Anatomy]⇥[Additional Resources]⇥[One by one]⇥[11th field]⇥[Tags]
```

| Col | Content |
|-----|---------|
| 1 | GUID (10-char unique alphanumeric) |
| 2 | `!Plastic Surgery` |
| 3 | `!Plastic Surgery` |
| 4 | **Text** (cloze field) |
| 5 | **Extra** |
| 6 | **Lecture Notes** |
| 7 | **Missed Questions** |
| 8 | **Michigan Manuel** |
| 9 | **Grabbs and Smith** |
| 10 | **Janis Essentials** |
| 11 | **Netter Anatomy** |
| 12 | **Additional Resources** |
| 13 | **One by one** (leave blank) |
| 14 | **11th field** — preserve existing value; blank on new cards |
| 15 | Tags (space-separated) |

> **Updating existing notes:** import by GUID with "Update existing notes when first field matches." Every field in the row overwrites the note, so a row must carry the note's *full* existing content plus your edits — do not ship a row with fields blanked that were populated before (you would erase them). Output the code block directly — no preamble before the block.

---

## 4. Cloze Formatting Rules

### Syntax
```
{{c1::answer}}
{{c1::answer::hint}}    ← hint shown while blank is hidden
{{c2::answer}}          ← tested independently from c1
```

### Conventions
- **One fact per card.** Do not cram unrelated concepts. Two independent facts in one sentence are two cards.
- **Cloze the fact, not the frame.** The blank is the number, threshold, structure, eponym, direction or named option being learned — never a connective, never a single adjective lifted out of the phrase that is the fact, and never a word the stem's own wording gives away (a count with the list beside it, a definition restated, a "whereas" that implies the answer).
- **Numeric thresholds, percentages, and timing** are always cloze-deleted.
- **Classifications**: one card per grade OR one list card — whichever is more testable; a list card reuses one index (`{{c1::…}}, {{c1::…}}`).
- **Hints** only for directional or binary blanks, in the form `{{c1::not::is/is not}}`, `{{c1::lower::lower/higher}}`, `{{c1::dorsal::dorsal/volar}}`. A hint must never contain a synonym, the expansion, or part of the answer (`{{c1::extend::dorsiflex}}` and `{{c1::volar beak::anterior oblique}}` give the card away).
- **Abbreviations inside a cloze:** cloze the full term *or* the abbreviation, never `{{c1::flexor carpi ulnaris (FCU)}}`. The other form can go in Extra if it is needed.
- **≤ 3 distinct indices.** Parallel items share an index; reserve c2/c3 for a genuinely separate fact tested on its own.
- `<b>term</b>` inside a cloze only when the term itself is being learned. HTML is on: `<br>`, `<b>`, `<i>`.

### Good examples (hand-written cards from the collection)
```
Large-volume liposuction is defined as over {{c1::5}} liters of lipoaspirate.

The {{c1::medial::medial/lateral}} head of the gastrocnemius muscle is usually longer and wider.

{{c1::Taper}} needles cause tissue to spread around the needle instead of being cut by it.

The {{c1::anterior}} compartment of the thigh contains the {{c2::iliopsoas, quadriceps femoris, sartorius, and pectineus}}.

Minimally displaced mandibular fractures may be treated with {{c1::soft, non-chew diet for 4 to 6 weeks}}.
```

---

## 5. Tag Hierarchy

### Chapter numbers are ALWAYS 3 digits (changed 2026-07-26)

Every parenthesized chapter/plate number inside a `!!PSU::` tag is zero-padded to exactly **3 characters**: `(001)`, `(007)`, `(010)`, `(050)`, `(062)`, `(110)`. This applies to **every** book namespace — Grabb, Janis, Michigan, Green's, Operative Technique, Anatoking — so the tag tree sorts numerically instead of `(105)` landing before `(78)`.

The 72 pre-existing 1- and 2-digit tags in the collection were migrated with `scripts/anki_tools.py retag --apply`. Never write a 2-digit tag again; if you meet one, pad it.

### Primary tag — every Grabb & Smith card must have this:
```
!!PSU::Resources::Grabbs.Smith::Part.<Roman>::(<NNN>)_Chapter_Title_In_Underscores
```

**Rules:**
- Chapter number zero-padded to **3 digits**: `(001)`, `(007)`, `(109)`.
- Roman numeral from `grabb_toc.json` (or the PDF TOC for ch 1–9, which are missing from the JSON).
- Title words joined with `_`, matching the TOC title closely, but may be a summary or abridgement of the complete title.
- **Reuse an existing tag verbatim** when one already exists for that chapter (list them with `anki_tools.py check`/`find`) — do not coin a second spelling of the same chapter.

### Cross-reference tags — add for every book actually cited on the note:
```
!!PSU::Resources::Janis::Part.<Roman>::(<NNN>)_Chapter_Title_In_Underscores
!!PSU::Resources::Michigan.Manuel::(<NNN>)_Chapter_Title          ← Michigan has no Parts; omit that segment
!!PSU::Resources::Greens::Part.<Roman>::(<NNN>)_Chapter_Title
!!PSU::Resources::Operative.Technique::Volume.<Roman>::Part.<NN>::(<NNN>)_Chapter_Title
```
A cross-tag means "this note has that book's text or figure in a field." Do not tag a whole chapter's cards with a Janis tag because the chapters correspond; tag the notes that carry Janis content.

Multiple tags are space-separated in the tags column (col 15):
```
!!PSU::Resources::Grabbs.Smith::Part.I::(001)_Wound_Healing !!PSU::Resources::Janis::Part.I::(001)_Wound_Healing !!PSU::Resources::Michigan.Manuel::(002)_Wound_Healing
```

### 5.1 Neligan topic tags (Kim, 2026-10-31)
```
!!PSU::Resources::Neligan::Volume.<Roman>::(<NNN>[.<NN>])_Concise_Topic     e.g. !!PSU::Resources::Neligan::Volume.VI::(015)_Hand_Infections
                                                                               split chapters: (021.03)_Double_Opposing_Z-Palatoplasty, (008.04)_Lasers
```
- Unlike the other cross-reference tags, a Neligan tag means **the topic of this note is covered in that Neligan chapter**. It goes on every note, whether or not Neligan text or a Neligan figure is on the card, so that the Neligan chapter's figures can be found and placed later (`NELIGAN_FIGURE_LOG.md`).
- The chapter comes from the crosswalk (`NELIGAN_CROSSWALK.md`, `figures/neligan_crosswalk.json`): the Neligan chapters mapped to the note's Grabb chapter; when there are several, the one(s) whose text best matches the card; any Neligan chapter whose text or figure is already on the note. Take the tag spelling from the `tag` field of the JSON. Never coin a second spelling.
- Cards tagged Grabb `(012)` are the 8th-edition laser chapter and take the Grabb 21 Neligan chapters.
- Neligan chapters that Grabb 9e does not cover are marked `not_in_grabb` in the JSON (conjoined twins, aesthetic hand surgery). The 140 surgical-instrument cards (`!!PSU::Topics::Surgical.Instruments`) carry no Grabb and no Neligan tag.
- Neligan reference documents: `NELIGAN_TOC.md` (chapters, PDF pages, figure and table counts, Grabb chapters), `NELIGAN_FIGURE_REFERENCE.md` / `figures/neligan_figure_reference.tsv` (every numbered figure and table with its status). Every Neligan chapter has one figure home in `figures/chapter_scopes.json`, so its open figures appear in `FIGURE_MANIFEST.md`.

### 5.2 Tag naming standard (Kim, 2026-10-31)
- **Case:** every segment Title Case, small words lower (a, an, the, and, or, of, in, on, at, to, for, by, with, from, into, vs, per, via, as) unless first: `(072)_Nipple-Areolar_Reconstruction`, `Review.of.PRS`.
- **Concise:** a book chapter tag carries a short topic name, not the full chapter title — short enough to read in the browser sidebar, never so short it loses meaning (`(008.04)_Lasers`, `(004)_Flap_Design_and_Application`, `(053)_Complex_Regional_Pain_Syndrome`). Drop "Principles of", "Management of", leading "The", and the book's own name.
- **Numbers:** chapters 3 digits; split chapters two decimals: `(008.04)`, `(021.10)`, `(025.02)`.
- **One spelling per chapter.** `scripts/tagnames.py` holds the standard: `rename(tag)` gives the standard form of any tag, `SHORT` the concise names of the other books' chapters, `NELIGAN` those of every Neligan chapter, `neligan_tag(key)` the Neligan tag. `upd.py build` passes every tag it writes through `rename`, and new tags are coined through it. A new concise name goes into `SHORT` before it is used.
- **Imported namespaces keep their own scheme:** Netter plate tags and AnatoKing tags are not renamed.
- Anki matches tags without regard to case, so a case-only change cannot be delivered in a package: it is made with Anki's own rename (`col.tags.rename`, run from the debug console) — see `scripts/anki_console_2026-10-31.py`. Renaming a tag that a filtered deck searches for means updating that deck's search too.

### Existing Grabb & Smith tag examples (registry after the 2026-10-31 rename)
```
!!PSU::Resources::Grabbs.Smith::Part.I::(004)_Flap_Design_and_Application
!!PSU::Resources::Grabbs.Smith::Part.I::(006)_Skin_Grafts_and_Substitutes
!!PSU::Resources::Grabbs.Smith::Part.I::(007)_Muscle_and_Fasciocutaneous_Flaps
!!PSU::Resources::Grabbs.Smith::Part.I::(010)_Tissue_Expansion
!!PSU::Resources::Grabbs.Smith::Part.III::(022)_Cleft_Lip_and_Palate_Treatment
!!PSU::Resources::Grabbs.Smith::Part.IX::(109)_Abdominal_Wall_Reconstruction
```

### Functional tags
```
!!PSU::Needs.Review::<Topic>        flagged for the user (§0.2)
!!PSU::Needs.Figure::<Topic>        §7.0 card with no figure available yet (§7)
!!PSU::Proposed.Delete              suspended by an audit pass; the user decides (§D.5)
!!PSU::Board.Recall::<Topic>        in-service / board pearl (§8c)
!!PSU::Landmark.Studies::<Topic>    landmark finding card (§8b)
```

> You may create a new tag if it follows the structure as appropriate, based on any of the resources.

---

## 6. Cross-Referencing Rules

### 6.0 Resource-statement citation format (REQUIRED)
Every prose **statement** placed in a resource field (Michigan Manuel col 8, Grabbs and Smith col 9, Janis Essentials col 10) ends with a bracketed chapter citation, matching the book that field belongs to:

```
Concise statement. [Grabb Ch. 62]
Concise statement. [Janis Ch. 51]
Concise statement. [Michigan Ch. 36]
```

- The book name is fixed by the column (Grabb field → `[Grabb Ch. NN]`, Janis field → `[Janis Ch. NN]`, Michigan field → `[Michigan Ch. NN]`).
- The chapter number is the note's chapter **for that book** — read it from the note's tags (§5). Use the plain chapter number (e.g., `62`, not `(62)`).
- Put the token at the very end of the field, on its own line (`<br>[Grabb Ch. 62]`) after any caption/figure text.
- **Do NOT append a citation to a field that is only an image, only a table, or only an author-citation list** — those are not statements. Captions may carry it (the caption is the statement of what the figure shows).
- One token per field; never duplicate if one is already present.
- The token lives **only** in resource fields. Book names never appear in the Text field and never as prose in Extra ("Grabb reports", "per Janis", "Michigan recommends" — §10).

This requirement applies to **all** prose statements in the resource fields, not just figure captions — including the Michigan Manuel field. Strip any redundant inline source prefix (`Michigan Ch 36:`, `Grabb and Smith 9th, Ch 62:`, `Janis Ch 51:`) and replace it with the trailing bracket token, so statements read `Concise statement. [Book Ch. NN]` rather than the older `Book Ch NN: statement` prefix style.

### What goes in a resource field
The **one to three sentences** the cloze tests, quoted or lightly trimmed, plus any figure or table that illustrates it. Not the surrounding paragraph, not a summary of the section, not every sentence in the book that mentions the topic. The resource field is the evidence for the card, not a second card.

Every card must also be considered against both Janis Essentials and Michigan Manuel:

### Michigan Manual (col 8)
- Search the Michigan Manual for the same fact. If it states it: paste the relevant sentence(s) (and/or key image) in col 8 and add the Michigan.Manuel chapter tag. If not: leave col 8 blank.

### Janis Essentials (col 10)
- Search Janis for the corresponding chapter. If it states the same fact: paste the sentence(s), classification table, or figure in col 10 and add the Janis chapter tag. If not: leave col 10 blank.

### Grabbs and Smith (col 9)
- Always populate for new Grabb and Smith chapter cards: include the verbatim key sentence(s) or figure reference that the cloze tests.
- For figures, crop the figure and embed it as an `<img>` with the caption on the line above it — see §7: `Figure X.X. [Caption].<br><img src="GrabbSmith9_chNN_figX.X.png" style="width: 450px;">`

### 6.1 Tables — mandatory, recreated in Anki (user decision 2026-10-06)
The table mandate mirrors the figure mandate (§7.0, §7.5). Tables are evidence and are held to §0: a table on a card is the book's table, never a summary composed for the card.

**Rule 1 — every table is accounted for.** Every numbered table of every textbook chapter in a run's scope ends the run in one of two states: **on a card**, or **omitted with a reason**. None is left open. The scope is the same set of chapters as the figure scope (§7.5), written into the plan as `TBLSCOPE`. Netter has no tables.

**Rule 2 — a table goes on every card relevant to its topic.** A table is not reserved for the one card that tests a row. Place it on every card whose subject it bears on: the Fernandez classification table on each card that tests a Fernandez type, and on the cards for the mechanism, the stability and the treatment of the fracture types it classifies. Relevance is judged by subject, as for figures (§7.0 rule 3). A table of a different subsection is not relevant merely because it is in the same chapter. If a board-relevant table has no card to sit on, that is a gap in the cards: write the card (it must still pass §11.10), then place the table.

**Rule 3 — recreate the table, do not photograph or paraphrase it.** Render it as inline HTML in that book's source field:
```
<b>Table 88.2. Fernandez classification.</b><br><table border="1" cellpadding="3" style="border-collapse:collapse;"><tr><th>…</th><th>…</th></tr><tr><td>…</td><td>…</td></tr></table>
```
- A compact single-line table, the bold caption on the line above it, the table on its own line (§11.9).
- **Every row, every column, every cell, in the book's order and the book's words.** Nothing is added, dropped, merged, rounded, reordered or reworded. Numbers, ranges and units are copied exactly (§0.1). A footnote under the table is kept as a line under the table.
- **Type it from the page, not from the text cache.** The cache scrambles columns. Render the page (`pdftoppm -r 110 -f <page> -l <page>`), stage it and read the table from the image. `tblidx.py list <book> <ch>` gives the PDF page of every table.
- **Check it before it goes on a card:** compare the finished HTML with the page image cell by cell, including the header row and the last row. A cell that cannot be read with certainty is not guessed: add `[VERIFY: Table X row N]` in Extra and tag `!!PSU::Needs.Review::<Topic>`.
- An unnumbered table or box in the source is captioned `Table (unnumbered). <Its heading in the book>.`
- **The one exception: a table made of drawings** (a classification with a sketch per row) is cropped as an image at 300 dpi, stacking the two page halves when it crosses a page break, and named `tblidx.py name <id>` (`GrabbSmith9_ch088_tbl88.1.png`). It is placed like a figure, under the same `Table X. Title.` caption.
- A table already in the collection is reused by copying its HTML from the existing note, after the same cell-by-cell check. An error found in it is corrected on every note that carries it and logged (§U.4).

**Rule 4 — where it goes.** The column of its source book, exactly as for figures (§7 Placement): Michigan → col 8, Grabb → col 9, Janis → col 10, any other book → col 12 with the book named before the label: `<b>Green's Table 15.1. …</b>`, `<b>Neligan V6 Table 8.2. …</b>`, `<b>Operative Techniques Table 1. …</b>`, `<b>Review of PRS Table 4.3. …</b>`. The build recognises a table by this caption and column, so the form is not optional. When a table comes from a book the card did not cite, add that book's cross-tag (§5).

**Rule 5 — order.** Within a column, tables and figures are ranked together, most relevant to the tested fact first (§7.0 rule 4). On a card that tests a row of a table, that table comes directly after the source sentence. A table never counts as the card's figure (§7.0 rule 1).

**Rule 6 — omitting.** A table may be omitted only when it has **no board-relevant content**. Typical cases: CPT or ICD code lists, product and manufacturer lists, equipment and set-up lists, a list of contributors or historical milestones, the authors' own case series. Not grounds for omission: the table is long, it is tedious to type, or another book has a similar one. List each omitted table in the plan's `TBLSKIP` with a reason that says what the table lists: `"greens8:15:tbl15.1": "list of historical contributors to distal radius treatment, no classification or threshold"`. The build writes omissions to `_ClaudeProject/figures/table_ledger.json` and to the chapter change log, so the user can overrule any of them.

**The index.** `scripts/tblidx.py build` reads the text cache and writes `_ClaudeProject/figures/table_index.json`: about 1,180 tables (Grabb 9e 190, Janis 177, Green's 154, Neligan 380 across six volumes, Review of PRS 64, Michigan 63, Flaps 53, Operative Techniques 52, Dallas 34, PRS Essentials 10). A table id is `<slug>:<chapter key>:tbl<number>` — `grabb9:88:tbl88.2`, `janis3:75:tbl75.1`. The index is built from caption lines and can miss a table whose caption the text extraction broke: a table met while reading the chapter is placed all the same.

| Command | Use |
|---|---|
| `tblidx.py list <book> <ch>` | every table of a chapter: `U` on a card, `O` omitted, `-` open, with its PDF page |
| `tblidx.py find '<regex>' [--book a,b] [--open]` | search table titles across all books |
| `tblidx.py cov <book> <ch> [<book> <ch> …]` | coverage of a scope; lists what is still open |
| `tblidx.py name <id>` | file name for a table that has to be cropped as an image |
| `tblidx.py stats` | totals per book |

A table already on a note under a caption the index cannot read is recorded in the plan as `TBLUSED = {"<table id>": "<guid of a note that carries it>"}`. The build refuses while any table in the scope is open.

A table taken from a web page (an Orthobullets classification table) is recreated the same way in col 12, with the superscript source line of §6A.2 directly beneath it.

### 6A. Attribution — every rule in one place
What is on a card must be traceable to where it came from, and the stem must read like the user's own card. Each kind of source has exactly one form.

#### 6A.1 Summary
| What is being attributed | Where | Form |
|---|---|---|
| The cloze stem (Text) | nowhere | No book, author, study, site or question bank in the stem (§10.1, gate A1). The one exception is a §8b landmark finding card, where the author is plain text. |
| Extra | nowhere | No "Grabb reports", "per Janis". A disagreement between books is one line: `[GRABB: 60%; JANIS: 55%]`. An in-service value that differs: `IN-SERVICE: <value>`. |
| A source sentence in the Michigan, Grabb or Janis column | end of the field, on its own line | `[Michigan Ch. 36]`, `[Grabb Ch. 62]`, `[Janis Ch. 51]` (§6.0). One token per field. |
| A source sentence from any other book | col 12, end of the statement | `[Green's Ch. 15]`, `[Neligan V6 Ch. 8]`, `[Review of PRS Ch. 4]`, and so on. |
| An in-service rationale or Hoppe pearl | col 12, end of the sentence | ` [ASPS in-service rationale]`, ` [Hoppe in-service review]` |
| A landmark paper | col 12 | `Landmark: <full citation>. <a href="https://doi.org/…">doi</a> (PMID …)`, verified on PubMed (§8b). |
| A textbook figure | caption above the image, in that book's column | `Figure 88.3. <Book's caption>.` Other books in col 12 name the book first: `Green's Figure 15.2. …`. No token is needed on a field that holds only the figure. |
| A textbook table | caption above the table, in that book's column | `<b>Table 88.2. <Book's title>.</b>` with the same book-first rule for col 12 (§6.1 rule 4). |
| A web or journal figure, or a web table | caption above, source in superscript directly beneath | §6A.2 |
| A generated diagram | caption above | `Diagram (generated from Grabb Ch. 88). <Caption>.` and the tag `!!PSU::Generated.Figure::<Topic>` (§7). |
| Tags | col 15 | A cross-tag only for a book whose text, figure or table is actually on the note (§5). |

Nothing is attributed from memory. A chapter number, citation, DOI, PMID or URL is written only when it was read this session from the book, PubMed or the page itself. An attribution that cannot be confirmed is left off and the note is tagged `!!PSU::Needs.Review::<Topic>` with a `[VERIFY: …]` line (§0).

#### 6A.2 Web and journal figures: the source goes in superscript beneath the figure
```
Figure 2. <The source's own caption, shortened>.<br><img src="Web_Medoff2005_radiographic_parameters.png" style="width: 450px;"><br><sup>Medoff, Hand Clin 2005. <a href="https://doi.org/…">doi.org</a></sup>
```
```
Figure. <Caption>.<br><img src="Web_Orthobullets_frykman.png" style="width: 450px;"><br><sup>Orthobullets, Distal Radius Fractures. <a href="https://www.orthobullets.com/…">orthobullets.com</a></sup>
```
- **Three lines, in this order:** the caption, the image, the superscript source line. Nothing sits between the image and its source line.
- **The source line is a citation followed by the linked site.** A journal figure: `First author, Journal abbreviation Year.` A web page: `Site name, page title.` Then the link.
- **The link text is the bare domain of the page the link opens** (`orthobullets.com`, `radiopaedia.org`, `pubmed.ncbi.nlm.nih.gov`, `ncbi.nlm.nih.gov`, `doi.org`). **The link target is the exact page or DOI** the figure was taken from, never a home page, a search-results URL or an image-host URL.
- **The caption above carries no citation and no link.** It says what the figure shows.
- One source line per figure. Two web figures on a card are two caption, image and source-line groups.
- The citation and the URL are copied from the page or from PubMed in the session in which the page was opened (§7, tier 2 step 2). A site that was not opened is not cited.
- Textbook figures and generated diagrams do not get a superscript line: the caption and the column attribute them.
- The build refuses a new `Web_` image that is not followed by `<br><sup>… <a href="http…">site</a></sup>`.
- Web figures placed before v14 carry the citation and link in the caption. They are converted when their chapter is rerun, not before.

### Netter Anatomy (col 11)
- For anatomically-focused cards: reference the relevant Netter plate number and title. Example: `Netter Plate 157 — Arteries of the Upper Limb`.

### Priority when books disagree
Grabb & Smith is primary; the stem states Grabb's value. Record the disagreement in Extra in exactly this form, on its own line, with no advice appended:
```
[GRABB: 60%; JANIS: 55%]
```
Not `[GRABB: 60%; JANIS: 55% — use Grabb for boards]`, not "Grabb and Janis phrase this differently", not a sentence. The stem never says "per Grabb".

### Other books (col 12)
Green's, Operative Techniques, Review of PRS, PRS Essentials, Neligan and landmark citations go in **Additional Resources** (col 12) with the same `[Book Ch. NN]` token, and the book's cross-tag where one exists. A fact found only there still gets its one card (§C).

---

## 7. Image Handling (crop the figure → PNG at 1200 DPI → embed)

### 7.0 Every card carries a figure (mandatory — user decision 2026-10-06)
**Rule 1 — every card.** Every new card carries at least one image in a resource column. Tables are placed under their own mandate (§6.1) and never count as the figure. On a rerun the same holds for every existing note of the chapter.

**Rule 2 — where the figure comes from, in this order.** Stop at the first tier that yields a suitable figure.

| Tier | Source | Goes in | Conditions |
|---|---|---|---|
| 1 | A textbook figure — any book in `Texts/`, found with `figidx.py find` | that book's column (§ Placement) | reuse the existing file when the figure is already in the collection |
| 2 | A published figure found online or in `Articles/` | Col 12 | the rules under "Web and journal figures" below; source in superscript beneath the figure (§6A.2) |
| 3 | A diagram generated for the card | Col 12 | the rules under "Generated diagrams" below |
| — | none of the three | — | tag `!!PSU::Needs.Figure::<Topic>` and write a `NOTES` line saying what was searched |

**Rule 3 — a textbook figure goes on every card relevant to its chapter or topic.** A figure is not reserved for the one card that tests it. Place it on every card whose subject it bears on: the Gilula-lines radiograph on the three Gilula cards and on the perilunate, scapholunate and carpal-instability cards of the same chapter. Relevance is judged by subject. A figure of a different subsection is not relevant merely because it is in the same chapter: the Frykman drawing does not go on a Galeazzi card.

**Rule 4 — order by relevance.** When a card carries several figures, each resource column lists them most relevant first:
1. the figure in which the tested fact is visible
2. figures of the same structure, classification or procedure
3. figures of the wider topic

A card whose tested fact is visible in some textbook figure must carry that figure first. A card in one of the categories below must not settle for a topic-level figure: if no textbook shows the fact itself, go to tier 2 for one that does, and keep the topic-level figure after it.

| Category that needs a figure showing the fact itself | Examples |
|---|---|
| Named anatomy or spatial relationship | walls, compartments, zones, arcs, rows, ligament groups, courses of nerves and vessels, fascial layers |
| Flap territory, pedicle, angiosome | perforator rows, Huger zones, Mathes-Nahai type |
| Classification with ≥ 3 grades | Herbert, Regnault, Mayfield, Weiss-Hastings, VHWG, Baker |
| Radiographic sign or measurement line | Gilula lines, Terry Thomas sign, spilled teacup, scapholunate angle, cortical ring |
| Incision or approach geometry | Brunner, midaxial, Wise pattern, CV flap markings, dual-plane levels |
| Staged algorithm or maneuver | Tavernier, Jahss, components separation sequence |

**Rule 5 — accuracy comes first (§0).** A figure is placed only after it has been looked at (contact sheet or the file itself) and its caption read. A figure that contradicts the card's source sentence is not placed: record the discrepancy in `NOTES` and, when it would change an exam answer, tag `Needs.Review`. The caption on the card is the book's or the paper's caption, shortened if needed, never an invented description. Never add the same image twice to one card. When a figure comes from a book the card did not cite, add that book's cross-tag (§5).

**Rule 6 — the answer stays hidden.** Figures sit in resource columns and Extra, which show on the back. Never put a figure in the Text field (§7.3).

### 7.1 Step 1 — Extract the source page(s)
Extract the page(s) containing the figure from the source volume into `Cards/figure_pdfs/`, one PDF per figure:
```bash
# Grabb vol II → page with Fig 62.2 (book page 1182)
qpdf "Texts/Grabb Smith 9th II.pdf" --pages . 1182 -- "Cards/figure_pdfs/GrabbSmith9_ch62_fig62.2_p1182.pdf"
# alternative:
pdfseparate -f 1182 -l 1182 "Texts/Grabb Smith 9th II.pdf" "Cards/figure_pdfs/GrabbSmith9_ch62_fig62.2_p1182.pdf"
```
- Two-page spread → extract the range: `--pages . 1182-1183 --`.
- Verify the caption is actually on that page first: `pdftotext -f 1182 -l 1182 "Texts/Grabb Smith 9th II.pdf" - | grep -i "62.2"`. Use the PDF's internal page index, which may differ from the printed page number.
- Sources: `Texts/Grabb Smith 9th I/II/III.pdf`, `Texts/Janis Essentials I/II.pdf`, Michigan Manual PDF.

### 7.1a Faster path for Grabb 9e and Neligan: extract the embedded image
The Grabb 9e PDF stores each figure as one embedded image, so no cropping is needed: `python3 scripts/upd.py figs grabb <page>` lists the images and captions on a page and `upd.py fig grabb <page> <n> GrabbSmith9_ch<NN>_fig<X.X>` saves image `n` at native resolution (a comma list stacks multi-panel figures). For vector or mixed pages (Janis, Michigan) use `upd.py crop <book> <page> x0 y0 x1 y1 <name>` in points. **Verify every figure by eye** before it goes on a card: `upd.py sheet <name>…` builds one contact sheet of the batch — stage it and look at it. A crop with body-text bleed or a missing panel is re-cut, not shipped. Neligan, Green's, Flaps, Operative Techniques, Review of PRS, Dallas, Ellis and Primus figures are extracted the same way: try `upd.py figs <book> <page>` for an embedded image first and fall back to `upd.py crop`. A Netter plate is the whole page: `upd.py crop netter <page> 0 0 <width> <height> Netter_plate<N> 300`. The PDF page of every figure is in the figure index (`figidx.py list <book> <ch>`).

### 7.2 Step 2 — Crop the figure and convert to PNG at 1200 DPI
- **Bottom boundary of the crop = the line of the figure caption.** Crop the figure region that sits above the caption; exclude the caption line itself and any surrounding body text (the caption is written on the card as text in Step 3).
- Locate the caption's y-position with `pdftotext -bbox` (the uppercase `FIGURE`/`TABLE` token), and find the figure's top/left/right by the whitespace gap that separates it from the body text.
- Render the cropped region to **PNG at 1200 DPI**, e.g. `pdftoppm -png -r 1200 -x <X> -y <Y> -W <W> -H <H> -singlefile page.pdf out` (X/Y/W/H in device pixels = points × 1200/72), then resize on the card via the `<img>` width — do not downsample the file. If the figure is an embedded raster smaller than that, extract it at native resolution instead of upsampling.
- **Verify each crop visually** before embedding (labels intact, no body-text bleed, caption excluded).

### 7.3 Step 3 — Place on the card (each image on its own line after its caption)
Write the caption, then the image on the **next line**, in the column matching the figure's source book:
```
Figure 62.2. Grades of breast ptosis based on NAC position relative to the IMF.<br><img src="GrabbSmith9_ch62_fig62.2.png" style="width: 450px;">
```
- The `<br>` before `<img>` forces the image onto its own line, directly under the caption. **Every figure, table, or embedded image sits on its own line after its caption** — never inline with the caption text, and never two images sharing a line.
- If a card carries multiple figures/tables, each gets its own caption followed by its own line with the image/table.
- **The image never goes in the Text field.** If the image is the question, the stem describes what is being asked and the image sits at the top of Extra (col 5) with its caption; the source-book column carries it too. Do not write "Image-anchored card" or any note about the image in Extra.

### Figure caption format (REQUIRED)
- Form: **`Figure X. Caption.`** — period after the figure number AND at the end of the caption. Example: `Figure 62.2. Grades of breast ptosis based on NAC position relative to the IMF.`
- Janis/Michigan figures keep their native numbering (e.g., `Figure 51.2.`, `Figure 36-1.`).
- Do NOT use the old `Fig X.X — caption` dash style. (Full caption rules in §11.9.)

### Naming conventions
- **Saved source PDF page:** `<Source>_ch<NN>_fig<X.X>_p<page>.pdf` in `Cards/figure_pdfs/`.
- **Cropped PNG (embedded):** `<Source>_ch<NN>_fig<X.X>.png`. `figidx.py name <figure id>` prints the name to use, and the coverage check recognises a figure as used only by that name (or by a `FIGUSED` entry, §7.5). Sources: `GrabbSmith9_`, `Janis_`, `Michigan_`, `Greens_`, `Flaps_`, `Neligan_V<n>_`, `OpTech_`, `ReviewPRS_`, `PRSEssentials_`, `Primus_`, `Dallas_`, `Ellis_`, and `Netter_plate<N>.png`. Names already in the collection (`GrabbSmith9_ch88_fig88.1.png`, `Michigan_ch04_fig4-1.png`, `Neligan_V1ch26_fig26.1.png`) are recognised as they are: reuse them, do not re-extract.
- **Table cropped as an image (drawings only, §6.1 rule 3):** `<Source>_ch<NNN>_tbl<X.X>.png`, from `tblidx.py name <id>`.
- **Web figure:** `Web_<FirstAuthor><Year>_<slug>.png` (or `Web_<Site>_<slug>.png`). **Generated diagram:** `Gen_ch<NNN>_<slug>.png`.
- **Where the PNG goes:** stage it in `Cards/media/` while drafting, then copy it into the profile's media folder at write time — `Anki2/joshkikm/collection.media/` (the `--media` flag of `anki_tools.py import` does this). Anki resolves `<img src="…">` by **filename only**, with no path, so the file must sit flat in `collection.media`.
- **Filenames must be unique across the whole collection** (~104,000 files already there). The `<Source>_ch<NN>_fig<X.X>.png` convention guarantees that; never use a bare name like `fig1.png` or `109.1.png`. Before copying, check for a collision — if the name exists with different content, suffix `_v2`.

### 7.4 Step 4 — Manifest (worklist / provenance)
Append one row per figure to `Cards/figure_pdfs/figure_manifest.csv` (create with this header if missing):
```
card_guid,source_book,chapter,figure_no,caption,source_pdf,page,extracted_pdf,target_png
```

### Web and journal figures (tier 2)
Use this tier when no textbook figure is suitable for a card. It is a search for a real published figure, not for an image that looks right.

1. **Where to look, in order:** the user's own library in `Articles/` (search the PDFs for the topic); the landmark paper for the fact (§8b); a peer-reviewed article, open access where possible (PubMed Central, the journal's own site); then an established clinical reference (Orthobullets, Radiopaedia, a society guideline). Not acceptable: blogs, commercial or practice sites, stock images, image-search results with no identifiable source, and any image produced by an AI image generator.
2. **Verify before use.** Open the source, read the figure legend and the sentence that cites it, and look at the image. Confirm the paper exists on PubMed when it is a journal article. The figure must agree with the source sentence already on the card. If it does not, do not use it and say so in `NOTES`.
3. **Embed it.** Save the image as `Web_<FirstAuthor><Year>_<slug>.png` in `Cards/media_updates/` and place it in Col 12 in the §6A.2 form — caption, image, then the source in superscript directly beneath the image: `Figure <n>. <the paper's caption, shortened>.<br><img src="Web_….png" style="width: 450px;"><br><sup><First author>, <Journal> <Year>. <a href="<DOI or PubMed or page URL>"><site domain></a></sup>`. The build refuses a `Web_` image that is not followed by its superscript source line.
4. **If the file cannot be fetched in this session.** The device shell and the workspace both sit behind a network allowlist, and a refused download is not retried by another route. Put the caption and the superscript source line in Col 12 without an image, tag the note `!!PSU::Needs.Figure::<Topic>`, and list it in the report under "web figure identified, not embedded" with its URL so the user can add it by hand. Then try tier 3 if a diagram can carry the fact.
5. These figures are for the user's private study deck. Do not place them in anything that is shared or published.

### Generated diagrams (tier 3)
Use this tier only when tiers 1 and 2 have both failed for a card. A generated diagram is a redrawing of the source text, never a new source of fact.

- **Allowed:** flowcharts and algorithms, timelines, labelled box or zone schematics, comparison grids, charts of numbers that are on the card.
- **Not allowed:** freehand anatomy, anything imitating a radiograph or clinical photograph, anything drawn from memory, and any AI image generator. If the fact needs real anatomy to be shown, the card is tagged `Needs.Figure` instead.
- **Every label, number and arrow comes from a source sentence in the card's resource fields.** Nothing is added, rounded or inferred. If two books disagree, the diagram shows the value of the book it cites and the caption names that book.
- **Build and check:** draw it in code (SVG, matplotlib or PIL), render to PNG, look at the result, and compare each label against the source sentence before placing it.
- **Label it:** file `Gen_ch<NNN>_<slug>.png`; Col 12; caption `Diagram (generated from <Book Ch. N>). <Caption>.`; the note is tagged `!!PSU::Generated.Figure::<Topic>` so the user can find and review every one. The build refuses a `Gen_` image on a note without the tag. The report lists each generated diagram with its GUID.

### Placement
| Figure source | Column |
|---|---|
| Grabb and Smith figure | Col 9 (Grabbs and Smith) |
| Janis Essentials figure | Col 10 (Janis Essentials) |
| Michigan Manual figure | Col 8 (Michigan Manuel) |
| Netter plate | Col 11 (Netter Anatomy) |
| Any other textbook (Neligan, Green's, Flaps, Operative Techniques, Review of PRS, PRS Essentials, Dallas, Ellis, Primus) | Col 12 (Additional Resources), caption prefixed with the book: `Green's Figure 13.15. …` |
| Web or journal figure | Col 12 (Additional Resources), source in superscript beneath it (§6A.2) |
| Textbook table | the same column as a figure from that book (§6.1 rule 4) |
| Generated diagram | Col 12 (Additional Resources) |
| Image is the question | Col 5 (Extra), plus the source column — never col 4 |

### Display sizing (resize the embedded PNG on the card)
Always include `style="width: Npx;"` — never a bare `<img src="...">`. The PNG stays 1200 DPI; the width only sets on-screen render size.
- Figures / clinical photos / radiographs: `style="width: 450px;"`
- Small diagrams: `style="width: 300px;"`
- Anatomy plates / detailed schematics: `style="width: 500px;"`

### 7.5 All textbook figures are accounted for (mandatory — user decision 2026-10-06)
Every numbered figure of every textbook chapter in a run's scope ends the run in one of two states: **on a card**, or **omitted with a reason**. None is left open.

**The index.** `scripts/figidx.py build` reads the text cache and writes `_ClaudeProject/figures/figure_index.json`: one entry per figure with its id, PDF page and the first line of its caption. It holds about 14,700 figures: Grabb 9e 1,042, Janis 815, Michigan 171, Green's 2,170, Neligan 4,879 across six volumes, Flaps 849, Operative Techniques 3,006, Netter 551 plates, Dallas 606, Review of PRS 317, Primus 119, PRS Essentials 111, Ellis 111. A figure id is `<slug>:<chapter key>:<number>` — `grabb9:88:88.14`, `optech3:P6-23:T2` (a TECH FIG), `netter7:425:plate`. Rebuild the index only when a textbook PDF changes.

| Command | Use |
|---|---|
| `figidx.py list <book> <ch>` | every figure of a chapter: `U` on a card, `O` omitted, `-` open |
| `figidx.py find '<regex>' [--book a,b] [--open]` | search captions across all books — the lookup for "which figure fits this card" |
| `figidx.py cov <book> <ch> [<book> <ch> …]` | coverage of a scope; lists what is still open |
| `figidx.py name <id>` | the media file name to save the figure under |
| `figidx.py stats` | totals per book |

**Scope of a run.** The Grabb chapter, plus every chapter of every other book that covers the same topic: Janis and Michigan from the §12 crosswalk, and the Neligan, Green's, Flaps, Operative Techniques, Review of PRS, PRS Essentials, Dallas, Ellis and Primus chapters found with `texts.py toc <book> <regex>`, plus the Netter plates of the region. A chapter of another book belongs to one Grabb chapter's scope only — the one it matches best — so its figures are not processed twice. Write the scope into the plan as `FIGSCOPE` (§U.3). The build refuses while any figure in the scope is open.

**Placing.** A placed figure follows §7.0 rules 3 to 5: on every card relevant to its chapter or topic, most relevant first. If a board-relevant figure has no card to sit on, that is a gap in the cards: write the card (it must still pass §11.10, including the trivia test), then place the figure. Several books' figures of the same structure all go on the cards for that structure, each in its own book's column.

**Omitting.** A figure may be omitted only when it has **no board-relevant content**. Typical cases: a portrait or historical photograph; a preoperative and postoperative case series that shows a result and no finding, sign, marking or step; an instrument, product or operating-room set-up photograph; a decorative chapter opener. Not grounds for omission: the figure is hard to crop, the card set already has "enough" figures, or another book shows the same thing. Decide from the caption when the caption settles it. When it does not, look at the figure. List each omitted figure in the plan's `FIGSKIP` with a reason that says what the figure shows: `"grabb9:88:88.9": "case radiographs of bridge plating, no measurement or sign"`. The build writes omissions to `_ClaudeProject/figures/figure_ledger.json` and to the chapter change log, so a later run does not reconsider them and the user can overrule any of them.

**A figure already in the collection under an old name** (a pasted screenshot such as `paste-….png`) cannot be matched to the index by name. Do not ship a second copy: record it in the plan as `FIGUSED = {"<figure id>": "<existing file name>"}` after confirming by caption that it is that figure.

**Cost.** A chapter with the full scope averages well over 100 figures, and hand and craniofacial chapters several hundred (Green's and Operative Techniques). Expect the scope listing and omissions to be cheap and each placed figure to cost an extraction, a look and a placement. A large chapter will span more than one session: build the plan in passes (Grabb, Janis and Michigan figures first, then one further book per pass), with `FIGSCOPE` growing each pass, so every pass ends in a finished build.

---

## 8. GUID Generation

```python
import secrets, base64
guid = base64.b64encode(secrets.token_bytes(8)).decode('ascii')[:10]
```

Or any 10-char random string. GUIDs must be globally unique — the writer checks yours against every GUID in the live collection, and `anki_tools.py` mints one automatically when col 1 is left blank.

> **Updating an existing note:** use that note's real GUID from the collection (`anki_tools.py dump --tag …` gives GUID + all 11 fields), carry its full existing field content plus your edits, and keep col 14 (`ankihub_id`) verbatim. A GUID match UPDATES in place; a new GUID creates a duplicate note.

> **Re-running a completed chapter:** reuse the GUIDs from the saved `Cards/ch<NNN>_…txt` (or from a fresh `dump`). Mint new GUIDs only for genuinely new cards.

> **Telling hand-written notes from generated ones:** the user's own notes carry Anki-native GUIDs that contain symbols (`yo=M+0*V)J`, `Qs8^2~U1,y`); generated notes carry base64-only GUIDs (`A–Z a–z 0–9 + /`). About 3% of hand-written GUIDs happen to be base64-only, so a GUID alone is not proof — a hand-written note also has no `[Book Ch. NN]` token in any resource field. When in doubt, treat the note as hand-written and leave it alone.

---

## 8b. Landmark Papers

Where a chapter rests on field-defining studies, capture them two ways:

1. **Landmark finding cards** — a small set (no fixed quota; the audit kept 1–4 per chapter) of cloze cards that test **what the paper found**. The author is named in the stem as plain text; the year is plain text; the cloze is the finding, number, or eponym:
   ```
   The SWIFFT trial (Dias, 2020) found {{c1::cast immobilization}} effective for scaphoid waist fractures displaced {{c2::2 mm or less}}.
   Arthroscopic washout of the septic wrist gave {{c1::fewer operations and shorter stay}} than open treatment (Sammer and Shin).
   The {{c1::double-opposing tab}} flap of Kroll and Hamilton (1989) needs no skin graft or areolar incision.
   ```
   - **Never** a card whose only content is *who* described or *when* something was published (`{{c1::Herbert}} and Fisher introduced the headless compression screw (1984)`, `{{c1::Sammer and Chung}} (2009) authored the two-part review`). The audit suspended 103 such cards. If the finding is already carded elsewhere, the paper is a name in that card's stem or Extra, not a second card.
   - **Never** cloze the year. Series sizes, journal names and "first described" priority are not tested facts.
   - The source sentence that mentions the study goes in the resource field with its `[Book Ch. NN]` token; a landmark card with no source sentence in any field fails §0.1.
   - Tag with the normal chapter tags **plus** `!!PSU::Landmark.Studies::<Topic>` (e.g., `!!PSU::Landmark.Studies::Breast`). A card that merely quotes a number the chapter attributes to a study is not a landmark card — do not tag it.
   - Put the full citation in col 12 (Additional Resources), prefixed `Landmark:` and ending with a DOI/PMID link: `<a href="https://doi.org/…">doi</a> (PMID …)`.
2. **Tidbits on existing cards** — weave the relevant paper's key statistic into the matching concept card (Extra col 5 as a fragment, `Tosti: topical steroids beat oral antifungals`; Additional Resources col 12 for the citation).

Verify citations against PubMed (search/lookup) to confirm PMID, DOI, volume, and pages. Cite PubMed and include DOI links when papers are sourced from it.

---

## 8c. In-Service / Board-Recall Tips → Their Own Card

A board-exam or in-service pearl **never lives only as a line in another card's Extra.** When a note's Extra (or any field) contains an in-service/board-recall tip — e.g. `[Board Q: …]`, `[In-service favorite]`, `[Board recall] …`, `High-yield board point …` — handle it as follows:

1. **If the tip is a discrete, testable fact** (a comparison, number, or rule), create a **standalone cloze card** for it and **remove the tip line from the original Extra.** Example:
   - Extra had: `[Board Q: submuscular has LOWER capsular contracture than subglandular.]`
   - New card: `Submuscular breast implant placement has {{c1::lower}} capsular contracture rates than {{c2::subglandular}} placement.`
2. **If the tip only flags the existing card** (e.g. `[In-service favorite]`, or a pointer to a table) with no new fact, do **not** duplicate the card — instead delete the flag text and tag the card (below).
3. **Every board tip, whether split or flagged, gets a filterable tag:**
   ```
   !!PSU::Board.Recall::<Topic>        e.g. ::Breast, ::Hand
   ```
   New split cards carry the source card's normal chapter + cross-ref tags **plus** the `Board.Recall` tag, and cite the source in col 9 (`[Grabb Ch. NN]`).
4. **The tag is the only trace.** Nothing on the card says "board point", "Grabb Q2", "in-service favorite", "exam trap" or "high-yield" — not in the stem, not in Extra. The rationale text from the question bank is compressed to §11.7 fragments like any other Extra content; a rationale that only restates the stem is dropped.

This keeps high-yield points independently testable and lets you filter a "board recall" study session.

---

## 10. House Voice — the Reference Standard

_The user's ~1,300 hand-written notes (Anki-native GUIDs, §8) are the target. Everything below was measured on them and checked against 2,120 generated notes in the September 2026 audit; the before/after pairs are real edits from that pass. Match this, not a textbook's register._

### 10.1 What a hand-written card sounds like
- **A plain declarative sentence that states the fact as its own.** No source, no author, no study is named in the stem unless the card is a landmark finding card (§8b). The book is evidence in the resource field, not a character in the sentence.
- **The stem is the fact, not the fact plus its qualifier.** Conditions, mechanisms, exceptions and "why" go to Extra as fragments (§11.7) or become their own card. Hand-written stems rarely have a second clause; when they do it is a "whereas" contrast or a short "because".
- **No punctuation heavier than a comma.** Hand-written stems contain no semicolons, no em dashes, no slashes as "or", no parenthetical asides, and abbreviations are used bare or spelled out, never both.
- **No hedging the source did not hedge.** "may", "can", "is described as", "is considered", "studies show", "randomized data show", "there is evidence that" are dropped unless the source itself hedges the claim.
- **No emphasis.** No capitals for stress (`NOT`, `LOWER`), no bold in the stem, no "Key pitfall:", "Board point:", "Important:" prefixes.
- **Numbers as the book prints them, ranges in words:** `3 to 5 weeks`, `4 to 6 weeks`, `20-40%`, `2 mm`, `70%`. No en dashes, no `≥`/`≤`/`~`/`>`/`<` symbols (write "at least", "over", "under", "about").

### 10.2 Before / after (real edits from the audit)
| Rule | Generated | Rewritten to the house voice |
|---|---|---|
| A1 no attribution | Janis reports basal cell carcinoma metastasis is rare, with less than {{c1::0.1%}} incidence overall. | Basal cell carcinoma metastasis is rare, with an incidence under {{c1::0.1%}}. |
| A1 no attribution | Michigan directs that if silicone sheeting is unsuccessful for a hypertrophic scar, {{c1::corticosteroid injection}} may be used next. | If silicone sheeting fails for a hypertrophic scar, {{c1::corticosteroid injection}} is next. |
| A1 / E1 | Michigan reports previous melanoma confers a {{c1::3% to 5%}} chance of developing a second melanoma. | A previous melanoma confers a {{c1::3-5%}} chance of a second melanoma. |
| A3 no hedge | Randomized data show silicone products improve scar {{c1::pigmentation}}, {{c1::height}}, and {{c1::pliability}}, with similar results for gel or sheets. | Silicone improves scar {{c1::pigmentation}}, {{c1::height}}, and {{c1::pliability}}, with similar results for gel or sheets. |
| A3 no hedge | Compression combined with silicone gel sheeting is described as most effective for {{c1::early}} hypertrophic scars. | Compression plus silicone gel sheeting is most effective for {{c1::early}} hypertrophic scars. |
| A4 no semicolon | {{c1::DISI}} is the most common dissociative carpal instability pattern; {{c2::VISI}} is the second most common. | {{c1::DISI}} is the most common dissociative carpal instability pattern, and {{c2::VISI}} the second. |
| A4 parenthetical → Extra | Lunate fractures carry an increased risk of progression to {{c1::Kienbock disease}} (avascular necrosis of the lunate). | Lunate fractures carry an increased risk of progression to {{c1::Kienbock disease}}. — Extra: `avascular necrosis of the lunate` |
| A4 abbreviation in cloze | The {{c1::flexor carpi ulnaris (FCU)}} tendon is the surface landmark for an ulnar nerve block at the wrist. | The {{c1::flexor carpi ulnaris}} tendon is the surface landmark for an ulnar nerve block at the wrist. |
| A5 no emphasis | Thumb {{c1::adduction}} is NOT part of Bennett fracture reduction because it would displace the large fragment and create an intra-articular gap. | Thumb {{c1::adduction}} is not part of Bennett reduction because it would displace the large fragment and open an intra-articular gap. |
| B1 160 chars | Plate and screw fixation allows earlier active motion but has been associated with high rates of complications including {{c1::tendon adhesions}} and loss of range of motion requiring reoperation. | Plate and screw fixation allows earlier active motion but often causes {{c1::tendon adhesions}} and loss of motion requiring reoperation. |
| B1 split the qualifier | The most commonly used definition of scaphoid nonunion is {{c1::24 weeks}} (literature range 12-52 weeks). | The most commonly used definition of scaphoid nonunion is no union at {{c1::24 weeks}}. — Extra: `literature range 12 to 52 weeks` |
| B4 not guessable | There are {{c1::four}} volar radiocarpal extrinsic ligaments: radioscaphoid, radioscaphocapitate, and long and short radiolunate. | The four volar radiocarpal extrinsic ligaments are the {{c1::radioscaphoid, radioscaphocapitate, and long and short radiolunate}}. |
| B3 hint must not answer | In DISI, scapholunate disruption lets the lunate {{c1::extend::dorsiflex}} … | In DISI, scapholunate disruption lets the lunate {{c1::extend::flex/extend}}, giving a scapholunate angle over {{c2::60 degrees}}. |
| §8b finding, not author | The headless compression bone screw for scaphoid fixation was introduced by {{c1::Herbert}} and Fisher (1984). | *(suspended — the finding lives on the fixation card, which names Herbert and Fisher)* |
| §8b finding, not author | The {{c1::SWIFFT}} trial (Dias et al., 2020) found cast immobilization effective for minimally displaced scaphoid waist fractures… | The SWIFFT trial (Dias, 2020) found {{c1::cast immobilization}} effective for scaphoid waist fractures displaced {{c2::2 mm or less}}, surgery for nonunions. |
| C1 Extra fragments | Contraindications: cold intolerance, morpheaform, recurrent BCC, cosmetically sensitive areas.<br>Causes prolonged edema (4-6 weeks) and permanent pigment loss. | contraindications: cold intolerance, morpheaform, recurrent BCC, cosmetically sensitive areas<br>prolonged edema (4 to 6 weeks), permanent pigment loss |
| C2 no narration | Board point (Grabb Q2): red-dye allergy is the contraindication; chemo, radiation, and scar tissue are NOT absolute contraindications. | chemo, radiation, scar: not absolute contraindications |
| C3 discrepancy form | Grabb: within 15 mm of superficial arch, 6 mm of deep arch.<br>Janis: the line approximates the superficial arch, with the deep arch ~1 cm proximal. | [GRABB: within 15 mm of the superficial arch, 6 mm of the deep; JANIS: line approximates the superficial arch, deep arch 1 cm proximal] |

### 10.3 The tells that mark a card as generated (all now hard failures in §11.10)
Source names in the stem (124 cards fixed) · stems over 160 characters (213) · a second sentence or trailing "which/because" clause explaining the fact · semicolons, parentheticals, "e.g.", slashes · hedges the source lacks · CAPITALS for emphasis · Extra written as sentences or as "Grabb says / Janis says" prose (240 + 100 fixed) · `[Board Q…]`, `Board point (Grabb Q4)`, `Image-anchored card.` narration · en-dash ranges and `≥ ≤ ~` symbols · a card that tests who published or when · a second card restating a fact the chapter already carded (151 duplicates suspended) · a figure pasted into the Text field.

---

## D. Writing Into the Live Collection

Cards are written **directly into the user's Anki collection** — no manual File → Import step. The profile is **`joshkikm`**.

| Thing | Path |
|---|---|
| Collection | `Anki2/joshkikm/collection.anki2` |
| Media | `Anki2/joshkikm/collection.media/` |
| Backups (auto) | `Anki2/joshkikm/backups/claude-<timestamp>.anki2` |
| Writer script | `_ClaudeProject/scripts/anki_tools.py` |
| Archival TSV | `Cards/ch<NNN>_<title>.txt` (still written — it is the re-importable record) |

### D.1 Safety rules (non-negotiable)
1. **Anki must be fully quit** before any write. A non-empty `collection.anki2-wal` file means Anki still has it open; the script refuses to run and you must ask the user to quit Anki. Never write around this check. (The script checkpoints its own WAL after every write.)
2. **Every write is preceded by an automatic timestamped backup** into `backups/`. The script does this; do not disable it.
3. **Dry-run first, always.** Run the command without `--apply`, show the user the counts (new / updated / duplicate warnings / media), then apply.
4. **Never delete notes or cards.** The writer only inserts, updates and suspends. Removal is the user's call, done in the Anki UI; a card you judge should go is suspended and tagged `!!PSU::Proposed.Delete` (§D.5).
5. **Tell the user to run Tools → Check Database and Tools → Check Media** after reopening Anki (and Tools → Empty Cards if a cloze index was removed from an existing note). This rebuilds Anki's caches after an external write and registers new media.
6. If the user has AnkiWeb sync on, the notes are written with `usn = -1` so the next sync uploads them normally. Do not touch the `ankihub_id` field of existing notes.
7. **If the profile folder cannot be shared** (macOS protects `~/Library/Application Support/Anki2`), the user copies the profile to `Documents/Anki/joshkikm`; the script resolves that path too. Say clearly at the end that the writes went to the copy and how to carry them back (copy `collection.anki2` back with Anki quit, or replay the TSVs and suspend lists, which are idempotent by GUID).

### D.2 Commands
```bash
S=_ClaudeProject/scripts/anki_tools.py

python3 $S check                                   # ids, field order, is Anki open?
python3 $S find --tag "(062)" --text ptosis        # dedupe search (§E), read-only
python3 $S dump --tag "(080)_Hand_Infections" --out /tmp/ch80_existing.txt
python3 $S import --tsv "Cards/ch062_Breast_Augmentation.txt" \
                  --media "Cards/media"            # DRY RUN — review the counts
python3 $S import --tsv "Cards/ch062_Breast_Augmentation.txt" \
                  --media "Cards/media" --apply    # writes + backs up + copies media
python3 $S suspend --guids audit/ch062_suspend.txt --tag "!!PSU::Proposed.Delete" --apply
python3 $S retag                                   # 3-digit tag migration (dry run)
```
Add `--col <path>` to run any command against a copy of the collection for testing. Run scripts from the `Anki` folder root.

### D.3 What the writer does
- Matches on **GUID** (col 1): a known GUID **updates** that note in place (all 11 fields + tags); an unknown or blank GUID **inserts** a new note with a freshly minted GUID.
- Creates one card row per distinct `{{cN::}}` index in the Text field (c1 → ord 0, c2 → ord 1, …), in deck `!Plastic Surgery`, as new/unseen cards. Adding a cloze index to an existing note creates the missing card; existing scheduling is never disturbed.
- Recomputes `sfld` and `csum` exactly as Anki does (verified against all existing notes of this note type), so Anki's own duplicate detection keeps working.
- Registers every new tag in the `tags` table and warns when a *new* note's first field checksum collides with an existing note — that warning means you missed something in §E and must resolve it before applying.
- `suspend` sets `queue = -1` on the listed notes' cards and adds the tag; `--unsuspend` restores them. Nothing is deleted.

### D.4 If direct write is not possible
If the user cannot quit Anki, or asks for `TSV only`: leave the finished 15-column file in `Cards/`, tell them the exact import settings (File → Import → note type `!Plastic Surgery`, "Update existing notes when first field matches", tags in column 15), and copy the media into `collection.media` anyway — that part is safe with Anki open.

### D.6 Delivery as an `.apkg` (default while the profile folder cannot be mounted)
- Build the package with the `anki` Python library from a **scratch copy** of the user's collection, so the notes carry the user's exact `!Plastic Surgery` note type and deck: add or update the notes in the scratch copy, then `export_anki_package(..., with_scheduling=False, with_media=True, legacy=True)` limited to those note ids. `scripts/upd.py build <ch>` does all of this.
- New notes arrive as new cards. Existing notes are matched by GUID and updated because their modification time in the package is newer; scheduling and review history are untouched.
- **Test-import every package** into a fresh copy of the user's collection before reporting it: new and updated counts must match the plan, duplicates and conflicts must be 0, the note-type count must not change, and every new card must sit in the `!Plastic Surgery` deck.
- Media that already exists in the user's collection is referenced by filename and not re-shipped; only new PNGs travel in the package.
- Tell the user: File > Import, leave Update notes on "If newer" (or "Always"), then Tools > Check Database and Check Media, and Tools > Empty Cards if the log lists a removed cloze index.
- Packages are cumulative and order-independent: a later package always carries the newest version of any note it touches.

### D.5 Editing cards that already exist (audit / remediation runs)
When the task is to fix generated cards rather than write new ones:
- **Every change is an update by GUID** (§8), never a new note. Chapter membership comes from the archival TSV's GUIDs, not from the chapter tag (many notes carry only a Janis or `Board.Recall` tag).
- **Hand-written notes are out of scope** except for the additive changes in §E.2. Identify them per §8; when unsure, leave the note alone.
- **A card that should go is suspended, not deleted:** list its GUID in `audit/chNNN_suspend.txt`, apply with `suspend --tag "!!PSU::Proposed.Delete"`, and list every suspended GUID with its one-line reason in the report. Duplicates are merged into the keeper first (unique Extra details, figures, tags).
- **A wrong or unsupported card is not rewritten from memory:** tag it `!!PSU::Needs.Review::<Topic>` with a one-line reason.
- Plan the chapter in `audit/chNNN_edits.py`, build with `scripts/build_remediation.py`, and apply with `scripts/remediate_chapter.sh` (build → dry run → apply → suspend → CHAPTER_STATUS `remediation` block). The builder refuses stems over 160 characters, more than three cloze indices, removed indices and missing media; fix the plan rather than the check. Checkpoint every 10 cards; never batch the whole collection.

---

## E. No Redundancy — Check the Collection Before You Write

The collection already holds ~3,300 `!Plastic Surgery` notes (plus ~59,000 notes overall). **A near-duplicate card is a defect**: it doubles review load and splits the user's memory of one fact across two cards. The September 2026 audit suspended 151 duplicates, 103 of them from one chapter that was generated twice.

### E.1 Before drafting
1. Dump what already exists for this chapter and its cross-referenced chapters:
   ```bash
   python3 _ClaudeProject/scripts/anki_tools.py dump --tag "(0NN)_" --out /tmp/existing.txt
   ```
   Also dump by topic when the chapter's facts may live under a different tag (e.g. flexor tendon facts tagged to a hand chapter): `find --text "<key term>"`.
2. Read that dump before writing a single card. Build a short list of facts already covered.
3. Check `CHAPTER_STATUS.json` and `Cards/`: if the chapter already has an archival TSV, you are refreshing, not generating — reuse its GUIDs.

### E.2 Per fact, choose one of three actions
| Situation | Action |
|---|---|
| Fact is absent | **New card.** |
| Fact exists but the note is thinner than what the sources support (empty cross-ref field, missing figure or table, missing citation token, missing cross-tag) | **Update that note** — reuse its GUID and its existing field content, add your material, keep `ankihub_id` (col 14) verbatim. A Text or Extra correction on any existing note (hand-written included) is allowed when a source contradicts the card, and must be logged with before/after and the reason (§U.4). |
| Fact exists and is already complete | **Skip it.** Say so in the run report; do not restate it in different words, in another book's words, or as a "board recall" version. |

### E.3 What counts as a duplicate
Same *tested fact*, regardless of wording — "collagen synthesis peaks at 3 to 5 weeks" and "peak collagen deposition occurs 3 to 5 weeks after injury" are one card, not two. A different cloze index over the same sentence is also a duplicate. So is the same fact carded once from Grabb and again from Janis, or once as a concept card and again as a landmark card. Cards that test genuinely different facts from one sentence are not.

### E.4 Before applying
The writer's dry run prints a `⚠ duplicates an existing first field` warning for any new note whose first field matches an existing note. **Never `--apply` over an unresolved warning** — go back, merge into the existing note, and re-run.

### E.5 Report
End every run with: cards added, existing notes updated, facts skipped as already-covered, every `Needs.Review` GUID with its reason, every `Needs.Figure` GUID, and (on audit runs) every `Proposed.Delete` GUID with its reason.

---

## 11. House Style

_Derived from the user's hand-written `!Plastic Surgery` cards and confirmed by the September 2026 audit. Numbers below are measured norms on the hand-written set and are enforced by §11.10._

### 11.1 Card granularity and cloze size
- **One fact per card.** The deck is highly atomic — separate facts get separate cards (e.g., each wall of the adductor canal is its own card). Two independent facts joined by "and" or a semicolon are two cards. A fact and the reason for it are one card with the reason in Extra.
- **One card per fact, across all books.** The same fact stated in Grabb, Janis and an in-service rationale is one card with three source fields — never three cards.
- **Stem length:** median ≈ 109 characters (15–20 words), 90th percentile ≈ 160. **160 characters is the hard ceiling**, measured on the rendered stem (cloze markup and HTML stripped). If a stem runs longer, move the qualifier to Extra or split the card; do not compress the sentence into abbreviations.
- **Cloze indices per card:** ~72% single, ~22% two, ~5% three. **Never more than three** distinct indices.
- **Cloze answer:** the fact phrase, **≤ 8 words** (median 12 characters, 90th percentile ≈ 40). A list answer may run longer when the list is the fact.
- **Grouping parallel facts:** when several items belong to the same list/set and should reveal together, reuse one index — `{{c1::greater}}` and `{{c1::lesser}}` palatine. Reserve `{{c2::}}`/`{{c3::}}` for a genuinely separate fact you want tested on its own.
- **Hints** (`{{c1::answer::hint}}`) only for binary/directional blanks, in the `a/b` form (`{{c1::do not::do/do not}}`, `{{c1::small::small/large}}`), never a synonym or expansion.

### 11.2 Writing style (stems)
- **Complete declarative sentence** with the blank embedded; **present tense, third person.**
- **Topic-anchored openings** are common and preferred for context: "In hernia repair, …"; "The medial wall of the adductor canal is …".
- **Terse and specific.** No filler ("is important", "plays a role", "many", "various"). Every word earns its place.
- **Active, factual voice.** State the fact; do not hedge beyond the source; do not attribute (§10.1).
- **No semicolons, no parentheticals of four or more characters, no "e.g." or "i.e.", no slashes meaning "or", no em dashes.** A clarifier goes to Extra; an alternative name goes to Extra; an abbreviation is either spelled out or bare (§11.6).
- **No emphasis:** no capitals for stress, no bold in the stem, no "Key pitfall", "Board point", "Important" prefixes.

### 11.3 Numerals and classifications
- **Roman numerals** for graded/typed classification systems and eponymous scales: **Baker I–IV** (never "Baker 1"), **Veau I–IV**, **Mathes-Nahai Type I–V**, **Regnault**, **Gustilo**, **Tessier**, **Fitzpatrick I–VI**, surgical grades/zones.
- **Arabic numerals** for measurements, counts, percentages, doses, timepoints, and oncologic **AJCC/TNM stages** where the source uses Arabic. ("Stage" is mixed — Roman for surgical staging, Arabic for cancer stage; **follow the source.**)
- **Preserve source numeric precision** — never round or paraphrase a number.

### 11.4 Units and measurements
- **Number + space + unit:** "5 mm", "300 mL", "110 mg", "6 weeks", "25 cm". Never hyphenate a number to its unit in the stem ("1-mm displacement" → "1 mm of displacement").
- **Percent has no space:** "60%".
- **Ranges in words for units, a hyphen for percentages:** "3 to 5 weeks", "20 to 30°", "4 to 6 cm", "20-40%", "15-30%". **No en dashes anywhere** in card content (the user's cards never use them).
- **No comparison symbols:** "over 50%", "under 5 mm", "at least 2 cm", "2 mm or less", "about 6 months" — never `>`, `<`, `≥`, `≤`, `~`, `×`.
- Roots and levels keep their hyphen: "C7-T1", "T7-T12".

### 11.5 Ampersands and conjunctions
- **Never use "&". Spell out "and"** — everywhere, including book names in card content ("Grabb and Smith"). The only `&` permitted is HTML entities (`&nbsp;`, `&amp;`, `&ge;`, etc.) that Anki itself uses.

### 11.6 Abbreviations
- **Either the full term or the abbreviation — never both in one stem.** "flexor carpi ulnaris" or "FCU"; not "flexor carpi ulnaris (FCU)". The audit removed the parenthetical form from every generated card because no hand-written card uses it.
- **Bare abbreviations** are fine for terms a resident reads without expanding: IMF, NAC, MCP, PIP, DIP, CMC, FDS, FDP, FCU, FCR, EPL, APL, EDC, TFCC, DRUJ, ADM, BMI, CT, MRI, VHWG. Spell out the rest.
- When the expansion matters for the card, put it in Extra as a fragment (`HHPT: hook of hamate pull test`).

### 11.7 Extra field (col 5)
- Use it for: the qualifier that did not fit the stem, mnemonics, the mechanism, an alternative name, and book discrepancies.
- **Fragments, not sentences.** Lower-case `term: explanation` lines joined with `<br>`, no terminal periods, no subject-verb prose: `atrophic: no callus<br>hypertrophic: callus with persistent radiolucency`. A sentence that begins "Note that", "This is why", "Common trap:", "Grabb reports", "Janis phrases this as" is narration and is not allowed.
- **One item per line.** Every fragment and every bracketed marker on its own `<br>` line.
- **The only bracketed lines allowed:** `[GRABB: x; JANIS: y]` (§6), `[VERIFY: …]` and `[CONFLICT: …]` (§0). No `[Board Q…]`, `[In-service…]`, `[Grabb Q4…]`, `[Image-anchored card]`.
- **Tables in Extra.** When the Extra content is itself a classification/grade list (Baker, Regnault), render it as an inline `<table>` (same markup as §6) rather than prose.
- **Citations:** superscript links — `<sup><a href="…">source</a></sup>`. Every attribution form is listed in §6A.
- **Empty is fine.** Most hand-written cards have no Extra at all. Do not fill it to look thorough.

### 11.8 HTML and formatting
- **Allowed tags:** `<br>`, `<b>`, `<i>`, `<u>`, `<sup>`, `<sub>`, `<div>`, and inline `<table>`/`<tr>`/`<td>`. Nothing heavier — no `<span style=…>` inside a cloze.
- `<b>` for the **term being learned** or key emphasis; `<u>` sparingly. Keep styling minimal — content over decoration.
- `<div>`-wrapping of the Text field is common and harmless, but not required; plain text is fine.
- **Tables:** every table is recreated as inline HTML in the relevant source column, cell for cell (§6.1), never paraphrased into prose and never retyped from the text cache without checking the page.

### 11.9 Captions
- Always **`Figure X. Caption.`** — the label is title-case `Figure`/`Table` (never `FIGURE`, `Fig`, or `Fig.`), a period after the number, a single space, the caption in **sentence case** (capital first letter), and a terminal period. Applies to `Table X. Caption.` too. Do not use the `Fig X.X — caption` dash style.
- **Example normalization:** `FIGURE 63.13 Potential complications` → `Figure 63.13. Potential complications following breast reduction.`
- **Inline cross-references are NOT captions — leave them alone.** A bare `(Grabb Table 80.1)`, `(see Fig. 5.10)`, or a number with no caption text after it is a reference, not a caption. Only reformat when the label+number is followed by **≥2 words of caption text**. Never rewrite a figure/table reference that sits inside a cloze stem or inside parentheses.
- **Never alter text inside `<img src="...">`** — image filenames like `Fig 6.1.png` are not captions.
- **One line — no stray enters.** A caption is a single line: strip literal newlines and any `<div>`/`<br>` that split the caption text across lines. Keep `<img>` and citation `<sup>`/`<a>` intact and preserve the field's original `<div>` nesting balance.
- **Figure/table on its own line after the caption.** The image or table must follow its caption with a single `<br>` so it renders on its own line directly beneath the caption — caption on one line, `<img>`/`<table>` on the next. Never place the image inline with the caption text, and never put two figures/tables on the same line.

### 11.10 Pre-save gate (every card, every criterion, hard pass/fail)
A card that fails any line is not written. Where a number is given it is the measured hand-written norm and the builder enforces it.

**A. Voice (§10)**
- [ ] A1 No book, author, study or question bank named in the stem ("Janis reports", "per Grabb", "in Michigan", "Grabb Q2") — unless it is a §8b finding card, where the author is plain text.
- [ ] A2 No explanatory tail: no second sentence, no trailing "which/because/as/so that" clause that explains rather than states. Explanation → Extra fragment.
- [ ] A3 No hedge the source lacks ("may", "can", "is described as", "is considered", "studies show").
- [ ] A4 No semicolon; no parenthetical of ≥ 4 characters unless it is a cloze hint; no "e.g."/"i.e."; no slash meaning "or"; no em dash; no `(ABBR)` after a term.
- [ ] A5 No emphasis: no capitals for stress, no bold in the stem, no "Key pitfall / Board point / Important" prefixes, no `~`.
- [ ] A6 Terminology consistent with the collection's existing cards for the same structure (search before coining a new spelling).

**B. Structure (§11.1, §4)**
- [ ] B1 Rendered stem **≤ 160 characters** (median target ≈ 110).
- [ ] B2 **≤ 3** distinct cloze indices; parallel items share one index; independent facts split into separate cards.
- [ ] B3 Cloze answer is the fact phrase, **≤ 8 words**; hints only on directional blanks in `a/b` form and never containing the answer.
- [ ] B4 Not guessable from the stem's own wording (no restated definition, no count next to its list, no "whereas" that implies the answer).
- [ ] B5 Term and abbreviation never both in the stem; the expansion, if needed, is in Extra.
- [ ] B6 Not trivia (§C skip list): no publication year, edition, series size, single-institution or national statistic, "no consensus", "increasingly popular", truism, or reasons-patients-decline sentence.
- [ ] B7 Not a duplicate (§E.3) of an existing note in any wording, from any book, or as a landmark/board version of the same fact.

**C. Extra (§11.7)**
- [ ] C1 Fragments only — `term: explanation` lines, lower case, no terminal periods, one per `<br>` line; empty is fine.
- [ ] C2 No narration: no "Board point", "Grabb Q4", "Image-anchored card", "Common trap", "Grabb reports / Janis phrases", no sentence restating the stem.
- [ ] C3 Discrepancies only as `[GRABB: x; JANIS: y]` on one line, no advice appended; `[VERIFY]`/`[CONFLICT]` are the only other brackets.

**D. Figures (§7)**
- [ ] D1 The card carries at least one image in a resource column (§7.0): textbook, else web, else generated. A table does not count. `!!PSU::Needs.Figure::<Topic>` only after all three tiers, with a `NOTES` line.
- [ ] D2 `Figure X. Caption.<br><img src="<Source>_chNN_figX.X.png" style="width: Npx;">` — caption then image on its own line, unique filename, width set, file present in media; never in the Text field.
- [ ] D3 Several figures on a card are ordered most relevant first; a card whose tested fact is visible in a figure carries that figure first; a figure that contradicts the source sentence is not on the card.
- [ ] D4 A `Web_` figure was verified against its source and has its source line in superscript directly beneath the image, as a citation with the site linked to the exact page (§6A.2); a `Gen_` diagram is captioned `Diagram (generated from …)`, every label traces to a source sentence on the card, and the note is tagged `!!PSU::Generated.Figure::<Topic>`.
- [ ] D5 Chapter level: every figure in `FIGSCOPE` is on a card or in `FIGSKIP` with a reason (§7.5). The build checks D1, D4's source line and tag, and D5.

**T. Tables (§6.1)**
- [ ] T1 Every table relevant to the card's topic is on the card, in its book's column, ranked with the figures by relevance.
- [ ] T2 `<b>Table X. Title.</b><br><table …>` — the book's number and title, caption then table on its own line; a table from a col 12 book names the book before the label.
- [ ] T3 The table is the book's table: every row, column and cell, typed from the page and checked against the page image cell by cell. Nothing added, dropped, merged, rounded or reworded. An unreadable cell is flagged, not guessed.
- [ ] T4 Recreated as HTML. Cropped as an image only when the table is made of drawings.
- [ ] T5 Chapter level: every table in `TBLSCOPE` is on a card or in `TBLSKIP` with a reason. The build checks T2's caption line and T5.

**E. Format (§3, §5, §6, §11.4)**
- [ ] E1 Ranges "3 to 5 weeks" / "20-40%"; no en dash, no `> < ≥ ≤ ~ ×`; number + space + unit; Roman numerals for classifications.
- [ ] E2 Row has 15 columns; tags in col 15; `ankihub_id` (col 14) preserved verbatim on updates; deck exactly `!Plastic Surgery`.
- [ ] E3 Tags: 3-digit chapter numbers; one primary Grabb tag; a cross-tag only for a book whose text or figure is on the note; `Board.Recall` / `Landmark.Studies` / `Needs.*` preserved.
- [ ] E4 Every resource-field statement ends with its `[Book Ch. NN]` token; no token on pure image/table/citation fields; at least one resource field holds the source sentence.

**F. Accuracy (§0)**
- [ ] F1 Every fact traces to extracted source text; nothing from memory; uncertainty or conflict carries `[VERIFY]`/`[CONFLICT]` and `!!PSU::Needs.Review::<Topic>`.
- [ ] F2 Numbers copied exactly; discrepancies recorded, never resolved silently.
- [ ] F3 Spelling of the term being taught is correct (*collagen* not "collage", *denervated* not "deinnervated", *meshes* not "meshs", *malignancies* not "maligancies", *received* not "recieved") — a typo in the tested term is an accuracy defect.

### 11.11 Before you finish
- Run the §11.10 gate against every card.
- Save the archival TSV to `Cards/ch<NNN>_<title>.txt`, **dry-run the writer**, show the counts, resolve every duplicate warning, then `--apply` (§D).
- Update `CHAPTER_STATUS.json` — `COMPLETE`, card counts, figures/tables embedded, table coverage, cross-refs done, `needs_review`, `needs_figure`, today's date.
- **Report table coverage:** tables in scope, placed, omitted (each with its reason), and any table flagged `[VERIFY]`.
- **Report figure coverage:** figures in scope, placed, omitted (each with its reason), every web figure with its source, every generated diagram with its GUID, and any web figure identified but not embedded.
- **Report all flags:** list each GUID tagged `!!PSU::Needs.Review` with its one-line reason, each `!!PSU::Needs.Figure` GUID, and each `!!PSU::Proposed.Delete` GUID (§D.5), plus the §E.5 add/update/skip counts.
- Remind the user to reopen Anki and run Tools → Check Database and Tools → Check Media (and Tools → Empty Cards after any cloze-index removal).
- **Clean up Claude's own scratch space (user instruction 2026-10-25).** Last step of every run, after delivery: delete what the run left in the cloud workspace (working directory, scratchpad, staged uploads, outputs already sent) and in the device shell's home outside `mnt/` (`~/tmp`, the scratch collection copy, caches). This never touches the user's connected folders: `_ClaudeProject/work/` and everything else under `~/mnt/` stays.

---

## U. Update Runs — revisiting chapters that already have cards

An update run takes a chapter the user already has cards for and (1) fills gaps with essential, board-relevant new cards from every resource, (2) improves existing notes — source fields, figures, tags, and logged corrections — and (3) delivers one importable package per chapter. It is resumable: the manifest says what is done.

**Start:** "update Anki cards" / the `/anki-update` shortcut, optionally with chapter numbers. With no numbers, take the next PENDING chapters in `_ClaudeProject/CHAPTER_MANIFEST.md` queue order.

### U.1 Files
| Thing | Path |
|---|---|
| Manifest (what is done, what is next) | `_ClaudeProject/CHAPTER_MANIFEST.md` — regenerated by every build. Lists every Grabb chapter that has cards; chapters added outside the original queue are PENDING with a priority (HIGH = found while filing untagged cards). The "Verified 2026-10-31" column says whether every note tagged to the chapter was reviewed by its run and its package imported, and how many notes were filed into it later and are not yet reviewed (`maintenance/S3_untagged_assignments.tsv`) |
| Per-chapter status detail | `_ClaudeProject/chapters/CHAPTER_STATUS.json` → `update_run` block |
| Chapter plan (the cards and edits) | `_ClaudeProject/chapters/plans/chNNN.py` (+ `chNNN_guids.json`, stable GUIDs) |
| Pipeline | `_ClaudeProject/scripts/upd.py` (`seed · existing · suggest · figs · fig · crop · sheet · build · manifest`) |
| Readers | `scripts/rd.py` (`src · ise · hoppe`), `scripts/q.py` (dedupe search), `scripts/isegap.py` (which in-service rationales are already attached to a note, §U.6) |
| Working collection (cumulative, never the user's copy) | `_ClaudeProject/work/collection.anki2` (checkpoint; scratch copy lives in the VM home) |
| Package to import | `Cards/packages/chNNN_<title>_update.apkg` |
| Archival TSV | `Cards/chNNN_<title>_update.txt` |
| Change log | `_ClaudeProject/updates/chNNN_changes.md`; the logs of chapters verified on 2026-10-31 are in `updates/_archive/` (a new build writes a fresh log in `updates/`) |
| New figures | `Cards/media_updates/` |
| Figure manifest, scope map, rerun tools | `_ClaudeProject/FIGURE_MANIFEST.md`, `figures/chapter_scopes.json`, `figures/missing/`, `scripts/figmanifest.py`, `scripts/figrun.py` (§U.9) |
| Figure and table indexes and ledgers | `_ClaudeProject/figures/` (`figure_index.json`, `figure_ledger.json`, `table_index.json`, `table_ledger.json`), read with `scripts/figidx.py` and `scripts/tblidx.py` |

### U.2 Per-chapter procedure
1. `upd.py existing <ch>` — read every existing note for the chapter (H = hand-written, A = generated; which source fields are filled; image count).
2. Read the sources in full: Grabb chapter, the Janis and Michigan chapters from the §12 crosswalk, Review of PRS / PRS Essentials where they cover the topic, the matching in-service deck (`rd.py ise`) and Hoppe section. Reading is not optional — a card may only state what was read (§0).
3. List candidate facts, then dedupe **by meaning** against the whole collection with `q.py` before writing a card. The build's similarity warning is a backstop, not the dedupe.
4. Write the plan file (U.3). Keep to the essential-and-board-relevant rule; when a chapter's basics are already carded by hand, add only what is missing.
5. Figures (§7.0, §7.5): `figidx.py cov` for the whole scope, decide place or omit for every figure, extract (§7.1a), verify on a contact sheet, attach each to every relevant card — new and existing — most relevant first. Every new card ends with a figure; on a rerun every existing note of the chapter does too.
5a. Tables (§6.1): `tblidx.py cov` for the same scope, decide place or omit for every table, recreate each placed table as HTML from the page image, check it cell by cell, and attach it to every relevant card, new and existing.
6. `upd.py build <ch>` — runs the §11.10 gate, refuses on any failure or unresolved similarity warning, writes the TSV, applies to the working collection, exports the package, test-imports it, writes the change log, and updates the manifest. Rebuilding is safe: it diffs against the pre-chapter state and removes cards dropped from the plan.
7. Move to the next chapter. Never batch several chapters into one unbuilt plan — an interrupted run must leave finished chapters finished.
8. Confirm the test-import line the build prints: new plus updated equals the plan total, duplicates 0, conflicts 0, `notetypes_same` True, `wrong_deck` 0. The test import runs against the user's base copy, so a note that an earlier chapter's package created and this chapter updates is counted as new, not updated. Check the sum, not the split.

### U.3 Plan file
```python
SOURCES = ["Grabb ch5", "Janis ch8", ...]          # what was actually read
XT = dict(j=upd.tag("janis", 8), m=upd.tag("michigan", 6))   # cross-tags added automatically when that field is filled
NEW = [dict(t="stem with {{c1::cloze}}.", x="extra fragments", m="...", g="source sentence. [Grabb Ch. 5]", j="...", n="...", a="...", tags=[...]), ...]
UPD = {"<guid>": dict(add=dict(g="sentence [Grabb Ch. 5]"),            # append to a field (additive)
                      set=dict(t="corrected stem"), why="what the source says"),  # replace Text/Extra — logged
       "<guid>": dict(sub=dict(t=("old phrase", "new phrase")), why="..."), ...}
DUP_OK = ["rendered stem that is deliberately close to an existing card"]
FIGSCOPE = ["grabb 88", "janis 75", "michigan 39", "greens 15", "neligan V6-8", "optech P6-23", "netter 441"]   # every chapter whose figures this run accounts for (§7.5)
FIGSKIP = {"grabb9:88:88.9": "case radiographs of bridge plating, no measurement or sign"}                      # omitted: what it shows, why it is not board-relevant
FIGUSED = {"janis3:75:75.2": "paste-1f3a….png"}                                                                 # already in the collection under an old file name
TBLSCOPE = FIGSCOPE                                                                                              # every chapter whose tables this run accounts for (§6.1); normally the same list
TBLSKIP = {"greens8:15:tbl15.1": "list of historical contributors to distal radius treatment, no classification or threshold"}   # omitted: what it lists, why it is not board-relevant
TBLUSED = {"janis3:75:tbl75.1": "<guid of a note that already carries it>"}                                      # on a note under a caption the index cannot read
NOTES = ["anything the user should know: skipped topics, discrepancies left alone"]
```
`upd.tag(book, ch)` reuses the collection's existing spelling of a cross-reference tag and only coins a new one when none exists.

A plan that defines `FIGSCOPE` is held to the figure mandate by the build: a new card with no image fails (D1), a `Web_` image without a link or a `Gen_` image without its tag fails (D4), and any open figure in the scope fails (D5). The build also prints how many existing notes of the chapter still have no image. Every plan written from v13 on defines `FIGSCOPE`. Plans written earlier do not, and rebuild exactly as before.

A plan that defines `TBLSCOPE` is held to the table mandate and the §6A.2 attribution form by the build: a recreated table in a resource column of a new card without its `Table X. Title.` caption line fails (T2), any open table in the scope fails (T5), and a new `Web_` image without its superscript source line directly beneath it fails (D4). The build recognises a placed table by its caption and column (§6.1 rule 4). Every plan written from v14 on defines `TBLSCOPE`. Plans written earlier do not, and rebuild exactly as before. The build cannot check that a table's cells match the book (T3): that check is done by eye against the page image, every time.

### U.4 Changing an existing card
- **Additive** (source sentence, figure, table, tag, discrepancy line in Extra): always allowed.
- **Correction** of Text or Extra: only when a source that was read contradicts the card, the card has a typo in the tested term, or the cloze gives itself away. Supply `why`. Keep the same cloze indices where possible; if an index must go, the log says so and the user runs Empty Cards.
- **Disagreement between books is not an error.** Keep the card, add `[GRABB: x; JANIS: y]` to Extra, and tag `Needs.Review` only when the difference would change an exam answer.
- **Not allowed:** restyling a correct hand-written card, deleting notes, moving cards between decks (Kim's chapter decks are filtered decks, §1), touching `ankihub_id`.
- The log lists every correction with before, after and reason; the final report repeats them.

### U.5 What the September and October runs taught
- Mounted-folder lists lie: confirm the collection file exists before planning around it, and say plainly when working from a copy.
- A hand-written chapter is usually strong on the book it was written from (often Janis) and thin on Grabb specifics, Michigan pearls and in-service items — that is where the new cards are.
- In-service decks mix topics; card only the items that belong to the chapter and leave the rest for theirs.
- Numbers disagree across books more often than expected (suture strength, timing, percentages). Record, do not reconcile.
- Tables are rendered once, checked against the page, and attached to every card relevant to the topic (§6.1) — from v14 this is mandatory, not optional.
- Check the answer of every new card against its own source field before building: the answer's words or numbers must appear there.

### U.6 Gap-check pass — a chapter that already has a full card set
Use this when the chapter's cards were generated or hand-written in full earlier and the question is only "what is still missing". It is a normal update build (U.2 steps 6 to 8) with a narrower read.

1. `upd.py existing <ch> > /tmp/exNNN.txt` and read every stem. Note which notes carry `Needs.Review` and `Needs.Figure`.
2. `isegap.py '<deck regex>' [chars=700] ['<topic filter regex>']` for each in-service deck that covers the chapter. Each question prints as `[USED sN] <guid>` when a sentence of its rationale is already on a note, or `[OPEN sN] Q: … A: …` when it is not. Run it once with a large `chars` value (2600) into a file and read the rationales for the open items from the file in slices; a single tool call should print no more than about 45 KB.
3. **OPEN does not mean uncarded.** It means only that the rationale text is not attached to any note. Older cards cite the same fact as a paraphrase or as "ASPS In-Service Examination <year> Q<n>". For every open item decide by `q.py` which of three things is true:
   - the fact is not carded: write a NEW card with the rationale sentence in the Additional field, ending ` [ASPS in-service rationale]`
   - the fact is carded: attach the rationale sentence to that note with `add=dict(a=…)` and add the `Board.Recall` tag — additive, no `why` needed
   - the item belongs to another chapter: leave it and list the topic in `NOTES`
4. Read the Hoppe section for the topic (`rd.py hoppe '<heading>'`) the same way. Hoppe lines are one-line pearls: use them as a second source on a card (` [Hoppe in-service review]`), or as the only source when the fact appears nowhere else.
5. Quote the rationale sentence exactly as printed. Repair only characters that the deck export garbled (a `?` standing for a Greek letter). Do not card a rationale line that contradicts itself or the textbooks: record it in `NOTES`.
6. A rationale that gives a different number from the book goes in Extra as `IN-SERVICE: <value>` beside the book values. Tag `Needs.Review` only when the keyed exam answer would change.
7. Figures: reuse a figure that is already in the collection by its exact file name (`figidx.py list` and `figidx.py find` show the file name of every figure already on a card). A gap-check pass run under v13 carries the full figure mandate: every new card has a figure and the scope ends with no open figure (§7.5). When a figure is placed on a card that was tagged `Needs.Figure`, remove the tag with `tags_rm`.
8. Typical yield in the October run was 3 to 40 new cards and 3 to 33 updated notes per chapter. A chapter with a broad in-service deck (breast augmentation, skin lesions, flaps) is at the high end.

### U.7 Working in the device shell
- The scripts run on the user's computer from `~/mnt/Anki`. If `import anki` fails, run `pip install --break-system-packages -q anki` once. The scratch collection in the shell home is rebuilt from `work/collection.anki2` automatically.
- `Anki2` is not mounted, so media that is already in the user's collection cannot be opened. To look at such a figure, re-extract it from the PDF into `/tmp` for viewing only. Do not run `upd.py fig` for it: that would ship a second copy under a new name.
- To look at any image: write it under `_ClaudeProject/work/`, stage that file from the device, then read the staged copy. Do this for every contact sheet before building.
- Grabb 9e figures are embedded images: `upd.py figs grabb <pdf page>` then `upd.py fig grabb <page> <n> <name>`.
- Janis figures sit on mixed pages and must be cropped: render the page at 72 dpi with a labeled 50-point grid, read the crop box off the grid, then `upd.py crop janis <page> x0 y0 x1 y1 <name>`. Look at the result. Body text bleeding in at the top edge is the usual fault: move `y0` down and re-crop. Some Janis figures have no image in the PDF: leave the card tagged `Needs.Figure` and say so.
- A table that contains drawings (a classification with a sketch per row) is cropped as an image at 300 dpi, stacking the two page halves when it crosses a page break, and named with `tblidx.py name <id>`. It is not retyped as HTML. Every other table is recreated as HTML (§6.1 rule 3).
- To recreate a table, look at the page: `pdftoppm -png -r 110 -f <page> -l <page> <pdf> ~/mnt/Anki/_ClaudeProject/work/tblpage`, stage the PNG, read it, type the table, then compare the HTML with the image cell by cell.
- `Cards/` may be empty at the start of a session: the user clears it after importing. The build recreates `Cards/media_updates/` and `Cards/packages/`. A figure extracted in an earlier run is then only in the user's Anki media, so reference it by file name and do not expect to open the file.
- The device shell has no general web access. A web figure (§7, tier 2) that cannot be downloaded is reported, not worked around.
- In a plan file, a helper that takes field values as keyword arguments must not name a positional parameter `t, x, m, g, j, n` or `a`: `def fig(g, …)` collides with `g=` and fails with "got multiple values for argument". Name it `guid`.

### U.8 What the October gap-check run taught
- A chapter that reads as complete from the textbooks is still missing a tenth to a third of what the in-service has asked. The gaps cluster in anatomy named in a stem, the single best next step, complication rates, and conditions that the exam files under the topic but the chapter does not cover (desmoid tumor and omphalocele under abdominal wall, hidradenitis and adnexal tumors under skin lesions, bites and envenomation under hand infections).
- One existing card stated the wrong mechanism because one book's sentence described a neighbouring condition. Check a card's claim against two sources before leaving it alone when the in-service rationale says otherwise. The correction is logged with before, after and reason (U.4).
- Propagating a figure that is already in the collection to every card on the same structure cleared more `Needs.Figure` tags than new extraction did.
- An in-service rationale can carry a unit or transcription error. When the number is implausible against every book, do not card it and say so in `NOTES`.
- The similarity check blocks at 0.70. When two cards test different facts with near-identical wording, list the new stem in `DUP_OK` and say why in `NOTES`. Do not reword the stem only to slip under the threshold.
- Build each chapter before reading for the next. The manifest is then always true, and a run cut short loses at most one unbuilt plan.

### U.9 Figure manifest and the single-chapter figure rerun (user decision 2026-10-07)
**What "missing figures" means.** (1) A note with no image in any field. (2) A note in a chapter that has not had a figure rerun: it may carry an image and still lack figures or tables relevant to it. The user wants the figures on a card placed comprehensively from every relevant resource, and that is settled chapter by chapter, not note by note.

**The manifest.** `_ClaudeProject/FIGURE_MANIFEST.md`, rebuilt by `scripts/figmanifest.py` and automatically after every `upd.py build`. Per chapter: notes, notes without an image, figures of the scope on a card and open, open tables, status. The notes without an image and the open figures of each chapter are in `figures/missing/chNNN.tsv`; notes with no Grabb chapter tag are in `figures/missing/unfiled.tsv` with the chapter whose rerun should take them in. Status: PENDING (no rerun), IN PROGRESS, CORE DONE (every note has an image and the scope the rerun declared is closed; figures of the wider proposed scope are still open), COMPLETE (nothing open).

**The scope map.** `figures/chapter_scopes.json` proposes, for each Grabb chapter that has cards, the chapters of the other books that cover its topic. One chapter of another book belongs to one Grabb chapter only. It was drawn up from the tables of contents on 2026-10-07 and is a proposal: at the start of a rerun read the chapter's entry, correct it if a chapter is misfiled or missing, and add the Netter plates of the region. Edit the JSON, do not work around it.

**Start.** `/anki-update figures <ch>` or "figure rerun for chapter <ch>". With no number, take the first chapter of `figmanifest.py next`. **Chapters IN PROGRESS are finished before a PENDING chapter is begun (user decision 2026-10-25):** `next` and the manifest table list IN PROGRESS first, then PENDING, then CORE DONE and COMPLETE, most notes without an image first within each. One chapter per run. `core` after the number limits the scope to Grabb, Janis and Michigan for that run.

**What a figure rerun does and does not do.** Figures and tables only. No new cards, no change to Text or Extra, nothing removed. Every note of the chapter ends with at least one image. Every figure and table in the run's `FIGSCOPE` and `TBLSCOPE` is placed on every card it is relevant to, most relevant first, or omitted with a reason. A discrepancy between a table and a card is recorded in `NOTES`, not fixed (a correction belongs to an update run, §U.4).

**Procedure.**
1. `python3 scripts/figrun.py todo <ch>`: every note with its image and table counts, then the open figures and tables of the scope by book. Read `figures/missing/unfiled.tsv` for notes whose suggested chapter is this one and include them.
2. Ask once whether the collection copy is current (§U.5). Compare the chapter's notes in the user's copy with the working collection; if they differ, re-seed before building.
3. Decide place or omit for every figure from its caption; look at it when the caption does not settle it. Group the chapter's notes by topic and choose the figures of each topic. A figure outside the scope that shows a card's fact better (found with `figidx.py find`) may be placed as well.
4. Extract. Grabb 9e: `upd.py figs` then `upd.py fig` (one embedded image per figure). Every other book: `figrun.py boxes <book> <pages>` prints the image rectangles and the caption block of each page in points; crop the union of the rectangles with a margin of 4 to 8 points using `figrun.py crop`. Neligan figures are tiled from several images with labels drawn as vectors, so always crop the page region, never the embedded image. A vector-only figure has no rectangle: read its box from `figrun.py pages` (the grid labels are PDF points).
5. `figrun.py sheet` and look at every figure. The red frame is the crop edge: a label touching it is cut, so widen the box and crop again. Check the far left and far right labels of anatomical drawings in particular.
6. Tables (§6.1): render the page region, read it, type the HTML, compare cell by cell. Then check the typed cells against the page text mechanically: every cell's words must be found in `pdftotext` of the page. A cell that spans a page break is checked by eye.
7. In the plan file define `K` (figure and table library) and `ASSIGN` (guid to keys, most relevant first, every chapter note listed) and call `figrun.apply(<ch>, NEW, UPD, K, ASSIGN)`. Then set `FIGSCOPE`, `TBLSCOPE`, `FIGSKIP`, `TBLSKIP` and add `NOTES`. Do not edit the earlier `NEW` and `UPD` entries of the plan.
8. `upd.py build <ch> --dry`, then `upd.py build <ch>`. Afterwards confirm against the working collection, not from the build line alone: no chapter note without an image, no image twice on a note, Text, Extra and `ankihub_id` identical to the user's copy, resource fields only appended to, no tag removed, every new image file inside the package.
9. Render two or three finished notes to HTML and look at them once, to see that tables and captions display.

**Captions and placement** follow §7 and §6.1. A col 12 figure names its book first (`Neligan V1 Figure 17.8. …`, `Green's Figure 44.5. …`, `Operative Techniques Tech Fig 1. …`, `Review of PRS Figure 8.14. …`, `PRS Essentials Figure 1. …`); a Netter plate goes in col 11 as `Netter Plate BP 1. Title.` The caption is the book's caption, shortened by cutting, never rewritten.

**What the first figure rerun (chapter 6, 2026-10-07) taught.**
- The figure index can be a page or two off for Operative Techniques: when `figrun.py boxes` shows no image on the indexed page, look at the two pages before it. A TECH FIG caption at the top of a page belongs to the image at the bottom of the page before.
- Some Janis figures have a caption and no image in the PDF, and Janis and Michigan chapters can have no figures at all. Say so in `NOTES`; their tables still have to be placed.
- A combined chapter of another book (Review of PRS "Grafts, Flaps, and Microsurgery") belongs to one Grabb chapter. Its figures on the other topic are not omitted from the wrong chapter: leave that book chapter out of this run's `FIGSCOPE` and place the single relevant figure.
- A plan may update a note that is tagged to another chapter. List it in `ASSIGN` too.
- The device shell cannot delete files. An extracted figure that is not used is moved to `_ClaudeProject/work/`, so that `Cards/media_updates/` holds only what the package ships.
- The test import counts cards sitting in a filtered deck by their home deck. `wrong_deck` above 0 after that means a real problem.
- A package of about 40 figures at 300 dpi is near 40 MB and cannot be attached to the chat (30 MB limit). It is already in `Cards/packages/`: say so.
- Web figures cannot be downloaded from either shell. For a card with no textbook figure go to a generated diagram (§7 tier 3) when the fact is a list or a sequence, and report the card.
- Figure files already in the user's Anki media from an earlier import are referenced by name and are not in the package. They cannot be checked from here: list them in the report so the user can look at one card.

---

## 12. Verified Grabb → Janis Cross-Reference Crosswalk

Built from the deck's own established tag pairings plus `grabb_toc.json` / `janis_toc.json`, and hand-verified by topic. Use this to find the Janis chapter to read; the Janis cross-tag goes only on notes that carry Janis content (§5). Match by **topic**, not by chapter number. Chapter numbers below are written plainly; **in the tag they are zero-padded to 3 digits** (§5) — Janis 4 → `(004)`, Grabb 62 → `(062)`.

| Grabb chapter (deck) | Janis cross-reference chapter(s) |
|---|---|
| 01 Fundamental Principles | (03) Sutures and Needles + (17) Wound Closure — Michigan (02) Surgical Techniques and Wound Management |
| 02 Wound Healing and Chronic Wounds | (01) Wound Healing + (02) Complex Wounds + (10) Negative Pressure Wound Therapy — Michigan (01), (02) |
| 04 Flap Design/Application | (04) Basics of Flaps + (05) Flap Physiology |
| 05 Microsurgery | (08) Basics of Microsurgery |
| 06 Skin Grafts | (19) Skin Grafting |
| 07 Flap Reconstruction | (04) Basics of Flaps |
| 08 Nerve Repair / Neuromas | (94) Nerve Injuries |
| 09 Management of Neuroma Pain | (94) Nerve Injuries + (84) Hand and Finger Amputations |
| 10 Tissue Expansion | (06) Tissue Expansion |
| 11 Local/Regional Anesthesia | (12) Anesthesia |
| 17 Benign and Malignant Dermatologic Conditions | (20) BCC, SCC and Melanoma + (16) The Basics of Skin |
| 21 Lasers | (11) Lasers in Plastic Surgery |
| 22 Cleft Lip/Palate | (29) Cleft Lip + (30) Cleft Palate |
| 26 Craniosynostosis | (26) Craniosynostosis |
| 35 Facial Skeletal/Soft-Tissue Injury | (34) Facial Soft Tissue Trauma + (35) Facial Skeletal Trauma |
| 49 Fat Grafting | (107) Fat Grafting |
| 62 Augmentation Mammoplasty/Mastopexy | (51) Breast Augmentation + (52) Mastopexy + (53) Augmentation-Mastopexy |
| 63 Breast Reduction | (54) Breast Reduction |
| 66 Breast Recon — Prosthetic | (58) Implant-Based Breast Reconstruction |
| 67 Optimizing Autologous Breast Recon | (57) Autologous Breast Reconstruction |
| 68 Options Autologous Breast Recon | (57) Autologous Breast Reconstruction |
| 72 Nipple-Areolar Reconstruction | (60) Nipple-Areolar Reconstruction |
| 78 Functional Anatomy of the Upper Extremity | (70) Hand Anatomy and Biomechanics + (71) Basic Hand Examination |
| 80 Hand Infections | (95) Hand Infections |
| 86 Hand Fractures | (76) Metacarpal and Phalangeal Fractures |
| 87 Wrist Fractures and Dislocations | (73) Carpal Bone Fractures + (74) Carpal Instability and Dislocations |
| 92 Tendon Transfers | (82) Tendon Transfers |
| 105 Rheumatoid Arthritis | (98) Rheumatoid Arthritis |
| 108 Chest/Sternum/Posterior Trunk | (61) Chest Wall Reconstruction + (63) Posterior Trunk Reconstruction |
| 109 Abdominal Wall | (62) Abdominal Wall Reconstruction |
| 110 Lower Extremity/Foot/Ankle | (67) Lower Extremity Reconstruction + (68) Foot Ulcers |
| 112 Pressure Injury | (66) Pressure Sores |

**No confident single Janis match (leave un-cross-tagged, or add by hand after checking the source):** 75 Liposuction/Abdominoplasty/Belt Lipectomy (try Janis 118 Liposuction + 120 Abdominoplasty).
**Michigan Manual:** `michigan_manual_toc.json` now maps all 59 chapters; match by topic (`texts.py toc michigan <regex>`). Used so far: Grabb 1 → Michigan 2; Grabb 2 → Michigan 1, 2; Grabb 10 → Michigan 8. **Review of PRS** and **PRS Essentials** have maps too (`review_of_prs_toc.json`, `prs_essentials_toc.json`).
