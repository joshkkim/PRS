#!/usr/bin/env python3
"""figmanifest.py - the FIGURE MANIFEST: which !Plastic Surgery notes have no image, and how much of each chapter's
figure and table scope is placed (Card Instructions section U.9).

  figmanifest.py              rebuild _ClaudeProject/FIGURE_MANIFEST.md, figures/figure_manifest.json and figures/missing/*.tsv
  figmanifest.py ch <N>       one chapter: its notes without an image, and the open figures and tables of its scope, per book
  figmanifest.py next [n]     the next n chapters to rerun (IN PROGRESS first, then PENDING; most notes without an image first within each)

A note is MISSING A FIGURE when no field holds an image. A chapter is COMPLETE only when a figure rerun (U.9) has been built
for it: every note has an image and every figure and table of the chapter's scope is on a card or omitted with a reason.
Until then every card of the chapter is treated as possibly lacking a relevant figure.
The scope of each chapter is figures/chapter_scopes.json (proposed; a rerun confirms or edits its chapter's entry),
joined with the FIGSCOPE of the chapter's plan. Reads the working collection (work/collection.anki2), which holds every
package built so far; it falls back to the user's copy when there is no working collection.
"""
import sys, os, re, json, sqlite3, datetime, collections, contextlib, io
HERE = os.path.dirname(os.path.abspath(__file__)); CP = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import figidx, tblidx
MID = figidx.MID; FDIR = f"{CP}/figures"; SCOPES = f"{FDIR}/chapter_scopes.json"; OUTJ = f"{FDIR}/figure_manifest.json"; MISS = f"{FDIR}/missing"
RX = re.compile(r"Grabbs\.Smith::Part\.[IVX]+::\((\d{3})\)_(\S+)")
# Queue order (user decision 2026-10-25): chapters IN PROGRESS are finished before a PENDING chapter is begun.
RANK = {"IN PROGRESS": 0, "PENDING": 1, "CORE DONE": 2, "COMPLETE": 3}

def strip(s):
    import html
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()
def is_ai(f): return bool(re.search(r"\[(Grabb|Janis|Michigan|Review of PRS|PRS Essentials|Neligan|Green|Op Tech|Flaps|ASPS|Hoppe)[^\]]*\]", f))

def notes():
    for p in (f"{CP}/work/collection.anki2", os.path.expanduser("~/mnt/Anki/joshkikm/collection.anki2")):
        if os.path.exists(p):
            con = sqlite3.connect(f"file:{p}?mode=ro", uri=True)
            rows = list(con.execute("select guid, flds, tags from notes where mid=? order by id", (MID,))); con.close(); return rows, p
    sys.exit("no collection found")

def plan_scope(plan):
    p = f"{CP}/chapters/plans/ch{plan:03d}.py"
    if not os.path.exists(p): return None
    m = re.search(r"^FIGSCOPE\s*=\s*(\[.*?\])", open(p, encoding="utf-8").read(), re.M | re.S)
    try: return json.loads(m.group(1).replace("'", '"')) if m else None
    except Exception: return None

def pairs_of(lst): return [tuple(x.split()[:2]) for x in lst]

def quiet(fn, *a):
    with contextlib.redirect_stdout(io.StringIO()): return fn(*a)

