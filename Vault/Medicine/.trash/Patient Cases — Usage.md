---
Title: Patient Cases — Usage
Authors: ""
Month: ""
Year: ""
Publisher:
Event: ""
Location: ""
Type:
Status:
Group:
DOI:
PMID: ""
PMCID: ""
Volume: ""
Issue: ""
Pages: ""
Date Created: 2026-07-01
tags:
  - Clinical
  - Clinical/Administrative
Project:
---
> [!abstract] What this is
> A reusable, Dataview-driven system to attach specific patients (clinical course + operative photographs) to **any** procedure page. Two templates power it: **cPatient** (the per-patient case note) and **cCases** (the block you paste into a procedure page).

## How it works
Each patient case note carries a `Procedure` link in its frontmatter. The **Operative Cases** block on a procedure page auto-finds every case whose `Procedure` points back to that page (via `this.file.link`) — so it works generically, no per-page editing.

## Setup (one time)
Both are already in the **Templates** folder:
- `cPatient` — per-patient case note.
- `cCases` — the "Operative Cases" block.

## Add a case (per patient)
1. New note from the **cPatient** template.
2. Set `Procedure:` to the procedure page link, e.g. `- "[[Lac Repair]]"` (add more links for multi-procedure cases).
3. Fill `Patient`, `Diagnosis`, `Date`.
4. Write **Clinical Course**; embed photos under **Operative Photographs** as `![[photo.jpg|500]]`.
5. Keep the `Clinical/Patient` tag.

> [!warning] PHI
> Use initials/MRN per your local policy. This system stores whatever you type — treat these notes as PHI.

## Show cases on a procedure page
Insert the **cCases** block anywhere in the procedure page. It renders:
- **Case Index** — Dataview table of all linked cases (always reliable).
- **Cases + Photographs** — DataviewJS that auto-embeds each linked case's course + photos inline (relies on transclusion rendering).
- A commented **manual fallback** (plain `![[case]]` transclusions) if you'd rather not use the query engine.

Live example: [[Laceration Repair]].

### Links
[[Clinical Administrative Workflow#Preoperative Preparation]]
