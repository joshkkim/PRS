import sys, re, sqlite3, collections; sys.path.insert(0, "scripts"); import upd
base = sqlite3.connect(f"file:{upd.BASE}?mode=ro", uri=True); work = sqlite3.connect(f"file:{upd.WORK}?mode=ro", uri=True)
rows = [l.rstrip("\n").split("\t") for l in open(f"{upd.ROOT}/Cards/ch092_Principles_and_Applications_of_Tendon_Transfers_update.txt", encoding="utf-8") if not l.startswith("#")]
guids = [r[0] for r in rows]; print("rows", len(rows), "unique", len(set(guids)))
lost = []; tagl = []; dup = []; newn = 0; imgless = []
for g in guids:
    w = work.execute("select flds, tags from notes where guid=?", (g,)).fetchone()
    F = w[0].split("\x1f")
    for i, f in enumerate(F):
        srcs = re.findall(r'<img[^>]*src="([^"]+)"', f)
        if len(srcs) != len(set(srcs)): dup.append((g, i))
    if not re.search(r"<img", "\x1f".join(F[3:])) and not re.search(r"<img", F[1]): imgless.append(g)
    b = base.execute("select flds, tags from notes where guid=?", (g,)).fetchone()
    if not b: newn += 1; continue
    BF = b[0].split("\x1f")
    for i, f in enumerate(BF):
        for seg in re.split(r"<br\s*/?>", f):
            s = re.sub(r"<[^>]+>", "", seg).strip()
            if len(s) > 25 and s not in re.sub(r"<[^>]+>", "", F[i]): lost.append((g, i, s[:90]))
    bt, wt = set(b[1].split()), set(w[1].split())
    if bt - wt: tagl.append((g, sorted(bt - wt)))
print("new (not in base)", newn, "| dup images", dup, "| image-less", imgless)
print("tags lost", tagl)
c = collections.Counter(g for g, i, s in lost); print("notes with lost segments", len(c))
for x in lost[:40]: print("  ", x)
