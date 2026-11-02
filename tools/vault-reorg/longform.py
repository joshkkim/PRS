#!/usr/bin/env python3
"""Long-form builder.
  longform.py scaffold "<short page path>"          -> creates Long Form/<Title> (<Type>, Long Form).md from the short page
  longform.py merge "<long page path>" additions.md  -> appends (or with '## Section !replace' replaces, '## Section !prepend' puts first) sections; adds footnote defs + sources
  longform.py link "<short page path>"              -> sets long: property and Related link on the short page;
                                                       procedures: adds Personal Prep / Postop Plan / Attending Preferences and their long-form embeds
Run from anywhere; texts.py is used to title chapters for auto footnotes.
"""
import functools
import re, sys, pathlib, subprocess, functools, datetime
REPO = pathlib.Path(__file__).resolve().parents[2]
TEXTS = REPO / 'Anki/_ClaudeProject/scripts/texts.py'
LONG = {
 'procedure': ['Overview','Indications','Contraindications','Anatomy','Personal Prep','Preoperative Planning','Equipment','Anesthesia and Positioning','Operative Technique','Intraoperative Problems','Closure and Dressing','Postoperative Care','Rehabilitation','Complications','Outcomes','Pearls','Attending Preferences','Related','Sources'],
 'pathology': ['Overview','Epidemiology','Pathophysiology','Anatomy','Embryology','Classification','Presentation','Physical Exam','Workup','Differential','Nonoperative Management','Operative Management','Complications','Prognosis','Special Populations','Pearls','Attending Preferences','Related','Sources'],
 'consult': ['Overview','Triage','Phone Call','History','Exam','Workup','Decision','Bedside Procedure','Medications','Supplies','Dispo & Follow-up','Documentation','Complications','Pearls','Attending Preferences','Related','Sources'],
 'reference': ['Overview','Key Points','Detail','Pearls','Related','Sources'],
}
SUF = {'procedure':'Procedure','pathology':'Pathology','consult':'Consult','reference':'Reference'}
def split(body):
    out = []; cur = None
    for l in body.split('\n'):
        m = re.match(r'^## (.+?)\s*$', l)
        if m: cur = [m.group(1), []]; out.append(cur)
        elif cur: cur[1].append(l)
        else:
            out.append(['_pre', [l]]) if not out else None
    return out
def subsplit(lines, level=4):
    """split a section body at #### (or #####) headings -> list of (heading or None, lines)"""
    parts = [[None, []]]
    for l in lines:
        m = re.match(r'^' + '#' * level + r' (.+?)\s*$', l)
        if m: parts.append([m.group(1), [l]])
        else: parts[-1][1].append(l)
    return parts
def fm_body(t):
    m = re.match(r'^---\n(.*?)\n---\n', t, re.S); return m.group(1), t[m.end():]
