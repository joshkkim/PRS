# -*- coding: utf-8 -*-
"""Assemble Grabb ch17 card set and run the §11.10 pre-save checklist."""
import re, sys, html as _html
import ch17_assets as A

import ch17_s1_anatomy, ch17_s2_benign, ch17_s3_bcc, ch17_s4_scc
import ch17_s5_melanoma, ch17_s6_mel_tx, ch17_s7_rare

ROWS = A.ROWS
print("total rows:", len(ROWS))

errors, warnings = [], []
seen_guid, seen_stem = set(), {}

def plain(s):
    s = re.sub(r'<[^>]+>', '', s)
    return _html.unescape(s)

for i, r in enumerate(ROWS):
    g, nt, deck, text, extra, lec, miss, mich, grabb, janis, netter, addl, obo, ahid, tags = r
    ctx = f"row {i+1} guid={g}"

    # shape
    if len(r) != 15: errors.append(f"{ctx}: not 15 columns")
    if nt != "!Plastic Surgery" or deck != "!Plastic Surgery":
        errors.append(f"{ctx}: bad notetype/deck")
    if obo or ahid: errors.append(f"{ctx}: col13/col14 must be blank on new cards")
    if g in seen_guid: errors.append(f"{ctx}: duplicate GUID")
    seen_guid.add(g)

    # cloze
    idxs = sorted(set(int(m) for m in re.findall(r'\{\{c(\d+)::', text)))
    if not idxs: errors.append(f"{ctx}: no cloze in Text")
    if idxs and idxs != list(range(1, len(idxs) + 1)):
        errors.append(f"{ctx}: noncontiguous cloze indices {idxs}")
    if len(idxs) > 3: errors.append(f"{ctx}: {len(idxs)} cloze indices (max 3)")
    if text.count("{{") != text.count("}}"):
        errors.append(f"{ctx}: unbalanced cloze braces")

    # stem length (visible text minus cloze markup)
    stem = re.sub(r'\{\{c\d+::(.*?)(?:::[^}]*)?\}\}', r'\1', text)
    stem = plain(stem)
    if len(stem) > 165:
        warnings.append(f"{ctx}: stem {len(stem)} chars > 165 :: {stem[:90]}")

    # duplicate stems
    key = re.sub(r'[^a-z0-9]', '', stem.lower())
    if key in seen_stem:
        errors.append(f"{ctx}: duplicate stem of row {seen_stem[key]}")
    seen_stem[key] = i + 1

    # house style
    if re.search(r'(?<!&)&(?!(amp|nbsp|ge|le|gt|lt|mdash|ndash|quot|deg|times);)', " ".join(r[3:13])):
        errors.append(f"{ctx}: bare ampersand")
    # tags
    if not tags.strip(): errors.append(f"{ctx}: no tags")
    for t in tags.split():
        if not t.startswith("!!PSU::"): errors.append(f"{ctx}: bad tag {t}")
        for num in re.findall(r'\((\d+)\)', t):
            if len(num) != 3: errors.append(f"{ctx}: tag chapter not 3-digit: {t}")
    # needs-review consistency
    has_flag = ("[VERIFY" in extra) or ("[CONFLICT" in extra) or ("[GRABB" in extra) \
               or ("[JANIS" in extra) or ("[MICHIGAN" in extra) or ("[Note" in extra)
    has_nr = "Needs.Review" in tags
    if has_nr and not has_flag:
        warnings.append(f"{ctx}: Needs.Review tag but no bracketed marker in Extra")

    # citations on resource fields carrying prose
    for col, book in ((mich, "Michigan"), (grabb, "Grabb"), (janis, "Janis")):
        if not col.strip(): continue
        txt = plain(re.sub(r'<table.*?</table>', '', col, flags=re.S)).strip()
        txt = re.sub(r'Table [\d.\-]+\..*', '', txt).strip()
        if len(txt) > 40 and f"[{book} Ch." not in col:
            warnings.append(f"{ctx}: {book} field has prose without [{book} Ch. NN]")

    # images
    for m in re.finditer(r'<img [^>]*>', " ".join(r[3:13])):
        if "style=" not in m.group(0):
            errors.append(f"{ctx}: img without display width")
    for col in (grabb, janis, mich):
        for m in re.finditer(r'(.{6})<img', col):
            if not m.group(1).endswith("<br>"):
                errors.append(f"{ctx}: img not preceded by <br>")

print(f"\nERRORS: {len(errors)}")
for e in errors[:40]: print("  ", e)
print(f"\nWARNINGS: {len(warnings)}")
for w in warnings[:40]: print("  ", w)

# stats
import collections
nclz = collections.Counter(len(set(re.findall(r'\{\{c(\d+)::', r[3]))) for r in ROWS)
print("\ncloze index distribution:", dict(sorted(nclz.items())))
tagct = collections.Counter(t for r in ROWS for t in r[14].split())
print("\ntag usage:")
for t, c in sorted(tagct.items(), key=lambda x: -x[1]): print(f"  {c:4d}  {t}")

if not errors:
    out = "/sessions/eloquent-vibrant-goodall/mnt/Anki/Cards/ch017_Benign_and_Malignant_Dermatologic_Conditions.txt"
    n = A.write(out)
    print(f"\nwrote {n} rows -> {out}")
else:
    print("\nNOT WRITTEN - fix errors first")
    sys.exit(1)
