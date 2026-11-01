#!/usr/bin/env python3
"""Phase 3: convert clinical pages from the old Clinical Page Standard to the new templates.
Run from vault root (Vault/Medicine). Reads originals from git HEAD so it is re-runnable.
"""
import os, re, json, subprocess, sys, datetime
from collections import OrderedDict
import yaml

S = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, S)
from sources_map import SRC  # noqa

TODAY = datetime.date.today().isoformat()
CL = 'Notes/10 Clinical'
ARCH = 'Notes/_Archive/Long Form'
OVR = json.load(open(os.path.join(S, 'overviews.json'))) if os.path.exists(os.path.join(S, 'overviews.json')) else {}
BASE_REF = sys.argv[1] if len(sys.argv) > 1 else '08f1c8d'

# ---------------- textbook registry ----------------
TOC = {}
for b, fn in [('G', 'toc_grabb.txt'), ('Gr', None), ('J', 'toc_janis.txt'), ('N', 'toc_neligan.txt'),
              ('O', 'toc_optech.txt'), ('F', 'toc_flaps.txt'), ('M', 'toc_michigan.txt'), ('D', 'toc_dallas.txt'),
              ('E', 'toc_ellis.txt')]:
    fn = fn or 'toc_greens.txt'
    p = os.path.join(S, fn)
    if not os.path.exists(p):
        continue
    for line in open(p):
        m = re.match(r'\s*(\S+)\s+\S+\s+pp\.(\d+)-(\d+)\s+(?:\[[^\]]*\]\s+)?(.*?)(\s+!!.*)?$', line)
        if m:
            TOC[(b, m.group(1))] = (m.group(4).strip(), int(m.group(2)), int(m.group(3)))
BOOK = {'G': ("Grabb 9e", 'Grabb'), 'Gr': ("Green's 8e", "Green's"), 'J': ('Janis 3e', 'Janis'),
        'N': ('Neligan 5e', 'Neligan'), 'O': ('Operative Techniques 3e', 'OpTech'),
        'F': ('Flaps & Reconstructive Surgery 2e', 'Flaps'), 'M': ('Michigan Manual 2e', 'Michigan'),
        'D': ('Dallas Rhinoplasty 4e', 'Dallas'), 'E': ('Ellis Surgical Approaches 3e', 'Ellis')}
ORDER_B = ['G', 'Gr', 'N', 'J', 'O', 'F', 'D', 'E', 'M']


def sources_for(title):
    out, props = [], []
    codes = SRC.get(title, '').split()
    codes.sort(key=lambda c: ORDER_B.index(c.split(':')[0]))
    for c in codes:
        b, k = c.split(':', 1)
        t = TOC.get((b, k))
        name = t[0] if t else ''
        name = re.sub(r'\s+', ' ', name)
        out.append(f'- {BOOK[b][0]}, Ch {k}: {name}' if name else f'- {BOOK[b][0]}, Ch {k}')
        props.append(f'{BOOK[b][1]} {k}')
    return out, props


# ---------------- generic text cleanup ----------------
PROMPT_START = ('*(Anything you pick', '*Attendings only.', '*Each numbered step', '*Nothing is documented',
                '*Add what you see', '*Landmark descriptions', '*(Each with presentation', '*Two tracks',
                '*Two operations', '*Outcome data specific', '*No attending-labeled', '*Service head and neck',
                '*Scalp excision or wound', '*Structural fat grafting', '*Open structural rhinoplasty',
                '*Open reduction and three-point', '*Upper blepharoplasty with', '*Total, skin-sparing',
                '*The most important section', '*Each numbered step carries', '*Absolute, then relative',
                '*For the bedside procedure', '*Include the threshold', '*Symptoms, signs, and the named',
                '*Link to the procedure page', '*Of the disease and of its', '*The classification systems examined',
                '*Position and table orientation', '*Patient position and how', '*(Moved from')
SMALL = {'a', 'an', 'and', 'or', 'the', 'of', 'to', 'in', 'on', 'for', 'with', 'vs', 'at', 'by', 'via', 'from', 'into'}


def title_case(s):
    words = s.split()
    out = []
    for i, w in enumerate(words):
        lw = w.lower()
        if i and lw in SMALL:
            out.append(lw)
        elif w[:1].islower():
            out.append(w[:1].upper() + w[1:])
        else:
            out.append(w)
    return ' '.join(out)


