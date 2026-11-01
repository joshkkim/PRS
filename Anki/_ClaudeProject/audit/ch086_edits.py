# Remediation plan — Grabb ch086 Hand Fractures: 117 July-run notes (the 18 hand-written notes updated in that run are left alone).
# No figure crops exist for ch86 or Janis ch76 in collection.media, so D1 cards are tagged Needs.Figure::Hand.
NF='!!PSU::Needs.Figure::Hand'
S=lambda r: dict(action='suspend',reason=r)
F=lambda r='D1 figure missing (no ch86 crop)': dict(action='edit',reason=r,tags_add=[NF])
def EF(text,reason,**kw):
    d=dict(action='edit',reason=reason+'; D1 figure missing',text=text,tags_add=[NF]); d.update(kw); return d
E={
# ---- principles and epidemiology
'cAgQm0QBP2':dict(action='edit',reason='absorbs CTrz2MV22N; C1 Extra',extra='restore painless motion, limit posttraumatic arthritis<br>stabilization is the priority in long bones and large joints'),
'CTrz2MV22N':S('B7 duplicate goal card; merged into cAgQm0QBP2'),
'4dKdAmO7uV':S('B6 trivia: national ED-visit statistics'),
'bcUFGsIw22':S('B6 trivia: age-distribution statistic'),
'Eyl8/MR0NB':S('B6 trivia: pediatric ED-visit statistic'),
'X4TYV5vnhA':dict(action='edit',reason='A4 semicolon',text='The primary imaging modality for suspected hand fractures is {{c1::plain radiographs}}, and acute CT is {{c2::exceptionally rare}}.'),
'wvlUXJ2FDc':dict(action='edit',reason='A4 parenthetical to Extra',text='Diaphyseal angulation is reported as the direction of the {{c1::apex}} and the degree of the angle.',extra='apex dorsal or apex volar'),
'txrN/zXND3':F('D1 figure 86.1 not cropped'),
'KZAFfi0scn':dict(action='edit',reason='A4 semicolon',text='After initial splinting, hand fractures are re-evaluated at {{c1::1 week}}, and loss of reduction with functional deficit prompts operative fixation.'),
'K0nEHD+0T+':dict(action='edit',reason='B1',text='Plate and screw fixation allows earlier active motion but often causes {{c1::tendon adhesions}} and loss of motion requiring reoperation.'),
'Tdnh/Uxc2X':dict(action='edit',reason='B1',text='{{c1::Intramedullary}} screw fixation of hand fractures allows early motion while better preserving {{c2::soft tissue integrity}}.'),
'TY01Jo8+Zp':dict(action='edit',reason='B1',text='{{c1::External fixation}} avoids the fracture site and allows soft tissue reconstruction but rarely provides a definitive solution.'),
# ---- distal phalanx
'Oy/evR26yg':dict(action='edit',reason='B1',text='Bony mallet fractures involving over {{c1::30%}} of the articular surface are traditionally unstable and prone to {{c2::volar subluxation}} of the distal fragment.'),
'jUuo9YEN0H':F('D1 figure 86.4 not cropped'),
'gSKFk9AzJ9':dict(action='edit',reason='B1; A4 parenthetical to Extra',text='A {{c1::Seymour fracture}} is a pediatric distal phalanx injury that presents with a mallet-like deformity.',extra='Salter-Harris I to III, technically extra-articular'),
'5uC8C1IhUe':dict(action='edit',reason='B1',text='Seymour fractures are open injuries with {{c1::nail bed}} entrapment in the fracture, requiring washout to prevent {{c2::osteomyelitis}}.'),
'MrW0NnjFhk':dict(action='edit',reason='B1',text='In Seymour fractures, early {{c1::washout}} and prophylactic {{c1::antibiotics}} matter most for preventing complications, regardless of treatment location.'),
# ---- proximal and middle phalanx
'PUJfmZUMhI':dict(action='edit',reason='B1',text='Proximal phalanx shaft fractures angulate {{c1::apex volar}} because the {{c2::intrinsic muscles}} flex the proximal fragment.'),
'N0LmVKNi0o':dict(action='edit',reason='B1',text='Proximal phalanx malunion with apex volar angulation over {{c1::15 to 25°}} reduces total active motion and prevents a full composite fist.'),
'9TVQ8xsScp':dict(action='edit',reason='B1',text='Malrotation of the phalanges is {{c1::less::less/more}} tolerated than of the metacarpals, which the intermetacarpal ligaments stabilize.'),
'MH+uEfRLxu':dict(action='edit',reason='B1; A4 parentheticals',text='A middle phalanx fracture proximal to the FDS insertion angulates {{c1::apex dorsal}}: the FDS flexes the distal fragment and the central slip extends the proximal.'),
'ALUq4CLRlg':dict(action='edit',reason='B1',text='Operative fixation of a phalangeal shaft fracture is considered for shortening over {{c1::2 mm}}, angulation over {{c2::15°}}, or significant malrotation.'),
'uujDGThYS2':EF('Weiss and Hastings phalangeal head fractures: type {{c1::I}} stable nondisplaced, type {{c1::II}} unicondylar unstable, type {{c1::III}} bicondylar comminuted.','B1'),
'r/6uCHeUHG':dict(action='edit',reason='A1 author-first stem',text='{{c1::PIP fracture dislocations}} were uniformly associated with worse pain, motion, and radiographic arthritis at 11-year follow-up (O\'Rourke).'),
'BS+o18NW/e':dict(action='edit',reason='B1',text='PIP fracture dislocations are managed for joint {{c1::concentricity}} rather than articular {{c2::congruity}} of the middle phalangeal base.'),
'YgpGfLUAO/':F('D1 figure 86.6 not cropped'),
'pABsxHZCJ7':dict(action='edit',reason='B1',text='External fixation reduces articular fragments by {{c1::ligamentotaxis}}: joint distraction tightens the surrounding ligaments and soft tissue.'),
'q0tXGOuOR/':dict(action='edit',reason='B1',text='{{c1::Bicondylar}} phalangeal head fractures angulate apex volar from the extensor mechanism and are often high-energy with impaction.'),
# ---- metacarpal
'USVdPRIFty':dict(action='edit',reason='B1; A4 parenthetical',text='Ulnar-sided digits tolerate more metacarpal angulation because the small and ring finger {{c1::CMC joints}} are more mobile.'),
'ElAiPgtx1T':dict(action='edit',reason='A4 parenthetical to Extra',text='The only absolute indications for intervention on metacarpal neck fractures are {{c1::malrotation}} and {{c1::open fractures}} requiring debridement.',extra='malrotation = scissoring'),
'kFQN7C3oIj':dict(action='edit',reason='A4 parenthetical',text='True boxers more often sustain {{c1::sagittal band ruptures}} at the MCP joint, the boxer\'s knuckle, than a metacarpal neck fracture.'),
'ku/pHZl/w+':dict(action='edit',reason='A1 "Per Grabb"; B1 (discrepancy stays in Extra)',text='Each degree of malrotation at a metacarpal fracture causes {{c1::5°}} of fingertip rotation, and 10° of rotation gives {{c2::2 cm}} of fingertip overlap.'),
'iQ6ybxPJdJ':dict(action='edit',reason='B1',text='For lag screw fixation, the fracture length should be at least {{c1::twice}} the bone diameter, with the screw at least {{c2::two screw-head diameters}} from the margin.'),
'3BaBi+ID9r':dict(action='edit',reason='A4 semicolon',text='A {{c1::Bennett}} fracture is a simple intra-articular thumb metacarpal base fracture, and a {{c2::Rolando}} fracture the comminuted version.'),
'Xu6reeNReD':dict(action='edit',reason='A4 parenthetical inside the cloze; C1 Extra',text='The small volar-ulnar fragment of a Bennett fracture is held in place by the {{c1::volar beak}} ligament.',extra='anterior oblique ligament<br>no pin needed in the Bennett fragment'),
'gE7ornjteE':F('D1 figure 86.8 not cropped'),
'm2gSD6uE8p':dict(action='edit',reason='caps emphasis',text='Thumb {{c1::adduction}} is not part of Bennett reduction because it would displace the large fragment and open an intra-articular gap.'),
'W3itGB0CSy':F('D1 figure 86.9 not cropped'),
'dN2r0jBiEG':dict(action='edit',reason='A4 parenthetical to Extra',text='{{c1::Atrophic}} nonunion requires bone grafting, whereas {{c2::hypertrophic}} nonunion requires more rigid fixation.',extra='atrophic: no callus<br>hypertrophic: callus with persistent radiolucency from insufficient immobilization'),
'9G8UV8t8Un':dict(action='edit',reason='A4 parenthetical',text='The safe, intrinsic-plus position: wrist extended {{c1::20 to 30°}}, MCP joints flexed {{c1::70 to 90°}}, IP joints in {{c1::full extension}}.'),
}
# --- length fixes after first build ---
def T(g,t,r='B1 trim'):
    E.setdefault(g,dict(action='edit',reason=r)).update(action='edit',text=t)
    if r not in E[g]['reason']: E[g]['reason']+='; '+r
