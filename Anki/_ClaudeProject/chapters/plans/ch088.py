import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Grabb ch 88 (PDF pp.2926-2972, read in full, with review questions)", "Janis ch 75 (read in full)", "Michigan ch 39 section V, distal radius fractures",
           "Neligan vol 6 ch 8 (distal radius passages)", "Operative Techniques P6-23 Distal Radius Fractures", "Green's ch 14, 15 and 21 (targeted passages, quoted from layout-preserved page text)",
           "Primus Manus ch 3 (interosseous membrane)", "ISE decks 2010-2024: Wrist, Hand fractures and dislocations, Hand tendon, Hand nerves", "ASPS syllabi 2018-2023 and 2024 rationales", "Hoppe in-service review: Wrist, Hand Fractures", "Orthobullets, Distal Radius Fractures (trauma/1027, page updated Oct 5 2026, read in the browser on 2026-10-06)"]
OB = ' [Orthobullets: Distal Radius Fractures] <a href="https://www.orthobullets.com/trauma/1027/distal-radius-fractures">orthobullets.com</a>'
GK = " [Grabb Ch. 88]"; JK = " [Janis Ch. 75]"; MK = " [Michigan Ch. 39]"
I = " [ASPS in-service rationale]"; H = " [Hoppe in-service review]"
G14 = " [Green's Ch. 14]"; G21 = " [Green's Ch. 21]"; OT = " [Op Tech Ch. P6-23]"; NK = " [Neligan Vol. 6 Ch. 8]"; PM = " [Primus Manus Ch. 3]"
XT = dict(j=upd.tag("janis", 75), m=upd.tag("michigan", 39))
TG14 = upd.tag("greens", 14); TG21 = upd.tag("greens", 21)
BR = "!!PSU::Board.Recall::Hand"; NF = "!!PSU::Needs.Figure::Hand"; NR = "!!PSU::Needs.Review::Hand"

def F(n, cap, w=450): return f'Figure 88.{n}. {cap}<br><img src="GrabbSmith9_ch88_fig88.{n}.png" style="width: {w}px;">'
F1 = F(1, "Distal radius anatomy, with the scaphoid and lunate facets of the articular surface (A) and the dorsal aspect (B).", 500)
F2 = F(2, "Volar view of the watershed line (arrows), just distal to the pronator quadratus fossa.", 300)
F3 = F(3, "Radiographic parameter measurements on posteroanterior (A) and lateral (B) wrist radiographs: radial height, radial inclination, volar tilt.")
F4 = F(4, "Frykman classification.")
F5 = F(5, "Melone classification, based on displacement of the radial shaft, radial styloid, dorsal medial fragment, and volar medial fragment.", 500)
F6 = F(6, "Eponyms for distal radius fractures: Colles (A), Smith (B), lunate die-punch (C), volar Barton (D), dorsal Barton (E), and chauffeur (F).", 500)
F7 = F(7, "Loss of reduction of a distal radius fracture-dislocation treated with closed reduction and Kapandji percutaneous fixation.", 500)
F8 = F(8, "Open distal radius fracture-dislocation treated with irrigation, debridement, and external fixation.", 500)
F9 = F(9, "Distal radius fracture managed with dorsal spanning bridge plate fixation at the second metacarpal.", 500)
F10 = F(10, "Open reduction and internal fixation of a distal radius fracture through the FCR approach (A) with a volar locking plate (B and C).", 500)
F11 = F(11, "Fragment-specific fixation with a radial column plate (C and D) and a radial column plate with two volar pin plates (G and H).", 500)
F12 = F(12, "Both bone forearm fracture treated with closed reduction and sugar-tong splinting, then ORIF with 3.5 mm locking compression plates.")
F13 = F(13, "Jupiter classification of type II Monteggia fracture-dislocations.")
F14 = F(14, "Type IIA Monteggia variant fracture-dislocation on forearm (A and B) and elbow (C and D) radiographs.", 500)
F15 = F(15, "Galeazzi fracture-dislocation treated with ORIF of the radial shaft fracture and splinting of the DRUJ in supination.")
J1 = 'Figure 75.1. Normal anatomic parameters of the distal radius.<br><img src="Janis_ch75_fig75.1.png" style="width: 450px;">'
M6 = 'Figure 39-6. Ulnar variance.<br><img src="Michigan_ch39_fig39-6.png" style="width: 450px;">'
TB = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
T1 = ('<b>Table 88.1. Normal radiographic measurements.</b><br>' + TB + '<tr><th>Parameter</th><th>Radiographic view</th><th>Normal range</th></tr>'
      '<tr><td>Radial height</td><td>PA</td><td>10-13 mm</td></tr><tr><td>Radial inclination</td><td>PA</td><td>21°-23°</td></tr><tr><td>Volar tilt</td><td>Lateral</td><td>10°-12°</td></tr>'
      '<tr><td>Ulnar variance</td><td>PA</td><td>0-2 mm</td></tr><tr><td>Articular step-off</td><td>PA</td><td>Congruent (&lt;2 mm)</td></tr></table>')
T2 = ('<b>Table 88.2. Fernandez classification.</b><br>' + TB + '<tr><th>Fracture type</th><th>Description</th></tr>'
      '<tr><td>Type I</td><td>Bending of the metaphysis</td></tr><tr><td>Type II</td><td>Shearing fractures of the articular surface</td></tr><tr><td>Type III</td><td>Compression of the articular surface</td></tr>'
      '<tr><td>Type IV</td><td>Avulsion fracture or radiocarpal fracture-dislocation</td></tr><tr><td>Type V</td><td>Combined fractures with high-velocity injuries</td></tr></table>')
T4 = ('<b>Table 88.4. Bado classification of Monteggia fractures.</b><br>' + TB + '<tr><th>Type</th><th>Description</th></tr>'
      '<tr><td>Type I</td><td>Fracture of the proximal or middle third of the ulna with anterior dislocation of the radial head</td></tr>'
      '<tr><td>Type II</td><td>Fracture of the proximal or middle third of the ulna with posterior dislocation of the radial head</td></tr>'
      '<tr><td>Type III</td><td>Fracture of the ulnar metaphysis with lateral dislocation of the radial head</td></tr>'
      '<tr><td>Type IV</td><td>Fracture of the proximal or middle third of the ulna and radius with dislocation of the radial head in any direction</td></tr></table>')
TAO = ('<b>Table. AO classification of distal radius fractures.</b><br>' + TB + '<tr><th>Type</th><th>Description</th></tr>'
       '<tr><td>A</td><td>Extra-articular</td></tr><tr><td>B</td><td>Partial articular</td></tr><tr><td>C</td><td>Complete intra-articular</td></tr></table>')
TFJ = ('<b>Table 75.1. Frykman classification of radius fractures.</b><br>' + TB + '<tr><th></th><th>No ulnar styloid fracture</th><th>Ulnar styloid fracture</th></tr>'
       '<tr><td>Extra-articular</td><td>I</td><td>II</td></tr><tr><td>Intra-articular, involving radiocarpal joint</td><td>III</td><td>IV</td></tr>'
       '<tr><td>Intra-articular, involving radioulnar joint</td><td>V</td><td>VI</td></tr><tr><td>Intra-articular, involving radiocarpal and radioulnar joints</td><td>VII</td><td>VIII</td></tr></table>')

def gf(s, fig=None):
    "Grabb field: statement, optional figure or table, citation token at the end"
    return s + ("<br>" + fig + "<br>" + GK.strip() if fig else GK)
def N(t, gs=None, fig=None, x="", **k):
    d = dict(t=t, x=x, **k)
    if gs: d["g"] = gf(gs, fig)
    d.setdefault("tags", [])
    return d

