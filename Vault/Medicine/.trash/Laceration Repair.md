---
Title: Laceration Repair
Authors: ""
Month: ""
Year: ""
Publisher:
Event: ""
Location: ""
Type:
Status:
Group:
DOI:
PMID: ""
PMCID: ""
Volume: ""
Issue: ""
Pages: ""
Date Created: 2026-07-01
tags:
  - Clinical
  - Clinical/Procedure
Project:
---
## Steps
1. **Order lidocaine first** — nursing can pull it.
2. **Exam + photographs.**
3. **Inject lidocaine**; gather supplies.
4. **Perform repair.**
5. **Complete administrative tasks.**

> [!todo] Placeholder
> Supply list — to be added.

## Operative Cases
<!-- Reusable block (from the cCases template). Auto-links patient case notes
     (cPatient template) whose `Procedure` field points to this page. -->

### Case Index
```dataview
TABLE WITHOUT ID
  file.link AS "Case",
  Patient AS "Patient",
  Diagnosis AS "Diagnosis",
  Date AS "Date"
FROM #Clinical/Patient
WHERE contains(Procedure, this.file.link)
SORT Date DESC
```

### Cases + Photographs
```dataviewjs
const here = dv.current().file.link;
const cases = dv.pages('#Clinical/Patient')
  .where(p => p.Procedure && dv.func.contains(p.Procedure, here))
  .sort(p => p.Date, 'desc');

if (cases.length === 0) {
  dv.paragraph("_No linked cases yet._");
} else {
  for (const p of cases) {
    const label = (p.Patient ?? p.file.name) + (p.Date ? " — " + p.Date : "");
    dv.header(4, label);
    dv.paragraph("![[" + p.file.name + "]]");
  }
}
```

### Links
[[Facial Injuries]] · [[Patient Cases — Usage]]
