<%*
const regions = ["hand","craniofacial","head-neck","breast","trunk","lower-extremity","skin","aesthetic","general"];
const folders = ["Hand","Craniofacial","Head & Neck","Breast","Trunk","Lower Extremity","Skin","Aesthetic","General"];
let name = tp.file.title.startsWith("Untitled") ? await tp.system.prompt("Name (Title Case, no suffix)") : tp.file.title.replace(/\s*\((Procedure)(, Long Form)?\)$/, "");
const region = await tp.system.suggester(folders, regions);
await tp.file.move("Notes/10 Clinical/" + folders[regions.indexOf(region)] + "/Long Form/" + name + " (Procedure, Long Form)");
-%>
---
type: procedure
form: long
region: <% region %>
status: stub
setting: or
created: <% tp.file.creation_date("YYYY-MM-DD") %>
updated: <% tp.date.now("YYYY-MM-DD") %>
short: "[[<% name %> (Procedure)]]"
aliases:
  - <% name %> Long Form
source: []
attendings: []
tags: []
---
## Overview

## Indications

## Contraindications

## Anatomy
%% Landmarks with distances, layers in order, neurovascular structures and variants with %, danger zones %%

## Personal Prep
![[<% name %> (Procedure)#Personal Prep]]

## Preoperative Planning
%% History and exam that change the plan · imaging · markings · consent (specific risks with rates) · optimization targets %%

## Equipment
%% Tray, power, implants and sizes, sutures by layer, special and backup equipment %%

## Anesthesia and Positioning
%% Anesthetic and blocks with doses, position, padding, tourniquet, prep and drape, antibiotics, time-out items %%

## Operative Technique
%% #### Variant per technique; numbered steps from incision to closure: landmark → instrument → action → amount; ⚠ pitfall and bailout on the step %%
1. 

## Intraoperative Problems
%% Each foreseeable problem: recognition → fix %%

## Closure and Dressing

## Postoperative Care
%% Orders, dressings, drains, splint position and duration, follow-up schedule %%

#### Postop Plan
![[<% name %> (Procedure)#Postop Plan]]

## Rehabilitation
%% Week-by-week protocol; return to activity and work %%

## Complications
%% Incidence · prevention · recognition · management (table) %%

## Outcomes
%% Key series and trials with numbers %%

## Pearls

## Attending Preferences
![[<% name %> (Procedure)#Attending Preferences]]

## Related
- Short form: [[<% name %> (Procedure)]]

## Sources
