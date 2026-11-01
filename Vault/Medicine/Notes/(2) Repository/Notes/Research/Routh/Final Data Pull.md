---
Title: ""
Authors: ""
Month: ""
Year: ""
Publisher: ""
Event: ""
Location: ""
Type: ""
Status: ""
Group: Routh
DOI: ""
PMID: ""
PMCID: ""
Volume: ""
Issue: ""
Pages: ""
Created: "2050-06-08"
Date Created: ""
tags:
  - Miscellaneous/Notion
  - Research/Processes/Coding
  - Research/Processes/Data
  - Research
Project: "Hypospadias Repair"
---
  

## Additions

Added “ASA” and “PROCEDURE.MINUTES” for two-stage repairs only

  

### Columns Codes

If multiple of the same complication is present, the latest instance is selected. However, the total occurrences will be visible.

  

Pre-operative complications, >3d [A]

Gets the most recent

pod: pre-operative, days

pot: pre-operative, date

poc: pre-operative, count

  

Post-operative complications, >3d, first surgery [B]

Gets first instance

fod: pre-operative, days

fot: pre-operative, date

foc: pre-operative, count

  

Post-operative complications, >3d, second surgery, if applicable [C]

Gets first instance

sod: pre-operative, days

sot: pre-operative, date

soc: pre-operative, count

  

Post-operative complications, >3d after second surgery if two-staged or initial surgery if single staged [C2]

Boolean only

Purpose: look at only complications after the last procedure is carried out. For single-stage, this is just [B]. For double-stage, this is restricted to only complications after the second surgery.

  

Post-operative complications, in-between two stages if applicable [D]

Gets first instance

bod: pre-operative, days

bot: pre-operative, date

boc: pre-operative, count

  

Lazy hypos repair search, any procedure not within 2 weeks of original [E]

Gets the most recent

hod: pre-operative, days

hot: pre-operative, date

hoc: pre-operative, count

  

Vitals;

Considered at time of second surgery in two stages.

Surgical vitals: sv.

Current vitals: cv.

[[Hypospadias Repair O1]]
