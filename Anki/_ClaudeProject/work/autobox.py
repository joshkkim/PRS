"""autobox.py <id> [<id>...] : propose crop boxes from image rects + small-font labels + drawings near them.
prints: id book page box"""
import sys, re, json, collections
sys.path.insert(0, "scripts"); import figrun
fitz = figrun._fitz()
idx = {e["id"]: e for e in json.load(open("figures/figure_index.json"))}
CAPRE = r"^(FIGURE|Figure|Fig\.?|FIG\.?|TECH FIG)\s*"
docs = {}
def capblocks(P):
    out = []
    for b in P.get_text("blocks"):
        t = re.sub(r"\s+", " ", b[4]).strip()
        m = re.match(CAPRE + r"([\dT][\d.\-]*)", t)
        if m: out.append((fitz.Rect(b[:4]), t))
    return out
def find(fid):
    e = idx[fid]; b = e["book"]; num = e["fig"]
    if b not in docs: docs[b] = fitz.open(figrun._pdf(b))
    d = docs[b]
    if b.startswith("optech"):
        pat = (r"^TECH FIG\s*" + num[1:] if num.startswith("T") else r"^(?<!TECH )FIG\s*" + num) + r"(?!\d)"
    else:
        pat = CAPRE + re.escape(num).replace(r"\.", r"[.\-]") + r"(?![\d])"
    for p in (e["page"], e["page"] - 1, e["page"] + 1, e["page"] - 2, e["page"] + 2):
        if p < 1 or p > len(d): continue
        P = d[p - 1]
        for r, t in capblocks(P):
            if re.match(pat, t) and not t.startswith("TECH") or (num.startswith("T") and re.match(pat, t)):
                if re.match(pat, t): return b, p, P, r
    return b, e["page"], d[e["page"] - 1], None
def run(fid):
    b, p, P, cap = find(fid)
    W, H = P.rect.width, P.rect.height
    imgs = [r for im in P.get_images(full=True) for r in P.get_image_rects(im[0]) if r.width > 20 and r.height > 20 and r.width < W*0.98]
    caps = [r for r, t in capblocks(P)]
    # assign each image to nearest caption
    def dist(ir, cr):
        if cr.y0 >= ir.y1 - 5 and ir.x0 < cr.x1 + 40 and ir.x1 > cr.x0 - 40: return cr.y0 - ir.y1      # caption below
        if (cr.x0 >= ir.x1 - 5 or cr.x1 <= ir.x0 + 5) and cr.y0 < ir.y1 + 20 and cr.y1 > ir.y0 - 60: return 30 + min(abs(cr.x0 - ir.x1), abs(ir.x0 - cr.x1))  # beside
        if cr.y1 <= ir.y0 + 5 and ir.x0 < cr.x1 + 40 and ir.x1 > cr.x0 - 40: return 60 + ir.y0 - cr.y1     # caption above (optech)
        return 1e9
    mine = []
    if cap is not None:
        for ir in imgs:
            ds = [(dist(ir, c), i) for i, c in enumerate(caps)]
            dm = min(ds)[0] if ds else 1e9
            if dm < 1e8 and abs(dist(ir, cap) - dm) < 1e-6: mine.append(ir)
    spans = []
    sizes = collections.Counter()
    for bl in P.get_text("dict")["blocks"]:
        for ln in bl.get("lines", []):
            for s in ln["spans"]:
                if s["text"].strip():
                    spans.append((fitz.Rect(s["bbox"]), s["size"], s["text"])); sizes[round(s["size"], 1)] += len(s["text"])
    body = sizes.most_common(1)[0][0] if sizes else 9
    drw = [dr["rect"] for dr in P.get_drawings() if dr["rect"].width < W * 0.9 and dr["rect"].height < H * 0.9]
    if not mine:
        # vector figure: drawings above caption
        if cap is None: return print(f"{fid} {b} {p} NOCAP"); 
        mine = [r for r in drw if r.y1 <= cap.y0 + 2 and r.y0 > cap.y0 - 450 and r.width * r.height > 4]
        if not mine: return print(f"{fid} {b} {p} NOIMG cap={cap}")
    R = fitz.Rect(mine[0])
    for r in mine[1:]: R |= r
    for it in range(4):
        G = fitz.Rect(R.x0 - 14, R.y0 - 14, R.x1 + 14, R.y1 + 14)
        for r, sz, t in spans:
            if sz < body * 0.93 and r.intersects(G) and (cap is None or not r.intersects(cap)): R |= r
        for r in drw:
            if r.intersects(G) and (cap is None or not r.intersects(cap)) and r.width * r.height < 40000: R |= r
    R = fitz.Rect(max(0, R.x0 - 4), max(0, R.y0 - 4), min(W, R.x1 + 4), min(H, R.y1 + 4))
    if cap is not None and R.y1 > cap.y0 and R.y0 < cap.y0 and not (cap.x0 > R.x1 - 5): R.y1 = cap.y0 - 1
    print(f"{fid} {b} {p} {R.x0:.0f},{R.y0:.0f},{R.x1:.0f},{R.y1:.0f} body={body} n={len(mine)}")
for fid in sys.argv[1:]: run(fid)
