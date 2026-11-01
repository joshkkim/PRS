import re,sys,json,pathlib,subprocess,collections,functools
S='/tmp/claude-0/-home-user-prs/8b6fa70c-d6db-58f3-a86f-a6df25b92864/scratchpad'
ROOT=pathlib.Path('/home/user/prs/Vault/Medicine/Notes/10 Clinical')
T='/home/user/prs/Anki/_ClaudeProject/scripts/texts.py'
BK={'Grabb':'grabb','Janis':'janis','Neligan':'neligan','Green':'greens','OpTech':'optech','Flaps':'flaps','Michigan':'michigan','Dallas':'dallas','Ellis':'ellis'}
STOP=set('the and of a an to in for with or on by at from (pathology) (procedure) (consult) (reference) flap flaps repair reconstruction injury surgery'.split())
@functools.lru_cache(None)
def toc(b):
    out=subprocess.run(['python3',T,'toc',BK[b]],capture_output=True,text=True).stdout
    d={}
    for l in out.splitlines():
        m=re.match(r'\s*(\S+)\s+\S+\s+pp\.\S+\s+\[[^\]]*\]\s+(.*)',l)
        if m: d[m.group(1)]=m.group(2).strip()
    return d
def body(b,c):
    f=pathlib.Path(S)/'cache'/f'{b}_{c}.txt'
    if f.exists(): return f.read_text()
    raw=subprocess.run(['python3',T,'chapter',BK[b],c,'--body'],capture_output=True,text=True).stdout
    left=[];right=[]
    for page in re.split(r'<<p\.\d+>>',raw):
        L=[];R=[]
        for line in page.split('\n'):
            if not line.strip(): L.append('');R.append('');continue
            lead=len(line)-len(line.lstrip())
            parts=re.split(r'\s{4,}',line.strip())
            if len(parts)>=2 and lead<30: L.append(parts[0]); R.append(' '.join(parts[1:]))
            elif lead>=35: R.append(line.strip())
            else: L.append(line.strip())
        left+=L; right+=R
    txt=' '.join(left)+' '+' '.join(right)
    txt=re.sub(r'(\w)- (\w)',r'\1\2',txt); txt=re.sub(r'\s+',' ',txt).replace('%e ','The ').replace('ﬁ','fi').replace('"exion','flexion').replace('"exor','flexor').replace('"rst','first').replace('!ap','flap').replace('!ow','flow').replace('!x','fix').replace('!rst','first').replace('!b','fib').replace('!n','fin').replace('!u','flu').replace('!e','fle').replace('ﬂ','fl')
    f.parent.mkdir(exist_ok=True); f.write_text(txt); return txt
def pick_chapter(page,book):
    p=ROOT/page; fm=p.read_text().split('---')[1]
    chs=[m[1] for m in re.findall(r'^- (\S+) (\S+)',fm,re.M) if ('Green' if m[0].startswith('Green') else m[0])==book]
    words={w for w in re.findall(r"[a-z]+",p.stem.lower()) if w not in STOP and len(w)>2}
    t=toc(book)
    best=max(chs,key=lambda c:(len(words & set(re.findall(r'[a-z]+',t.get(c,'').lower()))),-chs.index(c)))
    return best,t.get(best,'')
def cands(page,book,ch,n=7,rx=None):
    txt=body(book,ch); pg=(ROOT/page).read_text()
    al=re.findall(r'^- (.+)$',pg.split('---')[1].split('source:')[0],re.M)
    kw={w for a in al+[(ROOT/page).stem] for w in re.findall(r'[a-z]{4,}',a.lower()) if w not in STOP}
    sents=re.split(r'(?<=[.!?])\s+(?=[A-Z])|\s*[■▶•☑♦○●]\s*|\s(?=TIP:|CAUTION:|NOTE:)',txt)
    out=[]
    for s in sents:
        s=s.strip()
        if not (35<len(s)<260): continue
        if rx and not re.search(rx,s,re.I): continue
        if re.search(r'et al\.?,|J [A-Z][a-z]+ Surg|Plast Reconstr Surg \d|\d{4};\d|doi|Copyright|Fig\.|Figure|Table \d|\(A\)|Video',s): continue
        if not re.search(r'\b(is|are|was|were|be|been|should|can|may|must|has|have|had|occur\w*|requir\w*|use[sd]?|using|allow\w*|result\w*|show\w*|found|report\w*|recommend\w*|perform\w*|place[sd]?|includ\w*|caus\w*|lead\w*|develop\w*|present\w*)\b',s) and not re.search(r'\d',s) and not s.startswith(('TIP','CAUTION','NOTE')): continue
        nums=re.findall(r'\d+(?:\.\d+)?',s)
        score=0
        if re.search(r'\d+(\.\d+)?\s?(%|mm|cm|mL|cc|g\b|weeks?|days?|hours?|months?|years?|degrees|°|units|mg)',s): score+=3
        score+=sum(1 for w in kw if w in s.lower())
        if re.search(r'\b(should|must|avoid|never|always|contraindicat|indicat|risk|most common|recommend|key|critical|important)\b',s,re.I): score+=2
        if nums and all(x in pg for x in nums if len(x)>1): score-=4
        if re.search(r'[a-z] [A-Z][a-z]+ [a-z]+ [A-Z]',s) and score<5: score-=1
        out.append((score,s))
    out.sort(key=lambda x:-x[0]); seen=set(); res=[]
    for sc,s in out:
        k=s[:40]
        if k in seen: continue
        seen.add(k); res.append(s)
        if len(res)>=n: break
    return res
if __name__=='__main__':
    if sys.argv[1]=='rebuild':
        gaps=json.load(open(S+'/gaps.json')); na=[tuple(x) for x in json.load(open(S+'/na_named.json'))]
        items=[(b,p) for b in ['Neligan','Janis','Grabb','Michigan','OpTech','Flaps','Green','Dallas','Ellis'] for p in gaps.get(b,[]) if (b,p) not in na]
        json.dump(items,open(S+'/items.json','w')); print(len(items)); sys.exit()
    items=json.load(open(S+'/items.json'))
    a,z=int(sys.argv[1]),int(sys.argv[2]); n=int(sys.argv[3]) if len(sys.argv)>3 else 6; rx=sys.argv[4] if len(sys.argv)>4 else None
    for i in range(a,min(z,len(items))):
        b,p=items[i]; ch,title=pick_chapter(p,b)
        print(f'#{i} {p} || {b} {ch}: {title}')
        for s in cands(p,b,ch,n,rx): print('  · '+s[:230])
