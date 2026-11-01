import sys,re,warnings,json; warnings.filterwarnings("ignore"); sys.path.insert(0,'_ClaudeProject/scripts'); import figrun
f=figrun._fitz(); out={}
specs=[l.split() for l in open('_ClaudeProject/work/capspec.txt') if l.strip()]
docs={}
for key,b,pg,num in specs:
    if b not in docs: docs[b]=f.open(figrun._pdf(b))
    d=docs[b]; txt=None
    for p in (int(pg),int(pg)+1,int(pg)-1):
        blocks=d[p-1].get_text("blocks")
        for bl in blocks:
            t=re.sub(r"\s+"," ",bl[4]).strip()
            if num.startswith("T"): pat=r"TECH FIG\s*"+num[1:]+r"\s*•"
            elif b=="optech3": pat=r"FIG\s*"+num+r"\s*•"
            else: pat=r"(Figure|Fig\.)\s*"+re.escape(num)+r"(?![\d.])"
            if re.match(pat,t): txt=t; break
        if txt: break
    out[key]=txt
json.dump(out,open('_ClaudeProject/work/caps4.json','w'),ensure_ascii=False,indent=0)
for k,v in out.items(): print(k,"::",(v or "NOT FOUND")[:700])
