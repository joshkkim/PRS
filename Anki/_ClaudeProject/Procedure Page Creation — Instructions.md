---
Title: Procedure Page Creation — Instructions
Purpose: Workflow, sourcing, and content rules for creating or supplementing clinical pages (operative, consult, pathology) in the vault
Date Created: 2026-07-14
Date Modified: 2026-10-04
tags:
  - ClaudeProject
  - Instructions
---

# Procedure Page Creation — Instructions

How to create or supplement an Obsidian **clinical page** — operative, consult, or pathology — so it promotes **in-service exam excellence** and real **operative performance** by a plastic surgery resident.

Two files govern every page, and both are read in full before writing anything:

| File | Governs |
|---|---|
| **This file** | *Workflow, sourcing, and content* — what to gather, where pages go, what each section must contain, cards, verification |
| **[[Clinical Page Standard]]** | *Shape* — page types, the canonical section list, the Contents block, Steps depth, Attending Deviations, voice, citations. Enforced by `scripts/verify_page.py` |

Where the two disagree on the shape of a page, **the Standard wins**. Companions: **[[Procedure Pages — Progress Manifest]]** (work log) and **[[Card Instructions]]** (Anki rulebook).

**Every page in the vault already meets the Standard** (one-time conversion finished 2026-10-04). There is no reformat pass to run: a new page is built to the Standard from its template on day one, and an existing page is already in the right shape when you open it.

---

## 0. How to run a session

**The user's invocation is short by design.** All standing procedure lives here — the user supplies only the trigger and the de-identified case text.

**Minimum viable invocation** (either form is complete and sufficient):

- The `/procedure-page` skill, plus case text; or
- The two-line prompt in `Anki/_ClaudeProject/Procedure Page Prompt.md`, plus case text.

On invocation, execute §1 **Standing directives** and the §5 **Workflow** end to end without asking the user to restate any of it.

### 0.1 What to ask vs. what to assume

Use `AskUserQuestion` **before starting** only when one of these is genuinely ambiguous:

- **Procedure identity** — the case text names an operation that maps to two or more distinct procedures, or is too vague to identify.
- **Scope** — the case text implies far more pages than a session can do well, and the user hasn't indicated priority.
- **Supplement vs. create** — a plausible home page exists but it is arguably a different problem (§5a).
- **Attending** — a documented preference conflicts with another, or the attending is unclear and it matters.

Everything in §1 is settled. **Do not ask about it.** Page type is not a question either — pick it by the rule in §5a. If nothing above is ambiguous, start immediately.

---

## 1. Standing directives — do not re-ask

Confirmed user defaults. Apply automatically every session unless the user overrides for that run.

1. **Accuracy above all** (§2). A blank beats a plausible falsehood.
2. **Sort `(0) Sort/` first, every session.** File each loose page into its correct Grabb & Smith Part folder before any writing. Leave genuinely ambiguous pages in `(0) Sort/`.
3. **Supplement, never duplicate.** Search the whole vault before creating anything; if a page plausibly houses the content, add to it (§5a).
4. **Build to the Standard from the template.** Every new page starts from `cProcedure`, `cConsult`, or `cPathology` and carries `page_type`, `setting`, the Contents block, and every canonical section — empty ones kept with their one-line italic prompt.
5. **Be expansive.** Comprehensive enough to both perform the case and answer in-service questions cold. Err toward more. Take liberties adding anything a resident would want.
6. **Generalize.** Write for all patients with the problem, never the index patient. **No PHI, ever** — no ages, dates, service names, case identifiers, or MRNs.
7. **Every created or substantively revised page lands in `(0) Sort/`** for review, including revisions of pages that live elsewhere.
8. **`Attending Deviations` takes attendings only** — Hoppe, Humphries, McIntyre, Davis, Lewis, Lentskevich, Arnold. **Kuhrau (`CK*`), Islam (`SEI*`), Elver (`AE*`), Googe (`GOOGE*`) and `CF*` are residents**; their op-note dictations record service technique, which is distilled into `## Steps` and never attributed as a preference. Never derive a preference from the index case. A signed phrase from someone not on the list is folded into Steps and flagged `⚠ [Verify with attending]`.
9. **Anki cards for critical facts** (§9) — permitted and encouraged, per [[Card Instructions]].
10. **Verify before closing** — `scripts/verify_page.py` to zero ERRORs on every page touched, then `scripts/check_links.py` (§10).
11. **Log the page** — append a short dated entry to the work log (§5 step 11) before starting the next page.

