---
Title: Clinical Page Standard
Purpose: The canonical section schema, voice rules, and Steps depth for every clinical page in the vault
Date Created: 2026-09-19
Date Modified: 2026-10-04
tags:
  - ClaudeProject
  - Instructions
---

# Clinical Page Standard

**Authoritative for the shape of every clinical page** — operative, consult, and pathology. Companion to [[Procedure Page Creation — Instructions]], which governs *workflow, sourcing, and what each section must contain*. Where the two disagree on the shape of a page, **this document wins**.

Every clinical page in the vault meets this standard, and every new page is built to it from its template — `cProcedure`, `cConsult`, or `cPathology` in `Notes/(2) Repository/Notes/Templates/`. Pages in `(4) Administrative/` are workflow pages and sit outside it.

Checked programmatically by `Anki/_ClaudeProject/scripts/verify_page.py` (`<path>` for one page, `--all` for the whole vault). A page is not done until it passes with zero ERRORs.

---

## 1. Prime directive

**Accuracy above all. A blank beats a plausible falsehood.** Every clinical claim traces to a cited source. Never invent a measurement, eponym, dose, ratio, or citation. Flag uncertainty as `[Unverified: …]` or `⚠ [Verify with attending]`. Where sources conflict, state both and cite both.

**Sources.** Textbook text is pre-extracted: use `scripts/texts.py` (`toc`, `chapter`, `find`, `phrase`) over `Texts/_work/` — Grabb 9e, Green's 8e, Janis 3e, Neligan 5e, Flaps & Reconstructive Surgery 2e, Operative Techniques 3e, Michigan, Dallas, Ellis, Netter, SmartPhrases. See `Textbook Cache — README.md`.

## 2. Target reader

A PGY-2–6 plastic surgery resident **the night before the case, on a phone**. The page must let them (1) answer in-service questions on the topic cold, and (2) actually perform the operation. Comprehensive, not padded. The phone constraint is real: it drives the Contents block, the section order, and the ban on walls of prose.

## 3. Page types

Set `page_type:` in frontmatter. It selects the section schema.

| `page_type` | Use for |
|---|---|
| `operative` | An operation done in the OR |
| `consult` | A bedside or clinic procedure, or a consult problem with a procedural answer |
| `pathology` | A disease or condition with no index operation of its own |

**A page with no single index operation is `pathology`.** A condition and the operation that treats it are **two pages** — a `pathology` page and an `operative` page that link to each other — never one combined page.

Tag the page `Clinical` plus `Clinical/Procedure`, `Clinical/Consult`, or `Clinical/Pathology`. The bare `Clinical` tag is what puts a page in scope of the checker.

Set `setting:` as well — `operative`, `bedside`, or `both`. A page marked `both` (e.g. [[Finger Amputation and Debridement]]) carries **both** `## Bedside Setup` and `## OR Setup`, and its `## Steps` splits into two tracks.

## 4. Canonical sections

Same headers, same names, same order, on every page of that type. **Empty sections stay** — the header plus a one-line italic prompt saying what belongs there. That empty header is the slot for what you see in the OR. Do not delete it, and do not invent new headers: if content does not fit a canonical section, it goes in `## My Notes` until it earns a home.

### 4.1 Operative

`## Overview` · `## Indications` · `## Contraindications` · `## Anatomy` · `## Classification & Decision Making` · `## Evaluation` · `## Equipment` · (`## Bedside Setup` — only when `setting: both`) · `## OR Setup` · `## Steps` · `## Critical Steps` · `## Attending Deviations` · `## Complications` · `## Postoperative Care` · `## Pearls` · `## Exam Points` · `## Outcomes & Evidence` · `## History` · `## My Notes` · `## Links`

### 4.2 Consult

Same as operative, with **`## Bedside Setup`** in place of `## OR Setup` and **`## Disposition & Follow-Up`** in place of `## Postoperative Care`.

`## Disposition & Follow-Up` must answer: admit or discharge · when this returns to the OR and who books it · what the patient is told to watch for · the follow-up interval and with whom.

### 4.3 Pathology

