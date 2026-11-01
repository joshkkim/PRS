#!/usr/bin/env python3
"""figrun.py - tools for a FIGURE RERUN of one chapter (Card Instructions section U.9).

  figrun.py todo <ch>                     the chapter's notes: kind, image count, table count, stem; then the open figures and tables of its scope
  figrun.py boxes <book> <page,page,...>  image rectangles and caption lines on PDF pages, in points (needs pymupdf)
  figrun.py crop <book> <page> <name> x0,y0,x1,y1 [x0,y0,x1,y1 ...] [dpi=300] [white=x0,y0,x1,y1;...]
                                          crop one or more boxes of a page (stacked top to bottom) into Cards/media_updates/<name>.png
  figrun.py pages <out.jpg> <book>:<page> [<book>:<page> ...]   pages at 64 dpi with a 50-point grid, to read crop boxes from
  figrun.py sheet <out.jpg> <name> [<name> ...]                contact sheet of files in Cards/media_updates
Sheets and page views are written to _ClaudeProject/work/. Stage them from the device and look at every figure before it goes on a card.

In a plan file (chapters/plans/chNNN.py), after NEW and UPD:

  import figrun
  K = {"G1": ("g", '<caption><br><img src="..." style="width: 450px;">', "GrabbSmith9_ch017_fig17.1.png", []), ...}
        # key -> (field letter m g j n a, html, identity: the file name or "Table 17.1.", tags the figure brings)
  ASSIGN = {"<guid>": ["G1", "T1", ...], ...}     # most relevant first; every chapter note must be listed
  figrun.apply(17, NEW, UPD, K, ASSIGN)

apply() appends each figure or table to its column unless the note already carries it. "Already" is judged against the note
as it was BEFORE this chapter's plan (work/state_chNNN.json), so a rebuild gives the same result as the first build.
It never touches Text or Extra.
"""
import sys, os, re, json, io
HERE = os.path.dirname(os.path.abspath(__file__)); CP = os.path.dirname(HERE); ROOT = os.path.dirname(CP)
sys.path.insert(0, HERE)
MEDIA = f"{ROOT}/Cards/media_updates"; WORKD = f"{CP}/work"; TEXTS = os.path.expanduser("~/mnt/Texts")

def _pdf(book):
    import texts
    reg = json.load(open(f"{HERE}/books.json")); s = texts.slug(book)
    if s == "neligan": sys.exit("name the Neligan volume: neligan5_1 ... neligan5_6")
    return f"{TEXTS}/{reg[s]['pdf']}"

def _fitz():
    import warnings; warnings.filterwarnings("ignore")
    try:
        import pymupdf as fitz
    except ImportError:
        try: import fitz
        except ImportError: sys.exit("pymupdf missing: pip install --break-system-packages -q pymupdf")
    return fitz

def boxes(book, pages):
    fitz = _fitz(); d = fitz.open(_pdf(book))
    for pg in pages:
        p = d[pg - 1]; print(f"## {book} p{pg} size {p.rect.width:.0f}x{p.rect.height:.0f}")
        rects = [r for im in p.get_images(full=True) for r in p.get_image_rects(im[0]) if r.width > 25 and r.height > 25]
        for r in sorted(rects, key=lambda r: (round(r.y0), r.x0)): print(f"  img {r.x0:.0f},{r.y0:.0f},{r.x1:.0f},{r.y1:.0f}")
        if not rects: print("  (no raster image on this page: a vector figure, or the figure is on a neighbouring page, or the PDF has only the caption)")
        for b in p.get_text("blocks"):
            t = re.sub(r"\s+", " ", b[4]).strip()
            if re.match(r"(FIGURE|Figure|Fig\.|FIG|TABLE|Table|TECH FIG|Plate)\s*\d", t): print(f"  txt {b[0]:.0f},{b[1]:.0f},{b[2]:.0f},{b[3]:.0f}: {t[:600]}")

