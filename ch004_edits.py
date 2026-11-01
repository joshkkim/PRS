# Remediation plan — Grabb ch004 Principles of Flap Design and Application (290 AI notes).
# The 28 hand notes the run updated in place were reviewed: AI-added source fields/figures are clean; no edits.
G4='!!PSU::Resources::Grabbs.Smith::Part.I::(004)_Principles_of_Flap_Design_and_Application'
J4='!!PSU::Resources::Janis::Part.I::(004)_Basics_of_Flaps'
J5='!!PSU::Resources::Janis::Part.I::(005)_Perforator_Flaps'
M4='!!PSU::Resources::Michigan.Manuel::(004)_Flaps'
M5='!!PSU::Resources::Michigan.Manuel::(005)_Perforator_Flaps'
def G(n,cap,w=450): return {'col':5,'caption':cap,'file':f'GrabbSmith9_ch04_fig{n}.png','width':w,'tag':G4}
def J(n,cap,w=450,ch=4): return {'col':6,'caption':cap,'file':f'Janis_ch0{ch}_fig{n}.png','width':w,'tag':J4 if ch==4 else J5}
def M(n,cap,w=450): return {'col':4,'caption':cap,'file':f'Michigan_ch04_fig{n}.png','width':w,'tag':M4}
G44=G('4.4','Figure 4.4. Representation of the angiosome and perforasome concept; all of this skin is supplied by one angiosome and each color is one perforasome.')
G45=G('4.5','Figure 4.5. Perforator types: purple, direct cutaneous; blue, musculocutaneous; green, septocutaneous.')
G46=G('4.6','Figure 4.6. Mathes and Nahai classification of muscle vasculature.',500)
J47=J('4.7','Figure 4.7. Patterns of vascular anatomy in the Mathes and Nahai muscle classification.',500)
M46=M('4-6','Figure 4-6. Mathes and Nahai classification of musculocutaneous flaps.',500)
M45=M('4-5','Figure 4-5. Mathes and Nahai classification of fasciocutaneous flaps.')
J43=J('4.3','Figure 4.3. The six distinctive deep fascia perforators of Nakajima.')
J49=J('4.9','Figure 4.9. Rectangular advancement flap; Burow triangles allow increased advancement and eliminate dog-ears.')
J410=J('4.10','Figure 4.10. V-Y advancement flap.')
J411=J('4.11','Figure 4.11. Rotation flap, showing the pivot point, back-cut, and Burow triangle.')
J412=J('4.12','Figure 4.12. The effective length of a flap becomes shorter the farther the flap is rotated.')
J413=J('4.13','Figure 4.13. Bilobed flap.')
J414=J('4.14','Figure 4.14. Z-plasty.')
J416=J('4.16','Figure 4.16. Rhomboid (Limberg) flap.')
J417=J('4.17','Figure 4.17. Neurovascular island flap (Littler), a type of interpolation flap.')
J418=J('4.18','Figure 4.18. A new reconstructive ladder.')
J48=J('4.8','Figure 4.8. Compound flaps classified by solitary or combined vascularity.')
J51=J('5.1','Figure 5.1. Common perforator flap of myocutaneous type, and the harvested perforator flap.',500,5)
J55=J('5.5','Figure 5.5. Perforasome concept; each perforator supplies its own vascular territory.',500,5)
J510=J('5.10','Figure 5.10. Propeller flap concept and propeller flap.',450,5)
J511=J('5.11','Figure 5.11. Keystone flap.',500,5)
J57=J('5.7','Figure 5.7. Standardized muscle perforator nomenclature under the Canadian system, using the tensor fascia lata.',500,5)
M44A=M('4-4A','Figure 4-4. A, the standard Z-plasty.',300)
M44B=M('4-4B','Figure 4-4. B, percent length gained with the Z-plasty.')
M43D=M('4-3D','Figure 4-3. D, rhomboid flap.')
M43=M('4-3ABC','Figure 4-3. A, single-pedicled advancement flap with Burow triangles; B, V-Y advancement flap; C, rotation advancement flap.',400)
M41=M('4-1','Figure 4-1. Random pattern skin flap.')
M42=M('4-2','Figure 4-2. Reconstructive ladder.',300)
NF='!!PSU::Needs.Figure::Flaps'
LM='!!PSU::Landmark.Studies::Flaps'
S=lambda r: dict(action='suspend',reason=r)
Fg=lambda *f: dict(action='edit',reason='D1 figure propagated',fig=list(f))
E={
'+FKy/+xPPT':dict(action='edit',reason='8b: year was clozed; absorbs FKkYbxzZ8t',text='{{c1::Sushruta}} documented the first flap (around 800 BC) in the {{c2::Sushruta Samhita}}.',extra='Father of Plastic Surgery; half a millennium before Hippocrates'),
'FKkYbxzZ8t':S('B7 duplicate: "Father of Plastic Surgery" lives in +FKy/+xPPT Extra'),
'PRkh7MFHFx':S('B6 trivia: creeper-leaf template'),
'GK0F84owXJ':dict(action='edit',reason='B4 muddled stem',text='The {{c1::Indian}} method of nasal reconstruction uses a pedicled {{c2::forehead}} flap.',extra='Sushruta originally described a cheek flap'),
'1MAAqIstJS':S('B6 trivia: century the Indian method reached Europe'),
'yu4MVfuMVX':dict(action='keep',reason='Needs.Review stays'),
'a0hh18d2Lv':S('B6 landmark card tests authorship only (Milton porcine flaps)'),
'+4MDg2jRJR':S('B6 trivia: decade of the operative microscope'),
'KIG6BY5MdX':S('B6 trivia: aphorism'),
'W5Dos839mT':dict(action='edit',reason='A1 attribution; Needs.Review stays; fig 4-1',text='The random-flap limit of three times the base width is the {{c1::3:1 rule}}.',fig=[M41]),
'xGPklQWdN8':dict(action='edit',reason='A1 attribution; Needs.Review stays',text='Random pattern flap length is limited to about {{c1::2:1}} in the lower extremity and up to {{c2::4:1}} in the head and neck.',extra='ischemia expected beyond the ratio without delay<br>[JANIS and GRABB: 3:1 regardless of site]'),
'g/JW5N5oK8':Fg(G44),
'UKNPnbhePc':dict(action='edit',reason='C1 Extra; fig',extra='one source vessel may supply several angiosomes',fig=[J('4.2','Figure 4.2. The angiosomes of the source arteries of the body.',400)]),
'pc8Y5M/uNl':Fg(G44),
'B6uqvrT7vb':dict(action='edit',reason='Landmark tag removed (concept, not paper)',tags_rm=[LM]),
'yauMXwzGvD':S('B6 trivia: count of identified perforators'),
'ArJsOMHdBs':dict(action='edit',reason='8b: year was clozed',text='{{c1::Ponten}} (1981) showed that including fascia in a flap increases its {{c2::blood supply}}.'),
'oQyn+t/7k3':Fg(J43),
'5w9FE7Qh7Y':dict(action='edit',reason='fig 4.5 already present',),
'KYBaNTyCEu':Fg(J43),
'Ov9GrspuLK':Fg(G45),
'UFxE/tkNWw':dict(action='edit',reason='8b: year was clozed',text='{{c1::Mathes and Nahai}} (1981) classified muscle flaps by {{c2::type of vascular supply}}.'),
'zLtxj2Zs63':Fg(J47),
'pWmUshZf+o':dict(action='edit',reason='C1 Extra; figs',extra='cannot survive on minor pedicles alone',fig=[G46,J47]),
'QlIN587R5g':Fg(G46,J47),
'o5kS65cGoa':dict(action='edit',reason='C1 Extra; figs',extra='most limited arc of rotation, least reliable transfer (sartorius)',fig=[G46,J47]),
'sio9IQE2o2':dict(action='edit',reason='C1 Extra; figs',extra='type II minor pedicles cannot support the flap alone',fig=[G46,J47]),
'3ydmd8w+bC':dict(action='edit',reason='C1 Extra; figs',extra='II: secondary pedicle cannot support the flap<br>V: segmental pedicles can',fig=[G46,J47]),
'0PfoojgR8k':dict(action='edit',reason='A1 attribution; fig',text='Mathes and Nahai type {{c1::I}} muscles include the {{c2::gastrocnemius}} and {{c2::tensor fascia lata}}.',fig=[M46]),
'b8caKhzYgu':dict(action='edit',reason='A1 attribution; Needs.Review stays',text='Mathes and Nahai type {{c1::II}} muscles include the {{c2::soleus}}, {{c2::gracilis}}, {{c2::rectus femoris}}, and {{c2::biceps femoris}}.'),
'kTD1rRtU/Y':dict(action='edit',reason='A1 attribution; fig',text='Mathes and Nahai type {{c1::III}} muscles include the {{c2::rectus abdominis}} and {{c2::gluteus maximus}}.',fig=[M46]),
'NPo+TlvVqL':dict(action='edit',reason='A1 attribution; absorbs EzLskHAZQr; fig',text='Mathes and Nahai type {{c1::IV}} muscles include the {{c2::sartorius}} and {{c2::tibialis anterior}}.',extra='also external oblique (Review of PRS)',fig=[M46]),
'PR5EiSXmWy':dict(action='edit',reason='A1 attribution; absorbs F+zhyZziCB; fig',text='Mathes and Nahai type {{c1::V}} muscles include the {{c2::latissimus dorsi}} and {{c2::pectoralis major}}.',extra='also fibula, internal oblique (Review of PRS)',fig=[M46]),
'EzLskHAZQr':S('B7 duplicate of NPo+TlvVqL (type IV examples); external oblique added there'),
'F+zhyZziCB':S('B7 duplicate of PR5EiSXmWy (type V examples); fibula and internal oblique added there'),
'uZKnQHwhYz':dict(action='edit',reason='A1 attribution',text='Mathes and Nahai fasciocutaneous type {{c1::A}} examples: the {{c2::temporoparietal fascia}} and {{c2::groin}} flaps.'),
'CncICt6Khi':dict(action='edit',reason='A1 attribution',text='The Mathes and Nahai fasciocutaneous type {{c1::B}} example is the {{c2::radial forearm}} flap.'),
'dubCHGtUkC':dict(action='edit',reason='A1 attribution',text='The Mathes and Nahai fasciocutaneous type {{c1::C}} example is the {{c2::anterolateral thigh}} flap.'),
'wh55ny70ij':Fg(M45),
'y9I24EEL7g':dict(action='edit',reason='C1 Extra from source',extra='local: shares a side with the defect<br>regional: same body region, no shared margin'),
'yDgHPDl0Qv':dict(action='edit',reason='A1 attribution',text='Flap movement is classified as {{c1::rotation}}, {{c1::advancement}}, and {{c1::transposition}}.'),
'YzAv93N7Sc':dict(action='edit',reason='A1 attribution',text='Flap transfer methods: advancement, transposition, rotation, {{c1::interpolation}}, {{c1::jumping}}, and free.'),
'L1qHt5MWjX':dict(action='edit',reason='C1 Extra',extra='15th and 16th centuries'),
'HOpFjp22Ch':Fg(J49),
'6PgtyP4Qom':dict(action='edit',reason='C1 Extra; fig',extra='donor defect skin grafted to reduce opposing tension',fig=[J49]),
'hO6nQX2Y+S':Fg(J49),
'qAuwLIgJMU':Fg(J49),
'022GfvvGki':Fg(J410),
'PZmBsVuhlC':dict(action='edit',reason='C1 Extra',extra='width: greatest width of the defect'),
'YvASQyrfoG':dict(action='edit',reason='C1 Extra; fig',extra='rotation: curvilinear pivotal; transposition: linear pivotal',fig=[J411]),
'0ILM2Vl/P9':Fg(J411),
'2ofGMgQ5L7':Fg(J411),
'IMwRn28UW5':Fg(J411),
'bK3ok2CAvY':Fg(J411),
'UomHUoqlwj':Fg(J412),
'XmAKV8IYt+':dict(action='edit',reason='B3 long answer; fig',text='The Z-plasty central limb runs {{c1::along the scar}}, the direction of desired lengthening.',fig=[J414,M44A]),
'A+zuGv4yNT':Fg(J414,M44B),
'ARfs1IXBEh':Fg(J414),
'GkKYYtgKN7':Fg(J414),
'tUPaN2I5Wn':dict(action='edit',reason='Landmark tag removed; E1',text='Actual central-limb gain after Z-plasty is only {{c1::55-84%}} of predicted and varies with local skin tension.',tags_rm=[LM]),
'uvhJeiwYyg':Fg(M('4-4C','Figure 4-4. C, multiple Z-plasties.',400)),
'7Yi/dmmrcZ':dict(action='edit',reason='C1 Extra',extra='W-plasty: for scars crossing RSTLs; removes healthy tissue'),
'n1tLtXevzN':Fg(J414),
'2I/phQK7mb':Fg(M43D),
'0qM7NqeFq+':dict(action='edit',reason='C1 Extra; fig',extra='double or triple rhomboid possible',fig=[J416]),
'OFF6eLuvWJ':Fg(J416),
'gvCquMHbbJ':dict(action='edit',reason='C1 Extra; fig',extra='second side: parallel to and same length as the nearest flap limb',fig=[J416]),
'70ipKRPXDo':Fg(J416),
'6H8fleQzr9':dict(action='edit',reason='B1 (170); fig',text='The first Dufourmentel side bisects the angle between the extended {{c1::short diagonal}} and the extended {{c2::side of the defect}}.',fig=[J416]),
'CyOUPBAIDh':dict(action='edit',reason='B4 guessable; C1 Extra; fig',text='A {{c1::bilobed}} flap is used when the donor site of a single flap the size of the defect cannot be closed.',extra='second lobe: smaller, perpendicular to the first',fig=[J413]),
'EQjztzQ5CH':Fg(J413),
'BVjmFBmNlQ':Fg(J413),
'1LzsA/Yokk':dict(action='edit',reason='C1 Extra',extra='tangent 1.5x defect diameter along RSTLs; second side = defect length at 50 to 60 degrees; trim the tip'),
'I/dC28pzgJ':dict(action='edit',reason='C1 Extra',extra='pedicle passes over or under intervening tissue<br>examples: deltopectoral (Bakamjian), Littler neurovascular island'),
'7aXnLEq16d':dict(action='edit',reason='C1 Extra',extra='with skin: full-thickness defects needing lining (nose)<br>without skin: needs graft or second flap'),
'h8QgEcIEce':dict(action='edit',reason='C1 Extra',extra='true island flap: isolated on a vascular leash (ALT, medial sural artery perforator)'),
'qMqazD2b7d':dict(action='edit',reason='A2 tail; fig',text='A keystone flap needs {{c1::minimal}} subcutaneous undermining to protect perforator perfusion.',fig=[J511]),
'7lZtRUJZoW':dict(action='edit',reason='C1 Extra',extra='donor closure: double V-Y'),
'f/F+HGwxjS':dict(action='edit',reason='Landmark tag removed; C1 Extra; fig',extra='keystone height = short axis of the defect ellipse, parallel to the tension vector',tags_rm=[LM],fig=[J511]),
'IBPOxbtv7R':dict(action='edit',reason='C1 Extra; fig',extra='central advancement closes the wound; V-Y at each end reduces tension',fig=[J511]),
'Pl/WTrrxiz':Fg(J511),
'ebe8uiHYor':Fg(J511),
'/qEklb4ljf':dict(action='edit',reason='fig 5.10 already present'),
'A/U9tYaiab':dict(action='edit',reason='8b: year was clozed; fig',text='{{c1::Hyakusoku}} (1991) coined the term propeller flap for an adipocutaneous flap on a central subcutaneous pedicle rotated {{c2::90}} degrees.',fig=[J510]),
'VZ0F63SXTl':dict(action='edit',reason='C1 Extra; fig',extra='skin or fasciocutaneous, not muscle',fig=[J510]),
'NsfWbvGgpe':Fg(J510),
'ZXtTEJdU6x':dict(action='edit',reason='8b: year was clozed',text='{{c1::Prefabrication}} (Shen, 1981) is neovascularization of tissue by implanting a {{c2::vascular pedicle}}, unlike {{c3::prelamination}}.'),
'4yyHHIbPsq':dict(action='edit',reason='C1 Extra',extra='prefabrication: new vascular pedicle<br>common use: cartilage grafts before head and neck reconstruction'),
'6jCWbtKcLj':dict(action='edit',reason='C1 Extra to bracket; Needs.Review stays',extra='[MICHIGAN: 6 to 8 weeks; JANIS: 6 weeks]'),
'8MNDmTqQgn':dict(action='edit',reason='A1 attribution; C2 Extra',text='Prefabrication is {{c1::unreliable}} and rarely used.',extra='[MICHIGAN: rarely used, many alternative flaps]'),
'WlAal2aeuG':dict(action='edit',reason='C2 Extra',extra='custom flaps for 3D areas: central face, penis'),
'+kIs6RjiK4':dict(action='edit',reason='C1 Extra',extra='10 to 21 days: recipient bed vascularizes; superficial half to three-fourths returned to donor, remainder grafted'),
'J0+rZqdNnv':dict(action='edit',reason='C1 Extra',extra='patient factors: weight, diabetes, smoking, clotting disorders'),
'eZuBcd3KkA':dict(action='edit',reason='A4 semicolon',text='Choose donor sites that avoid intraoperative {{c1::positional changes}} when possible.'),
'yqOP6co+rw':dict(action='edit',reason='C1 Extra',extra='lower frequencies penetrate too deep and pick up irrelevant vessels'),
'6Ojv+JLhlp':dict(action='edit',reason='C1 Extra',extra='also patient-specific guides and implants'),
'CF096zGPzP':dict(action='edit',reason='C1 Extra',extra='arterial: slow refill over 2 seconds<br>venous: brisk refill under 2 seconds'),
'jv/NdROfpN':dict(action='edit',reason='A1 attribution',text='{{c1::Increased}} flap temperature suggests venous insufficiency, {{c2::cool}} temperature arterial insufficiency.'),
'SSRzEtJjar':dict(action='edit',reason='C1 Extra',extra='also: pressure from position or motion, pedicle kinking, cool room, poor technique'),
'KioEgUf18E':dict(action='edit',reason='C1 Extra',extra='vasoconstrictors: vasopressors, nicotine, caffeine'),
'RgoHyWWLAe':dict(action='edit',reason='C1 Extra',extra='muscle: higher metabolic demand'),
'+v4LaRtsvJ':dict(action='edit',reason='C1 Extra',extra='also: superoxide radicals, viscosity and clotting changes'),
'05+L7tq+rZ':dict(action='edit',reason='C1 Extra',extra='basis of the warm ischemia limit for replantation'),
'RUxm5uOaH6':dict(action='edit',reason='C1 Extra',extra='originally a volume expander'),
'rKxVKBiLmw':dict(action='edit',reason='C1 Extra',extra='anaphylaxis, pulmonary edema, cardiac complications, ARDS, renal failure'),
'wmaXY0iy9f':dict(action='edit',reason='C1 Extra',extra='first generation: streptokinase, urokinase<br>second: tPA, APSAC'),
'0oiN+/Z9b2':dict(action='edit',reason='B1 (163); C1 Extra',text='Aspirin acetylates {{c1::cyclooxygenase}}, reducing platelet {{c2::thromboxane A2}} and vessel-wall prostacyclin.',extra='low dose: platelet cyclooxygenase only (thromboxane blocked)'),
'aGvcmSURhG':dict(action='edit',reason='A1 attribution; C1 Extra',text='There is {{c1::no}} empirical evidence for {{c2::postoperative}} aspirin after free tissue transfer.',extra='early patency improved; no difference after 24 hours to 1 week'),
'SBckw32M2S':dict(action='edit',reason='A5 framing',text='Calcium-channel blockers improve flap survival in {{c1::experimental}} models only, with {{c2::no}} clinical evidence.'),
'zHOSjZT26P':dict(action='edit',reason='A1 attribution; Needs.Review stays',text='{{c1::Aeromonas hydrophila}} is resistant to amoxicillin-clavulanate and {{c2::all cephalosporin generations}}.',extra='prophylaxis: fluoroquinolone<br>[JANIS: all cephalosporins resistant; MICHIGAN: quinolone or third-generation cephalosporin acceptable]'),
'GdkSqe2Is9':dict(action='edit',reason='C1 Extra',extra='salvage after pedicle thrombosis: 36-70%'),
'GFPHAXC3ml':dict(action='edit',reason='C1 Extra',extra='ultrasound Doppler: reflected sound, pulsatile vessels'),
'OgxdLwwynY':dict(action='edit',reason='C1 Extra',extra='not quantitative, single site, motion sensitive, poor below necrosis threshold'),
'F342YgN0Q9':dict(action='edit',reason='C1 Extra',extra='pulse oximetry: inaccurate for flap monitoring'),
'PUsaToNGRE':dict(action='edit',reason='C1 Extra',extra='probe or wire dislodges; lower positive predictive value'),
'zPXbpKADP2':Fg(J418,M42),
'0ejI2gJG8q':dict(action='edit',reason='A1 attribution; Landmark tag removed',text='Free tissue transfer is no longer a {{c1::last resort}}, and complex solutions often outperform simpler options.',tags_rm=[LM]),
'w9RDX3kePA':dict(action='edit',reason='C2 Extra',extra='how flap selection is done in practice'),
'ir0FgSPigz':dict(action='edit',reason='8b: year was clozed; C1 Extra',text='{{c1::Koshima and Soeda}} (1989) opened the perforator flap era with an inferior epigastric artery skin flap sparing the {{c2::rectus abdominis}}.',extra='floor-of-mouth and groin defects'),
'6ZsEVy0y9u':S('B6 trivia: Latin etymology'),
'nykMov9O1g':dict(action='edit',reason='fig 5.1 already present'),
'M74digMMs+':Fg(G45),
'wW+B2JjBlV':dict(action='edit',reason='C1 Extra; fig',extra='examples: LCFA tensor fascia lata perforator, DIEA perforator',fig=[G45]),
'KLzYD5X9R1':dict(action='edit',reason='C1 Extra; fig',extra='example: LCFA vastus lateralis (anterolateral thigh) perforator',fig=[G45]),
'4h+uys2U0m':S('A5 "some surgeons argue"; no testable fact'),
'EmXFtkfCSn':dict(action='edit',reason='B5 expansion in cloze; C1 Extra',text='A DIEP flap can be converted to a muscle-sparing free {{c1::TRAM}} flap when needed.',extra='same source vessels; DIEP dissects the intramuscular perforators free<br>TRAM: transverse rectus abdominis myocutaneous'),
'UswevDjJRJ':dict(action='edit',reason='C1 Extra',extra='no universal system; American, Korean systems also proposed'),
'IKqR4jX0CE':dict(action='edit',reason='Landmark tag removed; C1 Extra; fig',extra='source vessel supplies several flaps: name by muscle or region',tags_rm=[LM],fig=[J57]),
'HQhhF7/Oth':dict(action='edit',reason='A4 dash aside',text='The {{c1::Canadian}} system adds the word {{c2::artery}} to the source vessel name, as in the DIEAP flap.',extra='DIEAP: deep inferior epigastric artery perforator'),
'+TP3h1HkCz':dict(action='edit',reason='C1 Extra',extra='example: SFAP-s (superficial femoral artery perforator, septocutaneous)'),
'CNuOAJEjOB':dict(action='edit',reason='A4 dash aside',text='In the Canadian system, a {{c1::muscle abbreviation}} suffix separates flaps from one source vessel, as in LCFAP-tfl.',extra='tfl: tensor fascia lata'),
'Esxt9XIQxE':dict(action='edit',reason='A4 dash aside; C1 Extra',text='For numbered segmental source arteries, the Canadian system appends the {{c1::vessel number}}, as in PIAP-8.',extra='PIAP-8: eighth posterior intercostal artery perforator'),
'0JBElGzrND':dict(action='edit',reason='A1 attribution; C1 Extra',text='Proposed advantages of perforator flaps: less donor site {{c1::morbidity}}, less postoperative {{c1::pain}}, and a {{c2::longer}} pedicle.',extra='also: faster recovery, shorter stay, easier to thin or tailor'),
'V3FsLLgh4o':dict(action='edit',reason='C1 Extra',extra='visible or palpable pulse: good perforator'),
'NJaLr5njXx':dict(action='edit',reason='Landmark tag removed; C1 Extra',extra='some argue quality, not quantity, decides viability',tags_rm=[LM]),
'FIIVcbeRgf':dict(action='edit',reason='C1 Extra',extra='early conversion to a muscle flap may salvage it'),
'9skCWv/XsD':dict(action='edit',reason='B5 expansion inside cloze',text='The workhorse perforator flaps remain the {{c1::DIEP}} and {{c1::anterolateral thigh}} flaps.',extra='DIEP: deep inferior epigastric perforator'),
'WTjnX51w1U':dict(action='edit',reason='C1 Extra',extra='also small, sensate, flow-through, or chimeric'),
'nsvBDIR0BR':dict(action='edit',reason='E2 "plus or minus"',text='The deep inferior epigastric artery pedicle is {{c1::7.5 to 20.5 cm}} long and {{c2::3.3 +/- 0.4 mm}} in diameter.'),
'qzurkALHFd':dict(action='edit',reason='E2 "plus or minus"',text='Usually {{c1::5 +/- 2}} perforators cluster in the {{c2::periumbilical}} region, needed if zone IV is used.'),
'fw/b3q0V0u':dict(action='edit',reason='C1 Extra',extra='SIEV larger than DIEV'),
'vBX2EqSNKs':dict(action='edit',reason='C1 Extra',extra='SIEA flap: rectus sheath not entered, less donor morbidity'),
'MRod6P8P2X':dict(action='edit',reason='C1 Extra',extra='start lateral (avoid the artery); remove cartilage to the sternocostal articulation'),
'fyvTbkFlg6':S('B7 duplicate of your Hartrampf/Holm and Saint-Cyr cards (G:C#)bv:DN, FSJ;G,Tn{a)'),
'rVpPXmaaod':dict(action='edit',reason='C1 Extra',extra='rib graft: no skin, inadequate for this size<br>iliac crest: bone without skin<br>ALT: skin without bone'),
'Qd7Ic5ANGT':dict(action='edit',reason='C1 Extra',extra='leeches and suture release: venous congestion only'),
'3YSKFV/ohL':dict(action='edit',reason='C1 Extra',extra='Emory group, early to mid 1970s (the myocutaneous revolution)'),
'2r/IDyykjO':dict(action='edit',reason='C1 Extra',extra='counterargument: does one set of choke vessels make it random?'),
'589O//YUi7':dict(action='edit',reason='C1 Extra',extra='longitudinal on extremities (lateral arm, ALT); perpendicular to midline on the trunk (IMAP)'),
'2J0UO9AspX':dict(action='edit',reason='C1 Extra',extra='indirect linking vessels: recurrent flow through the subdermal plexus'),
'0dxw1ApDt5':dict(action='edit',reason='C1 Extra',extra='hyperperfusion: all vessels ligated except the direct perforator'),
'4Y/+ZECVZX':dict(action='edit',reason='C1 Extra',extra='abdomen: with a perforator in the base and no midline crossing, length can exceed 2:1'),
'/7vc63oziB':dict(action='edit',reason='C1 Extra',extra='bilobed: three incisions at 45 degrees to RSTLs'),
'+LnIDVl5G1':S('B7 duplicate of your Ol~cN~Ip%? (90-degree Z-plasty 120%), which already carries the Needs.Review conflict'),
'hyNbz3xgAU':dict(action='edit',reason='C1 Extra',extra='[JANIS: venae comitantes, bypass vessels, valvular incompetence]'),
'xP6a9i6eSs':dict(action='edit',reason='Landmark tag removed; C1 Extra',extra='forces survival on the superior epigastric vessels',tags_rm=[LM]),
'w6nsdoHxxw':dict(action='edit',reason='Landmark tag removed',tags_rm=[LM]),
'j+hD6O/gOM':dict(action='edit',reason='A1 attribution; Needs.Review stays',text='The interval between delay and the definitive procedure is usually {{c1::2 weeks}}.'),
'7jS5f3IJPq':dict(action='edit',reason='C1 Extra',extra='peripheral incisions plus undermining; maximal ischemia without necrosis'),
'/xthuh+hzr':dict(action='edit',reason='A1 exam attribution; Needs.Review stays',text='Balancing delay against ingrowth from the recipient bed, the optimal delay duration is {{c1::7 days}}.'),
'LyKfhKHVUg':dict(action='edit',reason='C1 Extra',extra='circulation above normal for 2 to 3 weeks while connections mature'),
'AHze/U4jYV':dict(action='edit',reason='C1 Extra; fig',extra='latissimus myocutaneous (muscle, skin); fibula osteocutaneous (bone, skin)',fig=[J48]),
'YSK7hCLeSB':dict(action='edit',reason='C1 Extra; fig',extra='large TRAM on both deep inferior epigastric arteries',fig=[J48]),
'4+NG9+M4/N':dict(action='edit',reason='C2 Extra; fig',extra='[MICHIGAN: chimeric territories connected only by the source vessel; conjoined stay connected]',fig=[J48]),
'OxjVriKEfo':dict(action='edit',reason='C2 Extra',extra='[MICHIGAN: Mathes and Nahai fasciocutaneous type A, superficial temporal pedicle]'),
'+YIVj2QYKF':dict(action='edit',reason='C1 Extra',extra='temporalis: regional, dynamic smile<br>free gracilis: with obturator nerve branch'),
'l1gKJMQl63':dict(action='edit',reason='C1 Extra',extra='osteomyocutaneous: bone, muscle, skin'),
'IeTjJwFa8S':dict(action='edit',reason='C1 Extra (duplicate of 0u5OHCBhgH removed)',extra=''),
'gq+k28Ktrl':dict(action='edit',reason='C1 Extra',extra='groin flap to the hand: still used'),
'hKb8zxOl9f':dict(action='edit',reason='fig 4.8 already present'),
'ktvW9UYT22':dict(action='edit',reason='B1',text='Acute nicotine exposure amplifies norepinephrine-induced skin {{c1::vasoconstriction}} and impairs endothelium-dependent {{c2::vasorelaxation}}.'),
}
# --- length fixes after first build ---
def T(g,t,r='B1 trim'):
    E.setdefault(g,dict(action='edit',reason=r)).update(action='edit',text=t)
    if r not in E[g]['reason']: E[g]['reason']+='; '+r
