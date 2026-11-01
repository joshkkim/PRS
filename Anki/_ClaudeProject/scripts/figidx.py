#!/usr/bin/env python3
"""figidx.py - index of every numbered figure in every textbook, and the coverage ledger
(Card Instructions v13, section 7.5).

  figidx.py build                      (re)build figures/figure_index.json from the text cache
  figidx.py stats                      per-book totals: indexed / on a card / omitted / open
  figidx.py list <book> <ch>           every figure of a chapter with its status, id, PDF page, caption
  figidx.py find <regex> [--book a,b] [--open] [--max N]
                                       search captions across all books (figure-for-a-card lookup)
  figidx.py cov <book> <ch> [<book> <ch> ...]   coverage of a scope; exit 1 when a figure is still open
  figidx.py name <id>                  canonical media file name for a figure id
  figidx.py omit <id> <reason...>      record a figure as omitted (no board-relevant content)

Status: U = on at least one note (file name in the working collection), O = omitted with a reason
in figures/figure_ledger.json, - = open (neither).
A figure id is  <slug>:<chapter key>:<figure number>   e.g.  grabb9:88:88.14   optech3:P6-23:T2   netter7:425:plate
<book> accepts the texts.py aliases (grabb, janis, michigan, greens, neligan, flaps, optech, netter, review, prs, primus, dallas, ellis).
"""
import sys, os, re, json, sqlite3, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); CP = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import texts
FDIR = f"{CP}/figures"; IDX = f"{FDIR}/figure_index.json"; LEDGER = f"{FDIR}/figure_ledger.json"
MID = 1743885539698
SKIP_BOOKS = {"smartphrases", "grabb8", "netter8"}   # dot phrases; superseded editions
PREFIX = {"grabb9": "GrabbSmith9", "janis3": "Janis", "michigan2": "Michigan", "greens8": "Greens", "flaps2": "Flaps",
          "optech3": "OpTech", "review_prs": "ReviewPRS", "prs_essentials": "PRSEssentials", "primus": "Primus",
          "dallas4": "Dallas", "ellis3": "Ellis", "netter7": "Netter",
          **{f"neligan5_{i}": f"Neligan_V{i}" for i in range(1, 7)}}
CAP = re.compile(r"(?:^[ \t]*|\s{3,}|\t)(TECH FIG|FIGURE|Figure|Fig\.|FIG)\s*(\d+(?:[.\-]\d+){0,2})\s*[•:.]?\s+(?=[A-Z(“\"])(.{3,170})", re.M)

def fnorm(s): return re.sub(r"[A-Za-z]+$", "", s.replace("-", "."))

def build():
    reg = json.load(open(f"{HERE}/books.json")); out = []; seen = set()
    for slug in reg:
        if slug in SKIP_BOOKS: continue
        if slug == "netter7":
            for k, e in texts.toc(slug).items():
                out.append(dict(id=f"netter7:{k}:plate", book=slug, ch=k, fig="plate", page=e["start"], cap=e["title"]))
            continue
        P = texts.pages(slug)
        for pi, t in enumerate(P, 1):
            co = texts.chapter_of(slug, pi)
            if not co: continue
            ck = co[0]
            for m in CAP.finditer(t):
                kind, num, cap = m.group(1), fnorm(m.group(2)), m.group(3)
                if re.match(r"\(?(see|and|shows?|demonstrates?|illustrates?)\b", cap, re.I): continue
                if re.match(r"[A-Z]?\)[.,;]?\s", cap): continue                     # "(Fig. 2.4). The ..." run-on reference
                fig = ("T" if kind == "TECH FIG" else "") + num
                fid = f"{slug}:{ck}:{fig}"
                if fid in seen: continue
                seen.add(fid)
                out.append(dict(id=fid, book=slug, ch=ck, fig=fig, page=pi, cap=re.sub(r"\s{2,}.*", "", cap.strip())[:170]))
    os.makedirs(FDIR, exist_ok=True); json.dump(out, open(IDX, "w"), indent=0)
    print(f"indexed {len(out)} figures -> {IDX}"); stats()

def index():
    if not os.path.exists(IDX): sys.exit("no figure index: run `figidx.py build`")
    return json.load(open(IDX))

def ledger(): return json.load(open(LEDGER)) if os.path.exists(LEDGER) else {}

def canonical(fid):
    slug, ck, fig = fid.split(":", 2)
    if slug == "netter7": return f"Netter_plate{ck}.png"
    ckk = f"{int(ck):03d}" if ck.isdigit() else ck
    return f"{PREFIX[slug]}_ch{ckk}_fig{fig}.png"

def media_names(extra=()):
    """Image file names on any !Plastic Surgery note in the working collection (plus any passed in)."""
    names = set(extra)
    for p in (f"{CP}/work/collection.anki2", os.path.expanduser("~/mnt/Anki/joshkikm/collection.anki2")):
        if os.path.exists(p):
            con = sqlite3.connect(f"file:{p}?mode=ro", uri=True)
            for (f,) in con.execute("select flds from notes where mid=?", (MID,)):
                names.update(re.findall(r'<img[^>]*src="([^"]+)"', f))
            con.close(); break
    return names