def scaffold(short):
    short = pathlib.Path(short); t = short.read_text(); fm, body = fm_body(t)
    typ = re.search(r'^type: (\w+)', fm, re.M).group(1); title = short.stem
    name = title[:title.rindex(' (')]; ltitle = f'{name} ({SUF[typ]}, Long Form)'
    dest = short.parent / 'Long Form' / f'{ltitle}.md'
    if dest.exists(): sys.exit(f'exists: {dest}')
    secs = {h: [] for h in LONG[typ]}
    def add(h, lines):
        while lines and not lines[0].strip(): lines = lines[1:]
        while lines and not lines[-1].strip(): lines = lines[:-1]
        if lines: secs[h] += (([''] if secs[h] else []) + lines)
    for h, lines in split(body):
        if h == '_pre': continue
        if typ == 'procedure':
            if h == 'Setup':
                for sh, sl in subsplit(lines):
                    k = (sh or '').lower()
                    tgt = 'Equipment' if 'equipment' in k else 'Anesthesia and Positioning' if k.startswith(('or', 'bedside')) else 'Preoperative Planning'
                    add(tgt, sl)
            elif h == 'Personal Prep': continue  # embedded by add_case_sections (run by link)
            elif h == 'Steps': add('Operative Technique', lines)
            elif h == 'Pitfalls': add('Pearls', ['#### Pitfalls'] + [l for l in lines if not l.startswith('## ')])
            elif h == 'Postop':
                for sh, sl in subsplit(lines):
                    if (sh or '').lower() == 'postop plan': continue  # embedded by add_case_sections (run by link)
                    add('Outcomes' if (sh or '').lower() == 'outcomes' else 'Postoperative Care', [l for l in sl if l != '#### Outcomes'])
            elif h in secs and h not in ('Attending Preferences', 'Related', 'Sources'): add(h, lines)
        elif typ == 'pathology':
            if h == 'Overview':
                for sh, sl in subsplit(lines):
                    k = (sh or '').lower()
                    if k == 'epidemiology': add('Epidemiology', sl[1:])
                    elif k == 'pathophysiology': add('Pathophysiology', sl[1:])
                    else: add('Overview', sl)
            elif h == 'Workup':
                for sh, sl in subsplit(lines):
                    add('Differential' if (sh or '').lower() == 'differential' else 'Workup', sl[1:] if (sh or '').lower() == 'differential' else sl)
            elif h == 'Management':
                OPR = r'surg|operat|release|repair|excis|recon|fixat|orif|flap|graft|arthroplast|fusion|osteotom|capsulect|cranial|oblit|resect|debrid|amput|reduction|mammaplast|palatoplast|liposuc|transfer|decompress'
                NOP = r'nonop|non-op|conserv|medical|splint|observ|prevent|optimi|initial|all stages|offload|host|injection|therapy|infant'
                def cls(k, sl, default='Nonoperative Management'):
                    if not k: return add(default, sl)
                    if re.search(NOP, k, re.I) and not re.search(OPR, k, re.I): return add('Nonoperative Management', sl)
                    if re.search(OPR, k, re.I): return add('Operative Management', sl)
                    return add(default, sl)
                for sh, sl in subsplit(lines, 4):
                    k = (sh or '')
                    if k.lower() == 'outcomes': add('Prognosis', sl[1:]); continue
                    parent = 'Nonoperative Management' if not sh else ('Operative Management' if re.search(OPR, k, re.I) and not re.search(NOP, k, re.I) else 'Nonoperative Management')
                    if any(l.startswith('##### ') for l in sl):
                        for s5, l5 in subsplit(sl, 5): cls(s5, l5, parent)
                    else: cls(sh, sl)
            elif h in secs and h not in ('Attending Preferences', 'Related', 'Sources'): add(h, lines)
        elif typ == 'consult':
            mp = {'Urgency': 'Triage', 'Procedure': 'Bedside Procedure', 'Note Template': 'Documentation'}
            hh = mp.get(h, h)
            if hh in secs and hh not in ('Attending Preferences', 'Related', 'Sources'): add(hh, lines)
        else:
            hh = h if h in secs else 'Detail'
            if hh not in ('Related', 'Sources'): add(hh, lines)
    rel = dict(split(body)).get('Related', [])
    src = dict(split(body)).get('Sources', [])
    rel = [l for l in rel if l.strip() and 'Pre-2026-11 copy' not in l and not l.startswith('- Long form:')]
    pre = [l for l in dict(split(body)).get('Related', []) if 'Pre-2026-11 copy' in l]
    has_ap = '## Attending Preferences' in body
    out = []
    for h in LONG[typ]:
        if h == 'Attending Preferences':
            if has_ap: out += [f'## {h}', f'![[{title}#Attending Preferences]]', '']
            continue
        if h == 'Related':
            out += ['## Related', f'- Short form: [[{title}]]'] + rel + pre + ['']; continue
        if h == 'Sources':
            out += ['## Sources'] + src; continue
        if secs[h]: out += [f'## {h}'] + secs[h] + ['']
    nfm = fm
    nfm = re.sub(r'^type: (\w+)$', r'type: \1\nform: long', nfm, count=1, flags=re.M)
    nfm = re.sub(r'^status: .*$', 'status: draft', nfm, count=1, flags=re.M)
    nfm = re.sub(r'^created: .*$', f'created: {datetime.date.today()}', nfm, count=1, flags=re.M)
    nfm = re.sub(r'^updated: .*$', f'updated: {datetime.date.today()}', nfm, count=1, flags=re.M)
    nfm = re.sub(r'^long: .*\n', '', nfm, flags=re.M)
    nfm = re.sub(r'^aliases:\n((?:\s*- .*\n?)*)', lambda m: 'aliases:\n' + ''.join(re.sub(r'^(\s*- )(.*)$', r'\1\2 Long Form', a) + '\n' for a in m.group(1).rstrip('\n').split('\n')), nfm, count=1, flags=re.M)
    nfm += f'\nshort: "[[{title}]]"'
    dest.parent.mkdir(exist_ok=True)
    dest.write_text(f'---\n{nfm}\n---\n' + '\n'.join(out).rstrip('\n') + '\n')
    print(dest)
