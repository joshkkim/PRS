import sqlite3,shutil,os,sys
def load(p):
    t='/tmp/'+os.path.basename(os.path.dirname(p))+'_c.anki2'; shutil.copy(p,t)
    c=sqlite3.connect(t)
    return {g:(m,f,tg) for g,m,f,tg in c.execute("select guid,mod,flds,tags from notes where tags like '%(035)%'")}
u=load('joshkikm/collection.anki2'); w=load('_ClaudeProject/work/collection.anki2')
print('user',len(u),'work',len(w))
diff=[g for g in set(u)|set(w) if g not in u or g not in w or u[g][1:]!=w[g][1:]]
print('differ',len(diff))
for g in diff[:10]:
    print(g, 'U' if g in u else '-', 'W' if g in w else '-', u.get(g,(0,))[0], w.get(g,(0,))[0])
print('max mod user', max(v[0] for v in u.values()))
