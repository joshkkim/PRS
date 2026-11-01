# Remediation plan — Grabb ch078 Functional Anatomy of the Upper Extremity: 104 earlier-AI notes (June import).
# Figures 78.1-78.7 already sit on one note each; they are propagated to the other anatomy cards on the same structure.
G78='!!PSU::Resources::Grabbs.Smith::Part.VIII::(078)_Functional_Anatomy_Upper_Extremity'
def FIG(n,cap,w=450): return {'col':5,'caption':cap,'file':f'GrabbSmith9_ch78_fig78.{n}.png','width':w,'tag':G78}
F1=FIG(1,'Figure 78.1. Right forearm demonstrating flexor carpi radialis, palmaris longus tendon, flexor-pronator mass, mobile wad, and biceps tendon.')
F2=FIG(2,'Figure 78.2. Key external wrist anatomy showing carpal bony landmarks, Lister tubercle, Kaplan cardinal line, flexor carpi radialis, and the distal palmar crease.')
F3=FIG(3,'Figure 78.3. Radial wrist surface anatomy with the radial styloid, scaphoid and trapezium, the EPL and EPB/APL ridges, and the dorsal branch of the radial artery.')
F4=FIG(4,'Figure 78.4. The triangular fibrocartilage complex, an arrangement of seven soft-tissue structures of the ulnar wrist.',500)
F5=FIG(5,'Figure 78.5. PA radiograph of the hand showing Gilula lines; disruption of the smooth arcs indicates ligamentous injury.')
F6=FIG(6,'Figure 78.6. The extrinsic wrist, thumb, and finger extensors organized into six compartments, continuing over the digit as the extensor hood.',500)
F7=FIG(7,'Figure 78.7. The flexor digitorum superficialis splits near its insertion (Camper chiasm), permitting flexor digitorum profundus to pass superficially to the distal phalanx.',500)
S=lambda r: dict(action='suspend',reason=r)
P=lambda f,n: dict(action='edit',reason=f'D1 propagate fig 78.{n}',fig=[f])
E={
'wWaLA6iAFu':P(F1,1),'zBOArBONjw':P(F1,1),
'6hlwxlJBzm':dict(action='edit',reason='A4 abbreviation parentheticals in clozes; C1 Extra; fig 78.1',text='The three volar-forearm wrist flexors, radial to ulnar, are the {{c1::FCR}}, {{c1::palmaris longus}}, and {{c1::FCU}}.',extra='FCR: most prominent, radial<br>PL: central, continues into the palmar fascia<br>FCU: least obvious, ulnar border',fig=[F1]),
'4HwCfP6kHs':dict(action='edit',reason='A4 abbreviation parenthetical in cloze',text='The {{c1::flexor carpi ulnaris}} tendon is the surface landmark for an ulnar nerve block at the wrist.'),
'ObAcPHGcMD':dict(action='edit',reason='C3 discrepancy form; C2 book narration in Extra',extra='[GRABB: unilateral absence 15% (4-40%); JANIS: absent 10-15%, unilateral 15%, bilateral 8%]<br>expendable donor for tendon graft or transfer'),
'bC5DjEOCi4':P(F2,2),
'O2v6RgCRet':dict(action='edit',reason='B1; fig 78.2',text='The distal pole of the {{c1::scaphoid}} lies just distal to the distal wrist crease, the focal point for the scaphoid shift test and percutaneous fixation.',fig=[F2]),
'SuBQyh2WAX':P(F2,2),'yAmH7dSAPB':P(F2,2),
'FXeyiSuLKs':dict(action='edit',reason='C3 discrepancy form; C2 book narration in Extra',extra='[GRABB: within 15 mm of the superficial arch, 6 mm of the deep; JANIS: line approximates the superficial arch, deep arch 1 cm proximal]'),
'CbmTV6NAZr':P(F2,2),'KY6aIUwhOS':P(F2,2),'pBQINIdSBj':P(F2,2),'Baxkysyjpc':P(F2,2),
'3nUjqoX9nU':dict(action='edit',reason='A4 semicolon and parenthetical; fig 78.6',text='Radial to the Lister tubercle is the {{c1::second}} extensor compartment, with the EPL of the {{c2::third}} compartment immediately ulnar.',extra='second compartment: ECRL, ECRB',fig=[F6]),
'ESRCyNOaeq':dict(action='edit',reason='A4 abbreviation parentheticals in clozes',text='The first extensor compartment, at the radial styloid, contains the {{c1::abductor pollicis longus}} and {{c1::extensor pollicis brevis}}.'),
'UV5yqrATou':dict(action='edit',reason='A4 parenthetical to Extra; fig 78.3',text='The borders of the anatomical snuffbox are the first extensor compartment tendons and the {{c1::EPL}} tendon.',extra='first compartment: APL, EPB',fig=[F3]),
'nN8DamBWxC':P(F3,3),
'o8M7nZO3BA':dict(action='edit',reason='B1; fig 78.3',text='The dorsal branch of the radial artery lies in the distal snuffbox at the {{c1::scaphotrapeziotrapezoidal}} joint, a common anastomosis site.',fig=[F3]),
'DrRTvopBBb':P(F6,6),
'guVe0hcMAC':dict(action='edit',reason='A4 abbreviation parenthetical in cloze',text='The ulnar styloid is the origin of the superficial fibers of the {{c1::triangular fibrocartilage complex}}.'),
'M1fgcSBMAd':P(F4,4),
'yXqBBTrycq':dict(action='edit',reason='A4 abbreviation parenthetical; fig 78.4',text='At the DRUJ, the {{c1::sigmoid notch}} of the radius articulates with the ulnar head, and the joint is stabilized by the {{c2::TFCC}}.',fig=[F4]),
'PZGms98Y5O':dict(action='edit',reason='C2 figure narration in Extra',extra='three arcs: proximal and distal edges of the proximal row, proximal edge of the distal row'),
'jaK6bJGLVn':P(F5,5),
'BCoyViEOdh':dict(action='edit',reason='C1 Extra',extra='dorsal ligamentous attachments to the lunate, a critical stabilizer'),
'ExrhbA0NwZ':dict(action='edit',reason='B1; A4 abbreviation parenthetical',text='The finger IP joints move only in {{c1::flexion and extension}}, stabilized by the capsule, volar plate, ligaments, and extensor mechanism.'),
'l5mWTa69s2':P(F6,6),
'3lrHmwZA5b':dict(action='edit',reason='B1; fig 78.6',text='The EDC extends the index through small fingers from one muscle, while the {{c1::EIP}} and {{c1::EDM}} independently extend the index and small fingers.',fig=[F6]),
'Dy4ei0v8KM':dict(action='edit',reason='B1; A4 parenthetical',text='The extensor central slip inserts over the {{c1::middle phalanx}}, while the lateral bands continue as the terminal ligament over the {{c2::DIP}} joint.'),
'jisefOYQcS':dict(action='edit',reason='B1; A4 parenthetical; C1 Extra',text='The intrinsics insert into the lateral bands {{c1::dorsal::dorsal/volar}} to the PIP axis, acting as primary {{c2::IP extensors}} and {{c2::MP flexors}}.',extra='volar to the MCP axis, dorsal to the PIP axis'),
'ajDBVqzCCk':dict(action='edit',reason='A4 abbreviation parenthetical in cloze',text='The main extrinsic flexor of the thumb IP joint is the {{c1::flexor pollicis longus}}.'),
'2Gj1ujVeKE':P(F7,7),
'72XS5RAnR6':dict(action='edit',reason='A4 parenthetical around cloze; E1 en dash; C2 book narration in Extra',text='Annular pulleys {{c1::A1 to A5}} are numbered proximal to distal, with three compressible {{c2::cruciate}} pulleys intervening from A2 to A5.',extra='A2 and A4 most important against bowstringing<br>odd annular pulleys arise from volar plates, even from periosteum<br>thumb: A1, A2, and the oblique pulley (most important)'),
'UCmktuYhld':dict(action='edit',reason='C2 book narration in Extra',extra='DAB/PAD: Dorsal ABduct, Palmar ADduct'),
'YW5pwFFzoA':dict(action='edit',reason='A4 parenthetical',text='Thenar muscles are median-innervated except the transverse head of {{c1::adductor pollicis}} and the deep head of {{c1::flexor pollicis brevis}}, which are ulnar.'),
'KZdKAxmYN6':dict(action='edit',reason='A4 parenthetical; C1 Extra',text='A complete palmar arch is present in {{c1::80%}} of cases.',extra='one vessel occluded: usually no critical ischemia'),
'W7vWENJ6j5':dict(action='edit',reason='A4 semicolon',text='Most hand lymph drains to the {{c1::axillary}} nodes, but the ulnar-sided fingers drain to the {{c2::cubital}} nodes.'),
'RK95gHyohZ':dict(action='edit',reason='B1; A4 semicolon',text='In the forearm the median nerve lies between the {{c1::FDS}} above and the {{c1::FDP}} below, so after laceration the proximal stump adheres to the FDS.'),
'uIAFBChFAB':dict(action='edit',reason='B1; A4 semicolon',text='At the wrist the ulnar nerve gives a {{c1::dorsal sensory branch}}, then a {{c1::deep motor branch}} at the hook of hamate, and continues superficially.'),
'y0t2BIyDKi':dict(action='edit',reason='B1; A4 semicolon and parenthetical',text='Incisions cross flexion creases {{c1::obliquely::obliquely/perpendicularly}} or at the margins, using a {{c2::Brunner zigzag}} incision to avoid contracture.'),
'h2jLU2QKvx':S('B6 non-testable truism (confirm hemostasis before closure)'),
'08Ygf0zLFy':S('B6 non-testable (WALANT "has increased in popularity")'),
'MUJXBnV6jS':dict(action='edit',reason='E1 en dashes; C3 discrepancy form in Extra',text='Ulnar-innervated structures arise from roots {{c1::C7-T1}}, so C4-C5 pathology does not explain small finger numbness or weak finger abduction.',extra='[GRABB question: C7-T1; GRABB text: distal intrinsics from C8/T1]'),
'FlVIwUyLB1':dict(action='edit',reason='A4 abbreviation parenthetical in cloze',text='Weak thumb opposition can persist with complete median nerve palsy because the {{c1::deep head of the flexor pollicis brevis}} is {{c2::ulnar}}-innervated.'),
'TTyQs1WqqX':S('B6 landmark card tests authorship only; 15% PL absence carded in ObAcPHGcMD'),
'N3AQQ09RSS':S('B6 landmark card tests authorship only; Kaplan line distances carded in FXeyiSuLKs'),
'YD5isGSr6g':S('B6 landmark card tests authorship only; Mayfield stages carded in ch87 xVeSiN0Ay7'),
'HZKRGeGcfC':dict(action='edit',reason='B1; A4 parenthetical',text='On hand sensory exam, static two-point discrimination should approach {{c1::6 mm}} and moving two-point discrimination about {{c2::3 mm}}.'),
'bOQT2ex3Lp':dict(action='edit',reason='A4 parenthetical to Extra; A5 tilde',text='Denervated glabrous skin will {{c1::not wrinkle::wrinkle/not wrinkle}} after immersion in water.',extra='innervated skin wrinkles after about 5 minutes'),
'qH4w8BN7Vh':dict(action='edit',reason='A4 parenthetical',text='A positive {{c1::Froment sign}}, thumb IP flexion by the FPL when pinching paper, indicates weakness of the ulnar-innervated {{c2::adductor pollicis}}.'),
}
# --- length fixes after first build ---
def T(g,t,r="B1 trim"):
    E.setdefault(g,dict(action="edit",reason=r)).update(action="edit",text=t)
    if r not in E[g]["reason"]: E[g]["reason"]+="; "+r
