# Post-build checks for a figure rerun (Card Instructions U.9 step 8): working collection vs the user's copy.
import sys, os, re, sqlite3, zipfile, json
sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
ch = int(sys.argv[1]); focus = sys.argv[2].split(",") if len(sys.argv) > 2 else []
b = sqlite3.connect(f"file:{upd.BASE}?mode=ro", uri=True); w = sqlite3.connect(f"file:{upd.CKPT}?mode=ro", uri=True)
IMG = r'<img[^>]*src="([^"]+)"'
notes = upd.chapter_notes(w, ch); prob = []; noimg = []; same = 0
for g, f, t in notes:
    F = f.split("\x1f"); imgs = re.findall(IMG, f)
    if not imgs: noimg.append(g)
    for i, fld in enumerate(F):
        ims = re.findall(IMG, fld)
        if len(ims) != len(set(ims)): prob.append(f"{g} image twice in field {i}")
    r = b.execute("select flds, tags from notes where guid=?", (g,)).fetchone()
    if not r: continue
    B = r[0].split("\x1f")
    if r[0] == f and r[1].split() == t.split(): same += 1
    for i in (0, 1, 10):
        if B[i].replace("<tbody>", "").replace("</tbody>", "") != F[i].replace("<tbody>", "").replace("</tbody>", ""): prob.append(f"{g} field {i} differs from user copy")
    for i in range(2, 10):
        bb = B[i].replace("<tbody>", "").replace("</tbody>", "")
        if bb and not F[i].replace("<tbody>", "").replace("</tbody>", "").startswith(bb): prob.append(f"{g} resource field {i} not a pure append")
    rm = set(r[1].split()) - set(t.split())
    if rm - {x for x in rm if "Needs.Figure" in x}: prob.append(f"{g} tags removed {rm}")
pk = [p for p in os.listdir(upd.PKG) if p.startswith(f"ch{ch:03d}_")][0]
z = zipfile.ZipFile(f"{upd.PKG}/{pk}"); mm = json.loads(z.read("media")); shipped = set(mm.values())
newfiles = set(os.listdir(upd.MEDIA))
used = set(m for g, f, t in notes for m in re.findall(IMG, f))
print(f"ch{ch}: {len(notes)} notes | without image {len(noimg)} {noimg} | identical to user copy {same} | problems {len(prob)}")
for p in prob[:30]: print("  ", p)
need = sorted(m for m in used if m in newfiles and m not in shipped)
print("files in media_updates used by the chapter but not in the package:", need)
for g in focus:
    f, t = w.execute("select flds, tags from notes where guid=?", (g,)).fetchone()
    print("---", g, "| tags:", " ".join(x.split("::")[-1] for x in t.split()))
    for lab, v in zip("Text Extra Lect Missed Mich Grabb Janis Netter Add".split(), f.split("\x1f")):
        if v: print(f"  [{lab}] {re.sub(r'<table.*?</table>', '<TABLE>', v)[:700]}")