FRYK = "Frykman: This classification is based on the involvement of the radiocarpal and radioulnar joints and the presence or absence of an ulnar styloid fracture. Frykman classification. I, Extra-articular; II, type I plus ulna styloid fracture; III, radiocarpal joint involved; IV, type III plus ulna styloid fracture; V, DRUJ involved; VI, type V plus ulna styloid fracture; VII, radiocarpal joint and DRUJ involved; VIII, type VII plus ulna styloid fracture."
FERN = "Fernandez: It is based on the mechanism of injury. The classification includes five injury types, which increase in complexity of the osseous injury and severity of the associated soft tissue injury from type I to V."
BADO = "The most commonly used classification system is the one developed by Bado that characterizes Monteggia fractures based on the direction of displacement of the radial head."
EPON = "Colles fracture is a dorsally displaced, extra-articular fracture that usually results from a low-energy trauma. Smith fracture is a volarly displaced, extra-articular distal radius fracture, also resulting from a low-energy mechanism. Lunate die-punch fracture is a depressed fracture of the lunate facet. Volar Barton fracture is a fracture-dislocation of the radiocarpal joint with an intra-articular fracture of the volar lip. Dorsal Barton fracture is a fracture-dislocation of the radiocarpal joint with an intra-articular fracture of the dorsal lip of the distal radius. Chauffer fracture is a radial styloid fracture."
ISE_CS = "Distal radius fractures are the most common cause of compartment syndrome in the forearm. The forearm musculature is contained in four separate compartments: dorsal, lateral (or mobile wad), superficial volar, and deep volar. The deep volar compartment is the most likely to develop the highest interstitial pressures early in acute compartment syndrome after traumatic distal radius fracture. This compartment houses the flexor digitorum profundus and flexor pollicis longus muscles, which are the muscles most likely to be affected with untreated compartment syndrome." + I
ISE_EL = "Trauma caused by a longitudinal force onto an outstretched hand with the elbow in extension, resulting in distal radioulnar joint instability, raises the concern for an Essex-Lopresti injury or Galeazzi injury. In the Essex-Lopresti injury, energy is transmitted in a longitudinal direction proximally, causing distal radioulnar joint instability, tears of the interosseous membrane, and a radial head fracture. In the Galeazzi injury, the radial shaft is fractured, creating instability of the distal radioulnar joint. Wrist x-ray studies often demonstrate ulnar positivity because of proximal migration of the radius. Forearm and elbow x-ray studies are the appropriate study to order next, to assess for a more proximal fracture." + I

