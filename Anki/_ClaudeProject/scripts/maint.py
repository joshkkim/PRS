#!/usr/bin/env python3
"""maint.py - 2026-10-31 collection maintenance run (resumable; see _ClaudeProject/MAINTENANCE_2026-10-31.md).

  maint.py s2            manifest verification -> maintenance/S2_manifest_verification.{md,json}
Run from anywhere in the device shell; reads joshkikm/collection.anki2 (user copy, read-only) and work/collection.anki2.
"""
import sys, os, re, json, glob, sqlite3, datetime, collections, html
ROOT = os.path.expanduser("~/mnt/Anki"); CP = f"{ROOT}/_ClaudeProject"; OUT = f"{CP}/maintenance"
BASE = f"{ROOT}/joshkikm/collection.anki2"; CKPT = f"{CP}/work/collection.anki2"
MID = 1743885539698; DID = 1730238700099
def strip(s): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()
def ro(p): return sqlite3.connect(f"file:{p}?mode=ro&immutable=1", uri=True)
def notes(p):
    c = ro(p); return {g: dict(id=i, flds=f, tags=t.split(), mod=m) for i, g, f, t, m in c.execute("select id,guid,flds,tags,mod from notes where mid=?", (MID,))}
def gch(tags):
    s = set()
    for x in tags:
        if "Grabbs.Smith::" in x:
            m = re.search(r"\((\d{1,3})\)", x)
            if m: s.add(int(m.group(1)))
    return s
def status():
    return json.load(open(f"{CP}/chapters/CHAPTER_STATUS.json"))["chapters"]
def st_entry(st, ch): return st.get(str(ch)) or st.get(f"{ch:02d}") or {}

def s2():
    U = notes(BASE); W = notes(CKPT); st = status()
    QUEUE = [10,1,2,5,6,7,8,11,12,19,21,22,26,35,63,66,67,68,71,75,105,108,110,112,3,4,9,17,49,62,72,78,80,86,87,92,109,88]
    rows = []; detail = {}
    for ch in QUEUE + [113]:   # 113: has a recorded run but was missing from the manifest
        fch = 21 if ch == 12 else ch   # ch 12 cards were merged into the ch 21 run
        u = st_entry(st, ch).get("update_run", {})
        newg = set(json.load(open(f))
                   .values()) if os.path.exists(f := f"{CP}/chapters/plans/ch{fch:03d}_guids.json") else set()
        touched = set(); pre = {}
        for sf in sorted(glob.glob(f"{CP}/work/state_ch{fch:03d}*.json")):
            d = json.load(open(sf)); touched |= set(d)
            if os.path.basename(sf) == f"state_ch{fch:03d}.json": pre = d
        log = f"{CP}/updates/ch{fch:03d}_changes.md"; arch = f"{CP}/updates/_archive/ch{fch:03d}_changes.md"
        lp = log if os.path.exists(log) else arch if os.path.exists(arch) else None
        built = datetime.datetime.utcfromtimestamp(os.path.getmtime(lp)) if lp else None
        tchap = 21 if ch == 12 else ch
        members = [g for g, n in U.items() if ch in gch(n["tags"])]
        rev, unrev = [], []
        for g in members:
            created = datetime.datetime.utcfromtimestamp(U[g]["id"] / 1000)
            if g in newg or g in touched or (built and created < built): rev.append(g)
            else: unrev.append(g)
        # import status of this chapter's own work
        miss_new = sorted(g for g in newg if g not in U)
        upd_state = collections.Counter()
        for g in touched:
            if g not in U: upd_state["absent_in_user"] += 1; continue
            if g in W and U[g]["flds"] == W[g]["flds"] and U[g]["tags"] == W[g]["tags"]: upd_state["current"] += 1
            elif g in pre and U[g]["flds"] == pre[g][0] and U[g]["tags"] == pre[g][1].split(): upd_state["pre_chapter_state"] += 1
            else: upd_state["differs"] += 1
        imported = not miss_new and upd_state["pre_chapter_state"] == 0
        verified = imported and not unrev and u.get("status", "").startswith(("DONE", "MERGED"))
        rows.append(dict(ch=ch, status=u.get("status", "?"), date=u.get("date", ""), tagged=len(members), reviewed=len(rev), unreviewed=len(unrev),
                         new_planned=len(newg), new_missing=len(miss_new), touched=len(touched), upd_state=dict(upd_state), imported=imported, verified=verified))
        detail[ch] = dict(unreviewed=[(g, strip(U[g]["flds"].split("\x1f")[0])[:140], str(datetime.datetime.utcfromtimestamp(U[g]["id"]/1000))[:16]) for g in unrev],
                          new_missing=miss_new[:50], differs=[g for g in touched if g in U and g in W and U[g]["flds"] != W[g]["flds"]][:50])
    # chapters with cards that are not in the manifest
    allch = collections.Counter(c for n in U.values() for c in gch(n["tags"]))
    extra = sorted(c for c in allch if c not in QUEUE + [113])
    json.dump(dict(rows=rows, detail=detail, extra={c: allch[c] for c in extra}, user_only=sorted(set(U) - set(W)), work_only=sorted(set(W) - set(U))),
              open(f"{OUT}/S2_manifest_verification.json", "w"), indent=1)
    for r in rows: print(r)
    print("not in manifest:", {c: allch[c] for c in extra})
    print("user-only notes:", len(set(U) - set(W)), "work-only:", len(set(W) - set(U)))


def plan_sets():
    """guid -> set of chapters whose run created or changed the note"""
    m = collections.defaultdict(set)
    for f in glob.glob(f"{CP}/chapters/plans/ch*_guids.json"):
        ch = int(re.search(r"ch(\d+)_guids", f).group(1))
        try:
            for g in json.load(open(f)).values(): m[g].add(ch)
        except Exception: pass
    for f in glob.glob(f"{CP}/work/state_ch*.json"):
        ch = int(re.search(r"state_ch(\d+)", f).group(1))
        for g in json.load(open(f)): m[g].add(ch)
    return m

def s3_features():
    U = notes(BASE); c = ro(BASE)
    decks = {i: n.replace("\x1f", "::") for i, n in c.execute("select id,name from decks")}
    ndeck = collections.defaultdict(collections.Counter)
    for nid, did, odid in c.execute("select nid,did,odid from cards"): ndeck[nid][decks.get(odid or did, "?")] += 1
    P = plan_sets(); rows = []
    for g, n in U.items():
        if gch(n["tags"]): continue
        F = n["flds"].split("\x1f")
        res = " | ".join(re.sub(r"<img[^>]*>", "[img]", strip(F[i]))[:160] for i in (4, 5, 6, 8) if F[i].strip())
        rows.append(dict(guid=g, plan=sorted(P.get(g, [])), deck=ndeck[n["id"]].most_common(1)[0][0] if ndeck[n["id"]] else "",
                         tags=[x.replace("!!PSU::", "").replace("Resources::", "") for x in n["tags"]], text=strip(F[0]), extra=strip(F[1])[:200], res=res[:400],
                         created=str(datetime.datetime.utcfromtimestamp(n["id"] / 1000))[:10]))
    json.dump(rows, open(f"{OUT}/S3_features.json", "w"), indent=0)
    print(len(rows), "untagged;", sum(1 for r in rows if r["plan"]), "touched by a chapter run")
    print(collections.Counter(r["deck"] for r in rows).most_common(40))
    print(collections.Counter(tuple(r["plan"]) for r in rows if r["plan"]).most_common(20))


