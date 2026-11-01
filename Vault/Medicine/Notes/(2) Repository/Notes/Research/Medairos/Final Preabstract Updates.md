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
Group: Medairos
DOI: ""
PMID: ""
PMCID: ""
Volume: ""
Issue: ""
Pages: ""
Created: "2023-09-29"
Date Created: ""
tags:
  - Miscellaneous/Notion
  - Research/Processes/Data
  - Research/Processes/Improvements
  - Research
Project: "Mixed Flora"
---
I was looking through the spreadsheet to see how we might address the question of WBC in the urine and timing of antibiotics. It looks like about half of our cohort had a urinalysis (the variables Bilirubin.pre, Blood.pre, etc). But we don't seem to have the urine microscopy results, which would include things like urine WBC and urine RBC. This is something we should look into for the next version, but if we can't get it for this deadline that's okay.

In terms of narrowing the antibiotic window, we could potentially do it manually by comparing the TREAT_PRE_RANGE intervals to the PX_DATE and see if antibiotics were given within 7 days. Admittedly that's a bit tedious, so if it can be done without us going through one-by-one that would be preferable. Make sure they aren't just pulling antibiotic orders that _start_ within 7 days of surgery, though. It should include any antibiotics that were given within that timeframe, so an antibiotic that started 10 days before surgery and continued until surgery should still count.

Let me know if that makes sense or if we should talk through that some more

[[Mixed Flora M1]] [[Mixed Flora M1]] [[Mixed Flora M1]]
