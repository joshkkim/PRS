#!/usr/bin/env python3
"""
anki_tools.py — direct-write helpers for the joshkikm Anki collection.

Used by the card-generation workflow described in
`_ClaudeProject/Card Instructions.md` (§D). Schema 18 (Anki 2.1.50+ / 23.x+).

ANKI MUST BE FULLY QUIT before any command that writes. Every write command
takes a timestamped backup first and refuses to run if the collection is locked.

Subcommands
-----------
  check                     Report schema, notetype/deck ids, lock + WAL state.
  backup                    Timestamped copy of collection.anki2 into backups/.
  find   --tag T --text S   Search existing notes (dedupe pass). Read-only.
  dump   --tag T            Dump every note under a tag as TSV. Read-only.
  retag  [--apply]          Zero-pad chapter numbers in !!PSU::Resources:: tags
                            to 3 digits. Dry-run unless --apply.
  import --tsv FILE [--media DIR] [--apply]
                            Insert/update notes from a 15-column TSV and copy
                            media into collection.media. Dry-run unless --apply.
  suspend --guids FILE [--tag T] [--unsuspend] [--apply]
                            Suspend (queue=-1) every card of the notes whose GUIDs
                            are listed in FILE (one per line, '#' comments ok);
                            optionally add tag T to those notes. Never deletes.
                            Dry-run unless --apply.

All commands accept --col PATH to operate on a copy (testing).
"""

import argparse
import base64
import hashlib
import html
import os
import re
import secrets
import shutil
import sqlite3
import sys
import time
from datetime import datetime

# ---------------------------------------------------------------- constants

PROFILE = "joshkikm"


def _anki2_root():
    """Locate the mounted Anki2 folder. The /sessions/<name>/ segment changes
    every session, so resolve it at runtime instead of hardcoding it."""
    import glob as _glob
    # The profile may be mounted directly (Anki2/joshkikm) or, when the
    # protected Library folder cannot be shared, as a user-made copy of the
    # profile inside the Documents/Anki folder (Anki/joshkikm).
    cands = sorted(_glob.glob("/sessions/*/mnt/Anki2")) + sorted(
        _glob.glob("/sessions/*/mnt/Anki")
    )
    for c in cands:
        if os.path.isdir(os.path.join(c, PROFILE)):
            return c
    # fall back to the macOS-side path if running outside the sandbox
    mac = os.path.expanduser("~/Library/Application Support/Anki2")
    if os.path.isdir(os.path.join(mac, PROFILE)):
        return mac
    return cands[0] if cands else mac


ANKI2_ROOT = _anki2_root()
DEFAULT_COL = f"{ANKI2_ROOT}/{PROFILE}/collection.anki2"
DEFAULT_MEDIA = f"{ANKI2_ROOT}/{PROFILE}/collection.media"
BACKUP_DIR = f"{ANKI2_ROOT}/{PROFILE}/backups"

NOTETYPE_NAME = "!Plastic Surgery"
DECK_NAME = "!Plastic Surgery"
FIELD_COUNT = 11
US = "\x1f"  # Anki field separator

# TSV column layout (15 cols) — see Card Instructions §3
TSV_GUID, TSV_NOTETYPE, TSV_DECK = 0, 1, 2
TSV_FIELDS = slice(3, 14)  # 11 fields
TSV_TAGS = 14

# --------------------------------------------------------------- utilities


def connect(path, write=False):
    if not os.path.exists(path):
        sys.exit(f"collection not found: {path}")
    con = sqlite3.connect(path, isolation_level=None)
    con.create_collation(
        "unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower())
    )
    if write:
        try:
            con.execute("begin immediate")
            con.execute("commit")
        except sqlite3.OperationalError as e:
            sys.exit(
                f"Collection is locked ({e}). Quit Anki completely, then re-run."
            )
    return con


def wal_present(path):
    return os.path.exists(path + "-wal") and os.path.getsize(path + "-wal") > 0


def assert_closed(path):
    """Refuse to write while Anki looks like it still has the collection open."""
    if wal_present(path):
        sys.exit(
            "A non-empty -wal file is present, which means Anki still has the "
            "collection open. Quit Anki (Cmd-Q, wait for it to close), then re-run."
        )