T('Baxkysyjpc','The Lister tubercle borders the second and third extensor compartments and is the pulley for the {{c1::extensor pollicis longus}} tendon.')
T('l5mWTa69s2','Extensor compartments: 1) {{c1::APL and EPB}}, 2) {{c1::ECRL and ECRB}}, 3) {{c1::EPL}}, 4) {{c1::EDC and EIP}}, 5) {{c1::EDM}}, 6) {{c1::ECU}}.')
T('YW5pwFFzoA','Thenar muscles are median-innervated except the transverse head of {{c1::adductor pollicis}} and deep head of {{c1::flexor pollicis brevis}}, which are ulnar.')
T('J8V81ChR7E','DISI results from disruption of the {{c1::scapholunate ligament}}, {{c1::DIC lunate insertion}}, {{c1::volar STT ligament}}, and {{c1::long radiolunate}}.')
T('RfbDcLHs7d','The ulnar nerve innervates the FCU, the ring and small {{c1::FDPs}} and their lumbricals, and all intrinsics except the {{c2::thenar}} muscles.')
T('ZxXR1lnSqH','Volar wrist stabilizers: the {{c1::radioscaphocapitate}}, {{c1::long radiolunate}}, and {{c1::short radiolunate}} ligaments and the ligament of {{c1::Testut}}.')
T('kB6UOJvOam','Guyon canal is bounded by the pisiform ulnarly, hook of hamate radially, volar carpal ligament volarly, and {{c1::transverse carpal ligament}} dorsally.')
T('z55uhEvp3A','The forearm interosseous membrane has a {{c1::distal membranous}}, a {{c1::middle ligamentous}}, and a {{c1::proximal membranous}} portion.')
T('zCv8jyfCsV','VISI results from disruption of the {{c1::DRC lunate insertion}}, {{c1::volar STT ligament}}, and {{c1::ulnar arcuate ligaments}}, often with the {{c2::lunotriquetral}}.')
T('zCv8jyfCsV','VISI results from disruption of the {{c1::DRC lunate insertion}}, {{c1::volar STT ligament}}, and {{c1::ulnar arcuate ligaments}}, often the {{c2::lunotriquetral}} too.')

