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
Created: "2023-03-28"
Date Created: ""
tags:
  - Miscellaneous/Notion
  - Research/Processes/Analysis
  - Research/Processes/Coding
  - Research/Processes/Improvements
  - Research
Project: "Hypospadias Repair"
---
## CRDM

- CRDM returns the highest count of patients with our chosen CPT codes
- Some patients DEDUCE returned were not captured by CRDM; manual chart review demonstrated that 1/10 patients had required surgeries. The majority did not even have a diagnosis of hypospadias.
- CRDM patients that failed to be captured had hypospadias procedures labelled as “Surgeries,” not “Procedures” (likely older categorization)

## DEDUCE

- DEDUCE returns a comparable number of patients, and is superior to SlicerDicer
- Notes data is highly accurate and does show utility. It can be optimized by calculating the days between the note signing and the procedure date on CRDM, which was done in our case. For most notes, I chose the note with the closest value.
    - To optimize this, I double-checked patients with multiple notes, thinking this could be indicative of a complication. This presumption was accurate.
    - I also double-checked notes with >50d between its generation and the procedure date. Mostly, notes still corresponded well.

## SlicerDicer

- SlicerDicer has minimal coverage of patients; DEDUCE is a superior tool

[[Hypospadias Repair O1]]
