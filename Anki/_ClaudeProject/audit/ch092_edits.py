# Remediation plan — Grabb ch092 Tendon Transfers: 92 earlier-AI notes (June import).
# No ch92 crops exist in collection.media; sign/claw/pulley-geometry cards are tagged Needs.Figure::Hand.
NF='!!PSU::Needs.Figure::Hand'
S=lambda r: dict(action='suspend',reason=r)
F=lambda r='D1 figure missing (no ch92 crop)': dict(action='edit',reason=r,tags_add=[NF])
E={
'sa8E/82SmF':dict(action='edit',reason='C1 Extra',extra='nerve injury: most common<br>principles: Mayer and Bunnell'),
'pTnHvTDZgG':dict(action='edit',reason='C1 Extra',extra='why proximal or delayed injuries get tendon or nerve transfer, not repair'),
'VVm6jzm07c':dict(action='edit',reason='A4 abbreviation parentheticals',text='EPL rupture after a distal radius fracture is typically treated with an {{c1::extensor indicis proprius}} transfer.'),
'pPdBM4gs7y':dict(action='edit',reason='C1 Extra',extra='Janis: distance in mm from injury to muscle plus 30 = days'),
'OJOutdx/D/':dict(action='edit',reason='B1; A4 parenthetical',text='The most critical sensory areas are the ulnar volar {{c1::thumb}} and radial volar {{c1::index}} for pinch, and the ulnar border with the {{c2::small finger}}.'),
'2UNOI8vbUS':dict(action='edit',reason='C1 Extra',extra='fixed or limited joints: capsulotomy and tenolysis first'),
'hozalMRc9i':dict(action='edit',reason='A4 semicolon',text='A tendon transfer will not glide through a {{c1::scarred}} bed, so significant scar is resurfaced with a flap before transfer.'),
's+rWtZnDOd':dict(action='edit',reason='B1; A4 semicolon',text='One donor muscle-tendon unit should ideally restore {{c1::one}} function, since conflicting recipients compromise motion and power.'),
'TetYKwKPp7':dict(action='edit',reason='A4 abbreviation parenthetical',text='Transfer of a donor muscle typically downgrades its strength by {{c1::one level}} on the MRC scale.'),
'tpboszz/zL':dict(action='edit',reason='A4 parenthetical around the cloze',text='A reinnervated muscle must regain full or near-full strength, {{c1::MRC 4 to 5}}, before serving as a transfer donor.'),
'A5PNEXaEXf':dict(action='edit',reason='B1',text='Forearm force and excursion rankings were first authored by {{c1::Brand}} and later reevaluated by {{c2::Lieber}} from cadaveric cross-sectional area and fiber length.'),
'P2k9f/ivMp':dict(action='edit',reason='A1 "(Grabb Table 92.1)"; A4 parenthetical in cloze; C1 Extra',text='By relative force potential, the strongest common forearm donor is the {{c1::flexor carpi ulnaris}} at 8.4.',extra='PT next at 6.9<br>Grabb and Janis scales differ, numbers not comparable'),
'8ERr83CGUQ':dict(action='edit',reason='slash; C2 book narration in Extra',text='By the 3-5-7 rule, wrist flexors and extensors have about {{c1::30 mm}} excursion, digit and thumb extensors {{c2::50 mm}}, and digit flexors {{c3::70 mm}}.',extra='Janis: 3.3 cm wrist, 5.0 cm MCP-level extensors, 7.0 cm fingertips<br>Boyes: 33, 50, 70 mm'),
'gqVfEz68Jq':dict(action='edit',reason='B1; A4 parentheticals',text='A wrist flexor alone cannot produce digit extension, but wrist {{c1::tenodesis}} adds {{c2::20 to 30 mm}} of excursion, enough for the transfer.'),
'rOIC3jP9nJ':dict(action='edit',reason='A4 semicolon',text='Optimal excursion needs a {{c1::straight line of pull}} from donor origin to recipient insertion, since any deviation costs power and excursion.'),
'WaHGs5+FCW':dict(action='edit',reason='C1 Extra',extra='wrist flexors donate to digit extension, wrist extensors to digit flexion (in-phase transfers retrain easily)'),
'8yzqSOS+qp':dict(action='edit',reason='A4 parenthetical',text='The top-priority functions to restore for grip and pinch are wrist {{c1::extension}}, digit {{c1::flexion}}, and digit {{c1::extension}}.'),
'Rx9SLrcr/x':F(),
'RIrW8R+2l6':dict(action='edit',reason='A4 semicolon',text='Tenorrhaphy is usually {{c1::end-to-end}}, whereas {{c2::end-to-side}} leaves the recipient attached to its muscle for function during nerve regeneration.'),
'hrV/zOFl7v':dict(action='edit',reason='E2 unit form',text='The optimal resting sarcomere length for greatest contractile force in human muscle is about {{c1::2.6 to 2.8 µm}}.'),
'84ySnKYHti':dict(action='edit',reason='B1',text='Passively tensioned transfer donors show sarcomere lengths {{c1::35%}} longer than native, correlating with a {{c2::72%}} reduction in contraction.'),
'65lEyuO4As':dict(action='edit',reason='C1 Extra',extra='ECRB: superficial radial nerve in 58%<br>PIN exits supinator about 8 cm distal to the elbow'),
'8d6VM/QEK1':dict(action='edit',reason='A4 abbreviation parenthetical',text='The posterior interosseous nerve innervates the EDC, ECU, EDM, APL, {{c1::EPB}}, {{c1::EPL}}, and {{c1::EIP}}.'),
'V05on/qJ7G':dict(action='edit',reason='B1; slash; C1 Extra',text='{{c1::Jones}} is credited with the radial nerve transfers: PT to ECRB and ECRL, FCU to EDC, and FCR to EPL and index EDC.',extra='Nicoladoni described tendon transfers in 1882'),
'KSGEyrEaAx':dict(action='edit',reason='A4 parenthetical in cloze; C1 Extra',text='The {{c1::Starr or Brand}} radial nerve transfer set uses PT to ECRB, FCR to EDC, and PL to EPL, keeping the {{c2::FCU}} intact.',extra='FCU intact preserves the dart thrower\'s motion and the stronger flexor'),
'8YvQHlpJl7':dict(action='edit',reason='C1 Extra',extra='FDS donors match recipient excursion, no tenodesis needed<br>FCU: too strong, too short an excursion'),
'aTwJ3nOBmA':dict(action='edit',reason='A1 "per Grabb"; E1',text='The palmaris longus is absent in {{c1::15 to 30%}} of patients, so it may not be available for thumb extension.'),
'pgXqtu4nM+':dict(action='edit',reason='C1 Extra',extra='Bertelli: wrist flexion limited in 75% after tendon transfer<br>Patterson: nerve transfer gave stronger grip; pinch, pain, PROs equivalent'),
'hCvwc/4d4V':dict(action='edit',reason='B1; A4 abbreviation parenthetical',text='The anterior interosseous nerve branches {{c1::5 to 8 cm}} from the lateral epicondyle to supply FDP to index and middle, {{c2::FPL}}, and pronator quadratus.'),
'm8h7/CZExJ':dict(action='edit',reason='A4 abbreviation parenthetical in cloze',text='The recurrent motor branch of the median nerve supplies the {{c1::abductor pollicis brevis}}, superficial head of FPB, and {{c1::opponens pollicis}}.'),
'rP2dxxCf49':dict(action='edit',reason='A4 eponym parentheticals to Extra',text='The four opponensplasty donors, all inserted into the {{c2::abductor pollicis brevis}}, are the PL, ring FDS, EIP, and {{c1::ADM}}.',extra='Camitz: PL<br>Royle-Thompson, Bunnell: FDS<br>Zancolli, Burkhalter: EIP<br>Huber: ADM'),
'Rq7FHhSF8K':dict(action='edit',reason='C1 Extra',extra='no true opposition vector, but good palmar abduction<br>PL lengthened with palmar aponeurosis, no graft (Bunnell 1924, Camitz 1929)'),
'QES7qG7w43':dict(action='edit',reason='C1 Extra',extra='tunneled around the ulnar wrist for the vector; index EDC must be present<br>Aguirre and Caplan (1956)'),
'CA2n9SxluV':dict(action='edit',reason='A4 parenthetical and semicolon; C1 Extra',text='The {{c1::Huber}} transfer moves the abductor digiti minimi to APB, adding thenar bulk, most often for pediatric {{c2::hypoplastic thumb}} reconstruction.',extra='kept on its neurovascular pedicle and turned over; ulnar innervated, good vector, limited reach'),
'imtdaSLVTF':dict(action='edit',reason='B1; slashes',text='In high median injury, index and middle flexion is restored by {{c1::FDP side-to-side tenodesis}} to the ulnar FDP, or {{c2::ECRL to FDP}} for stronger grip.'),
'xuV1cFmh4t':dict(action='edit',reason='A4 abbreviation parenthetical in cloze',text='The ulnar nerve deep motor branch innervates the interossei, lumbricals to the ring and small fingers, {{c1::adductor pollicis}}, and FPB in most people.'),
'9ZKxlSFsqJ':dict(action='edit',reason='A4 abbreviation parenthetical in cloze; D1 figure missing',text='A {{c1::Froment}} sign is greater thumb IP flexion during key pinch, as the FPL compensates for {{c2::adductor pollicis}} weakness.',tags_add=[NF]),
'gIVJXvqb5h':F(),'6A6FjrMc2N':F(),
'octIcYsMXt':dict(action='edit',reason='"e.g."; D1 figure missing',text='Key pinch in ulnar palsy is restored by reconstructing {{c1::adductor pollicis}} with ECRB or BR and a graft around the {{c2::third metacarpal}} as a pulley.',tags_add=[NF]),
'b1JKarVO9l':dict(action='edit',reason='B1; A4 parenthetical; C1 Extra',text='A {{c1::positive}} Bouvier test, full IP extension with MP hyperextension blocked, calls for a {{c2::static}} claw correction such as Zancolli capsulodesis.',extra='static procedures stretch over time and relapse'),
'm6fup9qAeg':dict(action='edit',reason='A4 parenthetical; "e.g."',text='A {{c1::negative}} Bouvier test, IP joints unable to extend with the MP blocked, calls for a {{c2::dynamic}} correction such as Stiles-Bunnell or Brand.'),
'esgdp0Cc6G':dict(action='edit',reason='A4 parenthetical',text='The modified {{c1::Stiles-Bunnell}} FDS transfer for dynamic claw correction risks a subsequent {{c2::swan neck}} deformity.'),
'zUgZYPFsE0':F(),
'WVQAfemAjo':dict(action='edit',reason='B1; A4 parenthetical',text='The {{c1::Merle d\'Aubigne}} radial set, FCU to EPL and EDC, PT to ECRB, PL to APL and EPB, had 95% satisfaction in a long-term series.'),
'pXUC2Zhjhe':S('B6 landmark card tests authorship only (review article, no finding)'),
'HX4x60iiNI':dict(action='edit',reason='dashes; C2 narration in Extra',text='Steindler\'s {{c1::tissue equilibrium}}, with induration resolved, wounds matured, joints supple, and scars soft, must precede tendon transfer.',extra=''),
'PIbxbDbgF+':dict(action='edit',reason='C1 Extra',extra='ulnar (Duchenne) paradox'),
'vG4rk9ysQ5':dict(action='edit',reason='C1 Extra',extra='variable thenar innervation: thumb abduction and opposition often retained after complete median injury'),
'nv+3fNcnM5':dict(action='edit',reason='C1 Extra',extra='Foucher: only 7% of severe carpal tunnel patients lacked opposition<br>Jensen: 14%'),
'usVmu0K8j6':dict(action='edit',reason='A4 parenthetical to Extra',text='The ideal opponensplasty motor has a tension fraction near {{c1::3.0}} and a fiber length at least as long as the APB.',extra='APB 1.1 plus opponens 1.9<br>more donor excursion, more margin for error in tensioning'),
'JcoQypsYjn':dict(action='edit',reason='A1 "Green\'s standard"; A4 parenthetical; C1 Extra',text='A standard radial palsy transfer set is PT to ECRB, {{c1::FCU}} to EDC of index to small, and PL to rerouted {{c2::EPL}}.',extra='Merle d\'Aubigne variant: FCU to EDC and EPL, PL to EPB and APL<br>Starr (1922) first spared the FCU'),
}
# --- length fixes after first build ---
def T(g,t,r="B1 trim"):
    E.setdefault(g,dict(action="edit",reason=r)).update(action="edit",text=t)
    if r not in E[g]["reason"]: E[g]["reason"]+="; "+r