S3_OVERRIDE = {   # untagged notes touched by more than one run, or by a run whose chapter is not the note's topic (read 2026-10-31)
    "x*V3>Z71Ef": (2, "smoking cessation before elective surgery: wound healing (touched by 2 and 75)"),
    "tR(H10i-N!": (6, "Integra bilayer: skin substitutes (touched by 2 and 6)"),
    "vu3b$qPH-*": (4, "angiosome definition: flap design (touched by 4 and 108)"),
    "yo=M+0*V)J": (4, "direct cutaneous vessels, Janis 4 basics of flaps (touched only by the 108 figure rerun)"),
    "osR1lxZ?pY": (4, "septocutaneous perforators, Janis 4 (touched only by the 108 figure rerun)"),
    "IL.z/PR4MB": (4, "musculocutaneous perforators, Janis 4 (touched only by the 108 figure rerun)"),
    "Qmg35xZkm/": (17, "malignant degeneration of burn scars, Janis 20 skin cancer (touched by 17 and 19)"),
}
S3_JANIS = {1: 2, 3: 1, 4: 4, 5: 4, 6: 10, 10: 2, 54: 63, 81: 78, 96: 17}   # Janis chapter -> Grabb chapter (section 12 crosswalk; 81 and 96 checked in Grabb text)
S3_GUID = {"ow&*L/O!lo": (40, "modiolus anatomy: Grabb 40 p.1395"), "e2d5G+fI}6": (109, "rectus abdominis tendinous intersections: abdominal wall anatomy"),
           "L00/IWD%$?": (108, "manubriosternal joint (sternal angle): chest wall and sternum")}
INSTR_TAG = "!!PSU::Topics::Surgical.Instruments"

def grabb_tag_for(ch, U=None):
    U = U or notes(BASE); cnt = collections.Counter()
    for n in U.values():
        for x in n["tags"]:
            if re.search(rf"Grabbs\.Smith::Part\.[IVX]+::\({ch:03d}\)_", x): cnt[x] += 1
    if cnt: return cnt.most_common(1)[0][0]
    e = json.load(open(f"{CP}/grabb_toc.json"))[str(ch)]
    t = re.sub(r"[^A-Za-z0-9\- ]", "", re.sub(r"[:,;()—–]", " ", e["title"]))
    return f"!!PSU::Resources::Grabbs.Smith::Part.{e['part']}::({ch:03d})_" + "_".join(t.split())

def s3_assign():
    R = json.load(open(f"{OUT}/S3_features.json")); U = notes(BASE); out = []
    for r in R:
        g = r["guid"]; ch = None; basis = ""
        if g in S3_OVERRIDE: ch, basis = S3_OVERRIDE[g][0], "updated note, read: " + S3_OVERRIDE[g][1]
        elif len(r["plan"]) == 1: ch, basis = r["plan"][0], f"updated by the ch {r['plan'][0]} run (not re-reviewed)"
        elif g in S3_GUID: ch, basis = S3_GUID[g][0], "read: " + S3_GUID[g][1]
        else:
            js = sorted({int(m.group(1)) for t in r["tags"] for m in [re.match(r"Janis::Part\.[IVX]+::\((\d+)\)", t)] if m})
            gs = sorted({S3_JANIS[j] for j in js if j in S3_JANIS})
            if len(gs) == 1: ch, basis = gs[0], f"read; Janis {', '.join(map(str, js))} -> Grabb {gs[0]} (crosswalk)"
            elif not r["tags"] and r["text"].startswith("{{c1::") and r["text"].count("{{c") == 1: ch, basis = None, "surgical instrument card: no Grabb chapter covers instruments"
            else: ch, basis = None, "UNRESOLVED"
        out.append(dict(guid=g, ch=ch, basis=basis, text=r["text"][:160]))
    chs = sorted({o["ch"] for o in out if o["ch"]}); tagmap = {c: grabb_tag_for(c, U) for c in chs}
    for o in out: o["tag"] = tagmap[o["ch"]] if o["ch"] else INSTR_TAG if o["basis"].startswith("surgical") else ""
    json.dump(out, open(f"{OUT}/S3_untagged_assignments.json", "w"), indent=0)
    with open(f"{OUT}/S3_untagged_assignments.tsv", "w") as fh:
        fh.write("guid\tgrabb_ch\ttag_added\tbasis\tstem\n")
        for o in sorted(out, key=lambda o: (o["ch"] or 999, o["guid"])): fh.write(f"{o['guid']}\t{o['ch'] or ''}\t{o['tag']}\t{o['basis']}\t{o['text']}\n")
    print(collections.Counter(o["ch"] for o in out)); print([o for o in out if o["basis"] == "UNRESOLVED"])
    for c in chs: print(c, tagmap[c])


def _chtext(book, key):
    sys.path.insert(0, f"{CP}/scripts"); import texts, io, contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        try: texts.main(["chapter", book, str(key), "--body"]) if hasattr(texts, "main") else None
        except SystemExit: pass
    return buf.getvalue()

def _pages(slug, a, b):
    p = os.path.expanduser(f"~/mnt/Texts/_work/{slug}.txt"); txt = open(p, encoding="utf-8", errors="ignore").read()
    parts = re.split(r"<<p\.(\d+)>>", txt); out = []
    for i in range(1, len(parts), 2):
        if a <= int(parts[i]) <= b: out.append(parts[i + 1])
    return " ".join(out)

def s3b_sim():
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity
    G = json.load(open(f"{CP}/grabb_toc.json")); N = json.load(open(f"{CP}/neligan_toc.json"))
    gk = sorted(G, key=int); nk = list(N)
    gt = [_pages("grabb9", G[k]["start"], G[k]["end"]) for k in gk]
    nt = [_pages(N[k]["book"], N[k]["start"], N[k]["end"]) for k in nk]
    v = TfidfVectorizer(stop_words="english", max_df=0.5, min_df=2, sublinear_tf=True, token_pattern=r"(?u)\b[a-zA-Z][a-zA-Z]{2,}\b")
    X = v.fit_transform(gt + nt); S = cosine_similarity(X[len(gt):], X[:len(gt)])
    res = {}
    for i, k in enumerate(nk):
        order = S[i].argsort()[::-1][:4]
        res[k] = [(int(gk[j]), round(float(S[i][j]), 3)) for j in order]
    json.dump(res, open(f"{OUT}/S3b_sim.json", "w"), indent=0)
    for k in nk:
        print(f"{k:9} {N[k]['title'][:55]:55} -> " + "  ".join(f"{g}:{G[str(g)]['title'][:22]}({s})" for g, s in res[k][:3]))


