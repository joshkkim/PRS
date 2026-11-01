# =====================================================================================================
# CH 78 UPDATE RUN 2 (Card Instructions v15, sections U, 6.1, 7.0, 7.5), 2026-10-23. Executed at the end of ch078.py.
# Kim's decisions 2026-10-23: the user's collection copy (Oct 23 01:16) is current; full scope, built in passes; exam tests and
# imaging indices from Neligan V6-2 and V6-3 are carded under ch 78 when no other chapter has them.
# Baseline: work/state_ch078.json was reset to the user's copy of the 13 notes the Oct 5 plan updated (the Oct 5 state is kept as
# work/state_ch078_2026-10-05.json); the 11 Oct 5 NEW cards are rebuilt from the user's copy (later runs added figures to them).
# PASS 1 (this file): gap-fill cards from Janis 70, 71, Michigan 38, the in-service decks and Hoppe; figures and tables of
# Grabb 78, Janis 70, 71, Michigan 38; Grabb Tables 78.1 to 78.3 and Janis Table 70.1 retyped from the page (the copies on the
# notes paraphrased them).
# =====================================================================================================
import re as _re, json as _json, sqlite3 as _sq, figrun
P = os.path.expanduser("~/mnt/Anki/_ClaudeProject/chapters/plans")
SOURCES += ["2026-10-23 update run 2, pass 1: Grabb ch 78 (re-read in full), Janis ch 70 and 71 (read in full), Michigan ch 38 (read in full), "
            "ISE decks Hand nerves, Hand tendon and tendon transfer, Wrist, Hand fractures, Local anesthetic, Congenital hand (isegap), Hoppe in-service review (Hand nerves, Hand Tendons); "
            "figures and tables read from the pages of Grabb 78, Janis 70, 71 and Michigan 38"]
TJ70 = upd.tag("janis", 70); TJ71 = upd.tag("janis", 71); TM38 = upd.tag("michigan", 38); TR20 = upd.tag("review", 20)
XT = dict(j=TJ70, m=TM38)
GK = " [Grabb Ch. 78]"; JK = " [Janis Ch. 70]"; JK1 = " [Janis Ch. 71]"; MK = " [Michigan Ch. 38]"; I = " [ASPS in-service rationale]"
NF = "!!PSU::Needs.Figure::Hand"; NR = "!!PSU::Needs.Review::Hand"; GENT = "!!PSU::Generated.Figure::Hand"

# ---------------------------------------------------------------- the Oct 5 NEW cards are rebuilt from the user's copy
_gmo = _json.load(open(f"{P}/ch078_guids.json"))
_con = _sq.connect(f"file:{upd.BASE}?mode=ro&immutable=1", uri=True)
OCT5 = {}
for _c in NEW:
    _gg = _gmo[upd.norm(_c["t"])]; OCT5[_gg] = _c
    _f, _tg = _con.execute("select flds, tags from notes where guid=?", (_gg,)).fetchone(); _F = _f.split("\x1f")
    assert upd.norm(_F[0]) == upd.norm(_c["t"]), _gg
    for _kk, _ix in upd.FIDX.items():
        if _kk != "t": _c[_kk] = _F[_ix]
    _c["tags"] = list(dict.fromkeys(_c.get("tags", []) + _tg.split()))
    for _kk in [k for k, v in list(_c.items()) if v == ""]: del _c[_kk]
_con.close()
UPD = {}   # the Oct 5 UPD additions are in the reset baseline

exec(compile(open(f"{P}/ch078_lib.py").read(), "ch078_lib.py", "exec"))

def N(t, figs=(), xt=None, **fields):
    "new card: source fields, then the figures and tables of `figs` appended to their columns, most relevant first"
    d = dict(t=t, **fields); d.setdefault("tags", [])
    for key in figs:
        col, htm, ident, tg = K[key]
        d[col] = (d[col] + "<br>" if d.get(col) else "") + htm
        d["tags"] = list(dict.fromkeys(d["tags"] + tg))
    if xt: d["xt"] = xt
    return d
BR = "!!PSU::Board.Recall::Hand"
X71 = dict(j=TJ71)

# Michigan 38 passages
M_RET = "Oblique retinacular ligament (of Landsmeer): Cord that runs from flexor tendon sheath at the proximal phalanx to the terminal extensor tendon. When PIP joint is flexed, ligament relaxes allowing DIP flexion. PIP extension tightens ligament facilitating DIP extension, thus linking motion of PIP and DIP joints. Contracture causes Boutinierre deformity." + MK
M_TRL = "Transverse retinacular ligament: with PIP flexion, pull lateral bands volarly over PIP; with PIP extension, prevents excessive dorsal translation of lateral bands; attenuation leads to dorsal translation of lateral bands and a resulting Swan Neck Deformity." + MK
M_PUL = "Pulleys: Prevent tendon bowstringing, increase mechanical effectiveness of pull across joints. Fingers have five annular pulleys (A1 to A5). Fingers also have three cruciate pulleys: C1 (between A2/A3), C2 (between A3/A4), and C3 (between A4/A5). Thumb has three pulleys: A1 (MPJ), A2 (IPJ), and oblique (over proximal phalanx). Oblique pulley is most mechanically important." + MK
M_TQ = "Tourniquet pressure should be 125 to 150 mmHg above systolic pressure (usually set around 230 to 250 mmHg). Always inflate fully! Limit continuous tourniquet time to 2 hours to prevent permanent damage and minimize patient discomfort from tourniquet. Nerves are the most vulnerable to pressure/hypoxia. Blood flow should be returned to the ischemic part for 5 minutes for every 30 minutes of ischemia (i.e., deflate tourniquet for 20 minutes every 2 hours)." + MK
M_QN = "“Quick and simple” nerve exam: Median nerve: Sensation at the tip of IF (light touch and two-point discrimination); ability to make “OK” sign: Demonstrates FPL, FDP, and OP. Ulnar nerve: Sensation at the tip of SF; ability to abduct/adduct/cross fingers. Radial nerve: Sensation dorsal first web space; give “thumbs up” (EPL)." + MK
J_ZF = "Flexor tendon zones: Used to describe level of injury; determines treatment and prognosis. Zone I: Distal to FDS insertion; only the FDP is within the flexor tendon sheath. Zone II: A1 pulley to FDS insertion; FDP and FDS are within the flexor tendon sheath (called “no-man’s land” because of historically poor outcomes). Zone III: Between carpal tunnel and A1 pulley. Zone IV: Within carpal tunnel. Zone V: Proximal to carpal tunnel." + JK
J_TIPS = "TIP: Thumb opposition is a quick test to determine median nerve motor function (i.e., have the patient gesture “OK”). TIP: Assessment of sensation at the volar tip of the index finger is a quick test to determine median nerve sensory function. TIP: Finger abduction and adduction and crossing of fingers are quick tests to determine ulnar nerve motor function. TIP: Assessment of sensation of the small finger is a quick test to determine ulnar nerve sensory function. TIP: Finger and thumb extensions are quick tests to determine radial nerve motor function. TIP: Assessment of first dorsal web space sensation is a quick test to determine radial nerve sensory function." + JK
I_RN = "In the forearm, the radial nerve can be best approached directly between the extensor digitorum communis and the extensor carpi radialis brevis muscles. The approach between the brachialis and triceps muscles can identify the radial nerve in the upper arm." + I + "<br>In forearm location of radial nerve – betw ECRB and extensor digitorum communis; in upper arm – betw triceps and brachialis [Hoppe in-service review]"
J_RAD = "The nerve divides into superficial sensory branch (SSBRN) and motor branch (posterior interosseous nerve, or PIN) at elbow. SSBRN lies on underside of brachioradialis in forearm and pierces fascia in distal forearm between brachioradialis and ECRL. PIN passes deep to, or within, the supinator in the proximal forearm and arborizes into a cauda equina. The main nerve innervates brachioradialis, ECRL, and ECRB before branching into SSBRN and PIN at elbow (some variability)." + JK
M_RAD = "Radial nerve: Enters the forearm between the BR and the ECRL/ECRB (innervates these three muscles). Divides (1 to 3 cm distal to lateral epicondyle, deep to BR): Posterior interosseous nerve passes between the heads of the supinator, innervates (in order, proximal to distal) the supinator, EDC, ECU, EDM, APL, EPB, EPL, and EIP. Superficial radial nerve exits between BR and ECRL tendons approximately two-third down the forearm; provides sensory to dorsum of the thumb, first web space, dorsal IF, MF, and radial RF up to the PIPJs." + MK

