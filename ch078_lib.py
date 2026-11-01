# ch 78 update run 2 (2026-10-23): figure and table library. Exec'd by ch078_r2.py.
TB = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
def _row(cells, th=False):
    tg = "th" if th else "td"
    return "<tr>" + "".join(f"<{tg}>{c}</{tg}>" for c in cells) + "</tr>"
def _tbl(cap, head, rows, foot=""):
    return f"<b>{cap}</b><br>" + TB + _row(head, True) + "".join(_row(r) for r in rows) + "</table>" + (f"<br>{foot}" if foot else "")
NB = "&nbsp;&nbsp;"
JT70_1 = _tbl("Table 70.1. Muscles of the dorsal wrist compartments.", ["Compartment", "Muscle", "Insertion", "Action"], [
    ["First", "APL", "Base of first metacarpal", "Extensor of first metacarpal and aids in abduction of thumb"],
    ["", "EPB", "Base of proximal phalanx of thumb", "Combines with EPL to extend thumb IP joint"],
    ["Second", "ECRL", "Base of second metacarpal", "Primarily radial deviation of wrist and secondarily wrist extension"],
    ["", "ECRB", "Base of third metacarpal", "Prime wrist extensor"],
    ["Third", "EPL", "Passes around Lister’s tubercle of radius and inserts on distal phalanx of thumb", "Extends thumb IP joint"],
    ["Fourth", "EDC", "No direct bony attachment to proximal phalanx (see Extensor mechanism below)", "Extends MCP joints and, with intrinsic muscles, extends IP joints<br>EDC to small finger absent in 50% of population"],
    ["", "EIP", "Tendon lies ulnar to EDC tendon; functionally independent", "Extends index finger while others are flexed"],
    ["Fifth", "EDM", "Tendon lies ulnar to EDC tendon", "Prime extensor of fifth MCP joint, allows independent small finger extension<br>Abducts small finger"],
    ["Sixth", "ECU", "Inserts on base of fifth metacarpal", "Primarily ulnar deviation of wrist<br>Secondarily wrist extension"]],
    "APL, Abductor pollicis longus; ECRB, extensor carpi radialis brevis; ECRL, extensor carpi radialis longus; ECU, extensor carpi ulnaris; EDC, extensor digiti communis; EDM, extensor digiti minimi; EIP, extensor indicis proprius; EPB, extensor pollicis brevis; EPL, extensor pollicis longus; IP, interphalangeal; MCP, metacarpophalangeal.")
JT70_2 = _tbl("Table 70.2. Superficial muscles of forearm.", ["Muscle", "Insertion", "Action", "Innervation"], [
    ["PT", "Midlateral radius", "Pronates forearm, wrist, hand", "Median nerve"],
    ["FCR", "Base of third metacarpal", "Prime wrist flexor", "Median nerve"],
    ["PL", "Attaches to volar aponeurosis", "Ancillary wrist flexor<br>Absent in 10-15%<br>Expendable as tendon graft", "Median nerve"],
    ["FCU", "Pisiform and base of fifth metacarpal, and variably on fourth metacarpal and hook of hamate", "Primarily ulnar deviator of wrist", "Ulnar nerve"]],
    "FCR, Flexor carpi radialis; FCU, flexor carpi ulnaris; PL, palmaris longus; PT, pronator teres.")
JT70_3 = _tbl("Table 70.3. Intermediate muscles of forearm.", ["Muscle", "Insertion", "Action", "Innervation"], [
    ["FDS", "Four tendons to index, long, ring, and small fingers<br>Splits into radial and ulnar bands and passes dorsal to FDP tendon in finger, inserts on middle phalanx", "Flexes PIP joint", "Median nerve"]],
    "FDS, Flexor digitorum superficial; PIP, proximal interphalangeal; RDP.")
JT70_4 = _tbl("Table 70.4. Deep muscles of forearm.", ["Muscle", "Insertion", "Action", "Innervation"], [
    ["FDP", "Distal phalanx after passing through Camper’s chiasm (decussation of flexor digitorum superficialis)", "Flexes DIP joints, fingers", "Median nerve (radial half)<br>Ulnar nerve (ulnar half)"],
    ["FPL", "Distal phalanx of thumb", "Flexes DIP joints, thumb", "Median nerve"]],
    "DIP, Distal interphalangeal; FDP, flexor digitorum profundus; FPL, flexor pollicis longus.")