BOOK = {'grabb':('grabb',"*Grabb and Smith's Plastic Surgery*, 9th ed.",'Grabb','Grabb 9e'),'janis':('janis','*Essentials of Plastic Surgery*, 3rd ed.','Janis','Janis 3e'),
 'greens':('greens',"*Green's Operative Hand Surgery*, 8th ed.","Green's","Green's 8e"),'flaps':('flaps','*Flaps and Reconstructive Surgery*, 2nd ed.','Flaps','Flaps & Reconstructive Surgery 2e'),
 'michigan':('michigan','*Michigan Manual of Plastic Surgery*, 2nd ed.','Michigan','Michigan Manual 2e'),'dallas':('dallas','*Dallas Rhinoplasty: Nasal Surgery by the Masters*, 4th ed.','Dallas','Dallas Rhinoplasty 4e'),
 'ellis':('ellis',"*Ellis and Zide's Surgical Approaches to the Facial Skeleton*, 3rd ed.",'Ellis','Ellis Surgical Approaches 3e')}
@functools.lru_cache(None)
@functools.lru_cache(None)
def toc(slug):
    out = subprocess.run(['python3', str(TEXTS), 'toc', slug], capture_output=True, text=True).stdout; d = {}
    for l in out.splitlines():
        m = re.match(r'\s*(\S+)\s+\S+\s+pp\.\S+\s+\[[^\]]*\]\s+(.*)', l)
        if m: d[m.group(1).upper()] = m.group(2).strip()
    return d
def resolve(key):
    """footnote key -> (definition, source short key, sources-list line) or None"""
    m = re.match(r'^neligan(v\d+-[\d.]+)$', key)
    if m:
        c = m.group(1).upper(); t = toc('neligan').get(c, ''); v, ch = c[1:].split('-', 1)
        return f'*Plastic Surgery* (Neligan), 5th ed. Vol {v}, Ch. {ch}, {t}.', f'Neligan {c}', f'- Neligan 5e, Ch {c}: {t}'
    m = re.match(r'^optech(p\d+-\d+)$', key)
    if m:
        c = m.group(1).upper(); p, n = c[1:].split('-'); c2 = f'P{p}-{int(n):02d}'; t = toc('optech').get(c2, '')
        return f'*Operative Techniques in Plastic Surgery*, 3rd ed. Part {p}, Ch. {int(n)}, {t}.', f'OpTech {c2}', f'- Operative Techniques 3e, Ch {c2}: {t}'
    m = re.match(r'^(grabb|janis|greens|flaps|michigan|dallas|ellis)(\d+)$', key)
    if m:
        slug, book, sk, sl = BOOK[m.group(1)]; c = m.group(2); t = toc(slug).get(c, '')
        return f'{book} Ch. {c}, {t}.', f'{sk} {c}', f'- {sl}, Ch {c}: {t}'
    return None
