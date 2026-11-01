import re,sys,json,pathlib
sys.path.insert(0,'/tmp/claude-0/-home-user-prs/8b6fa70c-d6db-58f3-a86f-a6df25b92864/scratchpad')
from cand import pick_chapter,ROOT,S
items=json.load(open(S+'/items.json'))
def cite(b,c,t):
    if b=='Neligan':
        m=re.match(r'V(\d+)-(.+)',c); return f"*Plastic Surgery* (Neligan), 5th ed. Vol {m[1]}, Ch. {m[2]}, {t}."
    if b=='OpTech':
        m=re.match(r'P(\d+)-0?(\d+)',c); return f"*Operative Techniques in Plastic Surgery*, 3rd ed. Part {m[1]}, Ch. {m[2]}, {t}."
    return {'Grabb':"*Grabb and Smith's Plastic Surgery*, 9th ed.",'Janis':'*Essentials of Plastic Surgery*, 3rd ed.','Green':"*Green's Operative Hand Surgery*, 8th ed.",
     'Flaps':'*Flaps and Reconstructive Surgery*, 2nd ed.','Michigan':'*Michigan Manual of Plastic Surgery*, 2nd ed.','Dallas':'*Dallas Rhinoplasty: Nasal Surgery by the Masters*, 4th ed.',
     'Ellis':"*Ellis and Zide's Surgical Approaches to the Facial Skeleton*, 3rd ed."}[b]+f" Ch. {c}, {t}."
PFX={'Grabb':'grabb','Janis':'janis','Neligan':'neligan','Green':'greens','OpTech':'optech','Flaps':'flaps','Michigan':'michigan','Dallas':'dallas','Ellis':'ellis'}
SEC={'pathology':'Pearls','procedure':'Pitfalls','consult':'Decision','reference':'Pitfalls'}
blocks=re.split(r'^#(\d+)\s*$',open(sys.argv[1]).read(),flags=re.M)
for i in range(1,len(blocks),2):
    idx=int(blocks[i]); lines=[l.rstrip() for l in blocks[i+1].strip().split('\n') if l.strip()]
    b,page=items[idx]; c,t=pick_chapter(page,b)
    sec=None
    if lines and lines[0].startswith('!'): sec=lines.pop(0)[1:].strip()
    if not lines: print('skip',idx); continue
    p=ROOT/page; s=p.read_text()
    typ=re.search(r'^type: (\w+)',s,re.M)[1]; sec=sec or SEC[typ]
    key=(PFX[b]+c).lower()
    fl=f'[^{key}]: {cite(b,c,t)}'
    m=re.search(r'^\[\^'+re.escape(key)+r'\]: (.*)$',s,re.M)
    newdef = m is None
    lines=[l if l.startswith(('-','\t')) else '- '+l for l in lines]
    lines=[l if ('[^' in l or l.startswith('\t')) else re.sub(r'(\s*\[verify[^\]]*\])?$',lambda mm:f'[^{key}]'+(mm.group(0) or ''),l,count=1) for l in lines]
    L=s.split('\n'); H='## '+sec
    if H not in L:
        for a in ['## Attending Preferences','## Related']:
            if a in L: j=L.index(a); L[j:j]=[H,'']; break
    j=L.index(H)+1
    while j<len(L) and not L[j].startswith('## ') and L[j]!='#### Staffing Checklist': j+=1
    k=j
    while L[k-1].strip()=='': k-=1
    L[k:k]=lines; s='\n'.join(L)
    if newdef:
        ms=list(re.finditer(r'^\[\^[^\]]+\]:.*$',s,re.M))
        if ms:
            # insert before '#### Further Reading' if the last def is after it
            fr=s.find('#### Further Reading')
            cand=[x for x in ms if fr<0 or x.start()<fr]
            pos=(cand or ms)[-1].end(); s=s[:pos]+'\n'+fl+s[pos:]
        else: s=s.rstrip('\n')+'\n\n'+fl+'\n'
    p.write_text(s); print('ok',idx,page.split('/')[-1][:40],b,c,len(lines))
