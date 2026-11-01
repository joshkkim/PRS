# =====================================================================================================
# CH 78 UPDATE RUN 2, PASS 3 (2026-10-23): Primus Manus ch 1 to 9 read in full (work/pr1c.txt to pr9c.txt), its 119 indexed
# figures cropped from the page and checked on contact sheets, and the unclaimed Netter plates of the arm, elbow, forearm and
# hand (421 to 428, 431 to 438, 440, 449, 450, 457, 458, 461, 463, 464, 468; the other plates of the region belong to ch 11, 80,
# 86, 87, 88 and 92). Exec'd at the end of ch078.py after ch078_r2p2.py.
# =====================================================================================================
SOURCES += ["2026-10-23 update run 2, pass 3: Primus Manus ch 1 to 9 read in full with all 119 figures; Netter plates 421-428, 431-438, 440, 449, 450, 457, 458, 461, 463, 464, 468"]
PM = {i: f" [Primus Manus Ch. {i}]" for i in range(1, 10)}
_PC = _json.load(open(f"{P}/ch078_pcap.json"))
for _f, (_num, _c) in _PC.items():
    _ch = int(_f.split(".")[0])
    _k("P" + _f.replace(".", "_"), "a", f"Primus Manus Figure {_num}. {_c}", f"Primus_ch{_ch:03d}_fig{_f}.png", 450)
_NP = {421: "Muscles of arm: anterior views", 422: "Muscles of arm: posterior views", 423: "Brachial artery in situ", 424: "Arteries of arm and proximal forearm",
       425: "Arm: serial cross sections", 426: "Bones of elbow", 427: "Elbow: radiographs", 428: "Ligaments of elbow",
       431: "Individual muscles of forearm: extensors of wrist and digits", 432: "Individual muscles of forearm: flexors of wrist",
       433: "Individual muscles of forearm: flexors of digits", 434: "Muscles of forearm (superficial layer): posterior view",
       435: "Muscles of forearm (deeper layer): posterior view", 436: "Muscles of forearm (superficial layer): anterior view",
       437: "Muscles of forearm (intermediate layer): anterior view", 438: "Muscles of forearm (deep layer): anterior view",
       440: "Attachments of muscles of forearm: posterior view", 449: "Wrist and hand: superficial palmar dissections",
       450: "Wrist and hand: deeper palmar dissections", 457: "Wrist and hand: superficial dissection", 458: "Wrist and hand: superficial dorsal dissection",
       461: "Fingers", 463: "Arteries and nerves of upper limb: anterior view", 464: "Nerves of upper limb",
       468: "Radial nerve in arm and nerves of posterior shoulder: posterior view"}
for _n, _t in _NP.items(): _k(f"NP{_n}", "n", f"Netter Plate {_n}. {_t}.", f"Netter_plate{_n}.png", 500)

# ---------------------------------------------------------------- Primus passages
P_CMC = "Clinical Correlate: During tip and key pinch, approximately 13–14×, the applied force at the thumb tip is measured at the thumb CMC joint." + PM[1]
P_UCL = ("Ulnar collateral ligament (UCL) includes proper and accessory portions. Stability of the UCL should be tested with the MCP joint in full extension and in 30° flexion. UCL tensile strength approximately 36 kg." + PM[1] +
         "<br>Clinical Correlate: A Stener lesion occurs when UCL is torn from its insertion on base of proximal phalanx and is trapped proximal to adductor pollicis aponeurosis. The adductor aponeurosis prevents the ligament from returning to its native position and thus prevents healing." + PM[1])
P_PIP = ("Proximal Interphalangeal (PIP) Joint: A hinge joint. Collateral ligaments are taut throughout range of motion; therefore, there is no CAM effect as observed in the MCP joint. Accessory collateral ligament: inserts into volar plate and provides greater joint stability in extension. "
         "The volar plate is a thick, fibrocartilagenous floor that originates deep to the A2 pulley and inserts into the “rough area” at the base of P2; it supports the insertion of the accessory collateral ligament and prevents PIP joint hyperextension." + PM[1])
P_NAIL = ("Sterile matrix—Soft tissue deep and adherent to the nail, distal to lunula. Contributes to the thickening of the nail. Germinal matrix—Soft tissue deep to the nail and proximal to the sterile matrix (includes lunula). Responsible for majority of nail development." + PM[1] +
          "<br>Extensor tendon insertion (terminal tendon)—Average distance to proximal germinal matrix approximately 1.2 to 1.4 mm." + PM[1])
P_NAIL2 = "Hyponychium—Skin immediately distal and palmar to the nail, at the junction of the sterile matrix and fingertip skin. Sensate and protective against infection. Eponychium—Dorsal nail fold, proximal to nail plate. Adds shine to nail." + PM[1]
P_SB = ("Sagittal Bands: Originate on both sides of the MCP joint, from the lateral margins of the volar plate and volar periosteum of the base of the proximal phalanx. Functions: Contribute indirectly to MCP joint extension through sling-like mechanism. There is usually no direct bony insertion of the extrinsic extensors at the dorsal base of the proximal phalanx. Prevent extensor tendon bowstringing." + PM[1] +
        "<br>Clinical Correlate: Injury to the sagittal band may result in subluxation of the extrinsic extensor tendons." + PM[1])
P_TL = ("Triangular Ligament: Connects the conjoined lateral bands over the dorsal aspect of the middle phalanx to prevent volar subluxation of conjoined lateral bands with flexion." + PM[1] +
        "<br>Clinical Correlate: Injury to the triangular ligament allows the conjoined lateral bands to subluxate volarly and may contribute to the formation of a flexion contracture of the PIP joint and/or a boutonnière deformity." + PM[1])
P_ORL = ("Oblique Retinacular Ligament (ORL)—of Landsmeer: Serves to link composite flexion and extension of PIP and DIP joints. With PIP in extension, ORL tightens and thus extends DIP joint. The ORL lies volar to the PIP joint and dorsal to the DIP joint." + PM[1] +
         "<br>Clinical Correlate: ORL reconstruction can help reestablish the link between the PIP and DIP joints. Clinically, this surgery may be helpful for the treatment of a chronic mallet finger combined with secondary hyperextension of the PIP joint." + PM[1])
P_DTIML = ("The deep transverse intermetacarpal ligament connects the volar plates of the metacarpophalangeal joints of the index—long, ring, small—fingers. Structures palmar to the ligament include the flexor tendons, lumbrical muscles, and neurovascular bundles; however, the interossei pass dorsal to the ligament." + PM[1])
P_LUMB = ("Lumbrical Muscles: Origin: FDP tendon in palm. Tendons pass volar to the deep intermetacarpal ligament with neurovascular bundles and radial to MCP joint. The lumbricals are unique in that they can relax their antagonist muscle (FDP)." + PM[1] +
          "<br>Clinical Correlate: A lumbrical-plus finger involves the paradoxical extension of the interphalangeal joints as a patient attempts to actively flex the finger. This occurs when the FDP motor unit is activated, but fails to act on the DIP joint due to a loss of relative FDP tendon excursion distal to the lumbrical origin secondary to FDP injury (i.e., laceration, avulsion, and peritendinous adhesions)." + PM[1])
