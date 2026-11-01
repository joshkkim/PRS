# -*- coding: utf-8 -*-
"""§11.10 pre-save checklist validator for the ch49 WIP file."""
import re, sys, os, collections, html

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ch49_Fat_Grafting_WIP.txt")
lines = [l.rstrip("\n") for l in open(P, encoding="utf-8")]
rows = [l for l in lines if not l.startswith("#")]
problems = []

guids = collections.Counter()
firsts = collections.Counter()

for i, l in enumerate(rows, 1):
    c = l.split("\t")
    if len(c) != 15:
        problems.append("row %d: %d columns" % (i, len(c)))
        continue
    guid, nt, deck, text, extra = c[0], c[1], c[2], c[3], c[4]
    tags = c[14]
    guids[guid] += 1
    if nt != "!Plastic Surgery" or deck != "!Plastic Surgery":
        problems.append("row %d: bad notetype/deck" % i)

    # cloze validity
    idxs = sorted(set(int(m) for m in re.findall(r"\{\{c(\d+)::", text)))
    if not idxs:
        problems.append("row %d: NO CLOZE" % i)
    else:
        if idxs != list(range(1, len(idxs) + 1)):
            problems.append("row %d: non-contiguous cloze %s" % (i, idxs))
        if len(idxs) > 3:
            problems.append("row %d: %d cloze indices" % (i, len(idxs)))
    if text.count("{{") != text.count("}}"):
        problems.append("row %d: unbalanced cloze braces" % i)

    # stem length (strip cloze markup + html)
    plain = re.sub(r"\{\{c\d+::(.*?)(?:::.*?)?\}\}", r"\1", text)
    plain = re.sub(r"<[^>]+>", "", plain)
    if len(plain) > 165:
        problems.append("row %d: stem %d chars > 165 :: %s" % (i, len(plain), plain[:90]))

    # cloze answer length
    for a in re.findall(r"\{\{c\d+::(.*?)(?:::.*?)?\}\}", text):
        if len(re.sub(r"<[^>]+>", "", a)) > 70:
            problems.append("row %d: long cloze answer (%d) %s" % (i, len(a), a[:60]))

    firsts[plain.strip().lower()] += 1

    # ampersand rule (allow html entities)
    for fld_name, fld in (("text", text), ("extra", extra)):
        for m in re.finditer(r"&", fld):
            if not re.match(r"&[a-zA-Z]+;|&#\d+;", fld[m.start():m.start() + 10]):
                problems.append("row %d: bare '&' in %s" % (i, fld_name))
                break

    # tags
    if not tags.strip():
        problems.append("row %d: no tags" % i)
    for t in tags.split():
        for n in re.findall(r"\((\d+)\)", t):
            if len(n) != 3:
                problems.append("row %d: tag chapter not 3-digit: %s" % (i, t))
    if "!!PSU::Resources::Grabbs.Smith::Part.V::(049)_Fat_Grafting_in_Plastic_Surgery" not in tags.split():
        problems.append("row %d: missing primary Grabb tag" % i)

    # citation format in resource fields
    for col, book in ((7, "Michigan"), (8, "Grabb"), (9, "Janis")):
        f = c[col]
        if not f.strip():
            continue
        stripped = re.sub(r"<table.*?</table>", "", f, flags=re.S)
        stripped = re.sub(r"<img[^>]*>", "", stripped)
        stripped = re.sub(r"<[^>]+>", "", stripped).strip()
        if len(stripped) > 25 and ("[%s Ch." % book) not in f:
            problems.append("row %d: col %d (%s) prose without [%s Ch. NN]" % (i, col + 1, book, book))

    # caption style
    for m in re.finditer(r"\b(FIGURE|Fig\.?)\s+\d", l):
        if m.group(1) != "Fig." or "Landmark" in l[max(0, m.start() - 200):m.start()]:
            pass
    if re.search(r"\bFIGURE \d", l) or re.search(r"\bFig \d", l):
        problems.append("row %d: non-standard figure caption label" % i)

    # img must carry a width and sit after a <br>
    for m in re.finditer(r"<img [^>]*>", l):
        if "style=\"width:" not in m.group(0):
            problems.append("row %d: <img> without width" % i)
        if l[max(0, m.start() - 4):m.start()] != "<br>":
            problems.append("row %d: <img> not on its own line" % i)

dups = [g for g, n in guids.items() if n > 1]
if dups:
    problems.append("duplicate GUIDs: %s" % dups)
dupf = [t for t, n in firsts.items() if n > 1]
for t in dupf:
    problems.append("duplicate first field: %s" % t[:90])

# spelling watchlist
WATCH = {"collage ": "collagen", "deinnervated": "denervated", "meshs": "meshes",
         "maligancies": "malignancies", "recieved": "received", "adipocye": "adipocyte",
         "lipoaspriate": "lipoaspirate", "centrifugtion": "centrifugation",
         "occured": "occurred", "seperat": "separat", "recepient": "recipient",
         "irradiaton": "irradiation", "necrossis": "necrosis"}
blob = "\n".join(rows).lower()
for bad, good in WATCH.items():
    if bad in blob:
        problems.append("possible typo '%s' (should be '%s')" % (bad, good))

print("rows: %d   unique GUIDs: %d" % (len(rows), len(guids)))
if problems:
    print("\n--- %d PROBLEMS ---" % len(problems))
    for p in problems:
        print(" *", p)
else:
    print("ALL CHECKS PASS")