# ---------------- S3b Neligan ----------------
NEL_MANUAL = {   # Neligan 5e chapter -> Grabb 9e chapters (primary first); set by hand 2026-10-31 from titles, text similarity and Grabb text checks
 "V1-1":[1],"V1-2":[1],"V1-3":[14],"V1-4":[14],"V1-5":[14],"V1-6":[15],"V1-7":[1],"V1-8":[5],"V1-9":[13],"V1-11":[15,16],"V1-12":[15],"V1-13":[15],
 "V1-14":[36,65],"V1-18":[12],"V1-27":[20],"V1-28":[112,70],"V1-31":[12],"V1-32":[5],"V1-33":[15],"V1-34":[5],"V1-35":[15],"V1-36":[46],"V1-37":[14],
 "V1-38":[14],"V1-39":[115,114,44],
 "V2-1":[14],"V2-2":[14],"V2-3":[13],"V2-7":[46],"V2-8.1":[46],"V2-8.2":[47],"V2-8.3":[48],"V2-8.5":[46],"V2-8.6":[47],
 **{f"V2-9.{i}":[53] for i in range(1,13)},"V2-9.13":[58],"V2-9.14":[44],"V2-10":[50],"V2-11":[50],"V2-12":[50],"V2-13":[51],"V2-14":[51],"V2-15":[51],
 "V2-17":[55],"V2-18":[55],"V2-19":[55],"V2-20":[55],"V2-21":[54],"V2-22":[55],"V2-23":[57,56],"V2-24":[60],"V2-30":[76],"V2-35.1":[61],"V2-35.2":[61],
 "V2-35.3":[61],"V2-36":[77],"V2-37":[76],"V2-38":[74],"V2-40":[59],
 "V3-2":[37],"V3-3":[39],"V3-4":[31],"V3-5":[35],"V3-6.1":[29],"V3-6.2":[29],"V3-6.3":[42],"V3-7":[36],"V3-8":[36],"V3-9":[43],"V3-10":[40,39],"V3-11":[40],
 "V3-12":[42,43],"V3-13":[43],"V3-14":[39],"V3-15":[41],"V3-16":[45],"V3-17":[44],"V3-18":[23],"V3-23":[30],"V3-24":[30],"V3-26":[28],"V3-27":[33],
 "V3-28":[33,22],"V3-29":[33,30],"V3-31":[25],"V3-32":[108,73],"V3-33":[33],
 "V4-3.1":[112,70],"V4-3.2":[112,70],"V4-3.3":[112,70],"V4-3.4":[112,70],"V4-3.5":[112,70],"V4-3.6":[112,70],"V4-14.1":[115],"V4-14.2":[115],"V4-14.3":[115],
 "V4-14.4":[114,44],"V4-15":[111],"V4-17":[111],
 "V5-15":[64],"V5-16":[114],"V5-44":[69],"V5-45":[69],"V5-46":[69],"V5-47":[70],"V5-48":[67,66],
 "V6-6":[81],"V6-9":[89],"V6-10":[90],"V6-11":[96],"V6-12":[95],"V6-13":[97],"V6-14":[97],"V6-16":[99],"V6-17":[98],"V6-18":[106],"V6-20":[91],"V6-21":[82],
 "V6-23":[84,34],"V6-24":[85],"V6-26":[83],"V6-27":[84,83,41],"V6-28":[100],"V6-29":[85],"V6-30":[93],"V6-32":[103],"V6-33":[103],"V6-34":[103],"V6-35":[103],
 "V6-36":[103],"V6-37":[103,25],"V6-38":[103],"V6-39":[103],"V6-41":[5],"V6-43":[89,90],
}
NEL_SECONDARY = {"V1-19":[12],"V1-20":[12,107],"V4-18":[18],"V4-19":[101],"V4-21":[18],"V5-6":[74],"V5-11":[65],"V5-4":[71],"V6-5":[79],"V6-7":[93],
                 "V6-8":[88,94],"V6-40":[104],"V1-24":[7],"V4-12":[7],"V1-21":[83]}
NEL_NONE = {"V3-34": "conjoined twins: not covered in Grabb 9e", "V6-42": "aesthetic hand surgery: not covered in Grabb 9e"}
ROMAN = {1:"I",2:"II",3:"III",4:"IV",5:"V",6:"VI"}
GRABB_ALIAS = {12: 21}   # cards tagged (012) are the 8th-edition laser chapter, merged into 9e ch 21

def nel_crosswalk():
    N = json.load(open(f"{CP}/neligan_toc.json")); sc = json.load(open(f"{CP}/figures/chapter_scopes.json"))["chapters"]
    scope_owner = {}
    for g, e in sc.items():
        for x in e["scope"]:
            if x.startswith("neligan "): scope_owner[x.split()[1]] = int(g)
    cw = {}
    for k in N:
        prim = [scope_owner[k]] if k in scope_owner else []
        lst = prim + [g for g in NEL_MANUAL.get(k, []) if g not in prim] + [g for g in NEL_SECONDARY.get(k, []) if g not in prim]
        cw[k] = dict(title=N[k]["title"], grabb=lst, scope_owner=scope_owner.get(k), none=NEL_NONE.get(k, ""))
    return cw

def nel_tag(k, N=None):
    """current standard (v16 section 5.2); the first-package spelling is nel_tag_v1"""
    sys.path.insert(0, f"{CP}/scripts"); import tagnames as TN
    return TN.neligan_tag(k)

def nel_tag_v1(k, N=None):
    N = N or json.load(open(f"{CP}/neligan_toc.json")); v, c = k[1:].split("-", 1)
    a, _, b = c.partition("."); num = f"{int(a):03d}" + (f".{b}" if b else "")
    t = re.sub(r"^Editors[’'] perspective:\s*", "Editors_perspective ", N[k]["title"])
    t = re.sub(r"[^A-Za-z0-9\- ]", "", re.sub(r"[:,;()—–’'/]", " ", t)); t = "_".join(t.split())[:70].rstrip("_")
    return f"!!PSU::Resources::Neligan::Volume.{ROMAN[int(v)]}::({num})_{t}"

def s3b_tags():
    """decide Neligan tags for every !Plastic Surgery note -> maintenance/S3b_neligan_tags.json"""
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity
    N = json.load(open(f"{CP}/neligan_toc.json")); cw = nel_crosswalk(); U = notes(BASE)
    S3 = {a["guid"]: a["ch"] for a in json.load(open(f"{OUT}/S3_untagged_assignments.json")) if a["ch"]}
    sim = json.load(open(f"{OUT}/S3b_sim.json"))
    by_g = collections.defaultdict(list)
    for k, e in cw.items():
        for g in e["grabb"]: by_g[g].append(k)
    keys = list(N); ktext = [_pages(N[k]["book"], N[k]["start"], N[k]["end"]) for k in keys]
    vec = TfidfVectorizer(stop_words="english", max_df=0.5, min_df=2, sublinear_tf=True, token_pattern=r"(?u)\b[a-zA-Z][a-zA-Z]{2,}\b")
    KX = vec.fit_transform(ktext); kidx = {k: i for i, k in enumerate(keys)}
    # primary Neligan chapter of each Grabb chapter: the mapped chapter whose text is most like the Grabb chapter
    prim = {g: max(ks, key=lambda k: dict(sim[k]).get(g, 0) if isinstance(sim[k][0], list) else 0) for g, ks in by_g.items()}
    figch = {}
    for f in json.load(open(f"{CP}/figures/figure_index.json")):
        if f["book"].startswith("neligan"): figch[(f["book"][-1], f["fig"])] = f["ch"]
    out = {}; texts_ = []; gl = []
    for g, n in U.items():
        F = n["flds"].split("\x1f")
        chs = {GRABB_ALIAS.get(c, c) for c in gch(n["tags"])} | ({S3[g]} if g in S3 else set())
        onnote = set(re.findall(r"Neligan_V\d_ch(V\d-[\d.]+?)_fig", n["flds"]))
        for v, fg in re.findall(r"Neligan V(\d) Figure (\d+(?:\.\d+)+)", strip(n["flds"])):
            if (v, fg) in figch: onnote.add(figch[(v, fg)])
        for v, ch_ in re.findall(r"\[Neligan V(\d) Ch\.? ?([\d.]+)\]", n["flds"]):
            if f"V{v}-{ch_}" in N: onnote.add(f"V{v}-{ch_}")
        onnote = {k for k in onnote if k in N}
        cands = sorted({k for c in chs for k in by_g.get(c, [])})
        out[g] = dict(chs=sorted(chs), cands=cands, onnote=sorted(onnote)); texts_.append(strip(" ".join(F[i] for i in (0, 1, 4, 5, 6, 7, 8)))); gl.append(g)
    NX = vec.transform(texts_)
    for i, g in enumerate(gl):
        o = out[g]; cands = o["cands"]; pick = set(o["onnote"]); basis = []
        if o["onnote"]: basis.append("Neligan text or figure on the note")
        if len(cands) == 1: pick.add(cands[0]); basis.append("only Neligan chapter for its Grabb chapter")
        elif cands:
            sc = cosine_similarity(NX[i], KX[[kidx[k] for k in cands]])[0]; order = sc.argsort()[::-1]
            top = sc[order[0]]; second = sc[order[1]] if len(order) > 1 else 0
            if top >= 0.06 and top >= 1.25 * second:
                pick.add(cands[order[0]]); basis.append(f"best text match {top:.2f} (next {second:.2f})")
            elif top >= 0.06:
                pick |= {cands[order[0]], cands[order[1]]}; basis.append(f"two close text matches {top:.2f}/{second:.2f}")
            else:
                ps = {prim[c] for c in o["chs"] if c in prim}; pick |= ps; basis.append("weak text match: primary Neligan chapter of its Grabb chapter")
        elif not o["chs"]: basis.append("no Grabb chapter")
        else: basis.append("Grabb chapter has no Neligan counterpart")
        o["pick"] = sorted(pick); o["basis"] = "; ".join(basis); o["tags"] = [nel_tag(k, N) for k in sorted(pick)]
    json.dump(dict(crosswalk=cw, primary=prim, notes=out), open(f"{OUT}/S3b_neligan_tags.json", "w"), indent=0)
    c = collections.Counter(len(o["pick"]) for o in out.values()); print("tags per note:", sorted(c.items()))
    print(collections.Counter(o["basis"].split(" ")[0] + " " + o["basis"].split(" ")[1] for o in out.values()).most_common(12))
    print("no tag:", collections.Counter(tuple(o["chs"]) for o in out.values() if not o["pick"]).most_common(20))