P_IO = ("Dorsal Interossei: Each dorsal IO has two muscle bellies: Superficial: passes under sagittal hood to become medial tendon; insertion: lateral tubercle of proximal phalanx; action: abductor of digit. Deep: passes over sagittal hood to become lateral tendon; insertion: transverse fibers of extensor apparatus; action: flexor of MCP joint." + PM[1] +
        "<br>Volar Interossei: Unipennate; arises on metacarpal of same digit into which it inserts. Insertion: extensor apparatus on adductor side of digit. No insertion into proximal phalanx." + PM[1])
P_QUAD = ("Clinical Correlate: The “quadrigia effect” reflects a lack of independent active motion of the FDP tendons due to their common muscular origin (index FDP independence may vary). If the tension of one FDP muscle-tendon unit is altered (i.e., overadvancement during repair and relative tendon shortening or an overlengthening of a tendon graft), the functioning of the other FDP tendons is affected. "
          "Therefore, if the FDP is relatively shortened during advancement/repair, the affected digit will have the potential to flex fully, while the other digits will lack full flexion due to their relative “lengthening” compared to the repaired tendon." + PM[1])
P_DUP = ("Clinical Correlate: Dupuytren’s disease affects the longitudinal fibers of the palmar aponeurosis and may lead to contractures of the MCP and PIP joints. Transverse and vertical fascia (i.e., superficial and deep transverse intermetacarpal ligaments and septa of Legeau and Juvara) are typically spared in Dupuytren disease." + PM[1])
P_NAT = "Natatory ligament: Transverse fibers at the palmodigital crease; restrict digital abduction." + PM[1]
P_SEPT = ("Vertical septa of Legeau and Juvara: Vertical septa (8) on each side of flexor tendons to create seven longitudinal compartments; four containing flexor tendons and three containing neurovascular bundles and lumbricals." + PM[1])
P_THP = ("Flexor Sheath/Pulleys—Thumb: The A1, oblique, and A2 pulleys comprise the pulley system of the thumb. The A1 pulley is at the level of the MCP joint. Oblique pulley fibers are orientated in a distal and radial direction at the level of the proximal phalanx. The A2 pulley originates from the interphalangeal joint volar plate. The A1 and oblique pulleys are most important, biomechanically." + PM[1] +
         "<br>Clinical Correlate: The radial digital nerve is at particular risk during A1 pulley release due to its oblique course, its proximity to the A1 pulley, and its direct subcutaneous position." + PM[1])
P_1DI = "Clinical Correlate: Testing of the first dorsal interosseous muscle is done with the index MCP joint in 30° to 40° flexion to negate potential influence of the extrinsic extensors." + PM[1]
P_THA = ("Unlike the fingers, the thumb has both an independent dorsal and palmar arterial supply, consistently perfused by four vessels: palmar ulnar, palmar radial, dorsal ulnar, and dorsal radial. Dorsal thumb perfusion most often arises from the deep branch of the radial artery, prior to its penetration through the muscular bellies of the first dorsal interosseous. "
         "Palmar perfusion of the thumb classically arises from the princeps pollicis artery, the first of four palmar metacarpal arteries, and typically a branch of the deep palmar arch." + PM[6])
P_DOM = "In general, proper digital arterial dominance has been observed: Thumb + index (± long): ulnar > radial. Ring and small: radial > ulnar." + PM[6]
P_SPA = ("Superficial palmar arch: Complete arch (84%). Type A: 36% (most common); anastomosis between the ulnar artery and palmar branch of the radial artery (branch from radial artery that passes through or superficial to the abductor pollicis brevis [APB] muscle). Type B: (31%) involves ulnar artery only with formation of common digital arteries to the thumb and index web. Incomplete arch (16%)." + PM[6])
P_PMA = ("Palmar metacarpal arteries join the palmar digital arteries at the level of the MCP joints, proximal to the bifurcation of the proper digital arteries." + PM[6] +
         "<br>Clinical Correlate: A superficial laceration in the palm may transect common palmar digital arteries without compromising the vascularity of the digits due to sufficient vascular supply from the palmar metacarpal arteries." + PM[6])
P_CARP = ("Vascular supply of the carpus: Supplied by branches from the dorsal and palmar carpal arches. Dorsal carpal arches: radiocarpal, intercarpal, and basal metacarpal transverse arches. Palmar carpal arches: palmar radiocarpal, intercarpal, and deep palmar arches. Dorsal arterial network varies; primarily from dorsal carpal branch of the radial artery, arising over the dorsal trapezium." + PM[6])
P_KVBG = ("Fourth and fifth extracompartmental arteries (on extensor surface). Clinical Correlate: Vascularized bone grafting to the lunate for treatment of Kienbock disease may utilize the fourth and fifth extensor compartmental artery." + PM[6] +
          "<br>Clinical Correlate: The 1,2 intracompartmental supraretinacular artery is used for vascularized bone grafts for the treatment of scaphoid nonunions." + PM[6])
P_SCA = ("Scaphoid: Primary vascular supply from branch of radial artery at dorsal ridge supplies approximately 70% of the scaphoid. A group of smaller vessels enters the palmar tubercle and supplies the distal 30%." + PM[2] +
         "<br>Scaphoid: Primary blood supply (>70%) is from a branch of the radial artery in the radial snuffbox that supplies the dorsal ridge of the scaphoid. Intraosseous vessels supply the proximal scaphoid pole via retrograde flow." + PM[6])
P_LUN = "Lunate: Dorsal + palmar vascular supply in 80%; palmar only in 20%." + PM[2] + "<br>Lunate: Nutrient arteries: 80% from palmar + dorsal vessels; 20% from palmar vessels only." + PM[6]
P_KIN = ("Carpal kinematics: Proximal carpal row has no muscular or tendinous attachments and is an intercalary segment. Ulnar deviation: (approximately 30°) proximal row extends relative to the forearm/distal row (scaphoid extension, lunate extension, and “hamate-low” position). "
         "Radial deviation: (approximately 20°) proximal row flexes relative to the forearm/distal row (scaphoid flexion, lunate flexion, and “hamate-high” position)." + PM[2])
