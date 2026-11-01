import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Gap-check of the existing 137-note set against the ISE Wrist deck (2010-2024, 43 questions) and the Hoppe in-service review: Wrist", "Grabb ch 87 figures 87.1, 87.3 to 87.8, 87.10 and Table 87.1, and Janis ch 74 figures 74.3, 74.5, 74.6, 74.9, 74.18, 74.19, extracted from the PDFs"]
I = " [ASPS in-service rationale]"; H = " [Hoppe in-service review]"
J74 = upd.tag("janis", 74)
XT = dict(j=J74)
BR = "!!PSU::Board.Recall::Hand"; NF = "!!PSU::Needs.Figure::Hand"
def G(n, cap, w=450): return f'Figure 87.{n}. {cap}<br><img src="GrabbSmith9_ch87_fig87.{n}.png" style="width: {w}px;">'
def J(n, cap, w=450): return f'Figure 74.{n}. {cap}<br><img src="Janis_ch74_fig74.{n}.png" style="width: {w}px;">'
G1 = G(1, "Gilula lines outline the proximal and distal edges of the proximal row and the proximal margins of the capitate and hamate.")
G3 = G(3, "Typical avulsion fracture of the triquetrum, drawing a pooping duck sign on the lateral view.", 300)
G4 = G(4, "Capitate fracture in a 6-year-old, also showing the progression of carpal ossification.", 300)
G5 = G(5, "Radiocarpal dislocation (type II) with a large radial styloid fracture.", 500)
G6 = G(6, "Perilunate injury pattern by Mayfield and colleagues, stages I to IV.")
G7 = G(7, "Lesser arc and greater arc perilunate injuries.")
G8 = G(8, "The Tavernier maneuver.")
G10 = G(10, "Axial fracture dislocation patterns, radial (A) and ulnar (B) column injuries.")
T1 = 'Table 87.1. Herbert and Russe classifications of scaphoid fractures.<br><img src="GrabbSmith9_ch87_table87.1.png" style="width: 500px;">'
J3 = J(3, "The ligamentous anatomy of the volar (A) and dorsal (B) wrist.", 500)
J5 = J(5, "Dorsal intercalated segment instability (DISI) and volar intercalated segment instability (VISI).", 300)
J6 = J(6, "Scapholunate angle.", 300)
J9 = J(9, "Intrinsic (A) and extrinsic (B) ligaments.", 500)
J18 = J(18, "The space of Poirier.", 300)
J19 = J(19, "The spilled teacup sign indicates volar displacement of the lunate.", 300)
G784 = 'Figure 78.4. The triangular fibrocartilage complex, an arrangement of seven soft-tissue structures of the ulnar wrist.<br><img src="GrabbSmith9_ch78_fig78.4.png" style="width: 500px;">'
WAT = ('<br><b>Table. Watson classification of scapholunate advanced collapse.</b><br><table border="1" cellpadding="3" style="border-collapse:collapse;"><tr><th>Stage</th><th>Arthritis</th></tr>'
       '<tr><td>I</td><td>Scaphoid and radial styloid</td></tr><tr><td>II</td><td>Scaphoid and entire scaphoid facet of the radius</td></tr><tr><td>III</td><td>Capitate and lunate</td></tr></table>')

