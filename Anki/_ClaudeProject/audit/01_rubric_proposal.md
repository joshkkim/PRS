# Card remediation — sample diff and proposed rubric
_2026-09-06 · working on the profile copy at `Documents/Anki/joshkikm` (3,942 `!Plastic Surgery` notes)_

## 1. Who wrote what (needs your confirmation)

Note ids are creation timestamps, so authorship falls out cleanly:

| Group | Notes | How identified | Treatment |
|---|---|---|---|
| **Hand-written (reference standard)** | 1,304 (1,217 text cards + 87 instrument-ID cards) | Imported in one batch 2026-07-06 03:01; Anki-native GUIDs (contain `!$%&` etc.) | Left alone |
| **Earlier AI imports (June, pre-STATUS)** | 634 | Same 07-06 batch but base64-only GUIDs, clustered in ch 080 (120), 078 (104), 072 (103), 109 (93), 092 (92), 062 (68), 010 (10); stems carry `[Grabb Ch. NN]`, "Set expectations:", "(Grabb Table 80.1)" | **Propose: audit as AI** — style is unmistakably machine (stem median 151 chars, 27% parentheticals, 13% semicolons). Confirm? |
| **STATUS-tracked AI runs** | 2,004 | ch 080 (162, Jul 8), 086+087 (259, Jul 11), 026 (22, Jul 23 — not in CHAPTER_STATUS), 049 (256), 017 (513), 003 (190), 004+009 (596) | Audit |
| **Your notes AI updated in place** | 85 (28 ch004, 20 ch009, 18 ch086, 3 ch003, 16 ch017 retag) | GUIDs in the `*_updates*` TSVs | Audit AI-added fields only (per your answer) |

Audit set if the 634 are included: **2,638 notes**. Every `<img>` in the collection resolves to a file in `collection.media` (0 missing across 2,409 references), so the figure work is placement, not repair.

## 2. What the diff actually shows (100 hand vs 100 AI, then confirmed on the full sets)

Numbers are % of notes unless stated. "Hand" = your 1,217 text cards; "AI" = 2,004 run cards.

### 2a. Shape
| Measure | Hand | AI | Read |
|---|---|---|---|
| Stem length median / p90 / p95 | **109 / 161 / 180** chars | 128 / 162 / 169 | AI stems are ~20% longer at the median; your ceiling is real (p90 = 161) |
| Stem words median | 14 | 17 | |
| Cloze answer, median words | **2** | 1 | You cloze the *phrase* ("{{c1::junction of the defect and expanded tissue}}", "{{c1::soft, non-chew diet for 4 to 6 weeks}}"); AI clozes one word out of a phrase ("{{c1::minimal}} subcutaneous undermining") |
| Answer ≥4 words | 18.5% | 6.2% | same |
| Cloze hint present | **13.0%** | 0.9% | You use `::medial/lateral`, `::symptom`, `::treatment`, `::age`, `::eponymous`; AI almost never |
| Parallel items on one index | 18.6% | 10.6% | |
| Stem starts with the cloze (definition cards: "{{c1::Choke}} vessels mediate…") | 20.4% | 12.0% | |
| Cloze indices not in reading order (c2 before c1) | 9.9% | 0.1% | You number by what matters, AI numbers left-to-right. Not a defect — just a fingerprint; no rule proposed |

### 2b. Voice — the concrete tells
1. **Source-attribution stems** (AI 5.3%, hand 0.3%): "Janis reports {{c1::30% to 50%}} of BCCs recur…", "Michigan calls nodular melanoma the {{c1::most aggressive}} type", "Grabb lists HPV subtypes…", "In-service data show…". You never name the book in the stem; the book lives in the source column and the tag.
2. **Explanatory tail after the fact** (AI 7.5%, hand 3.0%): "…requires {{c1::minimal}} undermining, *because wide undermining would compromise flap perfusion*", "…{{c1::3 to 6 weeks}} after formation, *when it ossifies*", "…as discovered by {{c1::Ponten}} in {{c2::1981}}". Yours stop at the fact.
3. **Hedges** (AI 11.5% — but hand 12.7%): you hedge too ("Minimally displaced mandibular fractures *may* be treated with…"). So the rule is not "no hedges"; it is *no hedge the source does not make*. Applied by comparing to the Grabb field / TSV source column, not mechanically.
4. **Semicolons / parentheticals** (AI 2.2% / 8.7%; earlier-AI 12.9% / 27.1%; hand 0.4% / 3.6%): "Donor site selection should consider ease of intraoperative access; positional changes should be avoided." "…{{c1::glabellar}} (a vasodilator)…". You fold clarifiers into a hint or drop them.
5. **Meta-qualifiers**: "The *reported* incidence…", "*most constantly defined* as…", "*Some surgeons argue*…", "*There is no evidence that*…". Hand: none.
6. **Extra register** — the single loudest tell:
   | | Hand | AI |
   |---|---|---|
   | Extra median words | **6.5** | 16 |
   | Ends with a period | 10% | 84% |
   | Contains a URL | **74%** | 0.6% |
   Yours: "taking too much, taking too little", "Wheelchair-bound", "Thus require treatment", "Gillies Keen https://…", flap fact-sheets ("Tissue: … Innervation: … Blood Supply: …"), pasted tables. AI: "Marked in the Michigan Manual as a common in-service examination topic.", "A paraneoplastic phenomenon — classic board association.", "[Board recall] This exact number is a repeated in-service item.", "In-service rationale: the American College of Obstetricians…" (60+ words).
