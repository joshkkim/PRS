import sys, os, io, contextlib
sys.path.insert(0, os.path.expanduser('~/mnt/Anki/_ClaudeProject/scripts')); import figrun
from PIL import Image
M=os.path.expanduser('~/mnt/Anki/Cards/media_updates/')
B={'14.1':(610,(35,58,302,264)),'14.10':(615,(318,488,572,698)),'14.19':(627,(120,488,503,698)),'15.3':(654,(35,55,255,337)),
'15.4':(655,(55,50,566,362)),'15.5':(658,(78,55,522,553)),'15.13':(671,(60,58,287,313)),'15.16':(674,(95,60,505,472)),
'15.20':(678,(75,40,510,649)),'15.22':(680,(50,55,313,298)),'15.28':(687,(55,70,565,576)),'15.31':(690,(90,130,302,414)),
'15.36':(703,(36,50,304,282)),'15.49':(715,(110,50,507,478)),'15.51':(716,(110,485,505,710)),'15.58':(721,(145,560,462,731)),
'15.66':(728,(38,50,572,551)),'15.69':(730,(40,40,287,674)),'15.80':(748,(118,488,464,720)),'21.1':(1164,(100,55,250,335)),
'21.2':(1164,(315,55,574,405)),'21.7':(1165,(318,535,575,653)),'21.11':(1167,(50,55,578,312)),'21.12':(1167,(160,358,462,567)),'21.30':(1183,(86,268,262,520))}
only=sys.argv[1:]
for k,(pg,b) in B.items():
    if only and k not in only: continue
    with contextlib.redirect_stdout(io.StringIO()): figrun.crop('greens', pg, f"Greens_ch{int(k.split('.')[0]):03d}_fig{k}", [b], dpi=250)
# 15.14: A on p671 + B on p672, stacked
if not only or '15.14' in only:
    with contextlib.redirect_stdout(io.StringIO()):
        figrun.crop('greens',671,'tmpA',[(195,400,397,670)],dpi=250); figrun.crop('greens',672,'tmpB',[(100,78,522,444)],dpi=250)
    a=Image.open(M+'tmpA.png'); bb=Image.open(M+'tmpB.png'); W=max(a.width,bb.width)
    s=Image.new('RGB',(W,a.height+bb.height+20),'white'); s.paste(a,((W-a.width)//2,0)); s.paste(bb,((W-bb.width)//2,a.height+20)); s.save(M+'Greens_ch015_fig15.14.png',optimize=True)
    os.makedirs(os.path.expanduser('~/mnt/Anki/_ClaudeProject/work/unused'),exist_ok=True)
    for t in ('tmpA.png','tmpB.png'): os.replace(M+t, os.path.expanduser('~/mnt/Anki/_ClaudeProject/work/unused/')+t)
print('done')
