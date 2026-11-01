#!/usr/bin/env python3
"""Textbook lookup over the page-marked cache in Texts/_work (built by build_text_cache.py).

Page numbers are always PDF pages (the <<p.N>> markers = pdftotext -f/-l), not printed folios.

  texts.py books                          list books, pages, cache status
  texts.py toc <book> [regex]             chapters with PDF page ranges (filter titles by regex)
  texts.py chapter <book> <key> [--body]  print a chapter; --body drops the reference list
  texts.py pages <book> <from> [<to>]     print PDF pages
  texts.py where <book> <page>            which chapter a PDF page belongs to
  texts.py find <regex> [--book a,b] [--ctx N] [--max N]
                                          case-insensitive search; hits show book, page, chapter
  texts.py phrases [regex]                list SmartPhrases (name, page, Surgeon: line if any)
  texts.py phrase <NAME>                  print one SmartPhrase body

<book> is a slug from books.json or an alias: grabb, grabb8, greens, janis, neligan
(chapter keys V1-15, V2-8.3 …; picks the volume automatically), flaps, optech,
netter, netter8, michigan, dallas, ellis, primus, prs, review, smartphrases.
"""
import json, os, re, signal, sys, unicodedata
signal.signal(signal.SIGPIPE, signal.SIG_DFL)   # quiet when piped into head
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
TEXTS = os.path.expanduser('~/mnt/Texts'); WORK = os.path.join(TEXTS, '_work')
REG = json.load(open(os.path.join(HERE, 'books.json')))
ALIAS = {'grabb': 'grabb9', 'greens': 'greens8', "green's": 'greens8', 'green': 'greens8', 'janis': 'janis3',
         'flaps': 'flaps2', 'wei': 'flaps2', 'optech': 'optech3', 'ot': 'optech3', 'netter': 'netter7',
         'michigan': 'michigan2', 'dallas': 'dallas4', 'ellis': 'ellis3', 'prs': 'prs_essentials',
         'review': 'review_prs', 'sp': 'smartphrases', 'neligan': 'neligan', 'grabb8': 'grabb8'}
_pages, _toc = {}, {}

def slug(b):
    b = b.lower(); b = ALIAS.get(b, b)
    if b != 'neligan' and b not in REG: sys.exit(f'unknown book {b}; try: texts.py books')
    return b

def pages(s):
    if s not in _pages:
        p = os.path.join(WORK, s + '.txt')
        if not os.path.exists(p): sys.exit(f'{s}: no cache — run build_text_cache.py')
        raw = open(p, errors='replace').read().split('\n<<p.')
        _pages[s] = [c.split('>>\n', 1)[1] if '>>\n' in c else '' for c in raw]
        _pages[s][0] = raw[0].split('>>\n', 1)[1] if '>>\n' in raw[0] else raw[0]
    return _pages[s]

def toc(s):
    fn = 'neligan_toc.json' if s == 'neligan' else REG[s].get('toc')
    if not fn: return {}
    if fn not in _toc: _toc[fn] = json.load(open(os.path.join(PROJ, fn)))
    m = _toc[fn]
    return m if s in ('neligan',) or s.startswith('neligan') is False else {k: v for k, v in m.items() if v.get('book') == s}

def entry(s, key):
    m = toc(s); k = key
    if s in ('optech3',) and re.fullmatch(r'\d+-\d+', key): k = 'P' + key
    if s == 'optech3' and re.fullmatch(r'P\d+-\d', k): k = k[:-1] + '0' + k[-1]
    if s == 'neligan' and not k.upper().startswith('V'): sys.exit('neligan keys look like V1-15 or V2-8.3')
    k = k.upper() if s in ('neligan', 'optech3') else k
    if k not in m: sys.exit(f'{s}: no chapter {key}. Use: texts.py toc {s}')
    return k, m[k]

def show(s, a, b, body=False):
    P = pages(s); out = []
    for p in range(a, b + 1):
        t = P[p - 1]
        if body:
            mm = re.search(r'^\s*(REFERENCES|References|Suggested Readings?|SUGGESTED READINGS?|Bibliography)\s*$', t, re.M)
            if mm: out.append(f'<<p.{p}>>\n' + t[:mm.start()]); break
        out.append(f'<<p.{p}>>\n' + t)
    print('\n'.join(out))

def chapter_of(s, p):
    best = None
    for k, e in toc(s).items():
        if e.get('start') and e['start'] <= p <= e['end'] and (e.get('book', s) == s):
            if best is None or e['start'] >= best[1]['start']: best = (k, e)
    return best

GENERIC = set('ASSESSMENT ASSESMENT OBJECTIVE SUBJECTIVE PLAN IMAGING MEDICATIONS MEDS ALLERGIES ACTIVITY '
              'ANTIBIOTICS DRESSINGS DRESSING BRAS NAUSEA SHOWERS SHOWER PAIN DRAINS COMPRESSION LOCAL HEENT '
              'DIAGNOSES DIAGNOSIS DIET LABS VITALS IMPRESSION EXAM FOLLOWUP DISPOSITION SUTURES SMOKING '
              'DRIVING BATHING WORK HISTORY INDICATIONS PROCEDURE FINDINGS RECOMMENDATIONS'.split())

