import sys, os, time, io, contextlib
sys.path.insert(0, "scripts"); import figrun
t0 = time.time(); lines = open(os.path.expanduser(sys.argv[1])).read().split("\n"); book = sys.argv[2]
done = set(os.listdir("../Cards/media_updates")); n = 0
for l in lines:
    p = l.split()
    if len(p) < 3: continue
    fid, pg, bx = p[0], int(p[1]), p[2]
    k = fid.split(":"); name = f"OpTech_ch{k[1]}_fig{k[2]}" if book == "optech" else p[3]
    if name + ".png" in done: continue
    with contextlib.redirect_stdout(io.StringIO()):
        figrun.crop(book, pg, name, [tuple(float(v) for v in bx.split(","))])
    n += 1
    if time.time() - t0 > 160: break
print("cropped", n)
