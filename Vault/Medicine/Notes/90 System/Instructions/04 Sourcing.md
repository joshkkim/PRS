---
type: system
status: complete
created: 2026-11-01
updated: 2026-11-01
tags:
- system/instructions
---
# Sourcing

## Rules
- Every clinical claim traces to a textbook chapter or a real, verifiable paper
- Never invent a dose, threshold, classification, protocol, eponym, or citation; a blank beats a plausible falsehood
- Not certain → `[verify]` or `[verify: what to check]`; attending-specific uncertainty → `[verify with attending]`
- When sources disagree, state both and cite both, inline: `- ⚠ **Source conflict:** X (Janis) vs Y (Grabb)[^janis51][^grabb62]`; never silently pick one
- **Coverage:** each book listed in `source` must contribute at least one footnoted statement (checked by `audit_sources.py`, below)
- The user has Anki decks for these textbooks: the **short form** takes only what matters for doing the case, the consult, or the decision; the **long form** is comprehensive (still no trivia that changes nothing you do)

## Textbooks (cite each relevant one)
| Short name in Sources | Book | Cache slug |
|---|---|---|
| Grabb 9e | Grabb and Smith's Plastic Surgery | `grabb9` |
| Green's 8e | Green's Operative Hand Surgery | `greens8` |
| Neligan 5e | Plastic Surgery, Vols 1–6 | `neligan5_1`…`_6` |
| Janis 3e | Essentials of Plastic Surgery | `janis3` |
| Operative Techniques 3e | Operative Techniques in Plastic Surgery (Chung) | `optech3` |
| Flaps & Reconstructive Surgery 2e | Wei and Mardini | `flaps2` |
| Dallas Rhinoplasty 4e | Dallas Rhinoplasty | `dallas4` |
| Ellis Surgical Approaches 3e | Surgical Approaches to the Facial Skeleton | `ellis3` |
| Michigan Manual 2e | Michigan Manual of Plastic Surgery | `michigan2` |
| Netter 7e | Atlas of Human Anatomy (anatomy only) | `netter7` |

- `source` property uses short keys: `Grabb 82`, `Green's 28`, `Neligan V6-21`, `Janis 92`, `OpTech P6-26`, `Flaps 50`, `Dallas 45`, `Ellis 3`, `Michigan 42`
- Sources section lists each relevant chapter with its title, then footnotes for specific statements
- Hand pages: Grabb + Green's + Neligan V6 + Janis Part VI (+ Op Tech Part VI). Craniofacial: Grabb + Neligan V3 + Janis Part III + Op Tech Part II/VIII + Ellis for approaches. Rhinoplasty: Dallas. Flaps: Flaps & Reconstructive Surgery. Breast: Neligan V5. Consult workflow: Janis and Michigan.

## Footnotes
One footnote per book chapter, defined once at the end of the page and referenced on each statement it supports.

| Book | Key | Definition |
|---|---|---|
| Grabb | `grabb50` | `*Grabb and Smith's Plastic Surgery*, 9th ed. Ch. 50, Title. Topics used.` |
| Janis | `janis109` | `*Essentials of Plastic Surgery*, 3rd ed. Ch. 109, Title.` |
| Neligan | `neliganv2-12` | `*Plastic Surgery* (Neligan), 5th ed. Vol 2, Ch. 12, Title.` |
| Green's | `greens56` | `*Green's Operative Hand Surgery*, 8th ed. Ch. 56, Title.` |
| Op Tech | `optechp1-20` | `*Operative Techniques in Plastic Surgery*, 3rd ed. Part 1, Ch. 20, Title.` |
| Flaps | `flaps50` | `*Flaps and Reconstructive Surgery*, 2nd ed. Ch. 50, Title.` |
| Michigan | `michigan34` | `*Michigan Manual of Plastic Surgery*, 2nd ed. Ch. 34, Title.` |
| Dallas | `dallas15` | `*Dallas Rhinoplasty: Nasal Surgery by the Masters*, 4th ed. Ch. 15, Title.` |
| Ellis | `ellis6` | `*Ellis and Zide's Surgical Approaches to the Facial Skeleton*, 3rd ed. Ch. 6, Title.` |
| Paper | `pannucci` (first author) | Full citation with PMID or DOI |

- Older pages use other keys (`gs35`, `ot22`, `green`); keep them, use the table for new footnotes
- Place the reference at the end of the bullet: `- Gaps >3 mm do not gain strength[^greens6]`

## Coverage Check
```
python3 Anki/_ClaudeProject/scripts/audit_sources.py        # gaps by book
python3 Anki/_ClaudeProject/scripts/audit_sources.py -v     # list pages
```
A gap means a book is listed in `source` but no footnote from it is used on the page. Fix by adding a sourced bullet, or by removing a chapter that is not relevant.

## Lookup
Text cache: `Texts/_work/<slug>.txt`; tool: `Anki/_ClaudeProject/scripts/texts.py` (see `Textbook Cache — README.md`). The tool expects `~/mnt/Texts`; in a git checkout run `ln -sfn "$PWD/Texts" ~/mnt/Texts` first.
```
python3 texts.py toc greens tendon        # find chapters
python3 texts.py chapter janis 80 --body  # read a chapter
python3 texts.py find "Kanavel" --book janis,greens --ctx 2
python3 texts.py phrases HAND             # service dot phrases
```

## Papers
- Verify every PubMed citation (title, authors, journal, year, DOI or PMID) before it goes on a page
- If it cannot be verified, cite it as printed in a textbook reference list (book, chapter, ref number) or drop it
- A paper worth more than one line gets its own `(Paper)` note from `rPaper`, linked from the topic page's Related
