#!/usr/bin/env python3
"""Build Cards/ch010_Principles_of_Tissue_Expansion_supplement.txt (15-col TSV) + run the 11.10 gate + dedupe."""
import sys, os, re, html, json, sqlite3, base64, secrets, difflib
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, "_ClaudeProject", "scripts"))
from ch010_cards_b import ALL, J39
COL = os.path.join(ROOT, "joshkikm", "collection.anki2")
OUT = os.path.join(ROOT, "Cards", "ch010_Principles_of_Tissue_Expansion_supplement.txt")
GMAP = os.path.join(HERE, "ch010_guids.json")
MEDIA = os.path.join(ROOT, "Cards", "media_ch010")
GR = "!!PSU::Resources::Grabbs.Smith::Part.I::(010)_Principles_Tissue_Expansion"
JA = "!!PSU::Resources::Janis::Part.I::(006)_Tissue_Expansion"
MI = "!!PSU::Resources::Michigan.Manuel::(008)_Tissue_Expansion"
RV = "!!PSU::Resources::Review.of.PRS::(021)_Wound_Healing_and_Tissue_Expansion"
EXISTING_MEDIA_OK = {"Fig 6.1.png"}

def strip(s): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()
def render(t): return strip(re.sub(r"\{\{c\d+::(.*?)(::.*?)?\}\}", r"\1", t))
def norm(s): return re.sub(r"[^a-z0-9 ]", "", render(s).lower())

con = sqlite3.connect(f"file:{COL}?mode=ro", uri=True)
exist = con.execute("select guid, flds from notes").fetchall()
exist_guids = {g for g, _ in exist}
ps = [(g, norm(f.split("\x1f")[0])) for g, f in con.execute("select guid, flds from notes where mid=1743885539698")]
gmap = json.load(open(GMAP)) if os.path.exists(GMAP) else {}
fails, warns, rows = [], [], []
seen = set()
for i, c in enumerate(ALL, 1):
    t = c["t"]; x = c.get("x", ""); m = c.get("m", ""); g = c.get("g", ""); j = c.get("j", ""); a = c.get("a", "")
    r = render(t); F = lambda msg: fails.append(f"#{i} {msg}: {r}")
    # ---- A/B/E gate
    if len(r) > 160: F(f"B1 stem {len(r)}>160")
    idx = set(re.findall(r"\{\{c(\d+)::", t))
    if not idx: F("no cloze")
    if len(idx) > 3: F("B2 >3 indices")
    if sorted(idx) != [str(k) for k in range(1, len(idx) + 1)]: F("cloze indices not contiguous")
    for ans, hint in re.findall(r"\{\{c\d+::(.*?)(?:::(.*?))?\}\}", t):
        if len(strip(ans).split()) > 8: F("B3 answer >8 words")
        if hint and "/" not in hint: F("B3 hint not a/b")
        if re.search(r"\([A-Z]{2,}\)", ans): F("A4 (ABBR) in cloze")
    nohint = re.sub(r"\{\{c\d+::(.*?)(::.*?)?\}\}", r"\1", t)
    if ";" in nohint.replace("&nbsp;", ""): F("A4 semicolon")
    if re.search(r"\([^)]{4,}\)", strip(nohint)): F("A4 parenthetical")
    if re.search(r"[–—]|e\.g\.|i\.e\.|[<>≥≤~×&]", strip(nohint)): F("A4/E1 symbol")
    if re.search(r"\b(Grabb|Janis|Michigan|Neligan|in-service|studies show|is described as|is considered)\b", r, re.I): F("A1/A3 attribution or hedge")
    if re.search(r"\b[A-Z]{4,}\b", r) and not re.search(r"SPECTRUM|VEGF", r): F("A5 capitals")
    if re.search(r"\d(mm|cm|mL|cc|weeks|days|months)\b", r): F("E1 number-unit spacing")
    if not r.endswith("."): F("stem not a sentence")
    # ---- C gate (Extra)
    for line in [l for l in x.split("<br>") if l]:
        if line.endswith(".") : F("C1 extra terminal period")
        if line.startswith("[") and not re.match(r"\[(GRABB|MICHIGAN|VERIFY|CONFLICT):", line): F("C3 bracket")
        if re.match(r"[A-Z][a-z]", line) and not line.startswith("["): F("C1 extra capitalised fragment")
    # ---- E4 / F1 evidence
    res = [m, g, j, a]
    if not any(re.search(r"\[[A-Z][^\]]*\]", strip(f)) for f in res): F("F1 no source statement")
    for nm, f, tok in (("mich", m, "[Michigan Ch. 8]"), ("grabb", g, "[Grabb Ch. 10]")):
        if f and tok not in f: F(f"E4 {nm} token")
    for f in res:
        for src in re.findall(r'<img[^>]*src="([^"]+)"', f):
            if src not in EXISTING_MEDIA_OK and not os.path.exists(os.path.join(MEDIA, src)): F(f"D2 media missing {src}")
        if "<img" in f and "style=\"width:" not in f: F("D2 width")
    if "<img" in t: F("D2 image in Text")
    # ---- dedupe
    n = norm(t)
    if n in seen: F("B7 duplicate within file")
    seen.add(n)
    best = max(((difflib.SequenceMatcher(None, n, e).ratio(), eg, e) for eg, e in ps), default=(0, "", ""))
    if best[0] >= 0.72: warns.append(f"#{i} sim {best[0]:.2f} vs {best[1]}: {r}\n      existing: {best[2]}")
    # ---- tags
    tags = [GR]
    if "[Janis Ch. 6]" in j or 'src="Fig 6.1.png"' in j: tags.append(JA)
    if m: tags.append(MI)
    if "[Review of PRS" in a: tags.append(RV)
    tags += c.get("tags", [])
    if 'Janis_ch39' in j and J39 not in tags: tags.append(J39)
    # ---- guid (stable across rebuilds)
    key = n
    if key not in gmap:
        while True:
            gd = base64.b64encode(secrets.token_bytes(8)).decode()[:10]
            if gd not in exist_guids and gd not in gmap.values() and "\t" not in gd: break
        gmap[key] = gd
    row = [gmap[key], "!Plastic Surgery", "!Plastic Surgery", t, x, "", "", m, g, j, "", a, "", "", " ".join(tags)]
    assert len(row) == 15 and not any("\t" in v or "\n" in v for v in row)
    rows.append(row)
json.dump(gmap, open(GMAP, "w"), indent=0)
hdr = "#separator:tab\n#html:true\n#guid column:1\n#notetype column:2\n#deck column:3\n#tags column:15\n"
open(OUT, "w", encoding="utf-8").write(hdr + "\n".join("\t".join(r) for r in rows) + "\n")
L = [len(render(c["t"])) for c in ALL]
print(f"cards {len(rows)} | stem median {sorted(L)[len(L)//2]} max {max(L)} | FAILS {len(fails)} | sim-warnings {len(warns)}")
print("\n".join(fails)); print("\n".join(warns))
