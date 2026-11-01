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
Created: "2024-01-24"
Date Created: ""
tags:
  - Miscellaneous/Notion
  - Research/Processes/Coding
  - Research/Processes/Data
  - Research/Processes/Improvements
  - Research
Project: "PACE"
---
### Note 1

The cluster is a batch job cluster, make a reservation on a node or cluster. You get the reservation, and it performs the computation, and it returns the resources. This is typically hard to use with SQL if you need a database server process. It is typically existed that there is an existing SQL database. The nodes are behind a firewall. Usually if you need an actual database serve, we recommend you setup your own toolkit VM. If you could use SQL sematics, then SQL lite works fine.

Bottomline: Duke patient data is extremely well-protected. There is not really an interest in research being done on actual Duke patient data. For this to happen at all, it must happen thru PACE.

PACE has a SLURM Cluster, and it is separate from the DCC. Access is thru the Med Side. The resources are less, and it is locked down so it is harder to stand up for anything.

Tim Chilton? Supports sensitive data, not PACE specifically, but possibly. He supports the Research Toolkits. We have PRDN, and other resources not entirely familiar with. There is another calendar with Tim’s name, this would be specific to what is being done.\

Go in with more information, knowing background stuff.

**know how to run R in batchmode**

**package installs: in the programmer, Tom Balmat, programmer, and helps with the RStudio.**

- **- exclusive**

**this reserves an entire machine.**

- **- mem = 300G**

**reserve memory**

Mike Newton.

OnDemand — do everything through RStudio, this will solve the problem with databases.

### Note 2

There are specific things for PACE that I will have to self-study from the documentation whatever is there. Other things regarding running SLURM jobs, not just in PACE, that is fine.

Setup the Oracle SQL on my on the DCC. This is the thing that Tim Chilton can help with.

What Mike said is a SLURM cluster. Will have the same problems running it under SLURM as anyone else would have on the DCC. So besides the SLURM cluster in PACE, they also have stand alone VMs. in PACE.

### Note 3

interactive session, connection to PACE is rock solid. each time would need to set up again.

### Note 4

PACE is locked down, this stuff about what is needed is Mike Newton question. The email is saying ta

### Note 5

Tim Chilton: DCC only at the highest level.

Probably for basic SLURM would want to talk to you.

PACE is more difficult to use than the DCC. People would get frustrated with it, and break the rules.

Dont need Tim Chilton at this point, have something what is needed inside of PACE.

saving Mike for last.

### Note 6

sacct -u ****  
(historical and current information)  

sacct - e  
for fields  

scontrol show job  
more information about the job or node  

scontrol show node  
more information about the job or node  

squeue - -me  
your running jobs  

run - - pty bash -i

prompt changes to ie (core-44) now on a compute node

top  
(shows processes that are running)  

ldap

sinfo  
particular machines  

sinfo -p common

—exclusive —mem =300GB

### Note 7

There are two ways of running jobs in Slurm.

Takes the input and runs, and finishes. There are different ways.

SLURM specific:  
Interactive;  

1. reserve resources
2. there is a node***

SLURM:  
Interactive: “srun”, then “--pty -i”  

### Note 8

TIM CHILTON

- how do I run multiple processes
- how do I maintain the SQL connection

TOM BALMAT

- have access to machine in PACE cluster, and want to run as many database jobs as possible in a single RStudio session
- probably talk to both

Talk to Katie Kilroy

### Note 9

R cmdbatch

didnt specifc a partition, so gave you interactive sesion on common (core-44)
