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

# ======================= figure rerun pass 2 of 4 (2026-10-14): Green's ch16 Fractures of the Carpal Bones =======================
SOURCES += ["Figure rerun pass 2: Green's ch16 figures 16.1 to 16.86 and Tables 16.1 to 16.6 (typed from the page images); Green's ch41 Figures 41.21 and 41.22 and Neligan V6 Figure 1.45 placed out of scope"]
TG41 = upd.tag("greens", 41)
def _tb2(cap, head, rows, foot=""):
    h = ("<tr>" + "".join(c if c.startswith("<t") else f"<th>{c}</th>" for c in head) + "</tr>") if head else ""
    b = "".join("<tr>" + "".join(c if c.startswith("<t") else f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<b>{cap}</b><br>" + _TB + h + b + "</table>" + (f"<br>{foot}" if foot else "")
_C16 = {
 1: "Incidence of scaphoid fracture by age decade.",
 2: "A, A three-dimensional reconstruction of the scaphoid from CT images of 25 normal wrists. Note the scaphoid’s position spanning the proximal and distal carpal rows and acting as a “tie-rod” to coordinate smooth carpal motion. B, Eighty percent of the normal scaphoid surface is covered by articular cartilage.",
 3: "Ligamentous attachments to the radial and ulnar aspects of the scaphoid. A, Medial surface of a right scaphoid demonstrating the attachment zones of the scaphocapitate (SC) ligament, the radioscaphocapitate ligament (RSC), and the dorsal (SLId), membranous (SLIm), and palmar (SLIp) regions of the scapholunate interosseous ligament.",
 6: "The radioscaphocapitate ligament crosses the scaphoid waist and acts as a fulcrum over which the scaphoid fractures.",
 7: "Scaphoid view. The subject makes a fist and places the forearm and fist pronated palm side down with the wrist in ulnar deviation.",
 8: "Clenched pencil views. A, The subject gently presses a card between the first dorsal interosseous muscles while gripping a pencil. B, Posteroanterior radiograph showing asymmetric scapholunate widening.",
 9: "The difference in pitch between the leading thread (P1) and the trailing thread (P2) of the Herbert screw governs the rate of “take-up,” or drawing together, of the two bone fragments to produce compression.",
 10: "Acute scaphoid fracture at waist showing open reduction and internal fixation with a dorsally placed headless compression screw. Preoperative radiograph of scaphoid (A) and preoperative lateral radiograph (B) of wrist. C, Preoperative sagittal magnetic resonance imaging of wrist.",
 11: "A, With the wrist in neutral position, the trapezium blocks the scaphoid bone. B, With the wrist in the hyperextended position, the trapezium moves dorsally out of the way for access to the starting point on the scaphoid bone. C, Even with the wrist extended, it is not possible to get down the true axis from the volar approach because the trapezium is in the way.",
 12: "A 60-degree pronated oblique view (from neutral) for assessment of proximal scaphoid articular cannulated screw penetration.",
 13: "In 1998, Haddad and Goddard reported on a simplified volar percutaneous technique using traction and a cannulated screw to stabilize waist fractures.",
 14: "A, On the coronal plane, a good landmark for the starting point of the guidewire is one-third of the distance from the radial side of the distal pole of the scaphoid. B, In the sagittal plane, the surgeon should attempt to be closer to the green line and not the red line for wire placement from the volar approach.",
 16: "Example of supplemental fixation for stability.",
 17: "Perilunate fracture dislocation with preoperative (A) AP and (B) lateral radiographs. C and D demonstrate introperative AP and lateral views of the fixation. E to G demonstrate radiographs taken 1 year postoperatively.",
 18: "Russe technique using two corticocancellous bone grafts.",
 19: "A, Schematic representation of normal alignment of the scaphoid (S), lunate (L), and capitate (C). B, Nonunion of a fracture of the scaphoid with palmar flexion of the distal fragment and a dorsal intercalated segmental instability pattern. C, The scaphoid alignment is corrected. D, It is maintained by the insertion of a palmar wedge-shaped bone graft.",
 20: "A, Preoperative planning for insertion of a wedge-shaped graft. Tracing of the opposite uninjured wrist and measurement of scaphoid length and scapholunate angle. B, Calculation of size, resection area, and form of graft. C, Definitive diagram of the operation.",
 21: "A to C, Temporary radiolunate Kirschner wire fixation to reduce DISI in scaphoid nonunion surgery.",
 22: "Volar incision over flexor carpi radialis. Nonunion site is exposed with aid of skin hooks, and fibrous tissue is resected.",
 23: "A cortical window is made on the volar cortex of the distal radius. Cancellous bone graft is harvested.",
 24: "A “matchstick” is made from the volar cortex of the distal radius and placed in the nonunion site in intramedullary fashion as a strut.",
 25: "Cancellous bone graft is packed in the remainder of the nonunion site, followed by fixation with a headless compression screw.",
 26: "Posteroanterior (PA) and lateral line drawings showing the scaphoid after hybrid Russe procedure. The humpback deformity has been corrected and the length of the scaphoid has been restored.",
 27: "Drawing showing axial cut through the scaphoid comparing the Green’s modified Russe procedure (left) and the hybrid procedure (right), showing the position of the screw as well as the graft.",
 28: "A, Oblique radiograph of wrist showing scaphoid nonunion after attempted open reduction and internal fixation. B, Lateral wrist radiograph. C, Computed tomography (CT) scan, sagittal view. At 12 weeks following operation, healing is evident on scaphoid (D) and lateral (E) radiographs and sagittal CT scan (F).",
 29: "Second intermetacarpal vascular bundle implantation.",
 30: "Use of a dorsal radius 1,2 ICSRA vascularized graft in cases of malunion or humpback deformity. A, The scaphoid is prepared before graft elevation. B, A large graft is harvested that can be shaped into a wedge. C and D, The graft is trimmed to fit the defect dimensions and used as a volar strut.",
 31: "1,2 intercompartmental supraretinacular artery (1,2 ICSRA) is found coursing dorsally from the radial artery to lie superficially on the surface of the extensor retinaculum between the first and second extensor tendon compartments. The vascularized bone graft is harvested on a pedicle from the 1,2 ICSRA.",
 32: "The first and second compartments are incised at their attachments to bone near the 1,2 intercompartmental supraretinacular artery (ICSRA). The 1,2 ICSRA is mobilized as a pedicle.",
 33: "Harvest and inset of the volar distal radius vascularized bone graft based on the radial contribution to the volar carpal artery. Donor site (A), graft elevation with small osteotomes (B), and inset (C) are noted.",
 34: "A, Raising the medial femoral condyle graft. B, The graft transferred to the scaphoid nonunion. C and D, Posteroanterior and lateral fluoroscopic intraoperative views after graft and screw placement. E and F, Posteroanterior and lateral radiographic views after healing.",
 35: "Wrist radiograph, lateral view. Dorsal cortical fracture of the triquetrum.",
 36: "Posterioranterior radiograph of a patient following stabilization of multiple carpal fractures and instability, including stabilization of the fracture of the body of the triquetrum.",
 37: "Classification of trapezial body fractures by Walker and colleagues: I, Horizontal fractures; IIA, fractures of the radial tuberosity through the carpometacarpal joint; IIB, fractures of the radial tuberosity through the scaphotrapezial joint; III, fractures of the ulnar tuberosity; IV, fractures of the carpometacarpal joint (two-part); V, fractures of the scaphotrapezial joint (comminuted).",
 38: "Posteroanterior radiograph demonstrating a fracture of the body of the trapezium that is split into volar and dorsal fragments. This was secondary to the thumb metacarpal being driven proximally into the body of the trapezium.",
 39: "Computed tomography showing a type I trapezial ridge fracture from an avulsion of the transverse carpal ligament produced by an anteroposterior crush.",
 40: "The fracture from Fig. 16.39 was approached volarly, elevating the thenar musculature. The fracture was anatomically reduced and provisionally stabilized with Kirschner wire fixation.",
 41: "Following anatomic reduction of the fracture from Fig. 16.39; a cannulated screw was placed over the guidewire, anatomically reducing the intraarticular fracture to the trapezium.",
 42: "The fractures of the trapezial ridge were classified by Palmer. Type I fractures involve the base, and type II fractures involve the tip.",
 43: "The mechanism of injury to fractures of the capitate. A, The neck of the capitate may impact on the dorsal ridge of the radius once the scaphoid has fractured. B, As the capitate regains its normal alignment in relation to the radius, it exerts a flexion moment to the proximal fragment that may result in a 180-degree rotation.",
 44: "Capitate neck fracture. A, Posteroanterior radiographic view of the wrist. B, Lateral radiographic view of the wrist.",
 45: "A, Transscaphoid, transcapitate perilunate fracture-dislocations are best stabilized through a dorsal approach. The capitate was stabilized with two headless cannulated screws, and the fracture of the scaphoid was stabilized with a single screw inserted in a proximal-distal direction.",
 46: "Mechanism of hook of hamate fracture.",
 47: "Hook of hamate fracture (arrow). Carpal tunnel radiograph view.",
 48: "The motor branch of the ulnar nerve runs very near the base of the hook of the hamate. It should be identified prior to excision of the hook.",
 49: "A lateral wrist radiograph (A) and computed tomography scan (B) to identify dorsal coronal hamate fractures.",
 50: "Postoperative radiographs after open reduction and internal fixation of hamate body fracture. Posteroanterior view (A) and lateral view (B) of wrist.",
 51: "A radiograph with a carpal tunnel view indicating a pisiform fracture (arrow).",
 52: "Lateral view line drawings of the five patterns of lunate fractures: palmar pole (I), osteochondral chip (II), dorsal pole (III), sagittal (IV), and transverse (V).",
 53: "A high-energy injury resulting in a lunate body fracture (arrows) and associated radial styloid fracture. Plain radiographic (A) and tomographic (B and C) evaluations demonstrating a fracture to the body and volar lip of the lunate.",
 54: "The vascular supply of the lunate has been thoroughly studied, and three major vascular patterns have been identified. These have been previously described as the Y, X, and I patterns. The I pattern is the only one with a single vessel to the lunate and is considered to be most at risk for development of avascular necrosis.",
 55: "Viegas type 1 and Type 2 lunates.",
 56: "Zapico lunate types.",
 59: "The intraosseous volar and arterial supply of the lunate. Note the large single volar artery that supplies the entire lunate in this case.",
 61: "Compartment syndrome of bone. Diagrammatic representation of the normal vascularization of the lunate (superior half) with the normal fat cells and venous drainage. With ischemia (inferior half), there is interstitial edema and the marrow fat cells become swollen.",
 62: "Morphologic factors associated with Kienböck disease. A, The “at-risk” factors increase the load and shear stresses on the radial aspect of the lunate. B, The “low-risk” factors are associated with a wide distribution of the stresses on the lunate.",
 63: "The uncovered type I lunate. The capitate is positioned on the radial edge of the lunate. With power grip in ulnar deviation the radial edge of the lunate is compressed onto the ulnar edge of the radius.",
 64: "Capitate nutcracker. A, The capitate is seen at the center of the “target sign” on the radial aspect of the lunate. B, A coronal fracture propagating across the lunate.",
 65: "Modified Lichtman radiologic classification. I, Normal plain radiographs, except possible linear of compression fracture; II, lunate density changes, lytic and/or sclerotic, but size, shape, anatomic relationship of carpal bones not altered; IIIA, lunate collapse, but carpal alignment maintained; IIIB, lunate collapse and carpal malalignment with fixed scaphoid flexion; IIIC, above plus coronal lunate fracture; IV, radiocarpal and/ or midcarpal arthritis.",
 66: "Sagittal and coronal views on a CT scan clearly showing a coronal fracture and fragmentation of the lunate.",
 67: "The Schmitt classification for Kienböck disease using contrast-enhanced MRI.",
 68: "Contrast-enhanced MRI showing increased signal in the lunate.",
 69: "The Bain and Begg arthroscopic classification for the treatment of Kienböck disease.",
 70: "Arthroscopic image of a nonfunctional proximal lunate articular surface, with sclerosis and ulceration of the proximal articular surface.",
 71: "New algorithm for treatment, which uses the primary factors to determine the treatment recommendation. PRC, Proximal row carpectomy; SC, scaphocapitate; VBG, vascular bone graft.",
 72: "Arthroscopic removal of necrotic bone from the proximal lunate using pituitary rongeurs.",
 73: "Radial shortening osteotomy. A, The procedure is performed through an FCR bed approach, and the plate is provisionally fixed distally and proximally though the oblong hole.",
 74: "Capitate shortening osteotomy. A, Via a dorsal approach, a single cut dorsal waist osteotomy is performed. C, Single cannulated screw provides compression.",
 76: "Dorsal capsular based vascularized flap (A). The distal radius (R) and dorsal capsule (C) are accessed through a dorsal incision just ulnar to the Lister tubercle. The graft is outlined on the dorsal capsule and distal radius (B).",
 77: "Anatomic representation of the 1,2 intercompartmental supraretinacular artery (1,2 ICSRA) VBG. R, Radius; RA, radial artery; S, scaphoid.",
 78: "The 4 + 5 ECA VBG. A, Elevation of a dorsal retinacular flap over the fifth compartment. B, Representation of the 4 + 5 ECA VBG. C, Arthrotomy performed to expose lunate. ECA, Extracompartmental artery.",
 79: "Vascular anatomy of the dorsal distal radius. 1,2 ICSRA, 1,2 Intercompartmental supraretinacular artery); 2,3 ICSRA, 2,3 intercompartmental supraretinacular artery; 4th ECA, fourth extracompartmental artery.",
 80: "Second intermetacarpal artery vascularized graft. A, The second intermetacarpal artery is mobilized and (B) inserted and (C) stabilized into the lunate.",
 81: "Volar vascularized graft. A, Volar approach to the distal radius, and radial shortening osteotomy performed. B, The transverse volar carpal artery is just distal to the pronator quadratus.",
 82: "Medial femoral trochea graft to reconstruct proximal lunate. Portion of MFT harvested to provide vascularized osteocartilaginous reconstruction of the proximal lunate.",
 83: "A, CT scan showing a coronal fracture and fragmentation of the lunate. The lunate fossa and capitate head were found to be functional on arthroscopic assessment (Bain and Begg B2) and a proximal row carpectomy was performed. B, Radiograph 5 years following surgery.",
 84: "Open versus closed fusion techniques. Open fusion uses an intercalary graft to maintain carpal height, but can compromise stability as the graft resorbs. The closing fusion provides greater apposition, with greater stability and an increased union rate but at the expense of losing carpal height.",
 86: "Graner procedure of lunate excision (A) capitate osteotomy (B) with iliac crest interposition graft (B). C and D, The osteotomy site is stabilized with a headless compression screw and Kirschner wires.",
}
_W16 = {1: 450, 6: 300, 7: 450, 9: 450, 12: 300, 13: 300, 16: 300, 35: 450, 39: 300, 42: 300, 46: 300, 47: 450, 51: 450, 52: 450, 54: 450, 55: 450, 56: 450, 59: 300, 63: 300, 65: 500, 71: 500, 79: 450}
for _n, _c in _C16.items():
    _k(f"Q{_n}", "a", f"Green's Figure 16.{_n}. {_c}", f"Greens_ch016_fig16.{_n}.png", _W16.get(_n, 450), [TG16])
_k("NL145", "a", "Neligan V6 Figure 1.45. The anatomic snuffbox. The superficial branch of the radial nerve can be palpated by stroking along the extensor pollicis longus.", "Neligan_V6_chV6-1_fig1.45.png", 450)
_k("G4121", "a", "Green's Figure 41.21. A, CT of a nondisplaced scaphoid waist fracture in a 14-year-old boy that was not visualized on initial wrist radiographs. B and C, Follow-up radiographs demonstrating a healed scaphoid fracture after 8 weeks of cast immobilization.", "Greens_ch041_fig41.21.png", 450, [TG41])
_k("G4122", "a", "Green's Figure 41.22. A, A 12-year-old boy with snuffbox tenderness and no evidence of scaphoid fracture on navicular view of routine radiographs. B, Tomogram performed the same day confirms the suspected scaphoid fracture, identifying a nondisplaced waist fracture.", "Greens_ch041_fig41.22.png", 450, [TG41])
# Green's ch16 tables, typed from the page images (pp. 768, 780, 798, 823)
T161 = _tb2("Green's Table 16.1. Author’s Preferred Method: Classification and Algorithm for Acute Scaphoid Fracture Management.", ["Type of Fracture", "Treatment"], [
 ['<td colspan="2"><b>Stable Fractures, Nondisplaced (Obtain CT Scan to Ensure the Fracture Is Nondisplaced, Especially on Long Axis Scaphoid View. See Below for Definition of Displacement)</b></td>'],
 ["Tubercle fracture", "Short-arm cast for 6–8 weeks"],
 ["Distal third fracture or incomplete fracture", "Short-arm cast for 6–8 weeks"],
 ['<td rowspan="2">Waist fracture</td>', "Short-arm cast until healed, especially for pediatric patients and sedentary or low-demand patients, preference for nonoperative treatment"],
 ["Mini-open internal fixation (APM: dorsal approach), especially for active, young, manual worker, athlete, or worker in high-demand occupation, preference for early range of motion"],
 ["Proximal pole fracture, nondisplaced", "Mini-open internal fixation, dorsal approach"],
 ['<td colspan="2"><b>Unstable Fractures</b></td>'],
 ["Displacement of more than 1 mm<br>Lateral intrascaphoid angle of more than 35 degrees<br>Bone loss or comminution<br>Perilunate fracture-dislocation<br>Dorsal intercalated segmental instability alignment (DISI with radiolunate angle &gt;15 degrees)", "Open reduction and internal fixation, with or without bone graft"]],
 foot="<i>APM</i>, Author’s preferred method; <i>DISI</i>, dorsal intercalated segmental instability.")
T162 = _tb2("Green's Table 16.2. Slade and Geissler Classification of Scaphoid Fracture Nonunion.", ["Type", "Description"], [
 ["Type 1", "Delayed presentation for 4–12 weeks"], ["Type 2", "Fibrous union, minimal fracture line"], ["Type 3", "Minimal sclerosis of less than 1 mm"],
 ["Type 4", "Cystic formation of 1–5 mm"], ["Type 5", "Humpback deformity with cystic change of more than 5 mm"], ["Type 6", "Wrist arthrosis"]],
 foot="From Geissler WB. Arthroscopic management of scaphoid fractures in athletes, <i>Hand Clin</i> 25(3):359–369, 2009.")
T163 = _tb2("Green's Table 16.3. Alnot Classification of Scaphoid Fracture Nonunion.", ["Grade", "Description"], [
 ["I", "Linear nonunion without altered scaphoid form, instability, or intracarpal malalignment"],
 ["IIA", "Stable nonunion with incipient bone resorption at fracture line, without instability or malalignment"],
 ["IIB", "More or less mobile nonunion with anterior defect and proximal pole flexion on distal tubercle inducing DISI"],
 ["III", "More or less mobile displacement nonunion with instability or reducible malalignment with<br>IIIA: isolated styloscaphoid arthritis<br>IIIB: radial and/or intracarpal arthritis"],
 ["IV", "Proximal fragment necrosis with<br>IVA: malalignment<br>IVB: radioscaphoid and/or intracarpal arthritis"]],
 foot="<i>DISI</i>, Dorsal intercalated segmental instability.<br>From Gras M, Mathoulin C. Vascularized bone graft pedicled on the volar carpal artery from the volar distal radius as primary procedure for scaphoid non-union, <i>Orthop Traumatol Surg Res</i> 97(8):800–806, 2011.")
T164 = _tb2("Green's Table 16.4. Classification and Algorithm for Scaphoid Nonunion Management.", ["Type of Fracture", "Treatment"], [
 ["I. Delayed union", "Mini-open rigid fixation with headless compression screw"],
 ["IIA. Established waist nonunion, no deformity, no arthritis", "Open repair and autogenous bone grafting<br>Dorsal or volar"],
 ["IIB. Established waist nonunion, humpback deformity, no arthritis", "Volar approach<br>Russe or Matti-Russe corticocancellous autograft<br>Intercalated wedge autograft<br>Hybrid Russe autograft"],
 ["III. Proximal pole nonunion, viable", "Dorsal approach<br>Open bone grafting and fixation with headless screw<br>Percutaneous bone grafting with headless screw<br>Immobilize midcarpal joint with Kirschner wire(s)"],
 ["IV. Dysvascular nonunion, waist, or proximal pole", "Nonvascularized vs vascularized bone graft: dorsal or palmar approach<br>Osteoarticular graft"]])
T165 = _tb2("Green's Table 16.5. Relative Incidence of Carpal Bone Fractures.",
 ['<th rowspan="2">Source</th>', '<th rowspan="2">Total Number of Fractures</th>', '<th colspan="8">BONE FRACTURED</th>'], [
 ["<th>Scaphoid</th>", "<th>Lunate</th>", "<th>Triquetrum</th>", "<th>Pisiform</th>", "<th>Trapezium</th>", "<th>Trapezoid</th>", "<th>Capitate</th>", "<th>Hamate</th>"],
 ["Garcia-Elias", "249", "153", "2", "64", "5", "15", "1", "5", "4"], ["Auffray", "245", "144", "10", "72", "1", "10", "–", "4", "4"],
 ["Snodgrass", "170", "144", "11", "7", "1", "3", "1", "2", "1"], ["Borgeskov", "143", "102", "2", "29", "1", "5", "1", "2", "1"],
 ["Franz", "122", "81", "13", "6", "4", "8", "1", "6", "3"], ["Dunn", "72", "59", "1", "5", "1", "2", "–", "–", "4"]],
 foot="Data from Garcia-Elias M. Carpal bone fractures (excluding scaphoid fractures). In: Watson H, Weinberg J (eds). <i>The Wrist</i>, Philadelphia, Lippincott Williams &amp; Wilkins, 2001:174–181.")
T166 = _tb2("Green's Table 16.6. Factors to Consider in Planning Management.", ["", "Factors–2", "Factors–3"], [
 ["Patient", "Demographics", "Age, sex, occupation, activities, comorbidities, medications, smoking"], ["", "History", "Injury, pain, aggravating factors, duration of symptoms"],
 ["", "Examination", "Swelling, tenderness, range of motion, grip strength"], ["Lunate", "Loading", "Lunate type, lunate translation, ulnar variance, radial inclination"],
 ["", "Osseous", "Sclerosis, fragmentation, coronal fracture, collapse"], ["", "Articular", "Functional articulation, lamination, degeneration"],
 ["", "Vascularity", "Vascular pattern, ischemia, necrosis, revascularization"], ["Wrist", "Joint", "Synovitis, contracture"],
 ["", "Stability", "Carpal collapse (RSA &gt;60); scapholunate and lunotriquetral tears"], ["", "Degeneration", "Localized, generalized"]])
for _i, _h in enumerate([T161, T162, T163, T164, T165, T166], 1):
    _t(f"TG16{_i}", "a", _h, f"Green's Table 16.{_i}.", [TG16])

_NU = ["TG162", "TG163", "TG164"]
_KB = ["Q54", "Q59", "Q62", "Q63", "Q64", "Q61", "Q55", "Q56", "Q65", "Q71", "TG166", "Q69", "Q70", "Q72", "Q73", "Q74", "Q77", "Q78", "Q79", "Q76", "Q80", "Q81", "Q82", "Q83", "Q84", "Q86"]
ASSIGN.clear(); ASSIGN.update({
 "YMqk0gVuSE": ["Q1"], "6omxAXkRMr": ["Q2"], "8aXs5hdeh2": ["Q2"], "8hnyqtcYBM": ["Q2", "Q3"], "9dCqtQ/kFu": ["Q3"], "WhI0ltlfrC": ["Q3"],
 "n85ApEPzPK": ["Q6"], "hwxuTH2RkD": ["Q6", "TG161"],
 "Fhuebz8kha": ["Q7"], "VWiWNlC2nj": ["Q7"], "ammnFxxAsW": ["G4122", "G4121", "Q7"], "Rx/EYHO3Zn": ["G4122", "Q7"],
 "HDeE5B5Hh/": ["NL145", "G4122"], "rikCCn9Toe": ["NL145", "G4122"], "02QwZQE1vT": ["NL145"],
 "WtMy44Ohoe": ["G4121", "Q28"], "qZBtLu3j/S": ["Q10"], "3uPzU+sMSy": ["Q49", "Q10"], "XhoH8rcoQq": ["Q49"],
 "TxThCkg+fA": ["Q8"], "CsvIvDNdYR": ["Q8"], "KTWSLR/Jw+": ["Q8"],
 "sfJFjU0j8r": ["Q9", "Q10", "Q16", "TG161"], "ykUTk9ZGdB": ["Q9", "Q16"], "OmEQqBuJD0": ["Q16", "Q10"],
 "A59bpeXD3o": ["Q10", "Q11", "Q14", "Q22", "TG161"], "Bak8zM2XfO": ["Q13", "Q14", "Q11", "Q12", "TG161"],
 "LTAzJ2TRug": ["TG161"], "bXMjnwsKBt": ["G4121", "TG161"], "jlHFFbpm2n": ["G4121", "TG161"], "Xs+Lc1o1rG": ["G4121", "TG161"],
 "moegBbmP7f": ["TG161"], "EFEs/LLPMK": ["TG161"], "/5bmugvUjr": ["TG161"], "5eDiRzApFe": ["TG161"],
 "D/dE/b8YiD": ["Q17"], "Gl++4v76/v": ["Q17"], "vfPgH6VjaF": ["Q17"],
 "EdyiJmzGO4": ["Q18", "Q25", "Q23", "Q24", "Q26", "Q27"] + _NU, "J6EIXeJ3Tj": ["Q18", "Q30"] + _NU, "QDgPzZTA+3": ["Q30", "Q34"] + _NU,
 "IeAXDCQpPm": ["Q28"] + _NU, "vL7f5D3MaD": ["Q28", "TG162"],
 "RdDye6rkSR": ["Q19", "Q26"], "KCDGHLHwxS": ["Q20", "Q19", "Q21", "Q22", "TG164"], "r38gYidFi8": ["Q20"],
 "VrrCj0H8N/": ["Q30", "Q31", "Q32", "Q33", "Q34", "Q29", "Q77", "Q79", "TG164"],
 "LFVn6s/CEr": ["Q35"], "IdTlbzbtLs": ["Q35"], "M5DAT95E7E": ["Q35"], "TIyaAv3CPN": ["Q35"], "LgR13a0nlg": ["Q35", "TG165"], "uvCo75Rf+W": ["TG165"],
 "NuZhFFX+e9": ["Q36"], "qQhUeAUQVd": ["Q36"],
 "7m0vz5sZGV": ["Q37", "Q38", "Q40", "Q41"], "WLJGC2PCK+": ["Q38", "Q37"], "a61z9+k/uw": ["Q39", "Q42"],
 "U5XU0oxMlP": ["Q43", "Q45", "Q44"], "lUauCw+yJt": ["Q45", "Q43"], "EcapeAzo7q": ["Q44"],
 "/FpBqtR3ZQ": ["Q46"], "x9hCYKM7GV": ["Q47", "Q46"], "r8fa8I3XHe": ["Q47"], "pnhxMtaA1C": ["Q47", "Q48"], "iBvfsM6lwm": ["Q47", "Q48"], "4RWSAqKilb": ["Q48"],
 "E/4Ezcf7Yi": ["Q49", "Q50"], "tgNcmjDArZ": ["Q51"], "211QOoRINJ": ["Q51"],
 "5osHbHZQQC": ["Q52", "Q53", "Q66", "Q65", "Q67", "Q68"], "H2cgvMRBzp": ["Q52", "Q53", "Q68", "Q67"] + _KB,
 "G3JEopQKqi": ["Q68"], "2U381x5d1b": ["Q83"],
 "SQFTX/4sra": ["TG165"], "Rsir5pM5uR": ["TG165"], "PzXaXdpHxE": ["TG165"], "r0zS8ZCgmL": ["TG165"], "jp1D61SAsm": ["TG165"],
})
for _g in [g for g, f, t in upd.chapter_notes(upd.ro(), 87) if g not in ASSIGN]: ASSIGN[_g] = []
figrun.apply(87, NEW, UPD, K, ASSIGN, strict=True)
FIGSCOPE += ["greens 16"]; TBLSCOPE += ["greens 16"]
FIGSKIP.update({
 "greens8:16:16.15": "photograph of a broken drill bit retrieved after drilling over a bent guidewire, an instrument complication with no sign, threshold or step tested",
 "greens8:16:16.57": "micro-CT research image of lunate subchondral bone microanatomy (0.1 mm plate thickness); research detail, not board-tested",
 "greens8:16:16.58": "micro-CT research images of a fragmented Kienböck lunate; the clinical CT appearance is carried by Figures 16.66 and 16.83",
 "greens8:16:16.60": "histologic schematic of the subarticular venous plexus at the cartilage bone interface; research pathophysiology, not board-tested",
 "greens8:16:16.75": "postoperative radiographs of one case after capitate shortening; the technique is shown by Figure 16.74",
 "greens8:16:16.85": "13- and 15-year follow-up radiographs of one radioscapholunate fusion case, a result with no sign or step; fusion technique is shown by Figure 16.84",
})
NOTES += [
 "Pass 2 (Green's 16): 78 figures placed, 6 omitted, Tables 16.1 to 16.6 placed. Figures 16.31 and 16.39 are missing from the figure index (caption extraction broke) and were placed all the same. Green's 41.21 and 41.22 (occult pediatric scaphoid fractures) and Neligan V6 1.45 (anatomic snuffbox) placed out of scope on the scaphoid examination and imaging cards.",
 "Green's Table 16.1 lists a lateral intrascaphoid angle of more than 35 degrees as a criterion of an unstable acute fracture; the in-service card r38gYidFi8 gives over 45 degrees as the indication for an opening wedge graft in malunion. Different questions; the table was not placed on r38gYidFi8 and the card is unchanged.",
 "Green's Table 16.1 gives 6–8 weeks of short-arm casting for tubercle and distal third fractures; the in-service card LTAzJ2TRug says 6 to 12 weeks. Recorded, card unchanged.",
 "The Kienböck figures of Green's 16 (16.54 to 16.86) sit on the two lunate cards H2cgvMRBzp and 5osHbHZQQC, the only Kienböck cards in the collection. Kienböck staging and treatment have no cards of their own yet; they belong to an update run, not to this figure rerun.",
]

# ======================= figure rerun pass 3 of 4 (2026-10-14): Green's ch13 Carpal Instability =======================
SOURCES += ["Figure rerun pass 3: Green's ch13 figures 13.1 to 13.68 and Tables 13.1 to 13.6 (typed from the page images)"]
TG13 = upd.tag("greens", 13)
_C13 = {
 1: "Frontal view of a dissected cadaver specimen showing the proximal row intercalated between the distal row and the two forearm bones. The radiocarpal (RC) and midcarpal (MC) joints are defined as the proximal and distal articular interfaces of the proximal row.",
 2: "The carpus has been “shotgunned” open at the midcarpal articulation to reveal the nearly spherical concave receptacle for the capitate-hamate joint (shaded).",
 3: "Schematic representation of wrist ligaments. A, Superficial palmar ligaments. B, Deep palmar ligaments. C, Superficial dorsal ligaments. D, Deep dorsal ligaments.",
 4: "Human cadaver wrist dissected to show the relationship of some ligaments with the underlying joint surfaces. The so-called space of Poirier (white dotted line) is a relatively weak interligamentous sulcus through which most perilunate dislocations occur.",
 5: "A, The C-shaped scapholunate interosseous ligament and its dorsal (dSLIL), membranous (mSLIL), and palmar components (pSLIL). B, The proximal edge of the dorsal intercarpal ligament is reflected off of its lunate insertion to demonstrate the dorsal capsuloligamentous scapholunate septum (DCSS).",
 6: "Schematic representation of the oval ring concept of the wrist suggested by Lichtman and colleagues. The distal carpal row, as a fixed unit, is connected medially to the triquetrum (link A) and laterally to the scaphoid (link B). In turn, these two bones are connected to the lunate by means of two more links (C and D).",
 7: "Sagittal computed tomography scans of the scaphoid (A) and lunate (B), covered by a transparent card with concentric circle scale marks. Indeed, the radius of curvature of the lunate (L) is longer than that of the scaphoid (S). Because of this, the scaphoid needs to rotate more than the lunate to get to the limits of flexion-extension.",
 8: "Direction of rotation of the proximal carpal row during radial to ulnar rotation of the wrist in the frontal plane. From neutral to radial deviation of the wrist the trapezium and trapezoid push the scaphoid into flexion. During ulnar deviation the hamate is the one that exerts compression onto the triquetrum, inducing extension, ulnar deviation, and slight pronation of the entire proximal row.",
 9: "Graphical display of range of motion (±1 standard deviation) for three pairs of human cadaveric wrists subjected to 2 Nm moments in 24 different directions. The elliptical envelope of wrist motion is oriented from radial extension to ulnar flexion, with the long axis projecting along the dart-thrower’s plane.",
 10: "The wrist can be thought of mechanically as a universal (cardan) type of articulation, utilizing joint axes in two planes angled 45 degrees to each other, and able to transmit torques across the proximal row in all wrist positions without losing stability.",
 11: "A, Like the most stable configuration of a boat at mooring, the lunate has four “critical ligament stabilizers” (two dorsal, two palmar, two radiocarpal, and two midcarpal) ensuring its postural stability, even when the scapholunate or lunotriquetral ligaments have been divided in isolation. B, Ruptures or attenuation of one or more of these ligament stabilizers lead to dissociative or nondissociative postural deformities of the bones of the proximal carpal row.",
 12: "Schematic representation of the mechanism of carpal stabilization. Ligaments are the primary stabilizers. When one ligament is seriously injured, a secondary neuromuscular reflex develops to compensate for the defect.",
 13: "Schematic representation of the four stages of perilunate instability, viewed from the ulnar side.",
 14: "Views of the two major patterns of sagittal malalignment as described by Linscheid et al. In dorsal intercalated segment instability (DISI) and volar intercalated segment instability (VISI) the lunate and triquetrum rotate abnormally in a dorsal or volar direction, respectively (red arrows).",
 15: "Gilula defined three smooth, curved lines (1, 2, and 3) joining the proximal and distal cortical surfaces of the carpal bones that help assess normal carpal relationships. A disruption or step-off in any one of these lines may indicate a major carpal injury.",
 16: "The shape of the lunate on a posteroanterior view may help differentiate a dislocated from a malaligned lunate. A, The lunate in a dorsal intercalated segment instability (DISI) position tends to have an ovoid configuration, with a prominent ulnar corner pointing toward the medial aspect of the wrist. B, The lunate in volar intercalated segment instability (VISI) has a “C”-shaped or moon-like appearance. C, In dorsal perilunate dislocations, the subluxed lunate appears as an isosceles triangle pointing distally.",
 17: "A, Schematic representation of the most frequent displacements (red curved arrows) exhibited by an SL dissociation under axial load in a supinated AP grip radiograph (white arrow). B, The scapholunate space is clearly shown in a PA pronated view with the tube angled 10 degrees from the ulnar side.",
 18: "Carpal angle determination is based on tracing axes to the carpal bones on true lateral radiographs. A, The scaphoid (S) is represented by a tangential line that connects the two palmar convexities of the bone. B, The lunate (L) axis is perpendicular to a line that joins the two distal horns of the bone.",
 19: "A, Carpal height ratio is calculated by dividing the carpal height (L2) by the length of the third metacarpal (L1). The normal ratio is 0.54 ± 0.03. B, To measure lunate translocation, Bouman and associates described a ratio of a line measuring the length of the articular surface of the radius (R) divided by the distance from the radial styloid to the proximal ulnar corner of the lunate (P-Lu). In normal wrists, this equates to 0.87 ± 0.04.",
 20: "A, Scaphoid view of a 16-year-old male with persistent nonunion and scaphoid nonunion advanced collapse (SNAC) I arthritis following internal fixation a year ago. B, 2D computed tomography demonstrates complex collapse deformity and bone loss.",
 21: "Utility of cartilage-sensitive MRI in SLAC wrist. Note the relative preservation of cartilage over the radiolunate joint (white arrows).",
 22: "Watson and colleagues described the scaphoid shift test. Firm pressure is applied to the palmar tuberosity of the scaphoid while the wrist is moved from ulnar to radial deviation (curved arrow). A “positive” test is seen in a patient with an SL tear or in a patient with a lax wrist; the scaphoid is no longer constrained proximally and subluxates out of the scaphoid fossa (straight arrow).",
 23: "Bilateral radiographic scapholunate widening is not uncommon. It is imperative to obtain comparative radiographs of both sides. In this case pronated closed fist radiographs were obtained from both sides but only one had substantial widening of the SL joint (white double arrow), indicative of traumatic SL disruption.",
 24: "Posteroanterior view of the wrist of a 35-year-old man who sustained a hyperextension injury 4 months before seeking medical attention. Note the foreshortened scaphoid with the ring sign (arrowheads), representing the frontal projection of the palmar tuberosity, and the increased scapholunate (SL) joint space (white double arrow), indicating the presence of SL dissociation with carpal malalignment.",
 25: "A, Lateral view of the same patient shown in Fig. 13.23. The scapholunate angle is abnormally wide (82 degrees) as a result of an abnormally flexed scaphoid and a lunate in DISI. B, Lateral view showing dorsal subluxation of the scaphoid.",
 26: "A, Coronal proton density (PD)-weighted image in a 64-year-old woman presenting with persistent pain following a fall 3 months prior demonstrates complete disruption of the interosseous scapholunate ligament, with band of torn fibers (white arrow) remaining attached along the lunate aspect.",
 27: "A, The “window” approach to the carpus preserves all dorsal ligaments while yielding clear visualization of the carpus. Note the capsuloligamentous attachments of the DRC and DIC to the lunate. B, The addition of a midcarpal window yields visualization of the distal carpal row and the distal scaphoid.",
 28: "Open reduction and scapholunate (SL) ligament repair in a 27-year-old man who sustained SL dissociation 6 weeks before surgery.",
 29: "A, The Blatt capsulodesis is a nonanatomic repair that advances the dorsal capsule and portions of the DIC insertion of the scaphoid to create a checkrein to scaphoid flexion. B, The sutures are advanced through the distal scaphoid and tied over a button on the thenar eminence for 8 weeks.",
 30: "Schematic representation of two capsulodesis procedures described to stabilize the scaphoid with complete, but reducible scapholunate (SL) dissociation. A, Laterally based dorsal intercarpal ligamentoplasty (DIL) described by Linscheid et al. B, Medially based DIC reconstruction described by Szabo.",
 31: "Schematic representation of “three-ligament tenodesis.” This technique was designed to stabilize irreparable, easily reducible scapholunate dissociations. A strip of flexor carpi radialis tendon is passed obliquely from the palmar scaphoid tuberosity to the dorsal ridge of the scaphoid where the dorsal SL ligament inserts.",
 32: "A 32-year-old lawyer sustained an injury to his left wrist while playing soccer 8 months ago. A, Posteroanterior (PA) radiograph showing relatively shortened scaphoid with mildly increased scapholunate (SL) interval. B, The scaphoid viewed from the dorsum could easily subluxate because the entire SL ligamentous complex was ruptured and could not be repaired (static reducible SL dissociation).",
 33: "Schematic representation using FCR tendon graft to reconstruct dorsal and volar scapholunate ligaments.",
 34: "Arthroscopically guided tendon reconstruction of both dorsal and volar scapholunate (SL) ligaments using a strip of flexor carpi radialis tendon (arrow), as described by Corella et al.",
 35: "Intraoperative photos demonstrating the SL 360-degree procedure. A, The graft has been passed from dorsal to volar through the lunate and volar to dorsal through the scaphoid to reconstruct the volar SL ligament. B, Demonstrating the new volar SL ligament. C, The graft has been passed back through the lunate, thereby reconstructing the dorsal SL ligament.",
 36: "Reduction-association of the scapholunate joint, the so-called RASL procedure, has been suggested to avoid the problem of recurrent diastasis after an SL ligament repair. Fernandez has reported good results by combining the RASL procedure with an extensor carpi radialis tenodesis, as illustrated in this figure.",
 37: "Schematic representation of the bone tunnels used in the scapholunotriquetral tenodesis introduced by Ross et al. A distally based FCR graft is tunneled through the scaphoid to emerge at the dorsal and ulnar aspect of the proximal pole.",
 38: "Tendon reconstructions of scapholunate (SL) dissociations can only be effective if the lunate is stable. An associated ulnar translation of the carpus will lead to failure. The red arrow indicates subluxation of the scaphoid and the yellow arrow indicates ulnar translocation of the lunate.",
 39: "A, Schematic representation of the so-called antipronation spiral tenodesis (arrows) described in a case report by Chee et al. It is recommended for reducible scapholunate dissociation with instability of the radiolunate articulation. B to F, ECRL spiral tenodesis.",
 40: "The ANAFAB (anatomic front and back) procedure simultaneously reconstructs the radiopalmar STT, the dorsal scapholunate, dorsal intercarpal, and the long radiolunate ligaments, while avoiding the need for Kirschner wires by augmenting the repair with synthetic tape.",
 41: "Schematic representation (A) and case example (B) of a radioscapholunate fusion with distal scaphoidectomy: an option when a scapholunate dissociation is not easily reducible and the cartilage at the midcarpal joint is intact. The technique preserves the important midcarpal joint and the dart-thrower’s motion.",
 42: "A, Schematic representation of typical carpal bone displacements (curved arrows) that occur when the extrinsic and intrinsic lunotriquetral-supporting ligaments have failed; the unconstrained triquetrum migrates proximally, especially in ulnar inclination (straight arrows); and the distal row supinates. B, In this radiograph of LT dissociation, the foreshortened scaphoid and triangular-shaped lunate indicates their rotation into flexion.",
 43: "A, The “shear test” as described by Kleinman is similar to the ballottement test described by Reagan and coworkers. B, Opposite forces (black arrows) are applied to induce abnormal displacement (red arrows) to a lunotriquetral joint suspected of ligament injury. This test is painful for a patient with a sprain or instability of the LT joint.",
 44: "A, Posteroanterior view of a static lunotriquetral dissociation. Note the moon-like configuration of the lunate in volar intercalated segmental instability. B, The pathognomonic “seagull”-appearing outline of the distal LT border (red line).",
 45: "Dynamic radiographs of static lunotriquetral dissociation. A, During radial deviation, the scaphoid and the lunate are abnormally palmar flexed, but the triquetrum is normally aligned relative to the lunate (up arrow). B, During ulnar deviation, there is a distal step-off between the lunate and the triquetrum (down arrow).",
 46: "A, The lunotriquetral angle is difficult to identify in a lateral radiograph of a normal wrist, and its quantification difficult to reproduce. Yet identifying the relative angle of the triquetral (Tq) axis relative to the lunate axis may be of help to discriminate between a (B) carpal instability nondissociative (CIND-VISI) wrist and a wrist with (C) LT dissociation. In the LT dissociated wrist, by contrast, the triquetral axis is always angled dorsal to the lunate’s longitudinal axis.",
 47: "A complete nonrepairable LT injury was found arthroscopically (A), so it was decided to perform an open tendon reconstruction of the palmar (B) and dorsal (C) LT ligaments using a slip of the extensor carpi ulnaris tendon, according to Shin and colleagues.",
 48: "Simplified representation of the four types of carpal instability nondissociative (CIND), and the most common displacements involved (arrows). A, Radiocarpal instability, in which the entire carpus is dissociated from the radius and ulna and may be displaced in different directions, most commonly ulnarly. B, Proximal row instability is manifested at both radiocarpal and midcarpal joints simultaneously. C, Pure midcarpal instability (CIND-MC).",
 49: "Ulnar translocation in a 50-year-old woman with rheumatoid arthritis. A, Widened radial styloid-scaphoid space (white double arrow). B, This unstable situation can be reduced in acute stages by laterally directed pressure (black arrow).",
 50: "When the wrist inclines ulnarly, the proximal row undergoes a progressive extension. In some cases, however, that extension is not smooth and progressive—that is, the proximal row suddenly snaps into extension at the end of ulnar inclination. It is the so-called catch-up clunk.",
 51: "Stress views are particularly important to assess dynamic instabilities. In a 23-year-old patient, a combination of traction (black arrow) and ulnar inclination (UD) showed an increased scaphotrapezial gap (white arrow), “yawn sign,” which was not present on the contralateral side.",
 52: "In the initial phase, wrists with a painful CIND-VISI instability should be treated with a so-called pisiform boost splint—a three-point (red arrows) gutter splint (A) with padding on the volar surface of the pisiform that maintains the proximal row neutrally aligned and prevents the “catch-up clunk” (B).",
 53: "A 21-year-old man sustained a hyperextension injury to the right wrist 2 years earlier. Dynamic radiographs showed a sudden shift (arrow) of the lunate and scaphoid from a flexed (A) to an extended (B) position as the wrist reached a certain degree of ulnar inclination.",
 54: "A tenodesis procedure that reinforces the two major ligaments involved in CIND-VISI. A distally attached strip of the extensor carpi radialis brevis (ECRB) tendon is raised and passed through holes in the capitate and triquetrum (red arrows) to recreate the ulnar limb of the arcuate ligament (triquetrum-capitate bundles) and the dorsal radiocarpal ligament.",
 55: "Carpal dislocations constitute a spectrum of injury, and the initial lateral radiograph in a patient with carpal dislocation may depict a configuration at any point on that spectrum. A, “Pure” dorsal perilunate dislocation. B, Intermediate stage. C, “Pure” volar lunate dislocation.",
 56: "Posteroanterior (A) and lateral (B) radiographs, as well as 3D reconstruction of a computed tomography scan seen from both the volar (C) and dorsal (D) sides of the wrist of a patient who sustained a transscaphoid perilunate dislocation with dorsal enucleation of the proximal pole of the scaphoid.",
 57: "Schematic representation of Tavernier’s method of reduction of dorsal perilunate dislocations. With the wrist slightly extended, gentle manual traction is applied (1). Without releasing such traction, and while the lunate is stabilized palmarly by the surgeon’s thumb, the wrist is flexed until a reduction clunk occurs (2). This indicates that the proximal pole of the capitate has engaged the dorsal horn of the lunate. At this point, traction is released, and the wrist is brought back to neutral (3).",
 58: "Nonoperative treatment of this dorsal perilunate dislocation, which consisted of reduction, cast immobilization for 7 weeks, and physical rehabilitation, was considered successful until the patient was assessed 8 years after the injury. A to C, Chronic scapholunate dissociation (black arrow) associated with ulnar translation of the lunate (white arrow) was the result of this suboptimal reduction.",
 59: "A, Computed tomography scan and 3D reconstruction of unreduced perilunate dislocation obtained 3 days after the injury. B, Surgical approach using an extended carpal tunnel incision allows visualization of the distal surface of the lunate. After reduction, the disrupted palmar lunotriquetral ligament (arrow) was repaired adding further stability to the proximal row. C, Placement of stabilizing Kirschner wires across the scapholunate and LT joints.",
 60: "A, Schematic representation of the two levels of ligament disruption that are seen with a perilunate dislocation (red arrow) palmarly: the origin of the radioscaphocapitate ligament may have avulsed off the radial styloid (1), and the palmar lunotriquetral ligament often is disrupted through its midsubstance (2). B, Postreduction drawing showing apposition of the torn ligaments.",
 61: "A, Posteroanterior view of wrist shows a transscaphoid perilunate dislocation. B, A 3D reconstruction of computed tomography scan obtained soon after confirms the injury. C, Dorsal surgical approach provided excellent visualization of the structures involved.",
 62: "A, Probable mechanism of fracture-dislocation of the capitate as part of the scaphocapitate syndrome, popularized by Fenton. Extreme wrist hyperextension can result in impaction of the neck of the capitate against the dorsal lip of the radius, causing its fracture (I). In some cases, the subsequent axial compression can displace the proximal fragment further, which now appears fully (180 degrees) rotated (III).",
 63: "Lateral (A) and posteroanterior (B) radiographs of a transscaphoid, transtriquetrum, perilunate dislocation. In this case there is a sagittal fracture of the triquetrum (arrow). The intercarpal lunotriquetral ligaments are probably intact.",
 64: "Volar lunate (L) dislocation was not diagnosed at presentation until median nerve symptoms forced reexamination of the initial radiographs. The enucleated lunate, surrounded by scar tissue, is demonstrated in the carpal tunnel.",
 65: "Example of a rare translunate anterior dislocation of the wrist. A, Initial posteroanterior view could be easily diagnosed as a static lunotriquetral dissociation because the lunate (L) shows the typical moon-like configuration. B, Careful assessment of the lateral view shows the presence of a fracture of the palmar lip of the lunate and an anterior dislocation of the distal row.",
 66: "Schematic representation of the most frequently reported axial fracture-dislocations. A to C, In axial-radial dislocations, there is an unstable segment displaced in a radial direction. D to F, The opposite instability is seen among the axial-ulnar dislocations.",
 67: "Perihamate, peripisiform axial-ulnar dislocation. Vertical disruption involves the distal carpal row and the base of the third and fourth metacarpals. The pisiform is ulnarly displaced because it remains attached to the flexor carpi ulnaris tendon complex.",
}
_W13 = {6: 300, 10: 450, 12: 450, 16: 450, 22: 300, 31: 300, 34: 300, 36: 300, 37: 300, 38: 300, 43: 450, 51: 300, 57: 450, 60: 450}
for _n, _c in _C13.items():
    _k(f"R{_n}", "a", f"Green's Figure 13.{_n}. {_c}", f"Greens_ch013_fig13.{_n}.png", _W13.get(_n, 450), [TG13])
T132 = _tb2("Green's Table 13.2. Analysis of Carpal Instability.", ["Category I: Chronicity", "Category II: Constancy", "Category III: Etiology", "Category IV: Location", "Category V: Direction", "Category VI: Pattern"], [
 ["Acute, &gt;1 week (maximum primary healing potential)<br>Subacute, 1 to 6 weeks (some healing potential)<br>Chronic, &gt;6 weeks (little healing potential)", "Occult<br>Dynamic<br>Static reducible<br>Static irreducible",
  "Congenital<br>Traumatic<br>Inflammatory<br>Neoplastic iatrogenic<br>Miscellaneous", "Radiocarpal<br>Proximal intercarpal<br>Midcarpal<br>Distal intercarpal<br>CMC<br>Specific bones",
  "VISI rotation<br>DISI rotation<br>Ulnar translation<br>Dorsal translation<br>Other", "Carpal instability dissociative (CID)<br>Carpal instability nondissociative (CIND)<br>Carpal instability complex (CIC)<br>Carpal instability adaptive (CIA)"]],
 foot="<i>CMC,</i> Carpometacarpal; <i>DISI,</i> dorsal intercalated segmental instability; <i>VISI,</i> volar intercalated segmental instability.<br>Modified from Larsen CF, Amadio PC, Gilula LA, Hodge JC. Carpal instability analysis: I. <i>J Hand Surg Am</i> 20(5):757–764, 1995.")
T133 = _tb2("Green's Table 13.3. Major Patterns of Carpal Instability.", ["Pattern", "Subtype", "Features"], [
 ['<td rowspan="2">Carpal instability dissociative (CID)</td>', "Scapholunate dissociation", "Rotatory subluxation<br>Scapholunate diastasis<br>Dorsal scaphoid translation<br>DISI"],
 ["Lunotriquetral dissociation", "LT dissociation<br>VISI"],
 ['<td rowspan="4">Carpal instability nondissociative (CIND)</td>', "Radiocarpal", "Dorsal, ulnar, volar"],
 ["Combined midcarpal/radiocarpal", "VISI, DISI"], ["Traumatic proximal row", "VISI, DISI"], ["Midcarpal", "CLIP, CCI"],
 ['<td rowspan="3">Carpal instability complex (CIC)</td>', "Carpal dislocations", "Radiocarpal/intercarpal"],
 ["Combined intercarpal/radiocarpal", "Type 2 ulnar translocation"], ["Axial disruptions of the carpus", "Axial-ulnar<br>Axial-radial<br>Axial-radial-ulnar"],
 ["Carpal instability adaptive (CIA)", "Distal radius malunion<br>Neuromuscular conditions", "VISI, DISI nondissociative"]])
T134 = _tb2("Green's Table 13.4. Staging of SL Instability.", ["", "Stage 1", "Stage 2", "Stage 3", "Stage 4", "Stage 5", "Stage 6", "Stage 7"],
 [[lab] + ["Yes"] * k + ["No"] * (7 - k) for lab, k in [("Partial injury", 1), ("Repairable", 2), ("Normal RS angle", 3), ("Lunate aligned", 4), ("Reducible", 5), ("Normal cartilage", 6)]],
 foot="<i>RS,</i> Radioscaphoid; <i>SL,</i> scapholunate.<br>Modified from Garcia-Elias M, Lluch AL, Stanley JK. Three-ligament tenodesis for the treatment of scapholunate dissociation: indications and surgical technique. <i>J Hand Surg Am</i> 31(1):125–134, 2006.")
T135 = _tb2("Green's Table 13.5. Arthroscopic EWAS Staging of Scapholunate Interosseous Ligament Ruptures.", ["Stage", "Description", "Arthroscopic Testing of Scapholunate Joint From the Radial Midcarpal Portal"], [
 ["I", "Elongation", "No passage of the probe"],
 ["II", "Rupture of the proximal SL membrane", "Passage of the tip of the probe in the SL space without widening"],
 ["IIIA", "II + disruption of the volar SL ligament", "Volar SL joint widening when tested with the probe (anterior laxity)"],
 ["IIIB", "II + disruption of the dorsal SL ligament", "Dorsal SL joint widening when tested with the probe (posterior laxity)"],
 ["IIIC", "II + rupture of the volar and dorsal SL ligaments", "Global widening of SL space, reducible with removal of probe"],
 ["IV", "IIIC + SL gap (no misalignment)", "SL diastasis without additional radiographic abnormalities; arthroscope may enter the radiocarpal joint from the midcarpal joint"],
 ["V", "IV + carpal misalignment", "Wide SL gap with radiographic anomalies"]],
 foot="<i>EWAS,</i> European Wrist Arthroscopy Society; <i>SL,</i> scapholunate.<br>Data from Messina JC, Van Overstraeten L, Luchetti R, Fairplay T, Mathoulin CL. The EWAS classification of scapholunate tears: an anatomical arthroscopic study. <i>J Wrist Surg</i> 2(2):105–109, 2013.")
T136 = _tb2("Green's Table 13.6. Palmar Midcarpal Instability.", ["Grade", "Type", "Description", "Surgical Treatment Options"], [
 ["0", "Presymptomatic", "No symptoms of instability but able to perform voluntary catch-up clunk.", "No treatment"],
 ["1", "Dynamic", "Symptoms of giving way. Symptoms reproduced with a positive midcarpal shift test. No voluntary clunk or sag.", "Soft tissue stabilization or arthroscopic capsular shrinkage"],
 ["2", "Voluntary dynamic", "Symptoms of giving way with voluntary subluxation (ulnar sag sign or dynamic catch-up clunk).", "Soft tissue stabilization or arthroscopic capsular shrinkage"],
 ["3", "Static reducible", "VISI deformity on lateral x-ray at rest. Deformity easily reducible on manipulation.", "Soft tissue stabilization or bone procedure"],
 ["4", "Static irreducible", "Fixed VISI deformity on lateral x-ray at rest. Not easily reducible. Locked.", "Bone procedure"]],
 foot="<i>VISI,</i> Volar intercalated segment instability.<br>Modified from Hargreaves DG. Midcarpal instability. <i>J Hand Surg Eur</i> 41(1):86–93, 2016.")
for _i, _h in [(2, T132), (3, T133), (4, T134), (5, T135), (6, T136)]:
    _t(f"TG13{_i}", "a", _h, f"Green's Table 13.{_i}.", [TG13])

_SLX = ["R28", "R29", "R30", "R31", "R32", "R33", "R34", "R35", "R36", "R37", "R39", "R40", "R38"]
_LT = ["R42", "R44", "R45", "R46", "R43", "R47"]
_CIND = ["R48", "TG133", "R50", "R53", "R52", "R54", "R49", "TG136"]
ASSIGN.clear(); ASSIGN.update({
 "x7hDDx+WCJ": ["R1"], "3htJ8lVuch": ["R1"], "8aXs5hdeh2": ["R1"], "KoLUJdBgDz": ["R10", "R2", "R8"], "+afa2sO072": ["R9", "R2"],
 "+AIkmshUlr": ["R3"], "ZftjRiBWxt": ["R3"], "eOeStKjBQX": ["R3", "R4"], "EARQE6yrWe": ["R3"], "vpH5h151V1": ["R3"], "ofimU70taX": ["R3"], "3qMPNIW2mB": ["R3", "R5"],
 "Z0DAQyDk7S": ["R3", "R5"], "sFr5rWqHYC": ["R4", "R3"], "2ArFxA96Qh": ["R4", "R13", "R60"], "9dCqtQ/kFu": ["R5"], "WhI0ltlfrC": ["R5", "R11"],
 "LpshxlB2V2": ["R7", "R8", "R6"], "qWC89ZEYUs": ["R14", "TG132", "TG133", "R6", "R11"] + _CIND,
 "oH8h1EQxSd": ["R14", "R25", "R18", "R16", "TG132", "TG133"], "K4/EVWsTw4": ["R14", "R16", "R18", "TG132", "TG133"] + _LT, "FIzQN9Ctaj": ["R18", "R25"],
 "J8V81ChR7E": ["R14", "TG132"], "zCv8jyfCsV": ["R14", "TG132", "R43"],
 "fv36ES0SmZ": ["R15"], "bUuKINq1mE": ["R15"],
 "KTWSLR/Jw+": ["R24", "R17", "R23"], "PyTfrMywnv": ["R24", "R17"], "CsvIvDNdYR": ["R23", "R17", "R32"],
 "B6sS4Mkky/": ["R22"], "TxThCkg+fA": ["R11", "R12", "R51", "TG134"] + _SLX[:4],
 "MD1XeYuVeb": ["TG135", "TG134", "R26"] + _SLX, "BuGKBYVEeu": ["R26", "TG135", "TG134", "R34"], "3uPzU+sMSy": ["R26", "R21"],
 "KMJdtx1oW9": ["R20"], "bwOGQeIOEl": ["R20"], "kq/+pV31JO": ["R21", "R19", "R41", "TG134"], "aHMs/FsmMm": ["R21"], "QXXR8rN3D0": ["R41"],
 "vfPgH6VjaF": ["R27", "R61"], "xVeSiN0Ay7": ["R13"], "LJxrjdHlV2": ["R13"], "730yV5hZrJ": ["R13", "R55"],
 "ra7hwP1Rxr": ["R55", "R64", "R16"], "pg84PAyMZn": ["R55"], "eFUrvxvwtF": ["R55"], "ISIUZnNgsm": ["R64", "R59"],
 "D/dE/b8YiD": ["R56", "R61"], "NJ+T35BU7e": ["R57"], "Gl++4v76/v": ["R58"], "EcLVSEevLe": ["R59", "R60"],
 "U5XU0oxMlP": ["R62"], "lUauCw+yJt": ["R62"], "9cpjh74cxR": ["R63"], "G5J923QWkn": ["R65"],
 "imW9YBsQ24": ["R66"], "aA3I/8PEth": ["R66"], "ouJrF//Ces": ["R66"], "dIXr0mgove": ["R66", "R67"],
 "H2cgvMRBzp": ["R19"],
})
for _g in [g for g, f, t in upd.chapter_notes(upd.ro(), 87) if g not in ASSIGN]: ASSIGN[_g] = []
figrun.apply(87, NEW, UPD, K, ASSIGN, strict=True)
FIGSCOPE += ["greens 13"]; TBLSCOPE += ["greens 13"]
FIGSKIP["greens8:13:13.68"] = "single case radiograph of a type I anterolateral dislocation of the scaphoid, a rarity that is not carded and not board-tested"
TBLSKIP["greens8:13:tbl13.1"] = "list of the abbreviations used in the chapter (ligament and joint names); no classification, threshold or treatment rule"
NOTES += [
 "Pass 3 (Green's 13): 67 figures placed, 13.68 omitted; Tables 13.2 to 13.6 placed, Table 13.1 (abbreviation list) omitted.",
 "Green's Table 13.2 prints the acute category as 'Acute, >1 week (maximum primary healing potential)'; Janis Table 74.1 prints 'Acute <1 week'. Both typed as printed; the Green's line reads like a printing error. No card tests it.",
]
