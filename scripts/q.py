#!/usr/bin/env python3
"""q.py <regex> [<regex>...]  - search working collection Text fields (dedupe check). Prints guid | text."""
import sys, re, sqlite3, os
sys.path.insert(0, os.path.dirname(__file__)); import upd
con = upd.ro()
rows = con.execute("select guid, flds from notes where mid=?", (upd.MID,)).fetchall()
for t in sys.argv[1:]:
    p = re.compile(t, re.I); hits = [(g, upd.strip(f.split("\x1f")[0])) for g, f in rows if p.search(upd.strip(f.split("\x1f")[0]))]
    print(f"## {t}: {len(hits)}")
    for g, s in hits[:int(os.environ.get('QN', 8))]: print("  ", g, "|", s[:200])