7. **Images**: **78% of your cards carry an image** (555 in Extra, 475 in the Grabb field — textbook screenshots, web diagrams); 6.7% of AI cards do. This is the biggest structural difference between the two sets and it is not a voice issue at all.
8. **Trivia**: "The AJCC updated melanoma classification to the {{c1::eighth}} edition in {{c2::2017}}", "{{c1::Jacobs}}, Rippey, and Altini (1982) described…", "Over a 10-year period at one center, MRSA risk increased {{c1::41%}} each year", "The {{c1::Canadian}} system adds the word {{c2::artery}}…". No hand equivalent.
9. **Guessable clozes**: "Spitz nevus looks like melanoma even under a microscope but {{c1::does not metastasize}}" (the "but" gives it away), "A {{c1::bilobed}} flap is used when donor site closure of a single *lobe*…", "Perforator flaps leave the donor muscle intact with preserved {{c1::innervation}} and {{c1::vascular supply}}".
10. **Ranges**: you write "4 to 6 weeks" (24×) or "20-40%" (16×, plain hyphen) — en dash once in 1,217 cards. §11.4 mandates the en dash, so the instructions are pushing new cards *away* from your style.
11. **Expansion inside the cloze**: "{{c1::deep inferior epigastric perforator (DIEP)}} and {{c1::anterolateral thigh (ALT)}} flaps" — you expand in the stem ("In a deep inferior epigastric perforator (DIEP) flap, …") and cloze the short thing.
12. Not a tell after all: topic-anchored openers ("In a DIEP, …", "For a breast reduction, …") — 16% in both. Keep them. Em dashes — 0.1% in AI stems; fine. Oxford lists of three — 7.7% AI vs 4.8% hand; mild, handled by the one-fact rule rather than a phrasing ban.

## 3. Proposed rubric (pass/fail per card)

**A. Voice** (edit in place)
- A1 Stem names no source book and no exam ("Janis reports", "In-service data show", "Grabb lists"). FAIL → strip; if two books disagree the pair goes to Extra as `[GRABB: x; JANIS: y]` (existing §6 rule).
- A2 Stem ends at the fact: no trailing `, because/which/thereby/allowing/so that/as …` clause unless the clause *is* the tested fact. FAIL → cut the tail (to Extra as a fragment only if it is a distinct testable idea worth keeping — then it becomes its own card).
- A3 No hedge the source does not make. Checked against the note's Grabb/Janis/Michigan field or the archival TSV source column. FAIL → delete the hedge.
- A4 No semicolons; no parenthetical of ≥4 characters in the stem unless it is the cloze hint. FAIL → split, hint, or drop.
- A5 No meta-qualifier ("reported", "some surgeons", "there is no evidence", "most constantly"). FAIL → state the fact, or Proposed.Delete if the qualifier was the only content.
- A6 Terminology: one name per structure within a chapter, matching the name your existing cards use for it (e.g., "inframammary fold (IMF)" then "IMF"; "posterior interosseous nerve (PIN)"). Applied per chapter from a term list I build from your cards first.

**B. Clutter / atomicity**
- B1 **Stem ≤ 160 characters** (your p90 = 161). Target median ~110. FAIL → split or trim. Split only when each half still stands alone; otherwise trim.
- B2 ≤ 3 cloze indices; a card whose indices test *independent* facts is split; parallel members of one list share one index.
- B3 Answer = the fact phrase, ≤ 8 words (your p90 = 42 chars). Never a connective, and never a single adjective lifted out of a longer phrase when the phrase is the fact.
- B4 Not guessable from the stem's own wording (a restated definition, a "but/whereas" that implies the answer, a plural that gives the count). FAIL → re-cloze or rewrite.
- B5 Abbreviation expanded in the stem, clozed short: "In a deep inferior epigastric perforator (DIEP) flap, …". FAIL if the expansion sits inside the cloze.
- B6 Trivia: publication years and edition numbers (unless `Landmark.Studies`-tagged, where the *author* is clozed), single-institution statistics, nomenclature history, sentences whose only content is "there is little consensus". FAIL → suspend + `!!PSU::Proposed.Delete`.
- B7 Redundancy: same tested fact as another card in the same deck/tag, or a rephrase. FAIL → keep the better card (prefer one with a figure / your own), suspend the other + `Proposed.Delete`, merge any unique Extra/source content into the keeper.

