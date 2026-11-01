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
Created: "2022-12-18"
Date Created: ""
tags:
  - Miscellaneous/Notion
  - Research/Processes/Analysis
  - Research/Processes/Coding
  - Research
Project: "Statistical Management"
---
### Basic Procedure

1) Turn all non-responses and NA into standardized NAs

2) Convert categorical variables into factors; they do not need to be separated out

a) When factorized, the first factor will be the reference. The OR will be interpreted relative to this reference factor.

3) Ensure that cross-tabs of all variable combinations are sensible. For example, when examining pregnancy and gender, only females will be pregnant. This represents an incompatible cross-tabulation.

4) Run the model. outcome ~ .