def collect():
    rows, src = notes(); sc = json.load(open(SCOPES))["chapters"] if os.path.exists(SCOPES) else {}
    st = json.load(open(f"{CP}/chapters/CHAPTER_STATUS.json"))["chapters"]
    fu, flg = figidx.status(); tu, tlg = tblidx.status()
    by = collections.defaultdict(list); title = {}; unfiled = []
    for g, f, t in rows:
        ms = {(m.group(1), m.group(2)) for x in t.split() for m in [RX.search(x)] if m}
        if not ms: unfiled.append((g, f, t)); continue
        for num, ti in ms: by[int(num)].append((g, f, t)); title.setdefault(int(num), ti.replace("_", " "))
    out = []
    for ch in sorted(by):
        e = sc.get(str(ch), dict(plan=ch, grabb=ch, scope=[])); plan = e.get("plan", ch); ps = plan_scope(plan)
        core = list(dict.fromkeys([f"grabb {e.get('grabb', ch)}"] + (ps or []))); full = list(dict.fromkeys(core + e.get("scope", [])))
        def fcov(lst):
            r = quiet(figidx.scope_ids, pairs_of(lst)); return r, [x for x in r if x["id"] not in fu and x["id"] not in flg]
        tl = [x for x in full if not x.startswith("netter")]
        frows, fopen = fcov(full); crows, copen = fcov(core)
        trows = quiet(tblidx.scope_ids, pairs_of(tl)); topen = [x for x in trows if x["id"] not in tu and x["id"] not in tlg]
        ns = by[ch]; bare = [(g, f, t) for g, f, t in ns if "<img" not in f]
        ur = (st.get(str(plan)) or st.get(f"{plan:02d}") or {}).get("update_run", {})
        if ps is not None and not bare and not copen: status = "COMPLETE" if not fopen and not topen else "CORE DONE"
        elif ps is not None: status = "IN PROGRESS"
        else: status = "PENDING"
        out.append(dict(ch=ch, plan=plan, title=title[ch], notes=len(ns), bare=len(bare), with_image=len(ns) - len(bare), hand_bare=sum(not is_ai(f) for g, f, t in bare),
                        status=status, rerun_date=ur.get("date", "") if ps is not None else "", core=core, scope=full,
                        fig_total=len(frows), fig_open=len(fopen), fig_omitted=sum(x["id"] in flg and x["id"] not in fu for x in frows), fig_used=sum(x["id"] in fu for x in frows),
                        fig_open_by_book=dict(collections.Counter(x["book"] for x in fopen)), core_open=len(copen),
                        tbl_total=len(trows), tbl_open=len(topen), tbl_open_ids=[x["id"] for x in topen],
                        bare_notes=[dict(guid=g, kind="A" if is_ai(f) else "H", tables=len(re.findall("<table", f)), stem=strip(f.split("\x1f")[0])[:160]) for g, f, t in bare],
                        open_figs=[dict(id=x["id"], page=x["page"], cap=x["cap"][:110]) for x in fopen]))
    ub = [(g, f, t) for g, f, t in unfiled if "<img" not in f]
    rev = {s: int(k) for k, e in sc.items() for s in e.get("scope", [])}; NS = {"Janis": "janis", "Michigan.Manuel": "michigan", "Greens": "greens", "Review.of.PRS": "review_prs", "PRS.Essentials": "prs_essentials"}
    def home(t):
        for x in t.split():
            m = re.match(r"!!PSU::Resources::([^:]+)::(?:Part\.[IVX]+::)?\((\d+)\)_", x)
            if m and m.group(1) in NS and f"{NS[m.group(1)]} {int(m.group(2))}" in rev: return rev[f"{NS[m.group(1)]} {int(m.group(2))}"]
        return None
    grp = collections.Counter(); hm = {}
    for g, f, t in ub:
        k = next((re.sub(r"^!!PSU::(Resources::)?", "", x) for x in t.split() if x.startswith("!!PSU::Resources::")), None) or next((x for x in t.split() if x.startswith("!!PSU::")), "(no !!PSU tag)")
        grp[k] += 1; hm[g] = home(t); hm.setdefault("k:" + k, hm[g])
    for c in out: c["unfiled_bare"] = sum(1 for g, f, t in ub if hm[g] == c["ch"])
    return dict(source=src, generated=f"{datetime.datetime.now():%Y-%m-%d %H:%M}", total=len(rows), total_bare=sum("<img" not in f for g, f, t in rows), chapters=out,
                unfiled=dict(notes=len(unfiled), bare=len(ub), groups=[(k, n, hm.get("k:" + k)) for k, n in grp.most_common()], bare_notes=[dict(guid=g, kind="A" if is_ai(f) else "H", home=hm[g] or "", tags=" ".join(x for x in t.split() if x.startswith("!!PSU::"))[:200], stem=strip(f.split("\x1f")[0])[:160]) for g, f, t in ub]))

