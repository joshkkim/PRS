import sys, importlib.util, os, re, collections
sys.path.insert(0,"scripts")
spec=importlib.util.spec_from_file_location("ch035","chapters/plans/ch035.py"); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
print("NEW",len(m.NEW),"UPD",len(m.UPD))
used=set()
texts=[v for c in m.NEW for v in c.values() if isinstance(v,str)]+[v for d in m.UPD.values() for v in d.get("add",{}).values()]
for k,(f,h,i,t) in m.K.items():
    if any(i in v for v in texts): used.add(k)
print("K",len(m.K),"unused",sorted(set(m.K)-used))
# stem checks for the new cards of this run
for c in m.NEW[56:]:
    t=c["t"]; plain=re.sub(r"\{\{c\d::([^}:]*)(::[^}]*)?\}\}",r"\1",t)
    n=len(set(re.findall(r"\{\{c(\d)::",t)))
    if len(plain)>160 or n>3 or ";" in t: print("STEM",len(plain),n,t[:90])
    if "<img" not in "".join(v for k,v in c.items() if k in "mgjna" and isinstance(v,str)): print("NOIMG",t[:80])
