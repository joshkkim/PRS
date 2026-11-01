---
Title: Procedure Page Prompt
Purpose: Short invocation for a procedure-page session
Date Created: 2026-07-26
Date Modified: 2026-10-04
tags:
  - ClaudeProject
  - Instructions
---

# Procedure Page Prompt

Two ways to start a session. Both are complete — everything else lives in **[[Procedure Page Creation — Instructions]]** (workflow and content) and **[[Clinical Page Standard]]** (page shape). Works for operative, consult, and pathology pages alike; the page type is chosen from the case text.

## A. Skill (preferred)

```
/procedure-page

Case text:
<paste de-identified case text>
```

## B. Copy-paste prompt

```
Read `Anki/_ClaudeProject/Procedure Page Creation — Instructions.md` and
`Anki/_ClaudeProject/Clinical Page Standard.md` and follow both in full for this session. Execute the §1 standing directives and the §5
workflow end to end. Ask only about genuine ambiguity per §0.1.

Case text:
<paste de-identified case text>
```

## Optional per-run overrides

Append any of these only when you want to deviate from the standing defaults:

- `Skip the (0) Sort sweep this run.`
- `Cards: skip` / `Cards: cards only, no page edits`
- `Priority: <procedure>` — when the case text implies more pages than one session should cover.
- `Attending: Dr. <name>` — when the case text doesn't make it clear and it matters.
- `Create a new page even though <X> exists` — overrides the supplement-first posture.