def s3b_docs(apply_scopes="no"):
    sys.path.insert(0, f"{CP}/scripts"); import figidx, tblidx, io, contextlib
    N = json.load(open(f"{CP}/neligan_toc.json")); G = json.load(open(f"{CP}/grabb_toc.json"))
    D = json.load(open(f"{OUT}/S3b_neligan_tags.json")); cw = D["crosswalk"]; NT = D["notes"]
    with contextlib.redirect_stdout(io.StringIO()):
        fu, flg = figidx.status(); tu, tlg = tblidx.status()
    FI = [f for f in figidx.index() if f["book"].startswith("neligan")]
    TI = [t for t in json.load(open(f"{CP}/figures/table_index.json")) if t["book"].startswith("neligan")]
    fby = collections.defaultdict(list); tby = collections.defaultdict(list)
    for f in FI: fby[f["ch"]].append(f)
    for t in TI: tby[t["ch"]].append(t)
    def fst(fid): return "on a card" if fid in fu else "omitted" if fid in flg else "open"
    tagged = collections.Counter(k for o in NT.values() for k in o["pick"])
    carded = collections.Counter(c for o in NT.values() for c in o["chs"])
    # ---- scope map: every Neligan chapter gets one home Grabb chapter among the carded ones
    SP = f"{CP}/figures/chapter_scopes.json"; sc = json.load(open(SP)); added = collections.defaultdict(list)
    owned = {x.split()[1] for e in sc["chapters"].values() for x in e["scope"] if x.startswith("neligan ")}
    for k, e in cw.items():
        if k in owned: continue
        home = next((g for g in e["grabb"] if carded.get(g)), None)
        if home: added[home].append(k)
    if apply_scopes == "yes":
        for g, ks in added.items():
            ent = sc["chapters"].setdefault(str(g), dict(plan=g, grabb=g, scope=[]))
            ent["scope"] += [f"neligan {k}" for k in ks if f"neligan {k}" not in ent["scope"]]
            ent["note"] = (ent.get("note", "") + " " if ent.get("note") else "") + f"2026-10-31: Neligan {', '.join(ks)} added from the Grabb-Neligan crosswalk (NELIGAN_CROSSWALK.md)."
        json.dump(sc, open(SP, "w"), indent=1)
    home_of = {x.split()[1]: int(g) for g, e in sc["chapters"].items() for x in e["scope"] if x.startswith("neligan ")}
    for g, ks in added.items():
        for k in ks: home_of.setdefault(k, g)
    json.dump(dict(generated="2026-10-31", note="Neligan 5e chapter -> Grabb 9e chapters (first = primary); figure_home = the Grabb chapter whose figure scope holds it",
                   neligan={k: dict(title=e["title"], grabb=e["grabb"], figure_home=home_of.get(k), not_in_grabb=e["none"], tag=nel_tag(k, N)) for k, e in cw.items()}),
              open(f"{CP}/figures/neligan_crosswalk.json", "w"), indent=1)
    vols = {1: "Principles", 2: "Aesthetic", 3: "Craniofacial, Head and Neck Surgery and Pediatric Plastic Surgery", 4: "Lower Extremity, Trunk and Burns", 5: "Breast", 6: "Hand and Upper Extremity"}
    def fcount(k):
        fs = fby.get(k, []); c = collections.Counter(fst(f["id"]) for f in fs); return len(fs), c["on a card"], c["omitted"], c["open"]
    # ---- NELIGAN_TOC.md
    L = ["# Neligan, Plastic Surgery 5th edition — table of contents", "",
         "_Generated 2026-10-31 by `scripts/maint.py s3b_docs` from `neligan_toc.json`, the figure and table indexes, and the collection copy of 2026-10-31. PDF pages are the pages of the volume PDF in `Texts/`. Only the 5th edition is in `Texts/`; another edition can be added by putting its PDFs there and rebuilding the text cache (`Textbook Cache — README.md`)._", "",
         "Columns: **Figures** indexed / on a card / omitted / open. **Tables** indexed / on a card. **Grabb** = Grabb 9e chapters that cover the topic (first = primary). **Notes** = notes carrying this chapter's tag.", ""]
    for v in range(1, 7):
        L += [f"## Volume {v} — {vols[v]}", "", "| Key | Chapter | PDF pages | Figures | Tables | Grabb | Notes | Tag |", "|---|---|---|---|---|---|---|---|"]
        for k, e in N.items():
            if e["book"] != f"neligan5_{v}": continue
            n, u, o, op = fcount(k); ts = tby.get(k, []); tu_ = sum(1 for t in ts if t["id"] in tu)
            gl = ", ".join(str(g) for g in cw[k]["grabb"]) or ("— " + cw[k]["none"] if cw[k]["none"] else "—")
            L.append(f"| {k} | {e['title']} | {e['start']}–{e['end']} | {n} / {u} / {o} / {op} | {len(ts)} / {tu_} | {gl} | {tagged.get(k, 0)} | `{nel_tag(k, N).split('::')[-1]}` |")
        L.append("")
    open(f"{CP}/NELIGAN_TOC.md", "w").write("\n".join(L))
    # ---- NELIGAN_CROSSWALK.md
    by_g = collections.defaultdict(list)
    for k, e in cw.items():
        for i, g in enumerate(e["grabb"]): by_g[g].append((k, i == 0))
    L = ["# Grabb 9e ↔ Neligan 5e crosswalk", "", "_Built 2026-10-31: text similarity of every Neligan chapter to every Grabb chapter (TF-IDF over the full chapter text), then set by hand from the titles, with Grabb-text checks for the unclear ones (Treacher Collins, Robin sequence, Parry-Romberg and scalp reconstruction sit in Grabb 33 and 37; functioning free muscle transfer in Grabb 41, 83 and 84). Where `figures/chapter_scopes.json` already placed a Neligan chapter in a Grabb chapter's figure scope (Kim's reruns), that Grabb chapter is the primary. Machine-readable copy: `figures/neligan_crosswalk.json`. Match by topic; Grabb cards tagged (012) are the 8th-edition laser chapter and are read as Grabb 21._", "",
         "**Bold** = primary Grabb chapter of that Neligan chapter. **Fig home** = the Grabb chapter whose figure scope holds the Neligan chapter (one home per Neligan chapter, §U.9).", "",
         "## By Grabb chapter", "", "| Grabb | Title | Notes | Neligan chapters |", "|---|---|---|---|"]
    for g in sorted(G, key=int):
        g = int(g); ks = by_g.get(g, [])
        L.append(f"| {g} | {G[str(g)]['title']} | {carded.get(g, 0)} | " + (", ".join((f"**{k}**" if p else k) + f" {N[k]['title'][:48]}" for k, p in ks) or "— no Neligan chapter") + " |")
    L += ["", "## By Neligan chapter", "", "| Neligan | Title | Grabb (primary first) | Fig home |", "|---|---|---|---|"]
    for k, e in cw.items(): L.append(f"| {k} | {e['title']} | {', '.join(map(str, e['grabb'])) or '— ' + e['none']} | {home_of.get(k, '')} |")
    open(f"{CP}/NELIGAN_CROSSWALK.md", "w").write("\n".join(L) + "\n")
    # ---- figure reference (md + tsv)
    L = ["# Neligan 5e — figure and table reference", "", "_Generated 2026-10-31. Every numbered Neligan figure and table in the index, by chapter, with its status in the collection: **on a card**, **omitted** (with the logged reason in `figures/figure_ledger.json`) or **open**. Id = the figure id used by `figidx.py` and plan files; File = the canonical media name for a new extraction (`figidx.py name <id>`). Neligan figures are tiled from several images: always crop the page region (`figrun.py boxes` / `figrun.py crop`), never the embedded image (§U.9). Tab-separated copy: `figures/neligan_figure_reference.tsv`._", ""]
    with open(f"{CP}/figures/neligan_figure_reference.tsv", "w") as fh:
        fh.write("kind\tid\tneligan_chapter\tnumber\tpdf_page\tstatus\tgrabb_home\tcaption\n")
        for k, e in N.items():
            fs = fby.get(k, []); ts = tby.get(k, [])
            if not fs and not ts: continue
            n, u, o, op = fcount(k)
            L += [f"## {k} {e['title']}", "", f"Grabb: {', '.join(map(str, cw[k]['grabb'])) or '—'} · figure home: Grabb {home_of.get(k, '—')} · {n} figures: {u} on a card, {o} omitted, {op} open · {len(ts)} tables", "", "| Fig | PDF p. | Status | Caption |", "|---|---|---|---|"]
            for f in fs:
                s = fst(f["id"]); L.append(f"| {f['fig']} | {f['page']} | {s} | {f['cap'][:150]} |")
                fh.write(f"figure\t{f['id']}\t{k}\t{f['fig']}\t{f['page']}\t{s}\t{home_of.get(k, '')}\t{f['cap']}\n")
            for t in ts:
                s = "on a card" if t["id"] in tu else "omitted" if t["id"] in tlg else "open"
                L.append(f"| Table {t.get('tbl', t['id'].split(':')[-1])} | {t.get('page', '')} | {s} | {t.get('cap', '')[:150]} |")
                fh.write(f"table\t{t['id']}\t{k}\t{t.get('tbl', '')}\t{t.get('page', '')}\t{s}\t{home_of.get(k, '')}\t{t.get('cap', '')}\n")
            L.append("")
    open(f"{CP}/NELIGAN_FIGURE_REFERENCE.md", "w").write("\n".join(L))
    # ---- per-note log + figure log
    U = notes(BASE); nfig = {}
    for g, n in U.items():
        ids = set()
        for m in re.findall(r'<img[^>]*src="(Neligan_[^"]+)"', n["flds"]):
            ids |= set(figidx.used_map([m]).keys()) if False else set()
        nfig[g] = ids
    # faster: one pass of used_map over all names, then map back per note
    names = {g: re.findall(r'<img[^>]*src="(Neligan_[^"]+)"', n["flds"]) for g, n in U.items()}
    um = figidx.used_map({x for v in names.values() for x in v}); inv = collections.defaultdict(set)
    for fid, fl in um.items():
        for f in fl: inv[f].add(fid)
    with open(f"{OUT}/S3b_neligan_note_log.tsv", "w") as fh:
        fh.write("guid\tgrabb\tneligan_chapters\tneligan_figs_on_note\tfigs_in_its_chapters_not_on_note\tof_which_open_everywhere\tbasis\tstem\n")
        for g, o in NT.items():
            on = {fid for f in names.get(g, []) for fid in inv.get(f, ())}
            pool = [f for k in o["pick"] for f in fby.get(k, [])]
            notn = [f for f in pool if f["id"] not in on]; op = [f for f in notn if fst(f["id"]) == "open"]
            fh.write(f"{g}\t{','.join(map(str, o['chs']))}\t{' '.join(o['pick'])}\t{len(on)}\t{len(notn)}\t{len(op)}\t{o['basis']}\t{strip(U[g]['flds'].split(chr(31))[0])[:120]}\n")
    # FIGURE LOG
    L = ["# Neligan figure log", "", "_Generated 2026-10-31. Which Neligan figures are still to be placed, by the Grabb chapter whose figure scope holds them. Every Neligan chapter now has one home Grabb chapter in `figures/chapter_scopes.json`, so the open figures also appear in `FIGURE_MANIFEST.md` and are closed by a figure rerun of that Grabb chapter (`/anki-update figures <ch>`, §U.9). Per-note detail (Neligan chapters tagged, Neligan figures already on the note, figures of its chapters not yet on it): `maintenance/S3b_neligan_note_log.tsv`. Full figure list with status: `NELIGAN_FIGURE_REFERENCE.md`._", "",
         "| Grabb (fig home) | Notes | Neligan chapters in its scope | Figures | On a card | Omitted | **Open** | Added to scope 2026-10-31 |", "|---|---|---|---|---|---|---|---|"]
    homes = collections.defaultdict(list)
    for k, g in home_of.items(): homes[g].append(k)
    tot = collections.Counter()
    for g in sorted(homes):
        ks = homes[g]; c = [fcount(k) for k in ks]; s = [sum(x[i] for x in c) for i in range(4)]
        for i, nme in enumerate(["n", "u", "o", "op"]): tot[nme] += s[i]
        L.append(f"| {g} {G[str(g)]['title'][:40]} | {carded.get(g, 0)} | {', '.join(ks)} | {s[0]} | {s[1]} | {s[2]} | **{s[3]}** | {', '.join(added.get(g, [])) or '—'} |")
    L += ["", f"Totals: {tot['n']} Neligan figures in a scope · {tot['u']} on a card · {tot['o']} omitted · **{tot['op']} open**.", ""]
    nohome = [k for k in N if k not in home_of]
    L += ["## Neligan chapters with no home yet", "", "Their Grabb chapter has no cards. They join a scope when that chapter gets cards.", ""]
    L += [f"- {k} {N[k]['title']} → Grabb {', '.join(map(str, cw[k]['grabb'])) or '— ' + cw[k]['none']} ({fcount(k)[0]} figures)" for k in nohome]
    open(f"{CP}/NELIGAN_FIGURE_LOG.md", "w").write("\n".join(L) + "\n")
    print("scopes: added", sum(len(v) for v in added.values()), "Neligan chapters to", len(added), "Grabb chapters", "(applied)" if apply_scopes == "yes" else "(dry)")
    print(dict(added)); print("totals", dict(tot), "no home", len(nohome))


