import sys,os,json,re
sys.path.insert(0,'scripts'); import upd
src=open('chapters/plans/ch075.py').read().split('# =====================================================================================================\n# FIGURE RERUN')[0]
ns={}; exec(src, ns)
NEW, UPD = ns['NEW'], ns['UPD']
gm=json.load(open('chapters/plans/ch075_guids.json')); st=json.load(open('work/state_ch075.json'))
con=upd.ro(); cur={g:(f,t) for g,f,t in con.execute("select guid,flds,tags from notes")}
FIDX=upd.FIDX
def show(g, k, a, b): print(f"  {g} [{k}] plan={len(a)} work={len(b)} startswith={b.startswith(a)} | extra: {b[len(a):][:220]!r}" if b.startswith(a) else f"  {g} [{k}] DIFFERENT plan={a[:150]!r} work={b[:150]!r}")
print("NEW drift")
for c in NEW:
    g=gm[upd.norm(c['t'])]; F,T=cur[g]; F=F.split('\x1f')
    for k,ix in FIDX.items():
        a=c.get(k,""); b=F[ix]
        if a!=b: show(g,k,a,b)
    pt=set(c.get('tags',[])); extra=[x for x in T.split() if x not in pt and 'Grabbs.Smith::Part.VII::(075)' not in x]
    if extra: print("  ",g,"tags+",extra)
print("UPD/state drift")
for g,(f,t) in st.items():
    F=f.split('\x1f'); d=UPD.get(g,{})
    for k,v in d.get('add',{}).items():
        ix=FIDX[k]
        if not (upd.strip(v)[:60] in upd.strip(F[ix])): F[ix]=(F[ix]+"<br>" if F[ix].strip() else "")+v
    W=cur[g][0].split('\x1f')
    for k,ix in FIDX.items():
        if F[ix]!=W[ix]: show(g,k,F[ix],W[ix])
    tt=set(t.split())|set(d.get('tags_add',[])); extra=[x for x in cur[g][1].split() if x not in tt]
    if extra: print("  ",g,"tags+",extra)
