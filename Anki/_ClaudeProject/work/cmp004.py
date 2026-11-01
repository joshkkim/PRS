import sqlite3,sys
def load(p):
    c=sqlite3.connect(f"file:{p}?mode=ro",uri=True)
    return {g:(f,t,m) for g,f,t,m in c.execute("select guid,flds,tags,mod from notes where tags like '%(004)%'")}
u=load("joshkikm/collection.anki2"); w=load("_ClaudeProject/work/collection.anki2")
print("user",len(u),"work",len(w))
only_w=[g for g in w if g not in u]; only_u=[g for g in u if g not in w]
diff=[g for g in u if g in w and u[g][:2]!=w[g][:2]]
newer=[g for g in diff if u[g][2]>w[g][2]]
print("only work",len(only_w),"only user",len(only_u),"differ",len(diff),"user newer",len(newer))
for g in newer[:10]: print(" ",g)