# ---------------- S4 duplicates ----------------
def _render(t): return strip(re.sub(r"\{\{c\d+::(.*?)(::.*?)?\}\}", r"\1", t))
def _norm(t): return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9% ]", " ", _render(t).lower())).strip()
def _answers(t): return {re.sub(r"[^a-z0-9% ]", "", strip(a).lower()).strip() for a, _ in re.findall(r"\{\{c\d+::(.*?)(::.*?)?\}\}", t)} - {""}

def s4_candidates():
    from rapidfuzz import fuzz, process
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity
    U = notes(BASE); c = ro(BASE)
    susp = {nid for nid, in c.execute("select nid from cards group by nid having min(queue)=-1")}
    S3 = {a["guid"]: a["ch"] for a in json.load(open(f"{OUT}/S3_untagged_assignments.json")) if a["ch"]}
    gl = list(U); T = [U[g]["flds"].split("\x1f")[0] for g in gl]; NN = [_norm(t) for t in T]; A = [_answers(t) for t in T]
    pairs = {}
    # 1 exact
    by = collections.defaultdict(list)
    for i, n in enumerate(NN): by[n].append(i)
    for n, ix in by.items():
        for a in range(len(ix)):
            for b in range(a + 1, len(ix)): pairs[(ix[a], ix[b])] = ("exact", 100)
    # 2 near-identical wording
    for i, n in enumerate(NN):
        for s, sc, j in process.extract(n, NN, scorer=fuzz.token_sort_ratio, score_cutoff=85, limit=None):
            if j > i and (i, j) not in pairs: pairs[(i, j)] = ("near", round(sc))
    # 3 same fact, different wording: shared cloze answer + similar stem
    v = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True, min_df=1, token_pattern=r"(?u)\b[a-z0-9%]+\b"); X = v.fit_transform(NN)
    S = cosine_similarity(X, dense_output=False).tocoo()
    for i, j, s in zip(S.row, S.col, S.data):
        if j <= i or s < 0.30 or (i, j) in pairs: continue
        shared = A[i] & A[j]
        if (shared and s >= 0.38) or (shared and A[i] == A[j] and fuzz.token_set_ratio(NN[i], NN[j]) >= 70) or s >= 0.70: pairs[(i, j)] = ("fact", round(float(s) * 100))
    out = []
    for (i, j), (kind, sc) in pairs.items():
        gi, gj = gl[i], gl[j]
        def info(g, k):
            n = U[g]; F = n["flds"].split("\x1f")
            chs = sorted({GRABB_ALIAS.get(x, x) for x in gch(n["tags"])} | ({S3[g]} if g in S3 else set()))
            return dict(guid=g, ch=chs, text=_render(F[0])[:220], raw=F[0][:300], extra=strip(F[1])[:120], imgs=len(re.findall("<img", n["flds"])), tables=n["flds"].count("<table"),
                        res=sum(1 for x in (4, 5, 6, 7, 8) if F[x].strip()), susp=n["id"] in susp, created=str(datetime.datetime.utcfromtimestamp(n["id"] / 1000))[:10],
                        hand=not bool(re.search(r"\[(Grabb|Janis|Michigan|Review of PRS|PRS Essentials|Neligan|Green|Op Tech|Flaps|ASPS|Hoppe)[^\]]*\]", n["flds"])),
                        flags=[x.split("::")[1] for x in n["tags"] if x.startswith(("!!PSU::Needs", "!!PSU::Proposed"))])
        out.append(dict(kind=kind, score=sc, a=info(gi, i), b=info(gj, j)))
    json.dump(out, open(f"{OUT}/S4_candidates.json", "w"), indent=0)
    print(len(out), collections.Counter(o["kind"] for o in out))