P_FLX = "Wrist flexion: (approximately 80°) 60% midcarpal/40% radiocarpal motion. Wrist extension: (approximately 70°) 33% midcarpal 66% radiocarpal motion." + PM[2]
P_UC = ("Ulnocapitate (UC): Origin: volar margin ulnar head. Insertion: capitate. Note that the UC ligament is the only ulnocarpal ligament to attach to the ulnar head; the UT and UL ligaments attach at the volar radioulnar ligament, a component of the TFCC." + PM[2])
P_SLL = ("Scapholunate interosseous ligament (SL): C-shaped, in sagittal plane. Dorsal 1/3 thickest, most important stabilizer. Lunotriquetral interosseous ligament (LT): Volar: thickest." + PM[2])
P_COAL = "Most common carpal coalition: (1) lunotriquetral and (2) capitohamate." + PM[2]
P_SUB = ("The dorsal and volar radioulnar ligaments are primary stabilizers of the DRUJ. The proximal components, or limbi, of the dorsal and volar radioulnar ligaments conjoin to insert into the fovea and are referred to as the ligamentum subcruentum. The distal components, or limbi, of the dorsal and volar radioulnar ligaments insert directly into the base of the ulnar styloid." + PM[2])
P_TFCR = ("The vascular supply is limited to the peripheral 10% to 40% of the volar, ulnar, and dorsal TFCC only." + PM[2] +
          "<br>Clinical Correlate: Typically, TFCC repairs are performed for peripheral ulnar or dorsal–ulnar tears with a high expectation for healing. Radial-sided tears may be repaired. Central TFCC tears are not repaired, but often are debrided to create a “stable” tear." + PM[2])
P_P34 = ("3–4 Portal: Approximately 8 to 10 mm distal to Lister’s tubercle, between the third (EPL) and fourth (EDC–EIP) compartments. The portal is directed slightly volar and proximal in order to account for the volar tilt of the normal distal radius and contour of the carpus." + PM[2])
P_P6 = ("6R Portal: Located on the radial side of the sixth extensor compartment, between the ECU and the EDQ tendons. The DSBUN is in close proximity, particularly the transverse branch of the DSBUN (0 to 6 mm from portal). 6U Portal: Located on the ulnar side of the sixth extensor compartment, ulnar to the ECU tendon. The DSBUN is the structure at risk (1 to 4 mm from portal)." + PM[2] +
        "<br>1–2 Portal: Deep branch of the radial artery (1 to 5 mm from portal) and SBRN branches (1 to 6 mm) at greatest risk." + PM[2])
P_LIN = ("A tendinous interconnection (Linburg–Comstock) between the index FDP and FPL may be present in the forearm (25% to 30% unilateral; 5% to 15% bilateral), resulting in an interdependence of tendon excursion between the two tendons." + PM[3])
P_DQ = ("First extensor compartment (APL + EPB): APL is palmar and radial to EPB. APL may have one or multiple slips; most common: two slips (approximately 70%). Typically, EPB has one slip; may be within own subcompartment (approximately 30%). First dorsal extensor tendons cross those of the second compartment approximately 7 cm proximal to the wrist crease." + PM[3] +
        "<br>Clinical Correlate: de Quervain’s stenosing tenovaginitis/tenosynovitis involves the tendons of the first dorsal compartment. A separate compartment, or subcompartment, containing the EPB tendon may be found during surgical treatment." + PM[3])
P_INT = ("Clinical Correlate: Pain at the site of the first extensor compartment as it passes dorsal to the second extensor compartment is referred to as “intersection syndrome.” Patients may have locally associated swelling and crepitance." + PM[3] +
         "<br>First dorsal extensor tendons cross those of the second compartment approximately 7 cm proximal to the wrist crease." + PM[3])
P_EDM = "Most commonly, there are two EDM tendons and no EDC to the small finger (approximately 55%). The next most common variant is one EDM + one EDC to the small finger." + PM[3]
P_EDBM = ("Clinically Relevant Anatomical Variation: The extensor digitorum brevis manus (EDBM) may present as a dorsal wrist mass, and should be considered in the differential diagnosis of a dorsal wrist mass. The EDBM (incidence 1% to 3%) originates from the dorsal wrist capsule within the fourth dorsal extensor compartment and has a variable insertion, including to the extensor hood of the index or long fingers." + PM[3])
P_ECU = "Sixth extensor compartment (ECU): Stabilized by the extensor retinaculum and a subcompartment, the linea jugata. Failure may lead to ECU subluxation." + PM[3]
P_ACF = ("Antecubital fossa borders: Roof: lacertus fibrosus. Floor: brachialis muscle; supinator muscle laterally. Ulnar border: pronator teres muscle. Radial border: brachioradialis muscle. Proximal border: interepicondylar line of the distal humerus." + PM[3])
P_MAB = ("Medial antebrachial cutaneous nerve (MABCN): Anterior branch passes 2 to 3 cm lateral to medial epicondyle. Posterior branch crosses ulnar nerve anywhere from 6 cm proximal to 4 cm distal to medial epicondyle." + PM[3] +
         "<br>Clinical Correlate: Injury to the MABCN during surgical dissection, such as for operative treatment of cubital tunnel syndrome, may place the patient at risk for developing chronic regional pain syndrome (CRPS 2)." + PM[3])
P_RNS = ("The radial nerve pierces the lateral intermuscular septum with the radial collateral artery to enter the anterior compartment approximately 10 cm proximal to the lateral epicondyle." + PM[5] +
         "<br>Radial nerve: Becomes anterior in the arm approximately 10 cm proximal to the lateral epicondyle. Runs directly over the radiocapitellar joint. Divides into the SBRN and PIN." + PM[3])
P_PQ = "Pronator Quadratus: A distinct muscular compartment within the volar forearm. Clinical Correlate: The pronator quadratus muscle may be an independent compartment within the volar forearm, at risk for elevated tissue pressures and compartment syndrome." + PM[3]
P_PT = ("Pronator Teres: Deep (ulnar) head of pronator teres may be absent in approximately 6%. Deep head of the pronator teres separates the ulnar artery (deep to the deep muscular head) from the median nerve (superficial to deep head)." + PM[3])
P_FCR = ("Flexor Carpi Radialis: Musculotendinous junction begins 12 to 17 cm proximal to volar wrist crease. The tendon enters a fibro-osseous tunnel at the proximal aspect of the trapezium and courses dorsally to insert into (1) trapezial tuberosity (small tendinous slip); (2) index metacarpal base (80% of substance); and (3) long metacarpal base (20% of substance)." + PM[3])
P_MCL = ("Anterior bundle (anterior medial collateral ligament): Origin: anterior–inferior aspect of the medial epicondyle. Insertion: sublime tubercle on the medial side of the coronoid. Subdivided into anterior, posterior, and deep bands. Anterior bands: taut in extension; posterior bands: taut in flexion. Primary stabilizer of the medial elbow." + PM[4])
P_LUCL = ("Lateral ulnar collateral ligament (LUCL): Origin: lateral epicondyle (central; at isometric point). Insertion: tubercle of the supinator crest of the proximal ulna. Taut throughout flexion and extension of the elbow. Primary stabilizer of the lateral elbow. Deficient in posterolateral rotational instability of the elbow." + PM[4] +
          "<br>Clinical Correlate: The LUCL is injured in all elbow dislocations. Immobilization with the forearm in pronation and the elbow flexed may maintain a stable reduction, but protected motion should be initiated within 3 weeks of injury to minimize stiffness." + PM[4])