JT70_5 = ("<b>Table 70.5. Radial and ulnar group thenar muscles.</b><br>" + TB + '<tr><th colspan="4">Radial Group Thenar Muscles</th></tr>' + _row(["Muscle", "Origin", "Insertion", "Action"], True) +
    _row(["APB", "Flexor retinaculum and tubercles of scaphoid and trapezium", "Lateral side of base of proximal phalanx of thumb", "Volar abductions, slight metacarpophalangeal flexion and interphalangeal extension"]) +
    _row(["OP", "Flexor retinaculum and tubercle of trapezium", "Lateral side of first metacarpal bone", "Rotates thumb pinch with index finger"]) +
    _row(["FPB, superficial portion", "Flexor retinaculum and tubercle trapezium", "Medial side of base of proximal phalanx of thumb", "Flexes and stabilizes MCP joint"]) +
    '<tr><th colspan="4">Ulnar Group Thenar Muscles</th></tr>' + _row(["Muscle", "Origin", "Insertion", "Action"], True) +
    _row(["AP", "Oblique head: Bases of second and third metacarpals, capitates, and adjacent carpal bones<br>Transverse head: Anterior surface of body of third metacarpal bone", "Lateral side of base of proximal phalanx of thumb", "Adducts thumb and flexes MCP joint"]) +
    _row(["FPB, deep portion", "Flexor retinaculum and tubercle and trapezium", "Medial side of base of proximal phalanx of thumb<br>Flexes MCP joint", "Flexes MCP joint"]) + "</table>" +
    "<br>AP, abductor pollicis; APB, Abductor pollicis brevis; FPB, flexor pollicis brevis; MCP, metacarpophalangeal; OP, opponens pollicis.")
JT70_6 = _tbl("Table 70.6. Hypothenar muscles.", ["Muscle", "Origin", "Insertion", "Action"], [
    ["ODM", "Hook of hamate and flexor retinaculum", "Medial border of fifth metacarpal", "Rolls fifth metacarpal toward thumb<br>Flexes fourth and fifth metacarpal joints for better thumb opposition"],
    ["FDM", "Hook of hamate and flexor retinaculum", "Medial side of base of proximal phalanx of small finger", "Flexes MCP joint"],
    ["ADM", "Pisiform bone", "Medial side of base of proximal phalanx of small finger", "Abducts small finger<br>Flexes fifth MCP joint<br>Extends IP joints when MCP joint is stabilized"],
    ["PB", "Flexor retinaculum and volar aponeurosis", "Skin on medial side of palm", "Pulls skin to help cup palm<br>Rudimentary muscle<br>Occasionally absent"]],
    "ADM, Adductor digiti minimi; FDM, flexor digiti minimi; IP, interphalangeal; MCP, metacarpophalangeal; ODM, opponens digiti minimi; PB, palmaris brevis.")
GT1 = _tbl("Table 78.1. Elements of a hand history.", ["History Component", "Data Collected"], [
    ["History of present illness", "Time of onset of symptoms<br>Mechanism of injury or inciting event or nature of repetitive trauma<br>Type of trauma—blunt, sharp, mechanism, hand position, contamination; estimated amount of force/energy involved<br>Duration of symptoms; continual or intermittent<br>Severity of symptoms<br>Factors that worsen and/or improve the symptoms; cold intolerance<br>History of infection<br>Care to date"],
    ["General demands on the hand", "Hand dominance<br>Occupation, hobbies<br>Activity status, walking aids<br>Social status"],
    ["Medical history", "Nicotine use<br>Chronic disease—autoimmune, diabetes"],
    ["Surgical history and prior treatments", "Prior hand trauma and outcomes<br>Prior surgical interventions and outcomes—remaining hardware"],
    ["Family history", "Dupuytren contracture<br>Lipomas<br>Congenital conditions"],
    ["Medications/allergies", "Anticoagulation<br>Immunosuppressants<br>Nonsteroidal anti-inflammatory agents<br>Steroids<br>Opioids"]])
GT2 = _tbl("Table 78.2. Physical examination of the hand.", ["Physical Examination", "Finding"], [
    ["Soft-tissue appearance", "General<br>Gross deformity<br>Cascade<br>Congenital anomalies<br>Wounds—dimension, location, contamination, or presence of foreign body<br>Rashes<br>Nail deformities<br>Masses<br>Contractures vs posturing<br>Symmetry"],
    ["Vascular", "Skin color and temperature<br>Atrophic skin changes<br>Allen test<br>Capillary refill"],
    ["Motor", "Flexor and extensor tendon function including forearm musculature<br>Thenar and hypothenar muscle function or atrophy<br>Intrinsic muscle function or atrophy"],
    ["Sensory", "Subjective numbness, comparison for symmetry<br>Provocative nerve tests (eg, Tinel sign, Phalen sign)<br>Two-point discrimination"],
    ["Joint range of motion", "Arc of rotation<br>Distal interphalangeal, proximal interphalangeal, metacarpophalangeal<br>Wrist, forearm rotation<br>Elbow<br>Joint stability"],
    ["Bone", "Angulation/rotational deformity<br>Pain or instability<br>Prominences"]])
