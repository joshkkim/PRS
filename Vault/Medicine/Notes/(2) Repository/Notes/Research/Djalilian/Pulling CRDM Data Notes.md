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
Group: Djalilian
DOI: ""
PMID: ""
PMCID: ""
Volume: ""
Issue: ""
Pages: ""
Created: "2023-03-18"
Date Created: ""
tags:
  - Miscellaneous/Notion
  - Research/Processes/Coding
  - Research
Project: "PACE"
---
## XREF MRNs

- “0000” and “M000” are Raleigh or Duke Regional old MRNs
- XREF.ID_TYPE = 14
    - Filters out for more recent MRNs
    - Other MRNs will not work in the current system

## General Searching

- inner_join will typically run quicker

  

## Latest Dates

- **SELECT** **max**(admit_date) **FROM** BI_ACE_VIEWS.PCOR_RSH_ENC_MV

  

## Limitations

- must be highly specific and precise regarding data pulled
    - despite this, sometimes groupings are not perfect
- seems to be based on billing
- outside of Duke not captured: CareEverywhere excluded
- data before April 2014 will not be as reliable
    - this was demonstrate with errant patient pulling
        
        [[Mike Meeting May]]
