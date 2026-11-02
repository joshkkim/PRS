#!/usr/bin/env python3
"""Check clinical pages against Notes/90 System/Instructions/02 Page Standard.md.

    python3 verify_page.py --all                 # every page under Notes/10 Clinical
    python3 verify_page.py "path/to/page.md" ... # specific pages
    python3 verify_page.py --all --vault /path/to/Vault/Medicine

ERROR = must fix. WARN = review.
"""
import os, re, sys

ORDER = {
    'pathology': ['Overview', 'Anatomy', 'Embryology', 'Presentation', 'Physical Exam', 'Workup', 'Classification',
                  'Management', 'Complications', 'Pearls', 'Attending Preferences', 'Related', 'Sources'],
    'procedure': ['Indications', 'Contraindications', 'Anatomy', 'Personal Prep', 'Setup', 'Steps', 'Pitfalls', 'Postop',
                  'Complications', 'Attending Preferences', 'Related', 'Sources'],
    'consult': ['Urgency', 'History', 'Exam', 'Workup', 'Decision', 'Procedure', 'Supplies', 'Dispo & Follow-up',
                'Note Template', 'Attending Preferences', 'Related', 'Sources'],
    'reference': ['Overview', 'Key Points', 'Indications', 'Contraindications', 'Anatomy', 'Setup', 'Steps', 'Pitfalls',
                  'Postop', 'Complications', 'Pearls', 'Attending Preferences', 'Related', 'Sources'],
    'paper': ['Citation', 'Question', 'Design', 'Findings', 'Limitations', 'Takeaway', 'Related'],
}
ORDER_LONG = {
    'procedure': ['Overview', 'Indications', 'Contraindications', 'Anatomy', 'Personal Prep', 'Preoperative Planning', 'Equipment',
                  'Anesthesia and Positioning', 'Operative Technique', 'Intraoperative Problems', 'Closure and Dressing',
                  'Postoperative Care', 'Rehabilitation', 'Complications', 'Outcomes', 'Pearls', 'Attending Preferences',
                  'Related', 'Sources'],
    'pathology': ['Overview', 'Epidemiology', 'Pathophysiology', 'Anatomy', 'Embryology', 'Classification', 'Presentation',
                  'Physical Exam', 'Workup', 'Differential', 'Nonoperative Management', 'Operative Management',
                  'Complications', 'Prognosis', 'Special Populations', 'Pearls', 'Attending Preferences', 'Related', 'Sources'],
    'consult': ['Overview', 'Triage', 'Phone Call', 'History', 'Exam', 'Workup', 'Decision', 'Bedside Procedure',
                'Medications', 'Supplies', 'Dispo & Follow-up', 'Documentation', 'Complications', 'Pearls',
                'Attending Preferences', 'Related', 'Sources'],
    'reference': ['Overview', 'Key Points', 'Detail', 'Pearls', 'Related', 'Sources'],
}
SUFFIX = {'pathology': 'Pathology', 'procedure': 'Procedure', 'consult': 'Consult', 'reference': 'Reference',
          'paper': 'Paper'}
REQ = ['type', 'region', 'status', 'created', 'updated']
REGIONS = {'hand', 'craniofacial', 'head-neck', 'breast', 'trunk', 'lower-extremity', 'skin', 'aesthetic', 'general'}
FILLER = [r'it is important to', r'plays a (crucial|key|critical) role', r'\bserves as\b', r'key takeaway',
          r'in summary', r'the single most', r'\bnotably,']
RESIDENTS = ['Kuhrau', 'Islam', 'Elver', 'Googe']


def find_vault(start):
    d = os.path.abspath(start)
    while d != '/':
        for c in (d, os.path.join(d, 'Vault/Medicine')):
            if os.path.isdir(os.path.join(c, 'Notes/10 Clinical')):
                return c
        d = os.path.dirname(d)
    sys.exit('vault not found; pass --vault')


