---
Title: ""
Authors: ""
Month: ""
Year: ""
Publisher: ""
Event: ""
Location: ""
Type:
  - ""
Status:
  - ""
Group: Djalilian
  - Djalilian
DOI: ""
PMID: ""
PMCID: ""
Volume: ""
Issue: ""
Pages: ""
Created: 2022-12-12
tags:
  - Miscellaneous/Notion
  - Research/Processes/Analysis
  - Research/Processes/Protocol
Project: Tinnitus Migraine
---
Hey Josh! Hope your weekend is going great.

Summary:

**hypothesis 1:** Labs variations in patients with and without migraine (regardless of tinnitus)

**hypothesis 2:** Labs variations in patients with and without migraine (Who have tinnitus)

**Variables:**

- Confounders: (to be included in the model)

RIAGENDR: gender (1=MALE/2=FEMALE/.=MISSING)

RIDAGEYR: age of screening (numerical, from 0 to 84, 85 or more are coded 85, not sure what 0 means ... )

RIDRETH2: race, coded as seen below:

|   |   |   |   |   |
|---|---|---|---|---|
|1|Non-Hispanic White|3423|3423||
|2|Non-Hispanic Black|2273|5696||
|3|Mexican American|3393|9089||
|4|Other Race - Including Multi-Racial|287|9376||
|5|Other Hispanic|589|9965||
|.|Missing|0|9965||

RIDEXPRG: pregnancy status (1=PREGNANT/2=NON PREGNANT/3=NOT SURE/ .=MISSING)

BMXBMI: BMI (numerical)/ "."= Missing

- Labs:

LBXWBCSI : WBC (numerical)

LBXRBCSI: RBC (numerical)

LBXHGB: hemoglobin (numerical)

LBXPLTSI: platelet (numerical)

LBXCRP: CRP (numerical)   _This is the inflammation protein you once asked me about (CRP stands for: C-reactive protein, secreted by the liver in cases of inflammation)_

MPQ090: Migraine (1=YES/2=NO/ Other values (7,9,".") = missing) Do with the missing values as you wish, I left them in the files.

AUQ190: Tinnitus (1=YES/2=NO/ Other values (7,9,".") = missing) Do with the missing values as you wish, I left them in the files.

AUQ200: Frequency of tinnitus, see below:

|   |   |   |   |   |
|---|---|---|---|---|
|Code or Value|Value Description|Count|Cumulative|Skip to Item|
|1|Almost always,|263|263||
|2|At least once a day,|106|369||
|3|At least once a week,|170|539||
|4|At least once a month, or|205|744||
|5|Less frequently than once a month?|402|1146||
|7|Refused|0|1146||
|9|Don't know|15|1161||
|.|Missing|8332|9493||

(As per Dr. Mehdi, we can start with the clinically significant categorization: 1 and 2 merged: severe tinnitus/ 3-4-5: mild to moderate tinnitus/ others: missing. You can try other combinations too!)

**Analysis:**

1. bivariate (chi-square?): for every lab with the outcome (AUQ090) in each file.  
2. Multivariate analysis or linear regression? (Will see previous papers) : in the models, we must have the significant labs (p-value <0.05 in the bivariate) PLUS the confounders: age, race, ethnicity, and pregnancy status. The outcome is Migraine yes/no (MPQ090) in each file. [tinnitus variable is already sorted out for you in each file]  
3. In the Spss file with positive tinnitus only, we can look at AUQ 200 (frequency of tinnitus) and bivariate analysis with the labs.  

**Attachments:**

I have attached the following:

1. SPSS file migraine+/migraine - (regardless of tinnitus), in which you just look at migraine.
2. SPSS file migraine+/migraine - (where they are all selected to have tinnitus) in which you only do the analysis on M+ and M- as tinnitus+ is already filtered for you.
3. A picture from the literature displaying different labs associated with tinnitus (not helpful with the analysis, just for extra info)

Let me know if you have any questions! Please 🙂

Best,

Romy

[[Migraine Blood O1]]
