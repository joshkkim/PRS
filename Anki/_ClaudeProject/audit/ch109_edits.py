# Remediation plan — Grabb ch109 Abdominal Wall Reconstruction: 93 earlier-AI notes (June import).
# Figures already sit on 25 notes; 109.1 (wall layers) is propagated to the remaining layer-anatomy cards.
G109='!!PSU::Resources::Grabbs.Smith::Part.IX::(109)_Abdominal_Wall_Reconstruction'
NR='!!PSU::Needs.Review'
F1091={'col':5,'caption':'Figure 109.1. Muscular layers, fascial layers, and neurovascular bundles of the abdominal wall.','file':'109.1.png','width':390,'tag':G109}
F1095={'col':5,'caption':'Figure 109.5. Open anterior component separation technique.','file':'GrabbSmith9_ch109_fig109.5_p3685.png','width':366,'tag':G109}
S=lambda r: dict(action='suspend',reason=r)
D=lambda k: dict(action='suspend',reason=f'B7 duplicate of {k}')
P=lambda f,n: dict(action='edit',reason=f'D1 propagate fig {n}',fig=[f])
E={
'JFW4fqBsAk':dict(action='edit',reason='F1 no source text in any field',tags_add=[NR]),
'umIqDT1DNY':dict(action='edit',reason='B1; C3 discrepancy form; fig 109.1',text='The rectus abdominis originates from the {{c1::pubic symphysis and crest}} and inserts on the {{c2::5th to 7th costal cartilages}} and xiphoid.',extra='[GRABB: pubic symphysis and crest; JANIS: pubic ramus]',fig=[F1091]),
'OxWf+0qlem':P(F1091,'109.1'),'Z0gcke+r56':P(F1091,'109.1'),
'hUGGV1nMHz':dict(action='edit',reason='B1; A4 parenthetical; fig 109.1',text='Above the arcuate line, the posterior rectus sheath is formed by the {{c1::internal oblique aponeurosis}} and {{c1::transversalis fascia}}, with a transversus contribution.',fig=[F1091]),
'kDEMes6A/x':P(F1091,'109.1'),
'5FV2cgjrsZ':dict(action='edit',reason='C1 Extra; fig 109.1',extra='below: posterior sheath is transversalis fascia only',fig=[F1091]),
'+vED8iu4gJ':dict(action='edit',reason='Needs.Review stays; C1 Extra',extra='[Needs.Review: Grabb lists transversalis fascia superficial to transversus abdominis; anatomically it lies deep]'),
'7B6nsPeKiu':dict(action='edit',reason='A4 parentheticals',text='The superficial abdominal fascia has two layers: {{c1::Camper}} fascia, superficial and areolar, and {{c2::Scarpa}} fascia, deeper and more fibrous.'),
'V5GQZh9uBY':dict(action='edit',reason='B1; C1 Extra; fig 109.1',text='The abdominal wall has five paired muscles: rectus abdominis, external and internal oblique, transversus abdominis, and the {{c1::pyramidalis}}.',extra='pyramidalis: functionally insignificant, not always present',fig=[F1091]),
'y46ZzbeCpM':dict(action='edit',reason='B1; fig 109.1',text='External oblique fibers run {{c1::inferomedially}}, internal oblique fibers {{c2::superomedially}}, and transversus abdominis fibers {{c3::horizontally}}.',fig=[F1091]),
'Hv1MEFzOmX':dict(action='edit',reason='B1',text='Rectus abdominis innervation comes segmentally from the {{c1::lower intercostal and lumbar nerves}}, traveling between the {{c2::internal oblique and transversus abdominis}}.'),
'r2aKF9IG5/':dict(action='edit',reason='A4 semicolon',text='The superior epigastric continues the {{c1::internal mammary}} vessels, and the deep inferior epigastric arises from the {{c2::external iliac}} vessels.'),
'f6Y+llsGhd':dict(action='edit',reason='C2 citation narration in Extra',extra='supply: superior epigastric and deep inferior epigastric, choke vessels near the umbilicus'),
'E5XW11WovT':dict(action='edit',reason='A4 parenthetical; E1 en dash; C1 Extra',text='Huger {{c1::Zone III}}, lateral to the rectus, is supplied by intercostal perforators from {{c2::T7-T12}} plus the first lumbar pedicle.',extra='can supply the whole wall if zones I and II are compromised, as in abdominoplasty'),
'FQaK0rqEPa':dict(action='edit',reason='slashes',text='An abdominal wall {{c1::hernia}} is a true fascial defect with protrusion of contents, whereas a {{c2::bulge}} is weakness or denervation without a defect.'),
'TRn5Yxpvv2':dict(action='edit',reason='B4 list in stem; A4 parenthetical',text='The most common etiology of abdominal wall defects is {{c1::iatrogenic}}.',extra='others: congenital (omphalocele), oncologic, traumatic'),
'QzLjChXJR9':dict(action='edit',reason='B1',text='Incarcerated bowel in a hernia may progress to obstruction, {{c1::strangulation}}, necrosis, {{c1::perforation}}, and peritonitis, needing urgent surgery.'),
'VhAhigBhtn':dict(action='edit',reason='A4 abbreviation parenthetical in cloze',text='Complications of abdominal wall reconstruction fall into {{c1::surgical site occurrences}}, {{c2::hernia or bulge recurrence}}, and {{c3::medical complications}}.'),
'WyRZAZbiJx':dict(action='edit',reason='A4 abbreviation parenthetical',text='Surgical site occurrences include infection, hematoma, {{c1::seroma}}, dehiscence, skin necrosis, and {{c1::enterocutaneous fistula}}.'),
'nAuhas4pUE':dict(action='edit',reason='A4 abbreviation parenthetical in cloze',text='The {{c1::Ventral Hernia Working Group}} classification stratifies patients into {{c2::four}} grades by comorbidities and degree of contamination.'),
'TuiIVWAGhk':dict(action='edit',reason='C1 Extra',extra='VHWG 4 grades to 3: prior wound infection moves to grade 2; clean-contaminated, contaminated, and dirty combine into grade 3'),
'+DKfLksdcf':dict(action='edit',reason='A4 abbreviation parenthetical',text='The risk of hernia recurrence increases by {{c1::10%}} for every unit increase in BMI.'),
'mEH7DXrl30':dict(action='edit',reason='symbols in Extra',extra='[GRABB: defer if BMI over 40; JANIS: prohibitive at BMI 42 or more, SSO rises above 32]'),
'DnLuDXu6nk':dict(action='edit',reason='A4 semicolon',text='The perioperative glucose goal is {{c1::160 mg/dL}} or less, and a single value over {{c2::200 mg/dL}} raises infection and dehiscence risk.'),
'sZMhb55OfF':dict(action='edit',reason='C1 Extra',extra='wait for drying before draping (fire risk)'),
'aDcoVTy6Hq':dict(action='edit',reason='C1 Extra',extra='immobility, raised intra-abdominal pressure, venous stasis<br>SCDs before induction, consider chemoprophylaxis'),
'IzxaYSEYfb':dict(action='edit',reason='B1; A4 semicolon and parenthetical',text='An intraoperative {{c1::transversus abdominis plane}} block anchors multimodal pain control, and {{c2::liposomal bupivacaine}} may last longer.'),
'nJhvTG5NSs':dict(action='edit',reason='B1',text='Fascial closure evidence favors a {{c1::continuous}} technique with {{c2::monofilament absorbable}} suture and bites {{c3::5 to 8 mm}} from the edge.'),
'EMrfYUCyZp':dict(action='edit',reason='A4 parenthetical',text='Inlay, or bridging, mesh repairs have {{c1::higher::higher/lower}} hernia recurrence than primary fascial closure and are avoided when possible.'),
'kAmU2LPefp':dict(action='edit',reason='C1 Extra',extra='Wells and Young first, popularized by Ramirez'),
'QXE1SEC323':dict(action='edit',reason='fig 109.5',fig=[F1095]),
'Wi7p3ol1Fh':dict(action='edit',reason='A4 abbreviation parenthetical in cloze',text='Posterior components separation is also known as {{c1::transversus abdominis release}} and requires virtually no additional skin undermining.'),
'qYiwnpOdl2':dict(action='edit',reason='B1; C2 "Board point" Extra repeated the stem',text='In posterior components separation, after the retrorectus plane, dissection continues between the {{c1::transversus abdominis}} and the {{c2::transversalis fascia}}.',extra=''),
'vMBgyFVhuc':dict(action='edit',reason='E1 en dash in Extra',extra='[GRABB: usually 5 cm; JANIS: at least 3-5 cm]'),
'+Cv4J7n191':dict(action='edit',reason='A4 parenthetical',text='Meshes are divided into synthetic, {{c1::biosynthetic}}, which is long-term resorbable, and {{c1::biologic}}.'),
'lz6Q0znYxI':dict(action='edit',reason='B1; C1 Extra',text='Macroporous meshes have pores over {{c1::75 µm}}, allowing cellular infiltration, and are {{c2::more::more/less}} infection-resistant than microporous mesh.',extra='microporous: encapsulation, resists adhesions, poor infection resistance'),
'ZPGj6wzcWC':dict(action='edit',reason='Needs.Review stays; C1 Extra',extra='lightweight: central mesh failure; heavyweight: scar plates, poor infection resistance<br>[Needs.Review: Grabb says midweight microporous is most favorable, but elsewhere credits macroporous mesh with integration and infection resistance]'),
'XeCTV/RPI3':dict(action='edit',reason='B1; A4 parenthetical in cloze; C1 Extra',text='{{c1::Intraperitoneal underlay}} mesh sits against the inner peritoneum and is limited to barrier-coated synthetic and biologic meshes.',extra='intra-abdominal pressure presses the mesh onto the fascia, offloading tension'),
'ApaV1oqbI/':dict(action='edit',reason='B1; A4 parentheticals; C1 Extra',text='The retrorectus, or {{c1::Rives-Stoppa}}, mesh plane lies between the {{c2::posterior rectus sheath}} and rectus muscles, with the lowest SSO and recurrence rates.',extra='with posterior components separation: extended retromuscular mesh'),
'rIBMbSNZdP':dict(action='edit',reason='A4 parentheticals',text='{{c1::Onlay}} mesh, superficial to the anterior rectus sheath, requires wide undermining, sacrificing perforators and adding dead space.'),
'Vo2vKaZXY3':dict(action='edit',reason='A4 parenthetical',text='{{c1::Inlay}} bridging mesh has the highest surgical site occurrence and recurrence rates, especially with {{c2::biologic}} mesh.'),
'lkSqtVnQ1c':dict(action='edit',reason='A4 parenthetical to Extra',text='The most common mesh fixation to fascia is {{c1::transfascial sutures}}, placed percutaneously with a laparoscopic suture passer.',extra='Carter-Thomason passer, less undermining'),
'iV+PUaDK8l':dict(action='edit',reason='B1',text='With adequate soft tissue, three principles: preserve wall vasculature, {{c1::excise devascularized or marginal tissue}}, and {{c1::obliterate dead space}}.'),
'ANXaHzZVck':dict(action='edit',reason='A4 parenthetical',text='The {{c1::Mercedes}} modification of the fleur-de-lis panniculectomy places the T-junction higher, outside the pubic area, lowering wound risk.'),
'Rm0UH/zAiJ':dict(action='edit',reason='A4 semicolon; C1 Extra',text='Abdominal compartment syndrome occurs at an intra-abdominal pressure over {{c1::20 mm Hg}}, and a bladder pressure over {{c2::25 mm Hg}} is suggestive.',extra='low cardiac output (IVC compression), high airway pressure and low tidal volume, renal dysfunction'),
'R6kBgYrFOm':dict(action='edit',reason='A4 parenthetical; C2 narration in Extra',text='In the Amid mesh classification, Type {{c1::I}} is macroporous, Type {{c2::II}} uniformly microporous, and Type {{c1::IV}} has submicronic pores.',extra='Type III: macroporous with multifilament or microporous components<br>Type IV: Silastic'),
'BZWXiYRVxd':dict(action='edit',reason='B1; A4 parenthetical',text='Staged abdominal wall reconstruction is indicated for instability, undeclared injuries, and {{c1::active infection or persistent bioburden}} in contaminated wounds.'),
'HHB7KvaGmC':dict(action='edit',reason='§8b cloze the finding; year repeated; C1 Extra',text='The {{c1::components separation}} method was described anatomically and clinically by Ramirez, Ruas, and Dellon (1990).',extra='cadaver study: external oblique separates from internal oblique in an avascular plane, about 10 cm advance at the waist'),
'YN6x40AwxN':dict(action='edit',reason='§8b cloze the finding, not the author',text='Khansa and Janis (2019): the four principles are patient optimization, {{c1::durable dynamic musculofascial reconstruction}}, {{c2::skin and subcutaneous management}}, and postoperative care.',extra=''),
'4EiVk2fa8F':dict(action='edit',reason='A4 parentheticals; × symbol; C1 Extra',text='The STITCH trial (Deerenberg, 2015) showed small {{c1::5 mm}} suture bites reduce incisional hernia versus large bites, {{c2::13% vs 21%}} at 1 year.',extra='small bites 5 mm every 5 mm; large bites 1 cm every 1 cm'),
'4ydQqxick+':S('B6 landmark card tests authorship only; TAR carded in Wi7p3ol1Fh'),
'qQFWCDlp9H':D('Vo2vKaZXY3 (bridged mesh highest recurrence)'),
}
# --- length fixes after first build ---
def T(g,t,r="B1 trim"):
    E.setdefault(g,dict(action="edit",reason=r)).update(action="edit",text=t)
    if r not in E[g]["reason"]: E[g]["reason"]+="; "+r
