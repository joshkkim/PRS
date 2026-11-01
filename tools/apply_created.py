#!/usr/bin/env python3
"""Step 2 of the created-date backfill. Run AFTER pulling the reorganized vault.

Fills `created:` only where it is empty, using the dates captured by export_birthtimes.py.
Old paths are mapped to new paths with Notes/90 System/rename-map.json. Never overwrites a date.

    python3 apply_created.py "/path/to/vault" ~/birthtimes.json
"""
import os, re, sys, json

root, bt_file = sys.argv[1], sys.argv[2]
bt = json.load(open(bt_file))
moves = json.load(open(os.path.join(root, 'Notes/90 System/rename-map.json')))['moves']
old_for = {new: old for old, new in moves}
filled = skipped = 0
for dp, dn, fn in os.walk(os.path.join(root, 'Notes')):
    dn[:] = [d for d in dn if not d.startswith('.')]
    for f in fn:
        if not f.endswith('.md'):
            continue
        p = os.path.join(dp, f)
        rel = os.path.relpath(p, root)
        date = bt.get(old_for.get(rel, rel))
        t = open(p, encoding='utf-8').read()
        m = re.match(r'^---\n(.*?)\n---\n', t, re.S)
        if not date or not m:
            skipped += 1
            continue
        fm = m.group(1)
        if re.search(r'^created:\s*\S', fm, re.M) and not re.search(r'^created:\s*(null|""|\'\')\s*$', fm, re.M):
            continue
        if re.search(r'^created:', fm, re.M):
            fm = re.sub(r'^created:.*$', f'created: {date}', fm, count=1, flags=re.M)
        else:
            fm = f'created: {date}\n' + fm
        open(p, 'w', encoding='utf-8').write('---\n' + fm + '\n---\n' + t[m.end():])
        filled += 1
print(f'filled {filled}; no date available for {skipped}')
