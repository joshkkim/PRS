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
Created: "2023-08-24"
Date Created: ""
tags:
  - Miscellaneous/Notion
  - Research/Processes/Coding
  - Research/Processes/Improvements
  - Research
Project: "PACE"
---
# Prescriptions Data

[PCOR_RSH_PRESCRIBING_VW](https://sites.duke.edu/crdm/pcor_rsh_prescribing_vw/): Medication orders submitted by *any provider, not necessarily dispensed to patient

_Prescribed…yes exactly, a “med order” was created._

[PCOR_RSH_DISPENSING_VW*](https://sites.duke.edu/crdm/pcor_rsh_dispensing_vw/): Medications dispensed to the patient from any pharmacy, prescription from any source

_Dispensed is fills, yes.  It is a mix of Duke data and SureScripts data.  If duke pharmacy fills an RX, we know that and document it.  SureScripts is syndicated data centralized by EPIC and can include most any pharmacy that shares with Surescripts, which is most all big pharmacies and even local pharmacies.  The only caveat is that if you have self-pay, Medicaid, Tricare they aren’t part of the system so special populations are less likely to have fill evidence._

[PCOR_RSH_MED_ADMIN_VW](https://sites.duke.edu/crdm/pcor_rsh_med_admin_vw/): Medications specifically given to the patient by a *Duke provider, dispensed to patient

_Med_admin, yes, it is what we call MAR, med administration record.  In EPIC there would be a med order and then the MAR, action taken type records apply here.  There are many actions (delayed, refused, etc.) we filter to GIVEN or equivalent.  There can be a lot of records per encounter if say someone is getting chronic meds._

  

# Performance Statistics

- database live, supports 80TB and 300 simultaneous queries
- quickest at 1800 - 2230
- locked 2300 - 0600
- Materialized Views.
    
    - Usual: BI_ACE_VIEW.PCOR_RSH_MED_ADMIN_VW
    - Quicker: BI_ACE_VIEW.PCOR_RSH_MED_ADMIN_MV