def c(t, a, x="", **k): return dict(t=t, x=x, a=a, tags=[BR], **k)
NEW = [
c("In a lunate dislocation, the only ligament still attached to the lunate is the {{c1::short radiolunate}} ligament.",
  "This patient has type IV perilunate dislocation, or lunate dislocation. This represents a complete disruption of the ligamentous stabilizers about the lunate except for the maintained short radiolunate ligament that the lunate rotates on."+I, "the lunate rotates on it into the carpal tunnel", j=J3),
c("In SLAC wrist, arthritis begins at the {{c1::radioscaphoid}} joint and spares the {{c2::radiolunate}} joint until advanced stages.",
  "With scapholunate ligament tears, arthritis occurs in a predictable sequence. This initially begins in the radioscaphoid joint, followed by the scaphocapitate joint and the capitolunate joint. The radiolunate joint is typically spared until advanced stages."+I+WAT, "then scaphocapitate and capitolunate"),
c("Watson stage {{c1::III}} SLAC wrist is arthritis between the capitate and lunate.",
  "The Watson classification is as follows: Stage I: Arthritis between scaphoid and radial styloid. Stage II: Arthritis between scaphoid and entire scaphoid facet of the radius. Stage III: Arthritis between capitate and lunate."+I+WAT),
c("Four-corner arthrodesis fuses the {{c1::capitate, lunate, triquetrum, and hamate}}.",
  "Four-corner arthrodesis (capitate-lunate-triquetrum-hamate) with scaphoid silicone prosthetic replacement (silicone replacement later omitted) was Watson and Ballet's recommended surgical treatment and preferred over proximal row carpectomy."+I+"<br>Scaphoradial arthritis in SLAC wrist with preserved radiolunate articulation - 4 corner fusion"+H, "with scaphoid excision"),
c("Proximal row carpectomy requires intact cartilage on the {{c1::capitate head}} and the lunate fossa of the radius.",
  "Proximal row carpectomy is a salvage wrist procedure that can be used in some cases of SLAC wrist. The proximal carpal bones of the wrist (scaphoid, lunate, and triquetral) are removed, and the capitate head is allowed to rest in the lunate fossa of the radius. In order for this procedure to be successful, the capitolunate joint should be free of arthritis. The patient should have preservation of cartilage on the capitate head and the lunate fossa of the radius, as this forms the new articulation of the wrist."+I+"<br>Capitolunate articulation must be preserved in order to perform PRC"+H, "capitolunate joint free of arthritis"),
c("The gold standard for diagnosing scapholunate ligament injury is {{c1::wrist arthroscopy}}.",
  "Arthroscopy is considered the gold standard for the diagnosis of scapholunate and other intercarpal ligament injuries as the injury is directly visualized. Studies show that MRI is only about 70% sensitive but highly specific (close to 100%) for scapholunate ligament tears."+I, "MRI: about 70% sensitive, highly specific"),
c("Dynamic scapholunate instability has normal static radiographs because the {{c1::secondary stabilizing}} ligaments are intact.",
  "Disruption of the dorsal SLIL alone will result in changes in wrist mechanics, but the presence of the intact secondary stabilizing ligaments will prevent changes seen on a normal static x-ray study, such as scapholunate dissociation or an increased scapholunate angle. Stress view x-ray studies, such as the clenched-pencil view, should be obtained when dynamic instability is suspected in the setting of a normal static x-ray study series."+I+"<br>Secondary stabilizing ligaments can mask SL ligament injury on XR"+H, "stress views: clenched fist, clenched pencil"),
c("Prophylactic antibiotics are not necessary for clean hand surgery lasting less than {{c1::2 hours}}.",
  "Level I evidence exists that demonstrates prophylactic antibiotics are not necessary for clean Hand Surgery cases lasting less than 2 hours. Although there has been concern regarding diabetes and surgical infection risk, this has not been demonstrated in larger studies with multivariate analyses."+I, "diabetes does not change this"),
c("The scaphoid view is a posteroanterior view with the wrist in {{c1::ulnar deviation}} and the beam angled 20 degrees.",
  "The scaphoid oblique view is a posteroanterior (PA) view with the wrist in ulnar deviation and the beam angled 20 degrees distal to proximal. This view often will show scaphoid fractures not seen on standard PA, oblique, or lateral views.<br>The optimal position of the wrist when imaging scaphoid fractures includes ulnar deviation and wrist extension, which allows for evaluation of the long axis of the scaphoid."+I, "ulnar deviation and extension show the long axis of the scaphoid"),
c("Nondisplaced distal pole and tubercle scaphoid fractures are treated with immobilization alone for {{c1::6 to 12 weeks}}.",
  "Nondisplaced distal pole and tubercle fractures are felt to be more stable and can be treated with immobilization alone for 6 to 12 weeks. In addition, these fractures often have small fragments that are not as amenable to compression screw fixation."+I),
c("The stalk of a dorsal wrist ganglion usually originates at the {{c1::scapholunate}} interval.",
  "Sixty to 70% of ganglion cysts are found in the dorsal aspect of the wrist. Dorsal wrist ganglion cysts usually communicate with the joint by a stalk. This stalk usually originates at the scapholunate interval. Thirteen to 20% of ganglia are found on the volar aspect of the wrist, and they usually arise from the radioscaphoid, scapholunate, scaphotrapezial, or metacarpotrapezial joint, in decreasing order of frequency."+I, "60-70% of ganglia are dorsal, 13-20% volar"),
c("The dart-thrower's motion, from radial deviation in extension to ulnar deviation in flexion, occurs through the {{c1::midcarpal}} joint.",
  "The dart-thrower's motion, moving from radial deviation in extension to ulnar deviation in flexion, minimizes the movement between the scaphoid and lunate. Studies have shown that during movement in this axis, the bones of the proximal carpal row (scaphoid, lunate, triquetrum), remain practically stationary, and motion occurs primarily through the midcarpal joint."+I, "proximal row nearly stationary<br>used in rehabilitation after scapholunate repair"),
c("Vascularity of the proximal pole of the scaphoid is best assessed with {{c1::MRI}} with gadolinium.",
  "MRI (particularly with gadolinium enhancement) would be the best imaging study for evaluating the blood supply to the scaphoid fragment and looking for the presence of avascular necrosis. Direct intraoperative visualization of bleeding of the fragment has also been advocated in assessing vascularity."+I),
c("A scaphoid malunion with a lateral intrascaphoid angle over {{c1::45 degrees}} is treated with an opening wedge bone graft.",
  "Treatment of a scaphoid malunion or humpback nonunion deformity by means of an opening interposition wedge bone graft is indicated when the lateral intrascaphoid angle is greater than 45 degrees. Normally, this angle is 30 to 40 degrees."+I+"<br>In suspected malunions, intrascaphoid angle of 45 degrees prompts opening wedge osteotomy"+H, "normal 30 to 40 degrees"),
c("After the scaphoid and triquetrum, the next most commonly fractured carpal bone is the {{c1::trapezium}}.",
  "The most common carpal bone fracture incidences in order of frequency are scaphoid, triquetral, trapezium, lunate, and hamate."+I+"<br>Order of frequency of carpal fx: scaphoid, triquetrum, trapezium, lunate, hamate"+H, "then lunate and hamate"),
c("The ligament most important in preventing radial subluxation of the thumb metacarpal at the CMC joint is the {{c1::anterior oblique}} ligament.",
  "The complex range of motion of the thumb basal joint is achieved through stability from 16 ligaments. Of the choices given, only the anterior oblique ligament is in the thumb at the basal joint. It has been found to be the most important preventative measure against radial subluxation in cases of CMC arthritis in biomechanical studies."+I, "also called the volar beak ligament"),
c("Trapeziectomy alone gives pain relief and function {{c1::equal}} to trapeziectomy with ligament reconstruction and tendon interposition.",
  "Meta-analysis has demonstrated that simple trapeziectomy is equally beneficial in terms of pain relief and function as trapeziectomy with ligament reconstruction and tendon interposition."+I),
c("Thumb basal joint subluxation is shown on the {{c1::Eaton}} stress view, with the radial borders of the thumb tips pressed together.",
  "The Eaton stress view is done with the radial borders of the thumb distal phalanges pressed together. It is a posteroanterior view and assesses laxity of the basal joint as demonstrated by subluxation of the thumb metacarpal on the trapezium."+I),
]

UPD = {}
def fig(guid, rm=True, **flds):
    d = UPD.setdefault(guid, {}); d.setdefault("add", {}).update(flds)
    if rm: d["tags_rm"] = [NF]
    if "j" in flds: d.setdefault("tags_add", []).append(J74)