def is_prompt(line):
    s = line.strip()
    if any(s.startswith(p) for p in PROMPT_START):
        return True
    if s.startswith('*') and s.endswith('*') and 'Built from' in s:
        return True
    return False


def norm_flags(t):
    t = re.sub(r'⚠\s*\[Verify with attending\]', '[verify with attending]', t)
    t = re.sub(r'⚠\s*\[Verify([^\]]*)\]', lambda m: '[verify' + m.group(1).lower() + ']', t)
    t = re.sub(r'\[Unverified:\s*', '[verify: ', t)
    t = re.sub(r'\[Unverified\]', '[verify]', t)
    return t


def unbold_lead(line):
    m = re.match(r'^((?:>\s*)?\s*(?:[-*+]|\d+\.)\s+)\*\*(.+?)\*\*(.*)$', line)
    if m:
        line = m.group(1) + m.group(2) + m.group(3)
    return line


def dash_fix(text):
    """Replace ' — ' explanatory dashes in bullets/table cells."""
    def fix_piece(p):
        if ' — ' not in p or p.strip() in ('—', '-'):
            return p
        segs = p.split(' — ')
        out = segs[0]
        for s in segs[1:]:
            last = re.split(r'[;:,(]|^\s*[-*+>|]', out)[-1]
            core = re.sub(r'[*_`]|\[\^[^\]]*\]', '', last).strip()
            core = re.sub(r'^[\s\-*+>|\d.]*', '', core)
            sep = ': ' if 0 < len(core.split()) <= 4 else '; '
            out = out.rstrip() + sep + s.lstrip()
        return out
    lines = []
    for ln in text.split('\n'):
        if re.match(r'^\s*#', ln):
            lines.append(ln)
            continue
        mc = re.match(r'^(>\s*\[![a-z]+\][+-]?\s*)(.*)$', ln)
        if mc:
            lines.append(mc.group(1) + mc.group(2).split(' — ')[0])
            continue
        if ln.lstrip().startswith('|'):
            cells = ln.split('|')
            ln = '|'.join(fix_piece(c) for c in cells)
        else:
            ln = fix_piece(ln)
        lines.append(ln)
    return '\n'.join(lines)


FILLER = [(r'\bthe single most\b', 'the most'), (r'\bThe single most\b', 'The most'), (r'\bThe Single Most\b', 'The Most'),
          (r'\bthe single best\b', 'the best'), (r'^(\s*)Notably, (\w)', lambda m: m.group(1) + m.group(2).upper()),
          (r'The governing principle is that ', ''), (r'\bIt is important to note that ', ''),
          (r'\bin order to\b', 'to')]
ABBR = r'(?<!\be\.g)(?<!\bi\.e)(?<!\bvs)(?<!\bDr)(?<!\bCh)(?<!\bal)(?<!\bFig)(?<!\bapprox)(?<!\bSt)(?<!\bNo)'


def para_to_bullets(text):
    out = []
    in_code = False
    for ln in text.split('\n'):
        s = ln.strip()
        if s.startswith('```'):
            in_code = not in_code
        if (not in_code and len(s) > 180 and not re.match(r'^([-*+|#]|\d+\.|\[\^|>)', s)):
            parts = re.split(ABBR + r'(?<=[.!?])\s+(?=[A-Z*(\[])', s)
            parts = [x.strip() for x in parts if x.strip()]
            if len(parts) > 1:
                out += ['- ' + x for x in parts]
                continue
            out.append('- ' + s)
            continue
        out.append(ln)
    return '\n'.join(out)