P_CAR = "Carrying angle: male: 11° to 14° valgus; female: 13° to 16° valgus." + PM[4]
P_BRA = "Brachialis: Innervation: musculocutaneous nerve, except for inferolateral fibers of the deep head which are innervated by the radial nerve." + PM[4] + "<br>Radial nerve in the distal brachium: One or more branches innervate the lateral portion of the brachialis muscle, and continue as articular branches of the elbow joint." + PM[5]
P_ANC = ("Anconeus flap—the anconeus muscle is supplied by three arterial pedicles: (i) recurrent posterior interosseous artery; (ii) medial collateral artery; (iii) posterior branch of the radial collateral artery. The first two are present most reliably. Typically, the flap is based on the medial collateral artery." + PM[6])
P_RMB = ("Variations in the origin of the recurrent motor branch have been described: 46% extraligamentous, 31% subligamentous, 23% transligamentous." + PM[5] +
         "<br>Traditional innervation pattern of the recurrent motor branch (approximately 45% incidence) includes one main thenar trunk with three terminal branches, one each to the abductor pollicis brevis (APB), FPB, and opponens pollicis (OP)." + PM[5])
P_GUY = ("Distal ulnar tunnel/Guyon’s canal—three zones. The distal ulnar tunnel is approximately 4 to 4.5 cm in length. Zone 1: Begins at the proximal edge of volar carpal ligament (approximately 2 cm proximal to pisiform). Ends at nerve bifurcation, approximately 1 cm distal to pisiform. "
         "Zone 2: Deep motor branch passes around the hook of the hamate and between (and innervates) the ADM and flexor digiti minimi muscles, piercing the opponens digiti minimi to follow the deep palmar arch. Zone 3: Sensory branch: remains superficial; innervates palmaris brevis muscle and is sensory to small finger and (typically) to ulnar ring finger." + PM[5])
P_TCL = ("Transverse Carpal Ligament: Spans from pisiform and hook of hamate to scaphoid tubercle and trapezial ridge. Average dimensions: 22 mm wide, 26 mm long." + PM[5] +
         "<br>Carpal tunnel: Floor: carpus/palmar radiocarpal ligaments. Roof: transverse carpal ligament. Radial border: scaphoid and trapezium. Ulnar border: triquetrum and hamate. Average volume: 5.84 mL; increases approximately 25% following CTR." + PM[5])
P_SBRN = ("The superficial branch of the radial nerve (SBRN) divides into multiple branches at the radial wrist that are deep to the superficial venous structures (V). This is in contradistinction to the distal branches of the lateral antebrachial cutaneous nerve which lie in the same plane as the superficial veins." + PM[5])
P_SBRN2 = "The SBRN pierces the deep fascia between the extensor carpi radialis longus (ECRL) and BR tendons approximately 9 cm proximal to the radial styloid." + PM[5]
P_MPS = ("Thenar space: Separated from the midpalmar space by the midpalmar septum—a fascial septum extending from the palmar fascia to the long finger metacarpal. The thenar space is radial to the septum. Boundaries—dorsal: adductor pollicis fascia; volar: index flexor sheath + palmar fascia." + PM[9])

