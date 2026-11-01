# Remediation plan — Grabb ch080 Hand Infections: 120 earlier-AI notes (June import) + 162 July-run notes.
# The July run re-carded almost every earlier fact, so the earlier dense versions are suspended as duplicates
# and the run versions kept (they are shorter and already closer to the house voice).
J95='!!PSU::Resources::Janis::Part.VI::(095)_Hand_Infections'
G80='!!PSU::Resources::Grabbs.Smith::Part.VIII::(080)_Hand_Infections'
F801={'col':5,'caption':'Figure 80.1. Pyogenic flexor tenosynovitis (A); initial limited incision and drainage (B); extensile approach for severe infection (C); more limited approach for less severe disease (D).','file':'GrabbSmith9_ch80_fig80.1.png','width':450,'tag':G80}
F952={'col':6,'caption':'Figure 95.2. Thenar deep space abscess (deep to volar fascia).','file':'Janis_ch95_fig95.2.png','width':450,'tag':J95}
F954={'col':6,'caption':'Figure 95.4. Radial and ulnar bursae communicating via the space of Parona may cause a horseshoe abscess.','file':'Janis_ch95_fig95.4.png','width':450,'tag':J95}
LM='!!PSU::Landmark.Studies::Hand'
D=lambda k: dict(action='suspend',reason=f'B7 duplicate of run card {k}')
S=lambda r: dict(action='suspend',reason=r)
E={
# ---- earlier-AI batch
'E1KYO9PO5Y':D('nicD+dNYGm'),'lwjBwZI5XH':D('94B8kbrP7F'),'7YJ0iascZi':D('jP6xGbqNhl (itself suspended as trivia)'),
'62nFiYhMrr':D('NxzJSSA31h'),'PByw9zCIOO':D('qnFB3mrVM1'),'SvZPuJtmYw':D('RZfeux8Xau'),'tQuZtpMAwX':D('p8jv3j0ZEE'),
'kVaj1i5mxR':D('bMGVViVGbb'),'fbF3SjjnTo':D('8Rv2AtTAZV'),'4qGYktOQNa':D('FSNfHURpeq'),
'BoDgCL131J':dict(action='edit',reason='A6 parenthetical; C1 Extra',text='Acute paronychia symptoms begin {{c1::2 to 5 days}} after minor nail trauma.',extra='manicure, nail biting (onychophagia), ingrown nail (onychocryptosis)'),
'cMTRuzIs5P':D('gg1EIoSgeF and +bb5gzo5Uy'),'oSc9dti1oi':D('0Zawc/Kj2H'),'i03yH3d8S7':D('tsu50/RG1m and tLLcbKRrlX'),
'2taD0AxQuw':D('VnY5Pt1x4I'),'7nt9ymd4k2':D('TbPh25WxQF'),'v84Vq6RlIn':D('+bb5gzo5Uy'),'YzporTekN6':D('VB0KUYIv+g'),
'8yULUqs7ga':D('Tx8XS/7AL8'),'eIZ9deBvbs':D('7WXuBKl6FP'),'BkRIPMpFzE':D('xL00qLoI6Q and J7LV2GINQH'),
'Zh4lEr3oYR':D('0ywgEnPDuC and b+LirtDLEL'),'miqYtDmVGz':S('B6 trivia: onychomycosis prevalence'),
'GGsHacvpRa':D('8JJ/lgDZVC'),'QxJxkqq1Ca':D('+mzsqM0Amu (KOH point-of-care added there)'),
'dSRk1fNucY':D('rSXz8MUvKw and Qsery3t4Ha'),'rbaMVAa5rf':D('atEkZniogP'),'st7q59XlXR':D('m6QN4VruUW'),
'Yukq0XcH5B':D('QG5/XmU2iu, tnk/MQJ3rQ, /hEatnNCmU'),'rhdRXQG5Rx':D('MAOWRDscqM'),'nYJN2TC2Af':D('21Oduvu3pe'),
'sItzin10Rr':D('KZCVu53hkH'),'Wyu8ap1KG2':D('zp0yh9iq3H'),'ujgEM5WNmX':D('prnne1hCeY'),'u0sDMChpaj':D('fdms/6PHkb'),
'lilTCFTDZj':D('SZ5FW5qQCq'),'k0Pi1U8i5M':D('OZvH90g0d/'),'XMNV0maCum':D('I0aTAqrkJJ (figure 80.1 already there)'),
'SM9086ekfA':D('GJoUGPSYHZ and PO5dslJIut'),'AivKXo3W9o':D('LOSgYOFoCt'),'Qp5kZaimtw':D('3t5AOzNDSp'),
'Le8Gx6NVEj':D('qlopGtV2r7'),'1II7W3kUTx':D('Q7ku3YoC85'),'dw2mjY1UMm':D('h6qZF2ISIa (acute carpal tunnel added there)'),
'0HP2fKoxYp':D('8/+hJZMm0k and 5YRaOxbrFZ (figures 95.2/95.3 there)'),'tjGDvcFCPb':D('wCFB0MNWyU'),
'2488bFNVs4':D('W5GGp7pMSJ'),'zsGgXNhx01':D('oqSTKehzDY'),'2bPeWxruiC':D('rbm8t2ea2I'),
'EY0Tq2mAA7':dict(action='edit',reason='B1; A4 semicolon; C1 Extra',text='Herpetic whitlow incubates {{c1::2 to 20 days}} and resolves in {{c2::3 to 4 weeks}}.',extra='~20% recur<br>purulent discharge: bacterial superinfection'),
'vQvLugvc0u':D('9/IJ23Zq3k'),'4A07IYb1tr':D('gW7XAgMDwJ'),'jgzsqJjbHh':D('52FbbcALJG'),'55Py4f1VJV':D('4aFvaEtaW1 (6 to 12 month course added there)'),
'vM7dV8yYRG':D('Ag5bajGQkT and NNkbvgdrt+'),'y9XRPlnUaF':D('tvRgvLWQj4'),'AFgy9PFbHB':D('DD1l7I67Pv'),
'uKNl2TxmAp':D('02JmWXOoPg and I9sCgIzSTa'),'DYH78zVqN0':D('KCXe1dR/11'),'KpGAbz9B9j':D('SXOmFLYPGx'),'Jog3ZzkSoB':D('/PqFo2tIxE'),
'Lp8odBcXUJ':dict(action='edit',reason='A1 "We identify"; B1',text='In open drainage of the septic wrist, the {{c1::extensor pollicis longus}} is freed from the third compartment and transposed {{c2::radially}}.',extra='left transposed for easy identification at any later surgery<br>drain out at 12 to 24 hours; heals by secondary intention'),
'ORic94HpZ3':dict(action='edit',reason='absorbs LM4i1XO3I2; B1',text='Arthroscopic washout of the septic wrist gave {{c1::fewer operations and shorter stay}} than open treatment (Sammer and Shin).',extra='retrospective; selection bias, superiority unproven'),
'xxhqYJVWKY':D('d1P8YG+4pX and goJUMTiC+u'),
'5j3JvaG9lh':dict(action='edit',reason='B1; unique infection rates kept',text='Cat bites become infected in about {{c1::50%}} of cases, dog bites in only about {{c2::4%}}.',extra='cat bite: deep puncture, deep inoculum<br>augmentin, close follow-up, tetanus and rabies'),
'ZTYnC6FXn9':D('7QIdR2rVLn'),'TfP2fHURzK':D('480BNWiTbQ and 89jiwVF0wo'),'IpRuAws4nE':D('dLsEzjdaGD'),'sEzLQMq0YW':D('YC5yW63Pld'),
'sLwENv9cEk':D('lJnOnSb/Yy'),
'dJyGcsFVBd':dict(action='edit',reason='A1 "We leave"; B1',text='After forearm necrotizing-infection debridement, leave a {{c1::skin bridge}} over the distal forearm to keep the {{c2::median nerve}} covered.',extra='median nerve is superficial after extended carpal tunnel release'),
'v2HuVYwBQd':D('VVccsw/PwJ and UmYgh3eL7O'),'OIkdgAnJG6':D('V/ts+sJdCc and wIxv/sdI2U'),'Btd29tNulh':D('XWV7c0ZzRY'),
'4Z93xgmeBH':D('5rAR6nW1xK and Dc8fyXNc75'),'AoXSvDgi4a':D('sycROs+eOE'),'oJzH2R6fAG':D('tLB6bs0Hkk and s8LrBtiy3s'),
'VTN8loIyss':D('vDDN8hIc7C and cdjvTnlFNE'),'uwh7JvFVWQ':D('PBaXUxZBoS'),'o4wuC2e63r':D('iVIcHN87Z3 (treatment added there)'),
'Kdl4DoTX17':S('B6 authorship trivia (Kanavel 1939 textbook)'),'0mq0pXbgfb':S('B6 landmark card tests authorship only'),
'0kgX1ykMhB':dict(action='edit',reason='C1 Extra',extra='early soaks may decompress spontaneously<br>topical antibiotics: early nonsuppurative cases'),
'bo463sISQG':D('eU4nfy282R'),'8K9RvEsm0k':D('AzaKjtW8sY, 6vAzdC82Hc, 7WXuBKl6FP'),
'tLLcbKRrlX':dict(action='keep',reason='keeps both aerobic and anaerobic isolates; JKHpPBq6Dy suspended'),
'BFZKnxy0dV':dict(action='edit',reason='C1 Extra',extra='topicals first-line for mild-to-moderate disease (side-effect profile)'),
'dmbSYzEdju':D('Qsery3t4Ha'),
'h1dOvOsi8q':dict(action='edit',reason='C1 Extra',extra='office procedure under local; evidence limited by poor compliance'),
'38Fu8uQKmW':D('kreUGbCfR8'),'zJby1T23dM':D('QG5/XmU2iu and /hEatnNCmU'),
'2WW98NyxU4':dict(action='edit',reason='B1; C1 Extra',text='The typical flexor tenosynovitis patient: a {{c1::middle-aged man}} with {{c1::diabetes}} and {{c1::penetrating trauma}} to the dominant {{c2::middle finger}}.',extra='mean age ~47; fusiform swelling in 97%'),
'aPmZuJZPFt':D('GYhajo83fD (16-gauge catheter added to I0aTAqrkJJ)'),
'9HqWZXrAwF':dict(action='edit',reason='C1 Extra; fig 80.1',extra='continuous irrigation: troubleshooting burden on unfamiliar nursing teams',fig=[F801]),
'LEx5zRIrYo':D('+oFGSKUzY+'),'Ezx7oGdGty':D('PO5dslJIut'),'MQ2KIOVdbo':D('5YRaOxbrFZ'),
'CTE2TwNeZv':dict(action='edit',reason='C1 Extra',extra='between extensor tendons (superficial) and metacarpals with interosseous fascia (deep)<br>drain over the 2nd metacarpal and 4th web space'),
'ANyoQPiVhi':dict(action='edit',reason='A4 semicolon',text='A hypothenar space infection causes localized {{c1::painful hypothenar swelling}}, and drainage must spare the {{c2::neurovascular bundle}}.'),
'Q0ZYHnx936':D('HfJeDrc2V6'),
'nf5MNlsaha':dict(action='edit',reason='C1 Extra',extra='small joints: lavage with 0.5 mL saline for a testable sample'),
'2cghgFBWni':dict(action='edit',reason='C1 Extra',extra='individually nonspecific'),
'CO3SkifzsX':dict(action='edit',reason='A4 semicolon; C1 Extra',text='The diagnostic standard for necrotizing fasciitis is {{c1::soft tissue biopsy}} showing necrosis, with the intraoperative {{c2::finger test}} of separating planes.',extra='serial debridements on consecutive or alternating days'),
'JVRCpqJg5y':D('HJ6Kr6vz+B'),
'K4jWytcoBv':dict(action='edit',reason='C1 Extra',extra='Lowenstein-Jensen culture up to 8 weeks; may mimic carpal tunnel syndrome'),
'o1W4loyG3x':D('qGLzIB7B1T'),'x307aTeCwN':D('s8LrBtiy3s and tLB6bs0Hkk'),'l8xwOITVO5':D('cdjvTnlFNE'),
'GXTChelf3x':D('5p7cuELBS1 (6 to 8 week course added there)'),'f6uKKH54S9':D('TVSylzPkZG'),'BAj5Agxfkf':D('TWy0upqxUt'),
'd63GY23yfp':S('B6 landmark card tests authorship only'),'I9GGL0ZjD4':S('B6 landmark card tests authorship only (Pang named in LOSgYOFoCt)'),
'FqtpxSfwoB':S('B6 landmark card tests authorship only (Tosti named in VB0KUYIv+g)'),'bR9UdtM7zC':S('B6 landmark card tests authorship only'),
'pZuZSw9CyP':S('B6 landmark card tests authorship only'),'LM4i1XO3I2':D('ORic94HpZ3'),'rLQJ9Xw40y':S('B6 landmark card tests authorship only'),
# ---- July-run batch
'jP6xGbqNhl':S('B6 trivia: single-center annual MRSA increase'),
'VB0KUYIv+g':dict(action='edit',reason='A1 "Tosti et al found"; C2 Extra',text='Topical {{c1::steroids}} beat oral {{c2::antifungals}} for chronic paronychia (Tosti), implicating contact dermatitis.',extra=''),
'J7LV2GINQH':dict(action='edit',reason='C1 Extra',extra='taxanes 35%, EGFR inhibitors 17%, antiretrovirals 4%, retinoids, methotrexate'),
'RZfeux8Xau':dict(action='edit',reason='Landmark tag removed',tags_rm=[LM]),
'+mzsqM0Amu':dict(action='edit',reason='absorbs QxJxkqq1Ca',extra='point of care: KOH prep of nail scrapings'),
'JKHpPBq6Dy':D('tLLcbKRrlX'),
'I0aTAqrkJJ':dict(action='edit',reason='absorbs aPmZuJZPFt',extra='distal midaxial incision on the noncontact side (ulnar index, radial small)<br>16-gauge angiocatheter, gravity saline toward the worse segment'),
'OZvH90g0d/':dict(action='edit',reason='fig 80.1',fig=[F801]),
'GYhajo83fD':dict(action='edit',reason='fig 80.1',fig=[F801]),
'OiWZkG+YZC':S('B6 authorship trivia; Kanavel eponym lives in 21Oduvu3pe'),
'5YRaOxbrFZ':dict(action='edit',reason='fig 95.2',fig=[F952]),
'C+8lOvrLCM':dict(action='edit',reason='fig 95.2',fig=[F952]),
'h6qZF2ISIa':dict(action='edit',reason='absorbs dw2mjY1UMm; fig 95.4',extra='infection here: acute carpal tunnel syndrome',fig=[F954]),
'y9kATuwS2Q':dict(action='edit',reason='fig 95.4',fig=[F954]),
'gW7XAgMDwJ':dict(action='edit',reason='B3 cloze on an instruction; caps',text='Herpetic whitlow is {{c1::not::is/is not}} incised unless bacterial superinfection is strongly suspected.'),
'4aFvaEtaW1':dict(action='edit',reason='absorbs 55Py4f1VJV',extra='self-limited: 6 to 12 months in immunocompetent hosts'),
'5p7cuELBS1':dict(action='edit',reason='absorbs GXTChelf3x',extra='self-limited, heals with a scar in 6 to 8 weeks'),
'DD1l7I67Pv':dict(action='edit',reason='caps emphasis',text='Septic wrist arthritis has a {{c1::higher}} incidence of diabetes mellitus (54% vs 8%) than noninfectious inflammatory arthritis.',extra='lower rates of chronic renal failure, gout, hyperuricemia'),
'z9E7bnn1uF':dict(action='edit',reason='caps emphasis',text='On wrist radiograph, {{c1::chondrocalcinosis}} correlates strongly with a nonseptic cause of arthritis.'),
'PxZtcZXUNP':dict(action='edit',reason='A1 author-first stem',text='{{c1::75%}} of clenched-fist injuries involve tendon, capsule, or bone (Patzakis), so they are explored surgically.'),
'iVIcHN87Z3':dict(action='edit',reason='absorbs o4wuC2e63r',extra='treatment: systemic steroids or potassium iodide<br>may follow infection or vaccine, or signal malignancy'),
'dLsEzjdaGD':dict(action='keep',reason='Needs.Review stays (LRINEC OCR)'),
}
# --- length fixes after first build ---
def T(g,t,r='B1 trim'):
    E.setdefault(g,dict(action='edit',reason=r)).update(action='edit',text=t)
    if r not in E[g]['reason']: E[g]['reason']+='; '+r