def cleanup(text):
    out = []
    for ln in text.split('\n'):
        if is_prompt(ln):
            continue
        ln = unbold_lead(ln)
        if ln.lstrip().startswith('|'):
            ln = re.sub(r'\|\s*\*\*([^*|]+?)\*\*\s*(?=\|)', lambda m: '| ' + m.group(1) + ' ', ln)
        # a bullet with 3+ bold spans → unbold all
        if re.match(r'^\s*[-*+]\s', ln) and ln.count('**') >= 6:
            ln = ln.replace('**', '')
        m = re.match(r'^(#{4,6})\s+(?:Track\s+)?([A-H])\.?\s+[—-]?\s*(.+)$', ln)
        if m:
            ln = '#### ' + title_case(m.group(3))
        m = re.match(r'^(#{4,6})\s+(?:Track\s+)?([A-H])\s+—\s+(.+)$', ln)
        if m:
            ln = '#### ' + title_case(m.group(3))
        m = re.match(r'^(#{3,6})\s+(.+?)\s+—\s+(.+)$', ln)
        if m:
            ln = f'{m.group(1)} {m.group(2)}: {title_case(m.group(3))}'
        out.append(ln)
    t = '\n'.join(out)
    for a, b in FILLER:
        t = re.sub(a, b, t, flags=re.M)
    t = para_to_bullets(t)
    t = norm_flags(t)
    t = dash_fix(t)
    t = re.sub(r'\n{3,}', '\n\n', t)
    return t.strip('\n')


def demote(text, to=4):
    """##### subheads → ####(#) relative to new nesting; keep step lists intact."""
    return re.sub(r'^#####\s+', '#' * (to + 1) + ' ', text, flags=re.M) if to >= 4 else text


def unwrap_callout(text):
    lines = text.strip('\n').split('\n')
    out = []
    for ln in lines:
        if re.match(r'^>\s*\[!(abstract|summary)\][+-]?', ln):
            continue
        out.append(re.sub(r'^>\s?', '', ln))
    return '\n'.join(out).strip()


def tokens(s):
    s = re.sub(r'\[\^[^\]]+\]|\[\[[^\]]*\]\]|[*_`|]', ' ', s.lower())
    return {w for w in re.findall(r'[a-z0-9][a-z0-9\-%.]+', s) if len(w) > 3 or any(c.isdigit() for c in w)}


def dedupe_bullets(text, against):
    """Drop bullets whose tokens are mostly present in `against`."""
    pool = tokens(against)
    keep = []
    for ln in text.split('\n'):
        if re.match(r'^\s*[-*+]\s', ln):
            tk = tokens(ln)
            if tk and len(tk & pool) / len(tk) >= 0.7:
                continue
        keep.append(ln)
    t = '\n'.join(keep).strip()
    return t if re.search(r'[A-Za-z]', re.sub(r'^#+.*$', '', t, flags=re.M)) else ''


# ---------------- steps condensation ----------------
def condense_steps(text):
    out = []
    in_step = False
    skip_cont = False
    for ln in text.split('\n'):
        m = re.match(r'^#####\s+(\d+)\.\s*(.*)$', ln)
        if m:
            out.append(f'{m.group(1)}. {m.group(2).strip()}')
            in_step, skip_cont = True, False
            continue
        if re.match(r'^#{2,4}\s', ln):
            in_step = False
            out.append('')
            out.append(ln)
            continue
        if not in_step:
            out.append(ln)
            continue
        s = ln.strip()
        if not s:
            skip_cont = False
            continue
        if re.match(r'^[-*]\s+\*Endpoint:\*', s):
            skip_cont = True
            continue
        mp = re.match(r'^[-*]\s+\*Pitfall:\*\s*(.*)$', s)
        if mp:
            body = mp.group(1)
            out.append('\t- ⚠ ' + body[:1].upper() + body[1:])
            skip_cont = False
            continue
        if skip_cont and (ln.startswith('\t') or ln.startswith('  ')):
            continue
        skip_cont = False
        if s.startswith('|'):
            out.append(ln)
            continue
        ms = re.match(r'^[-*]\s+\*\*([a-z])\.\s*(.*?)\*\*(.*)$', s)
        if ms:
            out.append('\t- ' + (ms.group(2) + ms.group(3)).strip())
            continue
        ms = re.match(r'^[-*]\s+\*\*([a-z])\.\*\*\s*(.*)$', s)
        if ms:
            out.append('\t- ' + ms.group(2).strip())
            continue
        s2 = re.sub(r'^[-*]\s+([a-z])\.\s+', '- ', s)
        if ln.startswith('\t') or ln.startswith('  '):
            out.append('\t' + ln)
        elif s.startswith('-'):
            out.append('\t' + s2)
        else:
            out.append('\t- ' + s)
    t = '\n'.join(out)
    return re.sub(r'\n{3,}', '\n\n', t).strip('\n')