T('hUGGV1nMHz','Above the arcuate line, the posterior rectus sheath is the {{c1::internal oblique aponeurosis}} and {{c1::transversalis fascia}}, plus some transversus.')
T('Hv1MEFzOmX','Rectus abdominis innervation is segmental from the {{c1::lower intercostal and lumbar nerves}}, running between {{c2::internal oblique and transversus}}.')
T('VhAhigBhtn','Abdominal wall reconstruction complications: {{c1::surgical site occurrences}}, {{c2::hernia or bulge recurrence}}, and {{c3::medical complications}}.')
T('QXE1SEC323','Anterior components separation advances {{c1::5}}, {{c2::10}}, and {{c3::3}} cm per side in the epigastric, waist, and suprapubic areas.')
T('qYiwnpOdl2','In posterior components separation, dissection past the retrorectus plane runs between the {{c1::transversus abdominis}} and {{c2::transversalis fascia}}.')
T('ApaV1oqbI/','The retrorectus, or {{c1::Rives-Stoppa}}, plane between the {{c2::posterior rectus sheath}} and rectus muscles has the lowest SSO and recurrence rates.')
T('BZWXiYRVxd','Staged abdominal wall reconstruction is indicated for instability, undeclared injuries, and {{c1::active infection or persistent bioburden}}.')
T('YN6x40AwxN','Khansa and Janis (2019) four principles: patient optimization, {{c1::dynamic musculofascial reconstruction}}, {{c2::skin and subcutaneous management}}, postoperative care.')
T('+wHwTmLzgg','In anterior components separation, the external oblique aponeurotomy is {{c1::2 cm}} lateral to the semilunar line, up to {{c2::6 cm}} above the costal margin.')
T('/PalfHUo/m','Elective abdominal wall reconstruction is deferred if albumin is under {{c1::3.25 g/dL}} or prealbumin under {{c2::15 mg/dL}} or falling.')
T('BlgGy0QHIw','Preoperative nutritional repletion of malnourished patients cuts complications {{c1::2.5-fold}}, sepsis {{c2::6-fold}}, and mortality {{c3::5-fold}}.')
T('DzPGg30esI','Self-adhering mesh is usually macroporous {{c1::polyester}} with absorbable {{c2::polylactic acid}} microgrips and does well in the retrorectus space.')
T('EGek4fzGD7','Tobacco and nicotine cessation runs from {{c1::4 weeks}} before surgery to {{c1::4 weeks}} after to reduce surgical site occurrences.')
T('MOnTsW8m/O','Open anterior components separation sacrifices most abdominal wall {{c1::perforators}} and creates a large {{c2::dead space}}, raising SSO risk.')
T('RZcXN5L4+v','Reoperation risk for hernia recurrence at 5 years: {{c1::24%}} after the first repair, {{c2::35%}} after the second, {{c3::39%}} after the third.')
T('Rm4WfS22b/','The {{c1::iliohypogastric}} and {{c1::ilioinguinal}} nerves branch between the oblique muscles, where components separation can injure them.')
T('q+KXxDgV4L','For an abdominal soft tissue defect, the usual regional flaps come from the {{c1::thigh}}: rectus femoris, tensor fascia lata, and pedicled ALT.')
T('zVrk1bIMRr','A durable, dynamic abdominal wall reconstruction repairs well-innervated, vascularized fascia primarily and adds {{c1::mesh reinforcement}} in most patients.')
T('YN6x40AwxN','Khansa and Janis four principles: patient optimization, {{c1::dynamic musculofascial reconstruction}}, {{c2::skin and subcutaneous management}}, postoperative care.')
T('YN6x40AwxN','Khansa and Janis four principles: patient optimization, {{c1::dynamic musculofascial reconstruction}}, {{c2::skin and subcutaneous management}}, postop care.')
