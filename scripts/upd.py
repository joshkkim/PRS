#!/usr/bin/env python3
"""upd.py - resumable chapter UPDATE pipeline (Card Instructions v11, section U).

  upd.py seed                      create the working collection from joshkikm/collection.anki2 (+ch010 supplement)
  upd.py existing <ch>             list the notes already tagged to Grabb chapter <ch>
  upd.py suggest <ch> [--janis N[,N]] [--michigan N[,N]]   candidate source sentences for notes with empty fields
  upd.py figs <book> <page>        list embedded images + captions on a PDF page
  upd.py fig  <book> <page> <imgnums> <name>   extract image(s) (comma list = stacked) to Cards/media_updates/<name>.png
  upd.py crop <book> <page> x0 y0 x1 y1 <name> [dpi]       crop a region (points) instead
  upd.py sheet <name> [<name>...]  contact sheet of extracted figures -> work/sheet.png (stage + look at it)
  upd.py build <ch>                gate -> TSV -> apply to working copy -> apkg -> test import -> log -> manifest
  upd.py manifest                  regenerate CHAPTER_MANIFEST.md

Plan file: _ClaudeProject/chapters/plans/chNNN.py  (see Card Instructions section U.3)
Figure mandate (v13, sections 7.0 and 7.5): a plan that defines FIGSCOPE is held to it - every NEW card carries an image,
and every indexed figure of the scoped chapters is on a note or listed in FIGSKIP with a reason (scripts/figidx.py).
Plans written before v13 have no FIGSCOPE and rebuild exactly as before.
Table mandate and web attribution (v14, sections 6.1 and 6A): a plan that defines TBLSCOPE is held to them - every indexed
table of the scoped chapters is on a note or listed in TBLSKIP with a reason (scripts/tblidx.py), every recreated table sits
under its caption line, and every new web figure has its superscript source line directly beneath it.
Plans written before v14 have no TBLSCOPE and rebuild exactly as before.
The user's copy joshkikm/collection.anki2 is never written. All writes go to a scratch working copy,
checkpointed to _ClaudeProject/work/collection.anki2 after every build.
"""
import sys, os, re, html, json, sqlite3, base64, secrets, difflib, shutil, subprocess, importlib.util, datetime, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.expanduser("~/mnt/Anki"); CP = f"{ROOT}/_ClaudeProject"; TEXTS = os.path.expanduser("~/mnt/Texts")
BASE = f"{ROOT}/joshkikm/collection.anki2"
CKPT = f"{CP}/work/collection.anki2"
SCR = os.environ.get("UPD_SCRATCH") or os.path.expanduser("~/scratch_upd"); WORK = f"{SCR}/collection.anki2"; WMEDIA = f"{SCR}/collection.media"
MEDIA = f"{ROOT}/Cards/media_updates"; PKG = f"{ROOT}/Cards/packages"; PLANS = f"{CP}/chapters/plans"; UPDDIR = f"{CP}/updates"
MID = 1743885539698; DID = 1730238700099
FIDX = dict(t=0, x=1, l=2, q=3, m=4, g=5, j=6, n=7, a=8)
QUEUE = [1,2,5,6,7,8,11,12,19,21,22,26,35,63,66,67,68,71,75,105,108,110,112, 3,4,9,17,49,62,72,78,80,86,87,92,109, 88]
STOP = set("the a an of in to and or is are was were be been with for on by as at from that this these those it its can may which than into over under most more less not has have had after before during when while within without between also such other their there than then per each all any both very".split())

def strip(s): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()
def render(t): return strip(re.sub(r"\{\{c\d+::(.*?)(::.*?)?\}\}", r"\1", t))
def norm(s): return re.sub(r"[^a-z0-9 ]", "", render(s).lower())
def books(): return json.load(open(f"{CP}/scripts/books.json"))
def toc(name): return json.load(open(f"{CP}/{name}"))

def ensure_work():
    os.makedirs(SCR, exist_ok=True); os.makedirs(WMEDIA, exist_ok=True)
    os.makedirs(MEDIA, exist_ok=True); os.makedirs(PKG, exist_ok=True)   # Cards/ may have been cleared after an import
    if not os.path.exists(WORK):
        src = CKPT if os.path.exists(CKPT) else None
        if not src: sys.exit("no working collection: run `upd.py seed`")
        shutil.copy(src, WORK)
    for f in os.listdir(MEDIA):
        if not os.path.lexists(f"{WMEDIA}/{f}"): os.symlink(f"{MEDIA}/{f}", f"{WMEDIA}/{f}")   # symlink, not copy: the device scratch disk is small (2026-10-25)
    return WORK

def ro(path=None):
    return sqlite3.connect(f"file:{path or ensure_work()}?mode=ro", uri=True)

def checkpoint():
    for ext in ("-wal", "-shm"):
        if os.path.exists(WORK + ext) and os.path.getsize(WORK + ext) > 0:
            c = sqlite3.connect(WORK); c.execute("pragma wal_checkpoint(truncate)"); c.close()
    shutil.copy(WORK, CKPT + ".tmp"); os.replace(CKPT + ".tmp", CKPT)

def cmd_seed():
    from anki.collection import Collection, ImportAnkiPackageRequest, ImportAnkiPackageOptions
    shutil.rmtree(SCR, ignore_errors=True); os.makedirs(WMEDIA)
    shutil.copy(BASE, WORK)
    col = Collection(WORK)
    p = f"{ROOT}/Cards/Grabb_ch010_Tissue_Expansion_supplement.apkg"
    if os.path.exists(p):
        r = col.import_anki_package(ImportAnkiPackageRequest(package_path=p, options=ImportAnkiPackageOptions(merge_notetypes=False, with_scheduling=False)))
        print("seeded ch010 supplement:", len(r.log.new), "new")
    col.close(); checkpoint(); print("working collection ready:", CKPT)

def is_ai(flds): return bool(re.search(r"\[(Grabb|Janis|Michigan|Review of PRS|PRS Essentials|Neligan|Green|Op Tech|Flaps|ASPS|Hoppe)[^\]]*\]", flds))

def chapter_notes(con, ch):
    rx = re.compile(rf"Grabbs\.Smith::Part\.[IVX]+::\({ch:03d}\)_")
    return [r for r in con.execute("select guid, flds, tags from notes where mid=? and tags like ? order by id", (MID, f"%({ch:03d})%")) if any(rx.search(x) for x in r[2].split())]

