# Plastic Surgery Anki — Card Creation Instructions

_The single authoritative rulebook **and** runner for generating `!Plastic Surgery` note-type cards from Grabb and Smith's Plastic Surgery, 9th Edition, cross-referenced against Janis Essentials, the Michigan Manual, and Operative Techniques in Plastic Surgery, and all other textbooks._
_Last updated: 2026-07-26 (v9 — the run prompt is now consolidated into this file (§B), so a short prompt starts a session. Output changed from "hand-import a .txt" to **direct write into the live `joshkikm` collection** with media into `collection.media` (§D, `scripts/anki_tools.py`). Added the mandatory **no-redundancy pass** against the existing collection (§E). Tag chapter numbers zero-padded to **3 digits** — `(007)`, `(062)`, `(110)` (§5). §2 field names corrected against the live note type. Prior v8: §7 crop-and-embed figure workflow.)_

> **This document is authoritative and self-contained.** Read it in full before generating any card. When any prior prompt, template, or habit conflicts with a rule here, this file wins.

---

## STANDING PREFERENCES (do not re-ask)

These are the user's confirmed defaults for every chapter run. Do not ask about any of them; apply them automatically unless the user overrides them **for a specific run**.

- **Scope: maximally thorough.** Cover every testable fact across Grabb plus all cross-referenced texts — definitions, classifications, organisms, infection/entity types, numeric thresholds, timing, surgical pearls, decision rules, failure modes, and complications. Do not cap card count for brevity.
- **Cross-reference every text.** Grabb and Smith is the primary organizational backbone, but Janis, Michigan Manual, Green's, Operative Techniques, Primus Manus, and any other available textbook are all fair game. **Information that is NOT in Grabb and Smith should still become its own card,** cited to the corresponding text and chapter (e.g., `[Green Ch. 2]`, `[Janis Ch. 95]`) and tagged with that book's cross-reference tag. Populate each book's source column and add its cross-ref tag whenever it covers the concept.
- **No redundancy.** Never create a card the collection already has. Run the §E dedupe pass against the live collection before drafting and again before writing; improve the existing note instead of adding a near-duplicate.
- **Figures: full workflow every run.** Do the complete §7 image process — extract the source PDF page, crop at the caption line, convert to PNG at 1200 DPI, embed as `<img>` on its own line beneath the caption, propagate to all relevant cards, and log the manifest. PNGs go into the profile's `collection.media`.
- **Landmark papers: yes, with PubMed verification.** Create dedicated landmark cards (§8b) and verify PMID/DOI/citation details via PubMed.
- **In-service material is in scope.** Mine `Inservice/` for the chapter's prior questions and rationales; split each board pearl into its own card with a `Board.Recall` tag (§8c).
- **Output: written straight into the live collection** (`Anki2/joshkikm`) via §D — plus the archival TSV in `Cards/`. Do not ask where to put the output.
- **Tags: 3-digit chapter numbers** — `(007)`, `(062)`, `(110)` (§5).

---

## B. Starting a Session (short prompt — everything below is assumed)

The user starts a run with a short prompt, e.g. **"Make Anki cards for Grabb and Smith Chapter 62."** (or via the `/anki-cards` skill). That short prompt carries all of the following implicitly — treat every line as if the user had typed it:

