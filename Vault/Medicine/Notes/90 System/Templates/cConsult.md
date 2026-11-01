<%*
const regions = ["hand","craniofacial","head-neck","breast","trunk","lower-extremity","skin","aesthetic","general"];
const folders = ["Hand","Craniofacial","Head & Neck","Breast","Trunk","Lower Extremity","Skin","Aesthetic","General"];
let name = tp.file.title.startsWith("Untitled") ? await tp.system.prompt("Name (Title Case, no suffix)") : tp.file.title.replace(/\s*\((Pathology|Procedure|Consult|Reference)\)$/, "");
const region = await tp.system.suggester(folders, regions);
await tp.file.move("Notes/10 Clinical/" + folders[regions.indexOf(region)] + "/" + name + " (Consult)");
-%>
---
type: consult
region: <% region %>
status: stub
setting: bedside
created: <% tp.file.creation_date("YYYY-MM-DD") %>
updated: <% tp.date.now("YYYY-MM-DD") %>
aliases:
  - <% name %>
source: []
attendings: []
tags: []
---
## Urgency
%% How fast, and what makes it an emergency %%

## History
%% What to establish on the phone and at the bedside %%

## Exam

## Workup

## Decision
%% Bedside vs OR vs clinic, with the thresholds %%

#### Staffing Checklist
%% What to have ready before calling the attending %%

## Procedure

## Supplies

## Dispo & Follow-up

## Note Template

## Attending Preferences

## Related
- Pathology:
- Procedures:

## Sources

