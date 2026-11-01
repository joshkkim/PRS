import os
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf"; FB="/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf"
M=os.path.expanduser("~/mnt/Anki/Cards/media_updates/")
def font(s,b=False): return ImageFont.truetype(FB if b else F, s)
def wrap(d,t,f,w):
    out=[]
    for para in t.split("\n"):
        line=""
        for word in para.split():
            tr=(line+" "+word).strip()
            if d.textlength(tr,font=f)<=w: line=tr
            else: out.append(line); line=word
        out.append(line)
    return out
def box(d,x,y,w,title,body,fill,fs=26):
    ft=font(fs+4,True); fb=font(fs)
    lines=wrap(d,body,fb,w-30) if body else []
    h=20+(fs+12 if title else 0)+len(lines)*(fs+8)+12
    d.rounded_rectangle([x,y,x+w,y+h],radius=14,fill=fill,outline=(60,60,60),width=2)
    yy=y+12
    if title: d.text((x+15,yy),title,font=ft,fill=(20,20,20)); yy+=fs+12
    for l in lines: d.text((x+15,yy),l,font=fb,fill=(20,20,20)); yy+=fs+8
    return h
def arrow(d,x,y1,y2):
    d.line([x,y1,x,y2-14],fill=(60,60,60),width=4); d.polygon([(x-12,y2-16),(x+12,y2-16),(x,y2)],fill=(60,60,60))
def save(im,name,h): im.crop((0,0,im.width,h)).save(M+name+".png",optimize=True); print(name)
C1=(219,234,254); C2=(254,243,199); C3=(220,252,231); C4=(254,226,226)
# 1 purpura fulminans
im=Image.new("RGB",(1000,1400),"white"); d=ImageDraw.Draw(im); y=20
d.text((30,y),"Purpura fulminans",font=font(40,True),fill="black"); y+=70
h=box(d,30,y,940,"Infection","Usually due to Neisseria meningitidis",C4); arrow(d,500,y+h,y+h+50); y+=h+50
h=box(d,30,y,940,"Syndrome","Rapidly evolving autoimmune syndrome of septic shock and hemorrhagic bullae that can result in massive desquamation; frequently fatal",C2); arrow(d,500,y+h,y+h+50); y+=h+50
h=box(d,30,y,940,"Management","Prompt recognition of the infection\nInitiation of broad-spectrum antibiotics\nMechanical ventilation\nAggressive fluid resuscitation with inotropic support",C3); y+=h+20
save(im,"Gen_ch017_purpura_fulminans",y)
# 2 aspirin
im=Image.new("RGB",(1000,1400),"white"); d=ImageDraw.Draw(im); y=20
d.text((30,y),"Aspirin before dermatologic surgery (known cardiovascular disease)",font=font(30,True),fill="black"); y+=70
h1=box(d,30,y,450,"Withhold daily aspirin","",C4); h2=box(d,520,y,450,"Continue aspirin perioperatively","",C3)
hh=max(h1,h2); arrow(d,255,y+hh,y+hh+50); arrow(d,745,y+hh,y+hh+50); y2=y+hh+50
a=box(d,30,y2,450,"Platelet rebound phenomenon","Increased thromboxane production\nDecreased fibrinolysis\nProthrombotic state",C2)
b=box(d,520,y2,450,"","No significant increase in the risk of bleeding complications after cutaneous surgery",C1)
save(im,"Gen_ch017_aspirin_dermatologic_surgery",y2+max(a,b)+20)
# 3 cherry angioma
im=Image.new("RGB",(1000,1400),"white"); d=ImageDraw.Draw(im); y=20
d.text((30,y),"Cherry angiomas (Campbell de Morgan spots)",font=font(38,True),fill="black"); y+=70
for t,b_,c in [("What","Common benign vascular lesions that appear with increasing age",C1),("Appearance","Red or purple, dome-shaped compressible papules",C4),("Location","Trunk, arms, and legs",C2),("Signs","Blanch with pressure\nMay bleed with trauma and friction",C2),("Therapy","Laser ablation or electrodessication",C3)]:
    y+=box(d,30,y,940,t,b_,c)+18
save(im,"Gen_ch017_cherry_angioma",y)
# 4 adnexal tumors
im=Image.new("RGB",(1500,1600),"white"); d=ImageDraw.Draw(im); y=20
d.text((30,y),"Cylindroma, spiradenoma and trichoepithelioma",font=font(38,True),fill="black"); y+=70
cols=[("Cylindroma","Benign adnexal tumor with eccrine and apocrine differentiation\nScalp and face; more common in women\nMay undergo malignant transformation: surgical excision, close follow-up (high recurrence rates)",C4),
      ("Spiradenoma","Well-differentiated, benign, dermal neoplasm\nSmall, solitary, painful nodule, often with a bluish hue\nMostly ages 15 to 35\nCompletely excised: reassurance and observation",C2),
      ("Trichoepithelioma","Neoplasm of follicular differentiation\nMultiple yellowish-pink translucent papules on the cheeks, eyelids and nasolabial area\nCan be confused with basal cell carcinoma\nBenign: no further measures",C3)]
hs=[box(d,30+i*485,y,465,t,b_,c,fs=24) for i,(t,b_,c) in enumerate(cols)]
y+=max(hs)+30
for i in range(3): arrow(d,30+i*485+232,y-25,y+30)
y+=30
y+=box(d,30,y,1440,"Brooke-Spiegler syndrome","Multiple spiradenomas, cylindromas, and trichoepitheliomas\nAutosomal dominant trait with variable penetrance",C1)+20
save(im,"Gen_ch017_adnexal_tumors",y)
# 5 cutis laxa
im=Image.new("RGB",(1000,1400),"white"); d=ImageDraw.Draw(im); y=20
d.text((30,y),"Cutis laxa",font=font(40,True),fill="black"); y+=70
h=box(d,30,y,940,"Defect","Defect in elastin fibers: hypoelasticity of the skin",C2); arrow(d,500,y+h,y+h+50); y+=h+50
a=box(d,30,y,450,"Healing","Scar formation and healing appear normal",C3); b=box(d,520,y,450,"Risk","Higher risk of ventral hernia formation",C4)
save(im,"Gen_ch017_cutis_laxa",y+max(a,b)+20)
