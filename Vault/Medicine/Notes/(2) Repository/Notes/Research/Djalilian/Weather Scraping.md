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
Created: "2022-05-26"
Date Created: ""
tags:
  - Miscellaneous/Notion
  - Research/Processes/Coding
  - Research
Project: "Otologic Trends"
---
  

```JavaScript
library(xts);library(tsbox);library(forecast);library(rnoaa)


# Pulling Data ------------------------------------------------------------


options(noaakey = "TcUyVESwNLBUnRbmtfNblBnegoAYvZnN")                          # Saves the API key; may not be relevant

station_list <- ghcnd_stations() %>%                                           # Retrieves full list of stations
  filter(last_year > 2012) %>%                                                 # Filters those which stopped reporting before 2012 
  filter(element=="TMIN") %>%                                                  # Filters for the desired measurement; can be looped but may be too cumbersome
  .[!duplicated(.$id),]                                                        # Saves only unique station IDs for that measurement

ghcndStates <- ghcnd_states()                                                  # saves full state list to avoid repeat retrieval

output0 <- data.frame()                                                        # Average temp
output1 <- data.frame()                                                        # Geographic data

for(statenum in 1:nrow(ghcndStates)){                                          # Cycles through each of the states
  print(ghcndStates$name[statenum])                                            # Print for progress check
  state_stations <- station_list %>%                                       
    filter(state==ghcndStates$code[statenum])                                  # Filters all stations for the state in the loop
  
  individual_State <- data.frame()                                             # Blank dataframes to add state weather data
  individual_State_geo <- data.frame()                                         # Blank dataframe to add geographic data
  
  if(!nrow(state_stations) > 1) next                                           # If there are no stations, will skip this state
  
  for(unique_stations in 1:nrow(state_stations)){                              # Loop through each station in the list (within state)
    query <- ghcnd(state_stations$id[unique_stations]) %>%                     # Retrieves data
      filter(element=="TMIN")                                                  # Gathers only data pertinent to weather parameter
    addelement <- query[, grepl("VALUE", names(query))] %>%                    # ****** Filters out the "VALUE" columns to average
      rowMeans(na.rm=T, dims=1) %>%                                            # Takes the averages of those values; these are replicate measurements made by the station
      cbind(query[,2:3], .)                                                    # Reintroduces the date columns
    
    names(addelement)= c("year", "month", state_stations$id[unique_stations])
    rm(query)

    geo_data <- data.frame(year = c("Latitude", "Longitude", "Elevation"),     # Creates geographic dataframe for appending
                           month = c("Latitude", "Longitude", "Elevation"),
                           station = c(state_stations$latitude[unique_stations], 
                                       state_stations$longitude[unique_stations], 
                                       state_stations$elevation[unique_stations]),
                           row.names=NULL)
    names(geo_data)= c("year", "month", state_stations$id[unique_stations])
    
    # Joins dataframes; code is slightly buggy and will duplicate the first entry in this order
    if(!nrow(individual_State)==0) individual_State <- full_join(individual_State, addelement, by = c("year", "month"))
    if(nrow(individual_State)==0) individual_State <- addelement
    
    
    if(!nrow(individual_State_geo)==0) individual_State_geo <- full_join(individual_State_geo, geo_data, by = c("year", "month"))
    if(nrow(individual_State_geo)==0) individual_State_geo <- geo_data
    
    
    rm(addelement)
    rm(geo_data)
    gc()
  }
  
  addstate <- individual_State %>%                                             # Prepares the data to add
    arrange(year, month) %>%                                                   # Sorts the data by year, then month ascending
    select(-year, -month) %>%                                                  # Removes the year and month (for averaging)
    rowMeans(na.rm=T, dims=1) %>%                                              # Averages the data across all stations (within the state) [this is the second averaging; the first averaging averages the multiple values returned by a single station]
    cbind(individual_State[,1:2], .)                                           # Reintroduces the year and date columns
  addstate$. <- addstate$. * .1                                                # Converts to °C; originally in tenths of °C
  names(addstate)= c("year", "month", ghcndStates$name[statenum])
  
  # Joins dataframe to the overall output
  if(nrow(output0)==0) output0 <- addstate
  if(!nrow(output0)==0) output0 <- full_join(output0, addstate, by = c("year", "month"))
  
  # Performs same operations as above, but on the geographic data
  addgeo <- individual_State_geo %>%
    select(-year, -month) %>%
    rowMeans(na.rm=T, dims=1) %>%
    cbind(individual_State_geo[,1:2], .)
  names(addstate)= c("year", "month", ghcndStates$name[statenum])
  
  if(nrow(output1)==0) output1 <- addgeo
  if(!nrow(output1)==0) output1 <- full_join(output1, addgeo, by = c("year", "month"))
  
  if(ncol(output0)>15) {                                                       # If the overall output exceeds 15 states, will export to Desktop
    
    output0 <- output0 %>%                                                     # Ordering the data by year and month
      arrange(year, month)
    
    write.csv(output0, paste("Desktop/TMIN", statenum, ".csv", sep=""), row.names=F)
    write.csv(output1, paste("Desktop/TMIN_geo", statenum, ".csv", sep=""), row.names=F)
    
    # Refresh the dataframes to prevent duplicate data
    output0 <- data.frame() 
    output1 <- data.frame() 
  }
  # Removes unneeded elements to save storage
  rm(unique_stations)

  rm(addstate)
  rm(addgeo)
  
  rm(individual_State)
  rm(individual_State_geo)
  
  gc()
}

# Joining -----------------------------------------------------------------


data1 <- list.files(path="/Users/joshkikm/Desktop/tmin", pattern="csv", full.names=T) %>%                  # Collects all files with pattern
  lapply(read_csv) %>%                                                         # Reads all files into a list
  reduce(full_join, by=c("year", "month")) %>%
  arrange(year, month)

data2 <- list.files(path="/Users/joshkikm/Desktop/tmin_geo", pattern="csv", full.names=T) %>%                  # Collects all files with pattern
  lapply(read_csv) %>%                                                         # Reads all files into a list
  reduce(full_join, by=c("year", "month"))

## If one chart only
data1 <- output0 %>%
  arrange(year, month)
data2 <- output1
####

names(data2) <- names(data1)                                                   # Makes names identical for rbind

data3 <- rbind(data2, data1) %>%                                               # Combines
  .[, !grepl(".x", names(.))]                                                  # Removes the duplicate columns (with the .x suffix)

write_xlsx(data3, "Desktop/TMIN_C_States.xlsx")
```

[[Otologic Trends A1]]
