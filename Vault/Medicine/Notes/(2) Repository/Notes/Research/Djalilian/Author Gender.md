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
Project: "ENT Authorship"
---
[[ENT Authorship M1]]
Input: Two Columns: “Journal” (To be Exactly Matched) and “Inclusion Keywords”

  

```R
# Filtering ---------------------------------------------------------------


data1 <- list.files(path="/Users/joshkikm/Desktop/Extracurricular/Djalilian Lab/Author Gender/References/Journals/Cancer Journals", pattern="csv", full.names=T) %>%                  # Collects all files with pattern
  lapply(read_csv) %>%                                                         # Reads all files into a list
  rbindlist()                                                                  # Combines the list into a single dataframe

data1 <- data1 %>% rename(Journal="Source title")%>% 
                   rename(Citations="Cited by") %>%
                   rename(PMID="PubMed ID") %>%
                   rename(Keywords="Index Keywords")
# Remove spaces from column names

keywrd <- read_excel("/Users/joshkikm/Desktop/Extracurricular/Djalilian Lab/Author Gender/Data/Input.xlsx")
keywrd <- keywrd[,2] %>% filter(!is.na(keywrd[,2])) %>% pull() %>% paste0(collapse="|")
# Imports keywords data set and cleans

data1 <- data1 %>% filter(grepl(keywrd, Title, ignore.case=T)); rm(keywrd)
# Filters based on filter list

data1 <- data1 %>% filter(Citations > 233) %>% arrange(desc(Citations)) %>% distinct(PMID, .keep_all=T)
# Filter by citation count, and keeps distinct

write.csv(data1, "/Users/joshkikm/Desktop/Filtered_Raw.csv", row.names=F)


# Cleaning ----------------------------------------------------------------
# After manual sorting.


data1 <- read_excel("/Users/joshkikm/Desktop/Second Pass.xlsx")

data1 <- data1 %>% mutate(Country=sapply(strsplit(sapply(strsplit(Affiliations, ";"), '[', 1), ","), tail, 1))
data1$Country <- substring(data1$Country, 2)
# Returns country

data1 <- data1 %>% mutate(US_Origin = ifelse(Country=="United States", 1, 0))
# Binary return, if country is US

data1 <- data1 %>% mutate(aff_total=sapply(strsplit(Affiliations, ";"), '[', 1))
# Takes the overall affiliations list

data1$aff_total[is.na(data1$aff_total)] <- 0
data1 <- data1 %>%
  mutate(aff_0=sapply(strsplit(str_before_nth(aff_total, ",", str_count(aff_total, ",")-0), ","), tail, 1)) %>%
  mutate(aff_1=sapply(strsplit(str_before_nth(aff_total, ",", str_count(aff_total, ",")-1), ","), tail, 1)) %>%
  mutate(aff_2=sapply(strsplit(str_before_nth(aff_total, ",", str_count(aff_total, ",")-2), ","), tail, 1)) %>%
  mutate(aff_3=sapply(strsplit(str_before_nth(aff_total, ",", str_count(aff_total, ",")-3), ","), tail, 1)) %>%
  mutate(aff_4=sapply(strsplit(str_before_nth(aff_total, ",", str_count(aff_total, ",")-4), ","), tail, 1))
# Returns the last 4 elements of Affiliations for manual sorting
## ****## ****## ****## ****## ****## ****## ****## ****## ****## ****## ****## ****## ****## ****

t20_r <- c("Harvard") %>% paste0(collapse="|")
t50_r <- c("Irvine") %>% paste0(collapse="|")

t20_p <- c("Harvard") %>% paste0(collapse="|")
t50_p <-c("Irvine") %>% paste0(collapse="|")
  
rank_sorting <- rank_sorting %>% 
  mutate(Tier = case_when(grepl(t20_r, Affiliations, ignore.case=T) ~ "T20",
                          grepl(t50_r, Affiliations, ignore.case=T) ~ "T50",
                          TRUE ~ "Unranked"))
# Adds tier list based on institution. Can also re-purpose to check state location, such as East Coast or Midwest.

temp_names <- data.frame("","")
colnames(temp_names) <- c("First_Author", "Last_Author")
# Creates temporary data frame

for(row in 1:nrow(data1)) {
  temp_names[row,] = c(pubmed_author(data1$PMID[row], place="first"), 
                                          pubmed_author(data1$PMID[row], place="last"))
  print(paste("entry ", row, sep=""))
}
data1 <- cbind(data1, temp_names)
# Retrieves author names from PubMed

data1 <- data1$First_Author %>% sub(",.*", "", .) %>%
  paste(" et al", sep="") %>%
  cbind(data1, Author=.)
# Adds "Author et al."

write.csv(data1, "/Users/joshkikm/Desktop/New_List.csv", row.names=F)
# Saves file
```

[[ENT Authorship M1]]