for _g in ("x7hDDx+WCJ", "3htJ8lVuch", "fv36ES0SmZ", "bUuKINq1mE"): fig(_g, g=G1)
fig("eOeStKjBQX", j=J3); fig("vpH5h151V1", j=J3); fig("ZxXR1lnSqH", rm=False, j=J3)
fig("EARQE6yrWe", g=G784, j=J3)
fig("sFr5rWqHYC", j=J18); fig("2ArFxA96Qh", rm=False, j=J18)
fig("Z0DAQyDk7S", j=J9)
fig("FIzQN9Ctaj", j=J6); fig("oH8h1EQxSd", j=J5+"<br>"+J6); fig("K4/EVWsTw4", j=J5+"<br>"+J6)
for _g in ("MY0/2N5yLu", "GAh4D+e6P0", "XI/BtdkNSO", "1wIFKPq/Zs"): fig(_g, g=T1)
fig("m76TNRptU3", rm=False, g=T1)
fig("LFVn6s/CEr", g=G3); fig("T/pRL7eKvw", rm=False, g=G4)
fig("q2qx70BDhE", g=G5); fig("bmaqoEFrJ3", rm=False, g=G5)
fig("eFUrvxvwtF", j=J19)
fig("xVeSiN0Ay7", g=G6); fig("ni+T4CE7Xo", g=G7); fig("9cpjh74cxR", g=G7); fig("NJ+T35BU7e", g=G8)
fig("ouJrF//Ces", g=G10); fig("dIXr0mgove", g=G10); fig("aA3I/8PEth", rm=False, g=G10)
UPD["LgR13a0nlg"] = dict(add=dict(a="The triquetral is the second most commonly fractured carpal bone. Most triquetral fractures are dorsal ridge fractures that appear as avulsion fractures on lateral view wrist x-ray studies."+I), tags_add=[BR])
UPD["r8fa8I3XHe"] = dict(add=dict(a="The carpal tunnel view is a hyperextended wrist view displaying the carpal bone to carpal tunnel relationships. This view allows visualization of the hook of the hamate and the pisotriquetral joint."+I), tags_add=[BR])
DUP_OK = []
NOTES = [
 "Gap-check only: the chapter already had 137 notes from Grabb and none carried a figure. Eighteen facts from the in-service Wrist deck and the Hoppe review were added (SLAC wrist and its salvage procedures, scapholunate diagnosis, scaphoid imaging and malunion, ganglion, dart-thrower's motion, thumb basal joint).",
 "Figures: eight Grabb ch 87 figures and Table 87.1 (cropped as an image because it contains drawings) were extracted, plus six Janis ch 74 figures for the ligament, scapholunate angle, DISI and VISI, space of Poirier and spilled teacup cards. They went on 32 existing cards and one new card, and 25 cards lost their Needs.Figure tag.",
 "Still Needs.Figure::Hand (no figure in Grabb, Janis or Michigan): 8hnyqtcYBM scaphoid poles, 3zWGRYXsxN scaphoid blood supply, bwOGQeIOEl SNAC progression, RdDye6rkSR humpback deformity, KTWSLR/Jw+ Terry Thomas sign, PyTfrMywnv cortical ring sign. Janis prints captions for the last two (figures 74.11 and 74.12) but the images are missing from this PDF.",
 "The in-service rationale gives scapholunate diastasis and interval in centimetres (over 2 cm, 1.5 cm normal), which is an obvious unit error; those numbers were not carded. The existing card CsvIvDNdYR (up to 5 mm) stands.",
 "Thumb basal joint arthritis items in the Wrist deck were limited to three cards; Eaton staging and the choice of arthroplasty belong to a chapter with no card set yet.",
]

# ---- figure rerun (U.9), started 2026-10-14 overnight session; scope decisions only so far (Texts PDFs not mounted)
NOTES += [
 "Figure rerun scope (2026-10-14, overnight, decided without Kim): figures/chapter_scopes.json entry 87 corrected. Removed greens 17 (Wrist and Hand Arthroscopy, 110 figures: a combined chapter whose figures are mostly TFCC repair, ganglion, synovectomy, thumb CMC and arthroscopic partial fusion technique) and review_prs 19 (Carpal Injuries and Hand Arthritis: figures 19.7 to 19.9 and tables 19.3 and 19.4 are RA and arthrodesis). Per the U.9 combined-chapter lesson, their wrist figures (Green's 17.38 Geissler grades, Review of PRS 19.1 to 19.6, tables 19.1 and 19.2) are to be placed on the relevant cards without the book chapters entering FIGSCOPE. Green's 17 is the natural scope of Grabb 94 (Ligament Injuries of the Wrist), which has no card set yet.",
 "Added Netter plates 442 (Carpal Bones), 443 (Movements of Wrist), 444 and 445 (Ligaments of Wrist) and 447 (Wrist and Hand: Radiographs) to the scope. Plate 446 (Bones of Wrist and Hand) is left for chapter 78.",
 "Grabb 94 has no cards, so the carpal instability chapters (Janis 74, Green's 13, OpTech P6-15, P6-16, P6-20, P6-21) stay in this chapter's scope.",
]

