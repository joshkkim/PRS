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
Created: "2022-05-21"
Date Created: ""
tags:
  - Miscellaneous/Notion
  - Research/Processes/Coding
  - Research
Project: "Laterality Méniére"
---
  

```R
data0 <- read_excel("/Users/joshkikm/Desktop/Extracurricular/Djalilian Lab/Online Perception/Analysis/Online_Perc_Data.xlsx") # Import Excel
data1 <- data0 %>% select(-Name, -No, -Date, -DOB, -Notes, -"filter_$") # Cleaning
new_names <- c("MRN", "Diagnosis", "Sex", "Hearing_Loss", "Headache", "Neck_Pain", "Otalgia", "Aural_Fullness", "Tinnitus")
data1 <- data1 %>% rename_with(~ new_names, all_of(colnames(data1)))
data1 <- data1 %>% dplyr::select(where(is.numeric)) %>% select(-MRN)
data1 <- data1[c("Hearing_Loss", "Headache", "Neck_Pain", "Otalgia", "Aural_Fullness", "Tinnitus")]

## Define function on other sheet

results0<-basic_stats(data1,cols1=1, cols2=ncol(data1))

is_all_numeric <- function(x) !any(is.na(suppressWarnings(as.numeric(na.omit(x))))) & is.character(x)
results0 <- results0 %>% mutate_if(is_all_numeric,as.numeric) # Converts all eligible characters to numeric

results0 <- results0 %>% mutate(Chi_Sig = ifelse(Chi_p<0.05, "Y", "N")) %>%
                         mutate(Fisher_Sig = ifelse(Fisher_p<0.05, "Y", "N"))


write.csv(results0, "Desktop/Meniere_Analysis.csv", row.names=F)
```

[[Laterality Méniére O1]] [[Laterality Méniére M1]]
