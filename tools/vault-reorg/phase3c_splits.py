#!/usr/bin/env python3
"""Phase 3c: content splits that create new pages. Run after phase3.py, before phase3b.py."""
import re, os

CF = 'Notes/10 Clinical/Craniofacial/'
TR = 'Notes/10 Clinical/Trunk/'


def cut(text, start_pat, end_pat):
    s = re.search(start_pat, text, re.M)
    if not s:
        raise SystemExit(f'missing {start_pat}')
    e = re.search(end_pat, text[s.end():], re.M)
    end = s.end() + e.start() if e else len(text)
    return text[s.start():end], text[:s.start()] + text[end:]


# ---------------- VPI ----------------
p = CF + 'Velopharyngeal Insufficiency Surgery (Procedure).md'
t = open(p, encoding='utf-8').read()
muscles, t = cut(t, r'^> \[!info\] Muscles of the velopharyngeal', r'^- Vascular supply of the relevant flaps')
geom = re.search(r'^- Port closure geometry:.*$', muscles, re.M)
hist, t = cut(t, r'^\*\*History\*\*\s*$', r'^\*\*Instrumented studies\*\*')
studies, t = cut(t, r'^\*\*Instrumented studies\*\*\s*$', r'^\*\*Consent\*\*')
subtypes, t = cut(t, r'^##### Subtypes of velopharyngeal dysfunction', r'^##### Choosing the operation')
t = t.replace('## Anatomy\n', '## Anatomy\n- Muscles, closure geometry: [[Velopharyngeal Insufficiency (Pathology)#Anatomy]]\n', 1)
t = t.replace('#### Preop\n', '#### Preop\n- History, exam, speech studies: [[Velopharyngeal Insufficiency (Pathology)#Workup]]\n', 1)
t = t.replace('#### Decision Making\n', '#### Decision Making\n- Subtypes and closure patterns: [[Velopharyngeal Insufficiency (Pathology)#Classification]]\n', 1)
open(p, 'w', encoding='utf-8').write(t)

hist_part, exam_part = hist.split('**Examination**', 1)
hist_part = hist_part.replace('**History**', '').strip()
exam_part = exam_part.strip()
studies = studies.replace('**Instrumented studies**', '#### Studies').replace('**Speech vocabulary worth knowing cold**', '#### Speech Terms')
subtypes = subtypes.replace('##### Subtypes of velopharyngeal dysfunction (get this right first: it determines whether surgery is even indicated)', '#### Subtypes')
subtypes = re.sub(r'^##### Subtypes of velopharyngeal dysfunction.*$', '#### Subtypes', subtypes, flags=re.M)
subtypes = re.sub(r'^##### Closure patterns.*$', '#### Closure Patterns', subtypes, flags=re.M)
fm = re.match(r'^---\n(.*?)\n---\n', open(p, encoding='utf-8').read(), re.S).group(1)
fm = re.sub(r'^type: procedure$', 'type: pathology', fm, flags=re.M)
fm = re.sub(r'^setting: .*\n', '', fm, flags=re.M)
fm = re.sub(r'^attendings:\n(- .*\n)+', 'attendings: []\n', fm + '\n', flags=re.M).rstrip('\n')
fm = re.sub(r'^aliases:\n(- .*\n)+', 'aliases:\n- Velopharyngeal Insufficiency\n- Velopharyngeal Dysfunction\n- VPI\n- VPD\n', fm + '\n', flags=re.M).rstrip('\n')
src = re.search(r'^## Sources\n(.*)$', open(p, encoding='utf-8').read(), re.S | re.M).group(1)
overview = """- **Velopharyngeal dysfunction (VPD):** failure to seal the port (velum anteriorly, lateral pharyngeal walls, posterior pharyngeal wall) during speech
- Hypernasal resonance, nasal air emission, weak pressure consonants, compensatory misarticulations (glottal stops, nasal and pharyngeal fricatives), nasal regurgitation
- Three subtypes, not interchangeable: **mislearning** (therapy only), **incompetence** (neuromuscular), **insufficiency** (structural; surgical)
- Function is a spectrum from **VPI to OSA**; every operation trades airway for closure
- Two decisions determine success: which anatomic deficit (short velum, malpositioned levator, poor lateral wall motion, fistula), and the **closure pattern on nasendoscopy**"""
body = f"""---
{fm}
---
## Overview
{overview}

## Anatomy
{muscles.strip()}
{geom.group(0) if geom else ''}

## Presentation
{hist_part}

## Physical Exam
{exam_part}

## Workup
{studies.strip()}

## Classification
{subtypes.strip()}

## Management
- Speech therapy for mislearning and treatable articulation errors; prosthesis as a bridge or if unfit for surgery
- Operation is chosen by deficit and closure pattern: [[Velopharyngeal Insufficiency Surgery (Procedure)#Indications]]

## Related
%%RELATED%%

## Sources
{src.strip()}
"""
open(CF + 'Velopharyngeal Insufficiency (Pathology).md', 'w', encoding='utf-8').write(body)

# ---------------- Inguinal hernia split ----------------
p = TR + 'Abdominal Wall Reconstruction (Procedure).md'
t = open(p, encoding='utf-8').read()
m = re.search(r'^#### Adult Open Inguinal Hernia Repair.*?(?=^## )', t, re.S | re.M)
if m:
    ing = m.group(0)
    t = t.replace(ing, '')
    t = t.replace('## Steps\n', '## Steps\n- Inguinal hernia (adult and pediatric): [[Inguinal Hernia Repair (Procedure)]]\n\n', 1)
    open(p, 'w', encoding='utf-8').write(t)
    fm = re.match(r'^---\n(.*?)\n---\n', t, re.S).group(1)
    fm = re.sub(r'^aliases:\n(- .*\n)+', 'aliases:\n- Inguinal Hernia Repair\n- Lichtenstein Repair\n- High Ligation\n', fm + '\n', flags=re.M).rstrip('\n')
    fm = re.sub(r'^attendings:\n(- .*\n)+', 'attendings: []\n', fm + '\n', flags=re.M).rstrip('\n')
    fm = re.sub(r'^status: \w+$', 'status: draft', fm, flags=re.M)
    src = re.search(r'^## Sources\n(.*)$', t, re.S | re.M).group(1)
    open(TR + 'Inguinal Hernia Repair (Procedure).md', 'w', encoding='utf-8').write(f"""---
{fm}
---
## Indications
- Symptomatic or enlarging inguinal or femoral hernia; pediatric inguinal hernia (patent processus vaginalis) [verify: indications summarized from the parent page]

## Steps
{ing.strip()}

## Related
%%RELATED%%

## Sources
{src.strip()}
""")
print('splits done')
