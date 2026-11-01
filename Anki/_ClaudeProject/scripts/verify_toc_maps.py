#!/usr/bin/env python3
"""Check every chapter map entry against the text cache.
A start page passes if the chapter's title (first ~3 significant words) appears
on that page. Also flags blank/truncated titles and bad ranges.
  python3 verify_toc_maps.py [-v]"""
import json, os, re, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
WORK = os.path.expanduser('~/mnt/Texts/_work')
REG = json.load(open(os.path.join(HERE, 'books.json')))
STOP = {'the','of','and','in','a','an','to','for','with','or','on','its','their','at'}
import unicodedata
norm = lambda s: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKC', s).lower())
cache = {}
def page(book, p):
    if book not in cache:
        cache[book] = open(os.path.join(WORK, book + '.txt'), errors='replace').read().split('\n<<p.')
    t = cache[book]; return t[p - 1] if 0 < p <= len(t) else ''
bad = 0; tot = 0
for fn in sorted({b['toc'] for b in REG.values() if b.get('toc')}):
    m = json.load(open(os.path.join(PROJ, fn))); fails = []
    for k, e in m.items():
        tot += 1
        if not e.get('start'): fails.append(f'{k}: NO START PAGE'); continue
        if e['end'] < e['start']: fails.append(f'{k}: end {e["end"]} < start {e["start"]}')
        t = e.get('title', '')
        if not t: fails.append(f'{k}: blank title')
        elif re.search(r'(\b(the|of|and|in|for|with|to)|[,:–-])$', t, re.I): fails.append(f'{k}: title looks truncated: "{t}"')
        if e.get('missing_pages'): fails.append(f'{k}: PDF pages {e["missing_pages"]} are failed captures (content missing from the PDF)'); continue
        words = [w for w in re.findall(r'[A-Za-z]{3,}', t) if w.lower() not in STOP][:3]
        txt = norm(page(e['book'], e['start']) + page(e['book'], e['start'] + 1)[:1500])
        if words and not all(norm(w) in txt for w in words):
            fails.append(f'{k}: p.{e["start"]} does not show "{" ".join(words)}" ({t[:50]})')
    bad += len(fails)
    print(f'{fn}: {len(m)} entries, {len(fails)} flags')
    for f in fails[: (999 if '-v' in sys.argv else 12)]: print('   ', f)
print(f'TOTAL {tot} entries, {bad} flags')
