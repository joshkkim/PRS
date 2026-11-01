#!/usr/bin/env python3
"""Schema + integrity checker for Obsidian clinical pages.

Checks a page against `Clinical Page Standard.md`. Run it on every page you
create or modify; a page is not done until it reports zero ERRORs.

Usage:  python3 verify_page.py <file.md> [file2.md ...]
        python3 verify_page.py --all          # every clinical page in the vault
Exit 0 = all pass. Exit 1 = at least one page has an ERROR.

`--all` skips templates, everything in `(4) Administrative/`, and any page tagged
`Clinical/Administrative` — workflow pages are deliberately outside the Standard.
"""
import sys, os, re, glob, json

VAULT = os.path.expanduser("~/mnt/Vault/Medicine/Notes")

OPERATIVE = ["Overview", "Indications", "Contraindications", "Anatomy",
             "Classification & Decision Making", "Evaluation", "Equipment",
             "Bedside Setup", "OR Setup", "Steps", "Critical Steps",
             "Attending Deviations", "Complications", "Postoperative Care",
             "Pearls", "Exam Points", "Outcomes & Evidence", "History",
             "My Notes", "Links"]

CONSULT = ["Overview", "Indications", "Contraindications", "Anatomy",
           "Classification & Decision Making", "Evaluation", "Equipment",
           "Bedside Setup", "Steps", "Critical Steps", "Attending Deviations",
           "Complications", "Disposition & Follow-Up", "Pearls", "Exam Points",
           "Outcomes & Evidence", "History", "My Notes", "Links"]

PATHOLOGY = ["Overview", "Epidemiology & Risk Factors", "Pathophysiology", "Anatomy",
             "Presentation & Examination", "Workup", "Classification & Decision Making",
             "Differential Diagnosis", "Management", "Complications", "Pearls",
             "Exam Points", "Outcomes & Evidence", "History", "My Notes", "Links"]

# canonical order per type; "Bedside Setup" is required only when setting is bedside or both
REQUIRED = {"operative": OPERATIVE, "consult": CONSULT, "pathology": PATHOLOGY}
OPTIONAL = {"operative": {"Bedside Setup"}, "consult": {"OR Setup"}, "pathology": set()}
BOTH_EXTRA = ["Bedside Setup", "OR Setup"]

ORDER = {k: {n: i for i, n in enumerate(v)} for k, v in REQUIRED.items()}


def frontmatter(text):
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end < 0:
        return {}
    fm = {}
    for line in text[3:end].splitlines():
        m = re.match(r"^(\w+):\s*(.*)$", line)
        if m:
            fm[m.group(1)] = m.group(2).strip().strip('"')
    return fm