`## Overview` · `## Epidemiology & Risk Factors` · `## Pathophysiology` · `## Anatomy` · `## Presentation & Examination` · `## Workup` · `## Classification & Decision Making` · `## Differential Diagnosis` · `## Management` · `## Complications` · `## Pearls` · `## Exam Points` · `## Outcomes & Evidence` · `## History` · `## My Notes` · `## Links`

## 5. Contents block

Immediately after the frontmatter, before `## Overview`. Native `[[#Heading]]` links — no plugin, works identically on macOS and iOS. Grouped by phase of the case, one line per group:

```
> [!summary]+ Contents
> **Know** — [[#Overview]] · [[#Anatomy]] · [[#Classification & Decision Making]]
> **Decide** — [[#Indications]] · [[#Contraindications]] · [[#Evaluation]]
> **Do** — [[#Equipment]] · [[#OR Setup]] · [[#Steps]] · [[#Critical Steps]] · [[#Attending Deviations]]
> **After** — [[#Complications]] · [[#Postoperative Care]]
> **Retain** — [[#Pearls]] · [[#Exam Points]] · [[#Outcomes & Evidence]] · [[#History]]
> **Mine** — [[#My Notes]] · [[#Links]]
```

Rules:
- `[!summary]+` — collapsible but **open by default**. A collapsed table of contents defeats its purpose.
- **Every canonical section appears exactly once.** The checker fails a TOC anchor that does not resolve to a real heading.
- **An anchor must point at a `##` heading, not a callout title.** `> [!abstract] Overview` is not a heading — this is the single commonest way to break the block.
- **No `/` in a heading.** Use `&`. Hence `Classification & Decision Making`, not `Classification / Decision-making`.
- Pathology pages group as: **Know** (Overview, Epidemiology, Pathophysiology, Anatomy) · **Recognize** (Presentation & Examination, Workup, Differential Diagnosis) · **Decide** (Classification & Decision Making, Management) · **After** (Complications) · **Retain** · **Mine**.

## 6. Steps — required depth

**The bar: someone who has never done the case could perform it from the page.** Every numbered step carries sub-steps, an endpoint, and a pitfall.

```
##### 7. Neurovascular bundles
- **a. Identify both bundles** volar-laterally, one per side. The nerve lies volar to the artery within the digit.
- **b. Ligate each digital artery distally with 4-0 chromic**, or cauterize.
- **c. Traction neurectomy, both nerves:** draw each distally under tension, cut sharp, release to retract proximally.
- *Endpoint:* two ligated arteries, two nerve ends retracted proximal to the closure.
- *Pitfall:* cutting the nerve at the wound edge — the neuroma forms in the scar.
```

- **Header:** `##### n. Title` — numbered, imperative, short.
- **Sub-steps:** `- **a.** …` `- **b.** …` Each names the **instrument**, the **plane or landmark**, and the **action**. One action per sub-step.
- **`*Endpoint:*`** — the observable state that says the step is done. Required on every step.
- **`*Pitfall:*`** — what going wrong looks like here. Required on every step.
- **Dual-setting pages** split into `#### Bedside — …` and `#### Operating room — …`, each with its own numbering from 1.
- **Several variants of one operation** each get their own full-depth track (`#### Track A — …`), numbered from 1.
- Expect **10–15 numbered steps per track**. The checker warns below 5, and on any step without an Endpoint or a Pitfall. If no source supports a pitfall, leave it off rather than invent one.

## 7. Attending Deviations — attendings only

**This section records attending-specific deviations and nothing else.** It is the list of what changes when you are doing the case *with* a particular attending versus what `## Steps` says.

- **Attendings only.** `Dr. Hoppe`, `Dr. Humphries`, `Dr. McIntyre`, `Dr. Davis`, `Dr. Lewis`, `Dr. Lentskevich`, `Dr. Arnold`. **Kuhrau (`CK*`) and Islam (`SEI*`) are residents, not attendings** — as are Elver (`AE*`), Googe (`GOOGE*`), and `CF*`. A resident's op-note dictation records *service technique*: **distill it into `## Steps` and `## Critical Steps`; never attribute it here.**
- **Never derive a preference from the index case.** A detail from the case that generated the page is not a preference — it is one instance. Only a documented or repeatedly observed attending-specific habit qualifies.
- **Every entry must name the step it deviates at.** If you cannot name the step, it is not a deviation — it is the standard technique, and it belongs in `## Steps`.
- **Format:**

