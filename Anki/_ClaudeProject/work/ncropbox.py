# direct crop: args  id  page  x0,y0,x1,y1
import sys, os, io
sys.path.insert(0, os.path.expanduser('~/mnt/Anki/_ClaudeProject/scripts'))
import figrun, figidx
from PIL import Image
fitz = figrun._fitz(); d = fitz.open(figrun._pdf('neligan5_3'))
fid, pg, box = sys.argv[1], int(sys.argv[2]), [float(v) for v in sys.argv[3].split(',')]
name = figidx.canonical('neligan5_3:' + fid)
im = Image.open(io.BytesIO(d[pg-1].get_pixmap(clip=fitz.Rect(*box), dpi=220, alpha=False).tobytes('png'))).convert('RGB')
if im.width > 1800: im = im.resize((1800, int(im.height*1800/im.width)), Image.LANCZOS)
im.save(os.path.expanduser('~/mnt/Anki/Cards/media_updates/') + name, optimize=True); print('ok', name)
