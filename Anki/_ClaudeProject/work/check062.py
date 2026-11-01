import sys, re, sqlite3, json, zipfile, glob, collections
sys.path.insert(0, "scripts"); import upd
def rd(p): c = sqlite3.connect(f"file:{p}?immutable=1", uri=True); r = {g: (f.split("\x1f"), set(t.split())) for g, f, t in c.execute("select guid, flds, tags from notes where mid=?", (upd.MID,))}; c.close(); return r
W = rd(upd.WORK); P = rd("work/collection_pre_p3.anki2"); B = rd(upd.BASE)
names = [f["name"] for f in json.loads(sqlite3.connect(f"file:{upd.WORK}?immutable=1", uri=True).execute("select flds from notetypes where id=?", (upd.MID,)).fetchone()[0])] if False else None
FI = upd.FIDX; print("FIDX", FI)
c = upd.ro(); chg = set(g for g, f, t in upd.chapter_notes(c, 62)); c.close()
IMG = r'<img[^>]*src="([^"]+)"'
# 1. pass 3 against the pre-pass-3 snapshot
bad = []; changed = []
for g, (F, T) in W.items():
    if g not in P: bad.append(("new since p3?", g)); continue
    F0, T0 = P[g]
    if F == F0 and T == T0: continue
    changed.append(g)
    for i, (a, b) in enumerate(zip(F0, F)):
        if a == b: continue
        if i in (FI["t"], FI["x"]): bad.append(("text/extra changed", g, i)); continue
        if not b.startswith(a): bad.append(("not append", g, i)); continue
        add = b[len(a):]
        srcs = re.findall(IMG, add)
        if any(not s.startswith("OpTech_chP4-0") for s in srcs) or ("<table" in add and "Calculations for Lowering" not in add): bad.append(("unexpected add", g, i, srcs))
    if not T0 <= T: bad.append(("tag removed", g))
print("pass3 changed notes:", len(changed), "| problems:", bad[:10])
# 2. against the user's copy: chapter notes plus every note this run touched
tw = set(changed) | set(json.load(open("work/state_ch062.json")))
ah = len(F) - 1
bad2 = []
for g in tw | chg:
    if g not in B: continue
    F, T = W[g]; F0, T0 = B[g]
    for k in ("t", "x"):
        if F[FI[k]] != F0[FI[k]]: bad2.append(("TX", g, k))
    if F[-1] != F0[-1]: bad2.append(("last field (ankihub_id?)", g))
    for k in "mgjna":
        a, b = F0[FI[k]], F[FI[k]]
        if a != b and not b.startswith(a) and g not in ("wlJA4xSk0d", "TmEUqUbFQ0"): bad2.append(("resource not append", g, k))
    if not T0 <= T: bad2.append(("tag removed", g, T0 - T))
print("vs user's copy: notes", len(tw | chg), "| problems:", bad2[:15])
# 3. images on chapter notes
noimg = [g for g in chg if not re.findall(IMG, "\x1f".join(W[g][0]))]
dup = [(g, s) for g in chg | tw for s, n in collections.Counter(re.findall(IMG, "\x1f".join(W[g][0]))).items() if n > 1]
print("chapter notes", len(chg), "| without image:", noimg, "| image twice:", dup[:10])
# 4. package media
pk = sorted(glob.glob(upd.PKG + "/ch062_*_update.apkg"))[-1]; z = zipfile.ZipFile(pk)
mm = json.loads(z.read("media")); inpkg = set(mm.values())
bm = set(m for F, _ in B.values() for m in re.findall(IMG, "\x1f".join(F)))
ref = set(s for g in tw | chg if g in W for s in re.findall(IMG, "\x1f".join(W[g][0])))
missing = sorted(r for r in ref if r not in inpkg)
print("package", pk, "media", len(inpkg), "| referenced not in package:", len(missing), "| of those not in user's collection either:", [m for m in missing if m not in bm])
print("referenced by name, not in package (already in the user's collection):", missing)