def build(verbose=True):
    d = collect(); os.makedirs(MISS, exist_ok=True)
    for f in os.listdir(MISS):
        if f.endswith(".tsv"): open(f"{MISS}/{f}", "w").close()          # emptied, then rewritten (the device shell cannot delete)
    for c in d["chapters"]:
        with open(f"{MISS}/ch{c['ch']:03d}.tsv", "w", encoding="utf-8") as fh:
            fh.write("guid\tkind\ttables\tstem\n")
            for n in c["bare_notes"]: fh.write(f"{n['guid']}\t{n['kind']}\t{n['tables']}\t{n['stem']}\n")
            fh.write("\n# open figures of the chapter scope\nfigure_id\tpdf_page\tcaption\n")
            for x in c["open_figs"]: fh.write(f"{x['id']}\t{x['page']}\t{x['cap']}\n")
            for x in c["tbl_open_ids"]: fh.write(f"{x}\t\t(table)\n")
    with open(f"{MISS}/unfiled.tsv", "w", encoding="utf-8") as fh:
        fh.write("guid\tkind\tsuggested_chapter\ttags\tstem\n")
        for n in d["unfiled"]["bare_notes"]: fh.write(f"{n['guid']}\t{n['kind']}\t{n['home']}\t{n['tags']}\t{n['stem']}\n")
    slim = dict(d); slim["chapters"] = [{k: v for k, v in c.items() if k not in ("bare_notes", "open_figs")} for c in d["chapters"]]; slim["unfiled"] = {k: v for k, v in d["unfiled"].items() if k != "bare_notes"}
    json.dump(slim, open(OUTJ, "w"), indent=1)
    ch = d["chapters"]; done = [c for c in ch if c["status"] in ("COMPLETE", "CORE DONE")]
    BK = [("grabb9", "Grabb"), ("janis3", "Janis"), ("michigan2", "Mich"), ("neligan", "Neligan"), ("greens8", "Green's"), ("optech3", "OpTech"), ("flaps2", "Flaps"), ("other", "Other")]
    def bybook(c):
        o = collections.Counter()
        for b, n in c["fig_open_by_book"].items():
            k = "neligan" if b.startswith("neligan") else b if b in dict(BK) else "other"; o[k] += n
        return o
    L = ["# Figure manifest", "",
         f"_Regenerated {d['generated']} by `scripts/figmanifest.py` from the working collection. It is rebuilt after every `upd.py build`._", "",
         f"**{d['total_bare']} of {d['total']} !Plastic Surgery notes have no image.** {sum(c['bare'] for c in ch)} of them sit in the {len(ch)} Grabb chapters below (a note tagged to two chapters is counted in both), {d['unfiled']['bare']} carry no Grabb chapter tag.",
         f"Figure reruns built: {len(done)} of {len(ch)} chapters ({', '.join(str(c['ch']) for c in done) or 'none'}).", "",
         "## What counts as missing", "",
         "- **No image:** no field of the note holds an image. These are counted and listed by GUID in `figures/missing/chNNN.tsv`.",
         "- **Not comprehensive:** a note that has an image may still lack figures or tables that are relevant to it. That cannot be read off the note. It is settled per chapter by a figure rerun, which places every figure and table of the chapter's scope on every card it is relevant to. Until a chapter's status is COMPLETE or CORE DONE, treat all of its cards as possibly lacking a relevant figure.",
         "- **Open figures and tables** are the numbered figures and tables of the chapter's scope that are on no card and have not been omitted with a reason. The scope is the Grabb chapter plus the chapters of the other books listed in `figures/chapter_scopes.json`. That list is a proposal: a rerun confirms or edits it first.", "",
         "## How to run one chapter", "",
         "Say **`/anki-update figures 17`** (or \"figure rerun for chapter 17\"). One chapter per run is the safe unit. The run follows Card Instructions section U.9: figures and tables only, no new cards, no Text or Extra change, one package in `Cards/packages/`, and this manifest is ticked off by the build.",
         "`/anki-update figures` with no number takes the next chapter in the order of the table below: chapters IN PROGRESS are finished before a PENDING chapter is begun. `/anki-update figures 17 core` limits the run to Grabb, Janis and Michigan.", "",
         "## Chapters, most notes without an image first", "",
         "| Ch | Chapter | Status | Notes | No image | Hand-written of those | Scope figures | On a card | Open | Open tables | Open by book |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for c in sorted(ch, key=lambda c: (RANK[c["status"]], -c["bare"], -c["fig_open"])):
        bb = bybook(c); bbs = ", ".join(f"{lab} {bb[k]}" for k, lab in BK if bb[k])
        pl = f" (plan ch{c['plan']:03d})" if c["plan"] != c["ch"] else ""
        L.append(f"| {c['ch']}{pl} | {c['title'][:52]} | {c['status']}{' ' + c['rerun_date'] if c['rerun_date'] else ''} | {c['notes']} | {c['bare']} | {c['hand_bare']} | {c['fig_total']} | {c['fig_used']} | {c['fig_open']} | {c['tbl_open']} of {c['tbl_total']} | {bbs} |")
    L += ["", f"Totals: {sum(c['notes'] for c in ch)} chapter notes, {sum(c['bare'] for c in ch)} without an image, {sum(c['fig_open'] for c in ch)} open figures and {sum(c['tbl_open'] for c in ch)} open tables across all scopes.", "",
          "Status: PENDING = no figure rerun yet. IN PROGRESS = a rerun plan exists but a note has no image or a core figure is open. CORE DONE = every note has an image and the scope the rerun declared is closed, with figures of the wider proposed scope still open. COMPLETE = nothing open.", "",
          "## Notes with no Grabb chapter tag", "",
          f"{d['unfiled']['notes']} notes, {d['unfiled']['bare']} without an image (`figures/missing/unfiled.tsv`). A chapter rerun reaches them only if it lists them: the rerun of the chapter shown after the arrow takes them in (its scope holds that book chapter). Groups by first resource tag:", ""]
    for k, n, h in d["unfiled"]["groups"][:40]: L.append(f"- {n}: `{k}`" + (f" -> rerun with chapter {h}" if h else " -> no chapter in the scope map"))
    L += ["", "## Scope of each chapter", ""]
    for c in sorted(ch, key=lambda c: c["ch"]): L.append(f"- **{c['ch']} {c['title']}**: {', '.join(c['scope'])}")
    open(f"{CP}/FIGURE_MANIFEST.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    if verbose: print(f"FIGURE_MANIFEST.md: {d['total_bare']} of {d['total']} notes without an image | chapters {len(ch)} | reruns built {len(done)}")
    return d

def chapter_detail(n):
    d = collect(); c = next((c for c in d["chapters"] if c["ch"] == n or c["plan"] == n), None)
    if not c: sys.exit(f"no notes tagged to chapter {n}")
    print(f"\n# chapter {c['ch']} {c['title']} | {c['status']} | notes {c['notes']} | no image {c['bare']} | scope figures {c['fig_total']}, open {c['fig_open']} | tables open {c['tbl_open']} of {c['tbl_total']}")
    print("scope:", ", ".join(c["scope"]))
    cur = None
    for x in c["open_figs"]:
        b = ":".join(x["id"].split(":")[:2])
        if b != cur: cur = b; print(f"## {b}")
        print(f"  {x['id']}\tp{x['page']}\t{x['cap']}")
    for t in c["tbl_open_ids"]: print("  table", t)

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: build()
    elif a[0] == "ch":
        d = collect(); c = next((c for c in d["chapters"] if c["ch"] == int(a[1]) or c["plan"] == int(a[1])), None)
        if not c: sys.exit("no such chapter")
        print(f"# notes without an image: {c['bare']} of {c['notes']} (plus {c.get('unfiled_bare', 0)} notes with no Grabb tag that belong with this chapter: figures/missing/unfiled.tsv, suggested_chapter {c['ch']})")
        for n in c["bare_notes"]: print(f"{n['guid']}\t{n['kind']}\t{n['stem']}")
        chapter_detail(int(a[1]))
    elif a[0] == "next":
        d = collect(); k = int(a[1]) if len(a) > 1 else 5
        for c in sorted([c for c in d["chapters"] if c["status"] in ("PENDING", "IN PROGRESS")], key=lambda c: (RANK[c["status"]], -c["bare"], -c["fig_open"]))[:k]:
            print(f"{c['ch']}\t{c['title'][:50]}\tno image {c['bare']} of {c['notes']}\topen figures {c['fig_open']}\topen tables {c['tbl_open']}")
    else: sys.exit(__doc__)
