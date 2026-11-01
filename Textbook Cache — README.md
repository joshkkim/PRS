# Textbook Cache — README

Rebuilt 2026-09-28. Every textbook PDF in `Texts/` (including `Ι Repository/`) is pre-extracted to plain text so a run never has to re-run `pdftotext` on a 1–4k-page PDF, and every book has a chapter map with **PDF page ranges**.

## What exists

| Thing | Where |
|---|---|
| Book registry (slug → PDF, title, edition, citation name, map file) | `_ClaudeProject/scripts/books.json` |
| Page-marked text, one file per book | `Texts/_work/<slug>.txt` — each page begins with a line `<<p.N>>` |
| Cache freshness record | `Texts/_work/cache_manifest.json` (PDF size + mtime per book) |
| Chapter maps | `_ClaudeProject/*_toc.json` |
| Lookup tool | `_ClaudeProject/scripts/texts.py` |
| Rebuild tools | `scripts/build_text_cache.py`, `scripts/build_toc_maps.py`, `scripts/verify_toc_maps.py` |

**Page numbers are PDF pages** (what `pdftotext -f/-l`, Preview and the `<<p.N>>` markers use), not the printed folio in the book's margin.

## Books

| Slug | Book | Map | Chapter keys |
|---|---|---|---|
| `grabb9` | Grabb & Smith 9th | `grabb_toc.json` | `1`–`115` |
| `greens8` | Green's Operative Hand Surgery 8th | `greens_toc.json` | `1`–`60` |
| `janis3` | Essentials of Plastic Surgery (Janis) 3rd | `janis_toc.json` | `1`–`127` |
| `neligan5_1` … `neligan5_6` | Neligan Plastic Surgery 5th, Vols 1–6 | `neligan_toc.json` | `V<vol>-<ch>`; split chapters `V2-8.3` |
| `flaps2` | Flaps and Reconstructive Surgery (Wei & Mardini) 2nd | `flaps_recon_toc.json` | `1`–`68` |
| `optech3` | Operative Techniques in Plastic Surgery (Chung) 3rd | `operative_technique_toc.json` | `P<part>-<nn>` |
| `netter7` | Netter Atlas 7th | `netter7_toc.json` | plate numbers (`100`, bonus plates `BP1`) |
| `netter8` | Netter Atlas 8th | `netter8_toc.json` | regions only (`R1`–`R8`; the PDF has no plate bookmarks) |
| `michigan2` | Michigan Manual 2nd | `michigan_manual_toc.json` | `1`–`59` |
| `dallas4` | Dallas Rhinoplasty 4th | `dallas_rhinoplasty_toc.json` | `1`–`68` |
| `ellis3` | Ellis, Surgical Approaches to the Facial Skeleton 3rd | `ellis_facial_skeleton_toc.json` | `1`–`14` |
| `primus` | Primus Manus | `primus_manus_toc.json` | `1`–`6`, appendices `7`–`9` |
| `prs_essentials` | PRS Essentials | `prs_essentials_toc.json` | `1`–`26` |
| `review_prs` | Review of Plastic Surgery | `review_of_prs_toc.json` | `1`–`31` |
| `grabb8` | Grabb & Smith 8th | `grabb_smith_8th_toc.json` | `1`–`100` |
| `smartphrases` | Service SmartPhrases (dot phrases) | — | phrase names |

Map entries keep their old `part` and `title` fields and add `book`, `start`, `end` (PDF pages). Chapter numbers come from each PDF's own bookmarks, never guessed. Changes from the old maps: Grabb ch. 1–9 added and truncated titles completed; Janis ch. 55 and 100–127 added (numbering of 1–99 unchanged, so the Grabb→Janis crosswalk still holds); Primus appendices restored as 7–9; Neligan, Flaps, Netter maps are new.

## Using it (from `_ClaudeProject/scripts/`)

```
python3 texts.py books                              # what's cached, and whether any PDF changed since
python3 texts.py toc grabb breast                   # chapters whose title/part matches a regex
python3 texts.py chapter grabb 62 --body            # whole chapter, reference list dropped
python3 texts.py chapter neligan V2-8.3             # Neligan picks the right volume from the key
python3 texts.py chapter optech P6-23
python3 texts.py pages greens 2156 2160
python3 texts.py where janis 1060                   # which chapter a page is in
python3 texts.py find "Boutonni[eè]re" --book grabb,greens,janis,neligan --ctx 1
python3 texts.py phrases PVDO                       # list SmartPhrases (name, page, Surgeon: line)
python3 texts.py phrase OPNOTEPVDOREMOVAL           # print one phrase
```

Aliases: `grabb greens janis neligan flaps optech netter netter8 michigan dallas ellis primus prs review sp`. Plain `grep -n` on `Texts/_work/*.txt` also works; the nearest `<<p.N>>` line above a hit is its page.

For figures, still crop from the PDF itself: the map gives the page range to pass to `pdftoppm -f/-l`.

## Known gaps in the PDFs themselves

- **Operative Techniques 3e:** PDF pages **120, 898, 5107, 7609** are failed web captures ("This service can't be reached") — the text is missing from the PDF, not the cache. Affected: **P1-60** *Techniques for Controlling Tip Rotation in Open Rhinoplasty* (opener page) and **P6-50** *Free Lateral Arm Flap* (opener page); 120 is the preface and 7609 is in the index. The map marks them with `missing_pages`.
- **Netter 8e** has no plate-level bookmarks; use `find` for a structure, or Netter 7e's plate map.
- Pages that are pure figures extract as little or no text; check the PDF page when a figure matters.

## When a PDF is added or replaced

1. Add a row to `scripts/books.json` (slug, `pdf` path relative to `Texts/`, title, ed, cite, toc file name).
2. `python3 build_text_cache.py` — rerun until it prints `ALL DONE` (it is time-boxed and resumable; unchanged books are skipped).
3. For a new book, add a parse rule to `build_toc_maps.py` (patterns are per book); then `python3 build_toc_maps.py <slug>` and `python3 verify_toc_maps.py` → aim for 0 flags. Bookmark gaps go in its `OVERRIDES`, truncated titles in `TITLES`.
