import sys,re,warnings; warnings.filterwarnings("ignore"); sys.path.insert(0,'scripts'); import figrun
fitz=figrun._fitz()
for spec in sys.argv[1:]:
    b,pg,key=spec.split(':',2)
    d=fitz.open(figrun._pdf(b)); 
    txt=""
    for p in (int(pg),int(pg)+1):
        for bl in d[p-1].get_text("blocks"):
            t=re.sub(r"\s+"," ",bl[4]).strip()
            if txt and not re.match(r"(FIGURE|Figure|FIG|TECH FIG)",t) and len(txt)<2500 and p==int(pg) and bl is not None: pass
            if re.match(r"(Figure|FIGURE|FIG|TECH FIG)\s*"+re.escape(key)+r"\b",t): txt=t
    print(f"[{b} {key}] {txt}\n")
