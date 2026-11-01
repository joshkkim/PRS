import sqlite3, re, zipfile, json, sys, collections
U = sqlite3.connect("file:joshkikm/collection.anki2?immutable=1", uri=True)
W = sqlite3.connect("file:_ClaudeProject/work/collection.anki2?immutable=1", uri=True)
pkg = sys.argv[1]
z = zipfile.ZipFile(pkg); media = json.loads(z.read("media")) if "media" in z.namelist() else {}
inpkg = set(media.values())
ug = {g: (f, t) for g, f, t in U.execute("select guid, flds, tags from notes")}
umedia = set(m for f, _ in ug.values() for m in re.findall(r'src="([^"]+)"', f))
rows = W.execute("select guid, flds, tags from notes where tags like '%(105)%' or guid in ('lHyTpr057Y','KtDlhLcJm7')").fetchall()
prob = collections.Counter(); newfiles = set(); missing = set()
for g, f, t in rows:
    F = f.split("\x1f"); uf, ut = ug[g]; UF = uf.split("\x1f")
    imgs = re.findall(r'<img[^>]*src="([^"]+)"', f)
    if not imgs and "(105)" in t: prob["no image"] += 1; print("no image", g)
    d = [m for m, c in collections.Counter(imgs).items() if c > 1]
    if d: prob["dup image"] += 1; print("dup", g, d)
    if F[0] != UF[0] or F[1] != UF[1] or F[10] != UF[10]: prob["text/extra/ankihub changed"] += 1; print("TEXT CHANGED", g)
    for i in range(2, 10):
        if not F[i].startswith(UF[i]): prob["field not append-only"] += 1; print("not append", g, i)
    lost = set(ut.split()) - set(t.split())
    if lost: prob["tag removed"] += 1; print("tag lost", g, lost)
    for m in imgs:
        if m not in umedia:
            newfiles.add(m)
            if m not in inpkg: missing.add(m)
print(len(rows), "notes checked;", dict(prob) or "no problems")
print("new image files referenced:", len(newfiles), "| missing from package:", sorted(missing))