---

## 2. Prime directive

**Accuracy above all. No confabulation.** Every clinical claim traceable to a cited source (textbook chapter/page, or a real verifiable paper). Never invent measurements, eponyms, doses, ratios, or citations. A blank beats a plausible falsehood. Flag uncertainty explicitly (`[Unverified: …]`, `⚠ [Verify with attending]`). Where sources conflict, state both and cite both.

## 3. Target reader

A PGY-2–6 plastic surgery resident the night before the case, on a phone. The page must let them (1) answer in-service/board questions on the topic cold, and (2) **actually first-assist or perform the operation** — real anatomy, real numbers, real sequence, and the *reasoning* behind each critical move. Not a summary. Err toward more, not less. Take liberties to add anything a resident would want: decision algorithms, classification systems, graft/flap options with tradeoffs, alternatives to the index operation, revision strategy, exam-tested numbers.

## 4. Resources (check all before writing)

| Resource | Location |
|---|---|
| Vault root | `Vault/Medicine/Notes/` |
| Landing folder for all new/revised pages | `Notes/(0) Sort/` |
| Filing destination | `Notes/(3) Textbooks/Grabb and Smith/Part 1–9/` |
| **Page shape (authoritative)** | **`Anki/_ClaudeProject/Clinical Page Standard.md`** |
| **Templates** | **`Notes/(2) Repository/Notes/Templates/cProcedure.md`, `cConsult.md`, `cPathology.md`** |
| **Page checker** | **`Anki/_ClaudeProject/scripts/verify_page.py`** (`<path>` for one page, `--all` for the vault) |
| **Link checker** | **`Anki/_ClaudeProject/scripts/check_links.py`** (broken heading anchors) |
| Textbook PDFs | `Texts/` (and `Texts/Ι Repository/`) |
| **Textbook text cache + lookup** | **`Texts/_work/<book>.txt`, `scripts/texts.py` — see `Textbook Cache — README.md`. Use this; do not re-run `pdftotext` on whole books.** |
| Chapter→page maps | `Anki/_ClaudeProject/*_toc.json` (PDF page ranges: `start`/`end`) |
| Prior in-service questions | `Inservice/` |
| Dot phrases / attending op-notes | `Texts/Ι Repository/SmartPhrases.pdf` — search with `texts.py phrases <regex>` / `texts.py phrase <NAME>` |
| Work log | `Anki/_ClaudeProject/Procedure Pages — Progress Manifest.md` (append only — do not read it in full) |
| Anki rulebook | `Anki/_ClaudeProject/Card Instructions.v<NN>.md` — the highest-numbered version |

Grabb & Smith parts: 1 Principles/Techniques/Basic Science · 2 Skin & Soft Tissue · 3 Congenital & Pediatric · 4 Head & Neck · 5 Aesthetic · 6 Breast · 7 Body Contouring · 8 Hand · 9 Trunk & Lower Extremity.

In bash the folders mount as `$HOME/mnt/Anki/`, `$HOME/mnt/Vault/`, `$HOME/mnt/Texts/`, `$HOME/mnt/Inservice/`, `$HOME/mnt/Articles/`. Run the scripts from `$HOME/mnt/Anki/_ClaudeProject/`.

## 5. Workflow