def backup(path):
    BACKUP_DIR = os.path.join(os.path.dirname(os.path.abspath(path)), "backups")
    os.makedirs(BACKUP_DIR, exist_ok=True)
    stamp = datetime.now().strftime("%Y-%m-%d-%H%M%S")
    dest = os.path.join(BACKUP_DIR, f"claude-{stamp}.anki2")
    shutil.copy2(path, dest)
    print(f"backup → {dest}")
    return dest


def checkpoint(con):
    """Flush our own WAL back into collection.anki2 so the -wal file is empty
    when we exit (a non-empty -wal is the 'Anki is open' signal)."""
    try:
        con.execute("pragma wal_checkpoint(TRUNCATE)")
    except sqlite3.OperationalError:
        pass


_IMG_RE = re.compile(r"""<img[^>]+src=["']?([^"'>]+)["']?[^>]*>""", re.I)
_TAG_RE = re.compile(r"<[^>]+>")


def strip_html_media(text):
    """Approximates Anki's strip_html_preserving_media_filenames."""
    text = _IMG_RE.sub(lambda m: f" {m.group(1)} ", text)
    text = _TAG_RE.sub("", text)
    return html.unescape(text).replace("\xa0", " ")


def field_checksum(first_field):
    stripped = strip_html_media(first_field)
    return int(hashlib.sha1(stripped.encode("utf-8")).hexdigest()[:8], 16)


def new_guid():
    """10-char base64 guid, Anki style."""
    return base64.b64encode(secrets.token_bytes(8)).decode("ascii")[:10]


def cloze_ords(text):
    """Ordinals (0-based) for every distinct {{cN::}} index in the Text field."""
    idx = sorted({int(n) for n in re.findall(r"\{\{c(\d+)::", text)})
    return [i - 1 for i in idx] if idx else [0]


def norm_tags(tag_string):
    tags = [t for t in tag_string.replace("　", " ").split() if t]
    return " " + " ".join(tags) + " " if tags else " "


def ids_from(con):
    cur = con.cursor()
    mid = cur.execute(
        "select id from notetypes where name = ?", (NOTETYPE_NAME,)
    ).fetchone()
    did = cur.execute("select id from decks where name = ?", (DECK_NAME,)).fetchone()
    if not mid or not did:
        sys.exit(f"notetype/deck not found ({NOTETYPE_NAME!r} / {DECK_NAME!r})")
    return mid[0], did[0]


# ------------------------------------------------------------------ check


def cmd_check(args):
    con = connect(args.col)
    cur = con.cursor()
    ver = cur.execute("select ver from col").fetchone()[0]
    mid, did = ids_from(con)
    nflds = cur.execute("select count(*) from fields where ntid=?", (mid,)).fetchone()[0]
    n = cur.execute("select count(*) from notes where mid=?", (mid,)).fetchone()[0]
    print(f"collection      : {args.col}")
    print(f"schema ver      : {ver} (expected 18)")
    print(f"notetype        : {NOTETYPE_NAME} id={mid} fields={nflds}")
    print(f"deck            : {DECK_NAME} id={did}")
    print(f"notes of type   : {n}")
    print(f"-wal present    : {wal_present(args.col)}  (True ⇒ Anki is open)")
    print("field order     :")
    for ord_, name in cur.execute(
        "select ord,name from fields where ntid=? order by ord", (mid,)
    ):
        print(f"  {ord_ + 1:>2}. {name}")


# ------------------------------------------------------------------- find


def cmd_find(args):
    con = connect(args.col)
    cur = con.cursor()
    mid, _ = ids_from(con)
    sql = "select id,guid,tags,flds from notes where mid=?"
    params = [mid]
    if args.tag:
        sql += " and tags like ?"
        params.append(f"%{args.tag}%")
    hits = 0
    needles = [s.lower() for s in (args.text or [])]
    for nid, guid, tags, flds in cur.execute(sql, params):
        fields = flds.split(US)
        hay = strip_html_media(" ".join(fields)).lower()
        if needles and not all(s in hay for s in needles):
            continue
        hits += 1
        if hits <= args.limit:
            print(f"{nid}\t{guid}\t{strip_html_media(fields[0])[:200]}")
    print(f"\n{hits} matching note(s){' (showing %d)' % args.limit if hits > args.limit else ''}")


