#!/usr/bin/env python3
"""rd.py - compact source readers for update runs.
  rd.py src <book> <ch> [maxchars]   chapter body, whitespace-compacted (page markers kept)
  rd.py ise <regex>                  in-service question decks (Inservice/ISE questions 2024-2010/*.pptx) matching regex
  rd.py hoppe <heading regex>        lines under matching headings in the Hoppe in-service review
  rd.py hoppe-headings
  rd.py find <regex> [books]         passthrough to texts.py find
"""
import sys, os, re, html, zipfile, subprocess, glob
CP = os.path.expanduser("~/mnt/Anki/_ClaudeProject"); INS = os.path.expanduser("~/mnt/Inservice")
def src(book, ch, mx=10**9):
    out = subprocess.run([sys.executable, f"{CP}/scripts/texts.py", "chapter", book, str(ch), "--body"], capture_output=True, text=True).stdout
    lines = [re.sub(r"\s+", " ", l).strip() for l in out.splitlines()]
    txt = "\n".join(l for l in lines if l and not re.match(r"^\(c\) 20\d\d|^\d+_Janis_ch|^\d+ Part [IVX]+ |^Chapter \d+ ■", l))
    txt = re.sub(r"\n(?=[a-z(])", " ", txt)   # rejoin wrapped lines
    print(txt[:int(mx)])
def pptx_text(p):
    z = zipfile.ZipFile(p)
    names = sorted([n for n in z.namelist() if re.match(r"ppt/slides/slide\d+\.xml", n)], key=lambda n: int(re.findall(r"\d+", n)[0]))
    for n in names:
        x = z.read(n).decode("utf8"); out = []
        for para in re.findall(r"<a:p>(.*?)</a:p>", x, flags=re.S):
            t = "".join(re.findall(r"<a:t>(.*?)</a:t>", para, flags=re.S))
            if t.strip(): out.append(html.unescape(t.strip()))
        if out: print(f"--- s{re.findall(chr(92)+'d+', n)[0]}: " + " / ".join(out))
def hoppe():
    x = zipfile.ZipFile(f"{INS}/Hoppe inservice review.docx").read("word/document.xml").decode("utf8")
    ps = []
    for p in re.findall(r"<w:p[ >].*?</w:p>", x, flags=re.S):
        t = html.unescape("".join(re.findall(r"<w:t(?: [^>]*)?>(.*?)</w:t>", p, flags=re.S))).strip()
        if t: ps.append((t, "<w:ilvl" not in p and "<w:numPr" not in p))
    return ps
if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "src": src(*a[1:])
    elif a[0] == "ise":
        for p in sorted(glob.glob(f"{INS}/ISE questions 2024-2010/*.pptx")):
            if re.search(a[1], os.path.basename(p), re.I): print(f"##### {os.path.basename(p)}"); pptx_text(p)
    elif a[0] == "hoppe-headings": print(" | ".join(t for t, h in hoppe() if h))
    elif a[0] == "hoppe":
        on = False
        for t, h in hoppe():
            if h: on = bool(re.search(a[1], t, re.I)); 
            if on: print(("## " if h else "- ") + t)
    elif a[0] == "find": print(subprocess.run([sys.executable, f"{CP}/scripts/texts.py", "find", a[1]] + (["--book", a[2]] if len(a) > 2 else []) + ["--ctx", "1"], capture_output=True, text=True).stdout[:20000])
