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
Created: "2023-05-01"
Date Created: ""
tags:
  - Miscellaneous/Notion
  - Research/Processes/Analysis
  - Research
Project: "Clinical Tinnitus"
---
> My PI’s current thought is to implement an ANOVA then do post-hoc analysis with t-tests. I was curious about whether there were more advanced analyses that we could conduct, or if this statistical approach would give proper coverage.

  

What your collaborator proposed is correct.  One consideration is the distribution of each of the 10 parameters. It’s possible that each one does not have a normal distribution.  So, you want to check that first.  If they do not, they you should use the Kruskal-Wallis test instead of the ANOVA.  It is like ANOVA but carried out on the ranks of the data. Then for the step-down tests, you would use the Wilcoxon rank sum test. So, it sounds like you would carry out these test for the pre period and for the post period.

In addition, you might want to test the difference between the pre and post timepoint.  For each parameter, you would calculate the difference between periods for each patient.  After that, you can do a couple of things.

- Separately, for each of the three groups, you can test whether the average difference is significantly different from zero using the paired t-test (if the data is normal) or the Wilcoxon signed rank test (if the data is not normal).
- You can also test the difference among and between groups with respect to the difference between time points using ANOVA or Kruskal-Wallis tests.

[[Tinnitus Clinical Trial M1]]
