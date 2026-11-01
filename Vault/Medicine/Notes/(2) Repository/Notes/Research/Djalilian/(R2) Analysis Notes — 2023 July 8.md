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
Created: 2023-07-07
tags:
  - Miscellaneous/Notion
  - Research/Processes/Analysis
  - Research/Processes/Coding
Project: "Migraine Lifestyle"
---
### Confounders

_Were included on all analyses_

|   |   |   |   |
|---|---|---|---|
|**Variable**|**Description**|**Present**|Significance|
|BMXBMI*|body mass index|X|O|
|BMXWT|weight (kg)|X||
|BMXHT|height (cm)|X|O|
|BMXWAIST|waist circumference|X||
|RXDUSE|prescription drug use in the past month (not 1999)|||
|RXDDRUG|specific prescription drugs taken (not 1999)|||
|PAD020|physical activity|||
|ALQ120Q|alcohol consumption frequency|||
|SMQ020|smoking status|||
|DMQMILIT|military service|X|O|
|ALQ130|alcohol consumption in the past year|||
|DMDHREDU|education level|X|O|
|RIDAGEYR*|age|X|O|
|RIAGENDR*|gender|X|O|
|INDFMPIR*|family income|X|O|
|DMDEDUC2|education level|X|O|
|DMDCITZN|citizenship status|X|O|

Some of these confounders will be optional and may not be included. * should likely always be included.

## Diabetes

dichotimizeniae on mean

|   |   |   |   |
|---|---|---|---|
|Variable|Description|Notes|Significance|
|LBXGH|glycohemoglobin||O|
|DIQ080|diabetes affect eyes, retinopathy|||
|DIQ010|diagnosed with diabetes|||
|LBXGLU|fasting blood glucose|||
|LBXGH|long-term blood glucose|||
|LBXINS|blood insulin|||
|DIQ040G|age of diabetes diagnosis|only 500 responses 2001-2002||
|BPXSY1|systolic blood pressure||O|
|BPXDI1|diastolic blood pressure||O|

_Diab.Log.X: diabetes logistic with extra confounders_

_Diab.Log.O: diabetes logistic without extra confounders_

  

**ADD THIS INTO THE MODEL: BPQ050B

## Bowel Disease

|   |   |   |   |
|---|---|---|---|
|Variable|Description|Notes|Significance|
|LBXCRP|crp|||
|LBXWBCSI|wbc|||
|LBDLYMNO|lymphocyte %|||
|LBDMONO|monocytes %|||
|LBDEO|eosinophils %|||
|LBDBA|basophils %|||
|LBXNEPCT|neutrophil %|||
|HSQ510|stomach or intestinal illness|||
|MCQ053|anemia||O|
|MCQ010|asthma||O|
|MCQ080|overweight|||

This paper did an association with IBD and depressive symptoms:

[https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5491086/](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5491086/)

  

_This one is not good for analysis. Ned to find additional variables._

## Hypertension