def grabb_tag(con, ch):
    import collections
    cnt = collections.Counter()
    for _, _, t in chapter_notes(con, ch):
        for x in t.split():
            if re.search(rf"Grabbs\.Smith::Part\.[IVX]+::\({ch:03d}\)_", x): cnt[x] += 1
    if cnt: return cnt.most_common(1)[0][0]
    e = toc("grabb_toc.json")[str(ch)]
    import tagnames as _TN
    return _TN.rename(f"!!PSU::Resources::Grabbs.Smith::Part.{e['part']}::({ch:03d})_" + title_us(e["title"]))

def title_us(t):
    t = re.sub(r"[:,;()—–]", " ", t); t = re.sub(r"[^A-Za-z0-9\- ]", "", t)
    return "_".join(w for w in t.split())

def tag(book, ch, con=None):
    """Cross-reference tag for a book chapter: reuse the collection's spelling when it exists."""
    con = con or ro()
    ns = dict(janis="Janis", michigan="Michigan.Manuel", review="Review.of.PRS", prs="PRS.Essentials", greens="Greens")[book]
    num = f"({int(ch):03d})_"
    import collections
    cnt = collections.Counter()
    for (t,) in con.execute("select tags from notes where mid=? and tags like ?", (MID, f"%Resources::{ns}::%")):
        for x in t.split():
            if f"Resources::{ns}::" in x and num in x: cnt[x] += 1
    if cnt: return cnt.most_common(1)[0][0]
    tf = dict(janis="janis_toc.json", michigan="michigan_manual_toc.json", review="review_of_prs_toc.json", prs="prs_essentials_toc.json", greens="greens_toc.json")[book]
    e = toc(tf)[str(int(ch))]
    part = f"Part.{e['part']}::" if e.get("part") and book in ("janis", "greens") else ""
    import tagnames as _TN
    return _TN.rename(f"!!PSU::Resources::{ns}::{part}{num}" + title_us(e["title"]))

def cmd_existing(ch):
    con = ro(); rows = chapter_notes(con, ch)
    print(f"# ch {ch}: {len(rows)} notes | tag {grabb_tag(con, ch)}")
    for g, f, t in rows:
        F = f.split("\x1f")
        fl = "".join(k.upper() if F[FIDX[k]].strip() else "-" for k in "mgjna")
        ni = len(re.findall("<img", f)); kind = "A" if is_ai(f) else "H"
        ex = strip(re.sub(r"https?://\S+", "", F[1]))
        other = [x.split("::")[-1] for x in t.split() if "Grabbs.Smith" not in x and ("Needs" in x or "Board" in x)]
        print(f"{g}\t{kind}\t{fl}\ti{ni}\t{strip(F[0])}" + (f"\n\t\t\t\tX: {ex[:260]}" if ex else "") + (f"\n\t\t\t\tT: {' '.join(other)}" if other else ""))

def chapter_text(book, ch):
    out = subprocess.run([sys.executable, f"{CP}/scripts/texts.py", "chapter", book, str(ch), "--body"], capture_output=True, text=True).stdout
    return out

def sentences(txt):
    txt = re.sub(r"<<p\.\d+>>", " ", txt)
    txt = re.sub(r"(\w)-\n\s*(\w)", r"\1\2", txt)
    txt = re.sub(r"\s+", " ", txt)
    txt = re.sub(r"(?<=[a-z\)])(\d{1,3}(,\d{1,3})*)(?=[ \.,;])", "", txt)  # footnote numbers glued to words
    s = re.split(r"(?<=[.!?])\s+(?=[A-Z■•])", txt)
    return [x.strip(" ■•▶") for x in s if 30 < len(x) < 420]

def toks(s): return [w for w in re.findall(r"[a-z0-9%]+", s.lower()) if w not in STOP and (len(w) > 2 or w.isdigit())]

def cmd_suggest(ch, janis="", michigan=""):
    con = ro(); rows = chapter_notes(con, ch)
    src = {"g": sentences(chapter_text("grabb", ch))}
    if janis: src["j"] = [s for n in janis.split(",") for s in sentences(chapter_text("janis", n))]
    if michigan: src["m"] = [s for n in michigan.split(",") for s in sentences(chapter_text("michigan", n))]
    st = {k: [(s, set(toks(s))) for s in v] for k, v in src.items()}
    out = {}
    for g, f, t in rows:
        F = f.split("\x1f"); stem = F[0]
        ans = set(w for a in re.findall(r"\{\{c\d+::(.*?)(?:::.*?)?\}\}", stem) for w in toks(strip(a)))
        allw = set(toks(render(stem)))
        if not allw: continue
        tot = sum(2 if w in ans else 1 for w in allw)
        rec = {}
        for k, lst in st.items():
            if F[FIDX[k]].strip(): continue
            sc = []
            for s, ts in lst:
                m = allw & ts
                if ans and not (ans & ts): continue
                v = sum(2 if w in ans else 1 for w in m) / tot
                if v >= 0.5: sc.append((round(v, 2), s))
            sc.sort(reverse=True)
            if sc: rec[k] = sc[:2]
        if rec:
            out[g] = rec
            print(f"\n{g} | {strip(stem)}")
            for k, lst in rec.items():
                for i, (v, s) in enumerate(lst): print(f"   {k}{i} {v}: {s}")
    json.dump(out, open(f"{CP}/work/suggest_ch{ch:03d}.json", "w"))
    print(f"\n{len(out)} notes with candidates (of {len(rows)})")

def pdf_of(book):
    b = books()
    key = {"grabb": "grabb9", "janis": "janis3", "michigan": "michigan2", "greens": "greens8", "review": "review_prs", "prs": "prs_essentials", "netter": "netter7", "optech": "optech3", "flaps": "flaps2"}.get(book, book)
    return f"{TEXTS}/{b[key]['pdf']}"