NEW += [
# ---------------------------------------------------------------- retinacular system
N("Grayson ligament lies {{c1::volar::volar/dorsal}} to the digital neurovascular bundle, and Cleland ligament lies {{c2::dorsal::volar/dorsal}} to it.", ["J1", "M4"],
  x="Grayson: prevents bowstringing of the neurovascular bundle in flexion",
  j="Grayson’s ligament: Passes transversely from volar aspect of flexor tendon sheath to skin. Is palmar to the neurovascular bundle and prevents bowstringing of neurovascular bundle during finger flexion. Cleland’s ligament: Passes from juncture of periosteum and flexor tendon sheath to skin laterally. Lies dorsal to neurovascular bundle." + JK),
N("The oblique retinacular ligament of Landsmeer links {{c1::PIP and DIP}} joint motion.", ["M3", "J4"],
  x="PIP extension tightens it, facilitating DIP extension<br>contracture: boutonnière deformity",
  m=M_RET, j="Oblique retinacular ligament (ligament of Landsmeer): Originates on volar aspect of middle phalanx and inserts on dorsal aspect of distal phalanx. Helps coordinate PIP joint and DIP joint motion." + JK),
N("Attenuation of the transverse retinacular ligament lets the lateral bands translate {{c1::dorsally::dorsally/volarly}}, causing a {{c2::swan neck}} deformity.", ["M3", "J4"],
  m=M_TRL, j="Transverse retinacular ligament: Radial and ulnar sides of PIP joint, superficial to collateral ligament. Prevents dorsal/central displacement of lateral bands." + JK),
# ---------------------------------------------------------------- zones, carpal tunnel, pulleys
N("Odd-numbered extensor tendon zones lie over {{c1::joints}}, starting with zone I over the {{c2::DIP}} joint.", ["J3"],
  j="Extensor zones: Nine zones: Odd numbers are over joints, starting with zone I over DIP joint; even numbers are between joints." + JK,
  m="Nine extensor tendon zones. The odd-numbered zones (1 to 7) lie over joints, with the even-numbered zones in between." + MK),
N("Flexor tendon zone II runs from the {{c1::A1 pulley}} to the {{c1::FDS insertion}}, with both flexors inside the sheath.", ["J5"],
  x="no-man’s land: historically poor outcomes", j=J_ZF),
N("Flexor tendon zone {{c1::I}} is distal to the FDS insertion, where only the {{c2::FDP}} lies within the sheath.", ["J5"], j=J_ZF),
N("Flexor tendon zone {{c1::IV}} lies within the carpal tunnel, and zone {{c2::V}} proximal to it.", ["J5"], x="zone III: between the carpal tunnel and the A1 pulley", j=J_ZF),
N("In the carpal tunnel, the {{c1::long and ring}} finger FDS tendons lie volar to the index and small finger FDS tendons.", ["J2", "M1", "JT3"],
  j="Long and ring finger FDS tendons stacked superficial to index and small finger FDS tendons within carpal tunnel. FDP and FPL tendons are deep to FDS tendons." + JK,
  m="FDS is superficial to the FDP in carpal tunnel. FDS MF and RF are volar to FDS IF and SF." + MK,
  a="The flexor superficialis tendons are in a stacked position such that the long and ring finger flexor superficialis tendons rest volar to the index and little finger flexor digitorum superficialis tendons." + I, tags=[BR]),
N("At the wrist the median nerve lies directly {{c1::dorsal::volar/dorsal}} to the palmaris longus tendon.", ["J2", "M1", "G1"],
  x="PL laceration at the wrist: look for a median nerve injury",
  a="The palmaris longus tendon is located in the middle of the volar wrist, and the median nerve is directly dorsal to this structure. In patients with palmaris longus lacerations at the level of the wrist, it is common to also find the median nerve to be injured." + I, tags=[BR]),
N("In the thumb, the {{c1::oblique}} pulley is the most important for preventing bowstringing.", ["R204", "M2"],
  j="Thumb pulleys: A1 and A2 pulleys are over the MCP joint and IP joint. Oblique pulley lies between A1 and A2 pulleys and is most important to prevent bowstringing." + JK, m=M_PUL),
N("The {{c1::A2 and A4}} pulleys are the most important for preventing flexor tendon bowstringing.", ["J6", "M2", "R204"],
  j="Annular pulleys (A1–A5): Odd numbers arise from volar plates of MCP joint, PIP joint, and DIP joint. Even numbers arise from periosteum of proximal and middle phalanges. A2 and A4 pulleys are most important to prevent bowstringing." .replace("–", "-") + JK,
  m="Of the different pulleys in the flexor system, which are the most important to preserve? Why? A2 and A4. Prevent bowstringing of the tendon overlying the proximal (A2) and middle (A4) phalanx." + MK),
N("Loss of the A2 pulley lets the flexor bowstring, {{c1::increasing::increasing/decreasing}} its moment arm and reducing PIP motion.", ["M2", "J6"],
  x="more power, less efficiency: more excursion needed per degree",
  a="Cutting the A2 pulley allows the tendon to migrate farther in a palmar direction, or “bowstring” away, from the axis of rotation. This yields an increase in the moment arm, a decrease in tendon excursion, and, ultimately, an increase in power, with the loss of efficiency. The range of motion is decreased as the flexor tendons can no longer flex the joint fully." + I, tags=[BR]),
# ---------------------------------------------------------------- intrinsics and extrinsics
N("The lumbricals arise from the {{c1::FDP tendons}} and insert into the {{c2::radial lateral band}} of the extensor mechanism.", ["J4", "M3", "T16"],
  x="origin and insertion both on tendon, not bone",
  a="The lumbrical muscles are intrinsic muscles of the hand. They arise from the flexor digitorum profundus tendon and insert into the radial lateral band of the extensor mechanism. Their origin and insertion both attach to muscle/tendon rather than bone, which makes them unique compared with other muscles, which typically originate from and insert into bone." + I,
  j="Lumbricals: Along with interossei, flex finger MCP joints and extend finger IP joints; arise from radial side of FDP." + JK,
  m="Origin of each lumbrical is on the radial side of FDP tendon in the palm." + MK, tags=[BR]),
N("The {{c1::dorsal}} interossei abduct the fingers, and the {{c2::palmar}} interossei adduct them.", ["T14", "T16"],
  x="DAB and PAD<br>abduction: away from the long finger",
  j="Dorsal and volar interossei: Volar interossei adduct fingers, dorsal interossei abduct fingers, ulnar nerve innervated. TIP: Think “dab with a pad”: dorsal interossei abduct, volar (palmar) interossei adduct." + JK,
  m="Interosseous muscles: Three palmar and four dorsal. Test for abduction/adduction of fingers (and to resistance). Palmar interossei adduct IF/RF/SF and dorsal interossei abduct IF/MF/RF/SF. Innervated by the ulnar nerve." + MK),
N("The hand has {{c1::four}} dorsal and {{c2::three}} palmar interossei.", ["T14", "T16"],
  m="Interosseous muscles: Three palmar and four dorsal. Palmar interossei adduct IF/RF/SF and dorsal interossei abduct IF/MF/RF/SF. Innervated by the ulnar nerve." + MK),
N("The intrinsic muscles provide about {{c1::53%}} of grip strength and {{c2::85%}} of pinch strength.", ["T16", "J4"],
  a="The intrinsic muscles are those with an origin and insertion within the hand and include the muscles of the thenar and hypothenar compartments, interossei, and lumbricals. They account for approximately 53% of grip strength and 85% of pinch strength." + I, tags=[BR]),
N("After complete extrinsic extensor laceration, the intrinsics can still extend the MCP joints only to {{c1::neutral}}.", ["J4", "G6"],
  x="extension beyond neutral: extrinsic extensors only",
  a="Extension of the interphalangeal joints (IP) and extension of the metacarpophalangeal joints (MCP) to the neutral position after an injury to the forearm extensor tendons is possible through the action of the lumbricals and dorsal interossei (intrinsic hand muscles). The extrinsic extensor tendons alone are responsible for extending the metacarpophalnageal joints beyond neutral." + I,
  j="The extrinsic finger extensors primarily extend the MCP joints. IP joint extension is mainly performed by the intrinsics." + JK, tags=[BR]),
N("The EDC tendon to the small finger is absent in {{c1::50%}} of the population.", ["G6", "M1", "JT1"],
  j="Fourth compartment, EDC: Extends MCP joints and, with intrinsic muscles, extends IP joints; EDC to small finger absent in 50% of population (Table 70.1)." + JK),
N("The {{c1::ECRB}} is the prime wrist extensor and inserts on the base of the {{c2::third}} metacarpal.", ["G6", "M1", "JT1", "T8"],
  x="ECRL: base of second metacarpal, primarily radial deviation",
  j="Second compartment: ECRL inserts on base of second metacarpal, primarily radial deviation of wrist and secondarily wrist extension; ECRB inserts on base of third metacarpal, prime wrist extensor (Table 70.1)." + JK),
N("The abductor digiti minimi arises from the {{c1::pisiform}}, whereas the FDM and ODM arise from the hook of hamate.", ["T15", "T16", "JT6"],
  j="Hypothenar muscles: ODM and FDM arise from the hook of hamate and flexor retinaculum; ADM arises from the pisiform bone (Table 70.6)." + JK),
# ---------------------------------------------------------------- exam
N("FDS function is tested by holding the other fingers in {{c1::extension}} and asking for {{c2::PIP}} flexion of the finger.", ["M6", "T6"],
  x="holding the other fingers extended blocks the FDP",
  j="Flexor digitorum superficialis (FDS): Test the function of each FDS individually by instructing patient to “bend the finger at the middle joint”. The examiner must block other fingers in extension." + JK1,
  m="FDS test: Lay the hand flat on table and palm up. Hold other fingers in extension (blocks FDP), test active flexion at each proximal interphalangeal joint (PIPJ). Also test against resistance." + MK, xt=X71),
N("FDP function is tested by holding the {{c1::PIP}} joint in extension and asking for active {{c2::DIP}} flexion.", ["M6", "T5"],
  j="Flexor digitorum profundus (FDP): Test FDP function by instructing patient to “bend the tip of the finger”. The examiner stabilizes the patient’s proximal interphalangeal (PIP) joint while the patient actively flexes distal interphalangeal (DIP) joint." + JK1,
  m="FDP test: PIPJ held in extension (pressure on middle phalanx), test active dorsal interphalangeal joint (DIPJ) flexion." + MK, xt=X71),
N("EPL function is tested with the palm flat on the table by asking the patient to {{c1::lift the thumb off the table}}.", ["M6", "T9"],
  j="Extensor pollicis longus (EPL): Test EPL function by placing hand flat on the table and instructing patient to “lift only the thumb off the table”." + JK1,
  m="EPL: Test: Check the ability to raise the thumb up with the hand prone and flat on table." + MK, xt=X71),
N("EIP and EDM are tested by independent extension of the {{c1::index}} or {{c1::small}} finger with the other fingers in a fist.", ["M6", "T10"],
  j="Test EIP function by instructing patient to “stick out the index finger with the others in a fist”. Test the function of EDM or EDQ by instructing patient to “stick out the small finger with the others in a fist”." + JK1,
  m="EIP, EDM: Test: Independent extension of the IF or SF with other fingers flexed." + MK, xt=X71),
N("{{c1::Finkelstein}} test, ulnar deviation of the wrist with the thumb grasped, detects de Quervain tenosynovitis of the {{c2::APL and EPB}}.", ["T23"],
  j="Finkelstein’s test: Determines the presence of de Quervain’s disease (tenosynovitis of APL and EPB tendons). Grasp the thumb and deviate the wrist ulnarly." + JK1, xt=X71),
N("Phalen maneuver holds the wrists in complete flexion for {{c1::1 minute}}, and paresthesias suggest carpal tunnel syndrome.", ["T25"],
  j="Phalen’s maneuver: Perform by positioning the wrists in complete flexion for 1 minute. Paresthesias in the hand constitute a positive test and suggest carpal tunnel syndrome." + JK1, xt=X71),
N("Durkan test applies direct median nerve compression at the {{c1::transverse carpal ligament}} for {{c2::30 seconds}}.", ["T26"],
  j="Durkan’s compression test: Perform by placing direct median nerve compression at the transverse carpal ligament for 30 seconds. Paresthesias in the hand constitute a positive test and suggest carpal tunnel syndrome." + JK1, xt=X71),
N("The {{c1::grind}} test, axial compression of the thumb with adduction or rotation, detects degenerative arthritis of the thumb.", ["T22"],
  j="Grind test: Test degenerative arthritis of the thumb metacarpophalangeal joint by compression and adduction, or by compression and rotation." + JK1, xt=X71),
N("Tenderness on deep palpation of the anatomic snuffbox suggests a {{c1::scaphoid}} fracture.", ["T21", "G3"],
  j="Tenderness in the snuffbox: Tenderness during deep palpation of the anatomic snuffbox (between the EPL and EPB, just distal to the radial styloid) suggests a possible scaphoid fracture." + JK1, xt=X71),
N("Quick sensory checks: index fingertip for the {{c1::median}}, small fingertip for the {{c1::ulnar}}, and dorsal first web space for the {{c1::radial}} nerve.", ["M5", "J8"],
  j=J_TIPS, m=M_QN),
N("Quick motor checks: the OK sign for the {{c1::median}}, crossing the fingers for the {{c1::ulnar}}, and thumbs up for the {{c1::radial}} nerve.", ["M6", "T12"],
  j=J_TIPS, m=M_QN),
# ---------------------------------------------------------------- vessels
N("At the wrist the ulnar artery lies {{c1::radial::radial/ulnar}} to the ulnar nerve.", ["J2", "M1"],
  x="ulnar to radial: FCU tendon, ulnar nerve, ulnar artery",
  j="Ulnar artery: Lies radial to ulnar nerve at wrist and through Guyon’s canal. Order of FCU tendon, ulnar nerve, and ulnar artery at the wrist in an ulnar to radial direction is tendon, nerve, and artery." + JK,
  a="At the level of the wrist, the ulnar nerve lies radial to the flexor carpi ulnaris tendon, and ulnar to the ulnar artery." + I),
N("In the palm the common digital arteries lie {{c1::volar::volar/dorsal}} to the nerves, and in the fingers the digital arteries lie {{c2::dorsal::volar/dorsal}} to them.", ["M4", "J1", "J7"],
  j="Common digital arteries lie volar to common digital nerves in the palm, then bifurcate at web space into radial and ulnar proper digital arteries, which lie dorsal to the proper digital nerves in fingers. Arteries are volar to nerves in palm, and dorsal to nerves in fingers." + JK,
  m="Relationship between paired arteries and nerves: In the palm: Arteries are volar to nerves. In the digits: Arteries are dorsal to nerves." + MK),
N("The superficial branch of the radial nerve runs with the {{c1::cephalic}} vein, and the dorsal cutaneous branch of the ulnar nerve with the {{c2::basilic}} vein.", ["J8", "M5"],
  j="The basilic and cephalic veins are surgical landmarks for important sensory nerves at the distal forearm and wrist. The dorsal cutaneous branch of the ulnar nerve runs with the basilic vein, and the superficial sensory branch of the radial nerve runs with the cephalic vein." + JK),
# ---------------------------------------------------------------- nerves
N("The ulnar nerve enters the forearm between the two heads of the {{c1::FCU}}.", ["T16"],
  j="Ulnar nerve: Passes through cubital tunnel at elbow, a common site for compression. Enters forearm between two heads of FCU. Lies under FCU in forearm and enters Guyon’s canal at the wrist." + JK,
  m="Ulnar nerve: Enters the forearm behind the medial epicondyle through the cubital tunnel under Osborne’s band/ligament; innervates FCU and ulnar two FDPs (RF and SF)." + MK,
  a="The ulnar nerve is the terminal branch of the medial cord of the brachial plexus. It enters the forearm between the two heads of the flexor carpi ulnaris (FCU)." + I, tags=[BR]),
N("The last muscle innervated by the ulnar nerve is the {{c1::adductor pollicis}}, tested by key pinch.", ["T16", "T13", "M6"],
  x="weakness: Froment sign",
  m="Deep branch: Innervates ADM, FDM, ODM, deep head of FPB, all interosseous muscles, ulnar lumbricals (2), and AdP (terminal branch). What is the last muscle innervated by the ulnar nerve? How is it tested? Adductor pollicus. Key pinch/Froment sign." + MK),
N("At the distal forearm the median nerve carries about {{c1::20%}} motor and {{c1::80%}} sensory fibers.", ["T17"],
  a="At the level of the distal forearm, the median nerve is a mixed nerve comprised of both motor (20%) and sensory (80%) fibers. The motor fibers become the thenar branch, which innervates the abductor pollicis brevis (AbPB), opponens pollicis (OP), and flexor pollicis brevis (FPB)." + I, tags=[BR]),
N("The terminal sensory branch of the {{c1::anterior interosseous}} nerve supplies the volar wrist capsule.", ["T17"],
  x="dorsal wrist capsule: terminal branch of the posterior interosseous nerve",
  j="Median nerve innervation: Volar wrist capsule (terminal branch of anterior interosseous nerve). Radial nerve innervation: Dorsal wrist capsule through terminal branch of posterior interosseous nerve." + JK1,
  m="Anterior interosseous nerve (AIN): Innervates (in order) FPL, PQ, radial two FDPs (IF and MF). Sensory to wrist capsule." + MK, xt=X71),
N("The radial nerve innervates the brachioradialis, ECRL, and ECRB {{c1::before::before/after}} it divides into the PIN and the superficial branch.", ["T18"],
  x="PIN injury: wrist extension preserved through the ECRL",
  j=J_RAD, m=M_RAD,
  a="Inability to extend the thumb and metacarpophalangeal joints generally suggests an injury to the radial nerve. Wrist extension can be preserved because of the preservation of the extensor carpi radialis longus muscle innervation." + I),
N("The posterior interosseous nerve passes between the heads of the {{c1::supinator}}, its first muscle.", ["T18"],
  j=J_RAD, m=M_RAD),
N("The superficial branch of the radial nerve emerges between the {{c1::brachioradialis}} and the {{c1::ECRL}} in the distal forearm.", ["J2", "T18"],
  x="IN-SERVICE: fascia pierced 8 to 9 cm proximal to the radial styloid; another rationale: 5 cm",
  j=J_RAD, m=M_RAD,
  a="The superficial branch of the radial nerve runs below the brachioradialis muscle in the mid-forearm, later becoming sub-fascial between the brachioradialis and extensor carpi radialis longus (ECRL) muscles. Approximately 8 to 9 cm proximal to the radial styloid, the superficial branch of the radial nerve (SBRN) becomes subcutaneous, piercing the fascia." + I +
    "<br>The sensory branch of the radial nerve arises between the brachioradialis and extensor carpi radialis brevis approximately 8 cm proximal to the styloid process of the radius. It pierces the fascia approximately 5 cm (3 fingerbreadths) proximal to the radial styloid." + I, tags=[BR]),
N("In the forearm, the radial nerve is approached between the {{c1::ECRB}} and the {{c1::EDC}}.", ["T18"], a=I_RN, tags=[BR]),
N("In the upper arm, the radial nerve lies between the {{c1::brachialis}} and the {{c1::triceps}}.", ["T18"], a=I_RN, tags=[BR]),
N("The superficial radial nerve supplies the dorsum of the thumb, index, and middle fingers up to the {{c1::PIP}} joints.", ["J8", "M5", "T19"],
  m=M_RAD, j="Radial nerve innervation: Radial three-fourths of the dorsum of hand. Dorsum of thumb. Dorsum of index finger to PIP joint. Dorsum of middle finger to PIP joint. Dorsoradial half of ring finger to PIP joint." + JK1, xt=X71),
N("The lateral antebrachial cutaneous nerve is the sensory continuation of the {{c1::musculocutaneous}} nerve.", ["J8", "M5"],
  x="overlaps the superficial radial nerve at the radial wrist",
  j="Lateral antebrachial cutaneous nerve (continuation of myocutaneous nerve) has overlapping innervation with radial nerve at radial aspect of wrist." + JK,
  a="The musculocutaneous nerve also provides sensory axons to the lateral brachial and lateral antebrachial cutaneous nerves. Patients with transection of this nerve would be insensate on the lateral arm and the radial side of the forearm." + I),
N("An ulnar nerve block at the wrist needs a {{c1::dorsal}} injection to block the dorsal sensory branch.", ["J8", "M5"],
  m="Ulnar nerve block: Place the needle just proximal to the ulnar styloid; enter behind the FCU tendon with the needle directed from ulnar to radial in the coronal plane. Once needle is just beyond FCU, inject anesthetic (3 to 5 cc). Must inject dorsally on the wrist to get dorsal sensory branch." + MK,
  a="The dorsal cutaneous branch of the ulnar nerve branches proximal to the wrist crease and travels dorsally to innervate the ulnar aspect of the dorsum of the hand. It can be blocked as it crosses the region of the ulnar styloid." + I),
# ---------------------------------------------------------------- joints and wrist
N("Normally the capitate is collinear with the {{c1::lunate}} and the third metacarpal.", ["T2"],
  m="Normal alignment: The capitate is collinear with the lunate and the third metacarpal." + MK),
N("The {{c1::scapholunate}} ligament is the most commonly injured wrist ligament.", ["G945", "T2"],
  j="TIP: The scapholunate is the most commonly injured wrist ligament. This interosseous intrinsic ligament connects the scaphoid and lunate." + JK),
N("The central {{c1::80%}} of the TFCC is avascular, with poor healing potential.", ["G4"],
  j="Triangular fibrocartilage complex (TFCC) is primary stabilizer of DRUJ. Consists of articular disc, dorsal and palmar radioulnar ligaments, ulnocarpal ligaments, and ECU tendon sub-sheath. Originates from radius, attaches to fovea and base of ulnar styloid, and transmits 20% of load across wrist. Central 80% of TFCC is avascular; poor healing potential in central portion." + JK),
N("The TFCC transmits {{c1::20%}} of the load across the wrist.", ["G4"],
  j="Triangular fibrocartilage complex (TFCC) is primary stabilizer of DRUJ. Originates from radius, attaches to fovea and base of ulnar styloid, and transmits 20% of load across wrist." + JK),
N("The ring and small finger CMC joints have {{c1::20}} and {{c2::30}} degrees of flexion and extension.", ["T2"],
  x="index and long CMC joints: little mobility",
  j="CMC joints: Index and long finger CMC joints have little mobility. Ring and small finger CMC joints have 20–30 degrees of flexion/extension, respectively.".replace("–", "-") + JK),
# ---------------------------------------------------------------- tourniquet
N("Arm tourniquet pressure is set {{c1::125 to 150 mm Hg}} above systolic pressure.", ["GENTQ"], x="usually 230 to 250 mm Hg", m=M_TQ, tags=[GENT]),
N("Continuous tourniquet time is limited to {{c1::2 hours}}.", ["GENTQ"], m=M_TQ, tags=[GENT]),
N("During tourniquet use, blood flow is restored for {{c1::5 minutes}} for every 30 minutes of ischemia.", ["GENTQ"], x="deflate for 20 minutes every 2 hours", m=M_TQ, tags=[GENT]),
N("{{c1::Nerves}} are the tissue most vulnerable to tourniquet pressure and hypoxia.", ["GENTQ"], m=M_TQ, tags=[GENT]),
]