NEW = [
# ---------------------------------------------------------------- anatomy and biomechanics
N("The {{c1::dorsal::dorsal/volar}} cortex of the distal radius is the thinner one and is more susceptible to fracture and comminution.",
  "The dorsal cortex of the distal radius is significantly thinner as compared with the volar cortex, making the dorsal cortex more susceptible to fractures and comminution.", F1,
  j="Dorsal cortex is thin and easily comminuted." + JK),
N("The {{c1::watershed line}} is the most distal limit at which a volar plate keeps the flexor tendons safe.",
  "The watershed line is the most distal limit where a volar plate can be placed to keep the flexor tendons safe.", F2,
  x="theoretical line marking the most volar aspect of the volar margin of the radius<br>distal to the pronator quadratus, covered by the origin of the volar carpal ligaments"),
N("A volar plate placed distal to the watershed line risks impingement or rupture of the {{c1::flexor pollicis longus}} tendon.",
  "Placement of a volar locking plate distal to the watershed line can lead to impingement or rupture of the flexor pollicis longus tendon. FPL tendon rupture is the most commonly encountered tendon injury with volar plating and is associated with plate placement distal to watershed line and excessive plate prominence.", F2,
  x="most common tendon injury with volar plating"),
N("The {{c1::intermediate}} column of the distal radius comprises the lunate fossa and the sigmoid notch.",
  "The intermediate column is the ulnar side of the distal radius, including the lunate fossa and the sigmoid notch.", F1,
  x="primary load-bearing column", j="Intermediate column: Includes the lunate facet and is the primary load-bearing column." + JK),
N("The ulnar column of the wrist comprises the {{c1::distal ulna}} and the {{c1::TFCC}}, and its main role is DRUJ stability.",
  "Finally, the ulnar or medial column comprises the distal ulna and TFCC. Its main role is DRUJ stability, therefore ensuring smooth forearm pronation and supination.",
  x="three-column theory of Rikli and Regazzoni",
  j="Medial column: The rotational column of the wrist and includes the distal ulna, triangular fibrocartilage complex (TFCC), and the radioulnar ligaments." + JK),
N("With neutral ulnar variance, the radius bears {{c1::82%}} of the axial load across the wrist.",
  j="Radius bears 82% of the axial load when the wrist is in neutral ulnar variance." + JK, x="[JANIS: 82%; ORTHOBULLETS: 80%]"),
# ---------------------------------------------------------------- imaging
N("On a true lateral wrist radiograph, the {{c1::pisiform}} projects midway between the distal pole of the scaphoid and the capitate.",
  "In a true lateral the volar aspect of the pisiform projects midway between the volar surface of the distal pole of the scaphoid and the capitate.", F3,
  j="The integrity of a lateral radiograph can be assessed by referencing the relative position of the pisiform to the distal pole of the scaphoid. In a true lateral, they will overlap 50%." + JK),
N("Normal radial height is {{c1::10 to 13 mm}}.",
  "Radial height, PA view, normal range 10-13 mm.", T1,
  x="[GRABB: 10 to 13 mm; JANIS: 11 to 12 mm; MICHIGAN: 10 to 12 mm; ORTHOBULLETS: 13 mm]",
  j="Radial height: Normal = 11 to 12 mm." + JK + "<br>" + J1, m="PA view: Radial inclination (23 degrees); radial length (10 to 12 mm), ulnar variance, congruity of sigmoid notch and radiocarpal joint." + MK),
N("Normal radial inclination is {{c1::21 to 23 degrees}}.",
  "Radial inclination, PA view, normal range 21°-23°.", T1,
  x="[GRABB: 21 to 23 degrees; JANIS: 19 to 29 degrees, average 24; MICHIGAN: 22 to 23 degrees; ORTHOBULLETS: 23 degrees]",
  j="Radial inclination: Normal = 19 to 29 degrees, with average of 24 degrees." + JK + "<br>" + J1, m="Articular surface has a radial inclination or slope of 22 to 23 degrees on PA X-ray." + MK),
N("Normal volar tilt is {{c1::10 to 12 degrees}}, measured on the {{c2::lateral}} view.",
  "Volar tilt, lateral view, normal range 10°-12°. The volar tilt is an angle between the articular surface of the radius and a line perpendicular to the longitudinal axis of the radius as seen on the lateral view.", T1,
  x="rule of 11s: volar tilt 11 degrees, radial length 11 mm, radial inclination 22 degrees<br>[GRABB: 10 to 12 degrees; JANIS: 11 degrees, range 2 to 20; MICHIGAN: 11 degrees; ORTHOBULLETS: 11 degrees]",
  j="Volar tilt: Normal = 11 degrees (range: 2-20 degrees). Rule of 11s. These radiographic findings can be remembered as factors of 11: Volar tilt, 11 degrees; radial length, 11 mm; radial inclination, 22 degrees." + JK + "<br>" + J1,
  m="Articular surface has a palmar or volar tilt of 11 degrees on a facet lateral X-ray." + MK),
N("{{c1::Ulnar variance}} is the distance between the ulnar border of the lunate fossa and the articular surface of the ulnar head.",
  "Ulnar variance is defined as the distance between the ulnar border of the lunate fossa of the radius and the articular surface of the ulnar head. It can be neutral, positive, or negative based on the relationship of the ulnar head to the distal radius.", T1,
  x="[GRABB: normal 0 to 2 mm; JANIS: +2 to -2 mm; MICHIGAN: average -1 mm]",
  j=J1, m="Ulnar variance ranges widely but average is -1 mm." + MK + "<br>" + M6),
N("A teardrop angle under {{c1::70 degrees}} suggests an incompletely reduced {{c2::volar rim}} fragment.",
  "Finally, the teardrop angle of the distal radius between the central axis of the teardrop and the central axis of the radial shaft allows for further evaluation of a volar rim fragment. A teardrop angle less than 70° is suggestive of an incompletely reduced volar rim fragment.",
  x="measured on the lateral view",
  j="Teardrop angle: Measured on lateral radiograph. Normal = 70 degrees. Strong indicator of articular incongruity within the lunate facet." + JK, tags=[NF]),
# ---------------------------------------------------------------- classification and eponyms
N("The {{c1::Frykman}} classification is based on radiocarpal and radioulnar joint involvement and the presence of an ulnar styloid fracture.",
  FRYK, F4, j=TFJ),
N("Each even-numbered Frykman type adds an {{c1::ulnar styloid}} fracture to the odd-numbered type before it.",
  FRYK, F4, j=TFJ),
N("The {{c1::Fernandez}} classification of distal radius fractures is based on the mechanism of injury.", FERN, T2,
  j="Jupiter and Fernandez: Type I: Extra-articular fractures. Type II: Shearing or partial articular fractures. Type III: Compression articular fractures. Type IV: Radiocarpal fracture dislocations. Type V: Complex, high-energy fractures." + JK),
N("Fernandez type II distal radius fractures are {{c1::shearing}} fractures of the articular surface.", FERN, T2),
N("The four Melone components are the radial shaft, the radial styloid, and the {{c1::dorsal medial}} and {{c1::volar medial}} fragments.",
  "Melone: It divides intra-articular fractures into five types based on displacement of the four radiocarpal articular components: radial shaft, radial styloid, dorsal medial fragment of the distal radius, and volar medial fragment of the distal radius (lunate facet).", F5,
  x="medial fragments: lunate facet"),
N("In the AO classification of distal radius fractures, type A is {{c1::extra-articular}}, type B {{c2::partial articular}}, and type C {{c3::complete intra-articular}}.",
  "AO: The original version classifies fractures into three types: type A is extra-articular, type B is partial articular, and type C is complete intra-articular.", TAO,
  j="Type A: Extra-articular fractures. Type B: Partial articular fractures. Type C: Complete articular fractures." + JK),
N("A {{c1::Colles}} fracture is a dorsally displaced, extra-articular distal radius fracture from low-energy trauma.", EPON, F6,
  j="Colles' fracture: Distal radius fracture with dorsal comminution, angulation, displacement, and radial shortening." + JK,
  m="Colles' fracture: Extra-articular fracture with dorsal comminution and apex volar deformity." + MK, x="apex volar deformity, dinner-fork deformity"),
N("A {{c1::Smith}} fracture is a volarly displaced, extra-articular distal radius fracture.", EPON, F6,
  j="Smith's fracture: Known as reverse Colles' fracture because it contains a volarly displaced distal fracture fragment." + JK, x="reverse Colles"),
N("A {{c1::Barton}} fracture is a fracture-dislocation of the radiocarpal joint with an intra-articular fracture of the volar or dorsal lip.", EPON, F6,
  m="Barton's fracture: Intra-articular shear fracture, fracture-dislocation of the radiocarpal joint." + MK),
N("A {{c1::chauffeur}} fracture is a fracture of the radial styloid.", EPON, F6,
  m="Chauffeur's fracture: Intra-articular radial styloid fracture, named for chauffeurs who suffered the injury due to backfires during manual crank starts." + MK,
  a="A Hutchinson fracture, or chauffeur's fracture, is an isolated intra-articular fracture of the radial styloid." + OT, x="also called Hutchinson fracture"),
N("A {{c1::die-punch}} fracture is a depressed fracture of the lunate facet of the distal radius.", EPON, F6,
  j="Die punch or lunate load fracture: Depression fracture within the dorsal aspect of the lunate fossa." + JK),
N("A radial styloid fracture should prompt a search for a {{c1::transradial perilunate}} injury.",
  "In radial styloid fractures one should rule out a transradial perilunate injury. Pencil grip views of the bilateral wrists will help establish the diagnosis.", F6,
  x="pencil grip views of both wrists"),
# ---------------------------------------------------------------- associated injuries
N("Acute carpal tunnel syndrome follows {{c1::5-8%}} of distal radius fractures, and {{c2::fracture translation}} is the most important risk factor.",
  "Acute CTS has an incidence of 5% to 8%, with fracture translation being the most important risk factor associated with its occurrence.",
  j="Carpal tunnel syndrome: Reported incidence of 8%." + JK,
  x="[GRABB: 5-8%; JANIS: 8%; ORTHOBULLETS: 1-12% of low-energy and 30% of high-energy fractures]"),
N("Acute carpal tunnel syndrome with a distal radius fracture is treated with {{c1::carpal tunnel release}} and ORIF.",
  "Acute carpal tunnel syndrome (CTS) must be suspected in the setting of persistent numbness in the median nerve distribution following closed reduction despite adequate elevation of the affected extremity. Additionally, acute compression of the median nerve requires carpal tunnel release and ORIF.",
  x="suspect with persistent median numbness after closed reduction despite elevation"),
N("EPL rupture after a distal radius fracture is more common in {{c1::nondisplaced::displaced/nondisplaced}} fractures.",
  "EPL tendon injury can occur independently of surgery with a reported incidence of 0.2% to 4% following a distal radius fracture. It is more commonly noted in nondisplaced fractures, approximately 6 to 7 weeks post injury.",
  a="EPL rupture is not uncommon after a distal radius fracture. Although it may not be intuitive, EPL ruptures are actually more common following non-displaced fractures than displaced fractures. The cause of rupture is thought to be ischemic damage leading to attritional rupture of the tendon within the tight fibro-osseous tunnel where the EPL routes around the dorsal tubercle of the radius (Lister tubercle)." + I
    + "<br>Most common tendons ruptured after distal radius fx -> EPL then EDC" + H, tags=[BR]),
N("Women over {{c1::50 years}} with a low-energy distal radius fracture should have an {{c2::osteoporosis}} workup.",
  "In women older than 50 years who experience a low-energy distal radius fracture, an osteoporosis workup is recommended. Distal radius fractures are the first osteoporotic fractures that occur after menopause."),
N("An ulnar styloid fracture accompanying a distal radius fracture needs fixation only when the {{c1::DRUJ is unstable}}.",
  m="Ulnar styloid fracture: Usually of little consequence, as long as distal radioulnar joint is stable." + MK,
  a="Ulnar styloid fractures only require fixation in the setting of distal radioulnar joint instability." + NK),
N("A DRUJ that is unstable only in certain positions after distal radius fixation is splinted or pinned in {{c1::60 degrees of supination}} for 6 weeks.",
  j="If instability occurs in only certain positions of forearm rotation, treatment involves placement of a sugar-tong splint and/or radioulnar pinning with forearm in 60 degrees of supination for 6 weeks." + JK),
N("Gross DRUJ instability in all positions without a large ulnar styloid fracture warrants {{c1::direct repair of the TFCC}}.",
  j="Management of gross instability elicited in all positions, however, is based on the presence of a large ulnar styloid fracture: If absent, direct repair of the TFCC acutely is warranted. If present, proceed with open reduction and internal fixation (ORIF) of the styloid fragment and reassess the DRU joint." + JK,
  x="large styloid fragment: ORIF of the styloid, then reassess"),
N("After reduction, a dorsal DRUJ dislocation is most stable in {{c1::supination}} and a palmar dislocation in {{c2::pronation}}.",
  a="Typically, joint reduction following a dorsal dislocation is most stable in supination and a palmar dislocation is most stable in pronation." + G14, tags=[TG14]),
N("The forearm compartment with the highest pressure early in compartment syndrome after a distal radius fracture is the {{c1::deep volar}}.",
  a=ISE_CS, x="contains FDP and FPL", tags=[BR, NF]),
N("The most common fracture causing forearm compartment syndrome is the {{c1::distal radius}} fracture.", a=ISE_CS, tags=[BR]),
# ---------------------------------------------------------------- treatment
N("All displaced distal radius fractures are first managed with closed reduction and a {{c1::sugar-tong}} splint.",
  "For all displaced distal radius fractures, initial management consists of closed reduction and immobilization in a sugar tong splint.",
  x="three-point mold", j="A sugar-tong plaster splint is placed (to allow swelling) using three-point molding to help maintain fracture reduction." + JK),
N("For a stable, reduced distal radius fracture, a {{c1::short-arm}} cast gives the same outcome as a long-arm cast with less shoulder pain.",
  a="Park et al performed a randomized, multicenter trial in which patients aged older than 55 years with stable distal radius fractures were placed into short- and long-arm casts at approximately 1 week following injury. The authors demonstrated no differences in Disabilities of the Arm, Shoulder, and Hand (DASH) scores, nor between visual analog pain scores at 3 and 6 months postoperatively. In the long-arm cast group, they did note a higher incidence of shoulder pain and disability when the dominant hand was casted." + I, tags=[BR]),
N("Operative thresholds for a distal radius fracture after reduction are shortening over {{c1::3 mm}}, dorsal tilt over {{c2::10 degrees}}, and step-off over {{c3::2 mm}}.",
  "Surgical intervention should be considered in distal radius fractures with a postreduction radial shortening >3 mm, dorsal tilt >10°, and intra-articular step-off >2 mm. Unacceptable radiographic alignment following closed management has been established as: Radial shortening >5 mm. Dorsal tilt >10°. Articular step-off >2 mm.",
  x="[GRABB: shortening 3 mm in the key points, 5 mm in the text; JANIS: 3 mm; MICHIGAN: step-off 1 mm, shortening 5 mm, dorsal tilt 20 degrees]",
  j="Surgical indications: Radial shortening >3 mm. Dorsal tilt >10 degrees. Intra-articular displacement or step-off >2 mm." + JK,
  m="Indications for surgery: Articular step-off >1 mm. Radial shortening >5 mm. Dorsal tilt >20 degrees. Extensive comminution. Open fractures." + MK,
  a="ORIF for radiographic instability: dorsal angulation over 10 degrees, displaced intra-articular fracture over 2 mm, radial shortening over 3 mm." + OB),
N("The Lafontaine criteria predict {{c1::subsequent displacement}} of a reduced distal radius fracture when {{c2::three}} or more are present.",
  "Patients had a higher likelihood of subsequent displacement if they presented with (1) dorsal angulation >20° as compared with the contralateral distal radius, (2) dorsal comminution, (3) age >60 years, (4) displaced, intra-articular radiocarpal fractures with >2-mm step-off, or (5) an associated ulna fracture. The authors recommended that patients with ≥3 of these criteria should be monitored more closely with plain radiographs.",
  j="Criteria of Lafontaine et al: Fractures with 3 gravity factors are associated with loss of position regardless of cast immobilization." + JK,
  x="dorsal angulation over 20 degrees, dorsal comminution, age over 60 years, intra-articular step-off over 2 mm, ulna fracture"),
N("Restoring {{c1::volar cortical continuity}} at the initial reduction is the strongest predictor of final volar tilt and carpal alignment.",
  "They also noted that restoring volar cortical continuity by hooking the volar cortex in the initial reduction proved the strongest predictor of final volar tilt, the change in volar tilt, and carpal malalignment at union.",
  j="Restoring volar cortical continuity may be the best predictor of final carpal alignment at union." + JK, x="hooking the volar cortex"),
N("In patients over 65 years, volar plating of a displaced distal radius fracture improves {{c1::radiographic parameters}} but not {{c2::pain, motion, or DASH scores}}.",
  "Arora et al randomized elderly patients with interval displacement following closed reduction to either continuation of nonoperative management or ORIF using a volar locking plate. The authors demonstrated that, although the radiographic parameters of radial length, inclination, and dorsal tilt were improved in the ORIF group, pain, wrist arc of motion, and DASH scores did not differ between the two patient cohorts. Currently, the American Academy of Orthopedic Surgeons (AAOS) strongly recommends for nonoperative intervention in elderly patients (>65 year old) with distal radius fractures. Jayaram et al showed that active and healthy patients over the age of 60 years had improved short-term patient-reported outcomes following ORIF for distal radius fractures despite their chronologic age.",
  x="AAOS: nonoperative treatment recommended over 65 years<br>active, healthy patients over 60 years: better short-term outcomes with ORIF",
  j="Elderly patients: Radiographic malunion has little effect on functional outcomes." + JK),
N("In {{c1::Kapandji}} pinning, K-wires placed dorsally into the fracture site are used as reduction tools to restore volar tilt.",
  "During the Kapandji or intrafocal pinning, K-wires are placed dorsally into the fracture and used as reduction tools to restore the volar tilt.", F7,
  x="intrafocal pinning", m="Kapandji technique: Intrafocal pinning technique where a 0.062 K-wire is used to both reduce and fix the fracture site." + MK,
  j="Kapandji (interfocal) technique: Pins are inserted into the fracture site and used to pry distal fragment into optimal position." + JK),
N("Proximal external fixator pins in the radial shaft are placed under direct vision to protect the {{c1::superficial radial nerve}}.",
  "For a wrist spanning external fixator two pins are placed in the radial shaft proximally under direct visualization to prevent injury to the superficial radial nerve. Iatrogenic injury to the radial sensory nerve when placing the proximal pins is also common.", F8),
N("Overdistraction in a wrist external fixator is avoided by keeping carpal distraction under {{c1::5 mm}}.",
  "Overdistraction and excessive volar flexion and ulnar deviation should be avoided by ensuring carpal distraction <5 mm in neutral position on fluoroscopic imaging and the ability to fully flex and extend all fingers.",
  a="Overdistraction: Defined as a radiocarpal gap greater than 5 mm. Can lead to loss of finger ROM secondary to extrinsic extensor tightness. Can lead to development of complex regional pain syndrome." + OT,
  m="Be careful with over-distraction of fracture site, as this will lead to finger stiffness and delayed union of fracture." + MK, x="causes finger stiffness and delayed union"),
N("Distal radius fractures with marked comminution or metadiaphyseal extension are suited to {{c1::dorsal spanning bridge plate}} fixation.",
  "Dorsal spanning bridge plate fixation is a viable option for the management of distal radius fractures with significant comminution, metadiaphyseal extension, poor bone quality, or extensive soft tissue injury.", F9,
  x="also poor bone quality, extensive soft tissue injury"),
N("Bridge plate fixation of a distal radius fracture allows immediate {{c1::forearm weight bearing}}.",
  "Additionally, following bridge plate fixation patients can be forearm weight bearing immediately, which is particularly important in patients with polytrauma with multiple involved extremities.", F9,
  x="useful in polytrauma"),
N("In the FCR approach, dissection stays {{c1::radial::radial/ulnar}} to the FCR tendon to avoid the {{c2::palmar cutaneous branch of the median nerve}}.",
  "The FCR tendon is retracted ulnarly and the dissection proceeds along its radial aspect, to avoid the palmar cutaneous branch of the median nerve.", F10,
  a="Avoid dissection ulnar to the FCR tendon, as the palmar cutaneous branch of the median nerve can be injured." + OT),
N("During volar plating, the {{c1::brachioradialis}} can be released from the radial styloid to reduce the deforming force on the distal fragment.",
  "Of note, the brachioradialis inserts on the radial styloid and can be released to decrease the deforming forces on the distal fragment and aid the reduction.", F10,
  j="The only tendon to insert onto the distal radius is the brachioradialis." + JK),
N("Distal screws of a volar plate are sized about {{c1::2 mm}} short of the dorsal cortex to protect the extensor tendons.",
  "Extensor tendons can also be irritated in the presence of prominent screws penetrating the dorsal cortex.",
  a="Avoid placing screws that are too long, as they may cause attritional extensor tendon rupture. The distal locking pegs or screws must be about 2 mm short of reaching the dorsal cortex." + OT),
N("FPL weakness after volar distal radius plating occurs in up to {{c1::50%}} of patients and usually recovers spontaneously by {{c2::2 months}}.",
  "FPL weakness after volar distal radius plating is common and is seen in as many as 50% of patients. This usually recovers spontaneously by 2 months, and no treatment is necessary. Exploration should be considered if an FPL rupture is suspected.",
  x="observe when the plate is proximal to the watershed line"),
N("First-generation dorsal plates fell out of favor because of {{c1::extensor tendon}} irritation and rupture.",
  "This technique fell out of favor as first-generation plates led to extensor tendon irritation or rupture.",
  j="However, complications (extensor tendon irritation and rupture) led to lower-profile plates and the now-popular use of volar plating techniques." + JK),
N("{{c1::Fragment-specific}} fixation is used when a volar rim fragment would require a volar plate distal to the watershed line.",
  "They are also considered in cases where a volar locking plate would have to be placed distal to the watershed line to capture the involved volar rim fragment, therefore risking flexor tendon injury.", F11,
  x="pin plates, hook plates, mini-plates, wireforms"),
N("Distal radius malunion with ulnocarpal impaction is treated with {{c1::corrective osteotomy}} and bone grafting.",
  m="Malunion: Relatively common in comminuted fractures treated nonoperatively; can result in ulnocarpal impaction, weakness, decreased ROM; Tx with corrective osteotomy and bone grafting." + MK),
# ---------------------------------------------------------------- forearm
N("The {{c1::central band}} is the most important component of the interosseous membrane and controls load transfer between the forearm bones.",
  "The central band is the most important component of the interosseous membrane and controls load transfer between the two forearm bones.",
  a="The IOM is a complex structure composed of five distinct bands. The most mechanically stout is the central band, sometimes referred to as the interosseous ligament." + G21, tags=[TG21, NF]),
N("The primary restraint to proximal migration of the radius is the {{c1::radial head}}, and the secondary restraint is the {{c2::central band}}.",
  a="The primary structure that prevents proximal radius migration is the radial head. Secondary structures include the central band of the IOM and the structures about the triangular fibrocartilage complex and DRUJ." + G21
    + "<br>In the absence of the radial head, the central ligament/band of the interosseous membrane is the primary stabilizer preventing proximal migration of the radius." + PM,
  x="also the TFCC and DRUJ structures", tags=[TG21]),
N("An {{c1::Essex-Lopresti}} injury is a radial head fracture with an interosseous membrane tear and DRUJ instability.",
  a=ISE_EL + "<br>An Essex-Lopresti injury involves a proximal radius fracture and concomitant soft tissue disruptions of the IOM and TFCC. Failure to recognize this injury may lead to longitudinal forearm dissociation." + PM,
  x="longitudinal force through an outstretched hand with the elbow extended", tags=[BR]),
N("DRUJ instability after a longitudinal load through an outstretched hand calls for {{c1::forearm and elbow}} radiographs next.",
  a=ISE_EL, x="looks for a radial head or radial shaft fracture<br>wrist films show ulnar positivity from proximal migration of the radius", tags=[BR]),
N("A {{c1::nightstick}} fracture is an isolated ulnar shaft fracture from a direct blow to the ulnar aspect of the forearm.",
  "A direct blow to the mid-forearm, directed primarily at the ulnar aspect of the forearm can cause a nightstick fracture."),
N("Isolated ulnar shaft fractures with under {{c1::10 degrees}} of angulation and under {{c2::50%}} displacement are treated in a long-arm cast.",
  "Isolated ulnar shaft fractures with less than 10° of angulation and <50% displacement following closed reduction can be managed nonoperatively in a long-arm cast with a three-point mold and a good interosseous mold. Patients are usually casted for 6 to 8 weeks.",
  x="6 to 8 weeks"),
N("When both forearm bones have a similar fracture pattern, the {{c1::ulna}} is fixed first.",
  "Typically, the simpler of the two fractures is approached first. If the fracture pattern is similar in both bones, ulnar fixation is undertaken first because the ulna is less curved compared with the radius and restoration of the anatomical alignment is easier.", F12,
  x="less curved than the radius<br>otherwise the simpler fracture first"),
N("Both bone forearm fractures are plated through {{c1::two separate}} approaches to minimize the risk of {{c2::synostosis}}.",
  "In both bone forearm fractures, two separate approaches are used for ORIF of the radius and ulna to minimize the risk of synostosis. Synostosis is seen in 3% to 9% of cases, most commonly when a single incision is used to approach both forearm fractures.", F12,
  x="synostosis in 3-9% of cases"),
N("The {{c1::Henry}} approach to the radius runs between the brachioradialis and FCR.",
  "A Henry approach to the radius between brachioradialis and FCR is preferred for distal one-third and mid-diaphyseal radius fractures, whereas a Thompson approach dorsally between ECRB and EDC can be used for proximal-third radius fractures.",
  x="distal third and mid-diaphyseal radius fractures", tags=[NF]),
N("The {{c1::Thompson}} approach to the proximal third of the radius runs dorsally between ECRB and EDC.",
  "A Henry approach to the radius between brachioradialis and FCR is preferred for distal one-third and mid-diaphyseal radius fractures, whereas a Thompson approach dorsally between ECRB and EDC can be used for proximal-third radius fractures.", tags=[NF]),
N("Forearm shaft fractures are fixed with {{c1::3.5 mm}} plates and {{c2::three}} bicortical screws in each main fragment.",
  "Fixation is achieved using plates and screws: 3.5-mm locking compression plates, dynamic compression plates, or limited contact dynamic compression plates can be used. The 4.5-mm plates are rarely used because of the increased rate of refracture following hardware removal. Plate length should allow for fixation with three bicortical screws in each main fragment (three distally and three proximally) to minimize strain.", F12,
  x="4.5 mm plates: higher refracture rate after removal"),
N("After forearm fracture fixation, recovery of pronation and supination correlates with restoration of the {{c1::radial bow}}.",
  "Restoration of the radial bow correlates with functional outcomes. A good functional result with full pronation/supination postoperatively was associated with restoration of the normal amount and location of the radial bow."),
N("Refracture follows forearm plate removal in 5-10% of patients when hardware is removed earlier than {{c1::1 year}} after implantation.",
  "Refracture occurs in 5% to 10% of patients following hardware removal earlier than a year after implantation."),
N("Forearm compartment syndrome with multiple positive clinical findings is treated with {{c1::emergent fasciotomy}} without compartment pressure measurement.",
  "The patient has multiple positive clinical findings to make the diagnosis of compartment syndrome, without the need for compartment measurements, which would only delay this patient's care. The patient should undergo emergent operative intervention for forearm and/or hand fasciotomies to decompress all involved compartments.",
  x="palpable pulses do not exclude it"),
# ---------------------------------------------------------------- Monteggia
N("A {{c1::Monteggia}} fracture is a proximal ulna fracture with an associated radial head dislocation.",
  "A Monteggia fracture is defined as a proximal ulna fracture with an associated radial head dislocation.", F14),
N("Bado type I Monteggia fractures have {{c1::anterior}} dislocation of the radial head.", BADO, T4),
N("Bado type II Monteggia fractures have {{c1::posterior}} dislocation of the radial head.", BADO, T4),
N("Bado type III Monteggia fractures have {{c1::lateral}} dislocation of the radial head with a fracture of the ulnar metaphysis.", BADO, T4),
N("The Jupiter classification subdivides Bado type {{c1::II}} Monteggia injuries by the location of the ulna fracture.",
  "In 1991, Jupiter et al introduced four additional subtypes to further describe type II Monteggia fracture dislocations based on the ulna fracture. Type IIA is fracture of the coronoid and the olecranon at the level of the coronoid, type IIB is ulna fracture at the metadiaphyseal junction, type IIC is diaphyseal ulna fracture, and type IID is ulna fracture that extends from olecranon to the proximal one-third to mid-diaphysis of the ulna.", F13),
N("On every elbow view, the {{c1::radiocapitellar}} line should bisect the capitellum.",
  "The radiocapitellar line should bisect the capitellum in all views. If that is not the case, then there is suspicion of radial head subluxation or dislocation.", F14,
  x="elbow radiographs for all forearm fractures"),
N("Acute adult Monteggia fracture-dislocations are treated with {{c1::ORIF of the ulna}} and closed reduction of the radial head.",
  "For acute Monteggia fracture dislocations, ORIF of the ulna and closed reduction of the radial head is currently the accepted treatment of choice.", F14),
N("Persistent radial head subluxation after Monteggia fixation means the {{c1::ulna}} is malreduced.",
  "A poorly reduced ulna fracture will result in persistent subluxation or dislocation of the radial head. If radial head dislocation or subluxation persists following ulnar ORIF, the reduction of the ulna should be reassessed."),
N("{{c1::Posterior interosseous}} nerve palsy occurs in up to 10% of acute Monteggia fracture-dislocations and usually resolves spontaneously.",
  "Posterior interosseous nerve palsy occurs in up to 10% of acute Monteggia fracture dislocations. The majority of them resolve spontaneously. If symptoms persist for more than 3 months, then nerve conduction studies should be obtained.",
  x="nerve conduction studies if it persists over 3 months"),
# ---------------------------------------------------------------- Galeazzi
N("A {{c1::Galeazzi}} fracture is a fracture of the distal to middle third of the radial shaft with an associated DRUJ injury.",
  "A Galeazzi fracture is a fracture of the distal to middle one-third of the radial shaft with an associated DRUJ injury. It commonly results from a fall on an outstretched arm with the forearm in pronation.", F15),
N("Radial shaft fractures more than {{c1::7.5 cm}} proximal to the lunate facet are usually not associated with DRUJ instability.",
  "Rettig and Raskin proposed that radial shaft fractures located more than 7.5 cm proximal to the lunate facet are not usually associated with DRUJ instability.",
  a="Fractures in the distal one-third or within 7.5 cm of the distal radius articular surface have a higher risk of injury to the key soft tissue constraints of the DRUJ." + G14, tags=[TG14]),
N("Galeazzi fractures are treated with {{c1::ORIF of the radial shaft}} followed by assessment of DRUJ reduction and stability.",
  "Definitive nonoperative treatment has no role in this fracture dislocation. The treatment algorithm includes open, anatomic reduction and fixation of the radial shaft, followed by assessment of DRUJ reduction and stability.", F15,
  x="no role for definitive nonoperative treatment"),
N("After Galeazzi fixation, a DRUJ that stays reduced in supination is immobilized in {{c1::supination}} for {{c2::6 weeks}}.",
  "If the DRUJ can be closed reduced and remains reduced in supination, the patient can be immobilized in supination for 6 weeks following radius ORIF.", F15),
N("After Galeazzi fixation, a reducible but unstable DRUJ is {{c1::pinned across the distal radius and ulna}} for 4 to 6 weeks.",
  "If the DRUJ is reducible but unstable following radial shaft ORIF, then it should be percutaneously fixed with pinning across the distal radius and ulna. Pins are maintained for 4 to 6 weeks and then removed in clinic."),
N("An irreducible DRUJ in a Galeazzi injury is usually blocked by the interposed {{c1::ECU}} tendon.",
  "If close reduction is impossible, then a dorsal capsulotomy is performed to remove any interposed tissue (usually the ECU tendon) and obtain adequate DRUJ reduction.",
  x="dorsal capsulotomy"),
# ---------------------------------------------------------------- 2026-10-06 additions: Orthobullets gap pass, cross-referenced to the books
N("Operative management of a distal radius fracture is indicated for {{c1::open}} fractures, {{c1::unstable}} fracture patterns, and {{c1::associated injuries}}.",
  "Operative management of distal radius fractures is indicated in: Open fractures. Unstable fracture patterns. Associated injuries. Unstable fracture patterns include volar shear fractures, flexion-type fractures, fractures with diaphyseal extension, and fractures for which adequate closed reduction cannot be obtained or maintained.",
  x="associated injuries: compartment syndrome, acute median nerve compression, polytrauma",
  a="ORIF is indicated for radiographic instability, articular margin fractures, comminuted and displaced extra-articular fractures, die-punch fractures, and progressive loss of reduction after casting." + OB),
N("Distal radius fracture patterns treated with ORIF include {{c1::Barton}}, {{c1::Smith}}, and {{c1::die-punch}} fractures.",
  "Unstable fracture patterns include volar shear fractures, flexion-type fractures, fractures with diaphyseal extension, and fractures for which adequate closed reduction cannot be obtained or maintained.", F6,
  a="ORIF indications include articular margin fractures (dorsal and volar Barton), comminuted and displaced extra-articular fractures (Smith), and die-punch fractures." + OB),
N("Radiographic signs of instability that favor ORIF include volar or dorsal {{c1::comminution}}, an associated {{c2::ulnar fracture}}, and severe osteoporosis.",
  "Patients had a higher likelihood of subsequent displacement if they presented with (1) dorsal angulation >20° as compared with the contralateral distal radius, (2) dorsal comminution, (3) age >60 years, (4) displaced, intra-articular radiocarpal fractures with >2-mm step-off, or (5) an associated ulna fracture.",
  a="Radiographic findings indicating instability: dorsal angulation over 10 degrees, volar or dorsal comminution, displaced intra-articular fracture over 2 mm, radial shortening over 3 mm, associated ulnar fracture, severe osteoporosis." + OB),
N("Progressive loss of {{c1::volar tilt}} and {{c1::radial length}} after closed reduction and casting is an indication for ORIF.",
  "Patients treated with closed reduction and immobilization should be followed closely with interval plain radiographs to ensure that reduction has been maintained. Interval displacement can result in considering operative intervention.",
  a="ORIF is indicated for progressive loss of volar tilt and radial length following closed reduction and casting." + OB),
N("The best predictor of distal radius fracture stability is the {{c1::prereduction}} radiograph.",
  "Prereduction radiographs were considered the best predictor of stability.",
  a="Prereduction radiographs are the best predictor of stability." + OB),
N("The radiographic finding most predictive of distal radius fracture instability is {{c1::radial shortening}}, followed by dorsal comminution.",
  a="Radial shortening is the most predictive of instability, followed by dorsal comminution." + OB),
N("Acceptable distal radius alignment is under {{c1::5 mm}} of radial shortening and dorsal angulation under {{c2::5 degrees}} or within 20 degrees of the contralateral side.",
  "Extra-articular distal radius fractures with less than 5 mm of radial shortening and dorsal angulation of less than 5° or within 20° of the contralateral side can continue to be treated nonoperatively.",
  x="step-off under 2 mm<br>radial inclination change under 5 degrees",
  m="Can tolerate volar tilt of 0 to 11 degrees, radial shortening of 5 mm, articular incongruity 1 mm." + MK,
  a="Acceptable criteria: under 5 mm of shortening, radial inclination change under 5 degrees, step-off under 2 mm, dorsal angulation under 5 degrees or within 20 degrees of the contralateral distal radius. Closed treatment is indicated for extra-articular fractures with under 3 mm of shortening and dorsal angulation under 10 degrees." + OB),
N("The {{c1::volar ulnar corner}} of the distal radius supports the volar lunate facet, and leaving it unfixed risks {{c2::volar carpal subluxation}}.",
  "The volar lip of the lunate facet is particularly significant in maintaining normal alignment of the carpus.", F1, x="critical corner",
  a="The volar ulnar corner, or critical corner, supports the volar lunate facet through its strong radiolunate ligament attachments; failure to address this fragment can result in volar carpal subluxation." + OB),
N("The {{c1::short radiolunate}} ligament originates from the lunate facet of the distal radius and is important for radiocarpal stability.",
  "The intermediate column is the ulnar side of the distal radius, including the lunate fossa and the sigmoid notch. It is the attachment point for the dorsal radiocarpal ligaments, short radioulnar ligament, and radiolunate ligament.", F1,
  a="Intermediate column: origin of the short radiolunate ligament, important for radiocarpal joint stability." + OB),
N("The {{c1::radioscaphocapitate}} ligament, anchored on the radial styloid, prevents ulnar translation of the carpus.",
  "It supports the carpus and prevents its translation on the sagittal plane by functioning as a buttress radially and as an anchor for the radioscaphocapitate ligament, resisting carpal translation ulnarly. The radiocarpal joint capsule, radial collateral ligament of the wrist, and the radioscaphocapitate ligament originate from the tip of the styloid process.", F1,
  a="The radioscaphocapitate ligament attaches to the radial column and prevents ulnar translation of the carpus." + OB),
N("Soft tissue injuries accompany {{c1::70%}} of distal radius fractures, most often a {{c2::TFCC}} injury.",
  x="TFCC 40%, scapholunate 30%, lunotriquetral 15%",
  j="TFCC injury and DRU joint instability: Found in large percentage (40-85%) of unstable distal radius fractures." + JK,
  a="Soft tissue injuries are seen in 70%: TFCC injury 40%, scapholunate ligament injury 30%, lunotriquetral ligament injury 15%." + OB),
N("Closed reduction and percutaneous pinning is indicated for an extra-articular distal radius fracture with a stable {{c1::volar cortex}}.",
  "This method of fixation is considered in patients with simple intra-articular or unstable extra-articular fractures in the presence of adequate bone stock.", F7,
  x="adequate bone stock",
  m="Applicable for reducible extra-articular fractures and simple intra-articular fractures without metaphyseal comminution but with good bone quality." + MK,
  a="CRPP is indicated for an extra-articular fracture with a stable volar cortex." + OB),
N("External fixation of a distal radius fracture is indicated for {{c1::open}} fractures with soft tissue injury and {{c1::highly comminuted}} fractures.",
  "External fixation is mainly indicated in open fractures with significant soft tissue injury or highly comminuted fractures.", F8,
  m="Indicated for open fractures, impacted articular fractures, and metaphyseal fractures with significant comminution." + MK,
  a="External fixation: open fractures, highly comminuted fractures, medically unstable patients unable to undergo a lengthy procedure." + OB),
N("External fixation alone cannot reliably restore the normal {{c1::palmar tilt}} of the distal radius.",
  "There is also a concern that external fixation alone is not adequate in restoring alignment. If adequate fixation is not achieved with external fixation alone, additional fixation with percutaneous K-wires can be undertaken.",
  x="usually combined with pinning or plate fixation",
  a="External fixation alone cannot reliably restore 10 degrees of palmar tilt, so it is usually combined with percutaneous pinning or plate fixation." + OB),
N("A wrist-spanning external fixator for a distal radius fracture is removed at about {{c1::8 weeks}}.",
  "External fixators are removed approximately 8 weeks after application.",
  a="Limit external fixation to 8 weeks, with aggressive therapy to maintain digital motion." + OB),
N("A non-spanning external fixator requires a {{c1::large::small/large}} distal articular fragment.",
  j="Nonbridging external fixation obviates this, but requires at least 1 cm of intact volar cortex for pin purchase." + JK,
  a="Spanning external fixation is useful for fractures with a small articular fragment, non-spanning for fractures with a large articular fragment." + OB),
N("The most commonly used internal fixation for distal radius fractures is the {{c1::volar locking plate}}.",
  "Volar locking plate fixation is the most commonly used method of internal fixation for distal radius fractures and is preferred by ~85% of hand surgeons. It is indicated for both extra-articular and intra-articular fractures of the distal radius, except for intra-articular fractures with considerable comminution where articular reduction cannot be obtained.", F10,
  x="extra-articular and intra-articular fractures", a="Volar plating is preferred over dorsal plating." + OB),
N("Dorsal plating is reserved for {{c1::dorsal shear}} fractures and dorsal comminution that a volar plate cannot control.",
  "Dorsal plating is reserved for cases with significant dorsal displacement or dorsal comminution that cannot be controlled with a volar plate.",
  j="Indication: Isolated or combined dorsal articular shearing injuries that cannot be controlled using a volar plate." + JK,
  a="Dorsal plate fixation is generally reserved for dorsal shear fractures or lunate facet fractures involving the dorsal cortex." + OT + "<br>Dorsal plating is indicated for displaced intra-articular fractures with dorsal comminution." + OB),
N("After volar plating, joint penetration by screws is checked on a lateral view elevated {{c1::23 degrees}} and dorsal penetration on a {{c2::skyline}} view.",
  x="also called the facet or fossa lateral view",
  j="Modified lateral (10-30 degrees cephalic): Helps assess the articular surface and is particularly useful intraoperatively (i.e., to confirm that the joint space is free of hardware)." + JK,
  a="Assess intra-articular screws with a 23 degree elevated lateral view and dorsal cortex penetration with a skyline view." + OB
    + "<br>A fossa lateral view, which is taken by holding the forearm at 22 degrees from the plane of the hand table, allows visualization of the radiocarpal joint space to ensure no screw penetration." + OT, tags=[NF]),
N("Immobilization in extreme wrist flexion and ulnar deviation, the {{c1::Cotton-Loder}} position, risks carpal tunnel syndrome.",
  a="Avoid immobilization in extreme flexion and ulnar deviation, the Cotton-Loder position, because of the risk of carpal tunnel syndrome." + OB
    + "<br>If the external fixator is placed in excessive flexion and ulnar deviation, carpal tunnel symptoms may occur." + OT),
N("Repeat closed reduction of a distal radius fracture gives satisfactory results in under {{c1::50%}} of cases.",
  m="Greatest challenge of closed treatment is to maintain reduction, about 60% of fractures will displace in plaster." + MK,
  a="Repeat closed reductions have under 50% satisfactory results." + OB),
N("After a distal radius fracture, formal hand therapy gives no long-term benefit over a {{c1::home exercise program}}.",
  "Most patients do not require formal therapy and can follow a home exercise program.",
  a="Formal hand therapy improves DASH scores and active motion at 6 weeks but not at long-term follow-up compared with a self-directed home exercise program." + OB),
N("After a distal radius fracture, median paresthesias that persist over {{c1::24 to 48 hours}} after reduction are an indication for carpal tunnel release.",
  x="also progressive paresthesias or weak thumb opposition",
  a="Acute carpal tunnel release is indicated for progressive paresthesias, weakness in thumb opposition, or paresthesias that do not respond to reduction and last over 24 to 48 hours." + OB
    + "<br>Patients with median nerve symptoms that do not improve after reduction of the fracture should be considered for an acute carpal tunnel release." + NK),
N("Articular step-off over {{c1::1 to 2 mm}} after a distal radius fracture leads to radiocarpal arthrosis in {{c2::90%}} of young adults.",
  x="[MICHIGAN: radiographic arthritis, mostly asymptomatic; ORTHOBULLETS: symptomatic arthrosis]",
  m="Posttraumatic arthritis: Incidence of symptomatic arthritis is unknown; but articular step off of >1 mm leads to radiographic arthritis, most of which will be asymptomatic." + MK,
  j="Articular step-off: The most important determinant of outcome. An articular step-off as minimal as 1 mm can lead to pain and stiffness." + JK,
  a="90% of young adults develop symptomatic arthrosis when articular step-off is over 1 to 2 mm." + OB),
N("Radial shortening malunion of the distal radius is treated with {{c1::ulnar shortening}}.",
  x="greatest loss of wrist function among extra-articular malunions",
  j="Ulnar variance changes of 3 mm can lead to acquired positive ulnar variance, ulnar impaction syndrome, and joint instability." + JK,
  a="Radial shortening malunion is associated with the greatest loss of wrist function and degenerative change in extra-articular fractures; treatment is ulnar shortening." + OB),
]

