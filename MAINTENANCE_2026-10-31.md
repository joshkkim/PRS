# Collection maintenance run — 2026-10-31

_Resumable. Each segment writes its outputs to `_ClaudeProject/maintenance/` and flips its line below to DONE. To resume, say **"resume the 2026-10-31 maintenance run"**: read this file, skip DONE segments, continue the first one that is not DONE. Scripts: `scripts/maint.py <segment>` (idempotent; re-running a segment overwrites its own outputs only)._

**Source:** `joshkikm/collection.anki2`, saved 2026-10-31 05:18 CT; Kim confirmed it is current. Never written.
**Backups:** `backups/2026-10-31/` (user copy, working collection, manifests, rulebook, CHAPTER_STATUS.json, chapter_scopes.json, upd.py), sha1 checked.
**Delivery:** tag changes go into the working collection and ship as one tags-only package `Cards/packages/maint_2026-10-31_tags.apkg`. Nothing is deleted, merged or suspended in this run.

## Decisions (Kim, 2026-10-31)
- Scope = every note of the `!Plastic Surgery` note type, wherever its cards sit. Netter and AnatoKing image-occlusion subdecks are out of scope for chapter tags and the duplicate search.
- Imports never create a deck: every package puts its cards in `!Plastic Surgery`. Found in S5: the chapter decks are Kim's filtered study decks (every card's home deck is already `!Plastic Surgery`), so nothing is to be moved; the extra decks came from exporting cards that sat in filtered decks, and the build now returns them to their home deck before export.
- A chapter that checks out fully (every tagged note reviewed by its run, package imported) has its per-card log `updates/chNNN_changes.md` moved to `updates/_archive/`. Manifest rows and UPDATE_QUEUE_LOG summaries stay.
- Neligan: tag every note by topic with its Neligan 5e chapter(s); a per-note log lists the Neligan figures not yet on the note.
- Untagged notes: notes already updated by a chapter run are tagged from that run without re-review; the rest are read and assigned. A chapter not in the manifest is added PENDING, priority HIGH.
- Duplicates: list only, grouped by chapter, with keep / merge / delete recommendations. Wait for Kim's approval.

## Segments
| Seg | What | Status | Output |
|---|---|---|---|
| S0 | Back up | DONE 2026-10-31 | backups/2026-10-31/ |
| S1 | Import behavior: packages forced into `!Plastic Surgery`; rulebook deck rule | DONE: upd.py export moves cards into !Plastic Surgery, test import reports new_decks; Card Instructions v16 §1, §U.4 | scripts/upd.py, Card Instructions.md |
| S2 | Manifest verification; add missing chapters; archive logs of verified chapters | DONE 2026-10-31: 33 of 38 verified (6, 80: 4 newer hand-written cards each; 35, 87, 92: Oct 26 builds not in the copy, 89 notes / 25 images, rebuild needed); added 23, 70 PENDING and 113 (DONE, row missing); 33 logs archived | maintenance/S2_manifest_verification.md |
| S3 | Grabb chapter tags for untagged notes | DONE 2026-10-31 (assignments decided; tags are written in S5): 513 of 653 notes filed (372 from their run, 141 read); 140 instrument cards get `Topics::Surgical.Instruments`, no Grabb chapter; ch 40 added PENDING HIGH | maintenance/S3_untagged_assignments.tsv |
| S3b | Neligan documents, tags, figure log | DONE 2026-10-31 (tags decided; written in S5): NELIGAN_TOC/CROSSWALK/FIGURE_REFERENCE/FIGURE_LOG.md, figures/neligan_crosswalk.json, 22 Neligan chapters added to chapter_scopes.json, Card Instructions v16 §5.1 | maintenance/S3b_neligan_tags.json, S3b_neligan_note_log.tsv |
| S4 | Duplicate list | DONE 2026-10-31: 29 groups / 59 notes (4 delete, 22 merge, 2 keep, 1 fix); WAITING FOR KIM'S APPROVAL, nothing changed | maintenance/S4_duplicates.md, .tsv |
| S6 | Kim's second request: delete the duplicates (approved), tag naming standard (title case, concise, (008.04) numbers) for all books, bone card fix | DONE 2026-10-31 as `scripts/anki_console_2026-10-31.py` + `maintenance/S6_console_data.json`, tested on the user copy and on the copy with the first package; WAITING FOR KIM TO RUN IT IN ANKI. Supersedes the first tags package. | scripts/tagnames.py |
| S5 | Tags package, test import, report | DONE 2026-10-31: 6,548 notes, tags only; test import 0 new / 6,548 updated / 0 dup / 0 conflict / no new deck / no field, deck or tag lost; 2 leech notes held back; work/ re-seeded from the user copy + tags | Cards/packages/maint_2026-10-31_tags.apkg |

## Open after this run (updated after S6)
1. **Kim:** in Anki, Tools > Debug Console. Paste the dry-run line, check the five counts, then paste the apply line (both in the script's header and in the chat). It makes its own backup first. **Do not import** `maint_2026-10-31_tags.apkg`: the script does everything it did (including the two leech notes) and more; the package was moved to `_ClaudeProject/work/superseded/`.
2. After it runs: Tools > Check Database. Your filtered decks keep their cards; their searches now use the new tag names.
3. **Rebuild ch 87, 92, 35:** their Oct 26 figure-rerun builds (89 notes, 25 images) are not in the collection and the files are gone (`maintenance/S2_unimported_oct26.json`). The figures must be re-cropped and the generated diagrams re-made before `upd.py build`.
4. Review the 141 notes filed into chapters on 2026-10-31 that no update run has read (chapter manifest "Verified" column) and chapter 40 (HIGH), 23 and 70 in their update runs.
5. Next time Kim copies `collection.anki2` to `Documents/Anki/joshkikm/`, re-seed the working collection from it (it already holds the expected post-script state, built from this morning's copy).