# ---------------------------------------------------------------- additive updates to existing notes
def A(guid, **kw):
    if guid in OCT5:   # an Oct 5 card is a NEW row of this plan: add to the card itself, not as an update
        c = OCT5[guid]
        c["tags"] = list(dict.fromkeys(c.get("tags", []) + kw.pop("tags_add", [])))
        for k, v in kw.items(): c[k] = (c[k] + "<br>" if c.get(k) else "") + v
        return
    d = UPD.setdefault(guid, {}); a = d.setdefault("add", {})
    for k in ("tags_add",):
        if k in kw: d[k] = list(dict.fromkeys(d.get(k, []) + kw.pop(k)))
    for k, v in kw.items(): a[k] = (a[k] + "<br>" if a.get(k) else "") + v
A("ObAcPHGcMD", m="PL: Palmaris longus (absent in 15% of people)." + MK, a="The palmaris longus tendon is absent in 20% of patients." + I, x="IN-SERVICE: absent in 20%")
A("qA1Gp4HsqP", m="Carpal tunnel contains median nerve and nine tendons: FDP(4), FDS(4), and FPL." + MK)
A("YexOeXN0Z9", m="FDS: Muscle bellies are innervated by median nerve and divide in forearm: Less power, but better independent function than FDP (note: 15% of people do not have independent FDS to SF because FDS to ring and small fingers may be conjoined)." + MK,
  x="[GRABB: FDS to small finger absent in up to 50%; MICHIGAN: no independent small finger FDS in 15%]")
