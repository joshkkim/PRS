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
Created: "2023-08-17"
Date Created: ""
tags:
  - Miscellaneous/Notion
  - Research/Processes/Analysis
  - Research/Processes/Coding
  - Research/Processes/Data
  - Research
Project: "Vertigo Medicare"
---
## Medicare D

- Refiltered based on the drug list provided (Clonazepam to Spironolactone) and ANS members
- Calculations for drugs:
    - Cost Per Claim per Drug = Tot_Drug_Cst / Tot_Clms [COST.CLAIM]
    - Cost Per Refill Per Drug = Tot_Drug_Cst / Tot_30day_Fills [COST.REFILL]
    - Cost Per Day Per Drug = Tot_Drug_Cst / Tot_Day_Suply [COST.DAY]
- Made US plots for each of them.
- Data is also provided

  

## Medicare B

- pulled from the data provided
- Calculations for Medicare B:
    - Totals_Separate: Just filtered out the total columns so we have the totals for each.
    - Totals_Together: Calculated totals based on the “GROUPING” column
    - Average_Separate: Blue column should be the desired values, with each value calculated for each HCPCS code separately
    - Average_Together: Same calculation, but this time combined using the “GROUPING” column
- _in essence, the “Separate” designation means that I calculated it separately. The “Together” designation means that similar procedures were grouped together. This is sort of what we discussed in our meeting._

[[Vertigo Medicare M1]]
