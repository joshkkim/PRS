# S2 — Manifest verification (2026-10-31)

> **Correction found in S5 (same day): chapters 35, 87 and 92 are NOT fully imported.** Their 2026-10-26 builds (figure reruns: 18 Neligan V6-8 crops, 7 generated diagrams, cross-tags) changed 89 notes that are older in your copy than in the working collection: 68 tagged ch 87, 15 ch 78, 4 ch 92, 2 ch 35. The 25 image files they use are not in your Anki media (checked against `collection.media.db2`) and nowhere in your folders, and `Cards/packages/` had been cleared. The first pass missed this because it only looked for notes still in their pre-chapter state. These three chapters are marked not verified, their logs are back in `updates/`, and the GUIDs and file names are in `maintenance/S2_unimported_oct26.json`. They need a rebuild (re-crop the figures and regenerate the diagrams, then `upd.py build`). The table below is the first pass; the manifest's "Verified" column is the corrected one.

Source: user copy saved 2026-10-31 05:18 CT. A note counts as **reviewed** for a chapter when it is one of that chapter run's new cards, one of the notes the run changed, or it already existed when the run's last build was made (every run reads all of the chapter's notes with `upd.py existing`). A chapter's **packages are imported** when every new card of its plan is in the user copy and none of the notes it changed is still in its pre-chapter state.

| Ch | Run | Date | Notes tagged | Reviewed | Not reviewed | New cards in copy | Changed notes: current / differs* / pre-chapter | Verified | Log |
|---|---|---|---|---|---|---|---|---|---|
| 10 | DONE | 2026-10-19 | 241 | 241 | 0 | 21 of 21 | 227 / 1 / 0 | yes | archived (ch010) |
| 1 | DONE | 2026-10-04 | 53 | 53 | 0 | 40 of 40 | 15 / 0 / 0 | yes | archived (ch001) |
| 2 | DONE | 2026-10-20 | 129 | 129 | 0 | 121 of 121 | 143 / 17 / 0 | yes | archived (ch002) |
| 5 | DONE | 2026-10-28 | 65 | 65 | 0 | 46 of 46 | 21 / 0 / 0 | yes | archived (ch005) |
| 6 | DONE | 2026-10-08 | 134 | 130 | 4 | 58 of 58 | 72 / 1 / 0 | NO | kept (ch006) |
| 7 | DONE | 2026-10-04 | 159 | 159 | 0 | 42 of 42 | 49 / 0 / 0 | yes | archived (ch007) |
| 8 | DONE | 2026-10-04 | 95 | 95 | 0 | 8 of 8 | 6 / 0 / 0 | yes | archived (ch008) |
| 11 | DONE | 2026-10-21 | 89 | 89 | 0 | 83 of 83 | 6 / 1 / 0 | yes | archived (ch011) |
| 12 | MERGED into 21 | 2026-10-04 | 17 | 17 | 0 | 61 of 61 | 30 / 0 / 0 | yes | archived (ch021) |
| 19 | DONE | 2026-10-22 | 77 | 77 | 0 | 73 of 73 | 10 / 0 / 0 | yes | archived (ch019) |
| 21 | DONE | 2026-10-28 | 89 | 89 | 0 | 61 of 61 | 30 / 0 / 0 | yes | archived (ch021) |
| 22 | DONE | 2026-10-24 | 209 | 209 | 0 | 163 of 163 | 44 / 3 / 0 | yes | archived (ch022) |
| 26 | DONE | 2026-10-26 | 113 | 113 | 0 | 45 of 45 | 69 / 0 / 0 | yes | archived (ch026) |
| 35 | DONE | 2026-10-26 | 319 | 319 | 0 | 173 of 173 | 142 / 6 / 0 | yes | archived (ch035) |
| 63 | DONE | 2026-10-04 | 113 | 113 | 0 | 37 of 37 | 24 / 0 / 0 | yes | archived (ch063) |
| 66 | DONE | 2026-10-04 | 43 | 43 | 0 | 40 of 40 | 1 / 0 / 0 | yes | archived (ch066) |
| 67 | DONE | 2026-10-04 | 54 | 54 | 0 | 23 of 23 | 15 / 0 / 0 | yes | archived (ch067) |
| 68 | DONE | 2026-10-04 | 57 | 57 | 0 | 28 of 28 | 5 / 0 / 0 | yes | archived (ch068) |
| 71 | DONE | 2026-10-04 | 57 | 57 | 0 | 44 of 44 | 11 / 0 / 0 | yes | archived (ch071) |
| 75 | DONE | 2026-10-22 | 116 | 116 | 0 | 68 of 68 | 43 / 6 / 0 | yes | archived (ch075) |
| 105 | DONE | 2026-10-26 | 73 | 73 | 0 | 63 of 63 | 7 / 2 / 0 | yes | archived (ch105) |
| 108 | DONE | 2026-10-31 | 67 | 67 | 0 | 54 of 54 | 71 / 2 / 0 | yes | archived (ch108) |
| 110 | DONE | 2026-10-28 | 84 | 84 | 0 | 66 of 66 | 26 / 1 / 0 | yes | archived (ch110) |
| 112 | DONE | 2026-10-13 | 467 | 467 | 0 | 467 of 467 | 2 / 0 / 0 | yes | archived (ch112) |
| 3 | DONE | 2026-10-14 | 189 | 189 | 0 | 24 of 24 | 170 / 6 / 0 | yes | archived (ch003) |
| 4 | DONE | 2026-10-10 | 331 | 331 | 0 | 22 of 22 | 355 / 0 / 0 | yes | archived (ch004) |
| 9 | DONE | 2026-10-09 | 302 | 302 | 0 | 4 of 4 | 297 / 0 / 0 | yes | archived (ch009) |
| 17 | DONE | 2026-10-09 | 293 | 293 | 0 | 33 of 33 | 479 / 7 / 0 | yes | archived (ch017) |
| 49 | DONE | 2026-10-10 | 223 | 223 | 0 | 4 of 4 | 223 / 0 / 0 | yes | archived (ch049) |
| 62 | DONE | 2026-10-22 | 175 | 175 | 0 | 109 of 109 | 85 / 0 / 0 | yes | archived (ch062) |
| 72 | DONE | 2026-10-20 | 82 | 82 | 0 | 3 of 3 | 79 / 0 / 0 | yes | archived (ch072) |
| 78 | DONE | 2026-10-23 | 294 | 294 | 0 | 195 of 195 | 123 / 24 / 0 | yes | archived (ch078) |
| 80 | DONE | 2026-10-25 | 243 | 239 | 4 | 60 of 60 | 162 / 18 / 0 | NO | kept (ch080) |
| 86 | DONE | 2026-10-19 | 240 | 240 | 0 | 110 of 110 | 130 / 0 / 0 | yes | archived (ch086) |
| 87 | DONE | 2026-10-26 | 155 | 155 | 0 | 18 of 18 | 86 / 64 / 0 | yes | archived (ch087) |
| 92 | DONE | 2026-10-26 | 182 | 182 | 0 | 91 of 91 | 99 / 20 / 0 | yes | archived (ch092) |
| 109 | DONE | 2026-10-09 | 200 | 200 | 0 | 72 of 72 | 126 / 0 / 0 | yes | archived (ch109) |
| 88 | DONE | 2026-10-23 | 165 | 165 | 0 | 165 of 165 | 13 / 3 / 0 | yes | archived (ch088) |
| 113 | DONE | 2026-10-25 | 98 | 98 | 0 | 0 of 0 | 79 / 1 / 0 | yes | archived (ch113) |

\* *differs*: the note in the user copy is not byte-identical to the working collection but is not in its pre-chapter state either. Inspected: Anki renamed a media file on import because a different file of the same name was already in the media folder (e.g. `Neligan_V1_chV1-15_fig15.3-c6068d93….png`), Anki normalized table HTML (`<tbody>`), or the note was edited after import. None is an un-imported change. The working collection is re-seeded from the user copy in S5 so later builds start from the renamed files.

## Notes not reviewed by their chapter's run

### Ch 6
- `IqP|WVr}U0` (created 2026-10-26 07:12 UTC) Cancellous bone grafts are {{c1::porous::porous/nonporous}}.
- `bZ2zD,z^>G` (created 2026-10-26 07:13 UTC) Cortical bone grafts are {{c1::nonporous::porous/nonporous}}.
- `Bvg-byvVz9` (created 2026-10-26 07:13 UTC) Cancellous bone grafts are {{c1::lamellar::lamellar/trabecular}}.
- `r&:wHVByy?` (created 2026-10-26 07:15 UTC) Cancellous bone grafts are {{c1::trabecular::lamellar/trabecular}}.

### Ch 80
- `GfalKG%x7_` (created 2026-10-27 02:41 UTC) The hand subfascial spaces include the {{c1::dorsal aponeurotic space}}, {{c1::thenar space}}, {{c1::midpalmar space}}, {{c1::hypothenar spa
- `z#&<5=IW(N` (created 2026-10-27 03:50 UTC) Type {{c1::II}} necrotizing fasciitis is {{c2::monomicrobial}}, typically {{c2::group A streptococcus}}.
- `z2CLh}[JaX` (created 2026-10-27 03:50 UTC) Type {{c1::III}} necrotizing fasciitis is {{c2:: Vibrio vulnificas }}.
- `P,wF#6[Z3#` (created 2026-10-27 03:50 UTC) Type {{c1::IV}} necrotizing fasciitis is {{c2:: fungal }}.

These are cards written in Anki after the chapter's run. They stay in the chapter and are picked up by its next update run; the chapter's per-card log stays in `updates/` until then.

## Chapters with cards that were not in the manifest

- **23** Cleft Lip and Palate: Embryology and Genetics — 35 notes, no run. Added PENDING.
- **70** Management of Breast Cancer–Related Lymphedema — 81 notes, no run. Added PENDING.
- **113** Pressure Injury Management and Reconstruction — 98 notes. It has a recorded run (the pressure-injury run first filed under the ch 112 slot, then the 2026-10-25 run, 80 notes updated) but no manifest row. Added with its recorded status DONE; verified.

Chapters added in S3 (untagged notes whose chapter has no row) are added PENDING, priority HIGH.

## Per-card logs archived

`updates/chNNN_changes.md` moved to `updates/_archive/` for the verified chapter logs (36 moved, then ch 35, 87 and 92 moved back after the correction above: 33 archived) (ch 12's cards are covered by the ch 21 log). Kept in `updates/`: ch006, ch080, ch035, ch087, ch092. The manifest rows, `CHAPTER_STATUS.json` and the `UPDATE_QUEUE_LOG.md` summaries are unchanged.