S4_GROUPS = [  # (kind, guids, recommendation, reason) - read 2026-10-31; nothing is changed until Kim approves
 ("same fact", ["H?jR%I-{}.", "h3jd3?wqD;", "3GCizHjkSS"], "merge", "three copies of the widened-scar card (two hand-written in ch 2, one in ch 3)"),
 ("same fact", ["pWmUshZf+o", "UmVVJX0ZH5"], "merge", "'type II is the most common Mathes-Nahai muscle type' carded in ch 4 and ch 7"),
 ("identical", ["m4Da=3vVhY", "PsdWUucl*X"], "delete", "identical flap-delay card; PsdWUucl*X has the typo 'nonspecifc'"),
 ("identical", ["Mfd|tZR0y!", "hMeR}],+@n"], "delete", "identical Holm's-zones card"),
 ("same fact", ["dX44J+U0/F", "Ticxo14YDJ"], "merge", "SIEA vs DIEP arterial thrombosis; the ch 68 card adds total flap loss"),
 ("same fact", ["PlTosUOzTH", "pxMJydxu+K"], "merge", "SIEA has the least donor-site morbidity / lowest bulge and hernia because the fascia is not violated"),
 ("identical", ["Gg@*TseGPP", "L];@/|%&q%"], "delete", "identical tissue-expansion card (L];@/|%&q% was untagged, no source field)"),
 ("same fact", ["s=t4gKe3Wc", "B2cuZTs$Ai"], "merge", "after ZMC reduction, check / expect an orbital floor defect"),
 ("same fact", ["B/a`t*:15L", "yK$GK$1J>^"], "merge", "Keen approach is transoral, so it avoids a skin incision (nw3K-@`fzw, the incision detail, stays)"),
 ("garbled copy", ["L{lNh+fQ4e", "rMG&bd[Drp"], "delete", "rMG&bd[Drp is an ungrammatical copy of the zygomatic-arch coronal-incision card and wrongly implies routine coronal access after ZMC reduction"),
 ("same fact", ["WhI0ltlfrC", "K8gH7BZkHY"], "merge", "scapholunate is the most commonly injured wrist / intercarpal ligament (ch 87 and ch 78)"),
 ("same fact", ["IO%ofi0;Tk", "kDEMes6A/x"], "merge", "below the arcuate line the posterior sheath is transversalis fascia only (BXAFq/h0wR, 'no distinct posterior sheath', stays)"),
 ("same fact", ["nI)SnIFQ{E", "hUGGV1nMHz"], "merge", "composition of the posterior rectus sheath above the arcuate line"),
 ("same fact", ["m(Gw4utV}E", "xXRkar5fCT"], "merge", "list of liposuction zones of adherence (ch 75 and ch 49/75)"),
 ("same fact", ["52FbbcALJG", "4jY5JkIHPy"], "merge", "verruca vulgaris is caused by HPV (ch 80 and ch 17); each adds one detail"),
 ("same fact", ["9ZKxlSFsqJ", "qH4w8BN7Vh"], "merge", "Froment sign: FPL substitutes for a weak adductor pollicis"),
 ("same fact", ["yd:OeBdk7h", "7ZjjWdswuR"], "merge", "papillary and reticular layers of the dermis; the second adds thin vs thick"),
 ("same fact", ["L%e1J$)*=!", "OjPff_K[Q~"], "merge", "septocutaneous perforators run in the intermuscular septa (osR1lxZ?pY, origin from a segmental artery, stays)"),
 ("same fact", ["pzOrGODOF9", "c3TYCsgYnv"], "merge", "extremity biopsy incisions are longitudinal (melanoma card and general card)"),
 ("same fact", ["xP6a9i6eSs", "orwt+Ky3iM"], "merge", "pedicled TRAM delay by ligating the inferior epigastric vessels"),
 ("overlap", ["lhfmmC8sL2", "UA5wwUaqwJ"], "keep", "both say a subglandular or subfascial pocket avoids animation deformity, but lhfmmC8sL2 also tests lower-pole correction and less pain"),
 ("same fact", ["eA^Ow::P)c", "P{?9|[a[S6"], "merge", "ischial pressure ulcers recur: use flaps that can be re-elevated"),
 ("same fact", ["zzkPBVKEu4", "TkEbveYBRn"], "merge", "cumulative UV exposure is the key SCC risk factor"),
 ("same fact", ["x*V3>Z71Ef", "EGek4fzGD7"], "merge", "smoking cessation 4 weeks before elective surgery; EGek4fzGD7 adds 4 weeks after"),
 ("same instrument", ["t9dY/NQaNp", "s/s)+@&+sI"], "merge", "two Ruskin rongeur cards"),
 ("same instrument", ["KEh+MDlOdc", "y3iC/[V>L&"], "merge", "two Sims uterine sound cards"),
 ("same instrument", ["BZT]=R>B^|", "cwfLL^E;-z"], "merge", "two Senn retractor cards"),
 ("check", ["RjK8tSkYtS", "kL7dD4+8mW"], "keep", "two randomized fat-processing trials with 'no difference'; keep both unless they are the same trial (check the citations on the cards)"),
 ("conflict", ["Bvg-byvVz9", "r&:wHVByy?"], "fix", "your Oct 26 cards say cancellous bone grafts are 'lamellar' and 'trabecular'; cancellous graft is trabecular, so Bvg-byvVz9 most likely meant cortical. Not a duplicate: fix the stem or delete"),
]

