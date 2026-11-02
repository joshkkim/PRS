---
type: system
status: complete
created: 2026-11-01
updated: 2026-11-01
tags:
- system/instructions
---
# Note Intake

The user gives stream-of-consciousness notes (from rounds, the OR, clinic, reading) and asks for them to be integrated. This module is the whole procedure.

## Where Raw Notes Live
- The user pastes notes into the chat, or drops a file in `Notes/00 Inbox/` (any name)
- Save pasted notes as `Notes/00 Inbox/YYYY-MM-DD Intake.md` before integrating, so the raw text is never lost
- After integration, move the raw note to `Notes/_Archive/Intake/` (never delete)

## Steps
1. **Read** the whole note. Split it into atomic items (one fact, preference, or task each).
2. **Strip PHI.** Drop patient names, ages, dates of service, MRNs, room numbers, and anything that identifies a case. Keep the clinical lesson.
3. **Classify** each item
	- Attending preference (a named attending does something a specific way)
	- Clinical fact (anatomy, threshold, step, pitfall, workup, dispo)
	- Workflow or admin (goes to `30 Admin/` pages, e.g. Clinical Administrative Workflow)
	- Personal or career (goes to `40 Career/`)
	- To-do or question (goes to the Intake Log as an open item)
4. **Find the home page** for each item: search file names and `aliases` across `10 Clinical/`. Prefer the most specific page (Procedure for a step, Consult for a bedside workflow, Pathology for diagnosis-level facts).
5. **Place** it in the correct section per [[02 Page Standard]]
	- **Two forms:** clinical facts go into the **long form** in full; if the fact changes what you do in the case or consult, add a one-line version to the **short form** too (same footnote). Attending preferences go **only** on the short form (the long form embeds that section)
	- Attending preference → `## Attending Preferences` → `### Dr. Name` → `#### YYYY-MM-DD` (date of the note) → bullet naming the step it changes. Create the attending or date heading if absent. Add the name to the `attendings` property.
	- Procedure pages: also add a one-line short version to the `### By Step` list (create it at the top of Attending Preferences if absent), in case order: `- **<Step> <label>** · <Attending>: <short version>` (e.g. `- **A12 Closure** · Davis: 3-0 PDS + 4-0 Monocryl, no drain`). Only steps that vary get a line. Never write into Personal Prep or Postop Plan unless the note is your own prep list or postop plan.
	- Clinical fact → the matching section, as a new bullet in style; cite the source if the user gave one (footnote per [[04 Sourcing]]), else tag `(intake YYYY-MM-DD)` and, if it is a specific number, protocol, or dose you cannot confirm in the textbooks, add `[verify]`
6. **No page yet?** Create both forms from the templates (`cProcedure` + `cProcedureLong`, etc.) with `status: stub`, in the right region folder, with Sources filled from the textbook chapter list ([[04 Sourcing]]). Put the item in its section. Link it from Related on the nearest existing pages, both ways.
7. **Never rewrite existing content.** Add new bullets only. Do not reword, move, or delete what is there.
8. **Conflicts:** if a new item contradicts the page, leave the page text and add a callout directly under the conflicting line:
```markdown
> [!warning] Conflict (intake 2026-11-05)
> New note: Dr. Davis closes the palm with 5-0 Monocryl.
> Page: 4-0 nylon, simple interrupted.
> Not changed. Resolve, then delete this callout.
```
9. **Bump `updated`** on every page touched.
10. **Log** in `Notes/90 System/Intake Log.md` (append, newest first): date, raw note link, each item → page and section, stubs created, conflicts flagged, items not placed and why.
11. **Report** to the user in a short list: pages changed, stubs created, conflicts, anything unplaced or `[verify]`.

## Modularity
- Each item is placed independently; a note can touch many pages
- Partial runs are fine: unplaced items stay listed in the Intake Log under Open
- Re-running intake on the same raw note must not duplicate bullets: check the target section for the same fact first