# ---------------------------------------------------------------- new cards (pass 3)
NEW += [
# hand joints and nail
N("Thumb MCP ulnar collateral ligament stability is tested in full {{c1::extension}} and in {{c2::30°}} of flexion.", ["P1_1_6", "P1_1_5"], a=P_UCL),
N("The PIP volar plate arises deep to the {{c1::A2}} pulley, inserts on the base of the middle phalanx, and prevents PIP {{c2::hyperextension}}.", ["P1_1_9", "P1_1_8"],
  x="accessory collateral ligament inserts into the volar plate", a=P_PIP),
N("The {{c1::germinal}} matrix produces most of the nail, and the {{c2::sterile}} matrix adds to its thickness.", ["P1_2_1", "NP461"],
  x="terminal tendon insertion: about 1.2 to 1.4 mm from the proximal germinal matrix", a=P_NAIL),
N("The {{c1::hyponychium}}, distal and palmar to the nail, protects against infection, and the {{c2::eponychium}} is the dorsal nail fold.", ["P1_2_1", "NP461"], a=P_NAIL2),
# extensor apparatus and intrinsics
N("The EDC extends the MCP joint through the {{c1::sagittal band}} sling, with no direct insertion on the proximal phalanx.", ["P1_3_2"],
  x="sagittal band injury: extensor tendon subluxation", a=P_SB),
N("Injury to the {{c1::triangular ligament}} lets the lateral bands sublux volarly, contributing to a {{c2::boutonnière}} deformity.", ["P1_3_3"],
  x="transverse retinacular ligament injury: dorsal subluxation, swan neck", a=P_TL),
N("{{c1::Oblique retinacular ligament}} reconstruction can treat a chronic mallet finger with secondary PIP hyperextension.", ["P1_3_4"], a=P_ORL),
N("The lumbricals and neurovascular bundles pass {{c1::volar::volar/dorsal}} to the deep transverse intermetacarpal ligament, and the interossei {{c2::dorsal::volar/dorsal}}.", ["P1_5_4", "P1_5_5"], a=P_DTIML),
N("The lumbrical is the only muscle that can relax its own {{c1::antagonist}}, the FDP.", ["P1_5_2", "P1_5_3"], a=P_LUMB),
N("The volar interossei have {{c1::no::a/no}} insertion on the proximal phalanx and insert only into the extensor apparatus.", ["P1_5_6"], a=P_IO),
N("The superficial head of a dorsal interosseous inserts on the {{c1::proximal phalanx}}, and the deep head into the {{c2::transverse fibers}} of the hood.", ["P1_5_6", "P1_3_2"],
  x="superficial head: abduction; deep head: MCP flexion", a=P_IO),
N("First dorsal interosseous strength is tested with the index MCP joint flexed {{c1::30° to 40°}} to negate the extrinsic extensors.", ["P1_5_8"], a=P_1DI),
# flexors and palmar fascia
N("In the {{c1::quadriga}} effect, an overadvanced FDP repair leaves the adjacent fingers unable to flex fully.", ["P1_4_3", "N1_37"],
  x="cause: the common FDP muscle belly of the long, ring, and small fingers", a=P_QUAD),
N("Dupuytren disease involves the {{c1::longitudinal}} palmar fascia and typically spares the transverse and vertical fascia.", ["N1_4", "NP449"],
  x="spared: superficial and deep transverse intermetacarpal ligaments, septa of Legueu and Juvara", a=P_DUP),
N("The {{c1::natatory}} ligament, at the palmodigital crease, restricts digital abduction.", ["N1_4", "NP449"], a=P_NAT),
N("The vertical septa of Legueu and Juvara create {{c1::seven}} palmar compartments: four for flexor tendons and three for the neurovascular bundles and lumbricals.", ["N1_5", "NP450"], a=P_SEPT),
N("During trigger thumb A1 pulley release, the {{c1::radial}} digital nerve is most at risk.", ["P1_4_10"],
  x="oblique course, close to the A1 pulley, directly subcutaneous", a=P_THP),
N("The {{c1::midpalmar}} septum, running from the palmar fascia to the long finger metacarpal, separates the thenar and midpalmar spaces.", ["N1_5", "NP450"], a=P_MPS),
# hand vessels
N("Unlike the fingers, the thumb has an independent {{c1::dorsal}} and palmar arterial supply from four vessels.", ["P1_6_1", "P6_5"],
  x="dorsal supply: deep branch of the radial artery before it passes the first dorsal interosseous", a=P_THA),
N("The {{c1::ulnar}} digital artery is usually dominant in the thumb and index, and the {{c2::radial}} in the ring and small fingers.", ["P6_1", "P6_3"], a=P_DOM),
N("The most common complete superficial arch joins the ulnar artery with the {{c1::superficial palmar branch of the radial artery}}.", ["P6_3", "P6_6"],
  x="superficial arch complete in 84% (Primus)", a=P_SPA),
N("A palm laceration can divide common digital arteries without devascularizing the digits, thanks to the {{c1::palmar metacarpal}} arteries.", ["P6_6", "NP450"], a=P_PMA),
N("The dorsal carpal arterial network arises mainly from the {{c1::dorsal carpal branch of the radial artery}}, over the dorsal trapezium.", ["P6_5", "P6_2"],
  x="three dorsal arches: radiocarpal, intercarpal, basal metacarpal", a=P_CARP),
N("Vascularized bone grafting of the lunate for Kienböck disease can use the {{c1::4th and 5th}} extensor compartment arteries.", ["P6_2"],
  x="scaphoid nonunion: 1,2 intercompartmental supraretinacular artery", a=P_KVBG),
N("The dorsal ridge branch of the radial artery supplies about {{c1::70%}} of the scaphoid, and palmar vessels the distal {{c2::30%}}.", ["P6_2", "P2_1_1"],
  x="proximal pole: retrograde intraosseous flow", a=P_SCA),
N("The lunate receives both dorsal and palmar vessels in {{c1::80%}} and palmar vessels only in {{c2::20%}}.", ["P6_1", "P2_2_1"], a=P_LUN),
# wrist
N("In ulnar deviation the proximal carpal row {{c1::extends::flexes/extends}}, and in radial deviation it flexes.", ["P2_1_1", "P2_1_2"],
  x="radial deviation: foreshortened, flexed scaphoid on the PA view", a=P_KIN),
N("Wrist flexion occurs about {{c1::60%}} at the midcarpal joint, while extension occurs about {{c2::two thirds}} at the radiocarpal joint.", ["P2_1_3"], a=P_FLX),
N("The {{c1::ulnocapitate}} is the only ulnocarpal ligament attached to the ulnar head, while the UL and UT arise from the volar radioulnar ligament.", ["P2_2_1"], a=P_UC),
N("The {{c1::dorsal}} third of the scapholunate ligament is thickest and strongest, while the lunotriquetral ligament is thickest {{c2::volarly}}.", ["P2_2_4"], a=P_SLL),
N("The most common carpal coalition is {{c1::lunotriquetral}}, followed by capitohamate.", ["P2_1_4"], a=P_COAL),
N("The proximal limbs of the radioulnar ligaments insert at the ulnar fovea as the {{c1::ligamentum subcruentum}}.", ["P2_2_5"],
  x="distal limbs: base of the ulnar styloid", a=P_SUB),
N("Central TFCC tears are {{c1::debrided}} rather than repaired, while peripheral tears are repaired.", ["P2_4_4", "P2_4_3"],
  x="only the peripheral 10 to 40% of the TFCC is vascular", a=P_TFCR),
N("The 3-4 arthroscopy portal lies about {{c1::8 to 10 mm}} distal to Lister's tubercle, between the EPL and EDC.", ["P2_4_1", "P2_2_2"], a=P_P34),
N("The 6R and 6U wrist arthroscopy portals put the {{c1::dorsal sensory branch of the ulnar nerve}} at risk.", ["P2_4_3", "P5_4_4"],
  x="1-2 portal: deep radial artery and superficial radial nerve branches", a=P_P6),
# forearm
N("The {{c1::Linburg-Comstock}} interconnection links the index FDP and the {{c2::FPL}} tendons.", ["P3_3_8"], x="unilateral 25 to 30%", a=P_LIN),
N("In de Quervain release, the {{c1::EPB}} may lie in its own subcompartment, which must also be released.", ["P3_2_6", "P3_2_8"],
  x="APL usually has two slips (about 70%)", a=P_DQ),
N("{{c1::Intersection}} syndrome is pain where the first compartment crosses the {{c2::second}} extensor compartment, about 7 cm proximal to the wrist.", ["P3_2_4", "P3_2_7"], a=P_INT),
N("The {{c1::extensor digitorum brevis manus}}, arising in the fourth compartment, can present as a dorsal wrist mass.", ["P3_2_4"], x="incidence 1 to 3%", a=P_EDBM),
N("The ECU is held in its groove by the extensor retinaculum and a subsheath, the {{c1::linea jugata}}, whose failure lets it sublux.", ["P3_2_3"], a=P_ECU),
N("The roof of the antecubital fossa is the {{c1::lacertus fibrosus}}, and its floor the brachialis and {{c2::supinator}}.", ["P3_3_1", "NP423"],
  x="borders: brachioradialis radially, pronator teres ulnarly", a=P_ACF),
N("The posterior branch of the medial antebrachial cutaneous nerve crosses the ulnar nerve from 6 cm proximal to 4 cm distal to the {{c1::medial epicondyle}}.", ["P5_4_2"],
  x="injury in cubital tunnel surgery: painful neuroma, CRPS 2", a=P_MAB),
N("The radial nerve pierces the lateral intermuscular septum about {{c1::10 cm}} proximal to the lateral epicondyle.", ["P5_3_1", "NP468"], a=P_RNS),
N("The pronator quadratus forms a distinct forearm compartment at risk for {{c1::compartment syndrome}}.", ["P3_3_6", "NP438"], a=P_PQ),
N("The deep head of pronator teres separates the median nerve from the deeper {{c1::ulnar artery}}.", ["P3_3_3", "P3_3_5"], x="deep head absent in about 6%", a=P_PT),
N("The FCR tendon inserts mainly on the base of the {{c1::index}} metacarpal, with a smaller slip to the long finger metacarpal.", ["P3_3_4", "NP432"],
  x="index 80%, long 20%, plus a slip to the trapezial tuberosity", a=P_FCR),
# elbow
N("The anterior bundle of the elbow medial collateral ligament inserts on the {{c1::sublime tubercle}} of the coronoid.", ["P4_1_6", "P4_1_5", "NP428"], a=P_MCL),
N("The {{c1::lateral ulnar collateral}} ligament inserts on the supinator crest and is injured in all elbow dislocations.", ["P4_1_4", "P4_1_3", "NP428"], a=P_LUCL),
N("The normal elbow carrying angle is about {{c1::11° to 14°}} of valgus in men and {{c2::13° to 16°}} in women.", ["P4_1_1", "NP426", "NP427"], a=P_CAR),
N("The brachialis is innervated by the musculocutaneous nerve, with its inferolateral fibers supplied by the {{c1::radial}} nerve.", ["P4_1_1", "NP421"], a=P_BRA),
N("The anconeus flap is usually based on the {{c1::medial collateral}} artery.", ["P3_2_1", "P6_2"], x="other pedicles: recurrent posterior interosseous, posterior radial collateral", a=P_ANC),
# nerves at the wrist
N("The recurrent motor branch of the median nerve is {{c1::extraligamentous}} in about 46%, subligamentous in 31%, and transligamentous in 23%.", ["P5_5_7", "P5_5_6"], a=P_RMB),
N("In Guyon canal, zone {{c1::1}} lies proximal to the ulnar nerve bifurcation, zone {{c2::2}} holds the deep motor branch, and zone {{c3::3}} the sensory branch.", ["P5_4_7", "P5_4_5"], a=P_GUY),
N("The deep motor branch of the ulnar nerve curves around the hook of hamate and pierces the {{c1::opponens digiti minimi}}.", ["P5_4_8", "P5_4_7"], a=P_GUY),
N("The transverse carpal ligament spans the pisiform and hook of hamate to the {{c1::scaphoid tubercle and trapezial ridge}}.", ["P5_5_7", "P5_5_9"],
  x="carpal tunnel volume rises about 25% after release", a=P_TCL),
N("At the radial wrist, superficial radial nerve branches lie {{c1::deep::superficial/deep}} to the superficial veins, unlike the LABCN branches.", ["P5_3_5"], a=P_SBRN),
]