S4_KEEP = {"x*V3>Z71Ef": "EGek4fzGD7", "L%e1J$)*=!": "L%e1J$)*=!", "dX44J+U0/F": "Ticxo14YDJ", "yd:OeBdk7h": "7ZjjWdswuR", "B/a`t*:15L": "B/a`t*:15L"}   # the fuller card stays when review history is trivial

def s4_report():
    U = notes(BASE); c = ro(BASE)
    rev = {}
    for nid, reps, lapses, ivl, q in c.execute("select nid, sum(reps), sum(lapses), max(ivl), min(queue) from cards group by nid"): rev[nid] = (reps or 0, lapses or 0, ivl or 0, q)
    S3 = {a["guid"]: a["ch"] for a in json.load(open(f"{OUT}/S3_untagged_assignments.json")) if a["ch"]}
    def info(g):
        n = U[g]; F = n["flds"].split("\x1f"); r = rev.get(n["id"], (0, 0, 0, 0))
        chs = sorted({GRABB_ALIAS.get(x, x) for x in gch(n["tags"])} | ({S3[g]} if g in S3 else set()))
        hand = not bool(re.search(r"\[(Grabb|Janis|Michigan|Review of PRS|PRS Essentials|Neligan|Green|Op Tech|Flaps|ASPS|Hoppe)[^\]]*\]", n["flds"]))
        return dict(guid=g, ch=chs, text=_render(F[0]), imgs=len(re.findall("<img", n["flds"])), res=sum(1 for x in (4, 5, 6, 7, 8) if F[x].strip()),
                    reps=r[0], lapses=r[1], ivl=r[2], susp=r[3] == -1, hand=hand)
    rows = []
    for kind, gs, rec, why in S4_GROUPS:
        I = [info(g) for g in gs]
        if rec in ("merge", "delete"):
            keep = max(I, key=lambda x: (x["reps"], x["imgs"] + x["res"], x["hand"]))
            if kind in ("identical", "garbled copy"):   # delete the flawed copy named in the reason when there is one
                flawed = [x for x in I if x["guid"] in why.split(" is ")[0] or ("typo" in why and x["guid"] in why)]
                if flawed: keep = [x for x in I if x not in flawed][0] if len(I) == 2 else keep
        else: keep = None
        if gs[0] in S4_KEEP: keep = next(x for x in I if x["guid"] == S4_KEEP[gs[0]])
        ch = min((x["ch"][0] for x in I if x["ch"]), default=0)
        rows.append(dict(kind=kind, rec=rec, why=why, keep=keep["guid"] if keep else "", notes=I, ch=ch))
    rows.sort(key=lambda r: (r["ch"] or 999))
    G = json.load(open(f"{CP}/grabb_toc.json"))
    L = ["# S4 — Duplicate and redundant cards in `!Plastic Surgery` (2026-10-31)", "",
         "**Nothing has been deleted, merged, suspended or edited.** Approve, change or reject each group; the approved actions are applied in a later run (`maintenance/S4_duplicates.tsv` has a `decision` column you can fill instead).", "",
         "**How they were found.** All 6,550 `!Plastic Surgery` notes. (1) Identical text after rendering the cloze. (2) Near-identical wording (token-sort ratio ≥ 85). (3) Same fact in other words: a shared specific cloze answer plus a similar stem (TF-IDF cosine). That gave 228 candidate pairs plus 869 shared-answer pairs; every one was read. Most were sibling cards of a series that test different facts (Z-plasty angles, Sunderland degrees, Veau types, Mathes-Nahai types, ABI ranges, recurrence risks), which are not duplicates and are not listed.", "",
         "**What the recommendations mean.** *Delete*: the other copy adds nothing. *Merge*: keep the card marked **keep** (most review history, then most figures and sources), copy any figure, table or source sentence that only the other card has onto it, then delete the other. *Keep*: overlap that is worth keeping. *Fix*: not a duplicate, but a content problem found on the way. Reviews = total reviews of the note's cards in your copy.", ""]
    cur = None; tsv = ["group\tchapter\tkind\trecommendation\tkeep_guid\tguid\treviews\timages\tsources\thand_written\tstem\treason\tdecision"]
    for i, r in enumerate(rows, 1):
        if r["ch"] != cur:
            cur = r["ch"]; L += ["", f"## Ch {cur} — {G[str(cur)]['title']}" if cur else "## No Grabb chapter (surgical instruments)", ""]
        L.append(f"**{i}. {r['rec'].upper()}** ({r['kind']}) — {r['why']}")
        for x in r["notes"]:
            mark = " **← keep**" if x["guid"] == r["keep"] else (" ← delete" if r["rec"] in ("merge", "delete") else "")
            L.append(f"- `{x['guid']}` ch {','.join(map(str, x['ch'])) or '—'} · {x['reps']} reviews · {x['imgs']} img · {x['res']} src{' · hand-written' if x['hand'] else ''}{' · suspended' if x['susp'] else ''}{mark}  \n  {x['text'][:200]}")
            tsv.append(f"{i}\t{r['ch']}\t{r['kind']}\t{r['rec']}\t{r['keep']}\t{x['guid']}\t{x['reps']}\t{x['imgs']}\t{x['res']}\t{'H' if x['hand'] else 'A'}\t{x['text'][:200]}\t{r['why']}\t")
        L.append("")
    cnt = collections.Counter(r["rec"] for r in rows)
    L.insert(2, f"**{len(rows)} groups, {sum(len(r['notes']) for r in rows)} notes:** {cnt['delete']} delete, {cnt['merge']} merge, {cnt['keep']} keep, {cnt['fix']} fix. If all are approved, {sum(len(r['notes']) - 1 for r in rows if r['rec'] in ('merge', 'delete'))} notes go.")
    open(f"{OUT}/S4_duplicates.md", "w").write("\n".join(L) + "\n"); open(f"{OUT}/S4_duplicates.tsv", "w").write("\n".join(tsv) + "\n")
    json.dump(rows, open(f"{OUT}/S4_duplicates.json", "w"), indent=0)
    print(L[2]); print(collections.Counter(r["ch"] for r in rows))