GT3 = _tbl("Table 78.3. Imaging modalities for use in the hand.", ["Imaging Modality", "Evaluation"], [
    ["Plain radiographs<br>Most common, most useful, most cost-effective imaging modality", "Good for assessing fractures, dislocations, arthritic changes<br>Rule of 2s:<br>" + NB + "Two views minimum<br>" + NB + "Joint above and below level of injury<br>" + NB + "Injured and contralateral side<br>" + NB + "Before and after treatment<br>Special views (eg, carpal tunnel view, scaphoid view)<br>Instability series<br>Evaluation of the image—quality of the radiographs, alignment of the skeleton"],
    ["Computed tomography", "Provides improved bony detail<br>Good for assessing<br>" + NB + "Bone tumors<br>" + NB + "Fracture healing<br>" + NB + "Carpal or fracture alignment"],
    ["Magnetic resonance imaging<br>Not to be used as a screening test, only in order to evaluate a suspected diagnosis", "Provides improved soft-tissue detail—ligaments, cartilage, muscle<br>Good for assessing possible bony avascular necrosis<br>T1<br>" + NB + "Black = fluid and cartilage<br>" + NB + "Gray = tendon and muscle<br>" + NB + "White = bone and fat<br>T2<br>" + NB + "Black = bone, tendon, ligament, and cartilage<br>" + NB + "White = fluid"],
    ["Bone scan", "Three-phase assesses vascularity<br>Delayed phase useful for assessing chronic hand pain"],
    ["Angiography", "Provides vascular detail for occlusion, aneurysm, ischemia<br>Magnetic resonance angiography is replacing traditional contrast angiography"],
    ["Ultrasound", "Identifies and localizes fluid collections (eg, abscess, ganglion)<br>Localizes radiolucent foreign bodies<br>Identifies ligament and tendon ruptures"]])

