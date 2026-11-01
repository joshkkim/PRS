import sys, re, json
sys.path.insert(0, "scripts"); import figrun, figidx
fitz = figrun._fitz()
ids = [l.split()[0] for l in open(sys.argv[1]) if l.strip()]
idx = {e["id"]: e for e in json.load(open("figures/figure_index.json"))}
docs = {}
for fid in ids:
    e = idx[fid]; b = e["book"]; pg = e["page"]
    if b not in docs: docs[b] = fitz.open(figrun._pdf(b))
    d = docs[b]; num = e["fig"]
    out = []
    for p in (pg, pg + 1, pg - 1):
        if p < 1 or p > len(d): continue
        P = d[p - 1]
        for bl in P.get_text("blocks"):
            t = re.sub(r"\s+", " ", bl[4]).strip()
            if re.match(r"(FIGURE|Figure|Fig\.?|FIG\.?|TECH FIG|Tech Fig)\s*" + re.escape(num) + r"(?![\d.])", t, re.I):
                out.append((p, f"{bl[0]:.0f},{bl[1]:.0f},{bl[2]:.0f},{bl[3]:.0f}", t[:700]))
        if out: break
    P = d[pg - 1]
    rects = [r for im in P.get_images(full=True) for r in P.get_image_rects(im[0]) if r.width > 25 and r.height > 25]
    rs = " ".join(f"{r.x0:.0f},{r.y0:.0f},{r.x1:.0f},{r.y1:.0f}" for r in sorted(rects, key=lambda r: (round(r.y0), r.x0)))
    print(f"### {fid} p{pg} [{P.rect.width:.0f}x{P.rect.height:.0f}] imgs: {rs[:300]}")
    for p, bb, t in out: print(f"   cap p{p} @{bb}: {t}")
    if not out: print("   cap: (not found)")
