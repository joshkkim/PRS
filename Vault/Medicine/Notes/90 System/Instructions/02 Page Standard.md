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

**Procedure:** Indications · Contraindications · Anatomy · Personal Prep · Setup · Steps · Pitfalls · Postop · Complications · Attending Preferences · Related · Sources
- Indications may end with `#### Decision Making` (choosing this operation over alternatives)
- Personal Prep: your own checklist for the case (`- [ ]` items), written by you, never filled by intake or Claude except the craniofacial skeletal line `- [ ] Print CT head/face with 3D reconstructions, all views`
- Setup subsections: `#### Preop`, `#### Equipment`, `#### OR` and/or `#### Bedside`
- Postop contains `#### Postop Plan`: a copy-paste plan inside a ```` ```text ```` block (Obsidian shows a copy button), written by you; it sits after the postop bullets and before `#### Outcomes`
- Postop may end with `#### Outcomes`

**Consult:** Urgency · History · Exam · Workup · Decision · Procedure · Supplies · Dispo & Follow-up · Note Template · Attending Preferences · Related · Sources
- Decision states bedside vs OR vs clinic with thresholds, and ends with `#### Staffing Checklist` (what to have ready before calling the attending)
- Note Template lists the service dot phrases by name; never paste a dot phrase that contains patient data

**Reference:** Overview · Key Points · Pearls · Related · Sources

**Paper:** Citation · Question · Design · Findings · Limitations · Takeaway · Related

Use `####` for subsections, `#####` for a further level only when needed.

## Headings
- 1–4 words, Title Case ("Closed vs Open", "Buccal Flaps: Stage 1", "Dr. Hoppe: Tip Protocol")
- No subtitles or editorial clauses after a colon ("…: What the Evidence Supports")
- Qualifiers, service phrases, sources, and attending names go on an italic line directly under the heading:
```markdown
##### Jahss Maneuver
*Service phrases:* `PBJAHSSMANEUVER`, `KCBJAHSS`
##### Cords
*Source:* Grabb Table 98.1
```
- Renaming a heading breaks `[[Page#Heading]]` links: search for and update them
- `#### High-Yield` may close Pitfalls (Procedure) or Pearls (Pathology): short exam-style facts only; granular detail belongs in Anki

## Long Form
The long form is the textbook-depth version: a resident who studies it the night before should be able to do the operation, run the consult, or manage the condition without opening another book. Same writing rules (bullets, numbers, no filler), but completeness wins over brevity.

**Procedure (Long Form):** Overview · Indications · Contraindications · Anatomy · Personal Prep (embedded) · Preoperative Planning · Equipment · Anesthesia and Positioning · Operative Technique · Intraoperative Problems · Closure and Dressing · Postoperative Care · Rehabilitation · Complications · Outcomes · Pearls · Attending Preferences · Related · Sources

**Pathology (Long Form):** Overview · Epidemiology · Pathophysiology · Anatomy · Embryology · Classification · Presentation · Physical Exam · Workup · Differential · Nonoperative Management · Operative Management · Complications · Prognosis · Special Populations · Pearls · Attending Preferences · Related · Sources

**Consult (Long Form):** Overview · Triage · Phone Call · History · Exam · Workup · Decision · Bedside Procedure · Medications · Supplies · Dispo & Follow-up · Documentation · Complications · Pearls · Attending Preferences · Related · Sources

**Reference (Long Form):** Overview · Key Points · Detail · Pearls · Related · Sources

What "complete" means for a long form:
- **Anatomy:** surface landmarks with distances, every layer in order, neurovascular structures and their variants (with percentages), danger zones
- **Preoperative Planning:** history and exam items that change the plan, imaging, markings, consent points (specific risks with rates), optimization targets
- **Equipment:** tray, power, implants and sizes, sutures by layer, special devices, backup equipment
- **Anesthesia and Positioning:** anesthetic and blocks with doses, position, padding, tourniquet (pressure, time), prep and drape, antibiotics, time-out items
- **Operative Technique:** every step from incision to closure, numbered, per variant (`#### Variant`): landmark → instrument → action → amount; what you should see; the ⚠ pitfall on its step; the bailout if the step fails
- **Intraoperative Problems:** each foreseeable problem (bleeding, nerve injury, failed reduction, poor perfusion, unexpected findings) with recognition and fix
- **Postoperative Care** and **Rehabilitation:** orders, dressings, drains, splints (position, duration), therapy protocol week by week, follow-up schedule, return to activity and work
- **Complications:** incidence, prevention, recognition, management
- **Outcomes:** key series and trials with numbers
- **Pathology long forms:** every classification in full, the treatment algorithm, nonoperative and operative options with indications for each
- **Consult long forms:** the phone script, the exact exam, decision thresholds, the full bedside procedure, medications with doses (sourced), documentation
- Every book in `source` contributes; every fact on the short form appears here with the same footnote; archived pre-2026-11 content is folded in where still correct
- Personal Prep, `#### Postop Plan` (end of Postoperative Care) and Attending Preferences are embeds from the short form, never copies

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
- No footnotes inside a callout or a table cell heading row: put `*Sources:* [^a] [^b]` on its own line right after the callout or table
- Pitfalls list only what is not already a ⚠ on a step; never restate the same fact in two sections of a page

## Attending Preferences
```markdown
## Attending Preferences
### By Step
- **Setup** · Hoppe: bed turned 180°
- **Positioning** · Davis: prone, horseshoe
- **4 Fixation** · Hoppe: 1.5 mm plate at the ZM buttress
- **12 Skin closure** · Humphries: 4-0 Monocryl SQ
- **12 Skin closure** · Davis: 5-0 fast gut
### Dr. Hoppe
#### 2026-11-05
- Step 4, fixation: 1.5 mm plate at the ZM buttress instead of 2.0
- Setup: wants the bed turned 180°
#### 2026-09-27
- …
```
- `### By Step` (procedures; top of the section) is a list, not a table: one line per attending per step or setup item that differs from the page, in case order (Setup and setup items, then steps, then closure and postop). Leave out every step with no preference; no `### By Step` at all when there are none
- Line format: `- **<Step> <label>** · <Attending>: <short version>`. Step is the page's number (`4`, `A12` for track A step 12, `A6–A8` for a range) or a setup/closure item (Setup, Positioning, Markings, Antibiotics, Tourniquet, Drains, Dressing, Splint, Postop orders); label is 1–4 words. Two attendings on one step get two lines
- The By Step line is the short version ("4-0 Monocryl SQ, no drain"); the dated bullet under `### Dr. Name` holds the detail and the source date. Renumber By Step lines when the steps are renumbered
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
- Short form ↔ long form: `- Long form: [[… (Type, Long Form)]]` on the short page, `- Short form: [[… (Type)]]` on the long page
- Keep the archived `Pre-2026-11 copy` link if present

## Sources
- First, the textbook chapter list: `- Grabb 9e, Ch 82: Title` (see [[04 Sourcing]])
- Then footnote definitions `[^key]: …` for cited statements (key and format in [[04 Sourcing]]); footnotes never inside callouts
- Every footnote reference resolves; every definition is used
- **Every book in the `source` property contributes at least one footnoted statement on the page.** If a cited chapter has nothing relevant to the page, drop it from `source` and the chapter list
- Unused but useful references: `#### Further Reading` at the end of Sources