```
| Attending | Deviates at | What they do instead |
|---|---|---|
| Dr. Humphries | Step 4 — plating | 6-hole spanning L plate at the ZM buttress; 5–6 mm screws |
```

- **Sourcing is optional but welcome.** `> [!note] Sourcing` naming the dot phrase where one exists. Preferences learned at the table without a phrase are fine — record them plainly; mark genuinely uncertain items `[Unverified: …]`.
- **Positioning, prep, and intubation idiosyncrasies go in `## OR Setup`** under that attending's name, not here.
- **When nothing is documented, keep the header and the prompt line, and add no table.**

## 8. Voice

Write like a senior resident briefing a junior at 6 a.m. — compact, specific, unhedged. **Concise means no filler, not short.** The page should be long; every line should earn its place.

**Do:**
- **Imperative in Steps.** "Incise with a 15-blade along the mid-lateral line." Not "the surgeon then makes an incision."
- **Numbers over adjectives.** "250 mmHg," "4-0 chromic," "≤1.5 cm," "3–4 weeks" — not "appropriate," "adequate," "a period of time."
- **Name the structure, the instrument, and the plane.** Every time.
- **Bold only load-bearing terms** — the thing you would want to see scanning at speed.
- **Tables for anything with parallel structure** — classifications, levels, options, complications.
- **One fact per bullet.**

**Don't:**
- Hedge. No "may consist of," "can be considered," "it is important to note," "plays a crucial role," "serves as a."
- Restate the header in the section's first line.
- Write meta-commentary about the page itself.
- Use the "not only X, but also Y" construction, or tricolon padding.
- Open a section with throat-clearing before the first real fact.

The checker flags the common filler phrases. It cannot catch all of them — read the page once as a reader, not as a writer.

## 9. Room to add

The page is a living resource, not a finished artifact.

- **Empty canonical sections stay**, with a one-line italic prompt. That is the invitation.
- **`## My Notes`** is yours — anything picked up at the table or on rounds, dated, to be promoted into the sections above later. Never overwrite it; never fill it on the user's behalf.
- When supplementing an existing page, **add only the new axis.** Do not re-paste, lightly reword, or pad. If the page already covers the new case, say so and add nothing.

## 10. Citations

- Footnotes `[^key]` at the bottom, **never inside a callout** — they render badly and the checker treats it as an ERROR.
- Every footnote definition is referenced, and every reference resolves. Checked programmatically.
- Prefer: Grabb & Smith 9th · Janis *Essentials* · Green's *Operative Hand* · Netter's *Atlas* · *Operative Techniques* · Dallas Rhinoplasty · Michigan Manual — plus the seminal PubMed papers.
- **Verify every new PubMed citation live** before it goes on the page. PubMed's web search is reCAPTCHA-gated from here; `WebSearch` against the title and authors resolves PMID and DOI reliably. If a citation cannot be verified, either cite it *as printed in the textbook's own reference list* (naming the book, chapter, and reference number) or drop it. Never assert a PMID you have not seen.

## 11. Callout conventions

`[!summary]+` Contents · `[!abstract]` overview · `[!info]` anatomy and data · `[!warning]` protect-this · `[!note]` sourcing · `[!question]` consult triage · `[!danger]` never-do.

## 12. Before marking a page done

1. `python3 scripts/verify_page.py "<path>"` — zero ERRORs.
2. Read the warnings and fix the real ones (filler phrases, unlinked sections, out-of-order sections).
3. Confirm **no PHI** — no age, sex, date, service identifier, or MRN of any index patient.
4. Confirm **Critical Steps each state a failure downside** and **Complications each state presentation and management**.
5. Confirm **Attending Deviations names only attendings**, and every row names a step.
6. `python3 scripts/check_links.py` — no broken heading anchors. Run it whenever a heading was added or renamed.
