---
Title: 'Predictive Analytics in Neonatal Brachial Plexus Palsy: A Machine Learning Model Using Structured Data and Textual Clinical Notes for Surgical Risk Assessment

  '
Authors: Cox M, Kim JK, Joh DY, Pyle C, Smith BW, Mithani SK, Allori AC, Li NY
Month: Sept
Year: '2024

  '
Publisher: ASPS
Event: Plastic Surgery The Meeting
Location: San Diego, CA
Type: Presentation
Status: Published
Group: Li
DOI: '

  '
PMID: '

  '
PMCID: '

  '
Volume: '

  '
Issue Number: null
Pages: '

  '
tags:
- Research/Projects/Products
- Research/Database
Project: Pediatric Plexus Risk
created: null
---

# Abstract

Purpose Brachial plexus birth injury (BPBI) may cause long-term functional disabilities in the affected upper extremity. Predicting which patients are likely to undergo nerve grafting and/or transfer can enhance medical decision-making by facilitating close follow-up, therapy, and when appropriate, surgical intervention. Here, we sought to develop a machine-learning model to predict the risk of requiring a nerve reconstruction in patients with BPBI and identify risk factors for progression to surgery. Methods A single-institution retrospective study was performed on patients (aged 1 year or younger) with BPBI from January 2014 to September 2023. Variables with redundant features (Pearson coefficient > 0.6) or those missing over 80% of values were excluded. Term Frequency-Inverse Document Frequency (TF-IDF) was used to extract data from the initial clinical note evaluating brachial plexopathy. The primary outcome was any nerve procedure. Following an initial logistic regression, two random forest models were developed as a part of this study. The first was a model utilizing structured data only, including clinical and demographic features. A second model employed a combination of structured data and unstructured clinical notes. We compared the performance of both models to assess the optimal approach to predicting surgical intervention risk. Results 355 patients were included in model development, with 57.2% females, median diagnosis age of 36 days (IQR [0-109 days]) and median BMI of 15.0 (IQR [13.5-17.1]). Other features included area deprivation index (Mean [SD] = 61.6 [22.6]), Elixhauser score (Mean [SD] = 0.1[0.3]), and race (27.0% White, 40.6% Black). A logistic regression model using these variables showed a significant association between higher BMI and nerve reconstruction (p=0.04, OR=1.49, 95% CI=[1.01, 2.20]). Utilizing these seven features in the random forest model for structured data achieved an AUC of 0.77 (SE±0.07) and accuracy of 0.83 (SE±0.04). The variables with the greatest impact on model predictions were BMI and age of evaluation. The model utilizing both structured features and unstructured notes achieved an AUC of 0.94 (SE±0.06) and accuracy of 0.94 (SE±0.02). The most important words as identified by Gini Importance were "concerns" and "weakness". Conclusions Two machine learning models were developed to predict the need for nerve reconstruction in BPBI. In the first model using structured variables, BMI was the most important predictor, consistent with the rationale that larger babies have more significant traction and avulsion injuries at birth. Age of evaluation was the second most important factor, indicating that a delay in referral for BPBI evaluation may put a child at greater risk for requiring nerve reconstruction. The second "multimodal" model was trained on both structured data and unstructured clinic notes. The multimodal model demonstrated superior performance compared to the structured-variable-only model, with improved predictive capability as early as the first encounter. Therefore, a multimodal machine learning approach that merges structured clinical features with unstructured notes can serve as a valuable adjunct to clinical decision-making, aiding in early identification of patients that may benefit most from timely surgical intervention.

# Notes
