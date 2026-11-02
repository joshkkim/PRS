#!/usr/bin/env python3
"""Add Personal Prep, Postop Plan and the By Step attending table to every procedure page.

Short page (single source of truth, user-editable):
  ## Personal Prep            blank checklist, before ## Setup
  #### Postop Plan            blank copy-paste block, end of ## Postop (before #### Outcomes)
  ## Attending Preferences
  ### By Step                 table: setup items, every numbered step, closure items x attendings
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
DEFAULT_ATT = ['Hoppe', 'Humphries']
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


def clean(s):
    s = re.sub(r'\[\^[^\]]+\]', '', s)
    s = re.sub(r'\[\[([^\]|]+)(?:\\?\|([^\]]+))?\]\]', lambda m: m.group(2) or m.group(1).split('#')[-1], s)
    s = s.replace('**', '').replace('|', '/').replace('`', '').strip().rstrip(':;.').strip()
    return s[:70].rstrip() + ('…' if len(s) > 70 else '')


def steps_rows(lines):
    sp = section_span(lines, 'Steps')
    if not sp:
        return []
    tracks, cur = [], None
    for l in lines[sp[0] + 1:sp[1]]:
        m = re.match(r'^#{4,5} (.+)$', l)
        if m:
            cur = [clean(m.group(1)), []]
            tracks.append(cur)
            continue
        m = re.match(r'^(\d+)\. (.+)$', l)
        if m:
            if cur is None:
                cur = ['', []]
                tracks.append(cur)
            cur[1].append((m.group(1), clean(m.group(2))))
    tracks = [t for t in tracks if t[1]]
    rows, multi = [], len(tracks) > 1
    for k, (name, items) in enumerate(tracks):
        letter = chr(65 + k) if multi else ''
        rows.append(f'**Steps{": " + name if name else ""}**')
        rows += [f'{letter}{n}. {txt}' for n, txt in items]
    return rows


def by_step(lines, fm, region):
    att = list(DEFAULT_ATT)
    m = re.search(r'^attendings:\n((?:- .*\n?)*)', fm + '\n', re.M)
    if m:
        att += [a[2:].strip() for a in m.group(1).strip().split('\n') if a.strip()[2:].strip() not in att]
    text = '\n'.join(lines).lower()
    limb = region in ('hand', 'lower-extremity') or 'tourniquet' in text
    setup = ['**Setup**', 'Positioning', 'Prep & drape', 'Markings', 'Antibiotics', 'Anesthesia & local']
    setup += ['Tourniquet'] if limb else []
    setup += ['Equipment & implants']
    close = ['**Closure**', 'Deep closure', 'Skin closure', 'Drains', 'Dressing']
    close += ['Splint'] if limb or 'splint' in text else []
    close += ['Postop orders']
    rows = setup + steps_rows(lines) + close
    out = ['### By Step', '| Step | ' + ' | '.join(att) + ' |', '|---|' + '---|' * len(att)]
    out += [f'| {r} |' + ' |' * len(att) for r in rows]
    return out


def do_short(p, dry):
    t = p.read_text()
    head, body, fm = split_fm(t)
    lines = body.rstrip('\n').split('\n')
    name = p.stem[:p.stem.rindex(' (')]
    region = (re.search(r'^region: (.+)$', fm, re.M) or [None, ''])[1].strip()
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
    if '### By Step' not in lines:
        tbl = by_step(lines, fm, region)
        sp = section_span(lines, 'Attending Preferences')
        if not sp:
            lines = insert_section(lines, 'Attending Preferences', SHORT_ORDER, tbl)
        else:
            lines = lines[:sp[0] + 1] + tbl + [''] + lines[sp[0] + 1:]
        did.append('bystep')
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
