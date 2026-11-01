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
Created: "2022-11-16"
Date Created: ""
tags:
  - Miscellaneous/Notion
  - Research/Processes/Analysis
  - Research/Processes/Coding
  - Research
Project: "ACS NSQIP"
---
## Goals

The objective of this code is to create a way to quickly filter and clean the data for analysis. This code will cycle through each of the All.NSQIP files, extract the relevant data, do a preliminary clean, then save it to a specified location.

  

## Variable Definition

saveSite: file directory to save filtered files

studyName: string for unique file names

CPTcodes: CPT codes for sorting

  

## Workflow

Runs thru all the NSQIP.All SAV files; pulls out any encounters with the CPT code in any field: CPT, OTHERCPT_, CONCPT_.

  

Exports to the file save location of choice.