def critical_to_pitfalls(text):
    out = []
    for ln in text.split('\n'):
        ln = re.sub(r'\s*\*Failure:\*\s*', ' → ', ln)
        out.append(ln)
    return '\n'.join(out)


# ---------------- attending preferences ----------------
ATT = {'Hoppe', 'Humphries', 'McIntyre', 'Davis', 'Lewis', 'Lentskevich', 'Arnold', 'Walker'}


def att_name(cell):
    c = re.sub(r'[*_]', '', cell).strip()
    m = re.search(r'Dr\.?\s*(Mc\w*|[A-Z][a-z]+)', c)
    if not m:
        return None
    n = m.group(1)
    return 'McIntyre' if n.startswith('Mc') else n


def extract_attending(sec_text, setup_texts, date):
    """Returns (prefs_markdown, cleaned setup texts)."""
    prefs = OrderedDict()
    notes = []
    other = []
    for ln in sec_text.split('\n'):
        s = ln.strip()
        if s.startswith('|') and not re.match(r'^\|\s*-', s) and 'Attending' not in s.split('|')[1]:
            cells = [c.strip() for c in s.strip('|').split('|')]
            n = att_name(cells[0])
            if n:
                rest = [re.sub(r'\*\*', '', c).replace(' — ', ', ') for c in cells[1:] if c]
                entry = (rest[0] + ': ' + ' '.join(rest[1:])) if len(rest) > 1 else ' '.join(rest)
                prefs.setdefault(n, []).append(entry)
                continue
        if s.startswith('|'):
            continue
        other.append(ln)
    # sourcing callouts / free text kept
    free = '\n'.join(other).strip()
    new_setups = []
    for st in setup_texts:
        keep = []
        for ln in st.split('\n'):
            m = re.match(r'^\s*[-*]\s+(?:\*\*)?Dr\.?\s*(Mc\w*|[A-Z][a-z]+)\b[^:]*:(?:\*\*)?\s*(.*)$', ln)
            if m and (m.group(1) in ATT or m.group(1).startswith('Mc')):
                n = 'McIntyre' if m.group(1).startswith('Mc') else m.group(1)
                prefs.setdefault(n, []).append('Setup: ' + m.group(2).strip())
                continue
            keep.append(ln)
        new_setups.append('\n'.join(keep))
    out = []
    for n, items in prefs.items():
        out.append(f'### Dr. {n}\n#### {date}')
        out += [f'- {i}' for i in items]
        out.append('')
    if free and re.search(r'[A-Za-z]', free):
        out.append(free)
    return '\n'.join(out).strip(), new_setups


# ---------------- parsing ----------------
def split_sections(body):
    parts = re.split(r'^## (.+?)\s*$', body, flags=re.M)
    pre = parts[0]
    secs = OrderedDict()
    for i in range(1, len(parts), 2):
        secs[parts[i].strip()] = parts[i + 1].strip('\n')
    return pre, secs


def git_show(path):
    r = subprocess.run(['git', 'show', f'{BASE_REF}:Vault/Medicine/{path}'], capture_output=True, text=True,
                       cwd='/home/user/prs')
    return r.stdout if r.returncode == 0 else None


def sub(name, text):
    text = text.strip()
    return f'#### {name}\n{text}' if text and re.search(r'[A-Za-z]', text) else ''


def join(*parts):
    return '\n\n'.join(p for p in parts if p and p.strip()).strip()


def footnotes_split(text):
    defs = re.findall(r'^\[\^[^\]]+\]:.*(?:\n(?!\[\^)(?:[ \t]+.*|))*', text, flags=re.M)
    rest = re.sub(r'^\[\^[^\]]+\]:.*(?:\n(?!\[\^)(?:[ \t]+.*|))*', '', text, flags=re.M)
    return rest, [d.strip() for d in defs]


def notes_content(secs):
    t = secs.get('My Notes', '')
    t = '\n'.join(l for l in t.split('\n') if not is_prompt(l)).strip()
    return t


