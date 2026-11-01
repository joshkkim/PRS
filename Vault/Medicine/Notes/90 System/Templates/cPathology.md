<%*
const regions = ["hand","craniofacial","head-neck","breast","trunk","lower-extremity","skin","aesthetic","general"];
const folders = ["Hand","Craniofacial","Head & Neck","Breast","Trunk","Lower Extremity","Skin","Aesthetic","General"];
let name = tp.file.title.startsWith("Untitled") ? await tp.system.prompt("Name (Title Case, no suffix)") : tp.file.title.replace(/\s*\((Pathology|Procedure|Consult|Reference)\)$/, "");
const region = await tp.system.suggester(folders, regions);
await tp.file.move("Notes/10 Clinical/" + folders[regions.indexOf(region)] + "/" + name + " (Pathology)");
-%>
---
type: pathology
region: <% region %>
status: stub
created: <% tp.file.creation_date("YYYY-MM-DD") %>
updated: <% tp.date.now("YYYY-MM-DD") %>
aliases:
  - <% name %>
source: []
attendings: []
tags: []
---
## Overview
%% 3–6 bullets: what it is, who gets it, what decision it forces %%

## Anatomy

## Embryology
%% Only if relevant; delete otherwise %%

## Presentation

## Physical Exam

## Workup
%% Imaging, labs; #### Differential at the end %%

## Classification

## Management
%% #### Nonoperative / #### Operative. Link the Procedure page rather than restating its steps %%

## Complications

## Pearls

## Attending Preferences
%% ### Dr. Name → #### YYYY-MM-DD → bullets %%

## Related
- Procedures:
- Consults:
- Papers:

## Sources

