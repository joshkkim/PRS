import sys,os,time; sys.path.insert(0,'scripts'); sys.path.insert(0,'chapters/plans')
import figrun, importlib, ch075_crops as C
force=set(sys.argv[1:]); t0=time.time()
for n,b,p,bx,wh in C.CROPS:
    f=f"../Cards/media_updates/{n}.png"
    if os.path.exists(f) and n not in force: continue
    if time.time()-t0>150: print("STOPPED"); break
    figrun.crop(b,p,n,bx,dpi=300,white=wh)
else: print("ALLDONE")
