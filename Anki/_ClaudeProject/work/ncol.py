import sys, warnings; warnings.filterwarnings("ignore")
sys.path.insert(0, "scripts"); import figrun
fitz = figrun._fitz(); d = fitz.open(figrun._pdf("neligan5_6"))
a, b, out = int(sys.argv[1]), int(sys.argv[2]), open(sys.argv[3], "w")
for p in range(a, b+1):
    pg = d[p-1]; W = pg.rect.width
    bl = [x for x in pg.get_text("blocks") if x[6] == 0]
    L = sorted([x for x in bl if x[0] < W/2 - 10], key=lambda x: x[1])
    R = sorted([x for x in bl if x[0] >= W/2 - 10], key=lambda x: x[1])
    out.write(f"\n<<p.{p}>>\n")
    for x in L + R: out.write(" ".join(x[4].split()) + "\n")