def check(path):
    errors, warns = [], []
    text = open(path, encoding="utf-8").read()
    fm = frontmatter(text)
    body = text
    ptype = fm.get("page_type", "")
    setting = fm.get("setting", "")

    if ptype not in REQUIRED:
        errors.append(f"frontmatter page_type missing or invalid (got {ptype!r}); "
                      f"expected one of {list(REQUIRED)}")
        return errors, warns

    headings = re.findall(r"^##\s+(.+?)\s*$", body, re.M)
    hset = set(headings)

    # --- required sections ---
    need = [x for x in REQUIRED[ptype]
            if x not in OPTIONAL[ptype] or setting in ("both", "bedside")]
    for s in need:
        if s not in hset:
            errors.append(f"missing required section: ## {s}")

    # --- unknown sections ---
    known = set(need) | OPTIONAL[ptype]
    for h in headings:
        if h not in known:
            warns.append(f"non-canonical section: ## {h}")

    # --- TOC present and anchors resolve ---
    if "[!summary]" not in body:
        errors.append("no Contents callout ([!summary]) at top of page")
    anchors = re.findall(r"\[\[#([^\]|]+?)\]\]", body)
    if not anchors:
        errors.append("Contents callout has no [[#Heading]] links")
    all_heads = set(re.findall(r"^#{1,6}\s+(.+?)\s*$", body, re.M))
    for a in anchors:
        if a.strip() not in all_heads:
            errors.append(f"TOC anchor does not resolve to a heading: [[#{a}]]")
    # every required section should be reachable from the TOC
    for s in need:
        if s in hset and s not in [a.strip() for a in anchors]:
            warns.append(f"section not linked from Contents: ## {s}")

    # --- section order ---
    idx = [(ORDER[ptype].get(h), h) for h in headings if h in ORDER[ptype]]
    seq = [i for i, _ in idx]
    if seq != sorted(seq):
        warns.append("canonical sections are out of standard order")

    # --- footnotes never inside callouts ---
    for n, line in enumerate(body.splitlines(), 1):
        if line.lstrip().startswith(">") and re.search(r"\[\^[^\]]+\]", line):
            errors.append(f"footnote inside a callout at line {n}")

    # --- footnote integrity ---
    defs = set(re.findall(r"^\[\^([^\]]+)\]:", body, re.M))
    refs = set(re.findall(r"\[\^([^\]]+)\](?!:)", body))
    for r in refs - defs:
        errors.append(f"footnote [^{r}] referenced but never defined")
    for d in defs - refs:
        warns.append(f"footnote [^{d}] defined but never referenced")

    # --- PHI scan ---
    if re.search(r"\b\d{1,2}[- ]year[- ]old\b", body, re.I):
        errors.append("possible PHI: an age appears in the text")
    if re.search(r"\bMRN\b", body):
        warns.append("the string 'MRN' appears — confirm it is generic instruction, not an identifier")

    # --- voice / filler ---
    FILLER = [r"\bit is important to note\b", r"\bit should be noted\b", r"\bmay consist of\b",
              r"\bcan be considered\b", r"\bplays a (?:crucial|vital|key) role\b",
              r"\bin the realm of\b", r"\bdelve\b", r"\bIt'?s worth noting\b",
              r"\bnot only\b.{0,40}\bbut also\b", r"\bserves as a\b"]
    for pat in FILLER:
        for m in re.finditer(pat, body, re.I):
            ln = body[:m.start()].count("\n") + 1
            warns.append(f"filler phrase at line {ln}: {m.group(0)!r}")

    # --- Critical Steps must state a failure downside ---
    cs = re.search(r"^## Critical Steps\s*$(.*?)(?=^## |\Z)", body, re.M | re.S)
    if cs:
        bullets = [b for b in cs.group(1).splitlines() if b.strip().startswith("- ")]
        bad = [b for b in bullets if not re.search(r"\*Failure:|\bFailure:", b)]
        for b in bad:
            warns.append(f"Critical Step without a stated failure: {b.strip()[:70]}")
        if not bullets:
            warns.append("Critical Steps section has no bullets")

    # --- Attending Deviations semantics ---
    ad = re.search(r"^## Attending Deviations\s*$(.*?)(?=^## |\Z)", body, re.M | re.S)
    if ad:
        rows = [r for r in ad.group(1).splitlines()
                if r.strip().startswith("|") and not re.match(r"^\|[\s\-:|]+\|$", r.strip())]
        rows = [r for r in rows if "Deviates at" not in r]
        for r in rows:
            cells = [c.strip() for c in r.strip().strip("|").split("|")]
            if len(cells) >= 3 and cells[0] and not cells[1]:
                warns.append(f"Attending Deviation row names no step it deviates from: {cells[0]}")

    # --- Steps depth ---
    st = re.search(r"^## Steps\s*$(.*?)(?=^## |\Z)", body, re.M | re.S)
    if st:
        numbered = re.findall(r"^#####\s+\d+\.", st.group(1), re.M)
        if len(numbered) < 5:
            warns.append(f"Steps has only {len(numbered)} numbered steps — expected 5+ for a procedural page")
        for blk in re.split(r"^(?=#####\s+\d+\.)", st.group(1), flags=re.M)[1:]:
            title = blk.splitlines()[0].lstrip("# ").strip()
            for marker in ("*Endpoint:*", "*Pitfall:*"):
                if marker not in blk:
                    warns.append(f"Step without {marker.strip('*:')}: {title[:60]}")

    return errors, warns


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return 0
    if args[0] == "--all":
        files = []
        for p in glob.glob(os.path.join(VAULT, "**", "*.md"), recursive=True):
            if "/Templates/" in p or "_claude_backup" in p or "/(4) Administrative/" in p:
                continue
            txt = open(p, encoding="utf-8", errors="ignore").read()
            if not re.search(r"^\s*-\s*Clinical\s*$", txt, re.M):
                continue
            if re.search(r"^\s*-\s*Clinical/Administrative\s*$", txt, re.M):
                continue
            files.append(p)
    else:
        files = args
    bad = 0
    for f in sorted(files):
        e, w = check(f)
        if e or w:
            print(f"\n=== {os.path.relpath(f, VAULT)}")
            for x in e:
                print(f"  ERROR  {x}")
            for x in w:
                print(f"  warn   {x}")
        if e:
            bad += 1
    print(f"\n{len(files)} page(s) checked, {bad} with errors.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