1. **Read this file in full first** and follow it exactly — especially §0 (accuracy) and the STANDING PREFERENCES block. Those defaults are settled: do **not** re-ask about scope, cross-referencing, figure workflow, landmark papers, in-service mining, output destination, or tag format.
2. **Check `_ClaudeProject/chapters/CHAPTER_STATUS.json`.** If the chapter is `COMPLETE`, stop and say so (offer a refresh/gap pass instead). If `IN_PROGRESS`, resume from the `cursor` — do not regenerate existing cards. If absent, add it as `IN_PROGRESS` and start fresh.
3. **Extract the chapter text yourself** from the Grabb and Smith PDFs in `Texts/`, plus every corresponding cross-reference chapter (Janis, Michigan, Green's, Operative Techniques, …) per the §12 crosswalk and the `*_toc.json` maps. Nothing is pasted by the user.
4. **Run the §E no-redundancy pass** against the live collection before drafting.
5. **Follow the §A workflow**, checkpoint every 10 cards, run the §11.10 pre-save checklist, write via §D, and **report every `Needs.Review` flag** at the end.
6. **Use `AskUserQuestion` only for what is genuinely unspecified** — e.g. an ambiguous chapter/edition match, or a per-run figure subset. Never for the settled defaults above.

**Per-run overrides** the user may append: `Figures: none this run` · `Cards only, no figure crops` · `Scope: <section>` · `Skip in-service` · `TSV only, don't write to the collection` · `Resume` · `Refresh existing cards`.

---

## 0. Accuracy Is the Prime Directive

**A wrong card is worse than no card.** Every other rule in this file (stem length, cloze count, caption style, tagging) is subordinate to factual accuracy. When formatting and truth conflict, truth wins and the card gets flagged (§0.2) — never distorted to fit a format. Accuracy is critical for a surgical trainee.

### 0.1 Anti-confabulation rules (non-negotiable)
- **Assert only what the provided source text states.** Do not add facts from memory, "common knowledge," or inference. If a number, mechanism, classification, or eponym is not in the pasted Grabb/Janis/Michigan text, it does not go on the card.
- **No invented cross-references.** If a cross-reference book's text was not provided (or says "NOT COVERED"), leave that book's field and tag empty. Never write a plausible-sounding Janis/Michigan statement you did not read. Absence of a source is not permission to generate one.
- **Preserve numbers exactly.** Never round, convert, average, or paraphrase a numeric value, range, or unit. Copy it as the source gives it. If two provided sources give different numbers, keep both and record the discrepancy in Extra (§6 priority rule) — do not pick one silently.
- **Quote-cleaning must not change meaning.** You may trim a verbatim sentence to a terse stem, but trimming, collapsing an ellipsis (`…`), or removing a clause must never alter, reverse, or overstate the claim. If you cannot shorten it without risking meaning, keep it slightly longer or split the card — do not distort.
- **Uncertain? Mark it, don't guess.** If you are not sure a fact is correct or correctly attributed, add `[VERIFY: <what to check>]` on its own line in Extra (col 5) and tag the card `!!PSU::Needs.Review::<Topic>`. A flagged card is a success; a confident wrong card is the failure this deck exists to avoid.

### 0.2 Rule-Conflict Flagging Protocol (REQUIRED)
Sometimes two rules cannot both be satisfied for one fact — e.g., the fact is atomic (§11.1) but is too long for the ~165-char stem cap; or a required `[Book Ch. NN]` citation has no chapter number derivable from the tags; or a figure belongs on a card but its source book/column is unclear. **Never resolve such a conflict by silently dropping a rule or inventing the missing piece.** Instead:

1. **Do the safe thing first.** Prefer the resolution that cannot introduce an inaccuracy — e.g., split one over-long card into two atomic cards; leave an unknown citation number blank rather than guessing it.
2. **If no safe resolution fully satisfies both rules, flag the card.** Add a one-line marker to Extra (col 5) and a filterable tag:
   ```
   [CONFLICT: <one-line description of which rules collide and what you did>]
   ```
   ```
   !!PSU::Needs.Review::<Topic>
   ```
   Example Extra line: `[CONFLICT: fact is single but 210 chars > 165 cap; kept whole rather than split because splitting would separate the threshold from its condition.]`
3. **Keep the card usable in the meantime.** A flagged card still imports and studies — the flag is a note to the user, not a broken row. Never emit a placeholder that breaks the 15-column shape or the cloze syntax.
4. **Report flags at the end of a run.** When you finish a chapter, list every GUID you tagged `Needs.Review` (with the one-line reason) so the user can resolve them. Do not bury conflicts silently in the file.

`!!PSU::Needs.Review::<Topic>` and the `[VERIFY: …]` / `[CONFLICT: …]` markers are the deck's escape valve: they let generation continue without ever committing an unverified or rule-violating claim as if it were clean.

> **Accuracy boundary:** generate cards only from the text pasted in the INPUT block (§A). If a field is "NOT COVERED" or a figure list is empty, leave the corresponding card fields/tags empty — do not supply that content from memory.

---

## A. How to Run a Chapter (workflow)

Work section by section, checkpointing every 10 cards. The process is resume-safe: if interrupted, progress is saved to the WIP file and you continue in a new session from the cursor.

1. **Read this file in full** and follow it exactly — especially §0.
2. **Read `_ClaudeProject/chapters/CHAPTER_STATUS.json`** (create it if absent). If this chapter is `COMPLETE`, report and stop. If `IN_PROGRESS`, load its WIP file and resume from the `cursor` — do not regenerate existing cards. If absent, add it with `status: IN_PROGRESS` and start fresh.
3. **Extract the chapter text yourself** from the relevant `Texts/` PDF volume (`pdftotext -f <first> -l <last>`), after confirming the page range from the ToC JSON and the PDF's own index.
4. **Cross-reference every text.** Find the corresponding chapters in Janis, Michigan, Green's, Operative Techniques, Primus Manus, Netter, and anything else in `Texts/`; use the `*_toc.json` maps and the §12 crosswalk. Grabb is the organizational backbone, but any book may be the *source* of a card — be thorough.
5. **Mine `Inservice/`** for the chapter's prior in-service questions, rationales, and Hoppe review material. Verify the fact is still current, then card it and tag it `!!PSU::Board.Recall::<Topic>` (§8c).
6. **Run the §E no-redundancy pass** against the live collection: know what already exists for this chapter before drafting, and decide per fact — new card, update existing note, or skip.
7. **Draft cloze cards** section by section (content priorities, §C), updating the `cursor` in CHAPTER_STATUS.json after each section and appending to the WIP file every 10 cards.
8. **Populate source fields** (cols 8/9/10) with cross-referenced content; end every prose statement with `[Book Ch. NN]` (§6.0).
9. **Figures:** extract the source PDF page to `Cards/figure_pdfs/`, crop the figure (caption line = bottom boundary), convert to PNG at 1200 DPI, stage the PNG in `Cards/media/`, embed it as an `<img>` on its own line beneath the caption, and log a manifest row (§7).
10. **Assign tags** (§5): primary Grabb tag + a tag for every other book used — 3-digit chapter numbers.
11. **GUIDs** (§8): mint new ones for new notes; reuse the existing GUID when updating an existing note so the write UPDATES rather than duplicates.
12. **Run the §11.10 pre-save checklist** against every card, **report all flags** (§0.2), then write the chapter with §D: move the WIP file to `Cards/ch<NNN>_<title>.txt`, dry-run the writer, apply it to the live collection, copy media, and mark the chapter `COMPLETE`.

### Per-chapter parameters (derive these yourself — the user does not paste them)
```
Chapter:      <NNN> — <Chapter Title>
Part:         <Roman numeral, from grabb_toc.json or the PDF ToC>
Primary tag:  !!PSU::Resources::Grabbs.Smith::Part.<Roman>::(<NNN>)_<Chapter_Title_In_Underscores>
Page range:   Grabb vol <I/II/III> p<first>–p<last>   (verify against the PDF's internal index)
Cross-refs:   Janis ch <N> · Michigan ch <N> · Green's ch <N> · OpTech vol/ch · Inservice years
Figures:      all figures in the chapter unless the user limits them this run
```

### File locations (resume-safe)
- **Incomplete chapter (in progress):** `_ClaudeProject/chapters/ch<NNN>_<title>_WIP.txt`
- **Completed chapter (archival TSV):** `Cards/ch<NNN>_<title>.txt`
- **Staged figures:** source pages in `Cards/figure_pdfs/`, cropped PNGs in `Cards/media/` → copied to `collection.media` at write time (§D).
- **Chapter progress tracker:** `_ClaudeProject/chapters/CHAPTER_STATUS.json`
- **Live collection:** `Anki2/joshkikm/collection.anki2` · media `Anki2/joshkikm/collection.media/` · writer `_ClaudeProject/scripts/anki_tools.py`

Append new cards to the WIP file — never overwrite. Do not place a file in `Cards/` until the chapter and its cross-references are complete. A chapter is not complete until: (a) all sections covered, (b) Janis cross-ref attempted, (c) Michigan cross-ref attempted, (d) other texts and `Inservice/` attempted, (e) figures cropped and staged with manifest rows, (f) the §E dedupe pass run, (g) the notes written into the live collection (§D) or the reason they were not is stated.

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

Cover in order: (1) definitions, (2) classifications, (3) landmark numbers/thresholds/timing, (4) surgical pearls/decision rules/failure modes, (5) complications (incidence, risk factors, prevention, management), (6) evidence explicitly cited in the chapter, (7) landmark papers (§8b). Skip author biographies, administrative narrative, and review questions unless the answer is a high-yield fact.

---

## 1. Note Type and Deck

**Note type:** `!Plastic Surgery`  
**Deck:** `!Plastic Surgery`  
All text cards live in the top-level deck. Subdeck organization is done exclusively via tags.

> **Column 3 (deck) must be EXACTLY `!Plastic Surgery`** — never a chapter name (`(35) Facial Soft Tissue`) and never a `::`-path (`!Plastic Surgery::Surgical Instruments`). A `::` or chapter-named deck value makes Anki spawn subdecks on import. Topic/chapter grouping belongs in tags, not the deck field.

---

## 2. Field Names (verified 2026-07-26 against the live `joshkikm` collection)

The `!Plastic Surgery` note type (id `1743885539698`, single `Cloze` template) has **11 fields**, in order. The deck is `!Plastic Surgery`, id `1730238700099`.

| # | Field name | Purpose |
|---|-----------|---------|
| 1 | **Text** | Main cloze content. Rendered on front and back. |
| 2 | **Extra** | Always shown on back. Extra context, mnemonics, exam traps, clarifications. |
| 3 | **Lecture Notes** | Hint button. Content from lecture slides or course notes. |
| 4 | **Missed Questions** | Hint button. Notes on previous exam mistakes. |
| 5 | **Michigan Manual** | Hint button. Cross-reference from the Michigan Manual. (The field is spelled "Manual"; the *tag* namespace is the older `Michigan.Manuel` — keep both as they are.) |
| 6 | **Grabbs and Smith** | Hint button. Content/images from Grabb and Smith 9th. |
| 7 | **Janis Essentials** | Hint button. Cross-reference from Janis Essentials. |
| 8 | **Netter Anatomy** | Hint button. Netter plate references. |
| 9 | **Additional Resources** | Hint button. Web images, journal figures, other sources with URLs. |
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
- **One fact per card.** Do not cram unrelated concepts.
- **Numeric thresholds, percentages, and timing** are always cloze-deleted.
- **Classifications**: one card per type OR one list card — whichever is more testable.
- **Hints** only when blank is ambiguous without context.
- **Parenthetical clarifiers of a cloze answer become trimmed hints.** Do not leave a clarifying parenthetical in the stem next to its cloze — fold it into the cloze as a terse hint: `{{c1::Animation deformity::implant distortion on muscle contraction}}`, `{{c1::Circumareolar::periareolar}}`, `{{c2::inferior::inferior/superior}}`. Trim the hint to the minimum that disambiguates.
- `<b>term</b>` inside a cloze when the term itself is being learned.
- HTML is on: use `<br>` for line breaks, `<b>` for bold, `<i>` for italics.
- Avoid mega-cards (6+ clozes on unrelated facts).

### Good examples
```
During wound healing, collagen synthesis peaks at {{c1::3–5 weeks}}.

The {{c1::delay phenomenon}} increases flap survival by allowing {{c2::choke vessels}} to dilate after partial ischemia.

Mathes-Nahai Type {{c1::I}} muscle flap has {{c1::one vascular pedicle::number}} (e.g., {{c1::gastrocnemius}}).

Tensile strength of a healed wound plateaus at {{c1::80%}} of unwounded skin, reached by {{c2::6 months}}.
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

### Cross-reference tags — add for every overlapping chapter in another book:
```
!!PSU::Resources::Janis::Part.<Roman>::(<NNN>)_Chapter_Title_In_Underscores
!!PSU::Resources::Michigan.Manuel::(<NNN>)_Chapter_Title          ← Michigan has no Parts; omit that segment
!!PSU::Resources::Greens::Part.<Roman>::(<NNN>)_Chapter_Title
!!PSU::Resources::Operative.Technique::Volume.<Roman>::Part.<NN>::(<NNN>)_Chapter_Title
```

Multiple tags are space-separated in the tags column (col 15):
```
!!PSU::Resources::Grabbs.Smith::Part.I::(001)_Wound_Healing !!PSU::Resources::Janis::Part.I::(001)_Wound_Healing !!PSU::Resources::Michigan.Manuel::(002)_Wound_Healing
```

### Existing Grabb & Smith tag examples (post-migration registry)
```
!!PSU::Resources::Grabbs.Smith::Part.I::(002)_Principles_of_Flap_Design_and_Application
!!PSU::Resources::Grabbs.Smith::Part.I::(006)_Skin_Grafts_and_Substitutes
!!PSU::Resources::Grabbs.Smith::Part.I::(007)_Principles_of_Flap_Reconstruction
!!PSU::Resources::Grabbs.Smith::Part.I::(010)_Principles_Tissue_Expansion
!!PSU::Resources::Grabbs.Smith::Part.III::(022)_Cleft_Lip_Palate_Principles_Treatment
!!PSU::Resources::Grabbs.Smith::Part.IX::(109)_Abdominal_Wall_Reconstruction
```

### Functional tags (unchanged)
```
!!PSU::Needs.Review::<Topic>        flagged for the user (§0.2)
!!PSU::Board.Recall::<Topic>        in-service / board pearl (§8c)
!!PSU::Landmark.Studies::<Topic>    landmark paper card (§8b)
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

This requirement applies to **all** prose statements in the resource fields, not just figure captions — including the Michigan Manuel field. Strip any redundant inline source prefix (`Michigan Ch 36:`, `Grabb and Smith 9th, Ch 62:`, `Janis Ch 51:`) and replace it with the trailing bracket token, so statements read `Concise statement. [Book Ch. NN]` rather than the older `Book Ch NN: statement` prefix style.

Every card must also be considered against both Janis Essentials and Michigan Manuel:

### Michigan Manual (col 8)
- Search the Michigan Manual for the same topic. If it covers it: paste the relevant passage (and/or key image) in col 8 and add the Michigan.Manuel chapter tag. If not: leave col 8 blank.

### Janis Essentials (col 10)
- Search Janis for the corresponding chapter. If it covers the same concept: paste key passage, classification table, or figure reference in col 10 and add the Janis chapter tag. If not: leave col 10 blank.

### Grabbs and Smith (col 9)
- Always populate for new Grabb and Smith chapter cards: include the verbatim key sentence(s) or figure reference that the cloze tests.
- For figures, crop the figure and embed it as an `<img>` with the caption on the line above it — see §7: `Figure X.X. [Caption].<br><img src="GrabbSmith9_chNN_figX.X.png" style="width: 450px;">`

### Tables — embed directly (col 8/9/10)
- When a source contains a classification or decision **table** relevant to a card (e.g., Grabb Table 62.1, Michigan Table 36-1, Baker/Regnault grades), **render it as inline HTML** in that book's source field — do not paraphrase it into prose.
- Use a compact single-line table: `<table border="1" cellpadding="3" style="border-collapse:collapse;"><tr><th>…</th></tr><tr><td>…</td></tr></table>`
- Lead with a bold caption: `<b>Table X. [Title].</b><br>` before the table.
- Place the table in the column matching its source book: Grabb → col 9, Janis → col 10, Michigan → col 8.
- For information that fits into tables, such as classification systems, be proactive about making summarative tables and including them in all relevant cards; for example, the age-based management of cleft lip and palate, the types of craniosynostosis, and classification of breast ptosis would be excellent to summarize in tables

### Netter Anatomy (col 11)
- For anatomically-focused cards: reference the relevant Netter plate number and title. Example: `Netter Plate 157 — Arteries of the Upper Limb`.

### Priority when books disagree
Grabb & Smith is primary. If Janis or Michigan Manual states a meaningfully different number or classification, note the discrepancy in col 5 (Extra): `[GRABB: 60%; JANIS: 55% — use Grabb for boards]`

### Extra
Shoud be used for all other textbook references, including Green, Neligans, etc., as well as landmark papers. Particularly relevant facts form landmark papers should be given their own cards.
---

## 7. Image Handling (crop the figure → PNG at 1200 DPI → embed)

**Card generation crops each figure and embeds it as a PNG `<img>`.** For every textbook figure: (a) extract the source page as a PDF, (b) **crop the entire figure, using the line of the figure caption as the bottommost boundary of the crop** (the figure sits above its caption; do not bake the caption text into the image and do not include surrounding body text), (c) convert the crop to **PNG at 1200 DPI**, (d) place it on the card resized to the appropriate display width, **on its own line directly beneath its caption**. Keep the extracted source PDF and log a manifest row.

> **Propagate every figure and table to ALL relevant cards (broad topical).** A figure, clinical photo, or table is not confined to the one card that introduces it — place it on *every* card whose fact it illustrates, each in its source-book column (Grabb → col 9, Janis → col 10, Michigan → col 8). A single card may carry multiple figures and tables. Clinical before/after photos propagate the same way as schematics. Whenever you add a figure/table from a book the card did not previously cite, also add that book's cross-reference tag (§5). De-duplicate so the same image/table is never added twice to one card.

### Step 1 — Extract the source page(s)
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

### Step 2 — Crop the figure and convert to PNG at 1200 DPI
- **Bottom boundary of the crop = the line of the figure caption.** Crop the figure region that sits above the caption; exclude the caption line itself and any surrounding body text (the caption is written on the card as text in Step 3).
- Locate the caption's y-position with `pdftotext -bbox` (the uppercase `FIGURE`/`TABLE` token), and find the figure's top/left/right by the whitespace gap that separates it from the body text.
- Render the cropped region to **PNG at 1200 DPI**, e.g. `pdftoppm -png -r 1200 -x <X> -y <Y> -W <W> -H <H> -singlefile page.pdf out` (X/Y/W/H in device pixels = points × 1200/72), then resize on the card via the `<img>` width — do not downsample the file.
- **Verify each crop visually** before embedding (labels intact, no body-text bleed, caption excluded).

### Step 3 — Place on the card (each image on its own line after its caption)
Write the caption, then the image on the **next line**, in the column matching the figure's source book:
```
Figure 62.2. Grades of breast ptosis based on NAC position relative to the IMF.<br><img src="GrabbSmith9_ch62_fig62.2.png" style="width: 450px;">
```
- The `<br>` before `<img>` forces the image onto its own line, directly under the caption. **Every figure, table, or embedded image sits on its own line after its caption** — never inline with the caption text, and never two images sharing a line.
- If a card carries multiple figures/tables, each gets its own caption followed by its own line with the image/table.
- If the **image IS the question**, put the `<img>` in col 4 (Text) and flag in col 5 (Extra) that the card is incomplete until the figure is inserted.

### Figure caption format (REQUIRED)
- Form: **`Figure X. Caption.`** — period after the figure number AND at the end of the caption. Example: `Figure 62.2. Grades of breast ptosis based on NAC position relative to the IMF.`
- Janis/Michigan figures keep their native numbering (e.g., `Figure 51.2.`, `Figure 36-1.`).
- Do NOT use the old `Fig X.X — caption` dash style. (Full caption rules in §11.9.)

### Naming conventions
- **Saved source PDF page:** `<Source>_ch<NN>_fig<X.X>_p<page>.pdf` in `Cards/figure_pdfs/`.
- **Cropped PNG (embedded):** `<Source>_ch<NN>_fig<X.X>.png`. Sources: `GrabbSmith9_`, `Janis_`, `Michigan_`, `Greens_`, `Netter_`.
- **Where the PNG goes:** stage it in `Cards/media/` while drafting, then copy it into the profile's media folder at write time — `Anki2/joshkikm/collection.media/` (the `--media` flag of `anki_tools.py import` does this). Anki resolves `<img src="…">` by **filename only**, with no path, so the file must sit flat in `collection.media`.
- **Filenames must be unique across the whole collection** (~104,000 files already there). The `<Source>_ch<NN>_fig<X.X>.png` convention guarantees that; never use a bare name like `fig1.png`. Before copying, check for a collision — if the name exists with different content, suffix `_v2`.

### Step 4 — Manifest (worklist / provenance)
Append one row per figure to `Cards/figure_pdfs/figure_manifest.csv` (create with this header if missing):
```
card_guid,source_book,chapter,figure_no,caption,source_pdf,page,extracted_pdf,target_png
```

### Web/journal figures
For non-textbook figures, place a caption + source URL in col 12 (Additional Resources). Do not download or embed; the URL is the user's pointer for manual handling.

### Placement
| Figure source | Column |
|---|---|
| Grabb and Smith figure | Col 9 (Grabbs and Smith) |
| Janis Essentials figure | Col 10 (Janis Essentials) |
| Michigan Manual figure | Col 8 (Michigan Manuel) |
| Netter plate | Col 11 (Netter Anatomy) |
| Web or journal figure | Col 12 (Additional Resources) |
| Image IS the question | Col 4 (Text field) |

### Display sizing (resize the embedded PNG on the card)
Always include `style="width: Npx;"` — never a bare `<img src="...">`. The PNG stays 1200 DPI; the width only sets on-screen render size.
- Figures / clinical photos / radiographs: `style="width: 450px;"`
- Small diagrams: `style="width: 300px;"`
- Anatomy plates / detailed schematics: `style="width: 500px;"`

---

## 8. GUID Generation

```python
import secrets, base64
guid = base64.b64encode(secrets.token_bytes(8)).decode('ascii')[:10]
```

Or any 10-char random string. GUIDs must be globally unique — the writer checks yours against every GUID in the live collection, and `anki_tools.py` mints one automatically when col 1 is left blank.

> **Updating an existing note:** use that note's real GUID from the collection (`anki_tools.py dump --tag …` gives GUID + all 11 fields), carry its full existing field content plus your edits, and keep col 14 (`ankihub_id`) verbatim. A GUID match UPDATES in place; a new GUID creates a duplicate note.

> **Re-running a completed chapter:** reuse the GUIDs from the saved `Cards/ch<NNN>_…txt` (or from a fresh `dump`). Mint new GUIDs only for genuinely new cards.

---

## 8b. Landmark Papers

Where a chapter rests on field-defining studies, capture them two ways:

1. **Dedicated landmark cards** — a curated set (~8–12 per chapter) of cloze cards testing the key finding/number/eponym of each seminal paper (e.g., Tebbetts dual plane 2001; Regnault 1976; Spear–Baker capsular-contracture classification; Tebbetts–Adams High Five 2005; Stevens one-stage augmentation mastopexy 2014; Hall-Findlay 2002).
   - **Cloze the author/eponym, never the year.** The year stays as plain text beside the clozed author so the card tests *who*, not *when*: `{{c1::Tebbetts}} (2001)`, `{{c1::Hall-Findlay}} (2002)`, `{{c1::Stevens}} et al. (2014)`. Keep cloze indices contiguous (c1, c2, c3…) after removing the year.
   - Tag with the normal chapter tags **plus** a filterable landmark tag: `!!PSU::Landmark.Studies::<Topic>` (e.g., `!!PSU::Landmark.Studies::Breast`).
   - Put the full citation in col 12 (Additional Resources), prefixed `Landmark:` and ending with a DOI/PMID link: `<a href="https://doi.org/…">doi</a> (PMID …)`.
2. **Tidbits on existing cards** — weave the relevant paper's quote, key statistic, or table into the matching concept card (Extra col 5 for the takeaway; Additional Resources col 12 for the citation).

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

This keeps high-yield points independently testable and lets you filter a "board recall" study session.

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
1. **Anki must be fully quit** before any write. A non-empty `collection.anki2-wal` file means Anki still has it open; the script refuses to run and you must ask the user to quit Anki. Never write around this check.
2. **Every write is preceded by an automatic timestamped backup** into `backups/`. The script does this; do not disable it.
3. **Dry-run first, always.** Run the command without `--apply`, show the user the counts (new / updated / duplicate warnings / media), then apply.
4. **Never delete notes or cards.** The writer only inserts and updates. Removal is the user's call, done in the Anki UI.
5. **Tell the user to run Tools → Check Database and Tools → Check Media** after reopening Anki. This rebuilds Anki's caches after an external write and registers new media.
6. If the user has AnkiWeb sync on, the notes are written with `usn = -1` so the next sync uploads them normally. Do not touch the `ankihub_id` field of existing notes.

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
python3 $S retag                                   # 3-digit tag migration (dry run)
```
Add `--col <path>` to run any command against a copy of the collection for testing.

### D.3 What the writer does
- Matches on **GUID** (col 1): a known GUID **updates** that note in place (all 11 fields + tags); an unknown or blank GUID **inserts** a new note with a freshly minted GUID.
- Creates one card row per distinct `{{cN::}}` index in the Text field (c1 → ord 0, c2 → ord 1, …), in deck `!Plastic Surgery`, as new/unseen cards. Adding a cloze index to an existing note creates the missing card; existing scheduling is never disturbed.
- Recomputes `sfld` and `csum` exactly as Anki does (verified against all 2,383 existing notes of this note type), so Anki's own duplicate detection keeps working.
- Registers every new tag in the `tags` table and warns when a *new* note's first field checksum collides with an existing note — that warning means you missed something in §E and must resolve it before applying.

### D.4 If direct write is not possible
If the user cannot quit Anki, or asks for `TSV only`: leave the finished 15-column file in `Cards/`, tell them the exact import settings (File → Import → note type `!Plastic Surgery`, "Update existing notes when first field matches", tags in column 15), and copy the media into `collection.media` anyway — that part is safe with Anki open.

---

## E. No Redundancy — Check the Collection Before You Write

The collection already holds ~2,400 `!Plastic Surgery` notes (plus ~59,000 notes overall). **A near-duplicate card is a defect**: it doubles review load and splits the user's memory of one fact across two cards.

### E.1 Before drafting
1. Dump what already exists for this chapter and its cross-referenced chapters:
   ```bash
   python3 _ClaudeProject/scripts/anki_tools.py dump --tag "(0NN)_" --out /tmp/existing.txt
   ```
   Also dump by topic when the chapter's facts may live under a different tag (e.g. flexor tendon facts tagged to a hand chapter): `find --text "<key term>"`.
2. Read that dump before writing a single card. Build a short list of facts already covered.

### E.2 Per fact, choose one of three actions
| Situation | Action |
|---|---|
| Fact is absent | **New card.** |
| Fact exists but the note is thinner than what the sources support (missing cross-ref field, figure, table, citation, or a needed hint) | **Update that note** — reuse its GUID and its existing field content, add your material, keep `ankihub_id` (col 14) verbatim. |
| Fact exists and is already complete | **Skip it.** Say so in the run report; do not restate it in different words. |

### E.3 What counts as a duplicate
Same *tested fact*, regardless of wording — "collagen synthesis peaks at 3–5 weeks" and "peak collagen deposition occurs 3–5 weeks after injury" are one card, not two. A different cloze index over the same sentence is also a duplicate. Cards that test genuinely different facts from one sentence are not.

### E.4 Before applying
The writer's dry run prints a `⚠ duplicates an existing first field` warning for any new note whose first field matches an existing note. **Never `--apply` over an unresolved warning** — go back, merge into the existing note, and re-run.

### E.5 Report
End every run with: cards added, existing notes updated, facts skipped as already-covered, and every `Needs.Review` GUID with its reason.

---

## 11. House Style

_Derived from a full analysis of the existing `!Plastic Surgery` cards. These are the conventions the deck already follows — new cards must match so the deck stays consistent. Numbers below are the measured norms, not arbitrary targets._

### 11.1 Card granularity and cloze size
- **One fact per card.** The deck is highly atomic — separate facts get separate cards (e.g., each wall of the adductor canal is its own card).
- **Stem length:** median ≈ 109 characters (~15–20 words); 90th percentile ≈ 162. Treat **~165 characters as a hard ceiling.** If a stem runs longer, split the card.
- **Cloze indices per card:** average ≈ 1.35; ~72% single, ~22% two, ~5% three. **Never exceed three** distinct indices. Mega-cards (4+) are <1% and should be avoided.
- **Cloze answer length:** short — median 12 characters, typically 1–3 words; 90th percentile ≈ 38. If an answer is a long phrase, you are usually testing too much at once.
- **Grouping parallel facts:** when several items belong to the same list/set and should reveal together, reuse one index — `{{c1::greater}}` and `{{c1::lesser}}` palatine. Reserve `{{c2::}}`/`{{c3::}}` for a genuinely separate fact you want tested on its own.
- **Hints** (`{{c1::answer::hint}}`) for ambiguous or directional blanks — especially binary/directional answers (`{{c1::do not::do/do not}}`, `{{c1::small::small/large}}`, increase/decrease).

### 11.2 Writing style (stems)
- **Complete declarative sentence** with the blank embedded; **present tense, third person.**
- **Topic-anchored openings** are common and preferred for context: "In hernia repair, …"; "The medial wall of the adductor canal is …".
- **Terse and specific.** No filler ("is important", "plays a role", "many", "various"). Every word earns its place.
- **Active, factual voice.** State the fact; don't hedge.

### 11.3 Numerals and classifications
- **Roman numerals** for graded/typed classification systems and eponymous scales: **Baker I–IV** (never "Baker 1"), **Veau I–IV**, **Mathes-Nahai Type I–V**, **Regnault**, **Gustilo**, **Tessier**, **Fitzpatrick I–VI**, surgical grades/zones.
- **Arabic numerals** for measurements, counts, percentages, doses, timepoints, and oncologic **AJCC/TNM stages** where the source uses Arabic. ("Stage" is mixed — Roman for surgical staging, Arabic for cancer stage; **follow the source.**)
- **Preserve source numeric precision** — never round or paraphrase a number.

### 11.4 Units and measurements
- **Number + space + unit:** "5 mm", "300 mL", "110 mg", "6 weeks", "25 cm". Standardize **with a space.**
- **Percent has no space:** "60%".
- **Ranges use an en dash:** "3–5 weeks", "24–48h".

### 11.5 Ampersands and conjunctions
- **Never use "&". Spell out "and"** — everywhere, including book names in card content ("Grabb and Smith"). The only `&` permitted is HTML entities (`&nbsp;`, `&amp;`, `&ge;`, etc.) that Anki itself uses.

### 11.6 Abbreviations
- **Expand on first use, on each card.** Because cards are standalone, spell out the full phrase with the abbreviation in parentheses the first time it appears on that card, then use the abbreviation: "deep inferior epigastric perforator (DIEP) flap" → "DIEP".
- **Bare abbreviations** are acceptable only for universally unambiguous terms (IMF, NAC, MCP, PIP) — and even then, expansion-on-first-use is preferred.

### 11.7 Extra field (col 5)
- Use it for: concise clarifications, mnemonics, exam traps, "why it matters", and book discrepancies.
- **Format:** short `term: explanation` lines joined with `<br>` (e.g., "adductor hiatus: opening in adductor magnus, not the same as adductor canal").
- **One item per line.** Put every `term: explanation` item and every bracketed note (`[Board Q…]`, `[GRABB…]`, `[In-service…]`, `[VERIFY…]`, `[CONFLICT…]`) on its own line with `<br>` — never run them together.
- **Tables in Extra.** When the Extra content is itself a classification/grade list (Baker, Regnault), render it as an inline `<table>` (same markup as §6) rather than prose.
- **Discrepancies:** state both values and default to Grabb — `[GRABB: 60%; JANIS: 55% — use Grabb for boards]`.
- **Citations:** superscript links — `<sup><a href="…">source</a></sup>`.

### 11.8 HTML and formatting
- **Allowed tags:** `<br>`, `<b>`, `<i>`, `<u>`, `<sup>`, `<sub>`, `<div>`, and inline `<table>`/`<tr>`/`<td>`. Nothing heavier.
- `<b>` for the **term being learned** or key emphasis; `<u>` sparingly. Keep styling minimal — content over decoration.
- `<div>`-wrapping of the Text field is common and harmless, but not required; plain text is fine.
- **Tables:** classification/decision tables are embedded as inline HTML in the relevant source column (§6), never paraphrased into prose.

### 11.9 Captions
- Always **`Figure X. Caption.`** — the label is title-case `Figure`/`Table` (never `FIGURE`, `Fig`, or `Fig.`), a period after the number, a single space, the caption in **sentence case** (capital first letter), and a terminal period. Applies to `Table X. Caption.` too. Do not use the `Fig X.X — caption` dash style.
- **Example normalization:** `FIGURE 63.13 Potential complications` → `Figure 63.13. Potential complications following breast reduction.`
- **Inline cross-references are NOT captions — leave them alone.** A bare `(Grabb Table 80.1)`, `(see Fig. 5.10)`, or a number with no caption text after it is a reference, not a caption. Only reformat when the label+number is followed by **≥2 words of caption text**. Never rewrite a figure/table reference that sits inside a cloze stem or inside parentheses.
- **Never alter text inside `<img src="...">`** — image filenames like `Fig 6.1.png` are not captions.
- **One line — no stray enters.** A caption is a single line: strip literal newlines and any `<div>`/`<br>` that split the caption text across lines. Keep `<img>` and citation `<sup>`/`<a>` intact and preserve the field's original `<div>` nesting balance.
- **Figure/table on its own line after the caption.** The image or table must follow its caption with a single `<br>` so it renders on its own line directly beneath the caption — caption on one line, `<img>`/`<table>` on the next. Never place the image inline with the caption text, and never put two figures/tables on the same line.

### 11.10 Quick pre-save checklist
- [ ] **Accuracy (§0):** every fact traces to the provided source; no memory-added claims; numbers copied exactly; cross-ref fields empty where no source was given.
- [ ] **Conflicts/uncertainty flagged (§0.2):** any card that cannot satisfy all rules, or any unverified fact, carries `[CONFLICT: …]`/`[VERIFY: …]` in Extra **and** a `!!PSU::Needs.Review::<Topic>` tag — never silently resolved or guessed.
- [ ] **No redundancy (§E):** every fact checked against the existing collection; duplicates merged into the existing note (its GUID reused), not re-created.
- [ ] Row has **15 columns**; tags in col 15; `ankihub_id` (col 14) preserved verbatim on updates.
- [ ] Tag chapter numbers are **3 digits** — `(007)`, `(062)`, `(110)` — in every book namespace.
- [ ] One fact; stem ≤ ~165 chars; ≤ 3 cloze indices; answers 1–3 words.
- [ ] Parallel list items share one index; hints on directional/ambiguous blanks.
- [ ] Roman numerals for classifications (Baker I, Veau II, Mathes-Nahai Type I).
- [ ] No "&"; abbreviations expanded on first use; units spaced; numbers exact.
- [ ] Resource-field statements end with `[Book Ch. NN]` (Grabb/Janis/Michigan by column) — not on pure image/table/citation fields.
- [ ] Captions are `Figure X. Caption.` (sentence case, terminal period); inline references and `<img>` filenames left untouched.
- [ ] Cross-tags complete — Janis (and Michigan where known) added per the §12 crosswalk.
- [ ] In-service/board tips are their own card + `!!PSU::Board.Recall::<Topic>` tag, not buried in Extra.
- [ ] Figures are cropped (caption line = bottom boundary), converted to PNG at 1200 DPI, embedded as `<img>` with a display width, on their own line beneath the caption; source PDF page saved + manifest row logged.
- [ ] Every figure/table propagated to ALL relevant cards (broad topical), with the book's cross-ref tag added.
- [ ] Landmark cards cloze the author/eponym, not the year.
- [ ] Parenthetical clarifiers folded into clozes as trimmed hints.
- [ ] Extra: one item per line (`<br>`); classification lists rendered as tables.
- [ ] **Final proofread pass:** spelling and grammar correct (watch medical terms — *collagen* not "collage", *denervated* not "deinnervated", *meshes* not "meshs", *malignancies* not "maligancies", *received* not "recieved"); a typo in a term the card is teaching is an accuracy defect, not a cosmetic one.

### 11.11 Before you finish
- Run the §11.10 pre-save checklist against every card.
- Save the archival TSV to `Cards/ch<NNN>_<title>.txt`, **dry-run the writer**, show the counts, resolve every duplicate warning, then `--apply` (§D).
- Update `CHAPTER_STATUS.json` — `COMPLETE`, card counts, figures/tables embedded, cross-refs done, `needs_review`, today's date.
- **Report all flags:** list each GUID you tagged `!!PSU::Needs.Review` with its one-line `[CONFLICT: …]`/`[VERIFY: …]` reason, so the user can resolve them (§0.2), plus the §E.5 add/update/skip counts.
- Remind the user to reopen Anki and run Tools → Check Database and Tools → Check Media.

---

## 12. Verified Grabb → Janis Cross-Reference Crosswalk

Built from the deck's own established tag pairings plus `grabb_toc.json` / `janis_toc.json`, and hand-verified by topic. Use this to complete cross-tags on any card carrying a Grabb tag but missing its Janis cross-tag. Match by **topic**, not by chapter number. Chapter numbers below are written plainly; **in the tag they are zero-padded to 3 digits** (§5) — Janis 4 → `(004)`, Grabb 62 → `(062)`.

| Grabb chapter (deck) | Janis cross-reference chapter(s) |
|---|---|
| 02 Flap Design/Application | (04) Basics of Flaps |
| 05 Microsurgery | (08) Basics of Microsurgery |
| 06 Skin Grafts | (19) Skin Grafting |
| 07 Flap Reconstruction | (04) Basics of Flaps |
| 08 Nerve Repair / Neuromas | (94) Nerve Injuries |
| 10 Tissue Expansion | (06) Tissue Expansion |
| 11 Local/Regional Anesthesia | (12) Anesthesia |
| 12 Lasers | (11) Lasers in Plastic Surgery |
| 22 Cleft Lip/Palate | (29) Cleft Lip + (30) Cleft Palate |
| 26 Craniosynostosis | (26) Craniosynostosis |
| 35 Facial Skeletal/Soft-Tissue Injury | (34) Facial Soft Tissue Trauma + (35) Facial Skeletal Trauma |
| 62 Augmentation Mammoplasty/Mastopexy | (53) Augmentation-Mastopexy |
| 63 Breast Reduction | (54) Breast Reduction |
| 66 Breast Recon — Prosthetic | (58) Implant-Based Breast Reconstruction |
| 67 Optimizing Autologous Breast Recon | (57) Autologous Breast Reconstruction |
| 68 Options Autologous Breast Recon | (57) Autologous Breast Reconstruction |
| 72 Nipple-Areolar Reconstruction | (60) Nipple-Areolar Reconstruction |
| 80 Hand Infections | (95) Hand Infections |
| 86 Hand Fractures | (76) Metacarpal and Phalangeal Fractures |
| 105 Rheumatoid Arthritis | (98) Rheumatoid Arthritis |
| 108 Chest/Sternum/Posterior Trunk | (61) Chest Wall Reconstruction + (63) Posterior Trunk Reconstruction |
| 109 Abdominal Wall | (62) Abdominal Wall Reconstruction |
| 110 Lower Extremity/Foot/Ankle | (67) Lower Extremity Reconstruction + (68) Foot Ulcers |
| 112 Pressure Injury | (66) Pressure Sores |

**No confident single Janis match (leave un-cross-tagged, or add by hand after checking the source):** Grabb 01 Fundamental Principles, 75 Liposuction/Abdominoplasty/Belt Lipectomy.
**Michigan Manual:** no reliable topic→chapter map exists yet (the deck's Michigan field is almost always empty and there is no Michigan TOC). Add Michigan cross-tags only from a verified source, not by guessing.
