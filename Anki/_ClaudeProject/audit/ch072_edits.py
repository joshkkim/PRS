# Remediation plan — Grabb ch072 Nipple-Areolar Reconstruction: 103 earlier-AI notes (June import).
# 38 Landmark.Studies notes: authorship-only cards whose finding is carded elsewhere are suspended; cards holding a
# unique finding are re-clozed on the finding. Three image-anchored notes had the figure pasted into Text; the
# figure stays in the Grabb field, so Text is reduced to the cloze sentence.
S=lambda r: dict(action='suspend',reason=r)
D=lambda k: dict(action='suspend',reason=f'B7 duplicate of {k}')
E={
'6NmZIDe2U7':dict(action='edit',reason='B1; A4 parenthetical; C1 Extra',text='NAC reconstruction re-creates a {{c1::three-dimensional}} structure matching the contralateral nipple in appearance and projection, positioned on the mound.',extra='final step, after the mound is finalized'),
'XhFw7Ou4SO':dict(action='edit',reason='B1; A4 parenthetical; C1 Extra',text='NAC reconstruction is best offered {{c1::after the final breast result}}, with symmetric size, shape, and volume.',extra='earlier: mound revisions can malposition the nipple'),
'2mIYXo37tQ':dict(action='edit',reason='C3 discrepancy form',text='Nipple-areolar reconstruction is most commonly performed at least {{c1::3 months}} after the last revision or reconstruction to allow scar healing.',extra='[GRABB: 3 months or more after the last revision; JANIS: 3 months after autologous or after the 2nd implant stage; OT: 3 to 6 months]'),
'5ZBA3oA0eR':dict(action='edit',reason='B1; A4 parenthetical to Extra',text='Beyond mastectomy, indications for NAC reconstruction include {{c1::congenital absence}}, {{c1::trauma}}, {{c1::burns}}, and iatrogenic loss.',extra='iatrogenic: breast reduction, esthetic procedures'),
'NY8816IStH':dict(action='edit',reason='C1 Extra',extra='implant and autologous alike'),
'EMHLdtPmfE':dict(action='edit',reason='A4 parenthetical around the cloze; E1',text='The ideal NAC position points {{c1::10 to 15°}} laterally and lies along the {{c2::breast meridian}}.'),
'U381KbuxNI':dict(action='edit',reason='C1 Extra',extra='varies with breast volume<br>Sanuki, 600 breasts'),
'AemSCBPsZw':dict(action='edit',reason='C1 Extra',extra='OT templates: 38, 42, or 48 mm'),
'KImmpA2CmH':dict(action='edit',reason='B1; A4 parenthetical in cloze; C1 Extra',text='The optimal nipple placement is the point of {{c1::maximum projection}} on the mound, which may not match ideal measurements.',extra='measurements alone often place it too medial or lateral'),
'St5ANZ7nLt':dict(action='edit',reason='A4 semicolons; E1; C1 Extra',text='Traditional nipple landmarks: sternal notch to nipple {{c1::19 to 21 cm}}, midline to nipple {{c2::9 to 11 cm}}, nipple to IMF {{c3::7 to 8 cm}}.',extra='asymmetric breasts: keep the ratios to the footprint, not absolute numbers'),
'eVNy1W7rf7':dict(action='edit',reason='B1; slashes in cloze',text='Letting the patient position {{c1::NAC prosthetics or stickers}} at home in a mirror is a shared decision that increases satisfaction.'),
'9CbJLerX1f':S('B6 trivia: number of published flap designs'),
'lR2luEaCUC':dict(action='edit',reason='C1 Extra',extra='orient so the blood supply enters away from the old scar'),
'Uze4dwczBW':dict(action='edit',reason='B1; A4 parenthetical; C1 Extra',text='A reconstructed nipple has permanent projection, {{c1::no erectile tissue}}, and no sensation unless a sensate flap or nerve coaptation was used.',extra='will not flatten or contract like a native nipple'),
'eJqoTHkp3t':dict(action='edit',reason='B1; A4 semicolon; absorbs EIF8EJcQAy',text='Surgical nipples are overcorrected by {{c1::25 to 50%}}, commonly built {{c2::twice}} the desired final height, to allow for scar contraction.',extra='[GRABB: overcorrect 25-50%; JANIS/OT: build 2x the final height]<br>reducing is easier than augmenting'),
'KL8ONqPlkj':dict(action='edit',reason='B1; "vs"',text='Patient factors that worsen nipple reconstruction outcomes: {{c1::radiation, diabetes, skin disorders, thin mastectomy skin, smoking}}, and implant plane.'),
'ZmBxvE7pXZ':dict(action='edit',reason='B1; A4 semicolon',text='The CV flap is popular for its {{c1::ease of design and reliability}}, with a standard {{c2::1 cm}} nipple and a 42 to 45 mm tattooed areola.'),
'HI5MJ9ygS9':dict(action='edit',reason='A4 semicolon; B1',text='CV flaps designed too small cause {{c1::distal skin ischemia}}, and too large a hard donor closure or breast mound flattening.'),
'kPivEayjgk':dict(action='edit',reason='figure and caption pasted into Text (kept in Grabb field); C2 Extra',text='In the CV flap, the nipple projects from the {{c1::curved C portion}} of the design, and scars must not cross the dermal flaps or skin-bridge base.',extra=''),
'LpD1yhcFpP':dict(action='edit',reason='B1; A4 semicolon; ≥ symbol',text='After CV flap reconstruction the nipple {{c1::settles over the next few months}}, and the areola is tattooed {{c2::3 months}} or more later for ink uptake in scar.'),
'bo2yM55vQu':S('B6 year clozes; Losken and Bostwick kept in FKg7y4p5bn'),
'1HRK9bvpZy':dict(action='edit',reason='A1 "In the Janis description"; B1; C1 Extra',text='In the C-V flap, the {{c1::width of the V flaps}} sets projection, designed twice the desired, and the {{c2::diameter of the C flap}} sets nipple diameter.',extra='OT: nipple base 1 cm, V flaps 2 to 2.5 cm long, C flap 0.5 to 1 cm high'),
'XLeip8JvpJ':dict(action='edit',reason='C1 Extra',extra='vs skate flap: donor closed primarily, no graft'),
'wkQ37B4bHl':dict(action='edit',reason='A4 parenthetical and semicolon; C1 Extra',text='The star flap, a skate and CV variant described by {{c1::Anton and Hartrampf}}, has two tapered lateral arms plus a smaller central arm.',extra='lateral arms form the sides, the central arm the top'),
'yCGnYD4Am1':dict(action='edit',reason='A1 "Operative Techniques:" prefix; absorbs dhN9Yp7M9k',text='The star flap loses about {{c1::43%}} of nipple projection at 12 months, versus {{c2::32%}} for the C-V flap (Valdatta).'),
'wqu7CTCLLT':dict(action='edit',reason='A4 semicolon; C1 Extra',text='The skate flap best matches a {{c1::large contralateral nipple}}: a central dermal-fat pedicle with lateral wings wrapped around it.',extra='donor usually needs a small skin graft'),
'ES0IUkFAsM':dict(action='edit',reason='A1 prefix; C1 Extra',text='The {{c1::Cordeiro}} modification of the skate flap is preferred for {{c2::implant-based}} reconstruction and needs a full-thickness skin graft for the areola.',extra='groin donor: best areolar color match<br>minor complications about 7%, mostly donor site'),
'k0qrqobeIM':dict(action='edit',reason='A1 prefix; C1 Extra',text='The {{c1::Hammond}} modification of the skate flap, for {{c2::autologous}} reconstruction, adds a periareolar {{c1::purse-string}} suture allowing primary donor closure.',extra='CV-3 Gore-Tex purse-string, 10 or more buried throws<br>subcuticular closure with a taper needle'),
'gmnET5rjTq':dict(action='edit',reason='E2 unit form; slash; C1 Extra',text='The S flap, or modified double-opposing tab flap, uses opposing dermal flaps {{c1::1 cm}} wide with an overall length of {{c2::42 to 45 mm}}.',extra='wrapped around each other in a spiral'),
'G1JlOnqMIo':dict(action='edit',reason='Extra repeated the stem',extra=''),
'AHJHThX1Iu':dict(action='edit',reason='A4 parenthetical and semicolon; C1 Extra',text='In the modified double-opposing tab flap, each flap should be at least {{c1::18 mm}} wide, since wider flaps improve blood supply but risk an oval nipple.',extra='Kroll: a double flap has better blood supply per unit tissue'),
'EF2t52qXpO':dict(action='edit',reason='A4 parenthetical around the cloze; semicolon',text='The Bell flap suits nipples with under {{c1::5 mm}} of projection: a pull-out flap folded on itself with a periareolar purse-string closure.'),
'cY1XXebKVe':dict(action='edit',reason='symbol in cloze',text='The fishtail flap is a C-V flap modification with the V flaps angled {{c1::under 180 degrees}} apart.'),
'07ob38HZ9A':dict(action='edit',reason='A1 prefix',text='The {{c1::keyhole}} flap suits autologous reconstruction with a round skin paddle and produces both a projecting nipple and an areola.'),
'oOLvmQnnjS':dict(action='edit',reason='B1; A4 semicolon and parenthetical; C1 Extra',text='Nipple sharing, for a native nipple large enough to tolerate reduction, is in effect a {{c1::full-thickness composite graft}}.',extra='avoid grafting onto scar<br>best color and texture match, suits irradiated skin'),
'VnodFFpJB4':dict(action='edit',reason='A4 parentheticals; C1 Extra',text='In nipple sharing, the distal {{c1::three-fifths}} of the opposite nipple is removed transversely, or half excised longitudinally.',extra='candidate: willing to lose about half the nipple height<br>OT: contralateral nipple over 5 to 6 mm'),
'VV4iIlqusa':dict(action='edit',reason='C1 Extra',extra='OT: donor sensation decreased in 47%'),
'rqpZO3TsTi':dict(action='edit',reason='figure and caption pasted into Text (kept in Grabb field)',text='In nipple sharing, avoid grafting onto {{c1::prior scar}}, which has lower take.'),
'i7HNoXfddp':dict(action='edit',reason='B1; slashes; A4 parenthetical; C1 Extra',text='Full-thickness skin grafts allow areolar creation on a radiated or scarred mound {{c1::without flattening}} the breast.',extra='donor: groin or the discarded mastectomy mound, onto a de-epithelialized bed<br>first used by DiPirro (burn)'),
'PNA2CCljEx':dict(action='edit',reason='B1; A4 semicolon',text='A full-thickness NAC graft may retain {{c1::nipple ducts}} that clog or drain, removed with a core circular biopsy blade.'),
'5qEHPqtR6F':dict(action='edit',reason='B6 decade cloze; A4 semicolon',text='Modern {{c1::3D}} areolar tattooing recreates a realistic NAC and has reduced the need for surgical areolar reconstruction.',extra='tattooing since the 1970s'),
'HLXRBYAfp1':dict(action='edit',reason='A4 parenthetical',text='In 3D areolar tattooing, a light inner circle mimics the nipple, with a darker border {{c1::thicker inferiorly}} to cast a shadow.'),
'R7u1VA5it5':dict(action='edit',reason='A4 parenthetical; C1 Extra',text='Intradermal tattoo cannot hide {{c1::spread scars}}, because scar tissue does not reliably take pigment.',extra='a healed full-thickness graft takes tattoo better than a tension scar'),
'P2u9Ym7Cfn':dict(action='edit',reason='A4 parenthetical; C2 "Board point" narration in Extra',text='Areolar tattooing is avoided, or patch-tested first, in patients allergic to {{c1::red dye}} or with a prior tattoo reaction.',extra='chemo, radiation, scar: not absolute contraindications'),
'lPOnMM9gqP':dict(action='edit',reason='A4 parenthetical in cloze; C1 Extra',text='Patients with a {{c1::blood disorder, diabetes, autoimmune disease, or skin disorder}} are screened before NAC tattooing.',extra='complications (low risk): infection, hypertrophic scar, keloid, dermatitis, granuloma, allergy'),
'v5WXr2DOgG':dict(action='edit',reason='B1; A4 semicolon',text='A traditional areolar tattoo is made {{c1::darker than desired}} since it fades within weeks, and is done {{c2::3 to 4 months}} after nipple reconstruction.'),
'lqj9Ctk1xI':dict(action='edit',reason='B1; A4 parenthetical; C1 Extra',text='Nipple augmentation materials include dermis, cartilage, ADM, fat, and fillers such as {{c1::hyaluronic acid and hydroxyapatite}}.',extra='staged augmentation: fewer complications than immediate'),
'VQQ4lUw0cg':dict(action='edit',reason='A4 parenthetical to Extra; slash',text='The main downside of augmenting a reconstructed nipple with a product is {{c1::extrusion or skin breakdown}}.',extra='immediate ischemia, or delayed pressure thinning'),
'wax7FrKK6d':dict(action='edit',reason='A4 abbreviation parentheticals',text='The Biodesign Nipple Reconstruction Cylinder is porcine {{c1::small intestinal submucosa}} and the only {{c2::FDA-cleared}} device for NAC reconstruction.'),
'E20FSvN8Yt':dict(action='edit',reason='A4 parenthetical',text='In the Biodesign cylinder prospective study, average projection fell from {{c2::10.5 mm}} at 1 week to {{c1::3.8 mm}} at 12 months.'),
'teWJhNS6UD':dict(action='edit',reason='A4 parenthetical',text='Nahabedian showed AlloDerm between apposing local flaps limited nipple shrinkage to {{c1::38-50%}} at 6 months.'),
'oXlvm8SN5g':dict(action='edit',reason='A4 parentheticals; slash',text='Nipple reduction options: {{c1::wedge excision}} reduces width and projection, core punch reduces width only, amputation reduces projection.'),
'EYHcCxQwLa':dict(action='edit',reason='slashes in clozes; B1',text='The most common early nipple reconstruction complication is {{c1::partial necrosis}}, and the most common late one is {{c1::flattening}}.'),
'Ho1O2ALbw2':dict(action='edit',reason='A4 parenthetical; C2 "Grabb Q4" narration in Extra',text='Shestak showed local flaps flatten by {{c1::50-70%}} over {{c2::2 years}}, with the bell flap losing the most projection.',extra=''),
'SAQ18O7Gt0':dict(action='edit',reason='figure and caption pasted into Text (kept in Grabb field)',text='Most nipple projection loss occurs within the first {{c1::2 months}} postoperatively.'),
'60ZxpzK8nJ':dict(action='edit',reason='A4 parenthetical; C2 "Grabb Q4" narration in Extra',text='Kroll identified increasing {{c1::flap width}} as the single most important factor for long-term projection.',extra='more perfusion to skin and fat, less fat necrosis'),
'EIF8EJcQAy':D('eJqoTHkp3t (overcorrection)'),
'nxMRpPZYOy':dict(action='edit',reason='B1; A4 parenthetical; C1 Extra',text='Irradiated patients have more wound contraction and ischemic complications, so a {{c1::3D tattoo}} may beat a surgical flap.',extra='vascular fibrosis, poor local flap perfusion'),
'RQ7WPqkOaq':dict(action='edit',reason='C1 Extra',extra='eye covers, nipple shields, drain-sponge bolsters, biopatches: protect without compressing the apex'),
'YmMfv51xLN':dict(action='edit',reason='caps emphasis; "Key technical pitfall" narration; C1 Extra',text='Do not {{c1::overdissect around the planned pedicle}} of a nipple flap, since this disrupts blood flow.',extra='avoid prior scars<br>taper flap tails thinner distally'),
'c0yyLu0p6O':dict(action='edit',reason='B1; em dash; A4 parenthetical',text='In implant patients, assess the {{c1::thickness of the mastectomy skin flaps}} before nipple reconstruction, since thin skin flattens the nipple.',extra='risk of implant exposure'),
# ---- landmark cards
'xYY2awpYqf':dict(action='edit',reason='§8b cloze the finding',text='The {{c1::dermal-fat flap}} of Hartrampf and Culbertson (1984) is the conceptual basis for the skate and star flaps.'),
'kDiyMekMuh':S('B6 landmark card tests authorship only; S flap carded in gmnET5rjTq'),
'FKg7y4p5bn':dict(action='edit',reason='§8b cloze the finding',text='Losken and Bostwick (2001) gave the long-term evaluation of the {{c1::C-V flap}}, which evolved from the skate flap to allow {{c2::primary donor closure}}.'),
'lugZexzMNw':S('B6 landmark card tests authorship only; Bell flap carded in EF2t52qXpO'),
'tBmI1TlQDb':D('lCXv7XYCar (double-opposing tab flap)'),
'UHDlV2iqQH':D('3IVyOcEUs9 (MDOT vs star projection)'),
'NcT9bCVX1S':D('Ho1O2ALbw2 (Shestak flattening)'),
'gx3nJJ1Tu8':S('B6 landmark card with no finding (Few 1999)'),
'otyFzP1S0m':S('B6 series-size trivia; Cordeiro modification carded in ES0IUkFAsM'),
'7KRvWjYWqi':D('k0qrqobeIM (Hammond purse-string)'),
'pEMDXfIX4d':dict(action='edit',reason='§8b cloze the finding',text='The {{c1::double-opposing periareolar}} flap of Shestak and Nguyen (2007) reconstructs nipple and areola in one stage.'),
'nGr1ORmxeX':S('B6 landmark card: nomenclature history (Eskenazi modified star)'),
'NTrFMq61mw':S('B6 landmark card with no finding (Spear and Arias tattoo experience)'),
'HBRnDDCbbl':D('5qEHPqtR6F (3D tattoo)'),
'5gBdvYQk4F':D('w4bqnccWlY (Draper 22%)'),
'kh00iMKzxd':dict(action='edit',reason='§8b cloze the finding',text='Han and Hong (1999) classified the {{c1::inverted nipple}} into three grades.'),
'BJQbfaXMc3':D('U381KbuxNI (Sanuki 1.3 cm)'),
'dhN9Yp7M9k':D('yCGnYD4Am1 (Valdatta 32%)'),
'SltmdyoCOQ':D('NY8816IStH (satisfaction)'),
'fJgwYVqoxN':D('NY8816IStH (satisfaction)'),
'Iq4AANLogl':dict(action='edit',reason='C1 Extra',extra='distant donor morbidity, rarely used given 3D tattoo'),
'bSfSVZCZxU':dict(action='edit',reason='C1 Extra',extra='plastic devices on the skin, donor morbidity'),
'Yew6HGonuE':dict(action='edit',reason='B6 year cloze removed',text='Skin grafting for nipple-areolar reconstruction was first described by DiPirro for {{c1::burn}} reconstruction.'),
'wob3JjHHKi':S('B6 non-testable (reasons patients decline)'),
'3lnIyjzZHC':S('B6 non-testable ("optimal result")'),
'lCXv7XYCar':dict(action='edit',reason='§8b cloze the finding',text='The {{c1::double-opposing tab}} flap of Kroll and Hamilton (1989) needs no skin graft or areolar incision.'),
'uaEFO8euel':S('B6 landmark card tests authorship only; nipple sharing carded in oOLvmQnnjS'),
't8nt6IYCSi':S('B6 landmark card with no finding (Egan 2021)'),
'Tr1NHVGJp3':D('G1JlOnqMIo (S flap over a scar)'),
}
# --- length fixes after first build ---
def T(g,t,r="B1 trim"):
    E.setdefault(g,dict(action="edit",reason=r)).update(action="edit",text=t)
    if r not in E[g]["reason"]: E[g]["reason"]+="; "+r
