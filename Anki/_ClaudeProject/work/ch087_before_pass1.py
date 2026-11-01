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