T('rVpPXmaaod','Mandibular segmental defect (angle to contralateral parasymphysis) with mucosal loss: free {{c1::fibula osteocutaneous}} flap.')
T('xP6a9i6eSs','Delay of a pedicled TRAM flap ligates the {{c1::superficial}} and {{c1::deep inferior epigastric}} arteries at a first stage.')
T('+pixrvjQOF','Without adequate nearby recipient vessels, a {{c1::vein graft}} or {{c1::arteriovenous loop}} reaches a more distant vessel set.')
T('4FvZEKPDIv','A free flap pedicle should match recipient vessel {{c1::caliber}} and have enough {{c2::length}} to reach the defect from the anastomosis.')
T('E4qG5o+EZX','The random portion of a groin flap lies beyond the {{c1::superficial circumflex iliac}} watershed, lateral to the {{c2::anterior superior iliac spine}}.')
T('F42AD6oKSO','Flow varies with the {{c1::fourth}} power of radius, so four half-caliber perforators give about {{c2::1/16}} the inflow of two full ones.')
T('HhwfOg0fVa','An anterolateral thigh flap gains bulk by including {{c1::vastus lateralis}} or loses it as a thinned {{c2::superthin}} flap.')
T('Lbvwp81Her','A prelaminated flap transfers after about {{c1::2 to 4}} weeks, sooner than prefabrication because the {{c2::blood supply is unchanged}}.')
T('abNVdJH/Kj','In DIEP harvest, preserve the segmental {{c1::intercostal nerves}}, which run medial and superficial to the pedicle.')
T('nxMgOr90TQ','CT angiography is popular for {{c1::deep inferior epigastric}} perforators, lower extremity perforators, and lower extremity {{c2::runoff}}.')
T('oQSvGOrdPR','Normal flap examination: body temperature, {{c1::pink}} color, {{c2::bright-red}} pinpoint bleeding, soft with turgor.')
T('xcplPFoqTO','Perforator vessel spasm is relieved with {{c1::lidocaine}} or {{c1::papaverine}}, or by {{c2::adventitial stripping}}.')
T('y4WJpTh1YG','{{c1::Direct}} distant flaps suit donor sites that can be brought to the defect: {{c2::thenar}}, {{c2::cross-leg}}, and {{c2::groin}} flaps.')