A("2Gj1ujVeKE", m="FDS splits into radial and ulnar slips prior to inserting into the volar base of the middle phalanx. FDP passes between the two FDS slips, also known as “Camper’s chiasm”." + MK)
A("72XS5RAnR6", m=M_PUL)
A("gacBAAejC6", j="Flexor tendon sheath: From metacarpal heads to distal phalanges, flexor tendons lie within a tight fibro-osseous sheath lined with synovium that functions as a pulley system." + JK)
A("SKGLbOupL9", m="Junctura tendinae: Interconnect tendons on back of the hand. May mask an extensor tendon rupture, as pull from another finger can be transmitted via juncturae to the distal extensor tendon of the injured finger." + MK,
  a="Juncturae tendinum are tendon-like bands that connect the long, ring, and little finger extensor digitorum communis tendons. If the long finger extensor tendon is lacerated proximal to the attachment of the juncturae tendinum between the long and ring fingers, the ring finger extensor digitorum communis tendon will apply extension force to the distal long finger extensor tendon via the juncturae tendinum and produce metacarpophalangeal (MCP) extension." + I, tags_add=[BR])
A("l5mWTa69s2", m="Dorsal wrist compartments (listed radial to ulnar): 1: APL, EPB; 2: ECRL, ECRB; 3: EPL (which then hooks around Lister tubercle to reach the thumb); 4: EDC, EIP; 5: EDM; 6: ECU." + MK)
A("eJXsIUysdv", m="EIP, EDM: These tendons are ulnar to their accompanying EDC tendons." + MK)
A("Dy4ei0v8KM", m="The extensor hood divides into three components over the proximal phalanx: Central slip inserts on the base of the middle phalanx for PIPJ extension. Two lateral bands continue distally and fuse, inserting on the base of the distal phalanx (terminal tendon) for DIPJ extension." + MK,
  a="The central slip of the extensor mechanism is the terminal direct extension of the extrinsic extensor tendon (extensor digitorum communis and extensor digiti quinti) and is the primary extensor of the proximal interphalangeal (PIP) joint." + I, tags_add=[BR])
