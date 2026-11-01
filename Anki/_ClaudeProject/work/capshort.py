import re,sys
def short(t, lim=230):
    t=re.sub(r"\s+"," ",t).strip()
    t=re.sub(r"^(Figure|Fig\.?|FIGURE|TECH FIG)\s*[\w.\-]+\s*","",t)
    t=re.sub(r"\((From|Reprinted|Adapted|Modified|Courtesy|Redrawn|Data from|Used with)[^)]*\)?\.?","",t).strip()
    t=t.replace("ﬁ","fi").replace("ﬂ","fl").replace("ﬀ","ff").replace("­ ","").replace("­","")
    sents=re.split(r"(?<=[.!?])\s+(?=[A-Z(])",t); out=""
    for s in sents:
        if out and len(out)+len(s)>lim: break
        out=(out+" "+s).strip()
    if not out.endswith("."): out=out.rstrip(",;: ")+"."
    return out
