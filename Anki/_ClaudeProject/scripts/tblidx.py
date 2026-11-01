#!/usr/bin/env python3
"""tblidx.py - index of every numbered table in every textbook, and the table coverage ledger
(Card Instructions v14, section 6.1). The table counterpart of figidx.py.

  tblidx.py build                      (re)build figures/table_index.json from the text cache
  tblidx.py stats                      per-book totals: indexed / on a card / omitted / open
  tblidx.py list <book> <ch>           every table of a chapter with its status, id, PDF page, title
  tblidx.py find <regex> [--book a,b] [--open] [--max N]
                                       search table titles across all books (table-for-a-card lookup)
  tblidx.py cov <book> <ch> [<book> <ch> ...]   coverage of a scope; exit 1 when a table is still open
  tblidx.py name <id>                  media file name for a table that has to be cropped as an image
  tblidx.py omit <id> <reason...>      record a table as omitted (no board-relevant content)

Status: U = on at least one note, O = omitted with a reason in figures/table_ledger.json, - = open.
A table id is  <slug>:<chapter key>:tbl<number>   e.g.  grabb9:88:tbl88.1   janis3:75:tbl75.2   optech3:P6-23:tbl1

How a table counts as "on a note":
  - recreated as HTML: the caption line `Table <n>. <Title>.` followed by <br> and the <table> (or an <img>),
    in the column of its book - Michigan col 8, Grabb col 9, Janis col 10 - or, for any other book, in
    Additional Resources with the book named before the label: `Green's Table 2.3. ...`, `Neligan V6 Table 2.1. ...`
  - cropped as an image (a table made of drawings): a file named by `tblidx.py name <id>`
  - recorded by a plan's TBLUSED (already on a note under a caption this parser cannot read)
A table number that repeats inside one book (Operative Techniques, PRS Essentials: "Table 1" in several chapters)
is matched only on the notes of the plan being built, or through TBLUSED.
"""
import sys, os, re, json, sqlite3, datetime, collections
HERE = os.path.dirname(os.path.abspath(__file__)); CP = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import texts, figidx
FDIR = f"{CP}/figures"; IDX = f"{FDIR}/table_index.json"; LEDGER = f"{FDIR}/table_ledger.json"
MID = figidx.MID; PREFIX = figidx.PREFIX
SKIP_BOOKS = figidx.SKIP_BOOKS | {"netter7"}
NUM = r"\d+(?:[.\-]\d+){0,2}"
CAP = re.compile(r"(?:^[ \t]*|\s{3,}|\t)(TABLE|Table)\s*(" + NUM + r")\s*[•:.]?\s+(?=[A-Z(“\"])(.{3,170})", re.M)
COLBOOK = {4: "michigan2", 5: "grabb9", 6: "janis3"}          # field index -> book of that resource column
LABELS = [(r"Grabb(?: and Smith)?", "grabb9"), (r"Janis", "janis3"), (r"Michigan", "michigan2"), (r"Green'?s", "greens8"),
          (r"Neligan V([1-6])", "neligan5_"), (r"Flaps", "flaps2"), (r"(?:Operative Techniques|Op ?Tech)", "optech3"),
          (r"Review of PRS", "review_prs"), (r"PRS Essentials", "prs_essentials"), (r"Dallas", "dallas4"), (r"Ellis", "ellis3"), (r"Primus", "primus")]
TAIL = r"\.[^<]{2,240}(?:</b>)?\s*<br\s*/?>\s*(?:<div>\s*)?<(?:table|img)"      # caption text, then the table or image on its own line
BARE = re.compile(r"(?<![A-Za-z] )Table\s+(" + NUM + r")" + TAIL)
LAB = [(re.compile(l + r"\s+Table\s+(" + NUM + r")" + TAIL), s) for l, s in LABELS]
IMGT = re.compile(r'<img[^>]*src="([^"]+_tbl[0-9][0-9.\-]*\.png)"')

def tnorm(s): return s.replace("-", ".").rstrip(".")

