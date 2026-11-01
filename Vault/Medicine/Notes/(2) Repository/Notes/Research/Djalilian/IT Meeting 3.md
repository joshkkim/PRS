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
Created: "2024-02-07"
Date Created: ""
tags:
  - Miscellaneous/Notion
  - Research/Processes/Coding
  - Research/Processes/Data
  - Research
Project: "PACE"
---
**Balmat**

…

The tools using, SLURM, RStudio, these are the same whether in DCC or in PACE.

Idea: basically running queries in parallel but I am manually starting each of these processes.

Have to keep up with these processes.

Parallel processing within R. There are 2 basic packages: the “parallel” and “snow” packages. The parallel package is superior. Parallel gives you parallel versions.

Parallel programming in R is straightfoward. Once comfortable with the apply functions, they are iterators.

R will recreate the objects each time the object is well defined. The lapply functions get iteration without recreation of the objects. This is the key to efficient programming in R. Once you get these down converting them to parallel is very easy.

  ~

Use apply:

Generate a list of paired numbers. Pass this into PPAR lapply() and compose the select statement within this apply function. Then, launch the query. The query would have the starting and ending N.

Running script per subset. Could place all code below the cohort subset place that into a function and call that function within lapply.

W the lapply, need to execute a function. Can define function directly in, but can also call a saved function.  This way, you are basically executing a block of code. There is always one return value.

source() — executes code from a file. Once you have a static block of code, you can move it out into a file and source(). Makes the scripts more readable.

Could also create a package.

Possibly:

creating a list, each list having the cohort subset information.

Put vars into a list, put into par lapply. Could call the function do all of the queries, and then save the output file.

- **If you can request in parallel then it is the most efficient. More efficient to request multiple queries in parallel than to do them sequentially. But could be difficult to harness.

####

In general, if the code works in RStudio, it is pretty much set to go in the SLURM. SLURM will run in original. In RStudio is acting as the IDE.

Once you get parallelization done, migrating to the command line and R will not be a big deal.

One important consideration: The beauty of SLURM is you can submit R scripts in batch mode. They just go off and run and the session never expires. With PACE, you have to request a number of hours.

####

parallel processing — partiioning CPUs etc.

####

partitions:

use gpu for more selective access vs common?

gpu uses NVIDIA for efficient math operations. probably dont need/cant use for queries

walltime

Put ~ 6-8. If you put a large request with large walltime, you will withhold resources from other users. If you request too much for large periods of time, and small utilization, then will kill jobs.

68 vCPUs and 320 G of memory [limits]

CPU (Threads)

# parallel processes efficiently run

RAM

Additional Slurm arguments

None for now

Singularity Container File

Contains the R studio image.

####

Install packages:

not installed at defaul.

###

under R file, one of the buttons should be upload.

###

For Linux, do a DS_ENDLESS connection.

   install packages and try OBDC connection (likely not possible)
