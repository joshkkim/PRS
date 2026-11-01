## Operative Cases
<!-- Reusable block — paste into ANY procedure page. Auto-links patient case notes
     (made from the cPatient template) whose `Procedure` field links to THIS page.
     No editing needed: it keys off this.file.link. -->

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
// Auto-embeds the full note (clinical course + operative photos) for every
// patient case linked to THIS procedure page.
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

<!-- MANUAL FALLBACK (if you prefer no query engine): delete the two code blocks
     above and transclude specific cases directly, e.g.
     ![[Patient AB — 2026-07-01]]
     Each transclusion inlines that patient note's course + photos. -->
