import sys; sys.path.insert(0,'/sessions/'+__import__('os').environ.get('USER','')+'/mnt/Anki/_ClaudeProject/scripts')
import os; sys.path.insert(0, os.path.expanduser('~/mnt/Anki/_ClaudeProject/scripts')); import figrun
from PIL import Image, ImageDraw
fitz=figrun._fitz()
out=sys.argv[1]; ims=[]
for spec in sys.argv[2:]:
    b,p=spec.rsplit(':',1); doc=fitz.open(figrun._pdf(b)); pg=doc[int(p)-1]
    z=0.9; pix=pg.get_pixmap(matrix=fitz.Matrix(z,z)); im=Image.frombytes("RGB",[pix.width,pix.height],pix.samples)
    d=ImageDraw.Draw(im)
    for v in range(0,int(pg.rect.width),50): d.line([(v*z,0),(v*z,im.height)],fill=(255,0,0)); d.text((v*z+2,2),str(v),fill=(255,0,0))
    for v in range(0,int(pg.rect.height),50): d.line([(0,v*z),(im.width,v*z)],fill=(0,0,255)); d.text((2,v*z+2),str(v),fill=(0,0,255))
    d.text((im.width//2,im.height-12),spec,fill=(0,0,0)); ims.append(im)
W=sum(i.width for i in ims); H=max(i.height for i in ims); S=Image.new("RGB",(W,H),"white"); x=0
for i in ims: S.paste(i,(x,0)); x+=i.width
S.save(out, quality=80); print(out,S.size)
