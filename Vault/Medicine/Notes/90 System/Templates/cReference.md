<%*
const regions = ["hand","craniofacial","head-neck","breast","trunk","lower-extremity","skin","aesthetic","general"];
const folders = ["Hand","Craniofacial","Head & Neck","Breast","Trunk","Lower Extremity","Skin","Aesthetic","General"];
let name = tp.file.title.startsWith("Untitled") ? await tp.system.prompt("Name (Title Case, no suffix)") : tp.file.title.replace(/\s*\((Pathology|Procedure|Consult|Reference)\)$/, "");
const region = await tp.system.suggester(folders, regions);
await tp.file.move("Notes/10 Clinical/" + folders[regions.indexOf(region)] + "/" + name + " (Reference)");
-%>
---
type: reference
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

## Key Points

## Pearls

## Related

## Sources