T('Oy/evR26yg','Bony mallet fractures involving over {{c1::30%}} of the articular surface are traditionally unstable and prone to {{c2::volar subluxation}}.')
T('MH+uEfRLxu','A middle phalanx fracture proximal to the FDS insertion angulates {{c1::apex dorsal}}: FDS flexes the distal fragment, the central slip extends the proximal.')
T('iQ6ybxPJdJ','For lag screw fixation, the fracture length should be at least {{c1::twice}} the bone diameter and the screw at least {{c2::two screw-head diameters}} from it.')
T('gE7ornjteE','Bennett fracture reduction: palmar and radial {{c1::abduction}} of the metacarpal shaft, thumb {{c1::pronation}}, and pressure on the metacarpal base.')
T('0MrfPN6VU0','A {{c1::reverse Bennett}} fracture is an unstable intra-articular small finger metacarpal base fracture, displaced by the FCU, ECU, and abductor digiti minimi.')
T('48G//5fNrh','Intra-articular fractures of the distal phalanx base lie within the spectrum of {{c1::mallet fingers}} or bony {{c2::FDP}} avulsions.')
T('CSkTswAqz6','Operative versus nonoperative hand fracture management turns on the {{c1::stability of reduction}} and the chance for {{c2::early active motion}}.')
T('Nefscd6Mjz','Symptomatic arthritis from articular malunion is {{c1::rare::common/rare}} in the hand, unlike the load-bearing joints of the extremities.')
T('aYgqFkZn0E','Thumb metacarpal base fractures are destabilized by the {{c1::volar beak ligament}}, {{c1::abductor pollicis longus}}, and adductor pollicis, giving adduction.')
T('neFLLz9esS','Metacarpal neck fractures angulate {{c1::apex dorsal}} because the {{c2::intrinsic muscles}} flex the metacarpal head.')
T('r3XnMhoG1o','Unlike plates or screws, Kirschner wires cannot produce {{c1::compression}} and usually need a period of postoperative {{c2::immobilization}}.')
T('wyrGC6mgmb','Metacarpal head fractures are fixed by pinning or {{c1::headless compression screws}} to keep intra-articular hardware from blocking motion.')
