#!/usr/bin/env python3
"""Source-coverage audit for the vault's clinical pages.

For every page, each book named in the `source:` property must contribute at least
one footnote that is actually referenced in the page body.

  python3 Anki/_ClaudeProject/scripts/audit_sources.py            # summary by book
  python3 Anki/_ClaudeProject/scripts/audit_sources.py -v         # list each page
  python3 Anki/_ClaudeProject/scripts/audit_sources.py PAGE.md    # one page
  python3 audit_sources.py --vault "/path/to/Medicine"             # any vault copy
"""
import re, sys, pathlib, collections
def find_root():
    argv = sys.argv
    if '--vault' in argv:
        i = argv.index('--vault'); v = pathlib.Path(argv[i + 1]); del argv[i:i + 2]
        return v / 'Notes/10 Clinical'
    for d in [pathlib.Path.cwd(), *pathlib.Path.cwd().parents]:
        for c in (d / 'Notes/10 Clinical', d / 'Vault/Medicine/Notes/10 Clinical'):
            if c.is_dir(): return c
    return pathlib.Path(__file__).resolve().parents[3] / 'Vault/Medicine/Notes/10 Clinical'
ROOT = find_root()
BOOKS = {'Grabb': r'grabb|gs\d|Grabb', 'Janis': r'janis|Essentials of Plastic', 'Neligan': r'neligan|Neligan',
         'Green': r"green|Green's", 'OpTech': r'optech|^ot\d|Operative Techniques', 'Flaps': r'flaps|Flaps and Reconstructive|Flaps &',
         'Michigan': r'michigan|Michigan', 'Dallas': r'dallas|Dallas', 'Ellis': r'ellis|Ellis'}
def gaps(p):
    s = p.read_text(); fm = s.split('---')[1]
    src = re.findall(r'^- (\S+)', fm.split('source:')[1].split('attendings:')[0], re.M) if 'source:' in fm else []
    books = {'Green' if b.startswith('Green') else b for b in src}
    defs = re.findall(r'^\[\^([^\]]+)\]:(.*)$', s, re.M)
    used = set(re.findall(r'\[\^([^\]]+)\](?!:)', s))
    out = []
    for b in sorted(books & BOOKS.keys()):
        pat = re.compile(BOOKS[b], re.I)
        if not any((pat.search(k) or pat.search(t)) and k in used for k, t in defs): out.append(b)
    return out
args = [a for a in sys.argv[1:] if not a.startswith('-')]
pages = [pathlib.Path(a) for a in args] or sorted(ROOT.rglob('*.md'))
res = collections.defaultdict(list)
for p in pages:
    for b in gaps(p): res[b].append(p.stem)
for b, v in sorted(res.items()):
    print(f'{b}: {len(v)}')
    if '-v' in sys.argv or args: print('  ' + '\n  '.join(v))
print(f'{len(pages)} pages · {sum(map(len, res.values()))} book gaps')