# --- strip '[FIGURE — manual crop]' placeholders and embed the real crop ---
PH=r'<br>\[FIGURE [—-] manual crop\]<br>Figure [^<]*<br><i>[^<]*</i>'
E.setdefault('6hlwxlJBzm',dict(action='edit',reason='')); E['6hlwxlJBzm'].update(action='edit'); E['6hlwxlJBzm']['reason']=(E['6hlwxlJBzm']['reason']+'; ' if E['6hlwxlJBzm']['reason'] else '')+'C2 crop placeholder replaced by fig 78.1'; E['6hlwxlJBzm'].setdefault('src_sub',[]).append((5,PH,'')); E['6hlwxlJBzm'].setdefault('fig',[]).append(F1)
E.setdefault('yAmH7dSAPB',dict(action='edit',reason='')); E['yAmH7dSAPB'].update(action='edit'); E['yAmH7dSAPB']['reason']=(E['yAmH7dSAPB']['reason']+'; ' if E['yAmH7dSAPB']['reason'] else '')+'C2 crop placeholder replaced by fig 78.2'; E['yAmH7dSAPB'].setdefault('src_sub',[]).append((5,PH,'')); E['yAmH7dSAPB'].setdefault('fig',[]).append(F2)
E.setdefault('CbmTV6NAZr',dict(action='edit',reason='')); E['CbmTV6NAZr'].update(action='edit'); E['CbmTV6NAZr']['reason']=(E['CbmTV6NAZr']['reason']+'; ' if E['CbmTV6NAZr']['reason'] else '')+'C2 crop placeholder replaced by fig 78.2'; E['CbmTV6NAZr'].setdefault('src_sub',[]).append((5,PH,'')); E['CbmTV6NAZr'].setdefault('fig',[]).append(F2)
E.setdefault('Baxkysyjpc',dict(action='edit',reason='')); E['Baxkysyjpc'].update(action='edit'); E['Baxkysyjpc']['reason']=(E['Baxkysyjpc']['reason']+'; ' if E['Baxkysyjpc']['reason'] else '')+'C2 crop placeholder replaced by fig 78.2'; E['Baxkysyjpc'].setdefault('src_sub',[]).append((5,PH,'')); E['Baxkysyjpc'].setdefault('fig',[]).append(F2)
E.setdefault('UV5yqrATou',dict(action='edit',reason='')); E['UV5yqrATou'].update(action='edit'); E['UV5yqrATou']['reason']=(E['UV5yqrATou']['reason']+'; ' if E['UV5yqrATou']['reason'] else '')+'C2 crop placeholder replaced by fig 78.3'; E['UV5yqrATou'].setdefault('src_sub',[]).append((5,PH,'')); E['UV5yqrATou'].setdefault('fig',[]).append(F3)
E.setdefault('o8M7nZO3BA',dict(action='edit',reason='')); E['o8M7nZO3BA'].update(action='edit'); E['o8M7nZO3BA']['reason']=(E['o8M7nZO3BA']['reason']+'; ' if E['o8M7nZO3BA']['reason'] else '')+'C2 crop placeholder replaced by fig 78.3'; E['o8M7nZO3BA'].setdefault('src_sub',[]).append((5,PH,'')); E['o8M7nZO3BA'].setdefault('fig',[]).append(F3)
E.setdefault('M1fgcSBMAd',dict(action='edit',reason='')); E['M1fgcSBMAd'].update(action='edit'); E['M1fgcSBMAd']['reason']=(E['M1fgcSBMAd']['reason']+'; ' if E['M1fgcSBMAd']['reason'] else '')+'C2 crop placeholder replaced by fig 78.4'; E['M1fgcSBMAd'].setdefault('src_sub',[]).append((5,PH,'')); E['M1fgcSBMAd'].setdefault('fig',[]).append(F4)
E.setdefault('jaK6bJGLVn',dict(action='edit',reason='')); E['jaK6bJGLVn'].update(action='edit'); E['jaK6bJGLVn']['reason']=(E['jaK6bJGLVn']['reason']+'; ' if E['jaK6bJGLVn']['reason'] else '')+'C2 crop placeholder replaced by fig 78.5'; E['jaK6bJGLVn'].setdefault('src_sub',[]).append((5,PH,'')); E['jaK6bJGLVn'].setdefault('fig',[]).append(F5)
E.setdefault('l5mWTa69s2',dict(action='edit',reason='')); E['l5mWTa69s2'].update(action='edit'); E['l5mWTa69s2']['reason']=(E['l5mWTa69s2']['reason']+'; ' if E['l5mWTa69s2']['reason'] else '')+'C2 crop placeholder replaced by fig 78.6'; E['l5mWTa69s2'].setdefault('src_sub',[]).append((5,PH,'')); E['l5mWTa69s2'].setdefault('fig',[]).append(F6)
E.setdefault('3lrHmwZA5b',dict(action='edit',reason='')); E['3lrHmwZA5b'].update(action='edit'); E['3lrHmwZA5b']['reason']=(E['3lrHmwZA5b']['reason']+'; ' if E['3lrHmwZA5b']['reason'] else '')+'C2 crop placeholder replaced by fig 78.6'; E['3lrHmwZA5b'].setdefault('src_sub',[]).append((5,PH,'')); E['3lrHmwZA5b'].setdefault('fig',[]).append(F6)
E.setdefault('Dy4ei0v8KM',dict(action='edit',reason='')); E['Dy4ei0v8KM'].update(action='edit'); E['Dy4ei0v8KM']['reason']=(E['Dy4ei0v8KM']['reason']+'; ' if E['Dy4ei0v8KM']['reason'] else '')+'C2 crop placeholder replaced by fig 78.6'; E['Dy4ei0v8KM'].setdefault('src_sub',[]).append((5,PH,'')); E['Dy4ei0v8KM'].setdefault('fig',[]).append(F6)
E.setdefault('2Gj1ujVeKE',dict(action='edit',reason='')); E['2Gj1ujVeKE'].update(action='edit'); E['2Gj1ujVeKE']['reason']=(E['2Gj1ujVeKE']['reason']+'; ' if E['2Gj1ujVeKE']['reason'] else '')+'C2 crop placeholder replaced by fig 78.7'; E['2Gj1ujVeKE'].setdefault('src_sub',[]).append((5,PH,'')); E['2Gj1ujVeKE'].setdefault('fig',[]).append(F7)
T('zCv8jyfCsV','VISI results from disruption of the {{c1::DRC lunate insertion}}, {{c1::volar STT ligament}}, and {{c1::ulnar arcuate ligaments}}, often the {{c2::lunotriquetral}}.')
T('zCv8jyfCsV','VISI follows disruption of the {{c1::DRC lunate insertion}}, {{c1::volar STT ligament}}, and {{c1::ulnar arcuate ligaments}}, often the {{c2::lunotriquetral}} too.')
T('zCv8jyfCsV','VISI follows disruption of the {{c1::DRC lunate insertion}}, {{c1::volar STT ligament}}, and {{c1::ulnar arcuate ligaments}}, often with the {{c2::LT ligament}}.')
T('zCv8jyfCsV','VISI follows disruption of the {{c1::DRC lunate insertion}}, {{c1::volar STT ligament}}, and {{c1::ulnar arcuate ligaments}}, often with the {{c2::LT}} ligament.')
T('zCv8jyfCsV','VISI: disruption of the {{c1::DRC lunate insertion}}, {{c1::volar STT ligament}}, and {{c1::ulnar arcuate ligaments}}, often with the {{c2::lunotriquetral}} ligament.')
T('zCv8jyfCsV','VISI: disruption of the {{c1::DRC lunate insertion}}, {{c1::volar STT ligament}}, and {{c1::ulnar arcuate ligaments}}, often plus the {{c2::lunotriquetral}}.')