def phrase_index():
    P = pages('smartphrases'); idx = []
    for pi, t in enumerate(P):
        lines = t.split('\n')
        for i, l in enumerate(lines):
            name = l.strip()
            # phrase names sit after TWO blank lines (or at the top of a page); in-body
            # headings such as ASSESSMENT / HEENT have at most one blank line before them
            if re.fullmatch(r'[A-Z0-9][A-Z0-9_\-]{3,}', name) and (i == 0 or (i >= 2 and not lines[i - 1].strip() and not lines[i - 2].strip())):
                idx.append([name, pi + 1, i])
    # a generic section word (ASSESSMENT, DRESSINGS …) counts as a phrase name only if it
    # sits in alphabetical order between the neighbouring real phrase names
    real = [x[0] for x in idx if x[0] not in GENERIC]; keep = []; ri = 0
    for x in idx:
        if x[0] in GENERIC:
            nxt = next((r for r in real[ri:] if r >= (keep[-1][0] if keep else '')), '~')
            if not ((keep[-1][0] if keep else '') <= x[0] <= nxt): continue
        else: ri += 1
        keep.append(x)
    idx = keep
    out = []
    for j, (name, p, i) in enumerate(idx):
        np_, ni = (idx[j + 1][1], idx[j + 1][2]) if j + 1 < len(idx) else (len(P), 10**9)
        body = []
        for pp in range(p, np_ + 1):
            ls = P[pp - 1].split('\n'); lo = i + 1 if pp == p else 0; hi = ni if pp == np_ else len(ls)
            body += ls[lo:hi]
        text = '\n'.join(body).strip()
        sg = re.search(r'^\s*(?:Attending )?Surgeon\(?s?\)?:\s*(.+)$', text, re.M | re.I)
        out.append({'name': name, 'page': p, 'surgeon': sg.group(1).strip() if sg else '', 'body': text})
    return out

def main():
    a = sys.argv[1:]
    if not a or a[0] in ('-h', '--help'): print(__doc__); return
    cmd = a[0]
    if cmd == 'books':
        man = json.load(open(os.path.join(WORK, 'cache_manifest.json'))) if os.path.exists(os.path.join(WORK, 'cache_manifest.json')) else {}
        for s, b in REG.items():
            st = os.stat(os.path.join(TEXTS, b['pdf'])); m = man.get(s, {})
            ok = m and m.get('pdf_size') == st.st_size and m.get('pdf_mtime') == int(st.st_mtime)
            print(f'{s:15s} {m.get("pages","?"):>5} pp  {"cached " + m.get("built","") if ok else "STALE — rerun build_text_cache.py"}  {b["title"]} {b["ed"]}  [toc: {b.get("toc") or "-"}]')
    elif cmd == 'toc':
        s = slug(a[1]); rx = re.compile(a[2], re.I) if len(a) > 2 else None
        for k, e in toc(s).items():
            if rx and not rx.search(e['title'] + ' ' + e.get('part', '')): continue
            miss = f'  !! missing PDF pages {e["missing_pages"]}' if e.get('missing_pages') else ''
            print(f'{k:>8}  {e.get("book",""):11s} pp.{e["start"]}-{e["end"]}  [{e.get("part","")}] {e["title"]}{miss}')
    elif cmd == 'chapter':
        s = slug(a[1]); k, e = entry(s, a[2])
        print(f'### {REG[e["book"]]["cite"]} ch. {k}: {e["title"]}  (PDF pp.{e["start"]}-{e["end"]}, {e["book"]})')
        show(e['book'], e['start'], e['end'], body='--body' in a)
    elif cmd == 'pages':
        s = slug(a[1]); f = int(a[2]); t = int(a[3]) if len(a) > 3 else f; show(s, f, t)
    elif cmd == 'where':
        s = slug(a[1]); c = chapter_of(s, int(a[2])); print(f'{c[0]}: {c[1]["title"]} (pp.{c[1]["start"]}-{c[1]["end"]})' if c else 'front/back matter')
    elif cmd == 'find':
        rx = re.compile(a[1], re.I)
        books = [slug(x) for x in a[a.index('--book') + 1].split(',')] if '--book' in a else [s for s in REG if s != 'smartphrases']
        books = [x for b in books for x in ([s for s in REG if s.startswith('neligan5')] if b == 'neligan' else [b])]
        ctx = int(a[a.index('--ctx') + 1]) if '--ctx' in a else 0; mx = int(a[a.index('--max') + 1]) if '--max' in a else 40
        for s in books:
            n = 0
            for p, t in enumerate(pages(s), 1):
                ls = t.split('\n')
                for i, l in enumerate(ls):
                    if rx.search(unicodedata.normalize('NFKC', l)):
                        n += 1
                        if n > mx: break
                        c = chapter_of(s, p); cs = f'{c[0]} {c[1]["title"][:40]}' if c else '-'
                        snip = ' / '.join(x.strip() for x in ls[max(0, i - ctx): i + ctx + 1])
                        print(f'{s} p.{p} [{cs}]: {re.sub(r"  +", "  ", snip)[:300]}')
                if n > mx: print(f'{s}: … more than {mx} hits'); break
    elif cmd == 'phrases':
        rx = re.compile(a[1], re.I) if len(a) > 1 else None
        for x in phrase_index():
            if rx and not (rx.search(x['name']) or rx.search(x['surgeon'])): continue
            print(f'{x["name"]:32s} p.{x["page"]:<4} {x["surgeon"][:60]}')
    elif cmd == 'phrase':
        hits = [x for x in phrase_index() if x['name'] == a[1].upper()]
        if not hits: sys.exit('not found; try: texts.py phrases <regex>')
        for x in hits: print(f'### {x["name"]} (SmartPhrases p.{x["page"]})\n{x["body"]}\n')
    else:
        print(__doc__)

if __name__ == '__main__': main()