A("jisefOYQcS", m="The lumbrical and interosseous tendons join the hood laterally to add MPJ flexion and provide IPJ extension." + MK,
  a="In general, the intrinsic muscles produce metacarpophalangeal joint flexion and interphalangeal joint extension, which occurs because the tendons of lumbrical and interosseous muscles are volar to the metacarpophalangeal axis of rotation but dorsal to the interphalangeal axis of rotation." + I, tags_add=[BR])
A("A17A1HR3fl", m="Lumbricals are innervated by the same nerve as the FDP they originate from: IF/MF by median and RF/SF ulnar." + MK)
A("YW5pwFFzoA", j="TIP: The median nerve innervates the “LOAF” muscles: lateral (radial) two lumbricals, opponens pollicis, abductor pollicis brevis, flexor pollicis brevis (superficial head). All other intrinsic hand muscles are ulnar nerve innervated." + JK)
A("mI97b3Jr5M", m="Radial artery supplies the deep palmar arch, which gives off princeps pollicis which branches to proper digital artery to the thumb and radialis indices to index finger. Ulnar artery supplies the superficial palmar arch, which provides the common digital arteries and individual branch to ulnar side of small finger." + MK)
A("furQY3Ifni", m="Radial artery supplies the deep palmar arch, which gives off princeps pollicis which branches to proper digital artery to the thumb and radialis indices to index finger." + MK)
A("FXeyiSuLKs", m="“Kaplan’s cardinal line” is a line drawn across the palm from the first web space to the hook of the hamate, indicating approximate location of the superficial palmar arch. Deep arch is 1 cm proximal." + MK)
A("yAmH7dSAPB", m="“Kaplan’s cardinal line” is a line drawn across the palm from the first web space to the hook of the hamate, indicating approximate location of the superficial palmar arch. Deep arch is 1 cm proximal." + MK)
A("iYkyhTqIB7", m="Venous drainage: Dorsal (subcutaneous) venous network and palmar venous arch. Drain to cephalic vein (originates radially) and basilic vein (originates on the dorsoulnar aspect of the hand)." + MK)
A("9QlOH8ar7I", m=M_RAD, a="The radial nerve innervates the wrist extensors, extensor carpi radialis longus (ECRL) and extensor carpi radialis brevis (ECRB); the thumb extensors, extensor pollicis longus (EPL) and extensor pollicis brevis (EPB); and the finger extensors, extensor digitorum communis (EDC)." + I, tags_add=[BR])
A("63McpAMKUH", j="All extrinsic extensors are innervated by radial nerve." + JK)
A("RfbDcLHs7d", m="Ulnar nerve deep branch: Innervates ADM, FDM, ODM, deep head of FPB, all interosseous muscles, ulnar lumbricals (2), and AdP (terminal branch)." + MK,
  a="The deep motor branch innervates the hypothenar muscles (abductor digiti minimi, opponens digiti minimi, and flexor digiti minimi), as well as the lumbricals to the ring/small fingers, dorsal and palmar interossei, flexor pollicis brevis (deep head), palmaris brevis, and adductor pollicis. The superficial sensory branch in the palm innervates the small finger and the ulnar aspect of the ring finger." + I, tags_add=[BR])