1. **Sort `(0) Sort/`** — file each loose page into its correct Grabb & Smith Part folder. Leave genuinely ambiguous pages in `(0) Sort/`.
2. **Read the case text** (de-identified blurbs) and extract every operation, bedside procedure, and diagnosis to be covered.
3. **Check for an existing page** on each anywhere in the vault before creating anything — `find` by filename and `grep` aliases across the whole tree, not one chapter folder. **Supplement rather than duplicate** (§5a).
4. **Choose the page type** for anything new — `operative`, `consult`, or `pathology` — by the rule in §5a, and copy the matching template.
5. **Gather sources**: textbook chapters via `scripts/texts.py` (`toc`, `chapter`, `find` across Grabb, Janis, Green's, Neligan 5e, Flaps & Reconstructive Surgery 2e, Operative Techniques, Michigan, Dallas, Ellis, Netter); PubMed for landmark/defining papers; `Inservice/` for prior in-service questions on the topic; `SmartPhrases.pdf` for service technique and attending idiosyncrasies.
6. **Write** to the Standard, with the content depth in §6. When supplementing, read the existing page in full and add only the new axis.
7. **Generalize** — write for all patients with this problem, not the index patient. No PHI, ever.
8. **Place every created or substantively revised page in `(0) Sort/`** for review.
9. **Draft Anki cards** for the critical facts on the page (§9), if the page introduces facts not already carded.
10. **Verification pass** (§10).
11. **Log it** — append a dated entry to `Procedure Pages — Progress Manifest.md`: page, type, created or supplemented, sources used, card file if any, verification result, open flags. Do this before starting the next page.

## 5a. One page per problem — and which type it is

**Always supplement an existing page where one plausibly exists — do not create a new page if the content has a home.** Before creating anything, search the whole vault by topic; if any existing page covers the pathology, procedure, or a closely related family, **add to it**. Create a new page only when there is a genuine vault gap with no reasonable home.

**When you do supplement, make a meaningful expansion — but never restate what is already there.** Read the existing page in full first, then add only the new axis the case introduces (a new classification, a site-specific technique, alternatives, outcomes, exam numbers). Do not re-paste sections that already exist, do not lightly reword existing prose, and do not pad. If a page is already complete for the new case, say so and add nothing rather than duplicating. Never overwrite or fill `## My Notes` — that section is the user's.

**Page type** (Standard §3):

- **`operative`** — an operation done in the OR. Title it for the operation.
- **`consult`** — a bedside or clinic procedure, or a consult problem with a procedural answer. `setting: bedside`, or `both` when the same problem also goes to the OR (both setup sections, Steps split into two tracks).
- **`pathology`** — a disease or condition. **A page with no single index operation is pathology**, even if it was tagged as a procedure.

**A pathology and its operation are two pages, not one.** The condition gets a `pathology` page (*Carpal Tunnel Syndrome*); the operation gets an `operative` page (*Carpal Tunnel Release*). The pathology page's `## Management → Operative` links to the operative page instead of restating its Steps; the operative page's Indications and Classification link back. **Do not create combined "X and Y" pages.** When case text covers both and only one page exists, create the missing one.

- **Distinct problems keep distinct pages.** Different pathologies, fracture patterns, or operations each get their own page even when adjacent in a chapter.
- **Several variants of one operation stay on one page**, each variant with its own full-depth Steps track (`#### Track A — …`).
- **A section beats a new page.** If content belongs as a section of an existing page, add it there — do not spin up a stub.
- **Consults:** a consult topic gets its own `consult` page when it has a procedural answer and no existing home (*IV Infiltrate*, *Extremity Ischemia*). If it overlaps an existing procedure or pathology page, fold it into that page.
- **OR setups are never a separate page.** Room setup belongs in `## OR Setup` on the procedure page itself. If a setup is described for a procedure that has no page yet, **create that procedure page**. A setup covering a family of cases goes on **each** relevant procedure page.
- **Administrative and workflow content** lives on the single **[[Clinical Administrative Workflow]]** page in `(4) Administrative/`. Pages in that folder are outside the Standard — do not convert them and do not run the checker on them.
- **Aliases:** list every synonym, eponym, and abbreviation in `aliases:` so search and `[[links]]` resolve.
- **Deleting a superseded page** needs the user's delete permission. Without it, move the file to `(0) Sort/_to_delete/` and say so.

## 6. What each section must contain

Section names, order, and format come from the Standard. This section sets the **content depth** inside them.

- **Frontmatter** — keep the template's citation fields; set `page_type`, `setting`, `aliases:`; tag `Clinical` plus `Clinical/Procedure`, `Clinical/Consult`, or `Clinical/Pathology`. The bare `Clinical` tag is what puts the page in scope of the checker.
- **Overview** — `> [!abstract]` dense prose: what it is, governing philosophy, key decision points, the one or two things that most determine success. No footnotes inside the callout.
- **Anatomy** — *the most important section; be extensive.*
  - **Vasculature** — named arteries/veins, source vessels, pedicle(s) with length and diameter, Mathes–Nahai type, perforator location, angiosomes, watershed and danger zones.
  - **Nerves** — motor and sensory, what each supplies, where each is at risk, and the deficit if injured.
  - **Surface anatomy** — subunits, landmarks, aesthetic lines, ideal proportions and normative measurements.
  - **Deep anatomy** — layers, planes, fascial and support structures, retaining ligaments, pulleys/retinacula.
  - Box discrete anatomic sets in `> [!info]`; put structures-to-protect in `> [!warning]`.
- **Classification & Decision Making** — the classification systems examined on in-service, and the algorithm for choosing this operation over alternatives. Reconstructive-ladder reasoning where it applies.
- **Indications / Contraindications** — where in the disease or developmental course; absolute vs. relative, each meaningful.
- **Evaluation** — history and exam maneuvers, labs/imaging, photography, markings (patient position when marked), consent specifics, graft-source planning, anesthesia and antibiotic/VTE considerations. Consult pages open with the `> [!question]` on-the-phone triage.
- **Equipment** — bulleted and specific: suture sizes and materials by layer, graft/implant options, instruments, drains, splints, dressings.
- **OR Setup / Bedside Setup** — patient position and table orientation (which way the head faces, whether the bed is turned), airway/intubation (oral vs. nasal, which side, where the tube runs off the field), rolls/bumps and padding, prep agent and technique, draping, and local anesthetic — agent, concentration, where injected, on or off the field. **Attending-specific setup goes here under that attending's name** (`##### Dr. Humphries`), not in Attending Deviations. Mark any drug or dose that looks like a dictation error `⚠ [Verify]`.
- **Steps** — to the Standard's §6 depth: lettered sub-steps naming instrument, plane, and action; an `*Endpoint:*` and a `*Pitfall:*` on every numbered step; 10–15 steps per track. Cover prep/drape, marking, incision, dissection plane by plane, the key maneuvers, hemostasis, closure by layer, dressing. Find the detail in the operative texts and the service dot phrases — do not pad to reach a count, and leave a `*Pitfall:*` off rather than invent one.
- **Critical Steps** — the make-or-break maneuvers, each with `*Failure:*` — what goes wrong and how it presents.
- **Attending Deviations** — per the Standard's §7. When nothing is documented, keep the header and the prompt line and add no table. A `> [!note] Sourcing` naming which phrases were folded into Steps is welcome.
- **Complications** — intra-op and post-op, **each with its clinical presentation and management**.
- **Postoperative Care / Disposition & Follow-Up** — exam findings to track and their frequency, flap/graft monitoring, activity restrictions, dressing/splint/suture timelines, drain criteria, follow-up schedule, expected recovery, and the early warning signs of each major complication.
- **Pearls** — high-yield, exam-flavored takeaways; cite any pearl resting on a specific study.
- **Exam Points** — the specific facts, numbers, and classic in-service stems tied to this topic. Draw from `Inservice/` where the topic has appeared.
- **Outcomes & Evidence** — expected results, published success and revision rates, the defining trials or series. Cited.
- **History** — landmark developments, dates, names, each cited.
- **My Notes** — the template prompt only. Never filled on the user's behalf.
- **Links** — `[[wikilinks]]` to related pages, plus the Grabb & Smith Part/Chapter reference.
- **Footnotes** (`[^key]`) — full reference, one line on what it supports, DOI/PubMed link.
- **Pathology pages** — Epidemiology & Risk Factors, Pathophysiology, Presentation & Examination (named maneuvers and what a positive result means), Workup, Differential Diagnosis (what distinguishes each entity and how to confirm), Management (nonoperative in full; operative as a link). Fill these from the textbooks with citations rather than leaving a short page short.

## 7. Citation rules

- Cite textbooks **and** landmark literature. Prefer: Grabb & Smith 9th; Janis *Essentials*; Green's *Operative Hand* (hand); Netter's *Atlas* (anatomy); *Operative Techniques*; Dallas Rhinoplasty; Michigan Manual. Add the seminal/defining PubMed papers.
- Use the `*_toc.json` maps (via `texts.py`) to cite the correct chapter and page, and take chapter authors from the chapter itself.
- **Never** put `[^footnotes]` inside any callout block.
- Every footnote must be real and verifiable. **Verify each new PubMed citation live** before it goes on the page. PubMed's eutils API and web search are blocked from this environment; `WebSearch` on title plus authors resolves PMID and DOI reliably. If a citation cannot be verified, cite it *as printed in the textbook's own reference list* (naming book, chapter, reference number) or drop it. Never assert a PMID you have not seen.

## 8. Formatting conventions

Per the Standard (§5 Contents block, §6 Steps, §8 voice, §11 callouts). In addition:

- **No `/` in any heading** — it breaks anchors.
- An anchor in the Contents block points at a `##` heading, never at a callout title.
- Cross-link generously; plausible future-page links are fine even if the target doesn't exist.
- Tables for classifications, normative measurements, option comparisons, and complications.

## 9. Anki cards for critical facts

**You may — and should — generate Anki cards for the critical facts a page introduces.** [[Card Instructions]] is authoritative for card mechanics; this section only scopes what to card from a clinical page.

- **Scope: the critical facts, not the whole page.** Card the classification systems, numeric thresholds and normative measurements, pedicle anatomy (source vessel, length, diameter, Mathes–Nahai type), nerve-at-risk → deficit pairs, critical steps and their failure modes, complication → presentation → management triads, and the landmark-study findings. Skip narrative prose and setup minutiae that isn't testable.
- **Follow [[Card Instructions]] in full** — its accuracy rules, card shape, cloze conventions, and pre-save checklist all apply unchanged.
- **Tagging:** every card carries the **primary Grabb & Smith tag** for the chapter that owns the procedure —
  `!!PSU::Resources::Grabbs.Smith::Part.[ROMAN]::([NN])_[Chapter_Title_In_Underscores]`
  — plus a **cross-reference tag for every other book that covers the fact** (Janis, Michigan Manual, Green's, Operative Techniques, Netter, Dallas, Primus Manus). Resolve chapter numbers from the `*_toc.json` maps; never guess a chapter number — leave it off rather than invent it.
- **Cross-reference book chapters in the card body too:** end each prose statement with `[Book Ch. NN]` (e.g., `[Grabb Ch. 22]`, `[Green Ch. 2]`, `[Janis Ch. 95]`), and populate that book's source column.
- **Landmark papers** get dedicated cards plus `!!PSU::Landmark.Studies::<Topic>`; facts traceable to a prior in-service question get `!!PSU::Board.Recall::<Topic>`.
- **Flag rather than guess:** anything uncertain gets `[VERIFY: …]` in Extra and `!!PSU::Needs.Review::<Topic>`.
- **Deliverable:** per [[Card Instructions]]; note the cards in the work-log entry for that page, and report any `Needs.Review` flags at the end of the run.

## 10. Verification pass (before logging the page)

Run on every created or modified page:

```
cd "$HOME/mnt/Anki/_ClaudeProject"
python3 scripts/verify_page.py "<path to page>"     # zero ERRORs required
python3 scripts/check_links.py                      # no broken heading anchors
```

The checker enforces: valid `page_type`; every canonical section present; the Contents block present with every anchor resolving; no footnote inside a callout; footnote integrity; no age-pattern PHI. It warns on: non-canonical or out-of-order sections, sections missing from Contents, filler phrases, Critical Steps without a `*Failure:*`, Attending Deviation rows naming no step, and numbered steps without an `*Endpoint:*` or `*Pitfall:*`. **Read the warnings and fix the real ones.**

Then confirm by reading, since the checker cannot:

- **No PHI** — no age, sex, date, service/case identifier, or MRN of the index patient.
- **Citations verified** — every new PubMed citation checked live (§7).
- **Complications each state presentation and management.**
- **Attending Deviations names only attendings**, and nothing in it comes from the index case.
- **No duplication** — a supplement adds only new material.
- **Anki cards** (if generated) pass the Card Instructions pre-save checklist.

Report at the end of the run: pages created or modified, every `[Unverified: …]` and `⚠ [Verify …]` flag, any `Needs.Review` cards, and what was left in `(0) Sort/` as ambiguous. Do not summarize the content of each page.

## 11. Reference exemplars

Open one of the matching type before writing a new page.

| Type | Page |
|---|---|
| `operative` | [[Free Flap Take-Back and Microvascular Salvage]] · [[Hardware Removal]] |
| `operative`, `setting: both` (two Steps tracks) | [[Finger Amputation and Debridement]] |
| `consult` | [[Nerve Blocks and Local Anesthesia]] |
| `pathology` paired with its `operative` page | [[Carpal Tunnel Syndrome]] ↔ [[Carpal Tunnel Release]] |
