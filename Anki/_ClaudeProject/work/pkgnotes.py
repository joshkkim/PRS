# Newest version of each note across the packages in Cards/packages (legacy .apkg: collection.anki2 or anki21 inside).
import sys, os, zipfile, sqlite3, tempfile, json
sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
def newest(guids, skip=()):
    out = {}
    for p in sorted(os.listdir(upd.PKG)):
        if not p.endswith(".apkg") or any(p.startswith(s) for s in skip): continue
        z = zipfile.ZipFile(f"{upd.PKG}/{p}"); name = "collection.anki21" if "collection.anki21" in z.namelist() else "collection.anki2"
        td = tempfile.mkdtemp(dir=os.path.expanduser("~/tmp")); fn = z.extract(name, td)
        c = sqlite3.connect(fn)
        for g, f, t, m in c.execute(f"select guid, flds, tags, mod from notes where guid in ({','.join('?'*len(guids))})", list(guids)):
            if g not in out or m > out[g][2]: out[g] = (f, t, m, p)
        c.close(); os.remove(fn); os.rmdir(td)
    return out
