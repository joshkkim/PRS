import re,sys,pathlib,json
ROOT=pathlib.Path('/home/user/prs/Vault/Medicine/Notes/10 Clinical')
APPLY='--apply' in sys.argv
SKIP=re.compile(r'^(Attending Preferences|Dispo & Follow-up|Note Template|Physical Exam|Staffing Checklist|Decision Making)$')
EDIT=re.compile(r"\b(Actually|Why|What|How|Which|Matters|Decides?|Drives|Defining|Know Cold|Explicitly|Get the Direction|Not Before|Not a Binary|Not Yet an Answer|The Actual|Teach|Contact the|The One|And Why|And Both|Sources (Disagree|Differ)|Is Made|Separate the|Fundamental|Deciding|Every Displaced|Usual Volumes|Algorithm|The Distinction|Narrow Indications|Three-phase|The Data|Both Definitions)\b",re.I)
SRC=re.compile(r"(Grabb|Janis|Neligan|Green'?s|Operative Techniques|Michigan|Table|Ch\.|after |per |Tebbetts|Mulliken|Wehbe|Smith & Albin|Goodman)",re.I)
OVR=json.load(open(sys.argv[1])) if len(sys.argv)>1 and sys.argv[1].endswith('.json') else {}
SMALL={'a','an','the','and','or','of','for','to','in','on','at','by','vs','vs.','with','after','from','per'}
def tc(h):
    w=h.split(' ')
    for i,x in enumerate(w):
        if x and x[0].islower() and (i==0 or x.lower() not in SMALL) and x.isalpha(): w[i]=x[0].upper()+x[1:]
    return ' '.join(w)
def short(h):
    if h in OVR: return OVR[h][0],OVR[h][1:]
    notes=[]
    # parentheticals
    for m in list(re.finditer(r'\s*\(([^()]*(?:\([^()]*\))?[^()]*)\)',h)):
        c=m.group(1)
        if '`' in c: notes.append('*Service phrases:* '+', '.join(re.findall(r'`[^`]+`',c)) + ('' if not re.sub(r'`[^`]+`|service|phrases?|protocol|resident template|[,:;\s]','',c,flags=re.I) else ''))
        elif SRC.search(c): notes.append('*Source:* '+c)
        elif re.match(r'Dr\. ',c): notes.append('*'+c+'*')
        else: continue
        h=h.replace(m.group(0),'')
    h=h.strip()
    if ': ' in h and not re.match(r'(Dr\.|Stage \d|Bedside|Operating room|Open PVR|Variant)',h):
        pre,suf=h.split(': ',1)
        if suf.startswith('Dr. '): notes.append('*'+suf+'*'); h=pre
        elif EDIT.search(suf) or len(pre.split())>=2: h=pre
    h=re.sub(r'\s+[:–-]\s*$','',h)
    return tc(h),notes
changes=0
for p in sorted(ROOT.rglob('*.md')):
    lines=p.read_text().split('\n'); out=[]; ch=False; infm=False
    for i,l in enumerate(lines):
        m=re.match(r'^(#{2,5}) (.+)$',l)
        if m and not SKIP.match(m.group(2)):
            h=m.group(2); 
            fn=re.findall(r'\[\^[^\]]+\]$',h); hh=re.sub(r'\[\^[^\]]+\]$','',h)
            if len(hh.split())>4 or hh in OVR:
                n,notes=short(hh)
                if n!=hh or notes:
                    changes+=1; ch=True
                    if not APPLY: print(f'{p.parent.name}/{p.stem[:28]:28} | {hh}  →  {n}  {notes if notes else ""}')
                    out.append(f'{m.group(1)} {n}')
                    out+=notes
                    if fn: out.append('*Sources:* '+fn[0])
                    continue
        out.append(l)
    if APPLY and ch: p.write_text('\n'.join(out))
print('changes',changes)
