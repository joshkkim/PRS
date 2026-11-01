import json,sys,io,contextlib
sys.path.insert(0,'scripts')
import figrun
idx=json.load(open('figures/figure_index.json'))
scope=[("grabb9","75"),("janis3","118"),("janis3","120"),("janis3","122"),("michigan2","33"),("review_prs","30"),
 ("neligan5_2","V2-25.2"),("neligan5_2","V2-25.3"),("neligan5_2","V2-27"),("neligan5_2","V2-28"),("neligan5_2","V2-31"),("neligan5_2","V2-32"),("neligan5_2","V2-33"),("neligan5_2","V2-34"),
 ("optech3","P5-12"),("optech3","P5-13"),("optech3","P5-14"),("optech3","P5-15"),("optech3","P5-16")]
for b,ch in scope:
    pgs=sorted({f['page'] for f in idx if f['book']==b and f['ch']==ch})
    if b=='optech3': pgs=sorted({q for p in pgs for q in (p-1,p)})
    bk={'grabb9':'grabb','janis3':'janis','michigan2':'michigan','review_prs':'review','optech3':'optech'}.get(b,b)
    figrun.boxes(bk,pgs)