# Orthobullets cross-references added to the Additional Resources field of the cards above (matched by the start of the rendered stem)
OBX = {
 "A volar plate placed distal to the watershed line": "FPL rupture is the most common tendon rupture with volar plates and is associated with plate placement distal to the watershed area.",
 "The intermediate column": "Intermediate column: lunate fossa, transmits load from the carpus to the forearm.",
 "The ulnar column": "Ulnar column: TFCC and distal ulna, with roles in DRUJ stability and forearm rotation.",
 "With neutral ulnar variance": "The distal radius is responsible for 80% of axial load.",
 "Normal radial height": "Radial height (AP): normal 13 mm.",
 "Normal radial inclination": "Radial inclination (AP): normal 23 degrees.",
 "Normal volar tilt": "Volar tilt (lateral): normal 11 degrees.",
 "The Fernandez classification": "Fernandez: based on mechanism of injury.",
 "The Frykman classification": "Frykman: based on radiocarpal and radioulnar joint involvement, with or without an ulnar styloid fracture.",
 "A Colles fracture": "Colles: dorsally angulated, extra-articular fracture.",
 "A Smith fracture": "Smith: volarly angulated, extra-articular fracture.",
 "A Barton fracture": "Volar and dorsal Barton: fracture-dislocation of the radiocarpal joint with an intra-articular fracture of the volar or dorsal lip.",
 "A chauffeur fracture": "Chauffeur: transverse or oblique radial styloid fracture.",
 "A die-punch fracture": "Die-punch: depressed fracture of the lunate fossa of the articular surface.",
 "A radial styloid fracture should prompt": "Radial styloid fractures indicate a higher energy mechanism.",
 "Acute carpal tunnel syndrome follows": "Median neuropathy is the most frequent neurologic complication, seen in 1-12% of low-energy and 30% of high-energy fractures.",
 "EPL rupture after a distal radius fracture is more common": "Nondisplaced distal radius fractures have a higher rate of spontaneous EPL rupture; treatment is EIP to EPL transfer.",
 "Women over 50 years": "A distal radius fracture from a low-energy mechanism is a fragility fracture that warrants bone density workup; DEXA is recommended for older patients.",
 "An ulnar styloid fracture accompanying": "Associated ulnar styloid fractures do not require fixation.",
 "The Lafontaine criteria predict": "Loss of reduction is higher with 3 or more Lafontaine criteria.",
 "In patients over 65 years": "Meta-analyses and systematic reviews show no difference in functional outcomes between closed and operative treatment in patients over 65 years.",
 "In Kapandji pinning": "Kapandji intrafocal technique: K-wires placed dorsally into the fracture are used as reduction tools, then driven into the proximal radius.",
 "Proximal external fixator pins": "Place radial shaft pins under direct visualization to avoid injury to the superficial radial nerve.",
 "Overdistraction in a wrist external fixator": "Avoid overdistraction, keeping carpal distraction under 5 mm in neutral position.",
 "In the FCR approach, dissection stays": "Palmar cutaneous nerve injury during retraction when plating the distal radius causes hyperesthesia over the base of the thenar eminence.",
 "Distal screws of a volar plate": "Volar plate screws that penetrate the dorsal cortex and sit proud dorsally are a risk factor for EPL rupture.",
 "First-generation dorsal plates": "Dorsal plating is historically associated with extensor tendon irritation and rupture.",
 "Fragment-specific fixation is used": "Volar lunate facet fragments may require fragment-specific fixation to prevent early postoperative failure.",
 "Distal radius malunion with ulnocarpal impaction": "Extra-articular angulation malunion is treated with opening wedge osteotomy, ORIF and bone grafting.",
}
for _k, _v in OBX.items():
    _hit = [c for c in NEW if upd.render(c["t"]).startswith(_k)]
    assert len(_hit) == 1, (_k, len(_hit))
    _hit[0]["a"] = (_hit[0]["a"] + "<br>" if _hit[0].get("a") else "") + _v + OB

