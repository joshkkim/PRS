# Remediation plan — Grabb ch087 Wrist Fractures and Dislocations: 143 July-run notes.
# No figure crops exist for ch87 or Janis ch73/74 in collection.media, so every D1 card is tagged Needs.Figure::Hand.
NF='!!PSU::Needs.Figure::Hand'
LM='!!PSU::Landmark.Studies::Hand'
S=lambda r: dict(action='suspend',reason=r)
F=lambda r='D1 figure missing (no ch87 crop)': dict(action='edit',reason=r,tags_add=[NF])
def EF(text,reason,**kw):
    d=dict(action='edit',reason=reason+'; D1 figure missing',text=text,tags_add=[NF]); d.update(kw); return d
E={
# ---- carpal anatomy and ligaments
'x7hDDx+WCJ':F(),'3htJ8lVuch':F(),
'eOeStKjBQX':EF('The four volar radiocarpal extrinsic ligaments are the {{c1::radioscaphoid, radioscaphocapitate, and long and short radiolunate}}.','B4 count guessable from the list'),
'EARQE6yrWe':F(),'vpH5h151V1':F(),'sFr5rWqHYC':F(),
'Z0DAQyDk7S':EF('The intrinsic transverse intercarpal ligaments of the proximal row are the {{c1::scapholunate and lunotriquetral}} ligaments.','A4 parenthetical'),
'FIzQN9Ctaj':EF('The normal scapholunate angle is {{c1::30 to 60 degrees}}.','E1 range form'),
'oH8h1EQxSd':EF('In DISI, scapholunate disruption lets the lunate {{c1::extend::flex/extend}}, giving a scapholunate angle over {{c2::60 degrees}}.','B1; A4 parenthetical; hint gave the answer'),
'K4/EVWsTw4':EF('In VISI, lunotriquetral injury lets the lunate {{c1::flex::flex/extend}}, giving a scapholunate angle under {{c2::30 degrees}}.','B1; A4 parenthetical; hint gave the answer'),
'qWC89ZEYUs':dict(action='edit',reason='A4 semicolon',text='{{c1::DISI}} is the most common dissociative carpal instability pattern, and {{c2::VISI}} the second.'),
'fv36ES0SmZ':F(),'bUuKINq1mE':F(),
# ---- scaphoid
'0m/gp+t0HE':S('B6 trivia: population incidence per 100,000 person-years'),
'8hnyqtcYBM':F(),'3zWGRYXsxN':F(),
'MY0/2N5yLu':EF('Herbert type {{c1::A}} scaphoid fractures are stable acute fractures: A1 tubercle, A2 incomplete waist.','A4 parenthetical'),
'GAh4D+e6P0':EF('Herbert type {{c1::B}} scaphoid fractures are unstable acute fractures: distal oblique, complete waist, proximal pole, fracture-dislocation.','A4 parenthetical'),
'XI/BtdkNSO':EF('Herbert type {{c1::D}} scaphoid fractures are nonacute: fibrous union, pseudarthrosis, sclerotic pseudarthrosis, avascular necrosis.','A4 parenthetical'),
'1wIFKPq/Zs':EF('In the Russe classification, {{c1::horizontal oblique}} scaphoid fractures are most stable and {{c1::vertical oblique}} least stable.','A4 parentheticals'),
'moegBbmP7f':dict(action='edit',reason='E2 unit form',text='Traditionally, more than {{c1::1 mm}} of scaphoid displacement is considered significant and an indication for surgery.'),
'IeAXDCQpPm':dict(action='edit',reason='A4 parenthetical to Extra',text='The most commonly used definition of scaphoid nonunion is no union at {{c1::24 weeks}}.',extra='literature range 12 to 52 weeks'),
'KMJdtx1oW9':dict(action='edit',reason='B4 stem restated the answer; A4 parenthetical',text='Progressive wrist arthritis from an ununited scaphoid is termed {{c1::SNAC}}.',extra='scaphoid nonunion advanced collapse<br>96% at 5 years'),
'bwOGQeIOEl':F(),'RdDye6rkSR':F(),
# ---- other carpal bones
'LFVn6s/CEr':F(),
'qQhUeAUQVd':dict(action='edit',reason='A4 parenthetical around the cloze; E1',text='Triquetral body fractures displaced more than {{c1::1 to 2 mm}} may require surgical fixation.'),
'7m0vz5sZGV':dict(action='edit',reason='E2 unit form',text='Trapezium fracture with {{c1::2 mm}} of displacement or any CMC joint subluxation may indicate surgical fixation.'),
'a61z9+k/uw':dict(action='edit',reason='C1 Extra',extra='exclude carpal tunnel syndrome'),
'H2cgvMRBzp':dict(action='edit',reason='A4 parenthetical to Extra',text='Lunate fractures carry an increased risk of progression to {{c1::Kienbock disease}}.',extra='avascular necrosis of the lunate'),
'dh1gCjQoAF':dict(action='edit',reason='A4 abbreviation parenthetical',text='The {{c1::hook of hamate pull test}} applies force to the small and ring finger flexors with the wrist supinated and ulnarly deviated.'),
'pnhxMtaA1C':dict(action='edit',reason='A4 parenthetical around the cloze',text='Nondisplaced hamate fractures have a nonunion rate over {{c1::50%}}, so early surgical treatment yields the best results.'),
# ---- dislocations
'q2qx70BDhE':EF('Dumontier type {{c1::I}} radiocarpal dislocation has no or minor radial styloid avulsion, type {{c1::II}} a styloid fracture over {{c2::one-third}} of the styloid.','B1; A4 parentheticals'),
'eFUrvxvwtF':F(),'xVeSiN0Ay7':F(),'ni+T4CE7Xo':F(),'9cpjh74cxR':F(),
'pg84PAyMZn':dict(action='edit',reason='A4 parenthetical',text='{{c1::Dorsal}} perilunate dislocations, with the lunate palmar to the capitate, comprise {{c2::97%}} of cases.'),
'G5J923QWkn':dict(action='edit',reason='A4 parenthetical restating the answer',text='Translunate perilunate dislocation is {{c1::extremely rare}}.'),
'NJ+T35BU7e':EF('Closed reduction of the dislocated lunate uses the {{c1::Tavernier}} maneuver: axial traction on the extended wrist, then flexion with pressure on the lunate.','B1'),
'imW9YBsQ24':dict(action='edit',reason='A4 parenthetical to Extra',text='Axial fracture dislocations are related to high-energy {{c1::crush or blast}} injuries.',extra='industrial or agricultural machinery'),
'ouJrF//Ces':F(),'dIXr0mgove':F(),
'KTWSLR/Jw+':F(),'PyTfrMywnv':F(),
'B6sS4Mkky/':dict(action='edit',reason='A4 parenthetical inside the cloze',text='The {{c1::Watson}} scaphoid shift test produces a clunk as the scaphoid subluxates over the dorsal radius during ulnar-to-radial deviation.'),
'MD1XeYuVeb':dict(action='edit',reason='A4 semicolon',text='The {{c1::Geissler}} arthroscopic grading stages scapholunate injury, with a positive {{c2::drive-through}} sign at grade IV.'),
# ---- landmark cards (§8b: finding clozed, author named; authorship-only cards suspended)
'nJT0CBuhAz':S('B6 landmark card tests authorship only; Mayfield stages live in xVeSiN0Ay7'),
'XUTHE/c0jp':S('B6 landmark card tests authorship only; Herbert and Fisher named in sfJFjU0j8r'),
'5eDiRzApFe':dict(action='edit',reason='§8b cloze the finding, not the trial name',text='The SWIFFT trial (Dias, 2020) found {{c1::cast immobilization}} effective for scaphoid waist fractures displaced {{c2::2 mm or less}}, reserving surgery for nonunions.'),
'GAOlpRNW38':S('B6 landmark card tests authorship only; Dumontier named in q2qx70BDhE'),
'wfPozfKPhZ':S('B6 landmark card tests authorship only; retrograde supply carded in 3zWGRYXsxN'),
'W6HGhUXt5n':S('B6 landmark card tests authorship only; 25% missed rate carded in fa9VXq7gKh'),
}
# --- length fixes after first build ---
def T(g,t,r='B1 trim'):
    E.setdefault(g,dict(action='edit',reason=r)).update(action='edit',text=t)
    if r not in E[g]['reason']: E[g]['reason']+='; '+r