A("RK95gHyohZ", m="Remainder of median nerve runs between FDS and FDP. Gives palmar cutaneous (sensory) branch ~5 cm proximal to the wrist, then enters the carpal tunnel." + MK)
A("pKPAxoyQbM", m="Median nerve sensory: Digital nerves (thumb, IF, MF, and radial RF)." + MK)
A("uIAFBChFAB", m="Ulnar nerve travels under FCU to the wrist, gives off dorsal sensory branch ~6 to 8 cm proximal to ulnar head, providing sensation to the dorsum of SF and ulnar RF. Then enters Guyon’s canal and branches again." + MK)
A("1GpWONpBJb", m="Martin–Gruber anastomosis: An anatomic variant in which the median nerve crosses over to contribute to the ulnar nerve. The two most common variations are median nerve in the proximal forearm contributing to the ulnar nerve in the distal forearm, and AIN contributing to the ulnar nerve.".replace("–", "-") + MK)
A("Y2LV6WwF3P", m="Riche–Cannieu anastomosis: More distal, ulnar fibers contribute to the median nerve branches in the palm.".replace("–", "-") + MK)
A("kB6UOJvOam", a="Guyon canal, also known as ulnar canal and ulnar tunnel, allows passage of the ulna nerve and artery into the hand. It is a semi-rigid fibrosseous longitudinal tunnel, approximately 4 cm in length, beginning at the proximal edge of the transverse carpal ligament and ending at the hypothenar aponeurotic arch. The roof comprises the volar carpal ligament. The medial wall is the pisiform and pisohamate ligament. The lateral wall is the hook of the hamate. The floor is the flexor retinaculum and hypothenar muscles." + I, tags_add=[BR])
A("qH4w8BN7Vh", m="AdP: Test for key pinch (thumb to side of IF) by having the patient hold a piece of paper deep in the web space and resist the paper from being pulled away; if FPL takes over (DIPJ flexes), this is a positive “Froment’s sign” and implies AdP function is absent or diminished (compare to the opposite side)." + MK)
A("ebqZ6TVkiv", a="The only intrinsic muscle innervated by the median nerve (recurrent branch) that can be reliably tested separately from the ulnar intrinsic muscles is the abductor pollicis brevis." + I)
A("KGnoLOWzNo", a="With this injury, the patient would be able to flex the elbow with the forearm in a pronated position using the brachioradialis, which is innervated by the radial nerve." + I)
A("o+Kg1JmRJt", m="Radial nerve block: Must block a wide area. Start proximal to the radial styloid and inject the subcutaneous tissue. Extend the field block volar and dorsal around the distal forearm." + MK,
  a="The superficial radial nerve divides into several branches in the region of the radial styloid and can be blocked by subcutaneous infiltration over the radial styloid proximal to the anatomical snuffbox." + I)