def crop(book, page, name, bxs, dpi=300, white=(), maxw=1800):
    from PIL import Image, ImageDraw
    fitz = _fitz(); p = fitz.open(_pdf(book))[page - 1]; f = dpi / 72; ims = []
    for b in bxs:
        r = fitz.Rect(*b); im = Image.open(io.BytesIO(p.get_pixmap(clip=r, dpi=dpi, alpha=False).tobytes("png"))).convert("RGB"); dr = ImageDraw.Draw(im)
        for w in white: dr.rectangle([(w[0] - r.x0) * f, (w[1] - r.y0) * f, (w[2] - r.x0) * f, (w[3] - r.y0) * f], fill="white")
        ims.append(im)
    if len(ims) == 1: im = ims[0]
    else:
        W = max(i.width for i in ims); im = Image.new("RGB", (W, sum(i.height for i in ims) + 10 * (len(ims) - 1)), "white"); y = 0
        for i in ims: im.paste(i, ((W - i.width) // 2, y)); y += i.height + 10
    if im.width > maxw: im = im.resize((maxw, int(im.height * maxw / im.width)), Image.LANCZOS)
    os.makedirs(MEDIA, exist_ok=True); out = f"{MEDIA}/{name}.png"; im.save(out, optimize=True)
    print("saved", name, im.size, os.path.getsize(out) // 1024, "KB")

def pages(out, specs, dpi=64, cols=3):
    from PIL import Image, ImageDraw
    fitz = _fitz(); ims = []
    for book, pg in specs:
        p = fitz.open(_pdf(book))[pg - 1]; f = dpi / 72
        im = Image.open(io.BytesIO(p.get_pixmap(dpi=dpi, alpha=False).tobytes("png"))).convert("RGB"); dr = ImageDraw.Draw(im)
        for x in range(0, int(p.rect.width), 50):
            dr.line([(x * f, 0), (x * f, im.height)], fill=(255, 0, 0) if x % 100 == 0 else (255, 180, 180)); dr.text((x * f + 1, 1), str(x), fill=(255, 0, 0))
        for y in range(0, int(p.rect.height), 50):
            dr.line([(0, y * f), (im.width, y * f)], fill=(0, 0, 255) if y % 100 == 0 else (180, 180, 255)); dr.text((1, y * f + 1), str(y), fill=(0, 0, 255))
        dr.text((im.width - 150, im.height - 14), f"{book} p{pg}", fill="black"); ims.append(im)
    W = max(i.width for i in ims); H = max(i.height for i in ims); rows = (len(ims) + cols - 1) // cols
    sh = Image.new("RGB", (cols * W, rows * H), "white")
    for k, im in enumerate(ims): sh.paste(im, ((k % cols) * W, (k // cols) * H))
    os.makedirs(WORKD, exist_ok=True); sh.save(f"{WORKD}/{out}", quality=75); print("pages", f"{WORKD}/{out}", sh.size, "(grid labels are PDF points)")

def sheet(out, names, cols=4, tw=440, th=420):
    from PIL import Image, ImageDraw
    ims = []
    for n in names:
        im = Image.open(f"{MEDIA}/{n}.png").convert("RGB"); im.thumbnail((tw, th)); ims.append((n, im))
    rows = (len(ims) + cols - 1) // cols; sh = Image.new("RGB", (cols * (tw + 10), rows * (th + 24)), "white"); d = ImageDraw.Draw(sh)
    for k, (n, im) in enumerate(ims):
        x = (k % cols) * (tw + 10) + 5; y = (k // cols) * (th + 24) + 4; sh.paste(im, (x, y + 14)); d.text((x, y), n[-62:], fill="black")
        d.rectangle([x - 1, y + 13, x + im.width, y + 14 + im.height], outline=(200, 0, 0))     # the red frame is the crop edge: text touching it is cut off
    sh.save(f"{WORKD}/{out}", quality=80); print("sheet", f"{WORKD}/{out}", sh.size)

def todo(ch):
    import upd, figmanifest
    con = upd.ro(); rows = upd.chapter_notes(con, ch)
    bare = sum("<img" not in f for g, f, t in rows)
    print(f"# ch {ch}: {len(rows)} notes, {bare} without an image")
    for g, f, t in rows:
        F = f.split("\x1f"); print(f"{g}\t{'A' if upd.is_ai(f) else 'H'}\ti{len(re.findall('<img', f))}\tt{len(re.findall('<table', f))}\t{upd.strip(F[0])[:150]}")
    figmanifest.chapter_detail(ch)

def apply(ch, NEW, UPD, K, ASSIGN, strict=True):
    """Append the figures and tables of ASSIGN to the plan's NEW cards and to UPD. Returns the number of notes that gained something."""
    import upd
    gf = f"{upd.PLANS}/ch{ch:03d}_guids.json"; gm = json.load(open(gf)) if os.path.exists(gf) else {}
    newby = {gm[upd.norm(c["t"])]: c for c in NEW if upd.norm(c["t"]) in gm}
    sf = f"{WORKD}/state_ch{ch:03d}.json"; st = json.load(open(sf)) if os.path.exists(sf) else {}
    con = upd.ro(); chn = {g: f for g, f, t in upd.chapter_notes(con, ch)}
    extra = {g: r[0] for g in ASSIGN if g not in chn and g not in newby for r in [con.execute("select flds from notes where guid=?", (g,)).fetchone()] if r}
    con.close()
    unknown = [g for g in ASSIGN if g not in chn and g not in st and g not in extra and g not in newby]
    assert not unknown, ("ASSIGN guid not in the collection", unknown)
    badkey = sorted({k for ks in ASSIGN.values() for k in ks if k not in K}); assert not badkey, ("ASSIGN uses keys missing from K", badkey)
    if strict:
        missing = [g for g in chn if g not in ASSIGN and g not in newby]; assert not missing, (f"{len(missing)} chapter notes have no figure assignment", missing)
    n = 0
    for g, keys in ASSIGN.items():
        isnew = g in newby
        if isnew: have = "\x1f".join(str(v) for k, v in newby[g].items() if k in "txmgjna")
        else: have = (st[g][0] if g in st else chn.get(g, extra.get(g, ""))) + "\x1f" + "\x1f".join(UPD.get(g, {}).get("add", {}).values())
        add = {}; tags = []
        for k in keys:
            col, htm, ident, tg = K[k]
            if ident in have: continue
            add.setdefault(col, []).append(htm); have += htm; tags += tg
        if not add and not tags: continue
        n += 1
        if isnew:
            c = newby[g]
            for col, parts in add.items(): c[col] = (c[col] + "<br>" if c.get(col) else "") + "<br>".join(parts)
            c["tags"] = list(dict.fromkeys(c.get("tags", []) + tags))
        else:
            d = UPD.setdefault(g, {}); a = d.setdefault("add", {})
            for col, parts in add.items(): a[col] = (a[col] + "<br>" if a.get(col) else "") + "<br>".join(parts)
            if tags: d["tags_add"] = list(dict.fromkeys(d.get("tags_add", []) + tags))
    return n

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    def box(s): return tuple(float(v) for v in s.split(","))
    if a[0] == "todo": todo(int(a[1]))
    elif a[0] == "boxes": boxes(a[1], [int(x) for x in a[2].split(",")])
    elif a[0] == "crop":
        kw = dict(x.split("=", 1) for x in a[4:] if "=" in x); bx = [box(x) for x in a[4:] if "=" not in x]
        crop(a[1], int(a[2]), a[3], bx, dpi=int(kw.get("dpi", 300)), white=[box(w) for w in kw.get("white", "").split(";") if w])
    elif a[0] == "pages": pages(a[1], [(s.rsplit(":", 1)[0], int(s.rsplit(":", 1)[1])) for s in a[2:]])
    elif a[0] == "sheet": sheet(a[1], a[2:])
    else: sys.exit(__doc__)
