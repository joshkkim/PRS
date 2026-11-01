import sys, re, json
sys.path.insert(0, "scripts"); import figrun
fitz = figrun._fitz()
ids = [l.split()[0] for l in open(sys.argv[1]) if l.strip() and l.startswith(sys.argv[2])]
idx = {e["id"]: e for e in json.load(open("figures/figure_index.json"))}
d = fitz.open(figrun._pdf("optech"))
for fid in ids:
    e = idx[fid]; pg = e["page"]; num = e["fig"]
    pat = (r"TECH FIG\s*" + num[1:] if num.startswith("T") else r"(?<!TECH )FIG\s*" + num) + r"(?![\d])"
    out = None
    for p in (pg, pg - 1, pg + 1, pg - 2, pg + 2):
        if p < 1 or p > len(d): continue
        for bl in d[p - 1].get_text("blocks"):
            t = re.sub(r"\s+", " ", bl[4]).strip()
            if re.match(pat, t): out = (p, t[:330]); break
        if out: break
    print(f"{fid} p{pg} | " + (f"[cap p{out[0]}] {out[1]}" if out else "NF"))
