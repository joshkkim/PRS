import sys,re,warnings; warnings.filterwarnings("ignore"); sys.path.insert(0,'scripts'); import figrun
fitz=figrun._fitz(); d=fitz.open(figrun._pdf(sys.argv[1]))
for pg in sys.argv[2:]:
    p=d[int(pg)-1]
    for bl in p.get_text("blocks"):
        t=re.sub(r"\s+"," ",bl[4]).strip()
        if re.match(r"(TECH FIG|FIG)\s*\d",t): print(f"[p{pg}] {t}\n")