def cmd_dump(args):
    con = connect(args.col)
    cur = con.cursor()
    mid, _ = ids_from(con)
    rows = cur.execute(
        "select guid,flds,tags from notes where mid=? and tags like ?",
        (mid, f"%{args.tag}%"),
    ).fetchall()
    out = []
    for guid, flds, tags in rows:
        fields = (flds.split(US) + [""] * FIELD_COUNT)[:FIELD_COUNT]
        out.append(
            "\t".join(
                [guid, NOTETYPE_NAME, DECK_NAME]
                + [f.replace("\t", " ").replace("\n", " ") for f in fields]
                + [tags.strip()]
            )
        )
    text = "\n".join(out)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(
                "#separator:tab\n#html:true\n#guid column:1\n#notetype column:2\n"
                "#deck column:3\n#tags column:15\n" + text + "\n"
            )
        print(f"{len(rows)} note(s) → {args.out}")
    else:
        print(text)
        print(f"\n{len(rows)} note(s)")


# ------------------------------------------------------------------ retag

# (7) / (07) / (109)  →  (007) / (007) / (109), inside !!PSU tags only
_NUM_RE = re.compile(r"\((\d{1,3})\)")


def pad_tag(tag):
    if not tag.startswith("!!PSU::"):
        return tag
    return _NUM_RE.sub(lambda m: f"({int(m.group(1)):03d})", tag)


def cmd_retag(args):
    con = connect(args.col, write=args.apply)
    cur = con.cursor()

    tag_rows = [r[0] for r in cur.execute("select tag from tags")]
    tag_changes = {t: pad_tag(t) for t in tag_rows if pad_tag(t) != t}

    note_rows = cur.execute("select id,tags from notes where tags like '%!!PSU::%'").fetchall()
    note_changes = []
    for nid, tags in note_rows:
        new = norm_tags(" ".join(pad_tag(t) for t in tags.split()))
        if new != tags:
            note_changes.append((nid, tags, new))

    print(f"tags table rows to rename : {len(tag_changes)}")
    for old in sorted(tag_changes)[: args.limit]:
        print(f"  {old}\n    → {tag_changes[old]}")
    if len(tag_changes) > args.limit:
        print(f"  … {len(tag_changes) - args.limit} more")
    print(f"notes to update           : {len(note_changes)}")

    if not args.apply:
        print("\nDry run — nothing written. Re-run with --apply after quitting Anki.")
        return

    assert_closed(args.col)
    backup(args.col)
    now = int(time.time())
    cur.execute("begin")
    for nid, _old, new in note_changes:
        cur.execute("update notes set tags=?, mod=?, usn=-1 where id=?", (new, now, nid))
    for old, new in tag_changes.items():
        cur.execute("delete from tags where tag=?", (old,))
        cur.execute(
            "insert or ignore into tags(tag,usn,collapsed,config) values(?,-1,0,null)",
            (new,),
        )
    cur.execute("update col set mod=?", (int(time.time() * 1000),))
    cur.execute("commit")
    checkpoint(con)
    print(f"\napplied: {len(note_changes)} notes, {len(tag_changes)} tags renamed.")
    print("Now reopen Anki and run Tools → Check Database.")


# ----------------------------------------------------------------- import


def parse_tsv(path):
    rows = []
    with open(path, encoding="utf-8") as fh:
        for lineno, line in enumerate(fh, 1):
            line = line.rstrip("\n")
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t")
            if len(parts) != 15:
                sys.exit(f"{path}:{lineno}: expected 15 columns, found {len(parts)}")
            rows.append(parts)
    return rows