**C. Extra**
- C1 Fragments, not sentences: `term: fragment`, one per `<br>` line; ≤ ~15 words per line. FAIL → compress.
- C2 No narration about exams or books ("Board answer:", "In-service rationale:", "classic board association", "Michigan agrees", "[Board recall] …"). The `Board.Recall` tag carries that; the rationale's *fact* stays as a fragment or becomes its own card (§8c). FAIL → rewrite/remove.
- C3 Discrepancy notes keep the existing `[GRABB: x; JANIS: y — use Grabb for boards]` form (your rule, your cards have it).

**D. Figures**
- D1 A card in any of these categories must carry a figure or table: named anatomy or spatial relationship (walls, compartments, zones, arcs, courses), flap territory/pedicle/angiosome, classification scheme with ≥3 grades, radiographic sign or measurement line, incision/approach geometry, staged algorithm. FAIL → propagate an existing crop or one of your own screenshots on the same structure (searched by term across your cards); if none exists, tag `!!PSU::Needs.Figure` and list it.
- D2 Every `<img>` has `style="width: Npx;"`, sits on its own line after a `Figure X.X. Caption.` line, in the column of its source book; the same image never appears twice on one note.

**E. Formatting (mechanical)**
- E1 Ranges: "3 to 5 weeks" for worded ranges, "20-40%" (plain hyphen) for numeric; retire the en dash. **(Your call — see Q3.)**
- E2 Units spaced ("5 mm"), percent unspaced, terminal period on every stem, sentence case, no "&", Roman numerals for named grades.
- E3 Tags: 3-digit chapter numbers, one primary Grabb tag, cross-tags only for books actually cited on the note, `Board.Recall`/`Landmark.Studies`/`Needs.Review` functional tags preserved.
- E4 Resource fields: prose ends with `[Book Ch. NN]`; image/table-only fields carry no token; captions `Figure X. Caption.`

**F. Accuracy guard (overrides everything)**
- F1 Any rewrite must be checkable against the note's own source field or the TSV source column. If the stem asserts something neither supports, I do not "fix" it — I tag `!!PSU::Needs.Review::<Topic>` with a one-line `[VERIFY: …]`.
- F2 Numbers are copied, never normalized in value.

## 4. How many AI cards fail the mechanical criteria today (2,638-note set)
| Criterion | Fail | % |
|---|---|---|
| A1 source-attribution stem | 107 | 4.1 |
| A3 hedge word present (pre-check; needs source comparison) | 302 | 11.4 |
| A4 semicolon / parenthetical | 127 / 346 | 4.8 / 13.1 |
| A5 meta-qualifier | 44 | 1.7 |
| B1 stem >160 chars | **464** | 17.6 |
| B2 >3 indices | 10 | 0.4 |
| B3 answer >8 words | 11 | 0.4 |
| B5 expansion inside cloze | 35 | 1.3 |
| C1/C2 Extra narration / long sentences | 46 / 76 | 1.7 / 2.9 |
| D1 no image on the note at all | **2,385** | 90.4 |
| E1 en-dash range | 30 | 1.1 |
| E3 unpadded tag | 0 | 0 |
Criteria A2, A3 (properly), A6, B4, B6, B7, D1 (category), F1 are judgment calls — I read every card for those; the counters above only find the mechanical subset.

## 5. Pilot proposal
**Chapter 003 Management of Scars** (190 notes + 3 updated): mid-sized, has 3 crops and 5 tables already staged, and a known list of `Needs.Review` conflicts to exercise F1. Alternative if you'd rather see the biggest gain first: ch 080 (120 earlier-AI + 162 run notes, the two styles side by side).

## 6. Questions
- Q1 Include the 634 earlier-AI notes in the audit set? (Recommended yes.)
- Q2 ch 026 (22 craniosynostosis notes, not in CHAPTER_STATUS) — treat as AI and add it to STATUS?
- Q3 Ranges: normalize to "3 to 5 weeks" / "20-40%" (your usage) and retire the en dash rule in §11.4?
- Q4 In-service rationales currently pasted into Extra as paragraphs: compress to a fragment in Extra (recommended), or move them to the `Missed Questions` hint field?
- Q5 Suspend threshold for B6 trivia: suspend anything I judge non-testable on PSITE/boards, or only the four categories named above?