# ---------------------------------------------------------------- additions to earlier cards of this run (found by stem) and to existing notes
def AXT(prefix, figs=(), **kw):
    "append fields and figures to one NEW card of this plan, found by the start of its rendered stem"
    hits = [c for c in NEW if upd.render(c["t"]).startswith(prefix)]
    assert len(hits) == 1, (prefix, len(hits))
    c = hits[0]
    for k, v in kw.items(): c[k] = (c[k] + "<br>" if c.get(k) else "") + v
    for key in figs:
        col, htm, ident, tg = K[key]
        if ident in "\x1f".join(str(v) for v in c.values()): continue
        c[col] = (c[col] + "<br>" if c.get(col) else "") + htm; c["tags"] = list(dict.fromkeys(c.get("tags", []) + tg))
AXT("Collateral ligament stability is tested", figs=["P1_1_4", "P1_1_8"],
    x="[NELIGAN: PIP collaterals tighten in extension; PRIMUS: PIP proper collaterals taut throughout motion, no cam effect, accessory collateral taut in extension]", a=P_PIP)
AXT("The MCP collateral ligaments are lax in extension", figs=["P1_1_4"],
    a="CAM effect for collateral ligaments due to shape of metacarpal head. The collateral ligaments taut with MCP joint flexion/lax in extension. Clinical Correlate: To keep the collateral ligaments from shortening, the MCP joint should be immobilized in flexion." + PM[1])
AXT("In a lumbrical-plus finger", figs=["P1_5_3"], a=P_LUMB.split("<br>")[1])
AXT("The vincula brevia lie at", figs=["P1_4_4", "P6_8"],
    a="Vinculum longum superficialis (VLS)—at base of proximal phalanx. Vinculum breve superficialis (VBS)—at volar plate of PIP joint. Vinculum longum profundus (VLP)—variable origin. Vinculum breve profundus (VBP)—at distal aspect of middle phalanx." + PM[1])
AXT("Within the digital sheath, flexor tendons receive", figs=["P1_4_6", "P1_4_7"],
    a="Dual source of flexor tendon nutrition: 1. Direct vascular: Transverse digital arteries (“ladder branches”) arise from digital arteries to supply the vincular system. 2. Synovial diffusion: Avascular/hypovascular zones of FDS and FDP within the flexor sheath rely on intratendinous cannaliculi for synovial diffusion." + PM[1])
AXT("The anterior bundle of the elbow medial collateral ligament is the prime", figs=["P4_1_6", "NP428"], a=P_MCL)
AXT("Insufficiency of the lateral ulnar collateral ligament causes", figs=["P4_1_4", "NP428"], a=P_LUCL.split("<br>")[0])
AXT("In intrinsic tightness, the PIP flexes", a="Clinical Correlate: Intrinsic tightness may occur following trauma and scarring of the interossei muscle. Testing is positive when it is difficult to passively flex the PIP joint with the MCP joint held in extension, but easier to passively flex the PIP joint when the MCP joint is held in flexion." + PM[1])
AXT("The epicondyles and olecranon tip lie in a straight line", figs=["P4_1_2", "NP426"])
AXT("About 80% of the axial load at the wrist passes to the radius", figs=["P3_1_1"],
    a="Clinical Correlate: In ulnar neutral variance, axial load through the wrist is distributed 80% through radiocarpal joint and 20% to ulna. The IOM serves to redistribute the axial forces such that, at the elbow, forces are measured 60% at the radiocapitellar joint and 40% at the ulnohumeral joint." + PM[3])
AXT("The FDP to the index finger has an independent", figs=["NP433"])
AXT("Ulnar variance is measured on a true neutral PA view", figs=["P2_1_1"])

AX("LQls6ewnD5", a=P_CMC, x="[CONFLICT: this card about 12 times; PRIMUS: about 13 to 14 times during tip and key pinch]")
AX("imCQ/QiwUV", a=P_THP.split("<br>")[0], x="[CONFLICT: JANIS: oblique pulley most important; PRIMUS: A1 and oblique pulleys most important]")
AX("KZdKAxmYN6", a=P_SPA, x="[CONFLICT: this card 80%; PRIMUS: superficial arch complete in 84%]")
AX("YxBzVipxBE", a="Median artery (anomalous—persisting): Present in approximately 10% to 15%. Descends with the median nerve through the forearm to the wrist and carpal tunnel; pathology of the persisting median artery may be an etiology of carpal tunnel syndrome." + PM[6],
   x="[CONFLICT: this card 8% with a superficial antebrachial artery; PRIMUS: persisting median artery in 10 to 15%]")
