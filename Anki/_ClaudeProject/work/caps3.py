import sys,re,warnings; warnings.filterwarnings("ignore"); sys.path.insert(0,'scripts'); import figrun
fitz=figrun._fitz(); d=fitz.open(figrun._pdf(sys.argv[1]))
for pg in sys.argv[2:]:
    bl=sorted(d[int(pg)-1].get_text("blocks"), key=lambda b:(b[1],b[0]))
    print(f"[p{pg}]", " || ".join(re.sub(r"\s+"," ",b[4]).strip()[:260] for b in bl[:4])); print()
