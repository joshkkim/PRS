---
Title: Implementing Privacy-Focused AI for Clinical Note Data Extraction in Neonatal Brachial Plexus Palsy Care
Authors: Cox ML, Zirbes CF, Kim JK, Joh DY, Mithani SK, Allori AC, Li NY
Month: Oct
Year: "2025"
Publisher: "\n"
Event: Plastic Surgery The Meeting
Location: New Orleans, LA
Type: Presentation
Status: Published
Group: Li
DOI:
PMID: ""
PMCID: ""
Volume: ""
Issue: ""
Pages: ""
Date Created: ""
tags:
  - Research
  - Research/Projects/Products
  - Research/Database
Project: Pediatric Plexus Risk
---
## Text
Purpose Patient notes contain a wealth of information valuable for clinical decision-making, quality improvement, and tracking surgical recovery. However, manual extraction of this data is time-consuming and error-prone. Though large language models (LLMs) like ChatGPT could streamline the extraction of clinical data, the use of ChatGPT in healthcare is constrained by privacy concerns due to data being sent to external servers. LLMs run on a single computer could help overcome these barriers, facilitating real-time data collection to support clinical decision-making while ensuring patient privacy. We hypothesize that privacy-focused large language models can accurately extract critical clinical data from neonatal brachial plexus palsy (NBPP) patient notes, supporting clinical decision-making for surgery and postoperative outcome tracking while preserving patient privacy.

Methods A cohort of 355 NBPP patients from Duke University was identified using ICD codes for brachial plexus birth injuries, with preoperative clinical notes available for 86 patients. To extract critical clinical data, we used Llama 3.2, a large language model deployed via Ollama, an open-source platform enabling local execution of LLMs. Variables extracted including the presence of Horner's syndrome (yes/no), laterality (right/left), pseudomeningocele (yes/no), and functional scores across 15 Active Movement Scale (AMS) categories (scored 1 to 7). Structured prompting was used to guide model output, using queries such as "Extract the laterality of the injury (right/left)". For AMS scores, we prompted the model to extract each of the 15 functional scores from clinical notes. The output is a structured CSV (one row per patient). 

Results For structured data, such as laterality and Horner's syndrome, the model demonstrated strong performance: 94% accuracy, 96% sensitivity, and 91% specificity for laterality, and 93% accuracy, 99% sensitivity, and 75% specificity for Horner's syndrome. For pseudomeningocele identification, the model achieved 76% accuracy, 75% sensitivity, and 83% specificity. AMS scores showed variability in performance, with accuracies ranging from 58% to 71% across categories. These results highlight the model's strength in extracting categorical data but also reveal limitations in its ability to consistently extract granular numerical information, such as AMS scores.

Conclusions Privacy-focused, locally-run LLMs can accurately and securely extract key clinical data. The model performed well with structured categorical information but showed variability with granular numerical data. These findings highlight both the promise and limitations of AI-driven data extraction in clinical settings. Continued refinement, validation, and oversight will be essential to optimize AI tools for accurate, privacy-preserving data extraction in patient care and research.
### Links