K = {}
def _fig(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
def _k(key, col, cap, file, w=450, tags=()): K[key] = (col, _fig(cap, file, w), file, list(tags))
def _t(key, col, html, ident, tags=()): K[key] = (col, html, ident, list(tags))
_G = {1: ("Right forearm demonstrating flexor carpi radialis, palmaris longus tendon, flexor-pronator mass, mobile wad, and biceps tendon.", 450),
      2: ("Key external wrist anatomy showing carpal bony landmarks, Lister tubercle, Kaplan cardinal line, flexor carpi radialis, and the distal palmar crease.", 450),
      3: ("Radial wrist surface anatomy with the radial styloid, scaphoid and trapezium, the EPL and EPB/APL ridges, and the dorsal branch of the radial artery.", 450),
      4: ("The triangular fibrocartilage complex, an arrangement of seven soft-tissue structures of the ulnar wrist.", 500),
      5: ("PA radiograph of the hand showing Gilula lines; disruption of the smooth arcs indicates ligamentous injury.", 450),
      6: ("The extrinsic wrist, thumb, and finger extensors organized into six compartments, continuing over the digit as the extensor hood.", 500),
      7: ("The flexor digitorum superficialis splits near its insertion (Camper chiasm), permitting flexor digitorum profundus to pass superficially to the distal phalanx.", 500)}
for _n, (_c, _w) in _G.items(): _k(f"G{_n}", "g", f"Figure 78.{_n}. {_c}", f"GrabbSmith9_ch78_fig78.{_n}.png", _w)
_k("G945", "g", "Figure 94.5. Wrist radiographs in static scapholunate instability. A. Signet ring sign from flexed scaphoid and Terry-Thomas sign from widening of scapholunate (SL) interval. B. Lateral image showing flexion of the scaphoid relative to the lunate with increased SL angle.", "GrabbSmith9_ch094_fig94.5.png")
_k("R204", "a", "Review of PRS Figure 20.4. The flexor tendon pulley system for fingers and thumb.", "ReviewPRS_ch020_fig20.4.png", 400, [TR20])
_J70 = {1: ("Distal volar digital fascia.", 400), 2: ("Cross section of the wrist illustrating basic anatomic relations of major structures. Note the configuration of the flexor tendons (flexor digitorum superficialis [FDS] and flexor digitorum profundus [FDP] groups).", 450),
        3: ("Extensor zones of the hand and forearm.", 500), 4: ("Extensor mechanism. CS, central slip; ED, extensor digitorum; IO, interosseous; IVPL, intervolar plate ligament (deep transverse metacarpal ligament); L, lumbrical; LB, lateral band; ORL, oblique retinacular ligament of Landsmeer; SB, sagittal band; TL, triangular ligament; TRL, transverse retinacular ligament.", 450),
        5: ("Flexor zones of the hand.", 400), 6: ("Flexor tendon sheath pulley system.", 450), 7: ("Arterial anatomy of the hand and wrist.", 350), 8: ("Sensory distribution. A, Volar. B, Dorsal.", 500)}
for _n, (_c, _w) in _J70.items(): _k(f"J{_n}", "j", f"Figure 70.{_n}. {_c}", f"Janis_ch070_fig70.{_n}.png", _w, [TJ70])
_J71 = {1: "Surface anatomy of the hand.", 2: "Skeleton of the hand and wrist.", 3: "Terminology of the hand and digit motion.", 5: "Test for flexor digitorum profundus myotendinous function.",
        6: "Test for flexor digitorum profundus myotendinous function.", 7: "Test for abductor pollicis longus and extensor pollicis brevis myotendinous function.",
        8: "Test for extensor carpi radialis longus and extensor carpi radialis brevis myotendinous function.", 9: "Test for extensor pollicis longus myotendinous function.",
        10: "Test for extensor digitorum communis, extensor indicis proprius, and extensor digiti minimi (extensor digiti quinti) myotendinous function.", 11: "Test for extensor carpi ulnaris myotendinous function.",
        12: "Test for thumb opposition.", 13: "Froment’s sign.", 14: "Test for interosseous muscle function.", 15: "Test for hypothenar muscle function.",
        16: "Muscles innervated by the ulnar nerve in the forearm and hand.", 17: "Muscles innervated by the median and anterior interosseous nerves in the forearm and hand.",
        18: "Muscles innervated by the radial nerve in the forearm and hand.", 19: "Dermatomal distribution of the hand and wrist.", 20: "Allen’s test for arterial patency.",
        21: "Fracture of the scaphoid with tenderness on deep palpation in the snuffbox area.", 22: "Grind test for degenerative arthritis of the thumb MP joint. A, Axial compression adduction. B, Axial compression rotation.",
        23: "Finkelstein’s test for de Quervain’s disease.", 25: "Phalen’s maneuver (wrist flexion test) to test for carpal tunnel syndrome.", 26: "Durkan’s compression test for carpal tunnel syndrome."}
_W71 = {1: 450, 2: 450, 3: 400, 16: 300, 17: 300, 18: 400, 19: 500, 20: 500, 12: 250, 13: 250, 21: 400}
for _n, _c in _J71.items(): _k(f"T{_n}", "j", f"Figure 71.{_n}. {_c}", f"Janis_ch071_fig71.{_n}.png", _W71.get(_n, 350), [TJ71])
_k("T24", "j", "Figure 71.24. Tinel's sign, suggestive of carpal tunnel syndrome.", "Janis_ch071_fig71.24.png", 300, [TJ71])
_M = {1: ("Cross section through the wrist, including extensor tendon compartments 1 to 6.", 500), 2: ("Flexor sheath pulley system. A1-A5, annular pulleys; C1-C3, cruciate pulleys.", 450),
      3: ("Extensor tendon anatomy in the digit. CS, central slip; ED, extensor digitorum; IO, interosseous; L, lumbrical; LB, lateral band; ORL, oblique retinacular ligament; SB, sagittal band; TL, triangular ligament; TRL, transverse retinacular ligament; VPL, volar plate ligament.", 450),
      4: ("Cross section of the digit.", 450), 5: ("Cutaneous sensory innervation of the hand, volar and dorsal surfaces.", 450), 6: ("Specific hand exam techniques. Specific movements are used to isolate and test the functions of the hand.", 500)}
for _n, (_c, _w) in _M.items(): _k(f"M{_n}", "m", f"Figure 38-{_n}. {_c}", f"Michigan_ch038_fig38.{_n}.png", _w, [TM38])
for _n, _h in ((1, JT70_1), (2, JT70_2), (3, JT70_3), (4, JT70_4), (5, JT70_5), (6, JT70_6)): _t(f"JT{_n}", "j", _h, f"<b>Table 70.{_n}.", [TJ70])
for _n, _h in ((1, GT1), (2, GT2), (3, GT3)): _t(f"GT{_n}", "g", _h, f"<b>Table 78.{_n}.")
_k("GENTQ", "a", "Diagram (generated from Michigan Ch. 38). Tourniquet limits.", "Gen_ch078_tourniquet.png", 450, ["!!PSU::Generated.Figure::Hand"])
