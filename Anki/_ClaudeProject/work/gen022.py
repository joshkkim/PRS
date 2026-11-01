from PIL import Image, ImageDraw, ImageFont
import os, textwrap
M=os.path.expanduser('~/mnt/Anki/Cards/media_updates/')
def font(s):
    for p in ['/System/Library/Fonts/Supplemental/Arial.ttf','/Library/Fonts/Arial.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']:
        if os.path.exists(p): return ImageFont.truetype(p,s)
    return ImageFont.load_default()
F=font(26); FB=font(30); FS=font(22)
def box(d,xy,txt,fill,f=F,w=24):
    d.rounded_rectangle(xy,radius=14,fill=fill,outline=(60,60,60),width=3)
    lines=textwrap.wrap(txt,w); x0,y0,x1,y1=xy; h=len(lines)*34; y=(y0+y1-h)//2
    for l in lines:
        tw=d.textlength(l,font=f); d.text(((x0+x1-tw)//2,y),l,fill='black',font=f); y+=34
def arrow(d,a,b):
    d.line([a,b],fill=(60,60,60),width=5); x,y=b; d.polygon([(x,y),(x-14,y-22),(x+14,y-22)],fill=(60,60,60))
# Robin sequence (Grabb Ch. 23)
im=Image.new('RGB',(1000,820),'white'); d=ImageDraw.Draw(im)
d.text((40,25),'Robin sequence',fill='black',font=FB)
box(d,(250,90,750,200),'Micrognathic mandible',(230,238,250))
arrow(d,(500,200),(500,270))
box(d,(250,270,750,400),'Base of the tongue falls back (glossoptosis)',(230,238,250))
arrow(d,(500,400),(500,470))
box(d,(250,470,750,600),'Obstructs the retropharyngeal space (airway obstruction)',(230,238,250),w=26)
d.line([(250,335),(140,335),(140,690),(250,690)],fill=(140,140,140),width=4)
x,y=250,690; d.polygon([(x,y),(x-22,y-14),(x-22,y+14)],fill=(140,140,140))
box(d,(250,640,750,760),'Misplaced tongue may hinder palatal shelf fusion: U-shaped, isolated cleft of the palate',(245,240,225),f=FS,w=40)
im.save(M+'Gen_ch022_robin_sequence.png'); print('robin',im.size)
# ACPA team (ASPS in-service rationale)
im=Image.new('RGB',(1000,640),'white'); d=ImageDraw.Draw(im)
d.text((40,25),'ACPA-accredited cleft palate and craniofacial team',fill='black',font=FB)
box(d,(60,100,940,260),'Minimum core: speech-language pathology, surgery, orthodontics',(230,238,250),w=46)
box(d,(60,320,940,560),'Access required (not core): psychology, social work, audiology, genetics, general and pediatric dentistry, otolaryngology, pediatrics/primary care',(245,240,225),w=52)
im.save(M+'Gen_ch022_acpa_team.png'); print('acpa',im.size)