def cmd_figs(book, page):
    p = pdf_of(book)
    print(subprocess.run(["pdfimages", "-list", "-f", str(page), "-l", str(page), p], capture_output=True, text=True).stdout)
    bb = subprocess.run(["pdftotext", "-f", str(page), "-l", str(page), "-bbox-layout", p, "-"], capture_output=True, text=True).stdout
    for m in re.finditer(r'<line xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</line>', bb, re.S):
        words = " ".join(re.findall(r">([^<]+)</word>", m.group(5)))
        if re.match(r"(FIGURE|Figure|Fig\.|TABLE|Table)\s*\d", words): print(f"caption y={float(m.group(2)):.0f} x={float(m.group(1)):.0f}-{float(m.group(3)):.0f}: {html.unescape(words)[:110]}")
    print(subprocess.run(["pdfinfo", "-f", str(page), "-l", str(page), p], capture_output=True, text=True).stdout.split("Page ")[1][:60] if True else "")

def _preview(path):
    from PIL import Image
    os.makedirs(f"{CP}/work/preview", exist_ok=True)
    im = Image.open(path); im.thumbnail((520, 520)); im.convert("RGB").save(f"{CP}/work/preview/{os.path.basename(path)[:-4]}.jpg", quality=70)

def cmd_fig(book, page, nums, name):
    from PIL import Image
    p = pdf_of(book); tmp = f"{SCR}/figtmp"; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    subprocess.run(["pdfimages", "-png", "-f", str(page), "-l", str(page), p, f"{tmp}/i"], check=True)
    files = sorted(glob.glob(f"{tmp}/i-*.png"))
    ims = [Image.open(files[int(n)]).convert("RGB") for n in nums.split(",")]
    if len(ims) == 1: im = ims[0]
    else:
        w = max(i.width for i in ims); ims = [i if i.width == w else i.resize((w, int(i.height * w / i.width))) for i in ims]
        im = Image.new("RGB", (w, sum(i.height for i in ims) + 12 * (len(ims) - 1)), "white"); y = 0
        for i in ims: im.paste(i, (0, y)); y += i.height + 12
    if im.width > 2400: im = im.resize((2400, int(im.height * 2400 / im.width)))
    out = f"{MEDIA}/{name}.png"; im.save(out, optimize=True); _preview(out); print("saved", out, im.size, os.path.getsize(out))

def cmd_crop(book, page, x0, y0, x1, y1, name, dpi=600):
    p = pdf_of(book); dpi = int(dpi); f = dpi / 72
    subprocess.run(["pdftoppm", "-png", "-r", str(dpi), "-f", str(page), "-l", str(page), "-x", str(int(float(x0) * f)), "-y", str(int(float(y0) * f)),
                    "-W", str(int((float(x1) - float(x0)) * f)), "-H", str(int((float(y1) - float(y0)) * f)), "-singlefile", p, f"{MEDIA}/{name}"], check=True, stderr=subprocess.DEVNULL)
    _preview(f"{MEDIA}/{name}.png"); print("saved", f"{MEDIA}/{name}.png")

