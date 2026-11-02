<%*
const regions = ["hand","craniofacial","head-neck","breast","trunk","lower-extremity","skin","aesthetic","general"];
const folders = ["Hand","Craniofacial","Head & Neck","Breast","Trunk","Lower Extremity","Skin","Aesthetic","General"];
let name = tp.file.title.startsWith("Untitled") ? await tp.system.prompt("Name (Title Case, no suffix)") : tp.file.title.replace(/\s*\((Pathology|Procedure|Consult|Reference)\)$/, "");
const region = await tp.system.suggester(folders, regions);
await tp.file.move("Notes/10 Clinical/" + folders[regions.indexOf(region)] + "/" + name + " (Procedure)");
-%>
---
type: procedure
region: <% region %>
status: stub
setting: or
created: <% tp.file.creation_date("YYYY-MM-DD") %>
updated: <% tp.date.now("YYYY-MM-DD") %>
aliases:
  - <% name %>
source: []
attendings: []
tags: []
---
## Indications
%% #### Decision Making for choosing this operation over alternatives %%

## Contraindications

## Anatomy

## Personal Prep
%% Your own to-do list before this case (reading, images to print, things to ask). Craniofacial skeletal cases: "Print CT head/face with 3D reconstructions, all views" %%
- [ ] 

## Setup
%% #### Preop · #### Equipment · #### OR (or #### Bedside) %%

## Steps
%% Numbered steps; sub-bullets; ⚠ pitfall on the step it belongs to %%
1. 

## Pitfalls

## Postop

#### Postop Plan
%% Copy-paste postoperative plan for the note or orders; keep it inside the code block so Obsidian shows a copy button %%
```text

```

## Complications

## Attending Preferences
### By Step
%% One row per setup item, numbered step, and closure item; one column per attending. Add a column for a new attending. Dated detail goes under ### Dr. Name below %%
| Step | Hoppe | Humphries |
|---|---|---|
| **Setup** | | |
| Positioning | | |
| Prep & drape | | |
| Markings | | |
| Antibiotics | | |
| Anesthesia & local | | |
| Equipment & implants | | |
| **Steps** | | |
| 1. | | |
| **Closure** | | |
| Deep closure | | |
| Skin closure | | |
| Drains | | |
| Dressing | | |
| Postop orders | | |

%% ### Dr. Name → #### YYYY-MM-DD → "Step n: what they do instead" %%

## Related
- Pathology:
- Consults:
- Papers:

## Sources