def all_names(vault):
    names = set()
    for dp, dn, fn in os.walk(os.path.join(vault, 'Notes')):
        for f in fn:
            names.add(f[:-3] if f.endswith('.md') else f)
    return names


def frontmatter(t):
    m = re.match(r'^---\n(.*?)\n---\n', t, re.S)
    if not m:
        return None, t
    fm = {}
    for line in m.group(1).split('\n'):
        mm = re.match(r'^([A-Za-z_]+):\s*(.*)$', line)
        if mm:
            fm[mm.group(1)] = mm.group(2).strip()
    return fm, t[m.end():]


def check(path, names):
    errs, warns = [], []
    t = open(path, encoding='utf-8').read()
    fm, body = frontmatter(t)
    title = os.path.basename(path)[:-3]
    if fm is None:
        return ['no frontmatter'], []
    for k in REQ:
        if k not in fm or fm[k] in ('', 'null'):
            (errs if k != 'created' else warns).append(f'missing property: {k}')
    typ = fm.get('type', '')
    if typ not in ORDER:
        return errs + [f'unknown type: {typ}'], warns
    long = fm.get('form') == 'long'
    if long and typ not in ORDER_LONG:
        return errs + [f'no long form defined for type {typ}'], warns
    want = f'({SUFFIX[typ]}, Long Form)' if long else f'({SUFFIX[typ]})'
    if not title.endswith(want):
        errs.append(f'title must end with {want}')
    if '[' in title or ']' in title:
        errs.append('square brackets in title')
    if fm.get('region') and fm['region'] not in REGIONS:
        errs.append(f'bad region: {fm["region"]}')
    if fm.get('status') not in ('stub', 'draft', 'complete'):
        errs.append(f'bad status: {fm.get("status")}')
    heads = re.findall(r'^## (.+?)\s*$', body, re.M)
    order = ORDER_LONG[typ] if long else ORDER[typ]
    unknown = [h for h in heads if h not in order]
    if unknown:
        errs.append(f'non-template sections: {unknown}')
    idx = [order.index(h) for h in heads if h in order]
    if idx != sorted(idx):
        errs.append('sections out of order')
    if len(set(heads)) != len(heads):
        errs.append('duplicate sections')
    if 'Related' not in heads:
        warns.append('no Related section')
    if typ != 'paper' and 'Sources' not in heads and fm.get('status') != 'stub':
        warns.append('no Sources section')
    for h in re.findall(r'^#{2,6} (.+)$', body, re.M):
        if ' — ' in h:
            warns.append(f'em dash in heading: {h}')
    refs = set(re.findall(r'\[\^([^\]]+)\](?!:)', body))
    defs = set(re.findall(r'^\[\^([^\]]+)\]:', body, re.M))
    for r in sorted(refs - defs):
        errs.append(f'footnote without definition: {r}')
    for d in sorted(defs - refs):
        warns.append(f'unused footnote: {d}')
    for m in re.finditer(r'^>.*\[\^[^\]]+\]', body, re.M):
        warns.append('footnote inside callout')
        break
    for m in re.finditer(r'\[\[([^\]\|#\n]+?)(?:#[^\]\|\n]*)?(?:\\?\|[^\]\n]*)?\]\]', body):
        tgt = os.path.basename(m.group(1).strip())
        if tgt and tgt not in names:
            warns.append(f'unresolved link: {tgt}')
    for ln in body.split('\n'):
        if ln.lstrip().startswith('|') and re.search(r'\[\[[^\]]*[^\\]\|[^\]]*\]\]', ln):
            errs.append('unescaped | inside a table wikilink')
            break
    low = body.lower()
    for f in FILLER:
        if re.search(f, low):
            warns.append(f'filler phrase: {f}')
    ap = re.search(r'^## Attending Preferences\n(.*?)(?=^## |\Z)', body, re.S | re.M)
    if ap:
        for r in RESIDENTS:
            if re.search(r'### Dr\.? ' + r, ap.group(1)):
                errs.append(f'resident under Attending Preferences: {r}')
    short_title = title.replace(', Long Form)', ')') if long else title
    long_title = title if long else title[:-1] + ', Long Form)'
    if long:
        sp = os.path.join(os.path.dirname(os.path.dirname(path)), short_title + '.md')
        if short_title not in names:
            errs.append(f'no short page: {short_title}')
        elif os.path.exists(sp):
            st = open(sp, encoding='utf-8').read()
            if f'[[{long_title}' not in st:
                warns.append('short page does not link to this long form')
            skeys = {k for k in re.findall(r'^\[\^([^\]]+)\]:', st, re.M) if re.match(r'(grabb|janis|neligan|greens?|optech|ot|flaps|michigan|dallas|ellis|gs)\d*', k)}
            missing = sorted(skeys - defs)
            if missing:
                warns.append(f'short-page textbook footnotes missing here: {missing[:6]}')
            if '## Attending Preferences' in st and f'![[{short_title}#Attending Preferences]]' not in body:
                warns.append('Attending Preferences not embedded from the short page')
            for sec in ('Personal Prep', 'Postop Plan'):
                if re.search(r'^#{2,4} ' + sec + r'$', st, re.M) and f'![[{short_title}#{sec}]]' not in body:
                    warns.append(f'{sec} not embedded from the short page')
    if typ == 'procedure' and not long:
        for sec, pat in (('Personal Prep', r'^## Personal Prep$'), ('Postop Plan', r'^#### Postop Plan$')):
            if not re.search(pat, body, re.M):
                warns.append(f'missing {sec}')
        if ap:
            bs = re.search(r'^### By Step\n(.*?)(?=^#{1,3} |\Z)', ap.group(1), re.S | re.M)
            if re.search(r'^### Dr\.? ', ap.group(1), re.M) and not bs:
                warns.append('attending entries but no ### By Step list')
            if bs:
                for ln in bs.group(1).strip().split('\n'):
                    if ln.strip() and not re.match(r'^- \*\*[^*]+\*\* · [^:]+: \S', ln):
                        warns.append(f'By Step line not "- **Step** · Attending: preference": {ln[:60]}')
                        break
    if typ in ORDER_LONG and fm.get('status') == 'complete' and long_title not in names:
        warns.append('no long form yet')
    paras = [l for l in body.split('\n') if len(l) > (300 if long else 220) and not re.match(r'^\s*([-*+|#>]|\d+\.|\[\^)', l)]
    if paras:
        warns.append(f'{len(paras)} paragraph line(s) >220 chars; use bullets')
    return errs, warns


def main():
    args = sys.argv[1:]
    vault = None
    if '--vault' in args:
        i = args.index('--vault')
        vault = args[i + 1]
        del args[i:i + 2]
    vault = vault or find_vault(os.getcwd())
    names = all_names(vault)
    if '--all' in args:
        paths = []
        for dp, dn, fn in os.walk(os.path.join(vault, 'Notes/10 Clinical')):
            paths += [os.path.join(dp, f) for f in fn if f.endswith('.md')]
        for dp, dn, fn in os.walk(os.path.join(vault, 'Notes/20 Research/Papers')):
            paths += [os.path.join(dp, f) for f in fn if f.endswith('.md')]
    else:
        paths = args
    ne = nw = 0
    for p in sorted(paths):
        e, w = check(p, names)
        ne += len(e)
        nw += len(w)
        if e or (w and '--quiet' not in sys.argv):
            print(os.path.relpath(p, vault))
            for x in e:
                print('  ERROR', x)
            for x in w:
                print('  WARN ', x)
    print(f'{len(paths)} pages · {ne} errors · {nw} warnings')
    sys.exit(1 if ne else 0)


if __name__ == '__main__':
    main()