T('sa8E/82SmF','The four indications for tendon transfer: nerve injury, {{c1::traumatic tendon or muscle injury}}, {{c1::disease-induced injury}}, and {{c1::spasticity}}.')
T('A5PNEXaEXf','Forearm force and excursion rankings were first authored by {{c1::Brand}} and later reevaluated by {{c2::Lieber}} using cadaveric muscle architecture.')
T('Rx9SLrcr/x','The traditional tenorrhaphy is the {{c1::Pulvertaft weave}}: one tendon woven through the other at least three times, each pass {{c2::90 degrees}} apart.')
T('6A6FjrMc2N','The ulnar claw of MP {{c1::hyperextension}} and IP {{c1::flexion}} follows loss of the lumbricals, which flex the MP and extend the IP joints.')
T('zUgZYPFsE0','For simple clawing, a dynamic transfer into the {{c1::proximal phalanx}} or A1/A2 pulley blocks MP hyperextension but gives no {{c2::IP extension}}.')
T('PIbxbDbgF+','Paradoxically, a {{c1::high}} ulnar nerve injury claws {{c2::less}} than a low injury, because the ring and small finger FDP is also paralyzed.')
T('vG4rk9ysQ5','The flexor pollicis brevis stays functional in {{c1::73%}} of complete median and {{c2::58%}} of complete ulnar injuries, reflecting dual innervation.')
T('/jIBp9tLSU','In a tendon transfer, the distal tendon of a {{c1::functioning}} muscle is disinserted and woven into that of a {{c2::nonfunctioning}} muscle.')
T('F07gmypq9T','Patients with {{c1::athetoid}} upper extremity movements are at high risk for tendon transfer failure, since uncontrolled movement can disrupt the transfer.')
T('HOLLvqNKAU','One donor may drive several recipients of similar function, as in {{c1::FCR to EDC}} for digit extension, but without {{c2::independent digit motion}}.')
T('JiJnnwW55W','When a straight line of pull is impossible, the donor is routed around a fixed point as a {{c1::pulley}}, as in {{c2::opponensplasty}} for median palsy.')
T('LlnZVVeOKL','In poliomyelitis, tendon transfers wait until no recovery of weakness is documented for at least {{c1::6 months}}, since muscles often regain function.')
T('gShyu8JxSP','The primary motor deficit in a {{c1::low}} median nerve injury is loss of thumb {{c2::opposition}}, like advanced carpal tunnel syndrome.')
T('hKkGbseErg','After tendon transfer, immobilization lasts {{c1::4 weeks}}, strengthening starts at {{c2::8 weeks}}, and normal activity returns at {{c3::12 weeks}}.')
T('hnftL/zwVq','Wrist {{c1::arthrodesis}} is avoided in patients needing tendon transfers for digit function, since it eliminates the tenodesis effect.')
T('jPLqD83E9m','A {{c1::high}} ulnar nerve injury also loses FDP to the ring and small fingers and FCU, but the median-innervated {{c2::FCR}} keeps wrist flexion.')
T('rdoyrkYZtR','Brachioradialis has {{c1::one third}} the cross-sectional area of pronator teres despite similar mass, favoring {{c2::excursion}} over force (Lieber).','§8b cloze the finding; B1 trim')
T('sMLCbLl5TI','Two median-ulnar interconnections: the {{c1::Martin-Gruber}} anastomosis in the forearm and the {{c2::Riche-Cannieu}} anastomosis in the palm.')
T('x2zfye4lf4','A donor muscle should match or slightly {{c1::exceed}} the recipient\'s strength without overpowering the antagonists.')

