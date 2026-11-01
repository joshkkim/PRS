#!/usr/bin/env python3
"""Step 1 of the created-date backfill. Run on your Mac BEFORE pulling the reorganized vault.

Records each note's original file-creation date (macOS birthtime), which git and Obsidian Sync
do not preserve. Prints JSON {relative/path.md: "YYYY-MM-DD"} to stdout.

    python3 export_birthtimes.py "/path/to/your/vault" > ~/birthtimes.json
"""
import os, sys, json, datetime

root = sys.argv[1] if len(sys.argv) > 1 else '.'
out = {}
for dp, dn, fn in os.walk(root):
    dn[:] = [d for d in dn if not d.startswith('.')]
    for f in fn:
        if f.endswith('.md'):
            p = os.path.join(dp, f)
            st = os.stat(p)
            t = getattr(st, 'st_birthtime', None) or min(st.st_mtime, st.st_ctime)
            out[os.path.relpath(p, root)] = datetime.date.fromtimestamp(t).isoformat()
json.dump(out, sys.stdout, indent=0, ensure_ascii=False)
print(f'{len(out)} notes recorded', file=sys.stderr)
