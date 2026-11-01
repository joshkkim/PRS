<%*
const regions = ["hand","craniofacial","head-neck","breast","trunk","lower-extremity","skin","aesthetic","general"];
const folders = ["Hand","Craniofacial","Head & Neck","Breast","Trunk","Lower Extremity","Skin","Aesthetic","General"];
let name = tp.file.title.startsWith("Untitled") ? await tp.system.prompt("Name (Title Case, no suffix)") : tp.file.title.replace(/\s*\((Pathology)(, Long Form)?\)$/, "");
const region = await tp.system.suggester(folders, regions);
await tp.file.move("Notes/10 Clinical/" + folders[regions.indexOf(region)] + "/Long Form/" + name + " (Pathology, Long Form)");
-%>
---
type: pathology
form: long
region: <% region %>
status: stub
created: <% tp.file.creation_date("YYYY-MM-DD") %>
updated: <% tp.date.now("YYYY-MM-DD") %>
short: "[[<% name %> (Pathology)]]"
aliases:
  - <% name %> Long Form
source: []
attendings: []
tags: []
---
## Overview

## Epidemiology

## Pathophysiology

## Anatomy
%% Landmarks with distances, layers in order, neurovascular structures and variants with %, danger zones %%

## Embryology

## Classification
%% Every system in full %%

## Presentation

## Physical Exam

## Workup

## Differential

## Nonoperative Management

## Operative Management
%% Options with indications for each; algorithm %%

## Complications
%% Incidence · prevention · recognition · management (table) %%

## Prognosis

## Special Populations

## Pearls

## Attending Preferences
![[<% name %> (Pathology)#Attending Preferences]]

## Related
- Short form: [[<% name %> (Pathology)]]

## Sources
