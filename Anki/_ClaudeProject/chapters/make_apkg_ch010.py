#!/usr/bin/env python3
"""Build an .apkg for the ch010 supplement from a scratch copy of the collection (the real copy is never opened for writing)."""
import os, shutil, sys, re
from anki.collection import Collection, ExportAnkiPackageOptions, NoteIdsLimit
ROOT = os.path.expanduser("~/mnt/Anki")
TSV = f"{ROOT}/Cards/ch010_Principles_of_Tissue_Expansion_supplement.txt"
MEDIA = f"{ROOT}/Cards/media_ch010"
OUT = f"{ROOT}/Cards/Grabb_ch010_Tissue_Expansion_supplement.apkg"
S = os.path.expanduser("~/scratch_ch010/build"); shutil.rmtree(S, ignore_errors=True); os.makedirs(S)
shutil.copy(f"{ROOT}/joshkikm/collection.anki2", f"{S}/collection.anki2")
os.makedirs(f"{S}/collection.media")
for f in os.listdir(MEDIA): shutil.copy(f"{MEDIA}/{f}", f"{S}/collection.media/{f}")
col = Collection(f"{S}/collection.anki2")
nt = col.models.get(1743885539698); assert nt and nt["name"] == "!Plastic Surgery"
did = 1730238700099; assert col.decks.get(did)["name"] == "!Plastic Surgery"
names = [f["name"] for f in nt["flds"]]; assert len(names) == 11, names
nids = []
for line in open(TSV, encoding="utf-8"):
    if line.startswith("#") or not line.strip(): continue
    c = line.rstrip("\n").split("\t"); assert len(c) == 15
    assert not col.db.scalar("select 1 from notes where guid=?", c[0]), c[0]
    n = col.new_note(nt)
    for k in range(11): n.fields[k] = c[3 + k]
    n.guid = c[0]; n.tags = c[14].split()
    col.add_note(n, did); nids.append(n.id)
print("notes added to scratch:", len(nids), "cards:", col.db.scalar(f"select count(*) from cards where nid in ({','.join(map(str,nids))})"))
if os.path.exists(OUT): os.remove(OUT)
n = col.export_anki_package(out_path=OUT, options=ExportAnkiPackageOptions(with_scheduling=False, with_deck_configs=False, with_media=True, legacy=True), limit=NoteIdsLimit(note_ids=nids))
print("exported notes:", n, "size:", os.path.getsize(OUT))
col.close()
