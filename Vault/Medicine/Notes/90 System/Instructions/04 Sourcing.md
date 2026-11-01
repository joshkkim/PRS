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
- When sources disagree, state both and cite both
- The user has Anki decks for these textbooks: take only what matters for doing the case, the consult, or the decision; skip granular trivia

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