def cmd_import(args):
    con = connect(args.col, write=args.apply)
    cur = con.cursor()
    mid, did = ids_from(con)
    rows = parse_tsv(args.tsv)

    existing = {
        g: nid for nid, g in cur.execute("select id,guid from notes where mid=?", (mid,))
    }
    dupe_csum = {}
    for nid, csum in cur.execute("select id,csum from notes where mid=?", (mid,)):
        dupe_csum.setdefault(csum, []).append(nid)

    inserts, updates, dupes = [], [], []
    for parts in rows:
        guid = parts[TSV_GUID].strip() or new_guid()
        fields = parts[TSV_FIELDS]
        text = fields[0]
        csum = field_checksum(text)
        if guid in existing:
            updates.append((guid, existing[guid], fields, parts[TSV_TAGS], csum))
        else:
            if csum in dupe_csum:
                dupes.append((guid, strip_html_media(text)[:120]))
            inserts.append((guid, fields, parts[TSV_TAGS], csum))

    print(f"rows in TSV : {len(rows)}")
    print(f"  new notes : {len(inserts)}")
    print(f"  updates   : {len(updates)}")
    if dupes:
        print(f"  ⚠ {len(dupes)} new note(s) duplicate an existing first field:")
        for guid, snippet in dupes[:20]:
            print(f"     {guid}  {snippet}")

    media_files = []
    if args.media and os.path.isdir(args.media):
        media_files = [
            f for f in sorted(os.listdir(args.media)) if not f.startswith(".")
        ]
        print(f"  media     : {len(media_files)} file(s) from {args.media}")

    if not args.apply:
        print("\nDry run — nothing written. Re-run with --apply after quitting Anki.")
        return

    assert_closed(args.col)
    backup(args.col)

    now = int(time.time())
    now_ms = int(time.time() * 1000)
    next_id = max(
        cur.execute("select ifnull(max(id),0) from notes").fetchone()[0],
        cur.execute("select ifnull(max(id),0) from cards").fetchone()[0],
        now_ms,
    ) + 1
    next_due = (
        cur.execute("select ifnull(max(due),0) from cards where type=0").fetchone()[0] + 1
    )

    cur.execute("begin")
    all_tags = set()

    def card_rows(nid, text, due):
        for ord_ in cloze_ords(text):
            yield ord_, due

    for guid, fields, tags, csum in inserts:
        nid, next_id = next_id, next_id + 1
        flds = US.join((list(fields) + [""] * FIELD_COUNT)[:FIELD_COUNT])
        tstr = norm_tags(tags)
        all_tags.update(tstr.split())
        cur.execute(
            "insert into notes(id,guid,mid,mod,usn,tags,flds,sfld,csum,flags,data)"
            " values(?,?,?,?,-1,?,?,?,?,0,'')",
            (nid, guid, mid, now, tstr, flds, strip_html_media(fields[0]), csum),
        )
        for ord_, due in card_rows(nid, fields[0], next_due):
            cid, next_id = next_id, next_id + 1
            cur.execute(
                "insert into cards(id,nid,did,ord,mod,usn,type,queue,due,ivl,factor,"
                "reps,lapses,left,odue,odid,flags,data)"
                " values(?,?,?,?,?,-1,0,0,?,0,0,0,0,0,0,0,0,'{}')",
                (cid, nid, did, ord_, now, due),
            )
        next_due += 1

    for guid, nid, fields, tags, csum in updates:
        flds = US.join((list(fields) + [""] * FIELD_COUNT)[:FIELD_COUNT])
        tstr = norm_tags(tags)
        all_tags.update(tstr.split())
        cur.execute(
            "update notes set mod=?, usn=-1, tags=?, flds=?, sfld=?, csum=? where id=?",
            (now, tstr, flds, strip_html_media(fields[0]), csum, nid),
        )
        have = {o for (o,) in cur.execute("select ord from cards where nid=?", (nid,))}
        for ord_ in cloze_ords(fields[0]):
            if ord_ in have:
                continue
            cid, next_id = next_id, next_id + 1
            cur.execute(
                "insert into cards(id,nid,did,ord,mod,usn,type,queue,due,ivl,factor,"
                "reps,lapses,left,odue,odid,flags,data)"
                " values(?,?,?,?,?,-1,0,0,?,0,0,0,0,0,0,0,0,'{}')",
                (cid, nid, did, ord_, now, next_due),
            )
            next_due += 1

    for tag in sorted(all_tags):
        cur.execute(
            "insert or ignore into tags(tag,usn,collapsed,config) values(?,-1,0,null)",
            (tag,),
        )
    cur.execute("update col set mod=?", (now_ms,))
    cur.execute("commit")
    checkpoint(con)

    copied = 0
    for name in media_files:
        src = os.path.join(args.media, name)
        dst = os.path.join(args.media_dest, name)
        if not os.path.exists(dst) or os.path.getsize(dst) != os.path.getsize(src):
            shutil.copy2(src, dst)
            copied += 1

    print(f"\napplied: {len(inserts)} new, {len(updates)} updated, {copied} media copied.")
    print("Now reopen Anki and run Tools → Check Database, then Tools → Check Media.")