UPD = {
 "KZMPJPnjaX": dict(add=dict(g="EPL tendon injury can occur independently of surgery with a reported incidence of 0.2% to 4% following a distal radius fracture. It is more commonly noted in nondisplaced fractures, approximately 6 to 7 weeks post injury." + GK)),
 "UTFzYddn2e": dict(add=dict(x="later analyses: no benefit of vitamin C", a="The AAOS 2010 guidelines recommend vitamin C to prevent CRPS after distal radius fracture; subsequent analyses show no benefit." + OB)),
 "VVm6jzm07c": dict(add=dict(m="Tendon rupture: Most commonly an attritional rupture of EPL in the third dorsal compartment; Tx with extensor indicis proprius transfer to EPL." + MK)),
}
DUP_OK = []
NOTES = [
 "Radial shortening: 3 mm is the operative threshold in the Grabb key points, Janis and Orthobullets; 5 mm is the limit of acceptable alignment in the Grabb text, Michigan and the Orthobullets criteria table. Carded as two cards (operative indication, acceptable alignment) with the discrepancy line in Extra; the Needs.Review tag was removed.",
 "Orthobullets statements are short paraphrases in the Additional Resources field with a link; no Orthobullets images were embedded. Orthobullets says Melone has 4 types, Grabb says five; left as Grabb states it.",
 "Orthobullets differs from the books on the normal values (radial height 13 mm), Lister tubercle position (1 cm) and carpal tunnel incidence; recorded in Extra where a card tests the number.",
 "Landmark.Studies tags were not applied (Lafontaine, Arora, Tornetta, Rettig and Raskin, Moore): PubMed could not be reached this session, so no citation was verified.",
 "Already carded elsewhere and skipped: EPL rupture timing and EIP transfer, vitamin C for CRPS, CRPS bone scan, 30 mm Hg fasciotomy threshold, ligamentotaxis, Lister tubercle and the third compartment, sigmoid notch and TFCC, palmar cutaneous branch origin.",
 "The 2025 in-service rationale PDF has no text layer and was not mined.",
 "ASPS 2023 Q226 (short-arm cast) was not scored on the examination; the card states only what the cited trial found.",
 "Janis describes the dorsal distal radius as concave and the volar surface as convex, the reverse of Grabb and Michigan. Not carded.",
 "Not carded as outside the essential scope: epidemiology, Bado type IV, Fernandez types I, III, IV and V as separate cards (the table is on the type II card), the watershed line distances, exposure steps of the FCR approach, coronoid (Regan and Morrey) and radial head management within Monteggia injuries, AO/OTA diaphyseal subtypes, implant and postoperative splint details.",
]

# ---- 2026-10-22 update run 2 (passes in ch088_r2.py)
exec(compile(open(os.path.expanduser("~/mnt/Anki/_ClaudeProject/chapters/plans/ch088_r2.py")).read(), "ch088_r2.py", "exec"))

# final scope of run 2 (passes 1 to 3), restated as a literal for scripts/figmanifest.py; identical to the value the passes compute
FIGSCOPE = ["grabb 88", "janis 75", "michigan 39", "netter 429", "netter 430", "netter 439", "netter 441", "netter 460", "optech P6-23", "greens 15", "greens 21"]