T('LpD1yhcFpP','After CV flap reconstruction the nipple {{c1::settles over a few months}}, and the areola is tattooed {{c2::3 months}} or more later for ink uptake in scar.')
T('k0qrqobeIM','The {{c1::Hammond}} skate flap modification, for {{c2::autologous}} reconstruction, adds a periareolar {{c1::purse-string}} allowing primary donor closure.')
T('G1JlOnqMIo','The S flap is ideal when a {{c1::transverse scar}} crosses the planned nipple site, since it keeps dermal blood flow above and below the scar.')
T('xYY2awpYqf','The {{c1::dermal-fat flap}} of Hartrampf and Culbertson (1984) is the conceptual basis for the {{c2::skate and star}} flaps.','kept c2')
T('kh00iMKzxd','Han and Hong (1999) classified the {{c1::inverted nipple}} into {{c2::three}} grades.','kept c2')
T('Iq4AANLogl','Nipple donor tissue has also been taken from the {{c1::labia minora}}, {{c1::toe pulp}}, {{c1::ear}}, and {{c1::groin}}.')
T('bSfSVZCZxU','Serafin and Georgiade reconstructed nipple and areola together with a {{c1::groin skin graft}} and {{c2::plastic caps}} for traction.')
T('Yew6HGonuE','{{c2::Skin grafting}} for nipple-areolar reconstruction was first described by DiPirro for {{c1::burn}} reconstruction.','kept c2')
T('lCXv7XYCar','The {{c1::double-opposing tab}} flap of Kroll and Hamilton (1989) needs no {{c2::skin graft or areolar incision}}.','kept c2')
T('0VVgeYeYGO','Because the Bell flap is folded on itself, its maximal projection is {{c1::half the flap length}}, and length to width should not exceed {{c2::2:1}}.')
