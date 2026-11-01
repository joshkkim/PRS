#!/usr/bin/env python3
"""
build_remediation.py — turn a chapter edit plan (chNNN_edits.py) into
  audit/chNNN_remediation.tsv   15-column update rows (existing GUIDs only)
  audit/chNNN_suspend.txt       GUIDs for `anki_tools.py suspend --tag !!PSU::Proposed.Delete`
  audit/chNNN_before_after.md   review table
  audit/chNNN_log.jsonl         one line per note: guid, action, reason, before, after

Usage: python3 build_remediation.py ch003 "(003)_Management_of_Scars"
Run from the Anki folder (the one holding joshkikm/ and _ClaudeProject/).
"""
import sys, os, re, json, html, sqlite3, importlib.util, datetime

MID = 1743885539698
COL = "joshkikm/collection.anki2"
MEDIA = "joshkikm/collection.media"
AUDIT = "_ClaudeProject/audit"
NAMES = ["Text", "Extra", "Lecture Notes", "Missed Questions", "Michigan Manual",
         "Grabbs and Smith", "Janis Essentials", "Netter Anatomy", "Additional Resources",
         "One by one", "ankihub_id"]
BOOK_TOKEN = {4: "Michigan", 5: "Grabb", 6: "Janis"}
PD = "!!PSU::Proposed.Delete"


def strip(t):
    return html.unescape(re.sub(r"<[^>]+>", "", t.replace("<br>", " "))).strip()


def is_ai(nid, guid):
    st = datetime.datetime.fromtimestamp(nid / 1000).strftime("%Y-%m-%d %H:%M")
    return st != "2026-07-06 03:01" or bool(re.fullmatch(r"[A-Za-z0-9+/]{10}", guid))


# ---------------------------------------------------------------- normalizer
def norm_ranges(s):
    """User convention: '3 to 5 weeks' for worded ranges, '20-40%' for percent ranges."""
    s = s.replace("&mdash;", " - ").replace(" — ", " - ").replace("—", " - ")
    s = s.replace("&nbsp;", " ")
    # en dash between numbers
    def rep(m):
        a, b, tail = m.group(1), m.group(2), m.group(3)
        if tail.startswith("%"):
            return f"{a}-{b}{tail}"
        return f"{a} to {b}{tail}"
    s = re.sub(r"(\d+(?:\.\d+)?)\s*–\s*(\d+(?:\.\d+)?)(%|\b)", rep, s)
    # '30% to 50%' -> '30-50%'
    s = re.sub(r"(\d+(?:\.\d+)?)% to (\d+(?:\.\d+)?)%", r"\1-\2%", s)
    # '50 to 80%' (percent only on second) -> '50-80%'
    s = re.sub(r"(\d+(?:\.\d+)?) to (\d+(?:\.\d+)?)%", r"\1-\2%", s)
    # '3-5 weeks' (hyphen between numbers followed by a unit word) -> '3 to 5 weeks'
    s = re.sub(r"(?<![\w.])(\d+(?:\.\d+)?)-(\d+(?:\.\d+)?)(?= (?:weeks?|days?|months?|years?|hours?|minutes?|mm|cm|mL|mg|Gy|mmHg|degrees|cases))", r"\1 to \2", s)
    s = re.sub(r"[ \t]+", " ", s)
    return s


def ensure_period(text):
    t = text.rstrip()
    if re.search(r"</div>\s*$", t):
        return text
    if t and t[-1] not in ".?!}" and not t.endswith(">"):
        return t + "."
    return t


def add_figure(field, fig):
    """Append caption + <img> on its own line if the image is not already present."""
    if fig["file"] in field:
        return field
    block = f'{fig["caption"]}<br><img src="{fig["file"]}" style="width: {fig["width"]}px;">'
    token = re.search(r"\s*(<br>)?\s*\[(Grabb|Janis|Michigan) Ch\. \d+\]\s*$", field)
    if token:
        base = field[: token.start()].rstrip()
        tok = token.group(0).strip()
        tok = re.sub(r"^<br>\s*", "", tok)
        return (base + "<br>" if base else "") + block + "<br>" + tok
    return (field.rstrip() + "<br>" if field.strip() else "") + block


