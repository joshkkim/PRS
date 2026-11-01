import sys, os, re, json, sqlite3, zipfile
sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
def load(p):
    c = sqlite3.connect(f"file:{p}?mode=ro", uri=True); return c, {g: (f.split("\x1f"), t.split()) for g, f, t in c.execute("select guid,flds,tags from notes where mid=?", (upd.MID,))}
wc, W = load(f"{upd.CP}/work/collection.anki2"); uc, U = load(f"{upd.ROOT}/joshkikm/collection.anki2")
tsv = [l.split("\t")[0] for l in open(f"{upd.ROOT}/Cards/ch108_Reconstruction_of_the_Chest_Sternum_and_Posterio_update.txt", encoding="utf-8") if not l.startswith("#")]
print("notes in package:", len(tsv))
chap = [g for g, f, t in upd.chapter_notes(wc, 108)]
bad = 0
for g in chap:
    F = W[g][0]
    if "<img" not in "\x1f".join(F[1:]): print("NO IMAGE", g); bad += 1
for g in tsv:
    F, T = W[g]; F0, T0 = U[g]
    imgs = re.findall(r'src="([^"]+)"', "\x1f".join(F))
    d = [m for m in set(imgs) if imgs.count(m) > 1]
    if d: print("IMAGE TWICE", g, d); bad += 1
    for i in (0, 1, 10):
        if F[i] != F0[i]: print("CHANGED field", i, g); bad += 1
    for i in range(2, 10):
        if not F[i].startswith(F0[i]): print("NOT APPEND field", i, g, repr(F0[i][:80]), "||", repr(F[i][:80])); bad += 1
    rm = [x for x in T0 if x not in T]
    if rm: print("TAG REMOVED", g, rm); bad += 1
z = zipfile.ZipFile(f"{upd.ROOT}/Cards/packages/ch108_Reconstruction_of_the_Chest_Sternum_and_Posterio_update.apkg")
mj = json.loads(z.read("media")); shipped = set(mj.values())
new = set(os.listdir(f"{upd.ROOT}/Cards/media_updates"))
ref = set(m for g in tsv for m in re.findall(r'src="([^"]+)"', "\x1f".join(W[g][0])))
print("media shipped:", len(shipped), "| new files referenced and not shipped:", sorted((ref & new) - shipped), "| extracted but unused:", sorted(new - ref))
print("referenced, not new (must already be in Anki media):", sorted(m for m in ref - new if m not in set(x for f, _ in U.values() for x in re.findall(r'src="([^"]+)"', "\x1f".join(f)))))
print("problems:", bad)
