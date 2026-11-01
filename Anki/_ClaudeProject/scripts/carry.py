#!/usr/bin/env python3
"""carry.py - keep later chapters' additions when an earlier chapter is rebuilt (added 2026-10-25).

Why: `upd.py build <ch>` rebuilds a note from the chapter's pre-chapter state (work/state_chNNN.json) plus the plan.
A note that a LATER chapter also updated loses that later chapter's additions on the rebuild, and the new package would
carry the reverted note. This module restores them as plain appends.

  carry.py snapshot <ch>                    before a rebuild: save the working-collection version of every note the plan touches
  carry.py compute <ch> [--from-packages]   after the rebuild: per note, the text the rebuild dropped (snapshot, or with
                                            --from-packages the newest version in Cards/packages other than this chapter's)
                                            -> work/carry_chNNN.json
  carry.py check <ch>                       after the second build: every note equals its snapshot plus this run's additions

In the plan, last line:   import carry; carry.apply(<ch>, UPD)
"""
import sys, os, re, json, sqlite3
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import upd
WORKD = f"{upd.CP}/work"
def _sf(ch, k): return f"{WORKD}/{k}_ch{ch:03d}.json"
def _touched(ch):
    st = json.load(open(_sf(ch, "state"))) if os.path.exists(_sf(ch, "state")) else {}
    w = upd.ro(upd.CKPT); gs = set(st) | {g for g, f, t in upd.chapter_notes(w, ch)}; return w, gs
def snapshot(ch):
    w, gs = _touched(ch)
    snap = {g: list(r) for g in gs for r in [w.execute("select flds, tags from notes where guid=?", (g,)).fetchone()] if r}
    json.dump(snap, open(_sf(ch, "snap"), "w")); print(f"snapshot ch{ch}: {len(snap)} notes")
def _mine(ch):
    """html added to notes by this session's block of the plan: work/mine_chNNN.json {guid: [html, ...]} written by apply_mine()"""
    return json.load(open(_sf(ch, "mine"))) if os.path.exists(_sf(ch, "mine")) else {}
def compute(ch, from_packages=False):
    w, gs = _touched(ch)
    if from_packages:
        sys.path.insert(0, WORKD); import pkgnotes
        ref = {g: [f, t] for g, (f, t, m, p) in pkgnotes.newest(sorted(gs), skip=(f"ch{ch:03d}",)).items()}
    else:
        ref = json.load(open(_sf(ch, "snap")))
    mine = _mine(ch); out = {}; bad = []
    for g, (sf, stg) in ref.items():
        r = w.execute("select flds, tags from notes where guid=?", (g,)).fetchone()
        if not r: continue
        cf, ctg = r
        if cf == sf and set(ctg.split()) == set(stg.split()): continue
        C, S = cf.split("\x1f"), sf.split("\x1f"); add = {}; sets = {}
        for k, ix in upd.FIDX.items():
            c, s = C[ix], S[ix]
            if c == s or s in c: continue
            base = c
            for h in mine.get(g, []):                      # this run's additions sit at the end of the field
                for sep in ("<br>", ""):
                    if base.endswith(sep + h): base = base[: len(base) - len(sep + h)]; break
            if s.startswith(base):
                suf = s[len(base):]
                if suf.startswith("<br>") and base.strip(): suf = suf[4:]
                if suf.strip(): add[k] = suf
            else:   # a later chapter replaced text in this field (a table retyped from the page): take the reference field whole, then this run's additions
                mh = [h for h in mine.get(g, []) if h in c and h not in s]
                sets[k] = s + ("<br>" if s.strip() and mh else "") + "<br>".join(mh); bad.append(f"{g} field {k}: replaced, not appended - set to the reference")
        T, ST = ctg.split(), stg.split(); mt = set(json.load(open(_sf(ch, "minetags"))).get(g, [])) if os.path.exists(_sf(ch, "minetags")) else set()
        ta = [x for x in ST if x not in T and not ("Needs.Figure" in x and g in mine)]
        tr = [x for x in T if x not in ST and x not in mt]
        if add or sets or ta or tr: out[g] = dict(add=add, set=sets, tags_add=ta, tags_rm=tr)
    json.dump(out, open(_sf(ch, "carry"), "w"), indent=0)
    print(f"carry ch{ch}: {len(out)} notes to restore, {len(bad)} fields taken whole"); [print("  ", b) for b in bad]
def apply(ch, UPD):
    f = _sf(ch, "carry")
    if not os.path.exists(f): return 0
    for g, d in json.load(open(f)).items():
        u = UPD.setdefault(g, {}); a = u.setdefault("add", {})
        if d.get("set"): u.setdefault("set", {}).update(d["set"]); [a.pop(k, None) for k in d["set"]]   # the reference field already holds every earlier addition
        for k, v in d["add"].items(): a[k] = (a[k] + "<br>" if a.get(k) else "") + v
        if d["tags_add"]: u["tags_add"] = list(dict.fromkeys(u.get("tags_add", []) + d["tags_add"]))
        if d["tags_rm"]: u["tags_rm"] = list(dict.fromkeys(u.get("tags_rm", []) + d["tags_rm"]))
    return len(json.load(open(f)))
def record_mine(ch, K, ASSIGN, tags_rm=()):
    """call in the plan right after this session's figrun.apply(): remembers which html this run appends, per note"""
    mine = {g: [K[k][1] for k in ks] for g, ks in ASSIGN.items()}
    json.dump(mine, open(_sf(ch, "mine"), "w"))
    json.dump({g: [t for k in ks for t in K[k][3]] for g, ks in ASSIGN.items()}, open(_sf(ch, "minetags"), "w"))
def check(ch, from_packages=False):
    w, gs = _touched(ch)
    if from_packages:
        sys.path.insert(0, WORKD); import pkgnotes
        ref = {g: [f, t] for g, (f, t, m, p) in pkgnotes.newest(sorted(gs), skip=(f"ch{ch:03d}",)).items()}
    else: ref = json.load(open(_sf(ch, "snap")))
    lost = []
    for g, (sf, stg) in ref.items():
        cf, ctg = w.execute("select flds, tags from notes where guid=?", (g,)).fetchone()
        for i, (c, s) in enumerate(zip(cf.split("\x1f"), sf.split("\x1f"))):
            if s and s.replace("<tbody>", "").replace("</tbody>", "") not in c.replace("<tbody>", "").replace("</tbody>", ""):
                # allowed: the reference text is all present, possibly with this run's additions in between
                parts = [p for p in re.split(r"<br>", s) if p.strip()]
                if not all(p in c for p in parts): lost.append(f"{g} field {i}")
        miss = set(stg.split()) - set(ctg.split())
        miss = {x for x in miss if "Needs.Figure" not in x}
        if miss: lost.append(f"{g} tags {miss}")
    print(f"check ch{ch}: {len(ref)} reference notes, {len(lost)} with text or tags missing"); [print("  ", l) for l in lost[:40]]
if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    fp = "--from-packages" in a
    {"snapshot": lambda: snapshot(int(a[1])), "compute": lambda: compute(int(a[1]), fp), "check": lambda: check(int(a[1]), fp)}[a[0]]()
