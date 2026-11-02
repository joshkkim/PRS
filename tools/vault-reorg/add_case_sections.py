#!/usr/bin/env python3
"""Add Personal Prep, Postop Plan and the Attending Preferences section to every procedure page.

Short page (single source of truth, user-editable):
  ## Personal Prep            blank checklist, before ## Setup
  #### Postop Plan            blank copy-paste block, end of ## Postop (before #### Outcomes)
  ## Attending Preferences    added empty if absent. ### By Step is a list written only when an attending
                              preference exists (one line per step that varies); this script never adds it
Long form: embeds all three from the short page.

Idempotent: skips anything already present.
usage: add_case_sections.py [--dry] [files...]   (default: every procedure page)
"""
import pathlib, re, sys

VAULT = pathlib.Path(__file__).resolve().parents[2] / 'Vault/Medicine/Notes/10 Clinical'
SHORT_ORDER = ['Indications', 'Contraindications', 'Anatomy', 'Personal Prep', 'Setup', 'Steps', 'Pitfalls', 'Postop',
               'Complications', 'Attending Preferences', 'Related', 'Sources']
LONG_ORDER = ['Overview', 'Indications', 'Contraindications', 'Anatomy', 'Personal Prep', 'Preoperative Planning',
              'Equipment', 'Anesthesia and Positioning', 'Operative Technique', 'Intraoperative Problems',
              'Closure and Dressing', 'Postoperative Care', 'Rehabilitation', 'Complications', 'Outcomes', 'Pearls',
              'Attending Preferences', 'Related', 'Sources']
CT_LINE = '- [ ] Print CT head/face with 3D reconstructions, all views'
CT_PAGES = {'Cranioplasty', 'Facial Fracture ORIF', 'Mandible ORIF and MMF', 'Nasal Fracture Reduction',
            'Orbital Floor Repair', 'Posterior Vault Remodeling', 'ZMC Fracture ORIF', 'Alveolar Bone Graft',
            'Dermoid Cyst Excision', 'Fibula Free Flap', 'Scapular Free Flap'}
POSTOP_PLAN = ['#### Postop Plan', '```text', '', '```']


def split_fm(t):
    m = re.match(r'^---\n(.*?)\n---\n', t, re.S)
    return t[:m.end()], t[m.end():], m.group(1)


def heads(lines):
    return [(i, l[3:].strip()) for i, l in enumerate(lines) if l.startswith('## ')]


def section_span(lines, name):
    hs = heads(lines)
    for k, (i, h) in enumerate(hs):
        if h == name:
            return i, (hs[k + 1][0] if k + 1 < len(hs) else len(lines))
    return None


def insert_section(lines, name, order, body):
    """Insert '## name' + body before the first existing section that comes after it in order."""
    pos = order.index(name)
    at = len(lines)
    for i, h in heads(lines):
        if h in order and order.index(h) > pos:
            at = i
            break
    while at > 0 and not lines[at - 1].strip():
        at -= 1
    block = ([''] if at > 0 else []) + [f'## {name}'] + body + ['']
    rest = lines[at:]
    while rest and not rest[0].strip():
        rest = rest[1:]
    return lines[:at] + block + rest



def do_short(p, dry):
    t = p.read_text()
    head, body, fm = split_fm(t)
    lines = body.rstrip('\n').split('\n')
    name = p.stem[:p.stem.rindex(' (')]
    did = []
    if not section_span(lines, 'Personal Prep'):
        lines = insert_section(lines, 'Personal Prep', SHORT_ORDER, [CT_LINE, '- [ ] '] if name in CT_PAGES else ['- [ ] '])
        did.append('prep')
    if '#### Postop Plan' not in lines:
        if not section_span(lines, 'Postop'):
            lines = insert_section(lines, 'Postop', SHORT_ORDER, POSTOP_PLAN)
        else:
            s, e = section_span(lines, 'Postop')
            at = next((i for i in range(s + 1, e) if lines[i].startswith('#### ')), e)
            while at > s + 1 and not lines[at - 1].strip():
                at -= 1
            lines = lines[:at] + [''] + POSTOP_PLAN + [''] + [l for l in lines[at:]][(1 if at < len(lines) and not lines[at].strip() else 0):]
        did.append('plan')
    if not section_span(lines, 'Attending Preferences'):
        lines = insert_section(lines, 'Attending Preferences', SHORT_ORDER, [])
        did.append('ap')
    if did and not dry:
        p.write_text(head + '\n'.join(lines) + '\n')
    return did


def do_long(p, short_title, dry):
    t = p.read_text()
    head, body, fm = split_fm(t)
    lines = body.rstrip('\n').split('\n')
    did = []
    if not section_span(lines, 'Personal Prep'):
        lines = insert_section(lines, 'Personal Prep', LONG_ORDER, [f'![[{short_title}#Personal Prep]]'])
        did.append('prep')
    emb = f'![[{short_title}#Postop Plan]]'
    if emb not in body:
        if not section_span(lines, 'Postoperative Care'):
            lines = insert_section(lines, 'Postoperative Care', LONG_ORDER, ['#### Postop Plan', emb])
        else:
            s, e = section_span(lines, 'Postoperative Care')
            while e > s + 1 and not lines[e - 1].strip():
                e -= 1
            lines = lines[:e] + ['', '#### Postop Plan', emb] + lines[e:]
        did.append('plan')
    if not section_span(lines, 'Attending Preferences'):
        lines = insert_section(lines, 'Attending Preferences', LONG_ORDER, [f'![[{short_title}#Attending Preferences]]'])
        did.append('ap')
    if did and not dry:
        p.write_text(head + '\n'.join(lines) + '\n')
    return did


def main():
    args = [a for a in sys.argv[1:] if a != '--dry']
    dry = '--dry' in sys.argv
    paths = [pathlib.Path(a) for a in args] or sorted(VAULT.glob('*/* (Procedure).md'))
    for p in paths:
        d = do_short(p, dry)
        lp = p.parent / 'Long Form' / (p.stem[:-1] + ', Long Form).md')
        dl = do_long(lp, p.stem, dry) if lp.exists() else ['NO LONG FORM']
        print(f'{p.stem}: short {d} long {dl}')


if __name__ == '__main__':
    main()
