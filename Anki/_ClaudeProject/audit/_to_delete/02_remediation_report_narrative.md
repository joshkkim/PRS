# AI-card audit and remediation — final report (2026-09-06)

All changes were applied **to the working copy** of the profile at `~/Documents/Anki/joshkikm/collection.anki2` (the protected `Anki2` folder could not be shared). Nothing was deleted. No new media files were added — only crops already in `collection.media` were propagated. To carry the work into the live profile, either quit Anki and copy `collection.anki2` over the live one, or replay the 14 `audit/chNNN_remediation.tsv` files (`anki_tools.py import --apply`) and 14 `chNNN_suspend.txt` lists (`anki_tools.py suspend --tag "!!PSU::Proposed.Delete" --apply`) onto a fresh copy; both are idempotent by GUID. Then run Tools → Check Database, Tools → Check Media, and **Tools → Empty Cards** (11 ch062 notes lost cloze indices, listed below).

## Scope and what was left alone

- **Audited: 2,580 notes** in 14 chapters — the 2,004 notes written by the July–September chapter runs (ch 003, 017, 009, 004, 049, 080, 087, 086, 026) plus the 576 June-import notes that carry `[Book Ch. N]` citation tokens (ch 080 earlier batch, 078, 072, 109, 092, 062). Membership came from the archival TSVs / GUID lists, not from chapter tags.
- **Reference standard, never edited: 1,347 hand-written notes.** 1,304 with Anki-native GUIDs from the 2026-07-06 import, 6 written by hand after that date (`MyiJ]p65yb`, `ow&*L/O!lo`, `bqp8#kXIJR`, `QfI,;[5f:K`, `v:3m?^J`lY`, `p9X,Jpf)-w`), and **37 notes that the base64-GUID heuristic had wrongly classed as AI** (10 tissue-expansion notes under Grabb (010) and 27 scattered under (006)/(007)/(035)/(063)/(022)/(012)/(075)/(112)/(004)/(005)/(067)/(108)). Those 37 have pasted screenshots with source links, the user's `<u>` habit and typos, and no citation token in any resource field — they are yours. They were removed from the audit set before any edit; nothing was written to them.
- **Hand-written notes that AI runs had updated in place** (18 in ch086, 20 in ch009, 28 in ch004, 3 in ch003): only the AI-added resource fields were inspected; none needed changes beyond what the earlier chapters already recorded.

## Headline numbers

| | Count |
|---|---|
| Notes audited | 2,580 |
| Edited (stem, Extra, tags or figure) | 1,158 |
| Normalized only (range form, terminal period) | 44 |
| Left alone (passed the rubric as written) | 1,082 |
| Suspended + `!!PSU::Proposed.Delete` | 296 (151 duplicates, 134 trivia, 11 other) |
| Split | 0 — no new notes were created (ground rule); over-long stems were trimmed or the qualifier moved to Extra instead |
| Merged | 26 keeper notes absorbed a unique Extra detail, figure or tag from a duplicate before the duplicate was suspended (ch080: 7, ch072: 5, ch049: 4, ch004: 3, others: 7); the other duplicates added nothing the keeper lacked |
| Figure placements added (existing crops propagated) | 164 |
| `!!PSU::Needs.Figure::<Topic>` (no crop exists) | 69 (Hand 48, Craniofacial 12, Scars 4, Skin 2, Peripheral.Nerve 3) |
| `!!PSU::Needs.Review` notes in the audited set | 64 (60 new flags from this pass — 22 of them the unsourced ch026 notes — and 4 pre-existing run flags kept) |

Edit reasons across the 1,202 edited/normalized notes (a note can carry several): Extra rewritten to fragments 240+ · stems over 160 characters 213 · duplicates 151 · trivia 134 · figure added or flagged 126 · book/author named in the stem 124 · landmark authorship cards 103 · narration in Extra 100 · semicolons/parentheticals 52+ · en-dash ranges 15 · guessable clozes 10.

## Criteria that were not mechanically applicable (judgment calls)

- **A2 explanatory tail, A3 hedges, A6 terminology, B4 guessability, B6 trivia, B7 duplicate, D1 figure category, F1 accuracy** were read card by card; the counters only find the mechanical subset (length, indices, punctuation, symbols).
- **B2 ≤ 3 cloze indices** could not be satisfied without removing indices on 11 dense ch062 notes (4–6 clozes each). Those were reduced anyway; the orphaned card templates are now empty and need **Tools → Empty Cards** once: `WjNXWnNJRI`, `nQJfm6cRYT`, `wzfThRBqmF`, `TmEUqUbFQ0`, `n4EQBuFpbI`, `TtxZvGBrPq`, `xZw39GRsG0`, `MgbMZHuCb2`, `omLCbd72g7`, `WJIE9T4Rce`, `7SRqpDmvtC`. Every other chapter kept its index set intact.
- **D1 figures** could only be propagated where a crop already existed. No crops exist for Grabb ch 86, 87, 92 (or Janis 73–76, 82) or for the ch026 craniometric points, so those cards carry `Needs.Figure` tags rather than images. The 20 `[FIGURE — manual crop]` placeholders in ch078/ch092 source fields were removed (ch078: replaced by the real crop; ch092: tagged).
- **§8b landmark cards:** authorship-only cards were suspended only when the finding is carded elsewhere (the reason names the keeper GUID); cards holding a unique finding were re-clozed on the finding with the author as plain text.
- **F1 unsupported cards:** the 22 fontanelle/craniometric notes in ch026 (added 2026-07-22) have no source text in any field, so they received only mechanical fixes and a `Needs.Review` tag; nothing was rewritten from memory. Three ch062 `Board.Recall` split cards and two ch062 landmark cards are in the same state.

## Verification run after the last apply

All 2,580 audited notes re-read from the collection: 0 stems over 160 rendered characters among edited notes, 0 notes with more than 3 indices, 0 `<img>` references to files missing from `collection.media`, 0 placeholders left, first-field checksums match Anki's algorithm on every edited note, and all 296 suspended notes have every card at `queue = -1` with the `Proposed.Delete` tag. Per-chapter `remediation` blocks are in `CHAPTER_STATUS.json`; the full before/after tables are `audit/chNNN_before_after.md`.

