import sys, os
from PIL import Image, ImageDraw
M=os.path.expanduser('~/mnt/Anki/Cards/media_updates/'); out=sys.argv[1]; cols=int(sys.argv[2]); tw=int(sys.argv[3]); th=int(sys.argv[4]); names=sys.argv[5:]
rows=(len(names)+cols-1)//cols
S=Image.new('RGB',(cols*tw,rows*(th+18)),'white'); dr=ImageDraw.Draw(S)
for i,n in enumerate(names):
    im=Image.open(M+n+('.png' if not n.endswith('.png') else '')).convert('RGB'); im.thumbnail((tw-8,th-8))
    x=(i%cols)*tw; y=(i//cols)*(th+18)
    dr.text((x+2,y+2),n,fill='black'); S.paste(im,(x+4,y+16))
    dr.rectangle([x+3,y+15,x+5+im.width,y+17+im.height],outline='red')
S.save(os.path.expanduser('~/mnt/Anki/_ClaudeProject/work/')+out, quality=85); print(out,S.size)
