"""autocrop.py <book> <figid> [<figid>...]  - crop each figure as the union of the page's image rectangles that belong to its caption, plus vector labels near them"""
import sys, re, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + "/../scripts")
import figrun, figidx
fitz = figrun._fitz()
IDX = {e["id"]: e for e in figidx.index()}
def caps(p):
    out = []
    for b in p.get_text("blocks"):
        t = re.sub(r"\s+", " ", b[4]).strip()
        m = re.match(r"(?:Figure|FIGURE|Fig\.) (\d+(?:\.\d+)+)", t)
        if m: out.append((m.group(1), fitz.Rect(b[:4]))); continue
        m = re.match(r"TECH FIG (\d+)\b", t)
        if m: out.append(("T" + m.group(1), fitz.Rect(b[:4]))); continue
        m = re.match(r"FIG (\d+)\b", t)
        if m: out.append((m.group(1), fitz.Rect(b[:4])))
    return out
def region(book, fid, pad=8):
    e = IDX[fid]; num = fid.split(":")[-1]; d = fitz.open(figrun._pdf(book))
    for pg in (e["page"], e["page"] - 1, e["page"] - 2, e["page"] + 1):
        p = d[pg - 1]; cs = caps(p); mine = [r for n, r in cs if n == num]
        if not mine: continue
        cap = mine[0]
        rects = [r for im in p.get_images(full=True) for r in p.get_image_rects(im[0]) if r.width > 20 and r.height > 20]
        if not rects: rects = []
        others = [r for n, r in cs if n != num]
        def owner(r):
            # nearest caption measured from the image to the caption (below or beside)
            best = None
            for n, c in cs:
                dy = c.y0 - r.y1 if c.y0 >= r.y1 - 4 else (r.y0 - c.y1 if c.y1 <= r.y0 + 4 else 0)
                dx = 0 if (c.x0 < r.x1 and c.x1 > r.x0) else min(abs(c.x0 - r.x1), abs(r.x0 - c.x1))
                below = c.y0 >= r.y1 - 4
                score = (0 if below else 1, abs(dy) + dx * 0.5)
                if best is None or score < best[0]: best = (score, n)
            return best[1]
        mineimgs = [r for r in rects if owner(r) == num] if rects else []
        if not mineimgs and cap.y0 < 160 and pg > 1:
            # Op Tech: a caption at the top of a page belongs to the image(s) at the bottom of the page before
            q = d[pg - 2]; qc = caps(q)
            qr = [r for im in q.get_images(full=True) for r in q.get_image_rects(im[0]) if r.width > 20 and r.height > 20]
            below = [r for r in qr if not any(c.y0 >= r.y1 - 4 for n, c in qc)]
            if below:
                u = fitz.Rect(below[0])
                for r in below[1:]: u |= r
                u = fitz.Rect(u.x0 - pad, max(u.y0 - pad, 44), u.x1 + pad, u.y1 + pad) & q.rect
                return pg - 1, u, cap, []
        if not mineimgs: return pg, None, cap, []
        u = fitz.Rect(mineimgs[0])
        for r in mineimgs[1:]: u |= r
        otherimgs = [r for r in rects if owner(r) != num]
        def dist(a, b):
            dx = max(0, b.x0 - a.x1, a.x0 - b.x1); dy = max(0, b.y0 - a.y1, a.y0 - b.y1); return (dx * dx + dy * dy) ** 0.5
        smallblocks = []
        for blk in p.get_text("dict")["blocks"]:
            if blk.get("type") != 0: continue
            sizes = [sp["size"] for ln in blk["lines"] for sp in ln["spans"] if sp["text"].strip()]
            if not sizes or max(sizes) > 8.2: continue
            txt = " ".join(sp["text"] for ln in blk["lines"] for sp in ln["spans"]).strip()
            smallblocks.append((*blk["bbox"], re.sub(r"\s+", " ", txt)))
        core = fitz.Rect(u)
        for _ in range(3):
            for b in smallblocks:
                t = b[4]; w = fitz.Rect(b[:4])
                if len(t) > 70 or w.y1 < 45 or w.y0 > p.rect.height - 40 or any(w.intersects(c) for n, c in cs) or re.match(r"(Figure|Table)\s", t): continue
                dm = min([dist(w, r) for r in mineimgs] + [dist(w, u) + 0.01])
                do = min([dist(w, r) for r in otherimgs] or [1e9])
                if dm < 70 and dm <= do: u |= w
        u = fitz.Rect(u.x0 - pad, max(u.y0 - pad, 44), u.x1 + pad, u.y1 + pad) & p.rect
        if u.intersects(cap) and cap.y0 > u.y0: u.y1 = min(u.y1, cap.y0 - 1)
        white = [fitz.Rect(r.x0 - 1, r.y0 - 1, r.x1 + 1, r.y1 + 1) for r in otherimgs if r.intersects(u)] + [c for n, c in cs if n != num and c.intersects(u)] + ([cap] if cap.intersects(u) else [])
        return pg, u, cap, white
    return None, None, None, []
if __name__ == "__main__":
    book = sys.argv[1]
    for fid in sys.argv[2:]:
        pg, u, cap, white = region(book, fid)
        if u is None: print("NOIMG", fid, pg); continue
        name = figidx.canonical(fid)[:-4]
        figrun.crop(book, pg, name, [(u.x0, u.y0, u.x1, u.y1)], white=[(w.x0, w.y0, w.x1, w.y1) for w in white])