# --- strip '[FIGURE - manual crop]' placeholders (no ch92 crop exists) ---
PH=r'<br>\[FIGURE [—-] manual crop\]<br>Figure [^<]*<br><i>[^<]*</i>'
E.setdefault('qK8FjFbNUz',dict(action='edit',reason='')); E['qK8FjFbNUz'].update(action='edit'); E['qK8FjFbNUz']['reason']=(E['qK8FjFbNUz']['reason']+'; ' if E['qK8FjFbNUz']['reason'] else '')+'C2 crop placeholder removed (fig 92.1 not cropped); D1 figure missing'; E['qK8FjFbNUz'].setdefault('src_sub',[]).append((5,PH,'')); E['qK8FjFbNUz'].setdefault('tags_add',[]).append(NF)
E.setdefault('QES7qG7w43',dict(action='edit',reason='')); E['QES7qG7w43'].update(action='edit'); E['QES7qG7w43']['reason']=(E['QES7qG7w43']['reason']+'; ' if E['QES7qG7w43']['reason'] else '')+'C2 crop placeholder removed (fig 92.2 not cropped); D1 figure missing'; E['QES7qG7w43'].setdefault('src_sub',[]).append((5,PH,'')); E['QES7qG7w43'].setdefault('tags_add',[]).append(NF)
E.setdefault('CA2n9SxluV',dict(action='edit',reason='')); E['CA2n9SxluV'].update(action='edit'); E['CA2n9SxluV']['reason']=(E['CA2n9SxluV']['reason']+'; ' if E['CA2n9SxluV']['reason'] else '')+'C2 crop placeholder removed (fig 92.3 not cropped); D1 figure missing'; E['CA2n9SxluV'].setdefault('src_sub',[]).append((5,PH,'')); E['CA2n9SxluV'].setdefault('tags_add',[]).append(NF)
E.setdefault('9ZKxlSFsqJ',dict(action='edit',reason='')); E['9ZKxlSFsqJ'].update(action='edit'); E['9ZKxlSFsqJ']['reason']=(E['9ZKxlSFsqJ']['reason']+'; ' if E['9ZKxlSFsqJ']['reason'] else '')+'C2 crop placeholder removed (fig 92.4 not cropped); D1 figure missing'; E['9ZKxlSFsqJ'].setdefault('src_sub',[]).append((5,PH,'')); E['9ZKxlSFsqJ'].setdefault('tags_add',[]).append(NF)
E.setdefault('octIcYsMXt',dict(action='edit',reason='')); E['octIcYsMXt'].update(action='edit'); E['octIcYsMXt']['reason']=(E['octIcYsMXt']['reason']+'; ' if E['octIcYsMXt']['reason'] else '')+'C2 crop placeholder removed (fig 92.5 not cropped); D1 figure missing'; E['octIcYsMXt'].setdefault('src_sub',[]).append((5,PH,'')); E['octIcYsMXt'].setdefault('tags_add',[]).append(NF)
E.setdefault('m6fup9qAeg',dict(action='edit',reason='')); E['m6fup9qAeg'].update(action='edit'); E['m6fup9qAeg']['reason']=(E['m6fup9qAeg']['reason']+'; ' if E['m6fup9qAeg']['reason'] else '')+'C2 crop placeholder removed (fig 92.7 not cropped); D1 figure missing'; E['m6fup9qAeg'].setdefault('src_sub',[]).append((5,PH,'')); E['m6fup9qAeg'].setdefault('tags_add',[]).append(NF)
E.setdefault('zUgZYPFsE0',dict(action='edit',reason='')); E['zUgZYPFsE0'].update(action='edit'); E['zUgZYPFsE0']['reason']=(E['zUgZYPFsE0']['reason']+'; ' if E['zUgZYPFsE0']['reason'] else '')+'C2 crop placeholder removed (fig 92.9 not cropped); D1 figure missing'; E['zUgZYPFsE0'].setdefault('src_sub',[]).append((5,PH,'')); E['zUgZYPFsE0'].setdefault('tags_add',[]).append(NF)
E.setdefault('/aSdDQI3QA',dict(action='edit',reason='')); E['/aSdDQI3QA'].update(action='edit'); E['/aSdDQI3QA']['reason']=(E['/aSdDQI3QA']['reason']+'; ' if E['/aSdDQI3QA']['reason'] else '')+'C2 crop placeholder removed (fig 92.6 not cropped); D1 figure missing'; E['/aSdDQI3QA'].setdefault('src_sub',[]).append((5,PH,'')); E['/aSdDQI3QA'].setdefault('tags_add',[]).append(NF)
