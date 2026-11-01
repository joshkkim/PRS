import sys,os,io,contextlib,time
sys.path.insert(0,'scripts'); import figrun
t0=time.time(); n=0
skip=int(sys.argv[1]) if len(sys.argv)>1 else 0
for i,l in enumerate(open('work/n78manual2.txt')):
    if i<skip or not l.strip(): continue
    ch,fig,pg,bx=l.split()
    name=f"Neligan_V6_ch{ch}_fig{fig}"
    boxes=[tuple(float(v) for v in b.split(',')) for b in bx.split(';')]
    with contextlib.redirect_stdout(io.StringIO()): figrun.crop('neligan5_6',int(pg),name,boxes)
    n+=1
    if time.time()-t0>160: print('stopped at',i+1); break
print('done',n)