def used_map(names):
    """figure id -> [file names] by parsing media names (current convention and the older spellings)."""
    idx = index(); by_fig = {}; by_chfig = {}
    for e in idx:
        by_fig.setdefault((e["book"], e["fig"]), []).append(e["id"]); by_chfig[(e["book"], e["ch"].lstrip("0").upper(), e["fig"])] = e["id"]
    pre = sorted(((v, k) for k, v in PREFIX.items()), key=lambda x: -len(x[0]))
    u = {}
    for n in names:
        m = re.match(r"Netter_plate([A-Za-z0-9]+)", n)
        if m: u.setdefault(f"netter7:{m.group(1)}:plate", []).append(n); continue
        m = re.match(r"Neligan_V(\d)_?ch([0-9.]+)_fig(T?[0-9.\-]+)", n)
        slug = ck = fig = None
        if m: slug, ck, fig = f"neligan5_{m.group(1)}", f"V{m.group(1)}-{m.group(2)}", m.group(3)
        else:
            for pv, s in pre:
                m = re.match(re.escape(pv) + r"_ch([A-Za-z0-9.\-]+?)_fig(T?[0-9][0-9.\-]*)", n)
                if m: slug, ck, fig = s, m.group(1), m.group(2); break
        if not slug: continue
        fig = ("T" if fig.startswith("T") else "") + fnorm(fig.lstrip("T")).rstrip(".")
        fid = by_chfig.get((slug, ck.lstrip("0").upper(), fig))
        if not fid:
            c = by_fig.get((slug, fig), [])
            fid = c[0] if len(c) == 1 else None
        if fid: u.setdefault(fid, []).append(n)
    return u

def status(extra=(), skip=None):
    u = used_map(media_names(extra)); full = ledger()
    for k, v in full.items():
        if v.get("status") == "used": u.setdefault(k, []).append(v.get("file", ""))   # on a note under a non-standard file name (plan FIGUSED)
    lg = {k: v for k, v in full.items() if v.get("status") != "used"}; lg.update({k: dict(why=v) for k, v in (skip or {}).items()})
    return u, lg

def scope_ids(pairs):
    idx = index(); out = []
    for b, c in pairs:
        s = texts.slug(b)
        if s == "neligan": s = "neligan5_" + c.upper()[1]
        k = texts.entry("neligan" if s.startswith("neligan") else s, c)[0]
        out += [e for e in idx if e["book"] == s and e["ch"] == k]
        if not any(e["book"] == s and e["ch"] == k for e in idx): print(f"# note: no numbered figures indexed for {b} {c}")
    return out

def show(rows, u, lg, only_open=False, mx=400):
    n = 0
    for e in rows:
        st = "U" if e["id"] in u else "O" if e["id"] in lg else "-"
        if only_open and st != "-": continue
        tail = "  [" + ", ".join(u[e["id"]][:2]) + "]" if st == "U" else f"  [omitted: {lg[e['id']].get('why','')}]" if st == "O" else ""
        print(f"{st} {e['id']}\tp{e['page']}\t{e['cap'][:120]}{tail}"); n += 1
        if n >= mx: print(f"... {mx} shown"); break

def cov(pairs, extra=(), skip=None, quiet=False):
    rows = scope_ids(pairs); u, lg = status(extra, skip)
    op = [e for e in rows if e["id"] not in u and e["id"] not in lg]
    if not quiet:
        print(f"scope {len(rows)} figures | on a card {sum(e['id'] in u for e in rows)} | omitted {sum(e['id'] in lg and e['id'] not in u for e in rows)} | OPEN {len(op)}")
        show(op, u, lg)
    return rows, u, lg, op

def stats():
    idx = index(); u, lg = status(); import collections
    tot = collections.Counter(e["book"] for e in idx); us = collections.Counter(e["book"] for e in idx if e["id"] in u); om = collections.Counter(e["book"] for e in idx if e["id"] in lg and e["id"] not in u)
    print(f"{'book':16}{'figures':>8}{'on card':>9}{'omitted':>9}{'open':>7}")
    for b in tot: print(f"{b:16}{tot[b]:8}{us[b]:9}{om[b]:9}{tot[b]-us[b]-om[b]:7}")
    print(f"{'TOTAL':16}{sum(tot.values()):8}{sum(us.values()):9}{sum(om.values()):9}{sum(tot.values())-sum(us.values())-sum(om.values()):7}")

def mark_used(fid, fname, run=""):
    lg = ledger(); lg[fid] = dict(status="used", file=fname, date=str(datetime.date.today()), run=run)
    os.makedirs(FDIR, exist_ok=True); json.dump(lg, open(LEDGER, "w"), indent=0)

def omit(fid, why, run=""):
    if fid not in {e["id"] for e in index()}: sys.exit(f"unknown figure id {fid}")
    if len(why.strip()) < 8: sys.exit("give a reason (what the figure shows and why it is not board-relevant)")
    lg = ledger(); lg[fid] = dict(status="omitted", why=why.strip(), date=str(datetime.date.today()), run=run)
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
