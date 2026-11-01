import sys,json,sqlite3,re,zipfile,os; sys.path.insert(0,'scripts'); import upd
con=upd.ro(); b=sqlite3.connect(f"file:{upd.BASE}?mode=ro&immutable=1",uri=True)
gm=json.load(open('chapters/plans/ch088_guids.json')); st=json.load(open('work/state_ch088.json'))
gs=set(gm.values())|set(st); issues=[]
for g in gs:
    w=con.execute("select flds,tags from notes where guid=?",(g,)).fetchone(); u=b.execute("select flds,tags from notes where guid=?",(g,)).fetchone()
    W=w[0].split('\x1f'); imgs=re.findall(r'src="([^"]+)"',w[0])
    if len(imgs)!=len(set(imgs)): issues.append((g,'image twice'))
    if not imgs: issues.append((g,'no image'))
    for i,f in enumerate(W[1:10],1):
        ps=[upd.strip(x)[:70] for x in re.split(r'<br>',f) if len(upd.strip(x))>40]
        d=[x for x in set(ps) if ps.count(x)>1]
        if d: issues.append((g,'repeated line in field',i,d[:1]))
    if not u: continue
    U=u[0].split('\x1f')
    if W[0]!=U[0]: issues.append((g,'TEXT changed'))
    if W[1]!=U[1]: issues.append((g,'EXTRA changed', U[1][:60], '->', W[1][-90:]))
    if W[10]!=U[10]: issues.append((g,'ankihub changed'))
    for i in range(2,10):
        if not W[i].startswith(U[i]): issues.append((g,'field not append-only',i))
    rm=set(u[1].split())-set(w[1].split())
    if rm: issues.append((g,'tags removed',rm))
for x in issues: print(x)
print('chapter notes w/o image:', [g for g,f,t in upd.chapter_notes(con,88) if '<img' not in f])
pk='../Cards/packages/'+[f for f in os.listdir('../Cards/packages') if f.startswith('ch088')][0]
names=set(json.loads(zipfile.ZipFile(pk).read('media')).values())
newfiles=set(os.listdir('../Cards/media_updates'))
allimgs=set(i for g in gs for i in re.findall(r'src="([^"]+)"',con.execute("select flds from notes where guid=?",(g,)).fetchone()[0]))
print('new files referenced but not packaged:', sorted((allimgs & newfiles) - names)); print('packaged media', len(names))
print('media_updates files not referenced by any ch88 plan note:', sorted(f for f in newfiles - allimgs if any(s in f for s in ['ch075_','ch039_','P6-23','V6-8','ch015','ch020','plate4','plate43','plate44'])))
