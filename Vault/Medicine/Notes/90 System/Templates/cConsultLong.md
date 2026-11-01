<%*
const regions = ["hand","craniofacial","head-neck","breast","trunk","lower-extremity","skin","aesthetic","general"];
const folders = ["Hand","Craniofacial","Head & Neck","Breast","Trunk","Lower Extremity","Skin","Aesthetic","General"];
let name = tp.file.title.startsWith("Untitled") ? await tp.system.prompt("Name (Title Case, no suffix)") : tp.file.title.replace(/\s*\((Consult)(, Long Form)?\)$/, "");
const region = await tp.system.suggester(folders, regions);
await tp.file.move("Notes/10 Clinical/" + folders[regions.indexOf(region)] + "/Long Form/" + name + " (Consult, Long Form)");
-%>
---
type: consult
form: long
region: <% region %>
status: stub
setting: bedside
created: <% tp.file.creation_date("YYYY-MM-DD") %>
updated: <% tp.date.now("YYYY-MM-DD") %>
short: "[[<% name %> (Consult)]]"
aliases:
  - <% name %> Long Form
source: []
attendings: []
tags: []
---
## Overview

## Triage

## Phone Call
%% What to ask and what to order before you arrive %%

## History

## Exam

## Workup

## Decision

## Bedside Procedure
%% Full technique, numbered %%
1. 

## Medications
%% Agents and doses (sourced) %%

## Supplies

## Dispo & Follow-up

## Documentation

## Complications
%% Incidence · prevention · recognition · management (table) %%

## Pearls

## Attending Preferences
![[<% name %> (Consult)#Attending Preferences]]

## Related
- Short form: [[<% name %> (Consult)]]

## Sources