AX("YexOeXN0Z9", a="Independent active FDS function to the small finger is absent in up to 75%." + PM[3], x="[CONFLICT: PRIMUS: independent small finger FDS function absent in up to 75%]")
AX("nnZpU2oDld", a=P_EDM, x="[CONFLICT: JANIS: EDC to the small finger absent in 50%; PRIMUS: two EDM slips and no EDC to the small finger in about 55%]")
AX("rimxWS/tGw", a=P_SBRN2, x="[CONFLICT: IN-SERVICE rationales: 8 to 9 cm or 5 cm; PRIMUS: about 9 cm proximal to the radial styloid]")
AX("ObAcPHGcMD", a="Palmaris longus may be absent in approximately 15% (unilateral) and 7% (bilateral)." + PM[3])
AX("BH+XnaWy6t", a=P_TFCR.split("<br>")[0])
AX("ebqZ6TVkiv", a="Abductor pollicis brevis (APB): Innervation: median (95%); ulnar (2.5%); both (2.5%). Opponens pollicis: Innervation: median (83%); ulnar (10%); both (7%)." + PM[1])
AX("furQY3Ifni", a="The radialis indicis artery (supplies radial aspect of index finger) may originate from the princeps pollicis artery (approximately 50%) or from the deep palmar arch." + PM[6])
AX("fAiK+Rr4EZ", a="The anterior oblique ligament (**) or “volar beak ligament” is the primary stabilizer of the thumb CMC joint. The AOL originates at the beak of the thumb metacarpal base (ulnar volar) and inserts into the volar tubercle of the trapezium. It is taut throughout thumb motion (Figure 1.1-2)." + PM[1])
AX("Jzeh6ueR4i", a="Lateral antebrachial cutaneous nerve (LABCN): Terminal portion of musculocutaneous nerve. Becomes subcutaneous after passing between the biceps brachii and the brachialis muscular interval. Provides independent sensation to a 1- to 2-in.-wide patch of skin on the volar lateral distal forearm and thumb." + PM[3])
AX("uIAFBChFAB", a="The dorsal sensory branch of the ulnar nerve (DSBUN) branches approximately 6 cm proximal to the ulnar head and courses distally and dorsally to supply the dorsal ulnar wrist and hand, the dorsal and proximal ring, and small fingers." + PM[5])
AX("/T2CxlmIqB", a="Radiographic appearance of carpal ossification centers: Capitate (3 to 6 months), Hamate (4 to 8 months), Triquetrum (2 to 3 years), Lunate (4 years), Scaphoid (4 to 5 years), Trapezium (5 years), Trapezoid (6 years), Pisiform (6 to 8 years)." + PM[2])
AX("RK95gHyohZ", a="The palmar cutaneous branch of the median nerve (PCBMN) arises approximately 5 to 7 cm proximal to the volar wrist crease and travels within the median nerve epineurium for approximately 16 to 25 mm. The PCBMN runs in the palmaris longus (PL)–FCR interval until it passes superficial to the transverse carpal ligament in its own compartment." + PM[5])

ASSIGN3 = {
 # Primus ch 1
 "ybSmHdpVhp": ["P1_1_1"], "4MGA+ocRM/": ["P1_1_1"], "fAiK+Rr4EZ": ["P1_1_2", "P1_1_3"], "LQls6ewnD5": ["P1_1_2", "P1_1_3"], "L29VWXvhRD": ["P1_1_3"], "OeNG6MjrDG": ["P1_1_4"],
 "NjCqBkwqhc": ["P1_1_7", "P1_1_5"], "ejutA7csEh": ["P1_1_7"], "ExrhbA0NwZ": ["P1_1_8"], "CS6q9dYSH8": ["P1_1_9"], "+zH3NVJv1p": ["P1_3_1"],
 "Dy4ei0v8KM": ["P1_3_2", "P1_3_3"], "YucpG2vnZz": ["P1_3_3"], "gTgOe/lzqp": ["P1_3_4"], "/i4T6UfcsI": ["P1_3_4"], "jisefOYQcS": ["P1_3_4"],
 "IguL4f/zrq": ["P1_4_1", "NP461"], "G90OXnIzA3": ["P1_4_2"], "o6bIFTtNUv": ["P1_4_2"], "rWdBxwpCKp": ["P1_4_2"], "dl34dTHlXY": ["P1_4_3", "P1_4_8"],
 "2Gj1ujVeKE": ["P1_4_4", "P1_4_5"], "72XS5RAnR6": ["P1_4_8", "P1_4_9"], "gacBAAejC6": ["P1_4_9"], "PFl+JextL4": ["P1_4_9"], "imCQ/QiwUV": ["P1_4_10"],
 "mCNIyI2Mqu": ["P1_5_1"], "6nPuMrgCo+": ["P1_5_1"], "R6dL3jqNLN": ["P1_5_2", "P1_5_12"], "e2q/XjGtrb": ["P1_5_3"], "A17A1HR3fl": ["P1_5_3"],
 "o8M7nZO3BA": ["P1_5_8", "P3_3_7"], "ebqZ6TVkiv": ["P1_5_9"], "kB6UOJvOam": ["P1_5_9", "P5_4_6"], "YW5pwFFzoA": ["P1_5_10", "P1_5_11"], "FlVIwUyLB1": ["P1_5_10"],
 "ajDBVqzCCk": ["P1_5_11"], "OW2VJLyV9E": ["P1_5_13", "P5_4_7"], "SuBQyh2WAX": ["P1_5_13"],
 # Primus ch 2
 "EARQE6yrWe": ["P2_2_1"], "ZxXR1lnSqH": ["P2_2_1", "P2_2_2"], "eOeStKjBQX": ["P2_2_1"], "3qMPNIW2mB": ["P2_2_3"], "K8gH7BZkHY": ["P2_2_4"],
 "yXqBBTrycq": ["P2_2_5"], "r7Tlk5N/8S": ["P2_3_2"], "BuGKBYVEeu": ["P2_4_2"], "/T2CxlmIqB": ["P2_1_4"],
 # Primus ch 3
 "atOGAlW8RQ": ["P3_1_1", "P3_1_2"], "TQAX7M1YCz": ["P3_1_1"], "v6oXKPfEHP": ["P3_2_1", "NP434"], "jSSa1KNhhf": ["P3_2_2", "P5_3_3", "NP435"],
 "8d6VM/QEK1": ["P3_2_2", "P5_3_3"], "l5mWTa69s2": ["P3_2_3"], "eJXsIUysdv": ["P3_2_5"], "ESRCyNOaeq": ["P3_2_8"], "3nUjqoX9nU": ["P3_2_9"],
 "nnZpU2oDld": ["P3_2_10"], "SKGLbOupL9": ["P3_2_10"], "3lrHmwZA5b": ["P3_2_10"], "Jzeh6ueR4i": ["P3_3_1"], "qIUmCoOKYY": ["P3_3_1", "NP423"],
 "iBNlFUXGVQ": ["P3_3_2", "NP423", "NP424"], "wf3CevTa+G": ["P3_3_3", "P3_4_1"], "6hlwxlJBzm": ["P3_3_4", "NP436"], "QPYEkRi4eB": ["P3_3_5", "P5_5_8", "NP437"],
 "RtEmYu63fX": ["P3_3_6", "NP438"], "hCvwc/4d4V": ["P3_4_2", "P5_5_2"], "RK95gHyohZ": ["P3_4_3", "P5_5_3", "NP437"], "829/AC1pMg": ["P3_4_4"],
 # Primus ch 4 and 5
 "V2MY22QoCi": ["P5_2_1"], "mh7MU887JV": ["P5_2_1", "NP421"], "ylecyv2r0+": ["P5_2_2", "NP422", "NP425"], "9QlOH8ar7I": ["P5_3_1", "NP463"],
 "X0fbjggZsJ": ["P5_3_2"], "rimxWS/tGw": ["P5_3_4"], "tVTfYD21sI": ["P5_3_5", "NP458"], "eBIIh/uMeK": ["P5_4_1"], "RfbDcLHs7d": ["P5_4_1"],
 "uIAFBChFAB": ["P5_4_4"], "igIfEdYZmv": ["P5_4_4", "NP458"], "fYEzfOsx/I": ["P5_4_8"], "rBULxLTAoa": ["P5_5_1"], "NQS4BQY5kg": ["P5_5_2", "P5_5_4", "NP438"],
 "h71J+fvA/v": ["P5_5_5", "P5_5_6"], "mckt2Mtp30": ["P5_5_7"], "mI97b3Jr5M": ["P5_5_9", "NP450"],
 # Primus ch 6
 "KZdKAxmYN6": ["P6_3"], "IGhb/3VzFw": ["P6_4"], "FXeyiSuLKs": ["P6_6"], "furQY3Ifni": ["P6_5"], "YxBzVipxBE": ["P6_1"],
 # Netter plates
 "QO891mzzx8": ["NP431"], "63McpAMKUH": ["NP431"], "0BB3m8fAeq": ["NP432"], "YexOeXN0Z9": ["NP433"], "vmrLHyvlrW": ["NP433"], "DrRTvopBBb": ["NP434"],
 "ZLr4XE6tfK": ["NP435", "NP440"], "dy5Cc2sN62": ["NP436"], "oYoOvT8ovL": ["NP440"], "jOTNHqj8DT": ["NP449"], "1qZ0FrNy4A": ["NP450"],
 "UV5yqrATou": ["NP457"], "W7vWENJ6j5": ["NP458"], "OHtARkAAEv": ["NP458"], "BCoyViEOdh": ["P2_2_3", "P2_2_4"], "zkd4oZv2iP": ["NP464"], "MUJXBnV6jS": ["NP464"],
}
figrun.apply(78, NEW, UPD, K, ASSIGN3, strict=False)

