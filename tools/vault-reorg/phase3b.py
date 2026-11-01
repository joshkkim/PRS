#!/usr/bin/env python3
"""Phase 3b: fix heading anchors, build Related sections, write Long Form archive. Run from vault root."""
import os, re, json, subprocess
import yaml

CL = 'Notes/10 Clinical'
ARCH = 'Notes/_Archive/Long Form'
BASE_REF = '08f1c8d'

A = {  # old heading -> {type: new heading}
    'Overview': {'pathology': 'Overview', 'procedure': 'Indications', 'consult': 'Urgency', 'reference': 'Overview'},
    'Epidemiology & Risk Factors': {'pathology': 'Overview'},
    'Pathophysiology': {'pathology': 'Overview'},
    'Presentation & Examination': {'pathology': 'Presentation'},
    'Differential Diagnosis': {'pathology': 'Workup'},
    'Classification & Decision Making': {'pathology': 'Classification', 'procedure': 'Indications', 'consult': 'Decision'},
    'Evaluation': {'procedure': 'Setup', 'consult': 'History'},
    'Equipment': {'procedure': 'Setup', 'consult': 'Supplies'},
    'OR Setup': {'procedure': 'Setup', 'consult': 'Supplies'},
    'Bedside Setup': {'procedure': 'Setup', 'consult': 'Supplies'},
    'Steps': {'consult': 'Procedure'},
    'Critical Steps': {'procedure': 'Pitfalls', 'consult': 'Procedure'},
    'Attending Deviations': {'*': 'Attending Preferences'},
    'Postoperative Care': {'procedure': 'Postop'},
    'Disposition & Follow-Up': {'procedure': 'Postop', 'consult': 'Dispo & Follow-up'},
    'Pearls': {'procedure': 'Pitfalls', 'consult': 'Procedure'},
    'Exam Points': {'pathology': 'Pearls', 'procedure': 'Pitfalls', 'consult': 'Procedure'},
    'Outcomes & Evidence': {'pathology': 'Management', 'procedure': 'Postop', 'consult': 'Dispo & Follow-up'},
    'History': {'*': None}, 'My Notes': {'*': None},
    'Links': {'*': 'Related'},
    'Indications': {'consult': 'Decision'}, 'Contraindications': {'consult': 'Decision'},
    'Anatomy': {'consult': 'Exam'}, 'Complications': {'consult': 'Dispo & Follow-up'},
    'Workup': {}, 'Management': {},
}

pages = {}
for dp, dn, fn in os.walk(CL):
    for f in fn:
        if f.endswith('.md'):
            p = os.path.join(dp, f)
            t = open(p, encoding='utf-8').read()
            fm = yaml.safe_load(re.match(r'^---\n(.*?)\n---\n', t, re.S).group(1))
            pages[f[:-3]] = dict(path=p, text=t, type=fm['type'])
alias = {}
for n, d in pages.items():
    fm = yaml.safe_load(re.match(r'^---\n(.*?)\n---\n', d['text'], re.S).group(1))
    for a in fm.get('aliases') or []:
        alias.setdefault(str(a), n)

LINK = re.compile(r'(!?)\[\[([^\]\|#\n]*?)(#[^\]\|\n\\]*)?(\\?\|[^\]\n]*)?\]\]')


def fix_anchor(anc, ttype, heads):
    h = anc[1:].strip()
    if h in heads:
        return anc
    m = A.get(h)
    if m is None:
        return '' if h not in heads else anc
    new = m.get(ttype, m.get('*', h if h in heads else None))
    if new and new in heads:
        return '#' + new
    return ''


def heads_of(text):
    return set(re.findall(r'^#{2,4} (.+?)\s*$', text, re.M))


for n, d in pages.items():
    t = d['text']

    def r(m):
        bang, tgt, anc, al = m.group(1), m.group(2), m.group(3), m.group(4) or ''
        tgt_name = tgt.strip() or n
        if not anc:
            return m.group(0)
        target = pages.get(tgt_name)
        if not target:
            return m.group(0)
        new = fix_anchor(anc, target['type'], heads_of(target['text']))
        if not tgt.strip() and not new:
            # in-page link to removed heading → plain text
            return (al.lstrip('\\|') if al else anc[1:])
        return f'{bang}[[{tgt}{new}{al}]]'
    d['text'] = LINK.sub(r, t)

# ---------- Related ----------
out_links = {n: set() for n in pages}
for n, d in pages.items():
    body = d['text'].split('\n## Sources', 1)[0]
    for m in LINK.finditer(body):
        tgt = m.group(2).strip()
        tgt = alias.get(tgt, tgt) if tgt not in pages else tgt
        if tgt and tgt in pages and tgt != n:
            out_links[n].add(tgt)
# old Links sections from the Phase-2 version
for n, d in pages.items():
    r = subprocess.run(['git', 'show', f'{BASE_REF}:Vault/Medicine/{d["path"]}'], capture_output=True, text=True,
                       cwd='/home/user/prs')
    old = r.stdout
    m = re.search(r'^## Links\s*\n(.*?)(?=^## |\Z)', old, re.S | re.M)
    if m:
        for lm in LINK.finditer(m.group(1)):
            tgt = lm.group(2).strip()
            tgt = alias.get(tgt, tgt) if tgt not in pages else tgt
            if tgt in pages and tgt != n:
                out_links[n].add(tgt)
    if old and not os.path.exists(os.path.join(ARCH, n + ' (Long Form).md')):
        os.makedirs(ARCH, exist_ok=True)
        flat = LINK.sub(lambda mm: (mm.group(4) or '|' + (mm.group(2) or mm.group(3) or '')).lstrip('\\|'), old)
        flat = re.sub(r'^type: (\w+)$', r'type: archive\noriginal_type: \1', flat, count=1, flags=re.M)
        open(os.path.join(ARCH, n + ' (Long Form).md'), 'w', encoding='utf-8').write(flat)
related = {n: set(v) for n, v in out_links.items()}
for n, v in out_links.items():
    for t in v:
        related[t].add(n)
LABEL = [('pathology', 'Pathology'), ('procedure', 'Procedures'), ('consult', 'Consults'), ('reference', 'References'),
         ('paper', 'Papers')]
for n, d in pages.items():
    lines = []
    for typ, lab in LABEL:
        items = sorted(t for t in related[n] if pages[t]['type'] == typ)
        if items:
            lines.append(f'- {lab}: ' + ' · '.join(f'[[{t}]]' for t in items))
    if os.path.exists(os.path.join(ARCH, n + ' (Long Form).md')):
        lines.append(f'- Pre-reorganization version: [[{n} (Long Form)|Long Form]]')
    rel = '\n'.join(lines)
    t = d['text']
    t = re.sub(r'(^## Related\n)(.*?)(?=^## |\Z)', lambda m: m.group(1) + rel + '\n\n', t, flags=re.S | re.M)
    t = t.replace('%%RELATED%%', rel)
    open(d['path'], 'w', encoding='utf-8').write(t)
print('pages', len(pages), 'archived', len(os.listdir(ARCH)))
