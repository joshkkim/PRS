# Anki debug-console script, 2026-10-31 (Kim's !Plastic Surgery collection).
# Run in Anki: Tools > Debug Console, paste ONE line and press Cmd+Return:
#   dry run (changes nothing):  exec(open('/Users/joshkikm/Documents/Anki/_ClaudeProject/scripts/anki_console_2026-10-31.py').read())
#   apply:                      APPLY=True; exec(open('/Users/joshkikm/Documents/Anki/_ClaudeProject/scripts/anki_console_2026-10-31.py').read())
# What it does (data: maintenance/S6_console_data.json), all by note GUID; running it twice changes nothing the second time:
#   a. renames tags to the standard (title case, concise chapter names, Neligan (008.04)-style numbers) with Anki's own
#      rename, which also changes capitalization; imported Netter and AnatoKing tags are left alone
#   b. adds the Grabb chapter, instrument and Neligan topic tags (keeps 'leech' and every other tag)
#   c. merges the approved duplicate groups: copies every figure, table, source or Extra block that only the duplicate has
#      onto the kept card, unions the tags, then deletes the duplicate (27 notes)
#   d. fixes the bone-graft card Bvg-byvVz9 ('Cancellous' -> 'Cortical', Michigan Table 3-2)
#   e. points your filtered decks' tag searches at the renamed tags
# Before applying it makes an Anki backup and refuses to continue if that fails.
import json, os, re, html as _html
_BASE = globals().get("BASE_DIR", "/Users/joshkikm/Documents/Anki/_ClaudeProject")
_APPLY = bool(globals().get("APPLY", False))

def _psu_run(col, apply, base=_BASE, backup=None):
    D = json.load(open(os.path.join(base, "maintenance", "S6_console_data.json")))
    MID = D["mid"]; rep = []
    def say(*a):
        s = " ".join(str(x) for x in a); rep.append(s); print(s)
    m = col.models.get(MID)
    if not m or m["name"] != "!Plastic Surgery": say("STOP: note type !Plastic Surgery not found"); return rep
    names = [f["name"] for f in m["flds"]]
    MERGE_F = [i for i, n in enumerate(names) if n not in ("Text", "One by one", "ankihub_id")]
    say(("APPLYING" if apply else "DRY RUN (nothing is changed)"), "| fields merged:", ", ".join(names[i] for i in MERGE_F))
    if apply:
        try:
            backup()
            say("backup made")
        except Exception as e:
            say("STOP: could not make a backup (", e, "). Use File > Create Backup, then run again."); return rep
    def nid_of(g): return col.db.scalar("select id from notes where guid=? and mid=?", g, MID)
    def blocks(h):
        tabs = []
        h2 = re.sub(r"<table.*?</table>", lambda x: (tabs.append(x.group(0)), f"\x00T{len(tabs)-1}\x00")[1], h, flags=re.S | re.I)
        out = []
        for b in re.split(r"<br\s*/?>", h2, flags=re.I):
            b = re.sub(r"\x00T(\d+)\x00", lambda x: tabs[int(x.group(1))], b)
            if b.strip(): out.append(b)
        return out
    def key(b):
        imgs = re.findall(r'<img[^>]*src="([^"]+)"', b)
        if imgs: return ("img",) + tuple(re.sub(r"-[0-9a-f]{40}(\.\w+)$", r"\1", x) for x in imgs)
        return ("t", re.sub(r"\s+", " ", _html.unescape(re.sub(r"<[^>]+>", " ", b))).strip().lower())
    # 3 renames
    existing = {t.lower(): t for t in col.tags.all()}
    _used = {x.lower() for (t,) in col.db.execute("select tags from notes") for x in t.split()}
    def used(t): return t.lower() in _used
    todo = [(o, n) for o, n in D["renames"] if o.lower() in existing and existing[o.lower()] != n and used(o)]
    for o, n in sorted(todo, key=lambda x: -x[0].count("::")):
        if apply: col.tags.rename(existing[o.lower()], n)
    say("3. tags renamed:", len(todo))
    # 4 adds
    batch = []
    for g, want in D["adds"].items():
        n = nid_of(g)
        if not n: continue
        note = col.get_note(n); low = {t.lower() for t in note.tags}
        miss = [t for t in want if t.lower() not in low]
        if miss: note.tags = note.tags + miss; batch.append(note)
    if apply and batch: col.update_notes(batch)
    say("4. notes given new tags:", len(batch))
    # 1 merges
    drop_nids = []; merged = 0
    for g in D["merges"]:
        kn = nid_of(g["keep"])
        if not kn: say("  skip (kept note not found):", g["keep"]); continue
        keep = col.get_note(kn); changed = False
        for dg in g["drop"]:
            dn = nid_of(dg)
            if not dn: continue
            drop = col.get_note(dn)
            for i in MERGE_F:
                have = {key(b) for b in blocks(keep.fields[i])}
                new = [b for b in blocks(drop.fields[i]) if key(b) not in have and key(b)[-1]]
                if new:
                    keep.fields[i] = (keep.fields[i] + "<br>" if keep.fields[i].strip() else "") + "<br>".join(new); changed = True
            low = {t.lower() for t in keep.tags}
            add = [t for t in drop.tags if t.lower() not in low]
            if add: keep.tags = keep.tags + add; changed = True
            drop_nids.append(dn)
        if changed and apply: col.update_note(keep)
        merged += 1
    say("1. duplicate groups:", merged, "| notes to delete:", len(drop_nids))
    # 2 fixes
    for f in D["fixes"]:
        n = nid_of(f["guid"])
        if not n: say("2. fix: note not found", f["guid"]); continue
        note = col.get_note(n)
        if f["old"] in note.fields[f["field"]]:
            note.fields[f["field"]] = note.fields[f["field"]].replace(f["old"], f["new"], 1)
            if apply: col.update_note(note)
            say("2. fixed", f["guid"], ":", f["new"])
        else: say("2. fix already applied or text differs:", f["guid"])
    if apply and drop_nids: col.remove_notes(drop_nids); say("   deleted", len(drop_nids), "duplicate notes")
    # 5 filtered deck searches
    rmap = {o.lower(): n for o, n in D["renames"]}
    def fix_term(s):
        def rep_(mm):
            raw = mm.group(2); tag = raw.replace("\\_", "_")
            new = rmap.get(tag.lower())
            return mm.group(1) + (new.replace("_", "\\_") if new else raw)
        return re.sub(r'(tag:)((?:[^\s"()]|\([^\s"()]*\))+)', rep_, s)
    nd = 0
    for d in col.decks.all_names_and_ids():
        dk = col.decks.get(d.id)
        if not dk.get("dyn"): continue
        terms = [[fix_term(t[0])] + list(t[1:]) for t in dk["terms"]]
        if terms != dk["terms"]:
            nd += 1
            if apply: dk["terms"] = terms; col.decks.save(dk)
    say("5. filtered decks re-pointed:", nd)
    say("DONE" if apply else "Dry run finished. To apply: APPLY=True; exec(open(...).read())")
    return rep

try:
    mw  # inside Anki
    def _backup():
        if not mw.col.create_backup(backup_folder=mw.pm.backupFolder(), force=True, wait_for_completion=True):
            raise RuntimeError("Anki did not write a backup")
    _psu_run(mw.col, _APPLY, backup=_backup)
    if _APPLY:
        try: mw.reset()
        except Exception: pass
except NameError:
    pass   # imported for testing
