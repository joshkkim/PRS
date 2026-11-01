import sys,io; sys.path.insert(0,'scripts'); import figrun
from PIL import Image
fitz=figrun._fitz()
# usage: tpage.py out.png book:page[:x0,y0,x1,y1] ...
out=sys.argv[1]; ims=[]
for spec in sys.argv[2:]:
    parts=spec.split(':'); b=parts[0]; pg=int(parts[1])
    p=fitz.open(figrun._pdf(b))[pg-1]
    clip=fitz.Rect(*map(float,parts[2].split(','))) if len(parts)>2 else None
    ims.append(Image.open(io.BytesIO(p.get_pixmap(dpi=130,clip=clip,alpha=False).tobytes("png"))))
W=max(i.width for i in ims); H=sum(i.height for i in ims)
c=Image.new("RGB",(W,H),"white"); y=0
for i in ims: c.paste(i,(0,y)); y+=i.height
c.save(f"work/{out}"); print(c.size)