def cmd_sheet(names):
    from PIL import Image, ImageDraw
    ims = []
    for n in names:
        im = Image.open(f"{MEDIA}/{n}.png").convert("RGB"); im.thumbnail((380, 300)); ims.append((n, im))
    cols = 3; rows = (len(ims) + cols - 1) // cols
    sh = Image.new("RGB", (cols * 390, rows * 325), "white"); d = ImageDraw.Draw(sh)
    for k, (n, im) in enumerate(ims):
        x = (k % cols) * 390 + 5; y = (k // cols) * 325 + 5
        sh.paste(im, (x, y + 16)); d.text((x, y), n[-48:], fill="black")
    sh.save(f"{CP}/work/sheet.png"); print("sheet", sh.size)

# ------------------------------------------------------------------ gate
def gate_text(t, where, fails):
    r = render(t); F = lambda m: fails.append(f"{where} {m}: {r}")
    if len(r) > 160: F(f"B1 stem {len(r)}>160")
    idx = set(re.findall(r"\{\{c(\d+)::", t))
    if not idx: F("no cloze")
    if len(idx) > 3: F("B2 >3 indices")
    for ans, hint in re.findall(r"\{\{c\d+::(.*?)(?:::(.*?))?\}\}", t):
        if len(strip(ans).split()) > 8: F("B3 answer >8 words")
        if hint and "/" not in hint: F("B3 hint not a/b")
        if re.search(r"\([A-Z]{2,}\)", ans): F("A4 (ABBR) in cloze")
    nh = strip(re.sub(r"\{\{c\d+::(.*?)(::.*?)?\}\}", r"\1", t))
    if ";" in nh: F("A4 semicolon")
    if re.search(r"\([^)]{4,}\)", nh): F("A4 parenthetical")
    if re.search(r"[–—]|e\.g\.|i\.e\.|[<>≥≤~×&]", nh): F("A4/E1 symbol")
    if re.search(r"\b(Grabb|Janis|Michigan|Neligan|in-service|studies show|is described as|is considered)\b", r, re.I): F("A1/A3 attribution or hedge")
    if re.search(r"\d(mm|cm|mL|cc|weeks|days|months|hours|years)\b", r): F("E1 number-unit spacing")
    if not re.search(r"[.?]$", r): F("stem not a sentence")
    if "<img" in t: F("D2 image in Text")

def gate_extra(x, where, fails):
    for line in [l for l in x.split("<br>") if l and "<img" not in l and "<table" not in l and not l.startswith("Figure") and not l.startswith("<b>Table")]:
        if strip(line).endswith("."): fails.append(f"{where} C1 extra terminal period: {line[:60]}")
        if line.startswith("[") and not re.match(r"\[(GRABB|JANIS|MICHIGAN|NELIGAN|VERIFY|CONFLICT)[:;]", line): fails.append(f"{where} C3 bracket: {line[:60]}")

def gate_media(fields, where, fails, known):
    for f in fields:
        for src in re.findall(r'<img[^>]*src="([^"]+)"', f):
            if src not in known and not os.path.exists(f"{MEDIA}/{src}"): fails.append(f"{where} D2 media missing {src}")

def texts_slug(b):
    import texts
    s = texts.slug(b); return "neligan5" if s == "neligan" else s

def _home_cards(col, nids):
    """Before export: every card of an exported note sits in !Plastic Surgery itself, not in a filtered deck.
    A card exported while in one of Kim's filtered study decks makes the importer create a normal deck named
    '<filtered deck> <timestamp>' (found 2026-10-31). Only the working copy is changed; the import leaves the
    user's existing cards, and so his filtered decks, where they are."""
    q = f"select distinct did from cards where nid in ({','.join(map(str, nids))}) and odid!=0"
    for did, in col.db.execute(q): col.sched.empty_filtered_deck(did)
    cids = [cid for cid, in col.db.execute(f"select id from cards where nid in ({','.join(map(str, nids))}) and did!=?", DID)]
    if cids: col.set_deck(cids, DID)
    left = col.db.scalar(f"select count(*) from cards where nid in ({','.join(map(str, nids))}) and (did!=? or odid!=0)", DID)
    if left: raise SystemExit(f"{left} exported cards are still outside !Plastic Surgery: not exporting")

def _nel_tags(ch):
    """Neligan tags of the chapters the crosswalk maps to Grabb chapter ch (figures/neligan_crosswalk.json)."""
    p = f"{CP}/figures/neligan_crosswalk.json"
    if not os.path.exists(p): return []
    ch = {12: 21}.get(ch, ch)
    return [e["tag"] for k, e in json.load(open(p))["neligan"].items() if ch in e["grabb"]]

def load_plan(ch):
    p = f"{PLANS}/ch{ch:03d}.py"
    spec = importlib.util.spec_from_file_location(f"plan{ch}", p); m = importlib.util.module_from_spec(spec)
    sys.path.insert(0, PLANS); spec.loader.exec_module(m); return m

def cmd_build(ch, dry=False, force=False):
    from anki.collection import Collection, ExportAnkiPackageOptions, NoteIdsLimit, ImportAnkiPackageRequest, ImportAnkiPackageOptions
    plan = load_plan(ch); ensure_work(); con = ro()
    GT = getattr(plan, "GTAG", None) or grabb_tag(con, ch)
    title = toc("grabb_toc.json")[str(ch)]["title"]; slug = f"ch{ch:03d}_{SLUG_OVR.get(ch, title_us(title)[:48])}"
    NEW = getattr(plan, "NEW", []); UPD = getattr(plan, "UPD", {}); ACCEPT = getattr(plan, "ACCEPT", {}); XT = getattr(plan, "XT", {})
    TOKS = getattr(plan, "TOKS", {})
    sug = json.load(open(f"{CP}/work/suggest_ch{ch:03d}.json")) if ACCEPT else {}
    allrows = {g: (f, t) for g, f, t in con.execute("select guid, flds, tags from notes where mid=?", (MID,))}
    sfile = f"{CP}/work/state_ch{ch:03d}.json"; prev = json.load(open(sfile)) if os.path.exists(sfile) else {}
    cur_media = set(m for f, _ in allrows.values() for m in re.findall(r'<img[^>]*src="([^"]+)"', f))   # media the user's collection already holds (the working copy is seeded from it)
    for g, (f, t) in prev.items(): allrows[g] = (f, t)   # rebuild: diff against the pre-chapter state
    known_media = cur_media | set(m for f, _ in allrows.values() for m in re.findall(r'<img[^>]*src="([^"]+)"', f))
    ps = [(g, norm(f.split("\x1f")[0])) for g, (f, t) in allrows.items()]
    ps_t = ps; ps_t_s = [e for _g, e in ps]
    gfile = f"{PLANS}/ch{ch:03d}_guids.json"; gmap = json.load(open(gfile)) if os.path.exists(gfile) else {}
    own = set(gmap.values())
    fails, warns = [], []
    # ---------- new cards
    newrows = []; seen = set()
    for i, c in enumerate(NEW, 1):
        w = f"NEW#{i}"; t = c["t"]
        gate_text(t, w, fails); gate_extra(c.get("x", ""), w, fails)
        res = [c.get(k, "") for k in "mgjna"]
        if not any(re.search(r"\[[A-Z][^\]]*\]", strip(f)) for f in res): fails.append(f"{w} F1 no source statement: {render(t)}")
        gate_media(res + [c.get("x", "")], w, fails, known_media)
        n = norm(t)
        if n in seen: fails.append(f"{w} B7 duplicate within plan: {render(t)}")
        seen.add(n)
        best = (0, "", "")
        try:
            from rapidfuzz import process as _rp, fuzz as _rf   # Indel ratio >= difflib ratio, so a 70 cutoff is a safe prefilter
            _cands = [ps_t[i] for _s, _sc, i in _rp.extract(n, ps_t_s, scorer=_rf.ratio, score_cutoff=69, limit=None)]
        except ImportError:
            _cands = ps_t
        for eg, e in _cands:
            if eg in own: continue
            _r = difflib.SequenceMatcher(None, n, e).ratio()
            if _r > best[0]: best = (_r, eg, e)
        if best[0] >= 0.70 and render(t) not in getattr(plan, "DUP_OK", []): warns.append(f"{w} sim {best[0]:.2f} vs {best[1]}: {render(t)}\n       existing: {best[2]}")
        tags = [GT] + [c.get("xt", {}).get(k, XT.get(k)) for k in "mjn" if c.get(k) and (k in XT or k in c.get("xt", {}))] + c.get("tags", [])
        tags = list(dict.fromkeys(tags))
        if not any("Resources::Neligan::" in x for x in tags):   # Neligan topic tag on every new card (v16 section 5.1)
            _nt = _nel_tags(ch)
            if len(_nt) == 1: tags.append(_nt[0])
            elif _nt: warns.append(f"NEL {w} has no Neligan tag: add one of {', '.join(x.split('::')[-1] for x in _nt)} to its tags (section 5.1)")
        if n not in gmap:
            while True:
                gd = base64.b64encode(secrets.token_bytes(8)).decode()[:10]
                if gd not in allrows and gd not in gmap.values(): break
            gmap[n] = gd
        F = [""] * 11
        for k, ix in FIDX.items(): F[ix] = c.get(k, "")
        newrows.append((gmap[n], F, tags))
    # ---------- updates to existing notes
    updrows = []; log_sig = []; log_add = []
    merged = {g: dict(v) for g, v in UPD.items()}
    for g, spec in ACCEPT.items():
        d = merged.setdefault(g, {}); add = d.setdefault("add", {})
        for pick in spec.split():
            k, i = pick[0], int(pick[1:])
            sent = sug[g][k][i][1]
            add[k] = (add.get(k, "") + " " if add.get(k) else "") + sent + " " + TOKS[k]
    for g, d in merged.items():
        if g not in allrows: fails.append(f"UPD {g} not in collection"); continue
        f, t = allrows[g]; F = f.split("\x1f"); F0 = list(F); tags = t.split(); T0 = list(tags)
        for k, v in d.get("set", {}).items(): F[FIDX[k]] = v
        for k, v in d.get("add", {}).items():
            ix = FIDX[k]
            if strip(v) and strip(v)[:60] in strip(F[ix]): continue
            F[ix] = (F[ix] + "<br>" if F[ix].strip() else "") + v
        for k, (a, b) in d.get("sub", {}).items():
            ix = FIDX[k]
            if a not in F[ix]: fails.append(f"UPD {g} sub: '{a}' not found in field {k}")
            F[ix] = F[ix].replace(a, b)
        for x in d.get("tags_add", []):
            if x not in tags: tags.append(x)
        for k in "mj":
            if F[FIDX[k]].strip() and not F0[FIDX[k]].strip() and k in XT and XT[k] not in tags: tags.append(XT[k])
        tags = [x for x in tags if x not in d.get("tags_rm", [])]
        if F[0] != F0[0]:
            _o, _n = [], []; gate_text(F0[0], f"UPD {g}", _o); gate_text(F[0], f"UPD {g}", _n)   # only gate failures the edit introduced
            _ok = {m.split(": ")[0] for m in _o}; fails += [m for m in _n if m.split(": ")[0] not in _ok]
            old = set(re.findall(r"\{\{c(\d+)::", F0[0])); new = set(re.findall(r"\{\{c(\d+)::", F[0]))
            if old - new: warns.append(f"UPD {g} removes cloze index {sorted(old-new)} (user must run Empty Cards)")
        gate_media(F, f"UPD {g}", fails, known_media)
        if F == F0 and tags == T0: continue
        sig = [k for k in ("t", "x") if F[FIDX[k]] != F0[FIDX[k]] and (k in d.get("set", {}) or k in d.get("sub", {}))]
        if sig:
            if not d.get("why"): fails.append(f"UPD {g} text change without 'why'")
            log_sig.append((g, [(k, F0[FIDX[k]], F[FIDX[k]]) for k in sig], d.get("why", "")))
        addk = [k for k in FIDX if F[FIDX[k]] != F0[FIDX[k]] and k not in sig]
        if addk or tags != T0: log_add.append((g, addk, [x for x in tags if x not in T0], strip(F0[0])[:90]))
        updrows.append((g, F, tags))
    # ---------- figure mandate (only for plans that declare FIGSCOPE; v13 sections 7.0, 7.5)
    FIGSCOPE = getattr(plan, "FIGSCOPE", None); FIGSKIP = getattr(plan, "FIGSKIP", {}); FIGUSED = getattr(plan, "FIGUSED", {}); figrep = None
    if FIGSCOPE is not None:
        import figidx
        IMG = r'<img[^>]*src="([^"]+)"'
        for i, (g, F, tags) in enumerate(newrows, 1):
            if not re.search(IMG, "\x1f".join(F[1:])) and not any("Needs.Figure" in x for x in tags):
                fails.append(f"NEW#{i} D1 no figure on the card (textbook, then web, then generated - section 7.0; last resort Needs.Figure + a NOTES line): {render(F[0])}")
        for g, F, tags in newrows + updrows:
            for f in F:
                for src in re.findall(IMG, f):
                    if src.startswith("Web_") and not re.search(r"https?://|doi", f, re.I): fails.append(f"{g} D3 web figure {src}: no source URL or DOI in the same field")
                    if src.startswith("Gen_") and not any("Generated.Figure" in x for x in tags): fails.append(f"{g} D3 generated figure {src}: note lacks the Generated.Figure tag")
        valid = {e["id"] for e in figidx.index()}
        for k, v in FIGSKIP.items():
            if k not in valid: fails.append(f"FIGSKIP unknown figure id {k}")
            elif len(str(v).strip()) < 8: fails.append(f"FIGSKIP {k}: give the reason (what it shows, why it is not board-relevant)")
        planmedia = set(m for g, F, tags in newrows + updrows for m in re.findall(IMG, "\x1f".join(F)))
        for k, v in FIGUSED.items():
            if k not in valid: fails.append(f"FIGUSED unknown figure id {k}")
            elif v not in known_media and v not in planmedia: fails.append(f"FIGUSED {k}: file {v} is not on any note")
        pairs = [tuple(x.split()[:2]) for x in FIGSCOPE]
        if not any(texts_slug(b) == "grabb9" for b, _ in pairs): fails.append("FIGSCOPE must include the Grabb chapter itself")
        srows, fu, flg, fopen = figidx.cov(pairs, extra=planmedia, skip={k: v for k, v in FIGSKIP.items() if k in valid}, quiet=True)
        fopen = [e for e in fopen if e["id"] not in FIGUSED]
        for e in fopen[:60]: fails.append(f"FIG open {e['id']} p{e['page']}: {e['cap'][:90]}")
        if len(fopen) > 60: fails.append(f"FIG open: {len(fopen) - 60} more (figidx.py cov ...)")
        upd_by = {g: F for g, F, _ in newrows + updrows}   # a rerun rebuilds its own earlier NEW cards: judge them by this plan, not by the stored copy
        bare = [g for g, f, t in chapter_notes(con, ch) if "<img" not in "\x1f".join(upd_by.get(g, f.split("\x1f")))]
        if bare: warns.append(f"FIG {len(bare)} existing chapter notes still have no image (rerun: attach one or tag Needs.Figure): " + " ".join(bare[:40]))
        figrep = dict(scope=FIGSCOPE, figures=len(srows), on_card=sum(e["id"] in fu or e["id"] in FIGUSED for e in srows), omitted=sum(e["id"] in flg and e["id"] not in fu for e in srows), open=len(fopen), existing_without_image=len(bare))
        print("figures:", figrep)
    # ---------- table mandate and web attribution (only for plans that declare TBLSCOPE; v14 sections 6.1, 6A)
    TBLSCOPE = getattr(plan, "TBLSCOPE", None); TBLSKIP = getattr(plan, "TBLSKIP", {}); TBLUSED = getattr(plan, "TBLUSED", {}); tblrep = None; tbl_mark = []
    if TBLSCOPE is not None:
        import tblidx, collections
        IMG = r'<img[^>]*src="([^"]+)"'
        TCAP = r"Table\s+(?:\d[\d.\-]*|\(unnumbered\))\.[^<]{2,240}(?:</b>)?\s*<br\s*/?>\s*(?:<div>\s*)?<table"
        WEBOK = re.compile(r'<img[^>]*src="(Web_[^"]+)"[^>]*>\s*<br\s*/?>\s*<sup>[^<]*<a href="https?://[^"]+">[^<]+</a>[^<]*</sup>')
        for i, (g, F, tags) in enumerate(newrows, 1):
            for k in "mgja":
                f = F[FIDX[k]]
                if len(re.findall(r"<table", f)) > len(re.findall(TCAP, f)):
                    fails.append(f"NEW#{i} T2 table in field {k} without its caption line (`Table X. Title.<br><table ...>`; other books: `Green's Table X. ...`): {render(F[0])}")
        isnew = {g for g, _, _ in newrows}
        for g, F, tags in newrows + updrows:
            before = "" if g in isnew else allrows.get(g, ("", ""))[0]
            for f in F:
                ok = set(WEBOK.findall(f))
                for src in re.findall(IMG, f):
                    if src.startswith("Web_") and src not in ok and f'"{src}"' not in before:
                        fails.append(f'{g} D4 web figure {src}: no superscript source line under the image (`<img ...><br><sup>Author, Journal Year. <a href="URL">site.org</a></sup>` - section 6A)')
        tvalid = {e["id"] for e in tblidx.index()}; plang = {g: F for g, F, _ in newrows + updrows}
        for k, v in TBLSKIP.items():
            if k not in tvalid: fails.append(f"TBLSKIP unknown table id {k}")
            elif len(str(v).strip()) < 8: fails.append(f"TBLSKIP {k}: give the reason (what it lists, why it is not board-relevant)")
        for k, v in TBLUSED.items():
            fl = "\x1f".join(plang[v]) if v in plang else allrows.get(v, (None,))[0]
            if k not in tvalid: fails.append(f"TBLUSED unknown table id {k}")
            elif fl is None: fails.append(f"TBLUSED {k}: note {v} is not in the collection or the plan (give the GUID of the note that carries the table)")
            elif "<table" not in fl and "<img" not in fl: fails.append(f"TBLUSED {k}: note {v} carries no table or image")
        planpairs = set(k for g, F, tags in newrows + updrows for k in tblidx.note_tables(F))
        tpairs = [tuple(x.split()[:2]) for x in TBLSCOPE]
        if not any(texts_slug(b) == "grabb9" for b, _ in tpairs): fails.append("TBLSCOPE must include the Grabb chapter itself")
        trows, tu, tlg, topen = tblidx.cov(tpairs, extra=planpairs, skip={k: v for k, v in TBLSKIP.items() if k in tvalid}, quiet=True)
        topen = [e for e in topen if e["id"] not in TBLUSED]
        for e in topen[:60]: fails.append(f"TBL open {e['id']} p{e['page']}: {e['cap'][:90]}")
        if len(topen) > 60: fails.append(f"TBL open: {len(topen) - 60} more (tblidx.py cov ...)")
        tcnt = collections.Counter((e["book"], e["num"]) for e in tblidx.index())
        tbl_mark = [e["id"] for e in trows if tcnt[(e["book"], e["num"])] > 1 and "this plan" in tu.get(e["id"], [])]   # repeated number: remember it in the ledger
        tblrep = dict(scope=TBLSCOPE, tables=len(trows), on_card=sum(e["id"] in tu or e["id"] in TBLUSED for e in trows), omitted=sum(e["id"] in tlg and e["id"] not in tu for e in trows), open=len(topen))
        print("tables:", tblrep)
    L = [len(render(c["t"])) for c in NEW] or [0]
    print(f"ch{ch:03d}: NEW {len(newrows)} (stem median {sorted(L)[len(L)//2]}, max {max(L)}) | UPDATED {len(updrows)} (text-changed {len(log_sig)}) | FAILS {len(fails)} | WARN {len(warns)}")
    print("\n".join(fails)); print("\n".join(warns))
    if fails or dry or (warns and not force and any(w.startswith('NEW') for w in warns)):
        if warns and not fails and not dry: print('-> resolve the similarity warnings (drop the card, or list its rendered stem in DUP_OK), then rebuild')
        return
    stale = {n: g for n, g in gmap.items() if n not in seen}
    reverts = [(g, f.split("\x1f"), t.split()) for g, (f, t) in prev.items() if g not in {u[0] for u in updrows}]
    json.dump({g: allrows[g] for g, _, _ in updrows}, open(sfile, "w"))
    for n in stale: del gmap[n]
    json.dump(gmap, open(gfile, "w"), indent=0)
    # ---------- TSV record
    hdr = "#separator:tab\n#html:true\n#guid column:1\n#notetype column:2\n#deck column:3\n#tags column:15\n"
    with open(f"{ROOT}/Cards/{slug}_update.txt", "w", encoding="utf-8") as fh:
        fh.write(hdr)
        for g, F, tags in newrows + updrows:
            row = [g, "!Plastic Surgery", "!Plastic Surgery"] + [v.replace("\t", " ").replace("\r", "").replace("\n", " ") for v in F] + [" ".join(tags)]
            assert len(row) == 15, g   # TSV record only; the note itself keeps its original whitespace
            fh.write("\t".join(row) + "\n")
    # ---------- apply to working copy and export
    con.close()
    col = Collection(WORK); nt = col.models.get(MID); nids = []
    for g in stale.values():
        nid = col.db.scalar("select id from notes where guid=?", g)
        if nid: col.remove_notes([nid]); print("removed stale new note", g)
    import tagnames as _TN   # tag standard (v16 section 5.2): every tag a build writes is normalized
    newrows = [(g, F, list(dict.fromkeys(_TN.rename(t) for t in tags))) for g, F, tags in newrows]
    updrows = [(g, F, list(dict.fromkeys(_TN.rename(t) for t in tags))) for g, F, tags in updrows]
    for g, F, tags in newrows + updrows:
        nid = col.db.scalar("select id from notes where guid=?", g)
        if nid:
            n = col.get_note(nid); n.fields = list(F); n.tags = tags; col.update_note(n)
        else:
            n = col.new_note(nt); n.fields = list(F); n.guid = g; n.tags = tags; col.add_note(n, DID); nid = n.id
        nids.append(nid)
    for g, F, tags in reverts:
        nid = col.db.scalar("select id from notes where guid=?", g)
        if nid: n = col.get_note(nid); n.fields = list(F); n.tags = [_TN.rename(t) for t in tags]; col.update_note(n)
    out = f"{PKG}/{slug}_update.apkg"; tmpout = f"{PKG}/.{slug}_tmp.apkg"   # written on the Mac side, not the small device scratch disk (2026-10-25)
    if os.path.exists(tmpout): os.remove(tmpout)
    if nids:
        _home_cards(col, nids)   # imports never create a deck (Kim, 2026-10-31, section 1)
        col.export_anki_package(out_path=tmpout, options=ExportAnkiPackageOptions(with_scheduling=False, with_deck_configs=False, with_media=True, legacy=True), limit=NoteIdsLimit(note_ids=nids))
    col.close(); checkpoint()
    for _e in ("", "-wal", "-shm"):   # the checkpoint holds the working copy now: free the small device scratch disk for the test import (2026-10-25)
        if os.path.exists(WORK + _e): os.remove(WORK + _e)
    if nids: os.replace(tmpout, out)
    # ---------- test import into a fresh copy of the user's collection
    res = {}
    if nids:
        tdir = f"{SCR}/test"; shutil.rmtree(tdir, ignore_errors=True); os.makedirs(tdir); shutil.copy(BASE, f"{tdir}/collection.anki2")
        tc = Collection(f"{tdir}/collection.anki2"); nts = len(tc.models.all_names_and_ids()); decks0 = {d.name for d in tc.decks.all_names_and_ids()}
        r = tc.import_anki_package(ImportAnkiPackageRequest(package_path=out, options=ImportAnkiPackageOptions(merge_notetypes=False, with_scheduling=False)))
        lg = r.log; res = dict(new=len(lg.new), updated=len(lg.updated), duplicate=len(lg.duplicate), conflicting=len(lg.conflicting), notetypes_same=(nts == len(tc.models.all_names_and_ids())))
        bad = tc.db.scalar(f"select count(*) from cards c join notes n on n.id=c.nid where n.guid in ({','.join('?'*len(newrows))}) and (case when c.odid!=0 then c.odid else c.did end)!=?", *[g for g, _, _ in newrows], DID) if newrows else 0
        res["wrong_deck"] = bad; res["new_decks"] = sorted({d.name for d in tc.decks.all_names_and_ids()} - decks0); tc.close()
        if res["new_decks"]: print("!! PACKAGE WOULD CREATE DECKS:", res["new_decks"], "- fix before delivering"); shutil.rmtree(tdir, ignore_errors=True)
        print("test import:", res, "| apkg", os.path.getsize(out) // 1024, "KB")
    # ---------- change log
    nf = [g for g, F, tags in newrows + updrows if any("Needs.Figure" in x for x in tags)]
    nr = [g for g, F, tags in newrows + updrows if any("Needs.Review" in x for x in tags)]
    figs = sorted(set(m for g, F, tags in newrows + updrows for m in re.findall(r'<img[^>]*src="([^"]+)"', "\x1f".join(F)) if os.path.exists(f"{MEDIA}/{m}")))
    with open(f"{UPDDIR}/ch{ch:03d}_changes.md", "w", encoding="utf-8") as fh:
        fh.write(f"# Chapter {ch} - {title}: update log ({datetime.date.today()})\n\n")
        fh.write(f"New cards: {len(newrows)} | existing notes updated: {len(updrows)} | text corrected: {len(log_sig)} | figures added: {len(figs)}\n\n")
        fh.write("## Significant changes to existing cards (Text / Extra rewritten)\n\n")
        for g, ch_, why in log_sig:
            fh.write(f"### `{g}`\n- why: {why}\n")
            for k, a, b in ch_: fh.write(f"- {dict(t='Text',x='Extra')[k]} before: {strip(a) if k=='x' else re.sub('<[^>]+>','',a)}\n- {dict(t='Text',x='Extra')[k]} after: {strip(b) if k=='x' else re.sub('<[^>]+>','',b)}\n")
            fh.write("\n")
        if not log_sig: fh.write("none\n\n")
        fh.write("## Additive updates (source fields, figures, tags)\n\n")
        names = dict(t="Text", x="Extra", l="Lecture", q="Missed", m="Michigan", g="Grabb", j="Janis", n="Netter", a="Additional")
        for g, ks, tg, s in log_add: fh.write(f"- `{g}` +{', '.join(names[k] for k in ks) or 'tags'}" + (f" (tags: {' '.join(x.split('::')[-1] for x in tg)})" if tg else "") + f" - {s}\n")
        if not log_add: fh.write("none\n")
        fh.write("\n## New cards\n\n")
        for g, F, tags in newrows: fh.write(f"- `{g}` {strip(F[0])}\n")
        fh.write("\n## Flags\n\n" + "".join(f"- Needs.Review `{g}`\n" for g in nr) + "".join(f"- Needs.Figure `{g}`\n" for g in nf) + ("" if nr or nf else "none\n"))
        for n in getattr(plan, "NOTES", []): fh.write(f"- note: {n}\n")
        if figrep:
            fh.write(f"\n## Figure coverage\n\nScope: {', '.join(FIGSCOPE)}\n\n{figrep['figures']} figures indexed | {figrep['on_card']} on a card | {figrep['omitted']} omitted | {figrep['existing_without_image']} existing chapter notes without an image\n\n")
            for k, v in FIGSKIP.items(): fh.write(f"- omitted `{k}`: {v}\n")
        if tblrep:
            fh.write(f"\n## Table coverage\n\nScope: {', '.join(TBLSCOPE)}\n\n{tblrep['tables']} tables indexed | {tblrep['on_card']} on a card | {tblrep['omitted']} omitted\n\n")
            for k, v in TBLSKIP.items(): fh.write(f"- omitted `{k}`: {v}\n")
    if tblrep:
        for k, v in TBLSKIP.items(): tblidx.omit(k, str(v), run=f"ch{ch:03d}")
        for k, v in TBLUSED.items(): tblidx.mark_used(k, v, run=f"ch{ch:03d}")
        for k in tbl_mark: tblidx.mark_used(k, "plan", run=f"ch{ch:03d}")
    if figrep:
        for k, v in FIGSKIP.items(): figidx.omit(k, str(v), run=f"ch{ch:03d}")
        for k, v in FIGUSED.items(): figidx.mark_used(k, v, run=f"ch{ch:03d}")
    # ---------- status + manifest
    sp = f"{CP}/chapters/CHAPTER_STATUS.json"; st = json.load(open(sp))
    key = next((k for k in (str(ch), f"{ch:02d}") if k in st["chapters"]), str(ch))
    e = st["chapters"].setdefault(key, {}); e.setdefault("title", title)
    e["update_run"] = dict(status="DONE", date=str(datetime.date.today()), existing_notes=len(chapter_notes(ro(), ch)) - len(newrows), new_cards=len(newrows), notes_updated=len(updrows),
                           text_corrected=len(log_sig), figures_added=len(figs), package=os.path.relpath(out, ROOT) if nids else "", tsv=f"Cards/{slug}_update.txt", log=f"_ClaudeProject/updates/ch{ch:03d}_changes.md",
                           needs_review=nr, needs_figure=nf, sources=getattr(plan, "SOURCES", []), test_import=res)
    if figrep: e["update_run"]["figure_coverage"] = figrep
    if tblrep: e["update_run"]["table_coverage"] = tblrep
    json.dump(st, open(sp, "w"), indent=1); cmd_manifest()

SLUG_OVR = {}
TITLE_OVR = {12: 'Lasers (cards tagged 012; Grabb 9e ch 21)'}
def _ver(u):
    v = u.get("verified_2026_10_31")
    if not v: return f"+{u['filed_2026_10_31']['not_reviewed']} filed 2026-10-31, not yet reviewed" if u.get("filed_2026_10_31", {}).get("not_reviewed") else ""
    f = u.get("filed_2026_10_31", {}); add = f"; +{f['not_reviewed']} filed 2026-10-31, not yet reviewed" if f.get("not_reviewed") else ""
    if v.get("note"): return "NO: " + v["note"].split(" (")[0] + "; rebuild needed" + add
    return ("yes" if v["verified"] else f"no: {v['unreviewed']} of {v['tagged']} notes not reviewed" + ("" if v["packages_imported"] else ", package not imported")) + add

def cmd_manifest():
    st = json.load(open(f"{CP}/chapters/CHAPTER_STATUS.json"))["chapters"]; t = toc("grabb_toc.json")
    con = ro(BASE if not os.path.exists(CKPT) else CKPT)
    lines = ["# Chapter update manifest", "", f"_Regenerated {datetime.datetime.now():%Y-%m-%d %H:%M} by `scripts/upd.py`. A run can stop at any point: resume with the next PENDING chapter in queue order. Import each package in `Cards/packages/` with File > Import (Update notes: If newer or Always)._", "",
             "| # | Chapter | Update run | Date | New | Updated | Text fixed | Figures | Review | Package | Verified 2026-10-31 |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for ch in [10] + QUEUE:
        e = st.get(str(ch)) or st.get(f"{ch:02d}") or {}; u = e.get("update_run", {})
        if ch == 10 and not u: u = dict(status="DONE", date=e.get("last_updated", ""), new_cards=e.get("cards_new", 0), notes_updated=0, text_corrected=0, figures_added=4, needs_review=e.get("needs_review", []), package=e.get("apkg_file", ""))
        lines.append(f"| {ch} | {TITLE_OVR.get(ch, t[str(ch)]['title'])[:58]} | {u.get('status','PENDING')} | {u.get('date','')} | {u.get('new_cards','')} | {u.get('notes_updated','')} | {u.get('text_corrected','')} | {u.get('figures_added','')} | {len(u.get('needs_review',[])) if u else ''} | {os.path.basename(u.get('package','')) } | {_ver(u)} |")
    extra = sorted([int(k) for k, e in st.items() if k.isdigit() and int(k) not in [10] + QUEUE and e.get("update_run", {}).get("priority")],
                   key=lambda k: (0 if (st.get(str(k)) or {})["update_run"]["priority"] == "HIGH" else 1, k))
    for ch in extra:
        u = st[str(ch)]["update_run"]; ttl = t.get(str(ch), {}).get("title", st[str(ch)].get("title", ""))
        lines.append(f"| {ch} | {ttl[:58]} | {u.get('status','PENDING')}{' (' + u['priority'] + ' priority)' if u.get('status','PENDING') == 'PENDING' else ''} | {u.get('date','')} | | | | | | {u.get('reason','')[:90]} | {_ver(u)} |")
    done = sum(1 for ch in [10] + QUEUE + extra if ((st.get(str(ch)) or st.get(f'{ch:02d}') or {}).get('update_run', {}).get('status','').startswith(('DONE','MERGED'))) or ch == 10)
    lines += ["", f"Done {done} of {len(QUEUE)+1+len(extra)}. Queue order: " + ", ".join(map(str, QUEUE + extra)) + (f". PENDING outside the original queue (HIGH first): {', '.join(str(c) for c in extra if st[str(c)]['update_run'].get('status') == 'PENDING')}" if extra else "")]
    open(f"{CP}/CHAPTER_MANIFEST.md", "w").write("\n".join(lines) + "\n")
    try:
        import figmanifest; figmanifest.build(verbose=False)      # FIGURE_MANIFEST.md follows every build (section U.9)
    except Exception as ex: print("figure manifest not rebuilt:", ex)

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    c = a[0]
    if c == "seed": cmd_seed()
    elif c == "existing": cmd_existing(int(a[1]))
    elif c == "suggest":
        kw = {a[i][2:]: a[i + 1] for i in range(2, len(a), 2)}; cmd_suggest(int(a[1]), **kw)
    elif c == "figs": cmd_figs(a[1], int(a[2]))
    elif c == "fig": cmd_fig(a[1], int(a[2]), a[3], a[4])
    elif c == "crop": cmd_crop(*a[1:])
    elif c == "sheet": cmd_sheet(a[1:])
    elif c == "build": cmd_build(int(a[1]), dry="--dry" in a, force="--force" in a)
    elif c == "manifest": cmd_manifest()
    else: sys.exit(__doc__)
