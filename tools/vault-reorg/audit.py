import re,pathlib,json,sys,collections
ROOT=pathlib.Path('/home/user/prs/Vault/Medicine/Notes/10 Clinical')
BOOKS={'Grabb':r'grabb|gs\d|Grabb','Janis':r'janis|Essentials of Plastic','Neligan':r'neligan|Neligan','Green':r"green|Green's",'OpTech':r'optech|^ot\d|Operative Techniques','Flaps':r'flaps|Flaps and Reconstructive|Flaps &','Michigan':r'michigan|Michigan','Dallas':r'dallas|Dallas','Ellis':r'ellis|Ellis'}
gaps=collections.defaultdict(list)
for p in sorted(ROOT.rglob('*.md')):
    s=p.read_text(); fm=s.split('---')[1]
    src=re.findall(r'^- (\w+)',fm.split('source:')[1].split('attendings:')[0],re.M) if 'source:' in fm else []
    books={b.replace("Green's",'Green') for b in src}
    books={'Green' if b.startswith('Green') else b for b in books}
    defs=re.findall(r'^\[\^([^\]]+)\]:(.*)$',s,re.M)
    used=set(re.findall(r'\[\^([^\]]+)\](?!:)',s))
    for b in sorted(books):
        if b not in BOOKS: continue
        pat=re.compile(BOOKS[b],re.I)
        ok=any((pat.search(k) or pat.search(t)) and k in used for k,t in defs)
        if not ok: gaps[b].append(str(p.relative_to(ROOT)))
tot=0
for b,v in gaps.items():
    print(f'== {b}: {len(v)}'); tot+=len(v)
    if '-v' in sys.argv: print('  '+'\n  '.join(v))
print('total gaps',tot)
json.dump(gaps,open('/tmp/claude-0/-home-user-prs/8b6fa70c-d6db-58f3-a86f-a6df25b92864/scratchpad/gaps.json','w'),indent=1)
