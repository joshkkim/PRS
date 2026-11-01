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
Created: "2022-09-25"
Date Created: ""
tags:
  - Miscellaneous/Notion
  - Miscellaneous/Career/Mentorship
  - Research
Project: ""
---
General questions

- How frequently do medical students access this tool? Is this something that many students rely on for projects?
    - If prevalent, what potential does it have to expedite chart review projects?

_it is pretty prevalent, extract of structured data elements. ICD codes, encounter IDs, CPT codes for orders, problem list orders. Does not have note text. Does have demographic information and dates of service. Types of stuff: analysis of kids who tested positive for COVID-19 and differentiate rates of diagnosis of asthma. Did a population level study. Also to do acute events assoc w administration of particular drug. Looked for a series of particular averse events. Can look at a larger population of patients. Depends on the types of conditions and questions as to whether or not this is the right way to go. Does the data I need exist in a standard format? Ie, if how many people were diagnosed with X and received Y, this is something to do. If want to know end of life goal discussion, cannot use this. But may be able to use this tool to narrow down which charts to look at. Need to be able to code R, Python are the best tools to use. Do have example code. Also have statistical analysis plans, ie identifying diabetics patients._

_PACE is the VM, mostly need this for the tools. Depending on comfort with programming and using SQL based queries. Can make more sense to use Deduce. Tool where you can punch in search terms, and pull out data for patients who fit those criteria. This is another way to narrow down chart review. Can also use it for a databased analysis. The problem is that the relationship between different data elements is not always completely obvious. However, if writing the code for Datamart can be clear._

_The other tool, and Duke does have fabulous documentation is SlicerDicer. MaestroCare Tool; is a possible way to go. Search tool to use within Epic and can select out patient populations. If you have the correct permissions, can get specific data elements on the selected patient population. IE, every kid with a genetic consult at the time of birth, and narrow down which kids to look at for chart review. Not a great structured element for genetic diagnosis._

_[ICD codes, can separate by date]_

**Specific Approval**

- What is the waiver timeframe; does it have to be resubmitted on a monthly basis?
- What about project costs; do new ones need to be submitted for each project?
- For IRB approval, we are only allowed to pull data elements we indicate in our IRB; is there anything against pulling the entire entry, and discerning what can be included afterwards?
- What does SQL database access mean?
- Can medical students submit IRBs on behalf of PI?
- For signed documents, does the PI need to sign these, or can I?
- **Can you add this tool to an existing IRB retrospectively? (ie through an amendment form)
    - If I am added to an IRB, can I make these modifications myself?

**Specific Use**

- basic question — but how does filtering work? (ie by provider, by MRN) _Can do this with the right IRB permissions. MRN is a crosswalk. Usually an exempt IRB. PATID: use to link the tables, but can also crosswalk to MRN. Provider ID: This is harder to do. Can get speciality, and can get clinic information. It is a little sticky because it can take a while to pop up. Can do a little work on the back end to lock those across. The trick is that they can change over time, so that is not something that can be taken on. Do have discharge department name; in patient is a little easier to deal with._
- can statisticians access data as well after download on the VM? Does this require additional IRB approval. _Staticians must all be on the IRB. Depending on who the staticians are, nearly all of them can access it._
- how does data storage occur? does this storage have to be paid for? _If it is in PACE, it is basically covered unless it is a huge datafile. Think of PACE as a really crappy laptop. Try to get a complex environment, because it will my life saner._

can reach out for each project, and make sure that the IRB can cover things.

~~

someone i can speak to coordinate projects 10-30 m?

Alexander C. Allori

**Lars Wagner: Kids with chronic illness — pediatric oncology could.**

**Breast Recon: Shelly Wong**

**Surgery: Lots of resources, have entire group called Surgical Outcomes.**

**Dr. Charles Scales**