T('q2qx70BDhE','Dumontier type {{c1::I}} radiocarpal dislocation has no or minor radial styloid avulsion, type {{c1::II}} a styloid fracture over {{c2::one-third}} of it.')
T('xVeSiN0Ay7','Mayfield stages: I {{c1::scapholunate dissociation}}, II {{c1::capitolunate dislocation}}, III {{c1::lunotriquetral dissociation}}, IV {{c1::lunate dislocation}}.')
T('5eDiRzApFe','The SWIFFT trial (Dias, 2020) found {{c1::cast immobilization}} effective for scaphoid waist fractures displaced {{c2::2 mm or less}}, with surgery for nonunions.')
T('xVeSiN0Ay7','Mayfield stages: I {{c1::scapholunate dissociation}}, II {{c1::capitolunate dislocation}}, III {{c1::lunotriquetral dissociation}}, IV {{c1::lunate dislocation}}')
T('5eDiRzApFe','The SWIFFT trial (Dias, 2020) found {{c1::cast immobilization}} effective for scaphoid waist fractures displaced {{c2::2 mm or less}}, surgery for nonunions.')
T('xVeSiN0Ay7','Mayfield stages: I {{c1::scapholunate dissociation}}, II {{c1::capitolunate}}, III {{c1::lunotriquetral dissociation}}, IV {{c1::lunate dislocation}}.')