# ---------------------------------------------------------------- suspend


def read_guid_list(path):
    guids = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            g = line.split("#", 1)[0].strip()
            if g:
                guids.append(g)
    return guids


def cmd_suspend(args):
    """Suspend (or unsuspend) every card of the listed notes; optionally tag them.
    Suspended = queue -1. Scheduling (type/due/ivl/factor) is left untouched, so
    unsuspending restores the card exactly. Notes are never deleted."""
    con = connect(args.col, write=args.apply)
    cur = con.cursor()
    mid, _ = ids_from(con)
    guids = read_guid_list(args.guids)
    target_q = 0 if args.unsuspend else -1
    found, missing, card_changes, tag_changes = [], [], [], []
    for g in guids:
        row = cur.execute(
            "select id,tags from notes where mid=? and guid=?", (mid, g)
        ).fetchone()
        if not row:
            missing.append(g)
            continue
        nid, tags = row
        found.append(nid)
        for cid, q, typ in cur.execute(
            "select id,queue,type from cards where nid=?", (nid,)
        ):
            if args.unsuspend:
                if q == -1:
                    # restore the queue that matches the card type
                    card_changes.append((cid, {0: 0, 1: 1, 2: 2, 3: 3}.get(typ, 0)))
            elif q != -1:
                card_changes.append((cid, -1))
        if args.tag and args.tag not in tags.split():
            tag_changes.append((nid, norm_tags(tags + " " + args.tag)))
    print(f"guids listed   : {len(guids)}")
    print(f"notes found    : {len(found)}")
    if missing:
        print(f"  ⚠ {len(missing)} guid(s) not in collection: {' '.join(missing[:20])}")
    print(f"cards to {'unsuspend' if args.unsuspend else 'suspend'}: {len(card_changes)}")
    if args.tag:
        print(f"notes to tag   : {len(tag_changes)}  ({args.tag})")
    if not args.apply:
        print("\nDry run — nothing written. Re-run with --apply after quitting Anki.")
        return
    assert_closed(args.col)
    backup(args.col)
    now = int(time.time())
    cur.execute("begin")
    for cid, q in card_changes:
        cur.execute("update cards set queue=?, mod=?, usn=-1 where id=?", (q, now, cid))
    for nid, new in tag_changes:
        cur.execute("update notes set tags=?, mod=?, usn=-1 where id=?", (new, now, nid))
    if args.tag:
        cur.execute(
            "insert or ignore into tags(tag,usn,collapsed,config) values(?,-1,0,null)",
            (args.tag,),
        )
    cur.execute("update col set mod=?", (int(time.time() * 1000),))
    cur.execute("commit")
    checkpoint(con)
    print(f"\napplied: {len(card_changes)} cards, {len(tag_changes)} notes tagged.")
    print("Now reopen Anki and run Tools → Check Database.")


# -------------------------------------------------------------------- cli


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--col", default=DEFAULT_COL)
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("check").set_defaults(func=cmd_check)
    sub.add_parser("backup").set_defaults(func=lambda a: backup(a.col))

    f = sub.add_parser("find")
    f.add_argument("--tag")
    f.add_argument("--text", nargs="*")
    f.add_argument("--limit", type=int, default=40)
    f.set_defaults(func=cmd_find)

    d = sub.add_parser("dump")
    d.add_argument("--tag", required=True)
    d.add_argument("--out")
    d.set_defaults(func=cmd_dump)

    r = sub.add_parser("retag")
    r.add_argument("--apply", action="store_true")
    r.add_argument("--limit", type=int, default=60)
    r.set_defaults(func=cmd_retag)

    i = sub.add_parser("import")
    i.add_argument("--tsv", required=True)
    i.add_argument("--media", help="folder of PNGs to copy into collection.media")
    i.add_argument("--media-dest", default=DEFAULT_MEDIA)
    i.add_argument("--apply", action="store_true")
    i.set_defaults(func=cmd_import)

    sp = sub.add_parser("suspend")
    sp.add_argument("--guids", required=True, help="file with one GUID per line")
    sp.add_argument("--tag", help="tag to add to each listed note")
    sp.add_argument("--unsuspend", action="store_true")
    sp.add_argument("--apply", action="store_true")
    sp.set_defaults(func=cmd_suspend)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
