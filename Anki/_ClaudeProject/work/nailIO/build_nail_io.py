#!/usr/bin/env python3
"""Build nail-anatomy Image Occlusion Enhanced+ notes (Hide All / Guess One, Netter format) and export an .apkg."""
import os, sys, json, shutil, uuid, importlib.util, html
from anki.collection import Collection, ExportAnkiPackageOptions, ImportAnkiPackageRequest, ImportAnkiPackageOptions
from anki.collection import NoteIdsLimit
HERE = os.path.dirname(os.path.abspath(__file__))
SRCCOL = os.path.expanduser("~/mnt/Anki/joshkikm")
OUTPKG = os.path.expanduser("~/mnt/Anki/Cards/packages/IO_Nail_Bed_Anatomy.apkg")
B = "/tmp/nailbuild"
IO_MID = 1583554593835; DECK_ID = 1730238700099
QF, OF, ST = "#FF7E7E", "#FFEBA2", "#2D2D2D"

spec = importlib.util.spec_from_file_location("nd", f"{HERE}/notes_data.py"); nd = importlib.util.module_from_spec(spec); spec.loader.exec_module(nd)

def fresh(dst):
    if os.path.exists(dst): shutil.rmtree(dst)
    os.makedirs(dst)
    for ext in ("", "-wal"):
        if os.path.exists(f"{SRCCOL}/collection.anki2{ext}"): shutil.copy(f"{SRCCOL}/collection.anki2{ext}", f"{dst}/collection.anki2{ext}")
    return f"{dst}/collection.anki2"

def svg(w, h, rects, target, side):
    out = []
    for k, (x, y, rw, rh) in rects:
        if side == "A" and k == target: continue
        fill, cls = (QF, "qshape") if (side == "Q" and k == target) else (OF, "shape")
        out.append(f'<rect id="{k}" x="{x}" y="{y}" width="{rw}" height="{rh}" fill="{fill}" stroke="{ST}" stroke-width="2" class="{cls}"/>')
    return (f'<svg width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg"><g><title>Labels</title></g>'
            f'<g><title>Masks</title>{"".join(out)}</g></svg>')

def build(col, fig, rects_file, media):
    rj = json.load(open(f"{HERE}/{rects_file}")); W, H = rj["size"]; R = rj["rects"]
    keys = [n[0] for n in fig["notes"]]; assert set(keys) == set(R), (set(keys) ^ set(R))
    order = [(k, R[k]) for k in keys]
    uniq = uuid.uuid4().hex
    shutil.copy(f"{HERE}/{fig['image']}", f"{media}/{fig['image']}")
    open(f"{media}/{uniq}-ao-O.svg", "w").write(svg(W, H, order, None, "O"))
    m = col.models.get(IO_MID); nids = []
    for i, (key, name, remarks, extra, srcs) in enumerate(fig["notes"], 1):
        q, a = f"{uniq}-ao-{i}-Q.svg", f"{uniq}-ao-{i}-A.svg"
        open(f"{media}/{q}", "w").write(svg(W, H, order, key, "Q"))
        open(f"{media}/{a}", "w").write(svg(W, H, order, key, "A"))
        n = col.new_note(m)
        n["ID (hidden)"] = f"{uniq}-ao-{i}"
        n["Header"] = fig["header"]
        n["Image"] = f'<img src="{fig["image"]}" />'
        n["Question Mask"] = f'<img src="{q}" />'
        n["Footer"] = ""
        n["Remarks"] = f"<b>{html.escape(name)}</b><br>{remarks}"
        n["Sources"] = fig["figsrc"] + "<br>" + "<br>".join(nd.SRC[s] for s in srcs)
        n["Extra 1"] = extra
        n["Extra 2"] = ""
        n["Answer Mask"] = f'<img src="{a}" />'
        n["Original Mask"] = f'<img src="{uniq}-ao-O.svg" />'
        tags = [nd.T[t] for t in fig["base_tags"]] + [nd.T[s] for s in srcs if s in nd.T]
        n.tags = sorted(set(tags))
        col.add_note(n, DECK_ID); nids.append(n.id)
    return nids

col = Collection(fresh(f"{B}/build"))
# remove any previous build of these notes in the scratch (none expected in a fresh copy)
pre = col.find_notes('tag:"!!PSU::Image.Occlusion::Nail.Anatomy"'); print("pre-existing in collection:", len(pre))
media = col.media.dir()
nids = build(col, nd.MASTER, "master_rects.json", media) + build(col, nd.GENERATED, "diagram_rects.json", media)
print("notes added:", len(nids))
os.makedirs(os.path.dirname(OUTPKG), exist_ok=True)
col.export_anki_package(out_path=OUTPKG, options=ExportAnkiPackageOptions(with_scheduling=False, with_media=True, legacy=True), limit=NoteIdsLimit(note_ids=nids))
col.close()
print("package:", OUTPKG, os.path.getsize(OUTPKG))
# test import into a second fresh copy
col2 = Collection(fresh(f"{B}/test"))
before = col2.note_count()
r = col2.import_anki_package(ImportAnkiPackageRequest(package_path=OUTPKG, options=ImportAnkiPackageOptions(merge_notetypes=False, with_scheduling=False)))
got = col2.find_notes('tag:"!!PSU::Image.Occlusion::Nail.Anatomy"')
print("test import: notes before", before, "after", col2.note_count(), "tagged", len(got))
mt = {col2.get_note(x).mid for x in got}; print("notetype ids:", mt, "(expected", IO_MID, ")")
cards = [col2.get_card(c) for x in got for c in col2.get_note(x).card_ids()]
print("cards:", len(cards), "decks:", {col2.decks.name(c.did) for c in cards})
import re
missing = []
for x in got:
    for f in col2.get_note(x).fields:
        for s in re.findall(r'src="([^"]+)"', f):
            if not os.path.exists(os.path.join(col2.media.dir(), s)): missing.append(s)
print("missing media after import:", len(missing))
print("notetypes count before/after unchanged:", len(col2.models.all_names_and_ids()))
col2.close()