def clozes(t):
    return sorted({int(n) for n in re.findall(r"\{\{c(\d+)::", t)})


def main():
    ch, tagfrag = sys.argv[1], sys.argv[2]
    spec = importlib.util.spec_from_file_location("edits", f"{AUDIT}/{ch}_edits.py")
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    E = mod.E
    con = sqlite3.connect(COL)
    if tagfrag.endswith(".txt"):  # archival TSV: audit exactly the GUIDs it lists
        guids = [l.split("\t")[0].strip() for l in open(tagfrag, encoding="utf-8") if l.strip() and not l.startswith("#")]
        rows = [r for g in guids for r in con.execute("select id,guid,tags,flds from notes where mid=? and guid=?", (MID, g))]
    else:
        rows = con.execute("select id,guid,tags,flds from notes where mid=? and tags like ?",
                           (MID, f"%{tagfrag}%")).fetchall()
    notes = {g: (nid, tags, flds.split("\x1f")) for nid, g, tags, flds in rows}
    ai = {g for g, (nid, _, _) in notes.items() if is_ai(nid, g)}
    missing_plan = sorted(ai - set(E))
    unknown = sorted(set(E) - set(notes))
    if unknown:
        sys.exit(f"edit plan names GUIDs not in the collection: {unknown}")
    for g in missing_plan:  # no plan entry = passes review; still gets mechanical normalization
        E[g] = {"action": "keep", "reason": "passes"}
    media = set(os.listdir(MEDIA))

    tsv, susp, log, table = [], [], [], []
    counts = {"edit": 0, "keep": 0, "normalized": 0, "suspend": 0, "fig": 0}
    warnings = []
    for g, plan in E.items():
        nid, tags, fl = notes[g]
        fl = (fl + [""] * 11)[:11]
        before = list(fl); before_tags = tags.strip()
        act = plan["action"]
        if act == "suspend":
            susp.append(g); counts["suspend"] += 1
            log.append({"guid": g, "action": "suspend", "reason": plan["reason"],
                        "before": strip(fl[0])})
            table.append((g, "SUSPEND", strip(fl[0]), "—", plan["reason"]))
            continue
        new = list(fl)
        if plan.get("text") is not None:
            new[0] = plan["text"]
        if plan.get("extra") is not None:
            ex = plan["extra"]
            if "{TABLE}" in ex:
                m = re.search(r"<table.*?</table>", fl[1], re.S)
                ex = ex.replace("{TABLE}", m.group(0) if m else "")
            new[1] = ex
        if plan.get("addres") is not None:
            new[8] = (new[8] + "<br>" if new[8].strip() else "") + plan["addres"]
        for col, pat, rep in plan.get("src_sub", []):
            new[col] = re.sub(pat, rep, new[col], flags=re.S)
        tagset = tags.split()
        for fig in plan.get("fig", []):
            if fig["file"] not in media:
                warnings.append(f"{g}: figure {fig['file']} not in collection.media"); continue
            new[fig["col"]] = add_figure(new[fig["col"]], fig); counts["fig"] += 1
            if fig.get("tag") and fig["tag"] not in tagset:
                tagset.append(fig["tag"])
        for t in plan.get("tags_add", []):
            if t not in tagset: tagset.append(t)
        for t in plan.get("tags_rm", []):
            if t in tagset: tagset.remove(t)
        # mechanical normalization on Text and Extra (all non-suspended notes)
        new[0] = ensure_period(norm_ranges(new[0]))
        new[1] = norm_ranges(new[1])
        # validation
        stem = strip(new[0])
        if len(stem) > 160: warnings.append(f"{g}: stem {len(stem)} chars > 160")
        ci = clozes(new[0])
        if not ci: warnings.append(f"{g}: no cloze in Text")
        if ci and ci != list(range(1, len(ci) + 1)): warnings.append(f"{g}: cloze indices {ci} not contiguous")
        old_ci = clozes(fl[0])
        if set(old_ci) - set(ci): warnings.append(f"{g}: cloze indices removed {sorted(set(old_ci)-set(ci))} -> empty card(s); run Tools > Empty Cards")
        if len(ci) > 3: warnings.append(f"{g}: {len(ci)} cloze indices")
        for m in re.finditer(r'<img[^>]*src="([^"]+)"', "\x1f".join(new)):
            if m.group(1) not in media: warnings.append(f"{g}: img {m.group(1)} missing from media")
        changed = new != fl or " ".join(tagset) != before_tags
        if act == "keep" and not changed:
            counts["keep"] += 1
            log.append({"guid": g, "action": "keep", "reason": plan["reason"]})
            continue
        counts["edit" if act == "edit" else "normalized"] += 1
        tsv.append("\t".join([g, "!Plastic Surgery", "!Plastic Surgery"]
                             + [f.replace("\t", " ").replace("\n", " ") for f in new]
                             + [" ".join(tagset)]))
        diff = {NAMES[i]: {"before": fl[i], "after": new[i]} for i in range(11) if fl[i] != new[i]}
        if " ".join(tagset) != before_tags: diff["tags"] = {"before": before_tags, "after": " ".join(tagset)}
        log.append({"guid": g, "action": act if act == "edit" else "normalize", "reason": plan["reason"], "diff": diff})
        what = ", ".join(k for k in diff)
        table.append((g, act.upper() if act == "edit" else "NORMALIZE", strip(fl[0]),
                      strip(new[0]) if fl[0] != new[0] else "(stem unchanged)",
                      f"{plan['reason']} [{what}]"))

    os.makedirs(AUDIT, exist_ok=True)
    with open(f"{AUDIT}/{ch}_remediation.tsv", "w", encoding="utf-8") as fh:
        fh.write("#separator:tab\n#html:true\n#guid column:1\n#notetype column:2\n#deck column:3\n#tags column:15\n")
        fh.write("\n".join(tsv) + "\n")
    with open(f"{AUDIT}/{ch}_suspend.txt", "w", encoding="utf-8") as fh:
        fh.write("\n".join(susp) + "\n")
    with open(f"{AUDIT}/{ch}_log.jsonl", "w", encoding="utf-8") as fh:
        for r in log: fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    with open(f"{AUDIT}/{ch}_before_after.md", "w", encoding="utf-8") as fh:
        fh.write(f"# {ch} before/after ({datetime.date.today()})\n\n")
        fh.write(f"AI notes in chapter: {len(ai)} · edited: {counts['edit']} · normalized only: {counts['normalized']} · unchanged: {counts['keep']} · suspend+Proposed.Delete: {counts['suspend']} · figure placements: {counts['fig']}\n\n")
        fh.write("| GUID | Action | Before (stem) | After (stem) | Reason [fields touched] |\n|---|---|---|---|---|\n")
        for g, a, b, c, r in table:
            esc = lambda s: re.sub(r"\{\{c(\d+)::(.*?)(?:::[^}]*)?\}\}", r"{c\1: \2}", s).replace("|", "\\|")
            fh.write(f"| `{g}` | {a} | {esc(b)} | {esc(c)} | {esc(r)} |\n")
        kept = [(g, strip(notes[g][2][0])) for g, p in E.items() if p["action"] == "keep" and not any(l["guid"] == g and l["action"] == "normalize" for l in log)]
        fh.write(f"\n## Left alone ({len(kept)})\n\n| GUID | Stem | Why |\n|---|---|---|\n")
        for g, s in kept:
            s2 = re.sub(r"\{\{c(\d+)::(.*?)(?:::[^}]*)?\}\}", r"{c\1: \2}", s).replace("|", "\\|")
            fh.write(f"| `{g}` | {s2} | {E[g]['reason']} |\n")
        if warnings:
            fh.write("\n## Warnings\n\n" + "\n".join(f"- {w}" for w in warnings) + "\n")
    print(json.dumps(counts))
    print(f"TSV rows: {len(tsv)}  suspend: {len(susp)}  warnings: {len(warnings)}")
    for w in warnings: print("  ⚠", w)


if __name__ == "__main__":
    main()