def build(path, old_text, fm):
    title = os.path.basename(path)[:-3]
    base = re.sub(r'\s*\((Pathology|Procedure|Consult|Reference)\)$', '', title)
    typ = fm['type']
    date = str(fm.get('updated') or fm.get('created') or TODAY)
    body = re.match(r"^---\n.*?\n---\n?(.*)$", old_text, re.S).group(1)
    body, fns = footnotes_split(body)
    pre, secs = split_sections(body)
    S_ = {k: cleanup(v) for k, v in secs.items()}
    raw = secs
    mynotes = notes_content(secs)
    links_old = raw.get('Links', '')
    att_sec = raw.get('Attending Deviations', '')
    setups = [raw.get('OR Setup', ''), raw.get('Bedside Setup', '')]
    prefs, setups = extract_attending(att_sec, setups, date)
    setups = [cleanup(s) for s in setups]
    # attending-input callouts anywhere → prefs
    q = []
    for k in list(S_):
        def grab(m):
            q.append(unwrap_q(m.group(0)))
            return ''
        S_[k] = re.sub(r'(?m)^> \[!question\] Attending input.*\n(?:>.*\n?)*', grab, S_[k] + '\n').strip()
    if q:
        prefs = join(prefs, '### Open Questions\n' + '\n'.join(q))
    prefs = cleanup(prefs) if prefs else ''
    overview = OVR.get(title) or unwrap_callout(S_.get('Overview', ''))
    exam_pts = S_.get('Exam Points', '')
    outcomes = S_.get('Outcomes & Evidence', '')
    pearls = S_.get('Pearls', '')
    everything_else = '\n'.join(v for k, v in S_.items() if k not in ('Exam Points', 'Outcomes & Evidence', 'History', 'Links', 'My Notes'))
    exam_pts = dedupe_bullets(exam_pts, everything_else)
    outcomes = dedupe_bullets(outcomes, everything_else + '\n' + exam_pts)
    out = OrderedDict()
    if typ == 'pathology':
        out['Overview'] = join(overview, sub('Epidemiology', S_.get('Epidemiology & Risk Factors', '')),
                               sub('Pathophysiology', S_.get('Pathophysiology', '')))
        out['Anatomy'] = S_.get('Anatomy', '')
        pe = S_.get('Presentation & Examination', '')
        m = re.search(r'^#####\s+(Exam\w*|Physical\w*|Clinical exam\w*).*$', pe, re.M | re.I)
        if m:
            pres, exam = pe[:m.start()], pe[m.end():]
        else:
            pres, exam = pe, ''
        pres = re.sub(r'^#####\s+History\s*$', '', pres, flags=re.M | re.I)
        out['Presentation'] = demote(pres.strip())
        out['Physical Exam'] = demote(exam.strip())
        out['Workup'] = join(demote(S_.get('Workup', '')), sub('Differential', demote(S_.get('Differential Diagnosis', ''))))
        out['Classification'] = demote(S_.get('Classification & Decision Making', ''))
        out['Management'] = join(demote(S_.get('Management', '')), sub('Outcomes', outcomes))
        out['Complications'] = S_.get('Complications', '')
        out['Pearls'] = join(pearls, exam_pts, sub('Notes', mynotes))
    elif typ in ('procedure', 'reference'):
        if typ == 'reference':
            out['Overview'] = overview
        out['Indications'] = join(demote(S_.get('Indications', '')),
                                  sub('Decision Making', demote(S_.get('Classification & Decision Making', ''))))
        out['Contraindications'] = demote(S_.get('Contraindications', ''))
        out['Anatomy'] = demote(S_.get('Anatomy', ''))
        out['Setup'] = join(sub('Preop', demote(S_.get('Evaluation', ''), 5)), sub('Equipment', S_.get('Equipment', '')),
                            sub('Bedside', setups[1]), sub('OR', setups[0]))
        out['Steps'] = condense_steps(cleanup(raw.get('Steps', '')))
        out['Pitfalls'] = join(critical_to_pitfalls(S_.get('Critical Steps', '')), pearls, exam_pts)
        post = S_.get('Postoperative Care', '') or S_.get('Disposition & Follow-Up', '')
        out['Postop'] = join(demote(post), sub('Outcomes', outcomes), sub('Notes', mynotes))
        out['Complications'] = S_.get('Complications', '')
    elif typ == 'consult':
        ev = raw.get('Evaluation', '')
        phone = re.search(r'(?m)^> \[!question\].*\n(?:>.*\n?)*', ev)
        hist = unwrap_q(phone.group(0)) if phone else ''
        ev_rest = ev.replace(phone.group(0), '') if phone else ev
        parts = re.split(r'(?m)^#####\s+(.+)$', ev_rest)
        exam = studies = consent = ''
        lead = parts[0]
        for i in range(1, len(parts), 2):
            h, t = parts[i].lower(), parts[i + 1]
            if 'consent' in h:
                consent += t
            elif 'stud' in h or 'imaging' in h or 'lab' in h or 'specimen' in h:
                studies += t
            else:
                exam += t
        out['Urgency'] = OVR.get(title) or unwrap_callout(S_.get('Overview', ''))
        out['History'] = cleanup(join(hist, lead))
        out['Exam'] = join(cleanup(exam), sub('Anatomy', demote(S_.get('Anatomy', ''))))
        out['Workup'] = cleanup(studies)
        out['Decision'] = join(demote(S_.get('Indications', '')), sub('Contraindications', S_.get('Contraindications', '')),
                               sub('Decision Making', demote(S_.get('Classification & Decision Making', ''))))
        out['Procedure'] = join(sub('Consent', cleanup(consent)), condense_steps(cleanup(raw.get('Steps', ''))),
                                sub('Pitfalls', join(critical_to_pitfalls(S_.get('Critical Steps', '')), pearls, exam_pts)))
        out['Supplies'] = join(S_.get('Equipment', ''), sub('Setup', setups[1]), sub('OR', setups[0]))
        out['Dispo & Follow-up'] = join(demote(S_.get('Disposition & Follow-Up', '')),
                                        sub('Complications', S_.get('Complications', '')), sub('Outcomes', outcomes),
                                        sub('Notes', mynotes))
        phrases = sorted(set(re.findall(r'`([A-Z][A-Z0-9]{5,})`', old_text)))
        out['Note Template'] = ('- Dot phrases: ' + ', '.join(f'`{p}`' for p in phrases)) if phrases else ''
    out['Attending Preferences'] = prefs
    return title, base, out, fns, links_old