FIGSCOPE += ["primus 1", "primus 2", "primus 3", "primus 4", "primus 5", "primus 6", "primus 7", "primus 8", "primus 9",
             "netter 421", "netter 422", "netter 423", "netter 424", "netter 425", "netter 426", "netter 427", "netter 428", "netter 431", "netter 432",
             "netter 433", "netter 434", "netter 435", "netter 436", "netter 437", "netter 438", "netter 440", "netter 449", "netter 450", "netter 457",
             "netter 458", "netter 461", "netter 463", "netter 464", "netter 468"]
TBLSCOPE += ["primus 1", "primus 2", "primus 3", "primus 4", "primus 5", "primus 6", "primus 7", "primus 8", "primus 9"]
FIGSKIP.update({
 "primus:1:1.5.7": "the same photograph as Figure 1.3-2 (dorsal extensor apparatus), which is on the sagittal band and interosseous cards",
 "primus:2:2.3.1": "the same photograph as Figure 3.2-3 (axial view of the extensor compartments), which is on the ECU card",
 "primus:6:6.7": "the same angiogram as Figure 1.4-6 (digital ladder branches), which is on the flexor tendon nutrition card",
 "primus:6:6.9": "the same India-ink section as Figure 1.4-7 (dorsal vincula), which is on the flexor tendon nutrition card",
 "primus:2:2.4.5": "arthroscopic midcarpal view of scaphoid, lunate and capitate; no board fact rests on it",
 "primus:2:2.4.6": "arthroscopic midcarpal view of lunate, triquetrum and capitate; no board fact rests on it",
 "primus:4:4.4.7": "arthroscopic view of capitellum and radial head; elbow arthroscopy portals are not carded (orthopaedic sports topic)",
 "primus:5:5.4.3": "photo of an anconeus epitrochlearis over the cubital tunnel; compression sites belong with Grabb 82 (compression neuropathies)",
})
DUP_OK += ["The FCR tendon inserts mainly on the base of the index metacarpal, with a smaller slip to the long finger metacarpal."]
NOTES += [
 "2026-10-23 run 2 pass 3 (Primus Manus ch 1 to 9, Netter plates). Discrepancies in Extra: PIP collateral ligaments (Neligan: tighten in extension; Primus: proper collaterals taut throughout, no cam effect); thumb pulley importance (Janis: oblique; Primus: A1 and oblique); superficial arch complete (existing card 80%; Primus 84%); persistent median artery (existing card 8%; Primus 10 to 15%); small finger FDS independence (Grabb up to 50%, Michigan 15%, Primus up to 75%); small finger extensors (Janis: EDC absent in 50%; Primus: two EDM slips and no EDC in 55%); superficial radial nerve fascial exit (in-service 8 to 9 or 5 cm; Primus 9 cm).",
 "Janis Table 70.2 (retyped in pass 1 as printed) gives the FCR insertion as the base of the third metacarpal; Primus gives index metacarpal base 80% and long 20%. The new FCR card follows Primus; the Janis table is left as printed.",
 "Primus lists 'second and third lumbricals (bipennate), ulnar nerve' in one place and 'the two ulnar-most lumbricals ... bipennate' in another; the cards use the ulnar two (ring and small), which the Janis, Michigan and Neligan text agree on.",
 "Primus states the AIN supplies 'FDP (index)' in its motor table but 'FDP (index and long)' in the text and captions; no card depends on it.",
 "Not carded from Primus (other chapters): brachial plexus branches and Horner syndrome, axonal transport, nerve compression sites (Struthers, Frohse, Osborne, pronator syndrome, Wartenberg syndrome), Martin-Gruber types, elbow arthroscopy portals, congenital anomalies (Kirner, delta phalanx, Madelung), palmar space infections already carded in ch 80.",
 "Netter plates of the region already claimed by other chapters were left with them: 420, 452, 456, 459, 462, 465 (ch 11), 451, 453 (ch 80), 446, 448, 454, 455 (ch 86), 442-445, 447 (ch 87), 429, 430, 439, 441, 460 (ch 88), 466, 467, 469 (ch 92).",
]
