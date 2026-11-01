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
Group: Tang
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
Project: "Aesthetic Trend"
---
US Data Input:

Single Column: “Procedures” (To be searched verbatim)

International Input:

Two Columns: “Procedure” (For labelling purposes) and “Link” (Conduct a topic search, then copy the link to that search to the chart—used to extract topic code)

  

```R
library(gtrendsR)

# US Data  -------------------------------------------------

data0 <- read_excel("/Users/joshkikm/Desktop/Extracurricular/CTE:Leis/Google Trends Project/US Specific/Procedures List.xlsx")

output <- data.frame(row.names = NULL) %>% sapply('[', 1:250) # Creates a blank dataframe/list

addnterm <- " man" # Additional terms to be added

for(nurow in 1:nrow(data0)){
  query <- gtrends( # Queries Google Trends using gtrendsR package
    keyword = paste(as.character(data0[nurow,1]), addnterm, sep=""), # Keyword to be searched
    geo="US", # Geographic location
    time="all", # Time range
    gprop="web", # Type of search, in this case a websearch
    category=0,
    hl="en-US",
    compared_breakdown=F,
    low_search_volume=F, # Includes low volume results
    cookie_url="http://trends.google.com/Cookis/NID",
    tz=0,
    onlyInterest=T) # Only returns the relative interest, without all related keywords
  
  extract <- as.character(as.Date(query$interest_over_time$date)) %>% # Extracts the date information from the query list
    cbind(query$interest_over_time$hits) %>%  # Extracts the relative interest from the query list
    as.data.frame(row.names = NULL) %>%  # Coerces it into a dataframe type
    sapply('[', 1:250) # Fills out the dataframe to 250 rows, with NULL
  
  colnames(extract) <- c(paste(as.character(data0[nurow,1]), addnterm, sep=""), 
                         paste(as.character(data0[nurow,1]), addnterm, sep="")) # Renames the columns
  
  output <- output %>% cbind(extract) # Binds to the output dataframe
}

write.csv(output, "/Users/joshkikm/Desktop/Search_Man.csv", row.names=F) # Saves

# International Data  -------------------------------------------------

placeholder_ic <- c("US", "BR", "DE", "JP", "TR", "MX", "AR", "IT", "RU", "IN")

data0 <- read_excel("/Users/joshkikm/Desktop/Extracurricular/CTE:Leis/Google Trends Project/International/International Link List.xlsx")
str_replace_V <- Vectorize(str_replace)
data0 <- lapply(data0[,2], URLdecode) %>%
  str_replace_V("^.+q=", "") %>%
  cbind(data0[,-2],.) %>%
  drop_na() %>%
  filter(Link != "NA")

interest_countries <- "IN"
output <- data.frame(row.names = NULL) %>% sapply('[', 1:250) # Creates a blank dataframe/list

for(icountry in length(interest_countries)){  # Cycles through each country
  for(procedure_topic in 1:nrow(data0)){ # Cycles through each procedure
    if(!is.na(data0[procedure_topic,2])){
    query <- gtrends( # Queries Google Trends using gtrendsR package
      keyword = data0[procedure_topic, 2], # Keyword to be searched
      geo = interest_countries[icountry], # Geographic location
      time = "2018-03-15 2022-03-15", # Time range
      gprop="web", # Type of search, in this case a websearch
      category=0,
      hl="en-US",
      compared_breakdown=F,
      low_search_volume=F, # Includes low volume results
      cookie_url="http://trends.google.com/Cookis/NID",
      tz=0,
      onlyInterest=T) # Only returns the relative interest, without all related keywords
   
    extract <- as.character(as.Date(query$interest_over_time$date)) %>% # Extracts the date information from the query list
      cbind(query$interest_over_time$hits) %>%  # Extracts the relative interest from the query list
      as.data.frame(row.names = NULL) %>%  # Coerces it into a dataframe type
      sapply('[', 1:250) # Fills out the dataframe to 250 rows, with NULL
    
    colnames(extract) <- c(paste(data0[procedure_topic, 1], "_", interest_countries[icountry], sep=""),
                           paste(data0[procedure_topic, 1], "_", interest_countries[icountry], sep=""))# Renames the columns
    
    output <- output %>% cbind(extract) # Binds to the output dataframe
    }  
  }
  file_name <- "IntTopics_"
  output_name <- paste("/Users/joshkikm/Desktop/", file_name, interest_countries[icountry], ".csv")
  write.csv(output, output_name, row.names=F) # Saves
}







# Scrap Code  -------------------------------------------------

as.character(filter(countries, name=="AL HADD")[1])
# Finds country code, given fully capitalized country name
```

[[Aesthetic Trend]]