T('nf5MNlsaha','Aspirate a septic MCP joint off the {{c1::central tendon axis}}, and an IP joint between the {{c2::central slip and lateral band}}.')
T('CO3SkifzsX','The diagnostic standard for necrotizing fasciitis is {{c1::soft tissue biopsy}} showing necrosis, with the {{c2::finger test}} intraoperatively.')
T('OZvH90g0d/','Limited {{c1::catheter irrigation}} of flexor tenosynovitis gives better range of motion than open drainage without more infections.')
T('5p7cuELBS1','{{c1::Orf}} is a sheep and goat poxvirus of butchers, farmers, and veterinarians, and {{c2::milker nodule}} is the cow analogue.')
T('21Oduvu3pe','Kanavel signs of flexor tenosynovitis: {{c1::flexed posture}}, {{c1::fusiform swelling}}, {{c1::sheath tenderness}}, {{c1::pain on passive extension}}.')
T('3t5AOzNDSp','Flexor tenosynovitis amputation rate is about {{c1::4.5%}} overall, higher with diabetes (39%), vascular disease (71%), and renal failure (64%).')
T('6vAzdC82Hc','Eponychial {{c1::marsupialization}} for chronic paronychia excises a crescent of skin proximal to the eponychial fold, healing secondarily.')
T('7QIdR2rVLn','Necrotizing fasciitis {{c1::type I}} is polymicrobial, whereas {{c2::type II}} is monomicrobial, typically group A streptococcus.')
T('7WXuBKl6FP','En bloc proximal nail fold excision for chronic paronychia cures {{c1::70%}} with nail plate avulsion versus {{c2::41%}} without.')
T('9LYfMc48RR','Close the extensor defect after septic arthritis drainage with {{c1::monofilament}} absorbable suture, since {{c2::braided}} suture harbors bacteria.')
T('AzaKjtW8sY','In the {{c1::Swiss-roll}} technique for chronic paronychia, the eponychium is incised laterally, reflected, and sutured proximally over gauze for 1 to 2 weeks.')
T('Ioxyy/sHCr','In Cierny-Mader, a {{c1::B}} host has local or systemic compromise and a {{c1::C}} host is one for whom treatment is worse than the disease.')
T('LOSgYOFoCt','Pang poor-prognosis factors in flexor tenosynovitis: age over {{c1::43}}, DM, PVD, renal failure, {{c2::subcutaneous purulence}}, {{c3::digital ischemia}}, polymicrobial infection.')
T('LiYk90HarK','Septic arthritis odds rise with fever, positive blood culture, {{c1::smoking}}, and symptoms severe enough for empiric antibiotics.')
T('PBaXUxZBoS','{{c1::Pyoderma gangrenosum}} gives painful ulcers, associates with inflammatory bowel disease, and worsens with surgery ({{c2::pathergy}}).')
T('QG5/XmU2iu','A felon without a pointing abscess is drained by a {{c1::midaxial (lateral)}} incision on the noncontact side: ulnar for index to ring, radial for small and thumb.')
T('VnY5Pt1x4I','Chronic paronychia risk occupations (prolonged water or irritant exposure): {{c1::dishwashers, housekeepers, swimmers, florists, bartenders, gardeners}}.')
T('bMGVViVGbb','Poorly controlled diabetics get deeper hand infections with more {{c1::repeat drainage}} and {{c2::amputation}}.')
T('fdms/6PHkb','Early flexor tenosynovitis on ultrasound: synovial sheath thickening and tendon enlargement over {{c1::25%}} versus the contralateral side.')
T('nxT6xJ64Jy','In extremity necrotizing infections, the commonest isolates are {{c1::Staphylococcus and Streptococcus}} (72%) and the commonest comorbidity {{c2::diabetes}} (31%).')
T('qnFB3mrVM1','Antibiotics {{c1::should not::should/should not}} wait for surgery, since early dosing does not reduce culture yield from drained hand abscesses.')
T('LOSgYOFoCt','Pang poor-prognosis factors: age over {{c1::43}}, DM, PVD, renal failure, {{c2::subcutaneous purulence}}, {{c3::digital ischemia}}, polymicrobial infection.')
T('QG5/XmU2iu','A felon without a pointing abscess gets a {{c1::midaxial (lateral)}} noncontact-side incision: ulnar for index to ring, radial for small and thumb.')
T('nxT6xJ64Jy','Extremity necrotizing infections: commonest isolates {{c1::Staphylococcus and Streptococcus}} (72%), commonest comorbidity {{c2::diabetes}} (31%).')
