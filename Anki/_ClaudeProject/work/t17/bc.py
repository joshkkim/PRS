# batch crop: lines "book page name x0,y0,x1,y1 [x0,y0,x1,y1...]" ; margin m added to every box (default 3)
import sys, os, subprocess
sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import figrun
m = float(os.environ.get("M", "3"))
for line in open(sys.argv[1]):
    line = line.strip()
    if not line or line.startswith("#"): continue
    p = line.split(); book, pg, name = p[0], int(p[1]), p[2]
    bx = []
    for b in p[3:]:
        x0, y0, x1, y1 = [float(v) for v in b.split(",")]
        bx.append((x0 - m, y0 - m, x1 + m, y1 + m))
    figrun.crop(book, pg, name, bx)