A("4HwCfP6kHs", m="Ulnar nerve block: Place the needle just proximal to the ulnar styloid; enter behind the FCU tendon with the needle directed from ulnar to radial in the coronal plane." + MK)
A("S75WE9ogw8", m="Median nerve block: Needle at distal wrist crease between PL and FCR; enter at 45 degree angle to the forearm; often a “pop” is felt when deep fascia is penetrated." + MK)
A("qIUmCoOKYY", a="Just proximal to the elbow, at the medial epicondyle, there is a constant relationship of the median nerve, brachial artery, and the biceps tendon. From medial to lateral, the mnemonic, MAT, describes the relationship (Median nerve, brachial Artery, and biceps Tendon)." + I)
A("wf3CevTa+G", m="Median nerve: Enters forearm lateral to the brachial artery, emerging between the heads of the PT; innervates the PT, FCR, FDS, and PL." + MK,
  a="The nerve enters the forearm between the superficial (humeral) and deep (ulnar) heads of the pronator teres muscle." + I)
A("mckt2Mtp30", a="After coursing into the carpal tunnel, these median nerve motor fibers leave the median nerve volar and radial to the sensory fibers of the median nerve through a variety of branching patterns." + I)
A("y0t2BIyDKi", m="Incisions on the hand: When planning incisions, avoid crossing flexion creases at a right angle. Bruner incisions: Incisions on the flexor surface that diagonally connect mid-axial point to mid-axial point." + MK)
A("PZGms98Y5O", m="Gilula’s lines: Arcs formed by the outlines of the carpal bones, seen on AP radiographs of the wrist. The proximal row forms the proximal arc, and the proximal edge of the distal row forms the distal arc. The arcs should be smooth and continuous." + MK)
A("atOGAlW8RQ", m="Conceptually, the radius rotates around the fixed ulna at the wrist, sliding distally with pronation." + MK)
A("tFkJqSQ83n", a="The intrinsic tightness test (i.e. Bunnell test) requires one to assess passive PIP joint flexion with the MCP joint extended. This is compared with passive PIP joint flexion with the MCP joint in flexion which assesses for extrinsic tightness." + I, tags_add=[BR])

# ---------------------------------------------------------------- retype the paraphrased tables in place (resource fields only)
_con = upd.ro()
_ST = _json.load(open(os.path.expanduser("~/mnt/Anki/_ClaudeProject/work/state_ch078.json")))
def _retab(guid, cap_num, new_html, count=1):
    "replace the old `<b>Table N.` ... </table> block(s) on a note with the book's table (read from the pre-chapter state on a rebuild)"
    F = (_ST[guid][0] if guid in _ST else _con.execute("select flds from notes where guid=?", (guid,)).fetchone()[0]).split("\x1f")
    for k, ix in upd.FIDX.items():
        i = F[ix].find(f"<b>Table {cap_num}.")
        if i < 0: continue
        j = i
        for _ in range(count): j = F[ix].index("</table>", j) + len("</table>")
        UPD.setdefault(guid, {}).setdefault("sub", {})[k] = (F[ix][i:j], new_html)
        return
    raise AssertionError((guid, cap_num))
_retab("HZKRGeGcfC", "78.1", GT1 + "<br>" + GT2, count=2)
for _g in ("bOQT2ex3Lp", "qH4w8BN7Vh"): _retab(_g, "78.2", GT2)
for _g in ("3y2iSHscQp", "DBPb42W941"): _retab(_g, "78.3", GT3)
for _g in ("l5mWTa69s2", "0NE/xLssBx", "Jfm0BbvbzB", "UGCGhfJDSJ"): _retab(_g, "70.1", JT70_1)
_con.close()