def merge(longp, addp):
    longp = pathlib.Path(longp); t = longp.read_text(); fm, body = fm_body(t)
    typ = re.search(r'^type: (\w+)', fm, re.M).group(1)
    secs = split(body); names = [h for h, _ in secs]
    adds = re.split(r'^## (.+?)\s*$', pathlib.Path(addp).read_text(), flags=re.M)
    extra_defs = []
    for i in range(1, len(adds), 2):
        h = adds[i].strip(); replace = h.endswith('!replace'); prepend = h.endswith('!prepend'); h = h.replace('!replace', '').replace('!prepend', '').strip()
        lines = adds[i + 1].strip('\n').split('\n')
        if h == 'Footnotes': extra_defs += [l for l in lines if l.strip()]; continue
        if h not in LONG[typ]: sys.exit(f'unknown section {h}')
        if h in names:
            sec = secs[names.index(h)]
            if replace: sec[1] = lines + ['']
            elif prepend:
                while sec[1] and not sec[1][0].strip(): sec[1].pop(0)
                sec[1] = lines + [''] + sec[1]
            else:
                while sec[1] and not sec[1][-1].strip(): sec[1].pop()
                sec[1] += [''] + lines + ['']
        else:
            order = LONG[typ]; pos = len(secs)
            for j, (hh, _) in enumerate(secs):
                if hh in order and order.index(hh) > order.index(h): pos = j; break
            secs.insert(pos, [h, lines + ['']]); names = [h for h, _ in secs]
    out = []
    for h, lines in secs:
        if h == '_pre': out += lines; continue
        out += [f'## {h}'] + lines
    body = '\n'.join(out)
    defmap = dict(re.findall(r'^\[\^([^\]]+)\]: (.*)$', body, re.M))
    def existing_for(k):
        m1 = re.match(r'^(grabb|janis|greens|flaps|michigan|dallas|ellis)(\d+)$', k)
        m2 = re.match(r'^optechp(\d+)-(\d+)$', k); m3 = re.match(r'^neliganv(\d+)-([\d.]+)$', k)
        marks = {'grabb': 'Grabb', 'janis': 'Essentials of Plastic', 'greens': "Green's", 'flaps': 'Flaps', 'michigan': 'Michigan', 'dallas': 'Dallas', 'ellis': 'Ellis'}
        for dk, dt in defmap.items():
            if dk == k: return None
            if m1 and marks[m1.group(1)] in dt and re.search(r'Ch\.? ?' + m1.group(2) + r'\b', dt): return dk
            if m2 and 'Operative Techniques' in dt:
                ttl = toc('optech').get(f'P{m2.group(1)}-{int(m2.group(2)):02d}', '')
                ttl = re.sub(r'^\[[IVX]+\]\s*', '', ttl.split('  ')[-1]).strip() if ttl else ''
                if re.search(r'Part ' + m2.group(1) + r',? Ch\.? ?' + str(int(m2.group(2))) + r'\b', dt): return dk
                if re.search(r'\bP' + m2.group(1) + r'-0?' + str(int(m2.group(2))) + r'\b', dt): return dk
                if not re.search(r'Part \d', dt) and ttl and len(ttl) > 12 and ttl.lower() in dt.lower(): return dk
            if m3 and 'Neligan' in dt and re.search(r'Vol ' + m3.group(1) + r',? Ch\.? ?' + re.escape(m3.group(2)) + r'\b', dt): return dk
        return None
    for k in sorted(set(re.findall(r'\[\^([^\]]+)\](?!:)', body)) - set(defmap)):
        e = existing_for(k)
        if e: body = body.replace(f'[^{k}]', f'[^{e}]')
    refs = set(re.findall(r'\[\^([^\]]+)\](?!:)', body)); defs = set(re.findall(r'^\[\^([^\]]+)\]:', body, re.M))
    newdefs = list(extra_defs); srcs = []
    for k in sorted(refs - defs - {re.match(r'\[\^([^\]]+)\]', d).group(1) for d in extra_defs if d.startswith('[^')}):
        r = resolve(k)
        if not r: sys.exit(f'no definition for footnote {k}; add it under "## Footnotes"')
        newdefs.append(f'[^{k}]: {r[0]}'); srcs.append(r)
    for k in refs:
        r = resolve(k)
        if r and r not in srcs: srcs.append(r)
    # sources list + property
    srcblock = body.split('\n## Sources', 1)
    if len(srcblock) == 2:
        head, tail = srcblock
        tl = tail.split('\n')
        firstdef = next((i for i, l in enumerate(tl) if l.startswith('[^')), len(tl))
        listed = '\n'.join(tl[:firstdef])
        add_list = [r[2] for r in srcs if r[2].split(':')[0] not in listed and r[2] not in listed]
        tl = tl[:firstdef] + [l for l in add_list] + tl[firstdef:]
        tl = [l for l in tl]
        body = head + '\n## Sources' + '\n'.join(tl)
        body = body.rstrip('\n') + '\n' + ('\n'.join(newdefs) + '\n' if newdefs else '')
    for r in srcs:
        if not re.search(r'^- ' + re.escape(r[1]) + r'$', fm, re.M):
            fm = re.sub(r'^source:\n', 'source:\n- ' + r[1] + '\n', fm, count=1, flags=re.M) if re.search(r'^source:\n', fm, re.M) else re.sub(r'^source: \[\]$', 'source:\n- ' + r[1], fm, count=1, flags=re.M)
    used = set(re.findall(r'\[\^([^\]]+)\](?!:)', body))
    body = '\n'.join(l for l in body.split('\n') if not (re.match(r'^\[\^([^\]]+)\]:', l) and re.match(r'^\[\^([^\]]+)\]:', l).group(1) not in used))
    longp.write_text(f'---\n{fm}\n---\n' + re.sub(r'\n{3,}', '\n\n', body))
    print('merged', longp.name, 'new defs', len(newdefs))
def link(short):
    short = pathlib.Path(short); t = short.read_text(); fm, body = fm_body(t)
    typ = re.search(r'^type: (\w+)', fm, re.M).group(1); title = short.stem; name = title[:title.rindex(' (')]
    lt = f'{name} ({SUF[typ]}, Long Form)'
    if not (short.parent / 'Long Form' / f'{lt}.md').exists(): sys.exit('no long form')
    if 'long:' not in fm: fm += f'\nlong: "[[{lt}]]"'
    if f'[[{lt}]]' not in body:
        body = re.sub(r'^## Related\n', f'## Related\n- Long form: [[{lt}]]\n', body, count=1, flags=re.M)
    short.write_text(f'---\n{fm}\n---\n' + body); print('linked', title)
    if typ == 'procedure':
        sys.path.insert(0, str(pathlib.Path(__file__).parent)); import add_case_sections as acs
        print('case sections', acs.do_short(short, False), acs.do_long(short.parent / 'Long Form' / f'{lt}.md', title, False))
if __name__ == '__main__':
    {'scaffold': lambda: scaffold(sys.argv[2]), 'merge': lambda: merge(sys.argv[2], sys.argv[3]), 'link': lambda: link(sys.argv[2])}[sys.argv[1]]()