# ---------------- S5 package ----------------
def s5_build():
    """user copy -> scratch -> add S3 + S3b tags (add only) -> cards into !Plastic Surgery -> tags-only apkg -> test import -> checkpoint work/"""
    import shutil
    from anki.collection import Collection, ExportAnkiPackageOptions, NoteIdsLimit, ImportAnkiPackageRequest, ImportAnkiPackageOptions
    SC = "/tmp/km/s5"; shutil.rmtree(SC, ignore_errors=True); os.makedirs(SC)
    shutil.copy(BASE, f"{SC}/collection.anki2")
    S3 = {a["guid"]: a["tag"] for a in json.load(open(f"{OUT}/S3_untagged_assignments.json")) if a["tag"]}
    NT = json.load(open(f"{OUT}/S3b_neligan_tags.json"))["notes"]
    col = Collection(f"{SC}/collection.anki2"); changed = []; added = collections.Counter(); held = []
    for g in set(S3) | set(NT):
        nid = col.db.scalar("select id from notes where guid=? and mid=?", g, MID)
        if not nid: continue
        n = col.get_note(nid); want = ([S3[g]] if g in S3 else []) + NT.get(g, {}).get("tags", [])
        new = [t for t in want if t not in n.tags]
        if not new: continue
        if any(t.lower() in ("leech", "marked") for t in n.tags):   # an export without scheduling strips these tags, so the import would remove them
            held.append((g, new)); continue
        for t in new: added["grabb" if "Grabbs.Smith" in t else "instr" if "Surgical.Instruments" in t else "neligan"] += 1
        n.tags = n.tags + new; col.update_note(n); changed.append(nid)
    sys.path.insert(0, f"{CP}/scripts"); import upd; upd._home_cards(col, changed); cids = []
    out = f"{ROOT}/Cards/packages/maint_2026-10-31_tags.apkg"; os.makedirs(os.path.dirname(out), exist_ok=True); tmp = out + ".tmp"
    col.export_anki_package(out_path=tmp, options=ExportAnkiPackageOptions(with_scheduling=False, with_deck_configs=False, with_media=False, legacy=True), limit=NoteIdsLimit(note_ids=changed))
    col.close(); os.replace(tmp, out)
    print("notes changed", len(changed), "tags added", dict(added), "cards moved in scratch", len(cids), "| apkg", os.path.getsize(out) // 1024, "KB")
    # test import into a fresh copy of the user's collection
    T = "/tmp/km/s5test"; shutil.rmtree(T, ignore_errors=True); os.makedirs(T); shutil.copy(BASE, f"{T}/collection.anki2")
    tc = Collection(f"{T}/collection.anki2"); nts = len(tc.models.all_names_and_ids()); d0 = {d.name for d in tc.decks.all_names_and_ids()}
    before = {g: (f, t, did) for g, f, t, did in tc.db.execute("select n.guid, n.flds, n.tags, (select group_concat(c.did) from cards c where c.nid=n.id) from notes n where n.mid=?", MID)}
    r = tc.import_anki_package(ImportAnkiPackageRequest(package_path=out, options=ImportAnkiPackageOptions(merge_notetypes=False, with_scheduling=False)))
    lg = r.log; res = dict(new=len(lg.new), updated=len(lg.updated), duplicate=len(lg.duplicate), conflicting=len(lg.conflicting), notetypes_same=nts == len(tc.models.all_names_and_ids()),
                          new_decks=sorted({d.name for d in tc.decks.all_names_and_ids()} - d0))
    after = {g: (f, t, did) for g, f, t, did in tc.db.execute("select n.guid, n.flds, n.tags, (select group_concat(c.did) from cards c where c.nid=n.id) from notes n where n.mid=?", MID)}
    chk = collections.Counter()
    for g, (f, t, did) in after.items():
        b = before.get(g)
        if not b: chk["new_note"] += 1; continue
        if f != b[0]: chk["fields_changed"] += 1
        if not set(b[1].split()) <= set(t.split()): chk["tag_removed"] += 1
        if did != b[2]: chk["deck_changed"] += 1
        want = ([S3[g]] if g in S3 else []) + NT.get(g, {}).get("tags", [])
        if not set(want) <= set(t.split()) and g not in {h[0] for h in held}: chk["tag_missing"] += 1
    tc.close(); res["checks"] = dict(chk)
    print("test import:", res)
    json.dump(dict(notes_changed=len(changed), tags_added=dict(added), test_import=res, held_leech=held), open(f"{OUT}/S5_build.json", "w"), indent=1)
    print("held back (leech/marked tag):", held)
    if res["new"] or res["duplicate"] or res["conflicting"] or res["new_decks"] or not res["notetypes_same"] or any(chk.values()):
        print("!! CHECK FAILED - working collection not checkpointed"); return
    shutil.copy(f"{SC}/collection.anki2", CKPT + ".tmp"); os.replace(CKPT + ".tmp", CKPT)
    shutil.rmtree(T, ignore_errors=True); print("working collection re-seeded from the user copy + these tags:", CKPT)


# ---------------- S6 (2026-10-31, second request): tag standard, duplicates, bone card ----------------
def s6_data(src=None):
    """-> maintenance/S6_console_data.json for scripts/anki_console_2026-10-31.py"""
    sys.path.insert(0, f"{CP}/scripts"); import tagnames as TN
    src = src or BASE
    import shutil; from anki.collection import Collection
    shutil.copy(src, "/tmp/km/s6_tags.anki2"); _c = Collection("/tmp/km/s6_tags.anki2"); alltags = _c.tags.all(); _c.close()
    N = json.load(open(f"{CP}/neligan_toc.json"))
    ren = {}
    for t in alltags:
        n = TN.rename(t)
        if n != t: ren[t] = n
    for k in N:   # names written by the first tags package (maint_2026-10-31_tags.apkg), in case it was imported
        old = nel_tag_v1(k, N); new = TN.neligan_tag(k)
        if old != new: ren[old] = new
    S3 = {a["guid"]: a["tag"] for a in json.load(open(f"{OUT}/S3_untagged_assignments.json")) if a["tag"]}
    for t in set(S3.values()):   # S3 tags as the first tags package wrote them
        if TN.rename(t) != t: ren[t] = TN.rename(t)
    NT = json.load(open(f"{OUT}/S3b_neligan_tags.json"))["notes"]
    adds = {}
    for g in set(S3) | set(NT):
        want = ([TN.rename(S3[g])] if g in S3 else []) + [TN.neligan_tag(k) for k in NT.get(g, {}).get("pick", [])]
        if want: adds[g] = want
    merges = []
    for kind, gs, rec, why in S4_GROUPS:
        if rec not in ("merge", "delete"): continue
        rows = json.load(open(f"{OUT}/S4_duplicates.json"))
        r = next(x for x in rows if x["notes"][0]["guid"] in gs)
        merges.append(dict(keep=r["keep"], drop=[g for g in gs if g != r["keep"]], why=why))
    fix = [dict(guid="Bvg-byvVz9", field=0, old="Cancellous bone grafts are", new="Cortical bone grafts are",
                why="Michigan Table 3-2: cortical bone grafts are nonporous and lamellar; cancellous grafts are porous and trabecular (r&:wHVByy? already tests trabecular)")]
    out = dict(made="2026-10-31", mid=MID, renames=sorted(ren.items()), adds=adds, merges=merges, fixes=fix)
    json.dump(out, open(f"{OUT}/S6_console_data.json", "w"), indent=0)
    print("renames", len(ren), "| notes with tags to add", len(adds), "| merge groups", len(merges), "notes to drop", sum(len(m["drop"]) for m in merges))

if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