|   |   |   |   |   |   |
|---|---|---|---|---|---|
|Variable|Description|Notes|Significance|Description|Coding|
|BPQ040A|taking rx for htn||O|**Variable Name:** BPQ040A**SAS Label:** Taking prescription for hypertension**English Text:** Because of {your/SP's} (high blood pressure/hypertension), {have you/has s/he} ever been told to . . . take prescribed medicine?**Target:** Both males and females 16 YEARS - 150 YEARS|1 - Yes  <br>  <br>2 - No  <br>  <br>7,9 -  <br>Refused/Don’t know  <br>  <br>. - Missing|
|BPQ050A|*taking prescribed medication||O|**Variable Name:** BPQ050A**SAS Label:** Now taking prescribed medicine for HBP**English Text:** HELP AVAILABLE (Are you/Is SP) now taking prescribed medicine**English Instructions:** CAPI INSTRUCTION: DISPLAY EACH ACTIVITY CODED ''YES'' (CODE 1) FROM BPQ.040. DISPLAY FOR EACH ACTIVITY SHOULD READ AS FOLLOWS: RESPONSES: YES = 1, NO = 2, REFUSED = 7, DON'T KNOW = 9.**Target:** Both males and females 16 YEARS - 150 YEARS|1 - Yes  <br>  <br>2 - No  <br>  <br>7,9 -  <br>Refused/Don’t know  <br>  <br>. - Missing|
|BPQ050B|controlling weight|||**Variable Name:** BPQ050B**SAS Label:** Now controlling weight**English Text:** (Are you/Is SP) now controlling (your/his/her) weight or losing weight?**Target:** Both males and females 16 YEARS - 120 YEARS|1 - Yes  <br>  <br>2 - No  <br>  <br>7,9 -  <br>Refused/Don’t know  <br>  <br>. - Missing|
|BPQ050C|reducing salt/sodium||O|**Variable Name:** BPQ050C**SAS Label:** Now reducing salt/sodium**English Text:** (Are you/Is SP) now cutting down on salt or sodium in (your/his/her) diet?**Target:** Both males and females 16 YEARS - 120 YEARS|1 - Yes  <br>  <br>2 - No  <br>  <br>7,9 -  <br>Refused/Don’t know  <br>  <br>. - Missing|
|BPXSY1|systolic bp, 1st measure|take averages of these||**Variable Name:** BPXSY1**SAS Label:** Systolic: Blood pres (1st rdg) mm Hg**English Text:** Systolic: Blood pressure (first reading) mm Hg**Target:** Both males and females 8 YEARS - 150 YEARS|Range|
|BPXDI1|diastolic bp, 1st measure|||**Variable Name:** BPXDI1**SAS Label:** Diastolic: Blood pres (1st rdg) mm Hg**English Text:** Diastolic: Blood pressure (first reading) mm Hg**Target:** Both males and females 8 YEARS - 150 YEARS|Range|
|BPXSY2|systolic bp, 2st measure||O|**Variable Name:** BPXSY2**SAS Label:** Systolic: Blood pres (2nd rdg) mm Hg**English Text:** Systolic: Blood pressure (second reading) mm Hg**Target:** Both males and females 8 YEARS - 150 YEARS|Range|
|BPXDI2|diastolic bp, 2st measure||O|**Variable Name:** BPXDI2**SAS Label:** Diastolic: Blood pres (2nd rdg) mm Hg**English Text:** Diastolic: Blood pressure (second reading) mm Hg**Target:** Both males and females 8 YEARS - 150 YEARS|Range|
|BPQ020|told has HTN|||**Variable Name:** BPQ020**SAS Label:** Ever told you had high blood pressure**English Text:** {Have you/Has SP} ever been told by a doctor or other health professional that {you/s/he} had hypertension, also called high blood pressure?**Target:** Both males and females 16 YEARS - 150 YEARS|1 - Yes  <br>  <br>2 - No  <br>  <br>7,9 -  <br>Refused/Don’t know  <br>  <br>. - Missing|
|BPQ030|taking med for HTN|||**Variable Name:** BPQ030**SAS Label:** Told had high blood pressure - 2+ times**English Text:** {Were you/Was SP} told on 2 or more different visits that {you/s/he} had hypertension, also called high blood pressure?**Target:** Both males and females 16 YEARS - 150 YEARS|1 - Yes  <br>  <br>2 - No  <br>  <br>7,9 -  <br>Refused/Don’t know  <br>  <br>. - Missing|
|BPQ080|currently taking me for HTN|||**Variable Name:** BPQ080**SAS Label:** Doctor told you - high cholesterol level**English Text:** {Have you/Has SP} ever been told by a doctor or other health professional that {your/his/her} blood cholesterol level was high?**Target:** Both males and females 16 YEARS - 150 YEARS|1 - Yes  <br>  <br>2 - No  <br>  <br>7,9 -  <br>Refused/Don’t know  <br>  <br>. - Missing|
|LBXGH|glycohemoglobin||O|**Variable Name:** LBXGH **SAS Label:** Glycohemoglobin (%)**English Text:** Glycohemoglobin (%)**Target:** Both males and females 12 YEARS - 150 YEARS|range|
|LBXGLU|fasting plasma glucose|||**Variable Name:** LBXGLU**SAS Label:** Fasting Glucose (mg/dL)**English Text:** Fasting Glucose (mg/dL)**Target:** Both males and females 12 YEARS - 150 YEARS|range|
|LBXTC|total cholesterol|||**Variable Name:** LBXTC **SAS Label:** Total Cholesterol( mg/dL)**English Text:** Total Cholesterol( mg/dL)**Target:** Both males and females 6 YEARS - 150 YEARS|range|
|LBXTR|triglycerides|||**Variable Name:** LBXTR **SAS Label:** Triglyceride (mg/dL)**English Text:** Triglyceride (mg/dL)**Target:** Both males and females 12 YEARS - 150 YEARS|range|
|LBXMC|mean cell hemoglobin concentration|||**Variable Name:** LBXMC**SAS Label:** Mean Cell Hgb Conc. (g/dL) **English Text:** Mean cell hemoglobin concentration (g/dL)**Target:** Both males and females 1 YEARS - 150 YEARS|range|
|LBXMCHSI|mean cell hemoglobin (pg)|||**Variable Name:** LBXMCHSI**SAS Label:** Mean cell hemoglobin (pg)**English Text:** Mean cell hemoglobin (pg)**Target:** Both males and females 1 YEARS - 150 YEARS|range|
|**LBXHGB**|hemoglobin|||**Variable Name:** LBXHGB**SAS Label:** Hemoglobin (g/dL)**English Text:** Hemoglobin (g/dL)**Target:** Both males and females 1 YEARS - 150 YEARS|range|
|**LBXHCT**|hematocrit (%)|||**Variable Name:** LBXHCT**SAS Label:** Hematocrit (%)**English Text:** Hematocrit (%)**Target:** Both males and females 1 YEARS - 150 YEARS|range|

Htn_.Log.X: hypertension logistic with extra confounders_

Htn_.Log.O: hypertension logistic without extra confounders_

## Dyslipidemia

|   |   |   |   |
|---|---|---|---|
|Variable|Description|Notes|Significance|
|LBXTC|triglyercerides||O|
|LBDLDL|LDL||O|
|LBDTCSI|total cholesterol||O|
|LBXRBCSI|rbc|||
|LBXHGB|Hb|||

  

Dyslip_.Log.X: d_yslipidemia _logistic with extra confounders_

Dyslip_.Log.O: d_yslipidemia _logistic without extra confounders_

## Thyroid Disorders

|   |   |   |   |   |   |
|---|---|---|---|---|---|
|Variable|Description|Notes|Significance|Explan|Values|
|LBXT4|thyroxine|ug/dL|O|**Variable Name:** LBXT4**SAS Label:** Thyroxine (T4) (ug/dL)**English Text:** Thyroxine (T4) (ug/dL)**Target:** Both males and females 12 YEARS - 150 YEARS|range|
|LBXTSH|TSH||O|**Variable Name:** LBXTSH**SAS Label:** Thyroid stim hormone (TSH) (IU/L)**English Text:** Thyroid stimulating hormone (IU/L)**Target:** Both males and females 12 YEARS - 150 YEARS|range|
|WTSTH2YR|thryoid hormones subsample 2y||O|**Variable Name:** WTSTH2YR**SAS Label:** Thyroid hormones Subsample 2 yr Mec Wgt**English Text:** Thyroid hormones Subsample 2 yr Mec Wgt**Target:** Both males and females 12 YEARS - 150 YEARS||
|WTSTH4YR|thryoid hormones subsample 4y||O|||
|LBDT4SI|thyroxine|should be recoding nmol/L|O|SI VALUES||

Thy_.Log.X:_ Thyroid Disorders _logistic with extra confounders_

Thy_.Log.O:_ Thyroid Disorders _logistic without extra confounders_

Thy_.Log.O2:_ Thyroid Disorders _logistic without extra confounders, without WTSTH2YR + WTSTH4YR_

Thy_.Log.O3: O2, but remove LBXT4 for unusual values_

** do additional analysis looking at excluding WTSTH2/4YR or combinations of these ± additional confounders

  

  

### Current Progress

_Selected all variables from above and ran bivariate analysis using chi-squared and t-test._

Most promising: thyroid and

### Next Steps

Need to identify variables for LR

During meeting, explain how the results are conveyed

[[Migraine Lifestyle]]
