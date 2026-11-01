---
type: system
status: complete
created: 2026-11-01
updated: 2026-11-01
tags:
- system/instructions
---
# Page Standard

Reader: a resident on a phone right before a case or consult. Most important information first. Every page of a type uses the same `##` headers in the same order; omit a section that does not apply rather than filling it.

## Sections by Type
**Pathology:** Overview · Anatomy · Embryology (if relevant) · Presentation · Physical Exam · Workup · Classification · Management · Complications · Pearls · Attending Preferences · Related · Sources
- Overview may end with `#### Epidemiology` and `#### Pathophysiology`
- Workup ends with `#### Differential`
- Management may end with `#### Outcomes`

**Procedure:** Indications · Contraindications · Anatomy · Setup · Steps · Pitfalls · Postop · Complications · Attending Preferences · Related · Sources
- Indications may end with `#### Decision Making` (choosing this operation over alternatives)
- Setup subsections: `#### Preop`, `#### Equipment`, `#### OR` and/or `#### Bedside`
- Postop may end with `#### Outcomes`

**Consult:** Urgency · History · Exam · Workup · Decision · Procedure · Supplies · Dispo & Follow-up · Note Template · Attending Preferences · Related · Sources
- Decision states bedside vs OR vs clinic with thresholds, and ends with `#### Staffing Checklist` (what to have ready before calling the attending)
- Note Template lists the service dot phrases by name; never paste a dot phrase that contains patient data

**Reference:** Overview · Key Points · Pearls · Related · Sources

**Paper:** Citation · Question · Design · Findings · Limitations · Takeaway · Related

Use `####` for subsections, `#####` for a further level only when needed. Headers are 1–2 words where possible.

## Steps
- Numbered list; one short line per step, imperative ("Incise the TCL on its ulnar side")
- Sub-bullets for instrument, landmark, amount
- Put the pitfall on the step where it happens: `⚠ <what goes wrong>`
- Several variants of an operation: one `#### Variant Name` track each, numbered from 1
- No separate "Endpoint" lines; no "Critical Steps" section (critical ones carry ⚠)

## Writing Style
- Bullets, not paragraphs. Fragments and standard abbreviations are fine
- One fact per bullet; numbers over adjectives ("250 mmHg", "4-0 nylon", "6 weeks")
- No em-dash explanations; use a colon, semicolon, or a new bullet
- No rhetorical framing, "key takeaway" lines, closing summaries, or meta-commentary about the page
- No filler: "it is important to note", "plays a crucial role", "serves as", "the single most", "notably"
- Bold sparingly: only load-bearing terms; never a bolded lead-in on every bullet
- Tables for parallel data (classifications, options, complications with presentation and management)
- Callouts only for anatomy blocks (`> [!info]`), structures to protect (`> [!warning]`), and never-do lists (`> [!danger]`)

## Attending Preferences
```markdown
## Attending Preferences
### Dr. Hoppe
#### 2026-11-05
- Step 4: 1.5 mm plate at the ZM buttress instead of 2.0
- Setup: wants the bed turned 180°
#### 2026-09-27
- …
```
- One `###` per attending, alphabetical; one `####` per date, newest first
- Each bullet names the step or setup item it changes
- Update the `attendings` property when adding a new attending
- Open questions for an attending: `### Open Questions` with `[verify with attending]` bullets

## Related
```markdown
## Related
- Pathology: [[A (Pathology)]]
- Procedures: [[B (Procedure)]] · [[C (Procedure)]]
- Consults: [[D (Consult)]]
- Papers: [[E 2020 Title (Paper)]]
```
- Every Pathology links its Procedures, Consults, and Papers, and each of those links back
- Keep the archived `Long Form` link if present

## Sources
- First, the textbook chapter list: `- Grabb 9e, Ch 82: Title` (see [[04 Sourcing]])
- Then footnote definitions `[^key]: …` for cited statements; footnotes never inside callouts
- Every footnote reference resolves; every definition is used