_k("NV41", "a", "Neligan V6 Figure 4.1. Brachial plexus anatomy.", "Neligan_V6_chV6-4_fig4.1.png", 550)
DUP_OK += ["The EDC tendon to the small finger is absent in 50% of the population.", "The terminal sensory branch of the anterior interosseous nerve supplies the volar wrist capsule."]
# ---------------------------------------------------------------- figures and tables on the existing chapter notes (pass 1: Grabb, Janis, Michigan)
ASSIGN = {
 "wWaLA6iAFu": ["G1"], "zBOArBONjw": ["G1", "T18"], "dy5Cc2sN62": ["G1", "JT2", "T17"], "6hlwxlJBzm": ["G1", "M1", "J2", "JT2"],
 "S75WE9ogw8": ["M1", "J2", "G1"], "4HwCfP6kHs": ["M1", "J2", "J8"], "ObAcPHGcMD": ["G1", "JT2"], "jOTNHqj8DT": ["T1"],
 "25YJGBy8OD": ["G2", "T1", "M1"], "bC5DjEOCi4": ["G2", "T2"], "O2v6RgCRet": ["G2", "T2"], "SuBQyh2WAX": ["G2", "M1", "J2"],
 "OW2VJLyV9E": ["G2", "T16"], "yAmH7dSAPB": ["G2", "J7"], "FXeyiSuLKs": ["G2", "J7"], "CbmTV6NAZr": ["G2", "T1", "J6", "M2"],
 "KY6aIUwhOS": ["T1", "J6", "M2"], "r3B0t05GnP": ["T1", "M4"], "pBQINIdSBj": ["G2", "G3"], "Baxkysyjpc": ["G2", "J2", "M1", "JT1"],
 "3nUjqoX9nU": ["G2", "M1", "J2", "JT1"], "ESRCyNOaeq": ["G3", "M1", "J2", "JT1"], "UV5yqrATou": ["G3", "T21"], "nN8DamBWxC": ["G3", "T21", "T2"],
 "4AK0QFH05a": ["G3"], "o8M7nZO3BA": ["G3", "J7"], "DrRTvopBBb": ["G6", "M1", "JT1", "T11"], "guVe0hcMAC": ["G4"], "M1fgcSBMAd": ["G4"],
 "yXqBBTrycq": ["G4"], "atOGAlW8RQ": ["T3"], "EAKb0HcYR9": ["T3"], "PZGms98Y5O": ["G5"], "jaK6bJGLVn": ["G5"],
 "J8V81ChR7E": ["G945"], "JJWeZJ2llv": ["T2"], "WB3MFqcrKO": ["T2"], "L29VWXvhRD": ["T3", "T12"], "o1uyOTo7Ab": ["T3"],
 "ybSmHdpVhp": ["T2"], "OeNG6MjrDG": ["T2"], "ExrhbA0NwZ": ["T2"], "63McpAMKUH": ["G6", "T18"], "v6oXKPfEHP": ["G1", "T18"],
 "l5mWTa69s2": ["G6", "M1", "J2", "JT1"], "2FAC4VpzD0": ["G6", "M1"], "3lrHmwZA5b": ["G6", "T10", "JT1"], "eJXsIUysdv": ["G6", "M1", "J2", "JT1"],
 "SKGLbOupL9": ["G6"], "ZLr4XE6tfK": ["G6", "T7", "T9", "JT1"], "Dy4ei0v8KM": ["J4", "M3"], "jisefOYQcS": ["J4", "M3"],
 "0BB3m8fAeq": ["M1", "J2", "JT2"], "qA1Gp4HsqP": ["M1", "J2", "G7"], "ajDBVqzCCk": ["G7", "JT4", "T17"], "rBULxLTAoa": ["T17", "T16", "JT2", "JT3", "JT4"],
 "YexOeXN0Z9": ["G7", "M6", "JT3"], "2Gj1ujVeKE": ["G7", "JT4"], "gacBAAejC6": ["J6", "M2"], "72XS5RAnR6": ["J6", "M2"],
 "UCmktuYhld": ["T14", "T16"], "A17A1HR3fl": ["T16", "T17", "J4"], "YW5pwFFzoA": ["T17", "T16", "JT5"], "iBNlFUXGVQ": ["J7"],
 "mI97b3Jr5M": ["J7"], "KZdKAxmYN6": ["J7", "T20"], "1qZ0FrNy4A": ["J7"], "furQY3Ifni": ["J7"], "zkd4oZv2iP": ["T19"],
 "LOKctoeRFr": ["T17", "T16"], "9QlOH8ar7I": ["T18", "J8", "M5"], "RfbDcLHs7d": ["T16"], "RK95gHyohZ": ["T17", "J2"],
 "pKPAxoyQbM": ["J8", "M5", "T17"], "uIAFBChFAB": ["T16", "J8"], "MUJXBnV6jS": ["T19", "T16"], "FlVIwUyLB1": ["T16", "T12", "JT5"],
 "1GpWONpBJb": ["T16", "T17"], "Y2LV6WwF3P": ["T17", "T16"], "kB6UOJvOam": ["G2", "M1"], "HZKRGeGcfC": ["J8", "M5", "GT1", "GT2"],
 "bOQT2ex3Lp": ["J8", "GT2"], "qH4w8BN7Vh": ["T13", "M6", "T16", "GT2"], "qIUmCoOKYY": ["T17"], "wf3CevTa+G": ["T17"],
 "mckt2Mtp30": ["T17", "J2"], "rWm7YSdJxf": ["T16", "M1"], "KGnoLOWzNo": ["T18"], "ebqZ6TVkiv": ["T12", "T17", "JT5"],
 "o+Kg1JmRJt": ["G3", "J8", "M5"], "/T2CxlmIqB": ["T2"], "4MGA+ocRM/": ["T2"], "PFl+JextL4": ["J6", "M2"],
 "3y2iSHscQp": ["GT3"], "DBPb42W941": ["GT3"],
 # other chapters' notes that carry the retyped tables, or whose fact these figures show
 "0NE/xLssBx": ["JT1"], "Jfm0BbvbzB": ["JT1"], "UGCGhfJDSJ": ["JT1"], "tFkJqSQ83n": [], "V2MY22QoCi": ["NV41"], "mh7MU887JV": ["NV41"], "j-5X2nHRbA": ["T20"],
}
figrun.apply(78, NEW, UPD, K, ASSIGN, strict=False)

FIGSCOPE = ["grabb 78", "janis 70", "janis 71", "michigan 38"]
TBLSCOPE = list(FIGSCOPE)
FIGSKIP = {"janis3:71:71.4": "caption only: the PDF has no image for Figure 71.4 (the thumb panels on that page belong to Figure 71.3)"}
NOTES += [
 "2026-10-23 run 2 pass 1. Baseline reset: work/state_ch078.json now holds the user's copy (Oct 23) of the 13 notes the Oct 5 plan updated; the Oct 5 state is kept as state_ch078_2026-10-05.json. The 11 Oct 5 NEW cards are rebuilt from the user's copy.",
 "Grabb Tables 78.1 to 78.3 and Janis Table 70.1 were on notes as paraphrased versions (rows condensed, the rule of 2s and the MRI T1/T2 rows missing from 78.3, the Janis compartment table cut to two columns). Retyped from the page images and replaced in place on every note that carried them, including three notes of other chapters (0NE/xLssBx, Jfm0BbvbzB, UGCGhfJDSJ).",
 "Janis prints the same caption, “Test for flexor digitorum profundus myotendinous function”, under Figures 71.5 and 71.6; the text cites Figure 71.6 for the FDS test and the drawing shows the FDS test. Captions kept as printed.",
 "Janis Figure 70.3 caption says the thumb has only two zones; the drawing shows five (TI to TV). The caption was cut after its first sentence.",
 "Michigan 38 places A4 over the distal phalanx in the pulley list and over the middle phalanx in its own question; the card quotes the question.",
 "In-service rationales disagree on where the superficial radial nerve pierces the fascia (8 to 9 cm vs 5 cm proximal to the radial styloid); recorded in Extra, not carded as a number.",
 "EDC to the small finger (new) and FDS to the small finger (YexOeXN0Z9) are different tendons; the AIN card (volar capsule) and qpMvJ2fSU1 (PIN in the fourth compartment floor) test different nerves: both stems are in DUP_OK.",
 "Not carded here (belong to Grabb 82, compression neuropathies, which has no card set): pronator teres sparing in AIN syndrome, Osborne band, arcade of Struthers, anconeus epitrochlearis, AIN take-off distance. Midaxial incision marking (Michigan) not carded: no figure shows it.",
 "Held for later passes, where Neligan and Primus Manus figures show the fact: MRI T1/T2 signal, extrinsic tightness test, MCP vs PIP volar plate attachments, IP splinting in extension, volar vs dorsal extrinsic ligaments, vincular supply, dorsal carpal arch, thumb dorsal blood supply.",
 "Grind test card: Janis names the thumb metacarpophalangeal joint as the joint tested (text and Figure 71.22 caption); the card states only degenerative thumb arthritis.",
]