def build():
    reg = json.load(open(f"{HERE}/books.json")); out = []; seen = set()
    for slug in reg:
        if slug in SKIP_BOOKS: continue
        P = texts.pages(slug)
        for pi, t in enumerate(P, 1):
            co = texts.chapter_of(slug, pi)
            if not co: continue
            ck = co[0]
            for m in CAP.finditer(t):
                num, cap = tnorm(m.group(2)), m.group(3)
                if re.match(r"\(?(see|and|shows?|lists?|summari[sz]es?|demonstrates?|illustrates?|provides?|outlines?|for|is|are|in)\b", cap, re.I): continue
                if re.match(r"[A-Z]?\)[.,;]?\s", cap): continue
                tid = f"{slug}:{ck}:tbl{num}"
                if tid in seen: continue
                seen.add(tid)
                out.append(dict(id=tid, book=slug, ch=ck, num=num, page=pi, cap=re.sub(r"\s{2,}.*", "", cap.strip())[:170]))
    os.makedirs(FDIR, exist_ok=True); json.dump(out, open(IDX, "w"), indent=0)
    print(f"indexed {len(out)} tables -> {IDX}"); stats()

def index():
    if not os.path.exists(IDX): sys.exit("no table index: run `tblidx.py build`")
    return json.load(open(IDX))

def ledger(): return json.load(open(LEDGER)) if os.path.exists(LEDGER) else {}

def canonical(tid):
    slug, ck, t = tid.split(":", 2)
    ckk = f"{int(ck):03d}" if ck.isdigit() else ck
    return f"{PREFIX[slug]}_ch{ckk}_{t}.png"

def note_tables(F):
    """(book slug, table number) pairs captioned on one note. F = the note's 11 fields."""
    out = set()
    for ix, f in enumerate(F):
        if "Table" not in f and "_tbl" not in f: continue
        for rx, s in LAB:
            for m in rx.finditer(f):
                g = m.groups()
                out.add((s + g[0], tnorm(g[1])) if s.endswith("_") else (s, tnorm(g[0])))
        if ix in COLBOOK:
            for m in BARE.finditer(f): out.add((COLBOOK[ix], tnorm(m.group(1))))
        for src in IMGT.findall(f):
            for pv, s in sorted(((v, k) for k, v in PREFIX.items()), key=lambda x: -len(x[0])):
                m = re.match(re.escape(pv) + r"_ch[A-Za-z0-9.\-]+?_tbl([0-9][0-9.\-]*)\.png", src)
                if m: out.add((s, tnorm(m.group(1)))); break
    return out

def collection_tables():
    """(book, number) -> [guids] over every !Plastic Surgery note of the working collection."""
    u = {}
    for p in (f"{CP}/work/collection.anki2", os.path.expanduser("~/mnt/Anki/joshkikm/collection.anki2")):
        if os.path.exists(p):
            con = sqlite3.connect(f"file:{p}?mode=ro", uri=True)
            for g, f in con.execute("select guid, flds from notes where mid=? and (flds like '%Table%' or flds like '%_tbl%')", (MID,)):
                for k in note_tables(f.split("\x1f")): u.setdefault(k, []).append(g)
            con.close(); break
    return u

def status(extra=(), skip=None):
    """extra = (book, number) pairs on the notes of the plan being built. Returns (used: id -> [where], omitted: id -> {why})."""
    idx = index(); cnt = collections.Counter((e["book"], e["num"]) for e in idx)
    col = collection_tables(); extra = set(extra); u = {}
    for e in idx:
        k = (e["book"], e["num"])
        if k in extra: u.setdefault(e["id"], []).append("this plan")
        elif k in col and cnt[k] == 1: u.setdefault(e["id"], []).extend(col[k][:3])
    full = ledger()
    for k, v in full.items():
        if v.get("status") == "used": u.setdefault(k, []).append(v.get("note", ""))
    lg = {k: v for k, v in full.items() if v.get("status") != "used"}; lg.update({k: dict(why=v) for k, v in (skip or {}).items()})
    return u, lg