# ======================= figure rerun (U.9), pass 1 of 4 (2026-10-14): Grabb 87, Janis 73 and 74, Netter 442 to 445 and 447 =======================
import figrun
SOURCES += ["Figure rerun pass 1: Grabb ch87 figures 87.1 to 87.10, Janis ch73 and ch74 figures and Tables 74.1 to 74.4 (typed from the page images), Netter plates 442 to 445 and 447, Review of PRS ch19 Figures 19.3 to 19.6"]
TJ73 = upd.tag("janis", 73); TRP19 = upd.tag("review", 19)
_TB = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
def _tbl(cap, head, rows, foot=""):
    h = ("<tr>" + "".join(f"<th>{c}</th>" for c in head) + "</tr>") if head else ""
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<b>{cap}</b><br>" + _TB + h + b + "</table>" + (f"<br>{foot}" if foot else "")
def _fig(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
K = {}
def _k(key, col, cap, file, w=450, tags=()): K[key] = (col, _fig(cap, file, w), file, list(tags))
def _e(key, col, html, file, tags=()): K[key] = (col, html, file, list(tags))          # a figure already in the collection: reuse its html and file name
def _t(key, col, html, ident, tags=()): K[key] = (col, html, ident, list(tags))
# figures already in the collection (placed by the October gap-check), propagated by file name
_e("G1", "g", G1, "GrabbSmith9_ch87_fig87.1.png"); _e("G3", "g", G3, "GrabbSmith9_ch87_fig87.3.png"); _e("G4", "g", G4, "GrabbSmith9_ch87_fig87.4.png")
_e("G5", "g", G5, "GrabbSmith9_ch87_fig87.5.png"); _e("G6", "g", G6, "GrabbSmith9_ch87_fig87.6.png"); _e("G7", "g", G7, "GrabbSmith9_ch87_fig87.7.png")
_e("G8", "g", G8, "GrabbSmith9_ch87_fig87.8.png"); _e("G10", "g", G10, "GrabbSmith9_ch87_fig87.10.png"); _e("T1", "g", T1, "GrabbSmith9_ch87_table87.1.png")
_e("J3", "j", J3, "Janis_ch74_fig74.3.png", [J74]); _e("J5", "j", J5, "Janis_ch74_fig74.5.png", [J74]); _e("J6", "j", J6, "Janis_ch74_fig74.6.png", [J74])
_e("J9", "j", J9, "Janis_ch74_fig74.9.png", [J74]); _e("J18", "j", J18, "Janis_ch74_fig74.18.png", [J74]); _e("J19", "j", J19, "Janis_ch74_fig74.19.png", [J74])
_e("G784", "g", G784, "GrabbSmith9_ch78_fig78.4.png")
# new extractions (all looked at on contact sheets sh87a to sh87e)
_k("G2", "g", "Figure 87.2. A 21-year-old man with a displaced scaphoid waist fracture after a road traffic accident (A and B). The fracture was managed by percutaneous screw fixation. Postoperative radiographs reveal progressive union 1 (C) and 6 (D) months from surgery.", "GrabbSmith9_ch087_fig87.2.png", 500)
_k("G9", "g", "Figure 87.9. Injury in a 35-year-old man who fell from a height. He was diagnosed with a lesser arc perilunate injury (A and B) that was successfully reduced by Tavernier maneuver (C and D). The definitive treatment was managed by combined dorsal and volar approaches to repair the SL- and LT-ligaments (E and F). The carpal alignment was secured with temporary K-wires across the scapholunate, lunotriquetral, and scaphocapitate joints for 8 weeks before starting progressive rehabilitation (G and H).", "GrabbSmith9_ch087_fig87.9.png", 500)
_k("J731", "j", "Figure 73.1. Relative incidence of carpal bone fractures.", "Janis_ch073_fig73.1.png", 300, [TJ73])
_k("J732", "j", "Figure 73.2. Mechanisms of scaphoid fracture. A, Hyperextension. B, Axial load.", "Janis_ch073_fig73.2.png", 450, [TJ73])
_k("J733", "j", "Figure 73.3. Typical mechanism of injury for hook of the hamate fractures.", "Janis_ch073_fig73.3.png", 300, [TJ73])
_k("J734", "j", "Figure 73.4. Anvil mechanism resulting in capitate body fracture.", "Janis_ch073_fig73.4.png", 450, [TJ73])
_k("J741", "j", "Figure 74.1. Carpal instability dissociative (CID).", "Janis_ch074_fig74.1.png", 300, [J74])
_k("J742", "j", "Figure 74.2. Carpal instability nondissociative (CIND) represents radiocarpal and/or midcarpal joint instability with no break between bones within either the proximal carpal or distal carpal row.", "Janis_ch074_fig74.2.png", 300, [J74])
_k("J744", "j", "Figure 74.4. A, Volar ligaments of the wrist. B, Dorsal ligaments of the wrist.", "Janis_ch074_fig74.4.png", 500, [J74])
_k("J747", "j", "Figure 74.7. Greater arc injuries are fractures that involve the wrist’s zone of vulnerability that includes the radial styloid, scaphoid, capitate, triquetrum, and the ulnar styloid. Lesser arc injuries sit within the greater arc, centered on the lunate; lesser arc injuries are pure ligamentous perilunate injuries.", "Janis_ch074_fig74.7.png", 300, [J74])
_k("J748", "j", "Figure 74.8. Stages of progressive perilunar instability. (I, scapholunate failure; II, capitolunate failure; III, lunotriquetral failure; IV, dorsal radiocarpal ligament failure.)", "Janis_ch074_fig74.8.png", 300, [J74])
_k("J7410", "j", "Figure 74.10. Watson (scaphoid shift) test.", "Janis_ch074_fig74.10.png", 300, [J74])
_k("J7415", "j", "Figure 74.15. Tenodesis reconstruction of scapholunate joint. (FCR, flexor carpi radialis.)", "Janis_ch074_fig74.15.png", 450, [J74])
_k("J7417", "j", "Figure 74.17. Gilula’s arcs are smooth arcs that are formed by normal proximal (1) and distal (2) joint surfaces of the proximal carpal row and the normal proximal joint surface of the capitate and hamate (3).", "Janis_ch074_fig74.17.png", 300, [J74])
_k("J7420", "j", "Figure 74.20. Tavernier’s method for reduction of perilunate dislocations. 1, Apply manual traction on the slightly extended wrist. 2, Stabilize the lunate volarly with a thumb, and slowly flex the wrist without releasing traction until a snap occurs. This indicates that the proximal pole of the capitate has overcome the dorsal lip of the lunate. 3, Release traction and bring the wrist back to neutral or slight flexion. Check reduction with a radiograph.", "Janis_ch074_fig74.20.png", 450, [J74])
_k("J7421", "j", "Figure 74.21. Axial fracture dislocations of the carpus.", "Janis_ch074_fig74.21.png", 450, [J74])
_k("J7423", "j", "Figure 74.23. Portal anatomy.", "Janis_ch074_fig74.23.png", 500, [J74])
_k("J7424", "j", "Figure 74.24. Portal anatomy with skin landmarks.", "Janis_ch074_fig74.24.png", 500, [J74])
_k("J7425", "j", "Figure 74.25. Arthroscopic images. A, Normal scapholunate joint. B, Abnormal scapholunate joint, Geissler stage 3 (width of probe).", "Janis_ch074_fig74.25.png", 450, [J74])
_k("J7426", "j", "Figure 74.26. Anatomic depiction of Palmer’s classification system.", "Janis_ch074_fig74.26.png", 300, [J74])
_k("N442", "n", "Netter Plate 442. Carpal bones.", "Netter_plate442.png", 500)
_k("N443", "n", "Netter Plate 443. Movements of wrist.", "Netter_plate443.png", 500)
_k("N444", "n", "Netter Plate 444. Ligaments of wrist.", "Netter_plate444.png", 500)
_k("N445", "n", "Netter Plate 445. Ligaments of wrist (continued).", "Netter_plate445.png", 500)
_k("N447", "n", "Netter Plate 447. Wrist and hand: radiographs.", "Netter_plate447.png", 500)
_k("R193", "a", "Review of PRS Figure 19.3. Gilula’s lines, showing the greater arc and lesser arc of the carpal bones.", "ReviewPRS_ch019_fig19.3.png", 300, [TRP19])
_k("R194", "a", "Review of PRS Figure 19.4. A perilunate dislocation (arrow), when the lunate stays in its fossa, whereas the rest of the wrist subluxes dorsally.", "ReviewPRS_ch019_fig19.4.png", 300, [TRP19])
_k("R195", "a", "Review of PRS Figure 19.5. The telltale spilled tea cup sign (arrow), an indication of lunate dislocation.", "ReviewPRS_ch019_fig19.5.png", 300, [TRP19])
_k("R196", "a", "Review of PRS Figure 19.6. Mayfield classification. (A) Greater arc injuries involve a fracture of any bone in the sequence—the radial styloids, scaphoid, capitate, hamate, or triquetrum. Lesser arc injuries do not involve a fracture and are only ligamentous injuries. (B) Mayfield’s stages I to IV showing a progressive sequence of injuries ending with a complete perilunate dislocation (arrows).", "ReviewPRS_ch019_fig19.6.png", 500, [TRP19])
# tables typed from the page images (Janis pp. 1061, 1065, 1075 and 1076)
TJ741 = _tbl("Table 74.1. Analysis of Carpal Instability.",
 ["Category I: Chronicity", "Category II: Constancy<sup>a</sup>", "Category III: Etiologic factors", "Category IV: Location", "Category V: Direction", "Category VI: Pattern"], [
 ["Acute &lt;1 week (i.e., maximum primary healing potential)", "Static<sup>b</sup>", "Congenital", "Radiocarpal", "VISI", "CID"],
 ["Subacute 1–6 weeks (i.e., some primary healing potential)", "Dynamic<sup>c</sup>", "Traumatic", "Intercarpal", "DISI", "CIND"],
 ["Chronic 6 weeks (i.e., little primary healing potential; surgical repair or reconstruction needed)", "", "Inflammatory<br>Arthritis<br>Neoplastic<br>Iatrogenic<br>Miscellaneous<br>Combinations",
  "Midcarpal<br>Carpometacarpal<br>Specific bone(s)<br>Specific ligament(s)", "Ulnar<br>Radial<br>Ventral<br>Dorsal<br>Proximal<br>Distal<br>Rotary<br>Combinations", "Combinations (CIC)<br>CIA"]],
 foot="<sup>a</sup>This category also includes the concept of severity.<br><sup>b</sup>Irreducible or reducible; ease of reducibility and degree of displacement may also be considered.<br>"
      "<sup>c</sup>Degree of load required to cause displacement may also be considered. <i>CIA</i>, carpal instability adaptive; a carpal instability pattern that exists because the carpal bones have adapted to an extended deformity (e.g., a distal radius malunion); "
      "<i>CIC</i>, combination of carpal instability dissociative (CID) and carpal instability nondissociative (CIND) (e.g., perilunate and axial injuries include both capsular [CIND] and intercarpal [CID] components.); <i>DISI</i>, dorsal intercalated segment instability; <i>VISI</i>, volar intercalated segment instability (volar flexion instability).<br>"
      "(Data from Larsen CF, Amadio PC, Gilula LA, et al. Analysis of carpal instability: I. Description of the scheme. J Hand Surg 1995; 20:757–764.)")
TJ743 = _tbl("Table 74.3. Surgical Treatment of Scapholunate Injuries.", ["Type", "Radiographic presentation", "Treatment"], [
 ["Subacute", "Dynamic deformity<sup>a</sup>", "Conservative (splinting), arthroscopic pinning, capsulodesis"],
 ["Acute", "Static deformity", "Open repair of SLIL"],
 ["Late (chronic)", "Static deformity", "Open repair of SLIL and capsulodesis, capsulodesis alone, tenodesis alone, intercarpal fusion (STT or SC)"]],
 foot="Abbreviations: <i>SC</i>, scaphocapitate; <i>SLIL</i>, scapholunate interosseous ligament; <i>STT</i>, scaphotrapeziotrapezoid.<br><sup>a</sup>Dynamic deformity is present during stress (motion radiographs); positive clinical stress testing, positive arthroscopy, but negative arthrogram and normal static radiographs.<br>"
      "(Data from Walsh JJ, Berger RA, Cooney WP. Current status of scapholunate interosseous ligament injuries. J Am Acad Orthop Surg 2002; 10:32–42.)")
TJ744 = _tbl("Table 74.4. Wrist Arthroscopy Portals.", ["Portal name", "Location", "Purpose", "Risks"], [
 ["1–2", "Dorsum of the snuffbox, just radial to the EPL tendon", "Not commonly used<br>Inflow<br>Access to the radial styloid, scaphoid, lunate, and articular surface of the distal radius", "Injury to the radial artery"],
 ["3–4", "Between the EPL and EDC, just distal to Lister’s tubercle", "Established first<br>Main radiocarpal arthroscopic viewing portal", "Injury to EPL or EDC"],
 ["4–5", "Between the EDC and EDM in line with the ring metacarpal, slightly proximal to the 3–4 portal", "Main radiocarpal instrumentation portal<br>Visualization of the TFCC", "Injury to EDC or EDM"],
 ["6R", "Radial side of the EDU tendon", "Instrumentation portal<br>Visualize the triangular fibrocartilage and the ulnolunate, ulnotriquetral, and lunotriquetral ligaments", "Injury to the dorsal sensory branch of ulnar nerve"],
 ["6U", "Ulnar side of the ECU tendon", "Dorsal rim of the TFCC or for instrumentation when debriding the volar LTIL", "Injury to the dorsal sensory branch of the ulnar nerve"],
 ["Radial midcarpal", "Radial side of the third metacarpal axis proximal to the capitates, in a soft depression between the capitate and scaphoid", "Visualization of the STT joint, scapholunate articulation, and distal pole of the scaphoid", "Injury to the ECRB and EDC tendons"],
 ["Ulnar midcarpal", "1 cm distal to the 4–5 portal, aligned with the fourth metacarpal, at the lunotriquetral–capitate–hamate joint", "Visualization of distal lunate, lunotriquetral, and triquetrohamate articulation", "Injury to the EDC and EDM tendons"],
 ["Scaphotrapeziotrapezoid", "Midshaft axis of the index metacarpal, just ulnar to the EPL at the level of the STT joint", "Visualization of scaphotrapezial and scaphotrapezoid joints<br>Debridement of the STT joint", "Injury to the small branches of the radial nerve<br>Injury to the radial artery"],
 ["Triquetrohamate", "Just ulnar to the ECU tendon at the level of the triquetrohamate joint", "Inflow/outflow<br>Visualization, debridement of the TH joint", "Injury to the dorsal cutaneous branch of the ulnar nerve"],
 ["Volar radial", "Just radial to the flexor carpi radialis tendon at the proximal wrist flexion crease", "Visualization of the DRCL and the volar aspect of the SLIL<br>Visualization during DRUJ fracture reduction", "Safe zone of 3 mm in all directions with respect to volar cutaneous branch of the median nerve (ulnarly) and radial artery (radially)"],
 ["Volar ulnar", "Interval between flexor tendons and flexor carpi ulnaris and the ulnar neurovascular bundle", "Visualization of ulnar sling mechanism, dorsal radio-ulnar ligament, and volar aspect of the lunotriquetral ligament", "Portal lies just radial to the ulnar artery"]],
 foot="Abbreviations: <i>DRCL</i>, dorsal radiocarpal ligament; <i>DRUJ</i>, distal radioulnar joint; <i>ECRB</i>, extensor carpi radialis brevis; <i>ECU</i>, extensor carpi ulnaris; <i>EDC</i>, extensor digitorum communis; <i>EDM</i>, extensor digiti minimi; <i>EDU</i>, extensor digiti ulnaris; "
      "<i>EPL</i>, extensor pollicis longus; <i>LTIL</i>, lunotriquetral interosseous ligament; <i>SLIL</i>, scapholunate interosseous ligament; <i>STT</i>, scaphotrapeziotrapezoid; <i>TFCC</i>, triangular fibrocartilage complex; <i>TH</i>, triquetrohamate.<br>"
      "(Data from Wolf JM, Dukas A, Pensak M. Advances in wrist arthroscopy. J Am Acad Orthop Surg 2012; 20:725–734.)")
_t("TJ741", "j", TJ741, "Table 74.1. Analysis of Carpal Instability.", [J74]); _t("TJ743", "j", TJ743, "Table 74.3. Surgical Treatment of Scapholunate Injuries.", [J74])
_t("TJ744", "j", TJ744, "Table 74.4. Wrist Arthroscopy Portals.", [J74])

# out-of-scope figures that show a card's fact better (Grabb 94 and 106 have no cards of their own; Green's 12, 16 and 17 and Neligan V6-18 placed singly)
TG12, TG16, TG17 = upd.tag("greens", 12), upd.tag("greens", 16), upd.tag("greens", 17)
_k("G941", "g", "Figure 94.1. Ligaments of the wrist. A. Dorsal extrinsic and intrinsic ligaments. B. Volar extrinsic and intrinsic ligaments. DIC, dorsal intercarpal ligament; DRC, dorsal radiocarpal ligament; LRL, long radiolunate; LT, lunotriquetral; RSC, radioscaphocapitate; SL, scapholunate; SRL, short radiolunate.", "GrabbSmith9_ch094_fig94.1.png", 500)
_k("G942", "g", "Figure 94.2. Triangular fibrocartilage complex and related anatomy.", "GrabbSmith9_ch094_fig94.2.png", 450)
_k("G943", "g", "Figure 94.3. Gilula arcs. Proximal (1) and distal (2) arcs of the scaphoid, lunate, and triquetrum.", "GrabbSmith9_ch094_fig94.3.png", 300)
_k("G944", "g", "Figure 94.4. Calculation of scapholunate angle. SL angle is calculated by a line bisecting the lunate and along the longitudinal axis of the scaphoid. The intersecting angle is normally 30° to 60°. DISI deformity is present with angles greater than 60°. VISI deformity, shown in this image, is present with angles less than 30°.", "GrabbSmith9_ch094_fig94.4.png", 300)
_k("G945", "g", "Figure 94.5. Wrist radiographs in static scapholunate instability. A. Signet ring sign from flexed scaphoid and Terry-Thomas sign from widening of scapholunate (SL) interval. B. Lateral image showing flexion of the scaphoid relative to the lunate with increased SL angle.", "GrabbSmith9_ch094_fig94.5.png", 450)
_k("G946", "g", "Figure 94.6. Scapholunate advanced collapse (SLAC) arthritis stages. OA, osteoarthritis.", "GrabbSmith9_ch094_fig94.6.png", 500)
_k("G947", "g", "Figure 94.7. Common techniques for scapholunate ligament reconstruction.", "GrabbSmith9_ch094_fig94.7.png", 500)
_k("G948", "g", "Figure 94.8. Perilunate arc injuries. Lesser arc injuries are pure ligamentous injuries affecting the ligaments surrounding the lunate. Greater arc injuries transcend the bones of the lunate including, most commonly, the radial styloid and scaphoid and may also include the capitate, hamate, and triquetrum.", "GrabbSmith9_ch094_fig94.8.png", 300)
_k("G949", "g", "Figure 94.9. Mayfield classification of progressive perilunate instability. Stage I is disruption of the scapholunate articulation. Stages II and III are separation of the capitolunate and lunotriquetral joints. Stage IV is a volar lunate dislocation.", "GrabbSmith9_ch094_fig94.9.png", 300)
_k("G9410", "g", "Figure 94.10. Palmer classification of TFCC injury. A class 1A lesion involves a tear in the central, horizontal portion of the TFCC. A class 1B lesion is a tear of the TFCC from the distal ulna with or without an ulnar styloid fracture. A class 1C lesion is a tear of the TFCC distal attachment to the lunate and triquetrum through the ulnolunate and ulnotriquetral ligaments. A class 1D lesion is a detachment of the TFCC from its insertion on to the radius at the distal sigmoid notch.", "GrabbSmith9_ch094_fig94.10.png", 300)
_k("G1064", "g", "Figure 106.4. Radiographs demonstrating Eaton-Littler stages (I-IV) of thumb carpometacarpal arthritis.", "GrabbSmith9_ch106_fig106.4.png", 450)
_k("G1066", "g", "Figure 106.6. Example of trapeziectomy with InternalBrace and split abductor pollicis longus (APL) suspensionplasty. A. Preoperative radiograph, (C) photograph of the trapezium removed en bloc, (B) intraoperative imaging with Kirschner wires placed where the InternalBrace anchors will be placed, and (D) intraoperative photograph shows the suspensionplasty with APL tendon and suture tape holding the thumb metacarpal in place as a sling.", "GrabbSmith9_ch106_fig106.6.png", 450)
_k("G1068", "g", "Figure 106.8. Scaphoid nonunion advanced collapse wrist in the anteroposterior (A) and lateral (B) radiographic views.", "GrabbSmith9_ch106_fig106.8.png", 450)
_k("G1069", "g", "Figure 106.9. Intraoperative photos of a proximal row carpectomy (A-D). The scaphoid, lunate, and triquetrum were removed en bloc (A and C). Note the preserved articular cartilage on the proximal capitate and lunate fossa (A), the eburnation on the scaphoid (D), and the new position of the distal carpal row on the radius (B).", "GrabbSmith9_ch106_fig106.9.png", 450)
_k("GR124", "a", "Green's Figure 12.4. Scapholunate advanced collapse pattern of arthrosis of the wrist. Localized arthrosis of the scaphoid fossa begins at the styloid tip (stage I), proceeds to the proximal scaphoid fossa (stage II), and is followed by capitolunate arthrosis (stage III). The lunate may fall into dorsiflexion (dorsal intercalated segment instability [DISI]) and the scaphoid into flexion as seen here, but the integrity of the radiolunate articulation is preserved until late in the process.", "Greens_ch012_fig12.4.png", 300, [TG12])
_k("GR125", "a", "Green's Figure 12.5. Scaphoid nonunion advanced collapse (SNAC) pattern of arthrosis of the wrist. Degenerative changes develop in the distal segment of the scaphoid (stage I), and the proximal segment is spared. The scaphocapitate joint deteriorates in stage II.", "Greens_ch012_fig12.5.png", 300, [TG12])
_k("GR1213", "a", "Green's Figure 12.13. A, PA view post-four-corner fusion using a radiolucent circular plate. B, Lateral view highlights the importance of reducing the lunate from its extended position.", "Greens_ch012_fig12.13.png", 450, [TG12])
_k("GR164", "a", "Green's Figure 16.4. Schematic representation of the blood supply of the scaphoid.", "Greens_ch016_fig16.4.png", 450, [TG16])
_k("GR165", "a", "Green's Figure 16.5. Example of intrascaphoid angle of 66 degrees.", "Greens_ch016_fig16.5.png", 300, [TG16])
_k("GR179", "a", "Green's Figure 17.9. A 4-cm dorsal wrist ganglion arising from the scapholunate ligament-capsular junction decompressed by arthroscopic means.", "Greens_ch017_fig17.9.png", 450, [TG17])
_k("NL1817", "a", "Neligan V6 Figure 18.17. Diagram of the trapeziometacarpal joint looking from dorsal to palmar. The most important ligaments for thumb stability are the DRL, POL, ulnar collateral ligament (not depicted), first intermetacarpal ligament, and the anterior oblique ligament, deep and superficial heads.", "Neligan_V6_chV6-18_fig18.17.png", 300)
_k("NL1819", "a", "Neligan V6 Figure 18.19. Stress views of a 28-year-old female with right thumb pain and grade I radiographic changes (A), showing evidence of joint instability of the right TMC joint. (B) The patient elected to undergo an Eaton–Littler procedure for stabilization of the TMC joint.", "Neligan_V6_chV6-18_fig18.19.png", 450)
_k("NL1827", "a", "Neligan V6 Figure 18.27. A PA wrist radiograph of a proximal row carpectomy. A PRC involves the removal of the scaphoid, lunate and triquetrum. The lunate fossa of the radius and the articular surface of the capitate should be free of arthritic changes to maximize the outcome of this procedure.", "Neligan_V6_chV6-18_fig18.27.png", 300)

_ROWS = ["N442", "J742"]; _PL = ["G949", "G6", "J748", "R196"]; _G9 = ["G9"]; _BS = ["GR164"]; _TFCC = ["G9410", "G942", "J7426"]
ASSIGN = {
 # carpal anatomy and kinematics
 "x7hDDx+WCJ": ["G1"] + _ROWS, "3htJ8lVuch": ["G1"] + _ROWS, "8aXs5hdeh2": _ROWS, "mq0o8DGHVh": ["N442"], "aLFWYGVcG4": ["N442", "N447"],
 "ofimU70taX": ["N444", "J744"], "+AIkmshUlr": ["G941", "J9", "J744", "N444", "N445"], "ZftjRiBWxt": ["J9", "G941", "N445", "N444"],
 "eOeStKjBQX": ["G941", "J3", "J744", "N444"], "EARQE6yrWe": ["G784", "G941", "G942", "J3", "J744", "N444"], "vpH5h151V1": ["G941", "J3", "J744", "N445"],
 "sFr5rWqHYC": ["J18", "J744", "G941", "N444"], "2ArFxA96Qh": ["J18", "G949", "J748", "G6"], "Z0DAQyDk7S": ["G941", "J9", "N445", "N444"],
 "LpshxlB2V2": ["J5", "J741", "G944", "N443"], "KoLUJdBgDz": ["N443"], "+afa2sO072": ["N443"], "9dCqtQ/kFu": ["G941", "J9", "N445"], "WhI0ltlfrC": ["G941", "J9", "J5", "N445"],
 # carpal instability
 "FIzQN9Ctaj": ["J6", "G944", "J5"], "oH8h1EQxSd": ["J5", "G944", "J6", "G945", "J741", "TJ741"], "K4/EVWsTw4": ["J5", "G944", "J6", "J741", "TJ741"], "qWC89ZEYUs": ["J741", "J5", "J742", "TJ741"],
 "fv36ES0SmZ": ["G1", "G943", "J7417", "R193", "N447"], "bUuKINq1mE": ["G1", "G943", "J7417", "R193", "N447"],
 "KTWSLR/Jw+": ["G945"], "PyTfrMywnv": ["G945"], "CsvIvDNdYR": ["G945"],
 "B6sS4Mkky/": ["J7410"], "MD1XeYuVeb": ["J7425", "TJ743", "G947", "J7415", "TJ744"], "BuGKBYVEeu": ["J7425", "TJ743", "J7423", "J7424", "TJ744"],
 "TxThCkg+fA": ["TJ743", "G947", "J7415", "J9"],
 # incidence of carpal fractures
 "SQFTX/4sra": ["J731"], "Rsir5pM5uR": ["J731"], "PzXaXdpHxE": ["J731"], "YMqk0gVuSE": ["J731"], "r0zS8ZCgmL": ["J731", "N442"], "jp1D61SAsm": ["J731", "N442"],
 # scaphoid
 "n85ApEPzPK": ["J732"], "X0XNM489Or": ["J732"], "8hnyqtcYBM": ["N442"], "6omxAXkRMr": ["N442"],
 "3zWGRYXsxN": _BS, "0cE7z1yOLg": _BS, "/GhaTfFJtI": _BS, "/5bmugvUjr": _BS, "G3JEopQKqi": _BS,
 "GAh4D+e6P0": ["T1", "G2"], "LTAzJ2TRug": ["T1"], "EFEs/LLPMK": ["G2"], "hwxuTH2RkD": ["G2"], "moegBbmP7f": ["G2"], "Bak8zM2XfO": ["G2"], "sfJFjU0j8r": ["G2"], "ykUTk9ZGdB": ["G2"],
 "5eDiRzApFe": ["G2"], "Fhuebz8kha": ["N447"],
 "r38gYidFi8": ["GR165"], "RdDye6rkSR": ["GR165"], "KCDGHLHwxS": ["GR165"],
 "KMJdtx1oW9": ["G1068", "GR125"], "bwOGQeIOEl": ["G1068", "GR125"], "LkDvarozCU": ["G1068", "G1069", "NL1827", "GR125"],
 # SLAC, salvage, ganglion, thumb basal joint (gap-check cards)
 "kq/+pV31JO": ["G946", "GR124"], "aHMs/FsmMm": ["G946", "GR124"], "QXXR8rN3D0": ["GR1213"], "2U381x5d1b": ["G1069", "NL1827"], "nZ5NiTrr1/": ["GR179"],
 "fAiK+Rr4EZ": ["NL1817", "G1064"], "axj92lwRHr": ["G1066", "G1064"], "dWi23eaMB4": ["NL1819", "G1064"],
 # triquetrum, trapezium, hamate, capitate, pisiform, trapezoid
 "LgR13a0nlg": ["G3", "J731"], "uvCo75Rf+W": ["G3", "J731"], "IdTlbzbtLs": ["G3"], "M5DAT95E7E": ["G3"], "0dognRtvFm": ["G3", "N447"], "TIyaAv3CPN": ["G3"],
 "NuZhFFX+e9": ["G3", "J731"], "qQhUeAUQVd": ["G3"],
 "WLJGC2PCK+": ["N442"], "7m0vz5sZGV": ["N442"], "a61z9+k/uw": ["N444", "N442"], "9YqHw0UEfk": ["N442"],
 "/FpBqtR3ZQ": ["J733"], "x9hCYKM7GV": ["J733", "N442"], "iBvfsM6lwm": ["J733", "N444"], "r8fa8I3XHe": ["J733"], "dh1gCjQoAF": ["J733"], "pnhxMtaA1C": ["J733"],
 "U5XU0oxMlP": ["J734"], "EcapeAzo7q": ["J734"], "lUauCw+yJt": ["J734", "G948", "J747"],
 "211QOoRINJ": ["N442", "N444"], "tgNcmjDArZ": ["N442"], "4RWSAqKilb": ["N444"],
 # radiocarpal and perilunate
 "nujWDreWTB": ["G5"], "730yV5hZrJ": ["R194"] + _PL, "xZE+6BWLRS": ["R194", "J748"], "LJxrjdHlV2": _PL, "fa9VXq7gKh": ["R194", "J19", "R195"],
 "eFUrvxvwtF": ["J19", "R195", "R194"], "xVeSiN0Ay7": ["G6", "G949", "J748", "R196"], "ni+T4CE7Xo": ["G7", "G948", "G9", "J747", "R196"], "9cpjh74cxR": ["G7", "G948", "J747", "R196"],
 "pg84PAyMZn": ["R194", "J748"], "D/dE/b8YiD": ["G7", "G948", "J747"], "G5J923QWkn": ["G7", "G948", "J747"], "NJ+T35BU7e": ["G8", "J7420", "G9"],
 "Gl++4v76/v": _G9 + ["J748"], "ISIUZnNgsm": _G9, "vfPgH6VjaF": _G9, "EcLVSEevLe": _G9 + ["J18"], "uy1auXV6Bv": _G9, "M4hJTMdbkw": _G9, "leAusr8y17": _G9, "IDMXezVsLW": _G9,
 "ra7hwP1Rxr": ["G949", "G6", "J19", "R195"], "D9v+258YX0": ["J3", "G949", "J19", "J744"],
 "imW9YBsQ24": ["G10", "J7421"], "aA3I/8PEth": ["G10", "J7421"], "ouJrF//Ces": ["G10", "J7421"], "dIXr0mgove": ["G10", "J7421"],
 # notes of other chapters that test the same structures (no image until now)
 "J8V81ChR7E": ["G944", "J5", "J741"], "zCv8jyfCsV": ["G944", "J5", "J741"], "3qMPNIW2mB": ["G941", "J744", "N445"], "/T2CxlmIqB": ["G4"],
 "M1fgcSBMAd": ["G942"] + _TFCC[:1] + ["J7426"], "azZ2rcZtiV": ["G942", "J7426"], "d2XKHQHftO": _TFCC,
}
for _g in [g for g, f, t in upd.chapter_notes(upd.ro(), 87) if g not in ASSIGN]: ASSIGN[_g] = []   # passes 2 to 4 (Green's 16, Green's 13, Operative Techniques)
# gap-check cards of this plan: the unnumbered Watson table needs the section 6.1 caption form; the antibiotic card has no figure in any tier
for _c in NEW:
    if "<b>Table. Watson classification" in _c.get("a", ""):
        _c["a"] = _c["a"].replace("<b>Table. Watson classification", "<b>Table (unnumbered). Watson classification")
    if _c["t"].startswith("Prophylactic antibiotics are not necessary"):
        _c["tags"] = list(dict.fromkeys(_c["tags"] + [NF]))
figrun.apply(87, NEW, UPD, K, ASSIGN, strict=True)

FIGSCOPE = ["grabb 87", "janis 73", "janis 74", "netter 442", "netter 443", "netter 444", "netter 445", "netter 447"]
TBLSCOPE = ["grabb 87", "janis 73", "janis 74"]
FIGUSED = {}
_NOIMG = "caption only in this PDF: the figure region beside the caption is blank in both MuPDF and Poppler renders (Janis p{}), so there is no image to place; {}"
FIGSKIP = {
 "janis3:74:74.11": _NOIMG.format(1064, "the Terry Thomas sign is shown by a Green's ch13 radiograph in pass 3"),
 "janis3:74:74.12": _NOIMG.format(1064, "the cortical ring sign is shown by a Green's ch13 radiograph in pass 3"),
 "janis3:74:74.13": _NOIMG.format(1064, "clenched-pencil view"),
 "janis3:74:74.14": _NOIMG.format(1065, "MRI of a scapholunate ligament tear"),
 "janis3:74:74.16": _NOIMG.format(1067, "RASL procedure"),
 "janis3:74:74.22": "wrist arthroscopy tower set-up with the hand in finger traps, an operating-room set-up with no sign, landmark or step tested",
}
TBLSKIP = {}
TBLUSED = {}
NOTES += [
 "Figure rerun pass 1 (2026-10-14): every Grabb 87, Janis 73 and Janis 74 figure and table is placed or omitted, plus Netter plates 442 to 445 and 447. Review of PRS 19.3 to 19.6 placed as out-of-scope figures (the book chapter stays out of FIGSCOPE, see the scope note above).",
 "Janis Table 74.1 prints 'Chronic 6 weeks' in the chronicity column (a '>' appears to be missing in the PDF); typed as printed.",
 "Janis Figure 74.8 labels stage IV 'dorsal radiocarpal ligament failure'; the Mayfield card xVeSiN0Ay7 (Grabb) gives stage IV as lunate dislocation. Not a contradiction: the dorsal radiocarpal ligament failure is what lets the lunate dislocate. Card unchanged.",
 "Notes of other chapters given a figure here because they test the same structures and had no image: J8V81ChR7E and zCv8jyfCsV (DISI and VISI ligaments, ch78), 3qMPNIW2mB (dorsal wrist ligaments, ch78), /T2CxlmIqB (carpal ossification, ch78, Grabb Figure 87.4 shows the progression), M1fgcSBMAd (TFCC, ch78), azZ2rcZtiV and d2XKHQHftO (TFCC, ch88).",
]
NOTES += [
 "Grabb chapter 94 (Ligament Injuries of the Wrist) and chapter 106 (Osteoarthritis of the Hand and Wrist) have no cards of their own; their figures that show a chapter 87 card's fact were placed on it (94.1 to 94.10, 106.4, 106.6, 106.8, 106.9), as were Green's 12.4, 12.5, 12.13, 16.4, 16.5 and 17.9 and Neligan V6 18.17, 18.19 and 18.27. Green's 16 joins the scope in pass 2.",
 "Grabb Figure 106.7 labels SLAC stage III 'Arthritis of the entire distal radius'; Grabb Figure 94.6 and Green's Figure 12.4 give stage III as scaphocapitate or capitolunate arthritis, as does the in-service card aHMs/FsmMm. Figure 106.7 was not placed on the SLAC cards; card unchanged.",
 "Gap-check cards kq/+pV31JO and aHMs/FsmMm: the caption of the Watson table typed from the in-service rationale was changed from 'Table.' to 'Table (unnumbered).' to meet the section 6.1 caption form; the table cells are unchanged.",
 "Needs.Figure on ROkNjnmUY8 (antibiotic prophylaxis for clean hand surgery under 2 hours): no textbook figure in any book, no published figure of the fact found in the Articles library, and a generated diagram of a single threshold would carry no information.",
 "Build tool: upd.py now counts media that the user's collection already references (read from the working copy) as present, so figures placed by the October gap-check, whose files are in the user's Anki media but no longer in Cards/media_updates, pass the D2 check. The previous version is kept as work/upd_before_2026-10-14.py.",
]
