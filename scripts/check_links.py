#!/usr/bin/env python3
"""Validate every [[wikilink]] and [[Page#Heading]] anchor across the vault.

Honours frontmatter `aliases:`, so a link by alias resolves the way Obsidian
resolves it. Run this after any pass that renames headings — that is where
anchors break.

    python3 check_links.py          # broken heading anchors (the default)
    python3 check_links.py --pages  # also report links to pages that do not exist

Dead page links are deliberate here - the standard allows linking a plausible
future page. Broken ANCHORS are not: they are what a heading rename breaks.
"""
import os, re, glob, sys, collections

VAULT = os.path.expanduser("~/mnt/Vault/Medicine/Notes")
# no newlines inside a link: a stray "[[" in prose must not swallow the page
LINK = re.compile(r"(!?)\[\[([^\]|#\n]*)(#[^\]|\n]+)?(?:\|[^\]\n]*)?\]\]")
ATTACH = re.compile(r"\.(png|jpe?g|gif|svg|webp|pdf|pptx?|docx?|xlsx?|mp4|mov|canvas|excalidraw)$", re.I)


def load():
    by_name, headings = {}, {}
    for p in glob.glob(os.path.join(VAULT, "**", "*.md"), recursive=True):
        if "_claude_backup" in p:
            continue
        text = open(p, encoding="utf-8", errors="ignore").read()
        stem = os.path.basename(p)[:-3]
        by_name.setdefault(stem.lower(), p)
        m = re.search(r"^aliases:\s*$((?:\s*-.*\n)*)", text, re.M)
        if m:
            for a in re.findall(r"^\s*-\s*(.+?)\s*$", m.group(1), re.M):
                by_name.setdefault(a.strip().strip('"').lower(), p)
        headings[p] = set(h.strip() for h in re.findall(r"^#{1,6}\s+(.+?)\s*$", text, re.M))
    return by_name, headings


def main():
    # anchors are the default: dead page links are deliberate in this vault
    # (the standard permits links to pages that do not exist yet)
    anchors_only = "--pages" not in sys.argv
    by_name, headings = load()
    broken = collections.defaultdict(list)
    n = 0
    for p in glob.glob(os.path.join(VAULT, "**", "*.md"), recursive=True):
        if "_claude_backup" in p:
            continue
        text = open(p, encoding="utf-8", errors="ignore").read()
        src = os.path.relpath(p, VAULT)
        for m in LINK.finditer(text):
            embed, page, anchor = m.group(1), (m.group(2) or "").strip(), m.group(3)
            if embed or ATTACH.search(page):      # image/PDF embeds are not pages
                continue
            n += 1
            target = p if not page else by_name.get(page.lower())
            if not page and not anchor:
                continue
            if page and target is None:
                if not anchors_only:
                    broken[src].append(f"page not found: [[{page}]]")
                continue
            if anchor:
                head = anchor[1:].strip()
                if head.startswith("^"):      # block reference, not a heading
                    continue
                if head not in headings.get(target, ()):
                    where = "same page" if not page else page
                    broken[src].append(f"anchor not found: [[{page}{anchor}]]  (in {where})")
    for src in sorted(broken):
        print(f"\n=== {src}")
        for b in broken[src]:
            print(f"   {b}")
    total = sum(len(v) for v in broken.values())
    print(f"\n{n} link(s) checked, {total} broken in {len(broken)} file(s).")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