def scope_ids(pairs):
    idx = index(); out = []
    for b, c in pairs:
        s = texts.slug(b)
        if s in SKIP_BOOKS: continue
        if s == "neligan": s = "neligan5_" + c.upper()[1]
        k = texts.entry("neligan" if s.startswith("neligan") else s, c)[0]
        out += [e for e in idx if e["book"] == s and e["ch"] == k]
    return out

def show(rows, u, lg, only_open=False, mx=400):
    n = 0
    for e in rows:
        st = "U" if e["id"] in u else "O" if e["id"] in lg else "-"
        if only_open and st != "-": continue
        tail = "  [" + ", ".join(x for x in u[e["id"]][:2] if x) + "]" if st == "U" else f"  [omitted: {lg[e['id']].get('why','')}]" if st == "O" else ""
        print(f"{st} {e['id']}\tp{e['page']}\t{e['cap'][:120]}{tail}"); n += 1
        if n >= mx: print(f"... {mx} shown"); break

def cov(pairs, extra=(), skip=None, quiet=False):
    rows = scope_ids(pairs); u, lg = status(extra, skip)
    op = [e for e in rows if e["id"] not in u and e["id"] not in lg]
    if not quiet:
        print(f"scope {len(rows)} tables | on a card {sum(e['id'] in u for e in rows)} | omitted {sum(e['id'] in lg and e['id'] not in u for e in rows)} | OPEN {len(op)}")
        show(op, u, lg)
    return rows, u, lg, op

def stats():
    idx = index(); u, lg = status()
    tot = collections.Counter(e["book"] for e in idx); us = collections.Counter(e["book"] for e in idx if e["id"] in u); om = collections.Counter(e["book"] for e in idx if e["id"] in lg and e["id"] not in u)
    print(f"{'book':16}{'tables':>8}{'on card':>9}{'omitted':>9}{'open':>7}")
    for b in tot: print(f"{b:16}{tot[b]:8}{us[b]:9}{om[b]:9}{tot[b]-us[b]-om[b]:7}")
    print(f"{'TOTAL':16}{sum(tot.values()):8}{sum(us.values()):9}{sum(om.values()):9}{sum(tot.values())-sum(us.values())-sum(om.values()):7}")

def mark_used(tid, note, run=""):
    lg = ledger(); lg[tid] = dict(status="used", note=note, date=str(datetime.date.today()), run=run)
    os.makedirs(FDIR, exist_ok=True); json.dump(lg, open(LEDGER, "w"), indent=0)

def omit(tid, why, run=""):
    if tid not in {e["id"] for e in index()}: sys.exit(f"unknown table id {tid}")
    if len(why.strip()) < 8: sys.exit("give a reason (what the table lists and why it is not board-relevant)")
    lg = ledger(); lg[tid] = dict(status="omitted", why=why.strip(), date=str(datetime.date.today()), run=run)
    os.makedirs(FDIR, exist_ok=True); json.dump(lg, open(LEDGER, "w"), indent=0)

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    c = a[0]
    if c == "build": build()
    elif c == "stats": stats()
    elif c == "list":
        u, lg = status(); show(scope_ids([(a[1], a[2])]), u, lg)
    elif c == "find":
        opt = {a[i]: (a[i + 1] if i + 1 < len(a) else "") for i in range(2, len(a)) if a[i].startswith("--")}
        bk = [texts.slug(b) for b in opt["--book"].split(",")] if "--book" in opt else None
        rx = re.compile(a[1], re.I); u, lg = status()
        rows = [e for e in index() if rx.search(e["cap"]) and (not bk or any(e["book"].startswith(b) for b in bk))]
        show(rows, u, lg, only_open="--open" in a, mx=int(opt.get("--max", 60)))
    elif c == "cov":
        sys.exit(1 if cov(list(zip(a[1::2], a[2::2])))[3] else 0)
    elif c == "name": print(canonical(a[1]))
    elif c == "omit": omit(a[1], " ".join(a[2:])); print("omitted", a[1])
    else: sys.exit(__doc__)