def unwrap_q(block):
    lines = [re.sub(r'^>\s?', '', l) for l in block.strip().split('\n')]
    lines = [l for l in lines if not re.match(r'^\[!question\]', l)]
    return '\n'.join(lines).strip()


# ---------------- main ----------------
def main():
    pages = {}
    for dp, dn, fn in os.walk(CL):
        for f in fn:
            if f.endswith('.md'):
                pages[os.path.join(dp, f)] = None
    built = {}
    for p in sorted(pages):
        cur = open(p, encoding='utf-8').read()
        m = re.match(r'^---\n(.*?)\n---\n', cur, re.S)
        fm = yaml.safe_load(m.group(1))
        if fm.get('phase3') == 'manual':
            continue
        old = git_show(p) or cur
        fm = yaml.safe_load(re.match(r'^---\n(.*?)\n---\n', old, re.S).group(1))
        title, base, out, fns, links_old = build(p, old, fm)
        built[p] = (title, base, out, fns, links_old, fm)
    json.dump({p: [v[0], v[1]] for p, v in built.items()}, open(os.path.join(S, 'built_index.json'), 'w'))
    # write
    for p, (title, base, out, fns, links_old, fm) in built.items():
        srcs, props = sources_for(base)
        body = []
        for h, t in out.items():
            t = (t or '').strip()
            if t and re.search(r'[A-Za-z0-9]', t):
                body.append(f'## {h}\n{t}')
        body.append('## Related\n%%RELATED%%')
        body.append('## Sources\n' + '\n'.join(srcs) + ('\n\n' + '\n'.join(fns) if fns else ''))
        fm['source'] = props or fm.get('source', [])
        fm['status'] = 'draft' if 'PLACEHOLDER' in ''.join(out.values()) else 'complete'
        fm['updated'] = TODAY
        text = dump_fm(fm) + '\n\n'.join(body) + '\n'
        open(p, 'w', encoding='utf-8').write(text)
    print('converted', len(built))


def dump_fm(d):
    class D(yaml.SafeDumper):
        pass
    D.add_representer(str, lambda dm, s: dm.represent_scalar('tag:yaml.org,2002:str', s))
    t = yaml.dump(d, Dumper=D, sort_keys=False, allow_unicode=True, width=1000)
    t = re.sub(r"^(created|updated): '(\d{4}-\d{2}-\d{2})'$", r'\1: \2', t, flags=re.M)
    return '---\n' + t + '---\n'


if __name__ == '__main__':
    main()
