import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Gap-check of the existing 130-note set against the ISE Hand fractures and dislocations deck (2010-2024, 31 questions) and the Hoppe in-service review: Hand fractures", "Grabb ch 86 figures 86.1, 86.4, 86.5, 86.7, 86.8, 86.9 extracted from the PDF"]
I = " [ASPS in-service rationale]"; H = " [Hoppe in-service review]"
XT = {}
BR = "!!PSU::Board.Recall::Hand"; NF = "!!PSU::Needs.Figure::Hand"
def F(n, cap, w=450): return f'Figure 86.{n}. {cap}<br><img src="GrabbSmith9_ch86_fig86.{n}.png" style="width: {w}px;">'
F1 = F(1, "Rotational deformity with digital overlap. Black lines show normal alignment, with the fingertips pointing to the scaphoid.")
F4 = F(4, "Pre- and postreduction films demonstrating a dorsal block pin for an unstable distal phalangeal articular fracture.")
F5 = F(5, "Deformity of a proximal phalanx fracture based on the deforming forces of the FDS and central slip.")
F7 = F(7, "Deforming forces acting on a Bennett fracture.")
F8 = F(8, "Reduction maneuver for a Bennett fracture.")
F9 = F(9, "Small finger carpometacarpal fracture dislocation with shortening of the metacarpal head compared with the normal cascade.")

NEW = [
dict(t="The fixation construct that gives absolute stability and primary bone healing without callus is the {{c1::lag screw}}.",
     x="absolute stability: no micromotion, direct osteonal remodeling<br>relative stability: indirect healing through callus",
     a="Absolute stability is achieved with constructs that heal by primary (Haversian) healing. These constructs do not allow micromotion, are low strain at the fracture site, and have high fixation stiffness. This form of bone healing occurs with absolute fracture stability, direct osteonal remodeling, and no callus formation. Relative stability allows for indirect healing, which goes through the phases of inflammation, soft callus formation, hard callus formation, and then remodeling. Of the choices, lag screw technique is the only one that will achieve primary healing of a fracture."+I, tags=[BR]),
dict(t="A PIP fracture-dislocation that needs more than {{c1::30 degrees}} of flexion to stay reduced is unstable and needs surgical management.",
     x="extension block splinting is safe up to a 30 degree block<br>more flexion risks a late flexion contracture",
     a="Those fractures that require more than 30 degrees of flexion to maintain reduction are considered unstable and therefore require some form of surgical management for maintenance of reduction (dorsal block pinning, or open reduction and internal fixation).<br>If the PIP fracture/dislocation can be maintained stable with 30 degrees of flexion, then this is suitable to treat by extension block splinting. There is a risk of late flexion contracture if greater than 30 degrees of flexion is required to maintain PIP joint stability."+I, tags=[BR]),
dict(t="A pulseless but well-perfused hand after reduction of a pediatric supracondylar fracture is managed by {{c1::observation}}.",
     x="most recover a palpable radial pulse within 24 to 48 hours",
     a="Most patients who lack pulses immediately after reduction, but who have an otherwise perfused hand, go on to recover a palpable radial pulse within 24 to 48 hours after the reduction. In this patient with a perfused hand, observation can be expected to result in a good outcome."+I+"<br>Pulseless extremity following supracondylar fracture reduction should be observed as long as hand is perfused as most will regain pulses within 24-48 hours"+H, tags=[BR]),
dict(t="An untreated bony mallet nonunion can progress to a secondary {{c1::swan neck}} deformity.",
     x="dorsal subluxation of the lateral bands, attenuation of the volar plate at the PIP joint",
     a="If untreated, the DIP extension loss due to a non-union of a bony mallet injury may progress to a swan neck deformity through compensatory proximal phalangeal hyperextension in the setting of continued and persistent flexion at the distal interphalangeal joint. A secondary swan neck deformity may occur because of dorsal subluxation of the lateral bands and attenuation of the volar plate and transverse retinacular ligament at the PIP joint level."+I, tags=[BR]),
dict(t="Fifth CMC fracture-dislocations are often missed on standard views and are best shown on a lateral view with {{c1::30 degrees of pronation}}.",
     x="shows dorsal subluxation of the metacarpal off the hamate<br>CT if plain films are inconclusive",
     a="Injuries to the fifth carpometacarpal joint, including subluxation, dislocation, and fracture-dislocation, are often missed with standard two-view and three-view hand images. Lateral with 30 degrees of pronation. This view is especially helpful for detecting subluxation of the metacarpal dorsally off of the hamate. In some cases, CT scan may be warranted if plain films are inconclusive."+I, g=F9, tags=[BR]),
dict(t="After a volar PIP dislocation, central slip injury is suspected and the joint is splinted in {{c1::extension}} for 3 to 6 weeks.",
     x="dorsal dislocation: dorsal block splinting and early motion",
     a="Dislocations of the proximal interphalangeal joint may be treated with splinting, typically dorsal block splinting, and early motion. In the setting of a volar dislocation, where injury to the central slip is suspected, splinting for 3 to 6 weeks in extension may be necessary."+I, tags=[BR]),
dict(t="The bone graft material most likely to provide osteogenesis is {{c1::cancellous autograft}}.",
     a="The material that will most likely provide osteogenesis is cancellous autograft. Demineralized bone matrix does not contain calcium, but retains growth factors and proteins as the nonmineralized components of bone."+I, tags=[BR]),
dict(t="A bone defect of the hand under {{c1::6 to 8 cm}} is reconstructed with nonvascularized autologous bone graft, typically corticocancellous iliac crest.",
     x="larger, critical defects: free vascularized bone flap",
     a="In a patient with a noncritical (less than 6- to 8-cm) bone defect of the hand, reconstruction with an autologous bone graft provides the best combination of maximal healing and minimal morbidity. Corticocancellous grafts from the iliac crest are the typical source. Free vascularized bone flaps, such as the fibula, are essential tools when dealing with critical bone defects (greater than 6 to 8 cm)."+I, tags=[BR]),
dict(t="In an irreducible dorsal MCP dislocation of the index finger, the metacarpal neck is trapped between the {{c1::lumbrical}} radially and the flexor tendons ulnarly.",
     x="volar plate interposed in the joint<br>index finger most common, then the little finger",
     a="With complete dislocation, the volar plate ruptures in the membranous proximal portion and becomes interposed in the joint. This is not possible in an irreducible MCP dislocation because additional taut medial and lateral structures are drawn around the narrow metacarpophalangeal neck. At the index finger, the structures include the lumbrical on the radial side and the flexor tendons on the ulnar side. The digit involved most commonly is the index finger, followed by the little finger."+I+"<br>Flexor tendons, lumbricals, volar plate often block reduction of irreducible MCPJ dislocations"+H, tags=[BR]),
dict(t="A dorsal thumb MCP dislocation is reduced by gentle {{c1::hyperextension}} with direct pressure on the dorsal base of the proximal phalanx.",
     x="hyperextension extricates the interposed volar plate",
     a="Most metacarpophalangeal (MCP) dislocations of the thumb are dorsal and are reducible. The standard technique is gentle hyperextension of the MCP joint with direct pressure on the dorsal base of the proximal phalanx. Reduction becomes more difficult when the volar plate becomes interposed between the metacarpal head and the proximal phalanx. Hyperextension helps extricate the volar plate and allow reduction."+I+"<br>Dorsal MCP reduction of thumb: gentle hyperextension with volar directed pressure"+H, tags=[BR]),
dict(t="In a complete thumb UCL tear, the {{c1::adductor aponeurosis}} can become interposed between the ligament and the bone.",
     a="UCL injury of thumb may result in adductor aponeurosis interposed between it and bone<br>Complete UCL injury: adductor aponeurosis often interposed; order: sagittal band, aponeurosis, col. ligament"+H, tags=[BR]),
dict(t="PIP joint arthrodesis angles from the index to the small finger are {{c1::40, 45, 50, and 55 degrees}}.", a="Arthrodesis PIPJ: 40/45/50/55"+H, tags=[BR]),
dict(t="MCP joint arthrodesis angles are 15 degrees for the thumb and {{c1::25, 30, 35, and 40 degrees}} from the index to the small finger.", a="Arthrodesis MCPJ: 15/25/30/35/40"+H, tags=[BR]),
dict(t="In a jersey finger with a bony fragment, the fragment is held in place by the {{c1::A4}} pulley.", a="Bone fragment in jersey finger held in place by A4"+H, tags=[BR]),
dict(t="A thumb UCL injury with under {{c1::30 to 35 degrees}} of laxity under load is treated with 4 weeks of immobilization.",
     x="or under 10 to 15 degrees of difference from the other thumb<br>more laxity: operative repair",
     a="Injuries to the ulnar collateral ligament (UCL) of the thumb metacarpophalangeal joint (skier's thumb Injury) can be successfully treated with 4 weeks of immobilization provided that the injury results in either no instability, or limited (<30 to 35-degree laxity under load, or <10 to 15-degree difference from the contralateral UCL under load) instability. The photographs provided show 40 to 45 degrees of laxity, which differs substantially from the contralateral (<10 degrees) thumb. Treatment of this injury requires operative intervention."+I, tags=[BR]),
]

UPD = {
 "txrN/zXND3": dict(add=dict(g=F1), tags_rm=[NF]),
 "Jr0OMTPv7f": dict(add=dict(g=F1)),
 "jUuo9YEN0H": dict(add=dict(g=F4), tags_rm=[NF]),
 "PUJfmZUMhI": dict(add=dict(g=F5)),
 "wFz242t9We": dict(add=dict(g=F7, a="The larger fragment consisting of the remaining metacarpal base subluxates proximally, radially, and dorsally due to deforming forces from the abductor pollicis longus and the thumb extensors."+I)),
 "Xu6reeNReD": dict(add=dict(g=F7, a="A variable-sized volar ulnar fragment of the metacarpal base articular surface remains in position by attachment of the anterior oblique ligament to the trapezium."+I)),
 "aYgqFkZn0E": dict(add=dict(g=F7)),
 "gE7ornjteE": dict(add=dict(g=F8, a="These forces must be countered to reduce the fracture, thus, requiring axial distraction, pronation, and abduction of the metacarpal shaft, while simultaneously applying external pressure at the radial base."+I+"<br>Reduction of Bennett fracture performed by traction, palmar abduction, pronation"+H), tags_rm=[NF], tags_add=[BR]),
 "m2gSD6uE8p": dict(add=dict(g=F8)),
 "W3itGB0CSy": dict(add=dict(g=F9), tags_rm=[NF]),
 "Vmn10hS8dW": dict(add=dict(x="[GRABB: 50-60°; IN-SERVICE: 10, 20, 30, 40 degrees for digits two to five, small finger deformities of 40 to 70 degrees tolerated]",
                             a="Angulation is usually dorsal tip-oriented because of intrinsic and extrinsic muscle pull. A good rule of thumb is the 10, 20, 30, 40 for digits two, three, four, and five.<br>Angulation deformities in the little finger up to 40 to 70 degrees have been followed and found to have no functional impairment."+I), tags_add=["!!PSU::Needs.Review::Hand", BR]),
 "nQdqXm+ttB": dict(add=dict(a="Because of the lack of compensatory CMC motion in the index and long metacarpal neck fractures, there is universal agreement that residual angulation greater than 10 to 15 degrees should not be accepted."+I+"<br>Angulation greater than 10-15 degrees in IF/MF MC neck fx poorly tolerated"+H), tags_add=[BR]),
 "ElAiPgtx1T": dict(add=dict(a="Malrotation causes scissoring of the affected digit, which will adversely affect neighboring digits. This will affect activities of daily living and is an indication for operative intervention."+I), tags_add=[BR]),
 "5uC8C1IhUe": dict(add=dict(a="This patient has a Seymour fracture, or an open physeal/juxta-epiphyseal fracture of the distal phalanx. These injuries present as mallet-like injuries, but they are open fractures by definition. The treatment of choice is open reduction, debridement of the fracture site, repair of associated nail bed laceration, and Kirschner wire fixation of the fracture across the distal interphalangeal (DIP) joint."+I+"<br>Seymour fracture - repair of nail bed, open reduction, k-wire fixation across DIPJ"+H), tags_add=[BR]),
}
DUP_OK = []
NOTES = [
 "Gap-check only: the chapter already had 130 notes from Grabb. Fifteen facts from the in-service decks and the Hoppe review were missing and were added.",
 "Figures: six Grabb ch 86 figures were extracted and placed on ten existing cards and one new card. Four cards lost their Needs.Figure tag (fingertips to the scaphoid, extension block pinning, Bennett reduction, metacarpal cascade).",
 "Still Needs.Figure::Hand: uujDGThYS2 (Weiss and Hastings classification) and YgpGfLUAO/ (dynamic external fixator). Grabb ch 86 has no figure for either.",
 "Vmn10hS8dW (acceptable small finger metacarpal neck angulation) is now tagged Needs.Review: Grabb gives 50 to 60 degrees, the in-service rule of thumb is 10, 20, 30, 40 degrees for index through small. Both are on the card; the stem still tests the Grabb number.",
 "Arthrodesis angles and the Stener-type interposition card rest on one-line Hoppe review notes only; no textbook sentence was read for them.",
]

# =====================================================================================================================
# ---------------- update run with figure and table mandates (Card Instructions v15), 2026-10-14
# Pass 1 (core): Grabb 86, Janis 76 and 77, Michigan 39 (hand part), in-service deck and Hoppe re-read in full.
import figrun, re as _re, sqlite3 as _sq
SOURCES += ["Grabb ch86 (re-read in full)", "Janis ch76 and ch77 (read in full)", "Michigan ch39, hand fracture and dislocation sections (read in full)",
            "ISE Hand fractures and dislocations deck (isegap, 31 questions)", "Hoppe in-service review: Hand Fractures"]
_TJ76, _TJ77, _TM39 = upd.tag("janis", 76), upd.tag("janis", 77), upd.tag("michigan", 39)
XT = dict(m=_TM39)          # Janis tags are given per card (76 or 77), never automatically
_TB = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
def _tbl(cap, head, rows, foot=""):
    h = ("<tr>" + "".join(f"<th>{c}</th>" for c in head) + "</tr>") if head else ""
    b = "".join("<tr>" + "".join((c if c.startswith("<t") else f"<td>{c}</td>") for c in r) + "</tr>" for r in rows)
    return f"<b>{cap}</b><br>" + _TB + h + b + "</table>" + (f"<br>{foot}" if foot else "")
def _fig(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
K = {}
def _k(key, col, cap, file, w=450, tags=()): K[key] = (col, _fig(cap, file, w), file, list(tags))
def _t(key, col, html, ident, tags=()): K[key] = (col, html, ident, list(tags))

# ---- Grabb 86 figures (86.1, 86.4, 86.5, 86.7, 86.8, 86.9 are in the collection from the October 5 run; 86.2, 86.3, 86.6 new)
_GF = "GrabbSmith9_ch86_fig86.{}.png"
_k("G1", "g", "Figure 86.1. Rotational deformity with digital overlap. Black lines show normal alignment, with the fingertips pointing to the scaphoid.", _GF.format(1))
_k("G2", "g", "Figure 86.2. Salter-Harris classification. I Fracture through the physis without impaction. II Extra-articular fracture involving the physis. III Intra-articular fracture involving the physis. IV Fracture involving both the metaphyseal extraphyseal bone (extra-articular) and the articular surface. V Fracture through the physis with impaction/physeal destruction.", _GF.format(2), 500)
_k("G3", "g", "Figure 86.3. Strategies of nonoperative fracture management from least to most invasive.", _GF.format(3))
_k("G4", "g", "Figure 86.4. Pre- and postreduction films demonstrating a dorsal block pin for an unstable distal phalangeal articular fracture.", _GF.format(4))
_k("G5", "g", "Figure 86.5. Deformity of a proximal phalanx fracture based on the deforming forces of the FDS and central slip.", _GF.format(5))
_k("G6", "g", "Figure 86.6. Radiographs demonstrating a proximal interphalangeal joint fracture dislocation with significant volar comminution (A and B), treated with dynamic external fixator (C and D), and late postoperative result (E and F).", _GF.format(6))
_k("G7", "g", "Figure 86.7. Deforming forces acting on a Bennett fracture.", _GF.format(7))
_k("G8", "g", "Figure 86.8. Reduction maneuver for a Bennett fracture.", _GF.format(8))
_k("G9", "g", "Figure 86.9. Small finger carpometacarpal fracture dislocation with shortening of the metacarpal head compared with the normal cascade.", _GF.format(9))
# ---- Grabb 86 tables, typed from the page images (p2877, p2880-2881, p2890) and checked cell by cell
TG1 = _tbl("Table 86.1. Radiographic description of metacarpal and phalangeal fractures.", ["", "Metacarpal", "Phalangeal"], [
 ["Location", "Head, neck, shaft, base", "Condyles (head), tuft (distal phalanx), shaft, base"],
 ["Angulation", '<td colspan="2">A descriptor of diaphyseal fractures, angulation refers to the direction of the apex of the angle at the fracture (apex dorsal or apex volar) and degree of the angle (ie, “30° apex volar angulation”)</td>'],
 ["Displacement", '<td colspan="2">The distance between fracture fragments and direction of movement of the fragment (ie, dorsally displaced thumb metacarpal base fracture with greater than 1 mm of displacement)</td>'],
 ["Articular involvement", '<td colspan="2">Described either in relation to an extra-articular fracture (ie, phalangeal shaft fracture with intra-articular extension) or in clarifying the location of a fracture in the head or base (ie, transverse, extra-articular metacarpal head fracture)</td>'],
 ["Comminution", '<td colspan="2">Describes the amount of fragmentation of the bone at the fracture site (ie, mild comminution vs severe comminution)</td>']])
_t("TG1", "g", TG1, "<b>Table 86.1.")
TG2 = _tbl("Table 86.2. Comparison of hand fracture fixation techniques.", ["Technique", "Advantages", "Disadvantages"], [
 ["K-wires", "Easily removed, low cost, limited soft tissue damage", "Need for additional immobilization, pin tract migration/infection, lack of compression at fracture site"],
 ["Compression screws", "Rigid fixation, limited periosteal stripping needed", "Technically demanding"],
 ["Interosseous wiring", "Low profile, provides fracture-site compression", "Technically demanding, potential wire breakage, requires soft tissue exposure"],
 ["Plate and screws", "Rigid fixation", "Technically demanding, requires soft tissue exposure, potentially bulky and/or symptomatic hardware"],
 ["External fixation", "Rapid and easy application, avoids fracture site, allows for soft tissue reconstruction", "May not achieve anatomic reduction, pin-site infection, requires removal, rarely definitive solution"]])
_t("TG2", "g", TG2, "<b>Table 86.2.")
TG3 = _tbl("Table 86.3. Acceptable angulation for metacarpal fractures.", ["Digit", "Angulation (degrees)"], [
 ["<td><b>Neck</b></td>", "<td></td>"], ["Index", "10"], ["Middle", "20"], ["Ring", "30-40"], ["Small", "50-60"],
 ["<td><b>Shaft</b></td>", "<td></td>"], ["Index", "10"], ["Middle", "20"], ["Ring", "30"], ["Small", "40"]])
_t("TG3", "g", TG3, "<b>Table 86.3.")
# ---- Janis 76 and 77 figures (cropped from the page; 76.5, 76.8 and 76.13 have a caption and no image in the PDF)
_k("J761", "j", "Figure 76.1. Bones of the hand and wrist.", "Janis_ch076_fig76.1.png", tags=[_TJ76])
_k("J762", "j", "Figure 76.2. Soft-tissue landmarks of the hand.", "Janis_ch076_fig76.2.png", tags=[_TJ76])
_k("J763", "j", "Figure 76.3. Salter-Harris classification system of pediatric fractures.", "Janis_ch076_fig76.3.png", tags=[_TJ76])
_k("J764", "j", "Figure 76.4. Safe position or intrinsic plus position of the hand.", "Janis_ch076_fig76.4.png", tags=[_TJ76])
_k("J766", "j", "Figure 76.6. A and B, Jahss maneuver.", "Janis_ch076_fig76.6.png", 300, tags=[_TJ76])
_k("J767", "j", "Figure 76.7. A, Crossed K-wires. B, Tension band wiring.", "Janis_ch076_fig76.7.png", 350, tags=[_TJ76])
_k("J769", "j", "Figure 76.9. External fixation.", "Janis_ch076_fig76.9.png", 350, tags=[_TJ76])
_k("J7610", "j", "Figure 76.10. A-C, Corticocancellous bone graft.", "Janis_ch076_fig76.10.png", 350, tags=[_TJ76])
_k("J7611", "j", "Figure 76.11. A and B, Percutaneous fixation of Bennett fracture. AP, adductor pollicis. APB, abductor pollicis brevis. APL, abductor pollicis longus. FPB, flexor pollicis brevis.", "Janis_ch076_fig76.11.png", 350, tags=[_TJ76])
_k("J7612", "j", "Figure 76.12. Extension block pinning.", "Janis_ch076_fig76.12.png", tags=[_TJ76])
_k("J7614", "j", "Figure 76.14. A-C, Dynamic external fixation.", "Janis_ch076_fig76.14.png", tags=[_TJ76])
_k("J7615", "j", "Figure 76.15. Hook-plate fixation.", "Janis_ch076_fig76.15.png", tags=[_TJ76])
_k("J771", "j", "Figure 77.1. The deep transverse metacarpal ligaments span in a transverse direction and link the ligament box complex of each metacarpophalangeal joint. They provide increased stability and lateral support to the volar plate.", "Janis_ch077_fig77.1.png", 500, tags=[_TJ77])
_k("J772", "j", "Figure 77.2. The ligament box complex provides joint stability to the proximal interphalangeal joint.", "Janis_ch077_fig77.2.png", 350, tags=[_TJ77])
_k("J773", "j", "Figure 77.3. Illustration of the hemi-hamate arthroplasty, showing placement of the bone graft within the PIP joint.", "Janis_ch077_fig77.3.png", 350, tags=[_TJ77])
JB761 = ("<b>Box 76.1. Indications for metacarpal and phalangeal fracture fixation.</b><br>" + _TB + "".join(f"<tr><td>{x}</td></tr>" for x in [
 "Irreducible fractures", "Malrotation (spiral and short oblique)", "Intraarticular fractures", "Subcapital fractures (phalangeal)", "Open fractures", "Segmental bone loss",
 "Polytrauma with hand fractures", "Multiple hand or wrist fractures", "Fractures with soft-tissue injury (e.g., vessel, tendon, nerve, skin)", "Reconstruction (e.g., osteotomy)"]) + "</table>")
_t("JB761", "j", JB761, "<b>Box 76.1.", [_TJ76])
# ---- Michigan 39 figures that show hand-fracture facts (the chapter's figure scope belongs to Grabb 88; these two are borrowed)
_k("M393", "m", "Figure 39-3. Classic deformities of metacarpal and proximal phalanx (P1) shaft fractures, due to forces of adjacent tendons. Metacarpals tend to have an apex dorsal deformity and P1 fractures tend to have an apex volar deformity.", "Michigan_ch039_fig39.3.png", tags=[_TM39])
_k("M394", "m", "Figure 39-4. A: Schematic of the Jahss maneuver for closed reduction of metacarpal neck fractures. B: Schematic of cast immobilization of a metacarpal neck fracture. The asterisk indicates the site of reduction. Note the position of the interphalangeal joints.", "Michigan_ch039_fig39.4.png", tags=[_TM39])

def _N(t, figs=(), x="", g="", j="", j7=False, m="", a="", tags=()):
    c = dict(t=t); tg = list(tags)
    for k, v in (("x", x), ("g", g), ("j", j), ("m", m), ("a", a)):
        if v: c[k] = v
    if j: c["xt"] = dict(j=_TJ77 if j7 else _TJ76)
    for key in figs:
        col, htm, ident, ft = K[key]
        c[col] = (c[col] + "<br>" if c.get(col) else "") + htm; tg += ft
    c["tags"] = list(dict.fromkeys(tg)); NEW.append(c); return c
G, J, J7, M = " [Grabb Ch. 86]", " [Janis Ch. 76]", " [Janis Ch. 77]", " [Michigan Ch. 39]"

# ---------------- NEW cards, pass 1 (core sources)
_N("Acceptable angulation for a metacarpal neck fracture is {{c1::20°}} in the middle finger and {{c1::30-40°}} in the ring finger.", ["TG3", "M393"],
   x="[GRABB: middle 20°, ring 30-40°; JANIS: index and middle over 10 to 15 degrees treated, ring over 30 to 40; MICHIGAN: under 15 degrees index and middle, 30 to 40 ring]",
   g="Ulnar-sided digits tolerate higher degrees of angulation because of compensation by the relatively more mobile carpometacarpal (CMC) joints of the small and ring fingers (Table 86.3)." + G,
   j="Indications for treatment, angulation deformity: index and middle fingers more than 10 to 15 degrees, ring finger more than 30 to 40 degrees, small finger more than 50 to 60 degrees." + J,
   m="Less than 15 degrees tolerated in the index and middle fingers. Up to 30 to 40 degrees tolerated in the ring finger and up to 45 to 60 degrees tolerated in the small finger." + M)
_N("Acceptable angulation for a metacarpal shaft fracture is {{c1::10°}} in the index finger and {{c1::20°}} in the middle finger.", ["TG3", "M393"],
   x="[GRABB: 10° index, 20° middle; JANIS: any angulation of the index or middle is treated; MICHIGAN: 10 to 20 degrees]",
   g="Traditionally, radiographic indications for operative intervention on metacarpal shaft fractures include greater than 10° to 20° of angulation in the index and long fingers, or greater than 30° to 40° of angulation in the ring and small fingers." + G,
   j="Indications for treatment, dorsal angulation: index or middle fingers, any angulation. Ring finger, more than 20 degrees. Small finger, more than 30 degrees." + J,
   m="Malalignment: malrotation is poorly tolerated as it is magnified distally, some sagittal angulation tolerated (30 degrees in RF and SF, 10 to 20 degrees in index finger and MF)." + M)
_N("Acceptable angulation for a metacarpal shaft fracture is {{c1::30°}} in the ring finger and {{c1::40°}} in the small finger.", ["TG3", "M393"],
   x="[GRABB: 30° ring, 40° small; JANIS: ring over 20, small over 30 degrees treated; MICHIGAN: 30 degrees ring and small, 40 to 45 degrees small]",
   g="Traditionally, radiographic indications for operative intervention on metacarpal shaft fractures include greater than 10° to 20° of angulation in the index and long fingers, or greater than 30° to 40° of angulation in the ring and small fingers." + G,
   j="Indications for treatment, dorsal angulation: ring finger, more than 20 degrees. Small finger, more than 30 degrees." + J,
   m="What is acceptable angulation of small finger metacarpal in the setting of shaft fracture? 40 to 45 degrees." + M)
_N("Relative metacarpal shortening causes an {{c1::extensor lag}}, decreased {{c1::flexion strength}}, and loss of the metacarpal head prominence.", ["M393", "TG3"],
   g="In biomechanical studies, relative shortening of the metacarpal has been shown to lead to (1) an extensor lag because of maximal extension of the proximal phalanx on the metacarpal head being out of plane with the metacarpal shaft, (2) decreased strength of flexion because of a relative shortening of the lever across which the intrinsic and extrinsic flexors travel, and (3) loss of the metacarpal head prominence." + G)
_N("Central digits displace less after a metacarpal neck fracture because of the stabilizing {{c1::intermetacarpal ligaments}}.", ["J771", "M393"],
   g="Central digits have less tendency to displace because of the stabilizing forces of the intermetacarpal ligaments, whereas border digits will have a greater tendency for displacement." + G)
_N("Dynamic external fixation of a PIP fracture-dislocation works only when the patient presents {{c1::early}}, while the fragments are still mobile.", ["G6", "J7614"],
   g="External fixation works by ligamentotaxis: joint distraction tightens the surrounding ligamentous and soft tissue structures to reduce the articular fragments. This is only possible when the patient presents early after injury and fracture fragments are still mobile." + G,
   a="At 6 weeks post injury, the fracture fragments would not be mobile, making dynamic external fixation unsuccessful." + I + "<br>PIPJ fx: early, dynamic external fixation. Late, arthrodesis or hemi-hamate (over 50%)." + H, tags=[BR])
_N("Hemi-hamate arthroplasty is used for unstable dorsal PIP fracture-dislocations involving over {{c1::50%}} of the articular surface.", ["J773", "G6"],
   j="Hemi-hamate arthroplasty: useful for unstable dorsal PIP dislocations that are heavily comminuted and involve more than 50% of articular surface. Can also be used as a salvage procedure after other reconstructive methods." + J7, j7=True,
   a="Since its description by Hastings in 1999, hemi-hamate arthroplasty has become a reconstruction of choice for unstable late dorsal fracture-dislocations, particularly those involving more than 50% of the articular surface." + I, tags=[BR])
_N("The hemi-hamate graft is harvested from the distal hamate between the {{c1::fourth and fifth}} CMC articulations.", ["J773"],
   j="Graft is harvested from distal hamate between fourth and fifth CMC articulations. The graft is rotated 180 degrees in two planes and fixated with lag screws." + J7, j7=True,
   a="The dorsal central portion of the hamate is harvested as an osteocartilaginous graft." + I, tags=[BR])
_N("Volar plate arthroplasty cannot stabilize a PIP joint when more than {{c1::50%}} of the volar base of the middle phalanx is missing.", ["J772", "G6"],
   x="most successful with under 40% articular surface involvement",
   j="Volar plate arthroplasty: useful when fracture dislocation is not amenable to other techniques. Most successful with less than 40% articular surface involvement." + J7, j7=True,
   a="Volar plate arthroplasty (VPA) avoids the need for a bone graft donor site but cannot stabilize a PIP joint if more than 50% of the volar base of the middle phalanx is missing." + I, tags=[BR])
_N("Articular incongruity over {{c1::1 mm}} or failure to hold reduction is an indication to operate on a CMC fracture dislocation.", ["G9"],
   g="Similar to other fractures of the hand, articular incongruity of greater than 1 mm and inability to maintain a reduction are indications for operative intervention." + G)
_N("A metacarpal head fracture involving over {{c1::25%}} of the articular surface is treated operatively.", ["J761"],
   x="also over 1 mm of articular step-off<br>nonoperative: under 20% of the articular surface, congruent, stable MCP",
   j="Operative: more than 25% of the articular surface. More than 1 mm of articular step-off. Irreducible fracture." + J,
   m="More than 25% of articular surface or more than 1 mm of step off warrant operative intervention." + M)
_N("Isolated metacarpal head fractures most commonly involve the {{c1::index}} finger because its CMC joint is immobile.", ["J761"],
   m="Metacarpal head fractures: rare and usually intra-articular. Most commonly the index finger due to the immobile carpometacarpal (CMC) joint." + M)
_N("A malrotated metacarpal is corrected by osteotomy at the metacarpal {{c1::base}}, allowing about 25 degrees of correction.", ["G1", "J771"],
   x="the transverse metacarpal ligament limits maximal rotation",
   j="Malrotation: Weckesser advocated osteotomy through base with 25 degrees of correction. Transverse metacarpal ligament limits maximal rotation." + J)
_N("Extra-articular thumb metacarpal fractures tolerate up to {{c1::30 degrees}} of deformity because of motion at the CMC joint.", ["J7611"],
   x="usually apex dorsal, distal fragment adducted and flexed<br>treated with a thumb spica cast",
   m="Extra-articular: usually at mid-shaft or epibasal. Usually apex dorsal, with distal fragment adducted and flexed due to pull of adductor, abductor pollicis brevis, and flexor pollicis brevis. Usually treated nonoperatively with thumb spica cast. Can tolerate up to 30 degrees of deformity due to motion at CMC joint." + M)
_N("Distal phalanx fractures most commonly involve the {{c1::thumb and middle finger}}.", ["J761", "J762"],
   j="Distal phalanx fractures are the most common fractures of the hand. Thumb and middle finger are most commonly injured." + J,
   m="Distal phalanx fractures: most common hand fracture. Thumb and middle finger (MF) most common." + M)
_N("Decompression or nail removal converts a closed tuft fracture into an {{c1::open}} fracture that needs perioperative antibiotics.", ["J762"],
   j="If a closed fracture undergoes decompression or nail removal, it has been converted into an open fracture, and perioperative antibiotics are indicated." + J)
_N("A tuft fracture is splinted for under {{c1::3 weeks}}, leaving the PIP joint free.", ["J762"],
   x="[MICHIGAN: under 3 weeks; JANIS: 14 to 21 days]",
   j="Immobilize in a finger splint with PIP joint free for 14 to 21 days." + J,
   m="Immobilization rarely indicated for more than 3 weeks and should exclude proximal interphalangeal joint (PIPJ)." + M)
_N("A subungual hematoma involving at least {{c1::50%}} of the nail bed is treated with nail plate removal and laceration repair.", ["J762"],
   m="Subungual hematomas should be drained for symptomatic relief (when hematoma involves 50% or more of nail bed, then should perform nail plate removal and laceration repair)." + M)
_N("In a Seymour fracture, the avulsed nail plate lies {{c1::superficial::superficial/deep}} to the eponychial fold.", ["G2", "J763"],
   j="The nail plate will usually be avulsed and lie superficial to the nail fold in these fractures. Treatment: antibiotics, early irrigation and debridement, fracture reduction, repair of the lacerated nail matrix, replacement of the nail plate beneath the nail fold to act as a stent to reduction." + J,
   a="The nail may be disrupted (with the distal nail bed) and lay superficial to the eponychial fold, while the transected nail bed proximally (germinal matrix) becomes entrapped within the fracture, making closed reduction prone to failure." + I, tags=[BR])
_N("A bony mallet finger is splinted in extension for {{c1::6 to 8 weeks}}.", ["G4", "J7612"],
   x="[MICHIGAN: 6 to 8 weeks; JANIS: 8 weeks]",
   j="Mallet finger treatment: extension splinting for 8 weeks. May require pinning in noncompliant patient." + J,
   m="Dorsal articular fractures of distal phalanx (mallet fractures): splinting in extension for 6 to 8 weeks." + M)
_N("After a Jahss reduction of a metacarpal neck fracture, the splint holds the MCP at {{c1::90 degrees}} with the PIP in {{c2::extension}}.", ["M394", "J766"],
   x="keeping the PIP flexed risks long-term stiffness",
   j="Stable reduction is held by molded splint with wrist extended 20 to 30 degrees, MCP joint flexed 90 degrees, and PIP joint in extension for 12 to 14 days. (Do not keep PIP joints flexed, because this may lead to long-term stiffness)" + J)
_N("The most common Salter-Harris fracture type is type {{c1::II}}.", ["G2", "J763"],
   a="Type II: A (Above). The fracture occurs above the physis, through the metaphysis. This is the most common type, occurring in 75% of patients." + I, tags=[BR])
_N("A complex dorsal MCP dislocation holds the joint in only {{c1::slight::slight/marked}} hyperextension, and flexion is impossible.", ["J771"],
   x="radiograph: widened joint space from volar plate interposition<br>simple dislocation: marked hyperextension",
   j="Complex: presents with MCP joint in slight extension, flexion is impossible. Radiographs show widening of the joint space, consistent with volar plate impingement. Closed reduction is not possible with complex subluxations." + J7, j7=True,
   m="Simple (reducible): notable deformity with marked MP joint hyperextension. Complex (irreducible): deformity not as obvious, MP joint only slightly hyperextended." + M)
_N("Traction on a simple dorsal MCP dislocation can pull the {{c1::volar plate}} into the joint and make it complex.", ["J771"],
   j="Traction or hyperextension of a simple subluxation can pull volar plate into joint, converting a simple subluxation into a complex one." + J7, j7=True,
   m="Longitudinal traction alone may make a reducible dislocation irreducible!" + M)
_N("A simple dorsal finger MCP dislocation is reduced with the wrist {{c1::flexed::flexed/extended}} and volar pressure on the proximal phalanx.", ["J771"],
   x="wrist flexion relaxes the flexor tendons<br>[JANIS: wrist flexion, volar pressure on the proximal phalanx; MICHIGAN: gentle hyperextension, then translation with dorsal pressure]",
   j="Simple: volar plate sits over metacarpal head. Closed reduction performed by flexing wrist to relax flexor tendons. Volar pressure on proximal phalanx slides proximal phalanx over metacarpal head into position." + J7, j7=True,
   a="Dorsal MCP reduction digit: flexion of wrist with volar directed pressure." + H, tags=[BR])
_N("The dorsal approach to a complex MCP dislocation divides the {{c1::volar plate}} longitudinally to let the metacarpal head pass.", ["J771"],
   m="Dorsal approach: easier, just need to divide the volar plate longitudinally to let metacarpal head pass through it." + M,
   j="Volar plate must be divided surgically to allow reduction." + J7, j7=True)
_N("In the volar approach to a complex MCP dislocation, the {{c1::digital nerve}} is pushed volarly to lie just under the skin.", ["J771"],
   m="Volar approach: beware of the digital nerve which will be pushed volarly and immediately under the skin at incision site. Permits visualization of all involved structures." + M)
_N("MCP collateral ligaments are {{c1::taut::taut/lax}} in flexion and lax in extension, the cam effect.", ["J771", "J764"],
   x="MCP has more lateral stability in flexion<br>abduction and adduction possible only in extension",
   j="Cam effect allows for translation of rotary motion into linear motion. Flexion at MCP joint tightens collateral ligaments compared to extension. MCP joint has increased lateral stability in flexion compared to extension." + J7, j7=True,
   m="Cam effect: collateral ligaments taut in flexion and lax in extension." + M)
_N("Isolated collateral ligament ruptures at the finger MCP joint more often involve the {{c1::radial}} collateral ligament.", ["J771"],
   x="forced ulnar deviation of a flexed MCP<br>grades 1 and 2 splinted, grade 3 repaired",
   j="Isolated ulnar collateral ligament (UCL) rupture is extremely rare. Isolated radial collateral ligament (RCL) rupture is more common, caused by forced ulnar deviation in a flexed MCP joint." + J7, j7=True)
_N("Dislocation of the PIP joint requires disruption of at least {{c1::two}} planes of the ligament-box complex.", ["J772"],
   j="Joint stability provided by a ligament box complex (Fig. 77.2) of the volar plate and collateral ligaments. Two planes of this complex must be disrupted for dislocation to occur." + J7, j7=True)
_N("Dorsal PIP dislocations are type I {{c1::hyperextension}}, type II {{c1::complete dorsal dislocation}}, and type III {{c1::fracture-dislocation}}.", ["J772", "G6"],
   x="type III stable under 40% of the articular surface",
   j="Type 1: Hyperextension, still has partial articulation of joint intact. Type 2: Dorsal dislocation (Bayonet position), complete dorsal dislocation without joint articulation. Type 3: Fracture dislocation, middle phalanx avulsion fracture with volar plate." + J7, j7=True,
   m="Type I: partial or complete avulsion of volar plate locking middle phalanx in hyperextension. Type II: dorsal dislocation completely from middle phalanx with avulsion of volar plate and significant tear of collateral ligaments. Type III: fracture-dislocation with avulsion fracture of volar middle phalanx with volar plate." + M)
_N("Longitudinal traction on a dorsal PIP dislocation can trap the {{c1::volar plate}} and make it irreducible.", ["J772"],
   j="Treatment of Type 2: extension stress and proximal pressure to push middle phalanx over joint under local anesthesia. Longitudinal traction can trap volar plate and make dislocation irreducible." + J7, j7=True)
_N("In chronic PIP hyperextension, active DIP extension with the PIP held extended means the {{c1::volar plate}} is the injured structure.", ["J772"],
   x="DIP cannot extend: extensor mechanism injury",
   j="Differentiate volar plate injury from extensor mechanism imbalance by testing distal interphalangeal (DIP) extension with PIP held in extension. If DIP is able to extend, injury is to volar plate. If DIP cannot extend, injury is to extensor mechanism." + J7, j7=True)
_N("Over {{c1::20 degrees}} of deformity on PIP stress testing indicates complete collateral ligament rupture.", ["J772"],
   j="Lateral dislocations result from rupture of one collateral ligament and partial avulsion of volar plate. More than 20 degrees of deformity on stress testing indicated complete collateral ligament rupture and injury to a secondary stabilizer." + J7, j7=True)
_N("Irreducible lateral PIP dislocations are frequently caused by {{c1::lateral band}} interposition.", ["J772"],
   j="Irreducible dislocations require operative intervention. Frequently caused by lateral band interposition." + J7, j7=True)

# ---------------- additive updates to existing notes (source sentences, discrepancy lines, Board.Recall)
def _u(guid, col=None, txt=None, tags_add=(), tags_rm=()):
    d = UPD.setdefault(guid, {})
    if col:
        a = d.setdefault("add", {}); a[col] = (a[col] + "<br>" if a.get(col) else "") + txt
    if tags_add: d["tags_add"] = list(dict.fromkeys(d.get("tags_add", []) + list(tags_add)))
    if tags_rm: d["tags_rm"] = list(dict.fromkeys(d.get("tags_rm", []) + list(tags_rm)))
_u("Yy/JSM0UlT", "j", "Middle phalanx base fracture: dorsal or volar fractures involving less than 40% of the joint surface on lateral view are usually stable." + J, [_TJ76])
_u("Yy/JSM0UlT", "m", "Stable PIPJ with less than 30% articular surface involved: dorsal extension block splinting." + M)
_u("Yy/JSM0UlT", "x", "[GRABB: under 30%; JANIS: under 40%; MICHIGAN: under 30%]")
_u("5uC8C1IhUe", "a", "The Seymour fracture in children displaces through the epiphysis with the nail matrix interposed between the fragments. It is always an open fracture." + I, [BR])
_u("MrW0NnjFhk", "a", "Inadequate reduction and/or delayed treatment are critical influences of infection rates." + I, [BR])
_u("YgpGfLUAO/", "a", "Dynamic distraction external fixation has been indicated for use in pilon fractures and unstable PIP joint fracture dislocations." + I, [BR])
_u("7ZDP2KD/RL", "a", "In the patient described, a large fragment of the distal phalanx base remained attached to the FDP tendon. The tendon and fragment are held in this position by the A4 pulley." + I)
_u("7ZDP2KD/RL", "m", "Leddy and Packer III: large bony fragment retained at A4 pulley, ORIF of bony fragment." + M)
_u("ddacZqSoHS", "a", "In this instance, the rupture involves a large bone fragment to which the FDP tendon remains attached (Type III). The large size of the bone fragment lends itself to repair via open reduction and internal fixation of the fracture." + I, [BR])
_u("JkgQK3Rm0f", "a", "In summary, the maximum percentage of middle phalanx joint avulsion that is acceptable for closed reduction is approximately 30% to 40% and no more than 30 degrees of flexion can be accepted to maintain reduction." + I)
_u("84nEuC+iMt", "m", "Complex (irreducible): cannot be reduced, due to interposition of the volar plate or trapping of metacarpal head between lumbrical (radially) and flexor tendon (ulnarly), the button-hole effect." + M)
_u("84nEuC+iMt", "a", "Flexor tendons, lumbricals, volar plate often block reduction of irreducible MCPJ dislocations." + H)
_u("ik3fWCimLA", "j", "Stener lesion: adductor aponeurosis becomes interposed between distal UCL and base of proximal phalanx. Interposition cannot occur with only partial UCL injuries." + J7, [_TJ77])
_u("ik3fWCimLA", "m", "Stener lesion: occurs with complete UCL rupture. Adductor aponeurosis becomes interposed between ligament and distal insertion site. Requires operative intervention." + M)
_u("gE7ornjteE", "m", "Bennett's fracture: reduction performed by longitudinal traction, pressure at thumb metacarpal base, and pronation." + M)
_u("wFz242t9We", "m", "Single volar-ulnar fracture fragment remains due to anterior oblique ligament, abductor pollicis longus pulls on metacarpal base radially, proximally, and dorsally." + M)
_u("Xu6reeNReD", "m", "Single volar-ulnar fracture fragment remains due to anterior oblique ligament." + M)
_u("0MrfPN6VU0", "m", "Small finger fracture dislocation of the CMC: relatively unstable with usual dorsal and proximal subluxation of the metacarpal due to the deforming force of the ECU insertion. Eponym is Baby Bennett or reverse Bennett's fracture. Usually requires closed reduction and K-wire fixation." + M)
_u("cOqkjtDnNw", "m", "Significant shortening: opinions vary, but more than 3 mm of shortening believed to result in intrinsic dysfunction." + M)
_u("Oy/evR26yg", "m", "Mallet fractures, ORIF: for fractures with volar subluxation and for larger fragments that involve more than 30% of articular surface." + M)
_u("gSKFk9AzJ9", "m", "Eponym for Salter-Harris I fracture of distal phalanx: Seymour fracture. Injury may manifest as an open mallet deformity: apex dorsal angulation due to the extensor terminal tendon attached to epiphysis and flexor digitorum profundus (FDP) attached to the distal segment." + M)
_u("NjL+RkMywN", "m", "Jahss maneuver: used to reduce metacarpal neck fractures, by passively flexing the MP and IP joints to 90 degrees and pushing metacarpal head dorsally to counteract the apex dorsal displacement." + M)
_u("Lc/2uwjDAk", "m", "Distal phalanx fractures: most common hand fracture." + M)
_u("9TgwvoEKvx", "m", "More than 25% of articular surface or more than 1 mm of step off warrant operative intervention." + M)
_u("PpkomhpUH9", "j", "Thumb MCP dislocations: dorsal dislocations are much more common than volar dislocations. Most dislocations can be easily treated with closed reduction. Avoid traction during closed reduction, this may convert dislocation to an irreversible one." + J7, [_TJ77])

# ---------------- corrections to tables already on notes (resource fields; logged in NOTES)
_c = _sq.connect(f"file:{upd.BASE}?mode=ro&immutable=1", uri=True)
import json as _json, os as _os
_ST = _json.load(open(f"{upd.CP}/work/state_ch086.json")) if _os.path.exists(f"{upd.CP}/work/state_ch086.json") else {}
def _fld(guid, ix):   # the build diffs against the pre-chapter state, so read the field from there when the note is in it
    if guid in _ST: return _ST[guid][0].split("\x1f")[ix]
    r = _c.execute("select flds from notes where guid=?", (guid,)).fetchone(); return r[0].split("\x1f")[ix]
_OLD862 = _re.search(r"<b>Table 86\.2\..*?</table>", _fld("TY01Jo8+Zp", 5)).group(0)
_OLD863 = _re.search(r"<b>Table 86\.3\..*?</table>", _fld("Vmn10hS8dW", 5)).group(0)
_P862 = _re.search(r"Table 86\.2\. K-wires:.*?\[Grabb Ch\. 86\]", _fld("+dpcFgdcnL", 5)).group(0)
_P863 = _re.search(r"Table 86\.3\. Acceptable neck angulation:.*?\[Grabb Ch\. 86\]", _fld("nQdqXm+ttB", 5)).group(0)
_OLD861 = _fld("txrN/zXND3", 5)
_c.close()
UPD.setdefault("TY01Jo8+Zp", {}).setdefault("sub", {})["g"] = (_OLD862, TG2)
UPD.setdefault("Vmn10hS8dW", {}).setdefault("sub", {})["g"] = (_OLD863, TG3)
UPD.setdefault("+dpcFgdcnL", {}).setdefault("sub", {})["g"] = (_P862, TG2)
UPD.setdefault("nQdqXm+ttB", {}).setdefault("sub", {})["g"] = (_P863, TG3)
UPD.setdefault("txrN/zXND3", {}).setdefault("sub", {})["g"] = (_OLD861, _OLD861.replace(" [Grabb Ch. 86]", "") + '<br><img src="GrabbSmith9_ch86_fig86.1.png" style="width: 450px;"><br>[Grabb Ch. 86]')
NOTES += [
 "Table 86.2 on TY01Jo8+Zp had been shortened in places (pin migration for 'pin tract migration', 'lack of compression' for 'lack of compression at fracture site', 'rarely definitive' for 'rarely definitive solution', and others); it was re-typed from the page and replaced. On +dpcFgdcnL the same table had been paraphrased into a sentence; the sentence was replaced by the recreated table.",
 "Table 86.3 on Vmn10hS8dW had been reorganized into Digit / Neck / Shaft columns; the book prints a Digit / Angulation (degrees) table with Neck and Shaft section rows. Re-typed in the book's layout. On nQdqXm+ttB the table had been paraphrased into a sentence; replaced by the recreated table.",
 "txrN/zXND3 carried the Figure 86.1 caption without the image (the October 5 build skipped it because the caption text was already there); the image was inserted under the caption.",
]

# ---------------- figure and table assignment for every chapter note, most relevant first (pass 1: core books)
_PR = ["G3", "J764"]; _RD = ["TG1", "J761"]; _SH = ["G2", "J763"]; _FX = ["TG2", "G3"]; _DP = ["G4", "J7612"]
_PS = ["G5", "M393"]; _PIP = ["G6", "J7614", "J772"]; _MCN = ["TG3", "M393"]; _BEN = ["G7", "G8", "J7611"]; _CMC = ["G9"]
ASSIGN = {
 # goals and principles of management
 "cAgQm0QBP2": _PR, "z4MXXI|M6]": ["G3"], "D}(lJp7pz;": _PR, "dB%?pP~-qn": ["J764", "G3"], "Ri4y?XhBX=": ["G3"],
 "zN5hRKB9X4": ["J764", "G3"], "CSkTswAqz6": ["G3", "TG2"], "Nefscd6Mjz": ["G3"], "5hg2ccptw2": ["G3"], "KZAFfi0scn": ["G3"],
 "edhL7PbrQ4": ["G3"], "1fnKqMIxOq": ["G3", "TG2"], "zXXQZex3K4": ["JB761", "G1"],
 # epidemiology, examination, radiographic description
 "Vd4qUMBdar": ["J761"], "14A4MLI1cq": ["J761"], "jfKElKQzTg": _RD, "bsG6kId`e[": _RD, "skUcHPxZ}6": _RD,
 "m>Gu!-e&6=": ["TG1", "M393"], "q(gbf-P#R}": ["TG1"], "M{lRHKw;Vk": ["TG1"], "wvlUXJ2FDc": ["TG1", "M393"],
 "X4TYV5vnhA": _RD, "esD3715B7S": ["J761"], "Jr0OMTPv7f": ["G1"], "txrN/zXND3": [], "1SkPsCz4Xj": ["G1"], "jXh2154sCO": ["J762"],
 # Salter-Harris
 "bT,`74V`EU": _SH, "vFIa{j5Vn-": _SH, "B*Hm6{G(a&": _SH, "hY8`{c]kx@": _SH, "l_aXln<Me0": _SH, "rxK:*/.tZH": _SH,
 "jR(^;Zl+a6": _SH, "G``O}|~0?<": _SH, "t58G6yFyBe": _SH,
 # fracture terminology and healing
 "IQj/tB9X9j": ["TG1"], "Dd2rCUdfoI": [], "+ShQyJg/u3": [], "Ue1FCi9lu+": [], "8PhD9DjXsY": [],
 "WKpgkqYaEk": [], "YDfCCrtc/m": [], "DUSoVoS1ZQ": [], "06Q0iTQyMs": [], "M98uFAnEV5": [], "dN2r0jBiEG": ["J7610"],
 # fixation methods
 "r3XnMhoG1o": ["TG2", "J767"], "Ybok3qgrf9": ["TG2", "J767"], "K0nEHD+0T+": _FX, "Tdnh/Uxc2X": _FX, "TY01Jo8+Zp": ["J769", "TG2"],
 "+dpcFgdcnL": ["J767"], "A7aSzWvTPd": ["TG2"], "l8pvvO6Gnz": ["TG2"], "iQ6ybxPJdJ": ["TG2"], "9G8UV8t8Un": ["J764"], "lR3ZLpvbtE": ["J764"],
 # distal phalanx
 "48G//5fNrh": _DP, "YucpG2vnZz": _DP, "Oy/evR26yg": _DP, "kaX/D+1tQI": _DP, "jUuo9YEN0H": ["J7612"], "OHPtzrB3gs": _DP,
 "gSKFk9AzJ9": _SH, "5uC8C1IhUe": _SH, "MrW0NnjFhk": _SH, "ddacZqSoHS": [], "7ZDP2KD/RL": [], "lrwRxhFkbo": [],
 "Lc/2uwjDAk": ["J761"], "kixWjBCddP": [], "cBauPLnsSS": [], "FmxwlyDDDt": [], "yrYGH71R6i": [],
 # proximal and middle phalanx shaft
 "PUJfmZUMhI": ["M393"], "N0LmVKNi0o": _PS, "c7cEmJRAPb": _PS, "5dZgzeSXRD": _PS, "9TVQ8xsScp": ["G1"],
 "YB85H4VfeZ": ["G5"], "MH+uEfRLxu": ["G5"], "35fXIJB7xJ": ["G3"], "ALUq4CLRlg": ["G1", "G5"],
 # condylar fractures
 "uujDGThYS2": [], "LG9R/WQ+Uk": [], "q0tXGOuOR/": [],
 # PIP fracture-dislocations
 "xqEDlpRsxV": _PIP, "r/6uCHeUHG": _PIP, "BS+o18NW/e": _PIP, "Yy/JSM0UlT": ["J772", "G6", "J7615"], "Q2GECViZU3": ["G6", "J772", "J7615"],
 "iqKUgEvl40": _PIP, "YgpGfLUAO/": ["G6", "J7614"], "pABsxHZCJ7": ["G6", "J7614"], "ZKvMbsFaQm": ["J773", "G6"], "JkgQK3Rm0f": _PIP,
 # metacarpal head
 "y62gpahHC9": ["J761"], "9TgwvoEKvx": [], "CDiiLtDi1h": [], "wyrGC6mgmb": [], "MIvTtRbhql": [],
 # metacarpal neck
 "neFLLz9esS": ["M393", "J766"], "USVdPRIFty": _MCN, "Vmn10hS8dW": ["M393"], "nQdqXm+ttB": ["M393"], "ElAiPgtx1T": ["G1", "TG3"],
 "GvlaT4ZHLH": ["TG2"], "ie5h5OcfJP": ["TG3"], "jWkNGC8dmk": ["M394", "J766"], "kFQN7C3oIj": [], "NjL+RkMywN": ["J766", "M394"],
 # metacarpal shaft
 "q8K5tu2rD5": ["M393", "TG3"], "ku/pHZl/w+": ["G1"], "VjLNktuP07": [], "HFK1FsM++O": ["TG3"], "FCFGjWa5uE": ["TG3"], "cOqkjtDnNw": ["TG3"],
 # thumb metacarpal base and reverse Bennett
 "aYgqFkZn0E": ["G7", "J7611"], "3BaBi+ID9r": _BEN, "wFz242t9We": ["G7", "J7611"], "Xu6reeNReD": ["G7", "J7611"], "gE7ornjteE": ["G8", "J7611"],
 "m2gSD6uE8p": ["G8", "J7611"], "ItpvDGwqHV": _BEN, "0MrfPN6VU0": [],
 # CMC fracture-dislocations
 "W3itGB0CSy": _CMC, "NmoClkmiEj": _CMC, "GBhXbonUlB": _CMC, "IUh0BxmdkK": _CMC,
 # open fractures, bone loss, nonunion
 "B6rdJc8qwq": [], "lb3bXEKmr5": [], "iI/6RIZeWn": [], "FM9ObO+Q67": ["J7610"], "SLJs8f28OK": ["J7610"],
 # in-service pearls on dislocations and other topics
 "Njc9P0859F": [], "OkTFhn9ZoF": ["J772"], "84nEuC+iMt": ["J771"], "PpkomhpUH9": [], "ik3fWCimLA": [], "0SjQ/XK4Qz": [], "cLcgznsAVJ": [],
 "H2dPKZE7jn": [], "eM5TMaCnwr": ["J766", "M394"],
}
# (figrun.apply is called once, at the end of the plan, after pass 2)
FIGSCOPE = ["grabb 86", "janis 76", "janis 77"]
TBLSCOPE = list(FIGSCOPE)
FIGSKIP = {
 "janis3:76:76.5": "caption only (boxer's fracture): the PDF holds no image for this figure",
 "janis3:76:76.8": "caption only (intramedullary fixation): the PDF holds no image for this figure",
 "janis3:76:76.13": "caption only (thumb proximal phalanx base fracture): the PDF holds no image for this figure",
}
TBLSKIP = {}
DUP_OK += ["Acceptable angulation for a metacarpal neck fracture is 20° in the middle finger and 30-40° in the ring finger.",
           "Acceptable angulation for a metacarpal shaft fracture is 10° in the index finger and 20° in the middle finger.",
           "Acceptable angulation for a metacarpal shaft fracture is 30° in the ring finger and 40° in the small finger."]
NOTES += ["DUP_OK: the three new angulation cards share the wording of Vmn10hS8dW and nQdqXm+ttB (small and index neck) but test the other digits and the shaft values of Table 86.3."]
NOTES += [
 "Update run 2026-10-14, pass 1 (Grabb, Janis 76 and 77, Michigan 39, in-service, Hoppe). New cards: metacarpal neck and shaft angulation by digit, shortening effects, CMC and metacarpal head indications, tuft and Seymour management, mallet splinting, Jahss splint position, MCP simple and complex dislocation, cam effect, PIP ligament box and dorsal dislocation types, hemi-hamate and volar plate arthroplasty limits.",
 "Janis 77 (phalangeal dislocations) and Green's 8 (dislocations and ligament injuries of the digits) match Grabb 93 (Ligamentous Injuries in the Hand) best, but Grabb 93 has no cards; the chapter scope map assigns them to 86, and the dislocation and ligament cards are filed here with the Janis 77 tag.",
 "Michigan 39 belongs to the Grabb 88 scope in figures/chapter_scopes.json; its hand-fracture text was read for this chapter, and Figures 39-3 and 39-4 were borrowed for the metacarpal deformity and Jahss cards.",
 "Not carded: Hoppe's 'irreducible dorsal PIPJ dislocation often caused by condyle entrapped in central slip and lateral band' and 'irreducible volar PIPJ dislocation often caused by condyle entrapped between flexors'. Janis 77 gives volar plate entrapment for irreducible dorsal dislocations and central slip or lateral band interposition for volar and lateral ones; Michigan describes the middle phalanx displaced between central slip and lateral band in rotatory injury. The one-line Hoppe notes conflict with both books.",
 "In-service items left for other chapters: hook of hamate fracture and the order of carpal fractures after a fall (Grabb 87), supracondylar fracture splinting (pediatric elbow, no Grabb chapter in the deck).",
]

# =====================================================================================================================
# Pass 2 (2026-10-14): Neligan V6 ch5 and ch7, Review of PRS ch17, Operative Techniques P6-05 to P6-12, Green's ch7 and ch8,
# Netter plates of the hand. Figures cropped from the page and checked on contact sheets; captions are the books' captions,
# cut (chapters/plans/ch086_captions.json, built from the PDF caption blocks).
import json as _json2
SOURCES += ["Neligan V6 ch5 Principles of internal fixation and ch7 Hand fractures and joint injuries (read in full)",
            "Review of PRS ch17 Hand Fractures and Dislocations (read in full, tables and symbols checked on the page images)",
            "Operative Techniques P6-05 to P6-12 and Green's ch7 and ch8: figures, captions and tables (body text not read in full)",
            "Netter plates 446, 448, 454, 455"]
_CAP = {k: v.replace("yearold", "year-old") for k, v in _json2.load(open(f"{upd.PLANS}/ch086_captions.json")).items()}
_TG7, _TG8, _TR17 = upd.tag("greens", 7), upd.tag("greens", 8), upd.tag("review", 17)
_OT = {c: f"!!PSU::Resources::Operative.Technique::Volume.III::Part.06::({int(c[-2:]):03d})_" + t for c, t in [
    ("P6-05", "Distal_Phalanx_Fractures"), ("P6-06", "Proximal_Phalanx_Fractures"), ("P6-07", "Metacarpal_Shaft_Fractures"),
    ("P6-08", "Carpometacarpal_Joint_Dislocation"), ("P6-09", "Thumb_Ulnar_Collateral_Ligament_Injuries"),
    ("P6-10", "Bennett_and_Rolando_Fractures"), ("P6-11", "Volar_Plate_Arthroplasty_PIP"), ("P6-12", "Hemi-Hamate_Arthroplasty")]}
def _kc(key, fid, file, w=450, tags=()):
    K[key] = ("a", _fig(_CAP[fid], file, w), file, list(tags))
for _f in ["5.1", "5.2", "5.4", "5.5", "5.6", "5.7", "5.8", "5.9", "5.10", "5.11", "5.12", "5.13", "5.14", "5.15", "5.16", "5.17", "5.18", "5.19"]:
    _kc("N" + _f.replace(".", "_"), "neligan5_6:V6-5:" + _f, f"Neligan_V6_chV6-5_fig{_f}.png")
for _i in range(1, 23):
    _kc(f"N7_{_i}", f"neligan5_6:V6-7:7.{_i}", f"Neligan_V6_chV6-7_fig7.{_i}.png")
for _i in range(1, 18):
    _kc(f"R17_{_i}", f"review_prs:17:17.{_i}", f"ReviewPRS_ch017_fig17.{_i}.png", tags=[_TR17])
for _c, _ids in [("P6-05", ["1", "T1", "T2", "T3"]), ("P6-06", ["1", "T1", "T2", "T3", "T4"]), ("P6-07", ["T1", "T2", "T3", "T4", "T5"]),
                 ("P6-08", ["1", "2", "T1", "T2"]), ("P6-09", ["1", "2", "T1", "T2", "T3", "T4", "T5", "T6"]),
                 ("P6-10", ["1", "2", "3", "4", "T1", "T2", "T3"]), ("P6-11", ["1", "2", "3", "4", "5", "T1", "T2", "T3"]),
                 ("P6-12", ["1", "2", "3", "4", "T1", "T2", "T3", "T4"])]:
    for _f in _ids:
        _kc(f"O{_c[-2:]}_{_f}", f"optech3:{_c}:{_f}", f"OpTech_ch{_c}_fig{_f}.png", tags=[_OT[_c]])
for _i in [x for x in range(1, 65) if x != 25]:
    _kc(f"G7_{_i}", f"greens8:7:7.{_i}", f"Greens_ch007_fig7.{_i}.png", tags=[_TG7])
for _i in [x for x in range(1, 44) if x != 10]:
    _kc(f"G8_{_i}", f"greens8:8:8.{_i}", f"Greens_ch008_fig8.{_i}.png", tags=[_TG8])
_k("NP446", "n", "Netter Plate 446. Bones of wrist and hand.", "Netter_plate446.png", 500)
_k("NP448", "n", "Netter Plate 448. Metacarpophalangeal and interphalangeal ligaments.", "Netter_plate448.png", 500)
_k("NP454", "n", "Netter Plate 454. Flexor and extensor tendons in fingers.", "Netter_plate454.png", 500)
_k("NP455", "n", "Netter Plate 455. Intrinsic muscles of hand.", "Netter_plate455.png", 500)
_GEN = "!!PSU::Generated.Figure::Hand"
_k("GEN_SC", "a", "Diagram (generated from Review of PRS Ch. 17). Absent pulses after supracondylar fracture reduction.", "Gen_ch086_supracondylar_pulseless_hand.png", tags=[_GEN])
_k("GEN_PIP", "a", "Diagram (generated from Hoppe in-service review). PIP joint arthrodesis angles.", "Gen_ch086_pip_arthrodesis_angles.png", 400, tags=[_GEN])
_k("GEN_MCP", "a", "Diagram (generated from Review of PRS Ch. 17). MCP joint arthrodesis angles.", "Gen_ch086_mcp_arthrodesis_angles.png", 400, tags=[_GEN])

# ---- tables of the wider scope, typed from the page images (Review of PRS p186-188, p193; Neligan V6 p174, p223) and checked cell by cell
_t("TR171", "a", _tbl("Review of PRS Table 17.1. Indications for fixation of metacarpal and phalangeal fractures.", [], [[x] for x in [
 "Irreducible fractures", "Malrotation (spiral and short oblique)", "Intra-articular fractures", "Subcapital fractures (phalangeal)", "Open fractures",
 "Segmental bone loss", "Polytrauma with hand fractures", "Multiple hand or wrist fractures", "Fractures with soft-tissue injury (vessel, tendon, nerve, skin)",
 "Reconstruction (i.e., osteotomy)"]]), "Review of PRS Table 17.1.", [_TR17])
_B = "<br>".join
_t("TR172", "a", _tbl("Review of PRS Table 17.2. Fracture stabilization techniques.", ["Technique", "Indications", "Advantages", "Disadvantages"], [
 ["Kirschner pins", _B(["Transverse", "Oblique", "Spiral", "Longitudinal"]), _B(["Available and versatile", "Easy to insert", "Minimal dissection", "Percutaneous insertion"]),
  _B(["Lacks rigidity", "May loosen", "May distract fracture", "Pin tract infection", "Requires external support", "Splint and therapy awkward"])],
 ["Intraosseous wires", _B(["Transverse fractures (phalanges)", "Avulsion fractures", "Supplemental fixation (butterfly fragment)", "Arthrodesis"]),
  _B(["Available", "Low profile", "Relatively simple"]), "May cut out (especially osteopenic bone)"],
 ["Composite wiring", _B(["Transverse", "Oblique", "Spiral"]), _B(["More rigid than Kirschner pins", "Low profile", "Simple and available"]),
  _B(["Pin or wire migration", "Secondary removal (sometimes)", "Exposure may be significant"])],
 ["Intramedullary device", _B(["Transverse", "Short oblique"]), _B(["No special equipment", "Easy to insert", "No pin protrusion", "Minimal dissection"]),
  _B(["Rotational instability", "Rod migration"])],
 ["Interfragmentary fixation", _B(["Long oblique", "Spiral"]), _B(["Low profile", "Rigid"]), _B(["Special equipment", "Little margin for error"])],
 ["Plates and screws", _B(["Multiple fractures with soft-tissue injury or bone loss", "Markedly displaced shaft fracture (especially border metacarpals)",
  "Intra-articular and periarticular fractures", "Reconstruction for nonunion or malunion"]), _B(["Rigid (stable) fixation", "Restore or maintain length"]),
  _B(["Exacting technique", "Special equipment", "Extensive exposure", "May require removal", "Refracture after plate removal", "Bulky"])],
 ["External fixation", _B(["Restore length for comminution or bone loss", "Soft-tissue injury or loss", "Infection", "Nonunion"]),
  _B(["Preserves length", "Allows access to bone and soft tissue", "Percutaneous insertion", "Direct manipulation of fracture avoided"]),
  _B(["Pin tract infections", "Osteomyelitis", "Overdistraction: Nonunion", "Neurovascular injury", "Fractures through pin holes", "Loosening"])]],
 "(Reprinted from Wolfe SW, Hotchkiss RN, Pederson WC, et al., eds. Green's Operative Hand Surgery. 6th ed. Elsevier, 2011:239-290.)"), "Review of PRS Table 17.2.", [_TR17])
_t("TR173", "a", _tbl("Review of PRS Table 17.3. Leddy-Packer classification of flexor digitorum profundus avulsion injury (jersey finger).", ["Leddy-Packer Type", "Description", "Treatment"], [
 ["Type I", "FDP tendon retracted to palm. Leads to disruption of the vascular supply", "Prompt surgical treatment within 10-14 days to avoid need for tendon graft"],
 ["Type II", "FDP retracts to level of PIP joint (caught on A3 pulley)", "Can repair within 3 months without need for tendon graft; however, over time can convert to type I injury"],
 ["Type III", "Large avulsion fracture limits retraction to the level of the DIP joint (caught on A4 pulley)", "Can often be repaired at any time without need for tendon graft, even if after 3 months"],
 ["Type IV", "Osseous fragment and simultaneous avulsion of the tendon from the fracture fragment (retraction of the tendon into palm)", "If tendon separated from fracture fragment, first fix fracture via ORIF, then reattach tendon as for type I and II injuries"]],
 "<i>DIP,</i> distal interphalangeal; <i>FDP,</i> flexor digitorum profundus; <i>ORIF,</i> open reduction and internal fixation; <i>PIP,</i> proximal interphalangeal."), "Review of PRS Table 17.3.", [_TR17])
_t("TR174", "a", _tbl("Review of PRS Table 17.4. Acceptable angulation and shortening of finger metacarpal fractures.", ["", "Acceptable Shaft Angulation (degrees)", "Acceptable Shaft Shortening (mm)", "Acceptable Neck Angulation"], [
 ["Index finger", "10", "2-5", "10-15"], ["Long finger", "20", "2-5", "10-15"], ["Ring finger", "30", "2-5", "30-40"], ["Small finger", "40", "2-5", "50-60"]]), "Review of PRS Table 17.4.", [_TR17])
_t("TN51", "a", _tbl("Neligan V6 Table 5.1. Techniques for internal fixation.", ["", "Interosseous wire (gauge)", "Kirschner wire (diameter inches)", "Interosseous (lag) screw (mm)", "Plate (mm)"], [
 ["Distal phalanx", "28", "0.028/0.035", "1.3/1.5", "N/A"], ["Middle phalanx", "28", "0.035", "1.3/1.5", "1.3/1.5"], ["Proximal phalanx", "26/28", "0.045", "1.5/2.0", "1.5/2.0"],
 ["Metacarpal", "26", "0.045/0.062", "1.5/2.0", "2.0"], ["Carpal", "24/26", "0.045/0.062", "1.5/2.0/2.4", "2.0/2.4"], ["Distal radius", "", "", "", "2.4/2.7"]]), "Neligan V6 Table 5.1.")
_t("TN71", "a", _tbl("Neligan V6 Table 7.1. Classification of Salter-Harris fractures.", [], [
 ["Type 1", "Fracture is confined to the physis, often with normal radiographs"], ["Type 2", "Fracture starts in the physis and extends through the shaft (away from the joint)"],
 ["Type 3", "Fracture starts in the physis and extends into the joint"], ["Type 4", "Fracture starts in the shaft and extends through the physis and into the joint"],
 ["Type 5", "The physis is crushed, and there may be shearing through the physis"]]), "Neligan V6 Table 7.1.")

N5, N7, RP, GR7, GR8 = " [Neligan V6 Ch. 5]", " [Neligan V6 Ch. 7]", " [Review of PRS Ch. 17]", " [Green's Ch. 7]", " [Green's Ch. 8]"
def OTC(c): return f" [Operative Techniques Ch. {c}]"
def _find(sub):
    hits = [c for c in NEW if sub in c["t"]]; assert len(hits) == 1, ("NEW stem match", sub, len(hits)); return hits[0]
def _nf(sub, *keys):
    c = _find(sub)
    for key in keys:
        col, htm, ident, ft = K[key]
        if ident in "\x1f".join(str(v) for v in c.values()): continue
        c[col] = (c[col] + "<br>" if c.get(col) else "") + htm; c["tags"] = list(dict.fromkeys(c.get("tags", []) + ft))
def _na(sub, col, txt, tags=()):
    c = _find(sub); c[col] = (c[col] + "<br>" if c.get(col) else "") + txt; c["tags"] = list(dict.fromkeys(c.get("tags", []) + list(tags)))
def _A(key, *guids):
    for g in guids:
        l = ASSIGN.setdefault(g, [])
        if key not in l: l.append(key)

# ---------------- NEW cards, pass 2 (Neligan, Review of PRS, Green's and Operative Techniques captions)
_N("In a Leddy and Packer type I FDP avulsion, the tendon retracts into the {{c1::palm}}, disrupting its vascular supply.", ["R17_5", "O05_1", "TR173"],
   m="Leddy and Packer I: tendon retracts into palm proximal to A1 pulley, tendon reinsertion and splinting." + M,
   a="Type I: FDP tendon retracted to palm. Leads to disruption of the vascular supply." + RP, tags=[_TR17])
_N("A Leddy and Packer type I FDP avulsion is repaired within {{c1::10 to 14 days}} to avoid a tendon graft.", ["TR173", "R17_5"],
   a="Type I: prompt surgical treatment within 10-14 days to avoid need for tendon graft." + RP, tags=[_TR17])
_N("In a Leddy and Packer type II FDP avulsion, the tendon retracts to the {{c1::PIP joint}}, caught on the A3 pulley.", ["TR173", "R17_5"],
   m="Leddy and Packer II: tendon retracts to proximal interphalangeal (PIP) level, tendon reinsertion and splinting." + M,
   a="Type II: FDP retracts to level of PIP joint (caught on A3 pulley). Can repair within 3 months without need for tendon graft; however, over time can convert to type I injury." + RP, tags=[_TR17])
_N("The most common Leddy and Packer FDP avulsion is type {{c1::II}}.", ["TR173", "O05_1"],
   a="Leddy-Packer classification (Table 17.3): based on the level of tendon retraction and presence of fracture. Type II is the most common." + RP, tags=[_TR17])
_N("In a Leddy and Packer type IV injury, the FDP also avulses from the {{c1::fracture fragment}} and retracts into the palm.", ["TR173", "G7_27"],
   x="[MICHIGAN: type IIIA]<br>fix the fracture first, then reattach the tendon",
   m="Leddy and Packer IIIA: simultaneous avulsion of FDP from fractured fragment, tendon reinsertion and ORIF of bony fragment." + M,
   a="Type IV: osseous fragment and simultaneous avulsion of the tendon from the fracture fragment (retraction of the tendon into palm). If tendon separated from fracture fragment, first fix fracture via ORIF, then reattach tendon as for type I and II injuries." + RP, tags=[_TR17])
_N("Jersey finger most often involves the {{c1::ring}} finger.", ["O05_1", "R17_5"],
   x="most prominent fingertip in grip",
   m="Volar articular fracture (profundus avulsion): most common in ring finger. Occurs when finger is forcibly extended while profundus is maximally contracted." + M,
   a="The ring finger is involved in most cases because it is the most prominent fingertip exposed to the force of gripping." + RP, tags=[_TR17])
_N("An untreated dorsal PIP dislocation can become a {{c1::swan-neck}} deformity, and an untreated volar dislocation a {{c2::boutonniere}} deformity.", ["J772", "G8_26", "G8_27"],
   a="Dorsal dislocation results in injury to the volar plate and if left untreated can become a swan-neck deformity (hyperextension of the PIPJ and flexion of the DIPJ), secondary to weakened volar plate with dorsal migration of the lateral bands. Volar dislocation results in injury to the central slip and if left untreated can become a boutonniere deformity (flexion of the PIPJ and hyperextension of the DIPJ) secondary to volar migration of the lateral bands." + RP,
   j="Chronic PIP subluxation: results from untreated or undertreated hyperextension injuries. Can cause swan neck deformity." + J7, j7=True, tags=[_TR17])
_N("Irreducible volar PIP dislocations are usually blocked by the {{c1::central slip}}.", ["J772", "N7_11"],
   a="Inability to obtain reduction in volar dislocations is often related to central slip obstruction." + RP,
   j="Pure volar subluxation indicates central slip injury. If irreducible, likely secondary to interposition of central slip or other structure." + J7, j7=True, tags=[_TR17])
_N("Irreducible dorsal PIP dislocations are blocked by the volar plate in closed injuries and by the {{c1::FDP tendon}} in open injuries.", ["J772", "G8_3"],
   a="Inability to obtain reduction in dorsal dislocations is often related to volar plate obstruction in closed injuries and the FDP tendon in open injuries." + RP, tags=[_TR17])
_N("PIP fracture-dislocations involving 30% to 50% of the articular surface are {{c1::tenuous}}.", ["N7_5", "R17_10", "O11_3"],
   x="under 30%: stable<br>over 50%: unstable, dorsal subluxation",
   a="Fractures involving 30-50% of the articular surface are tenuous and often are unstable. Fractures involving over 50% are unstable and result in dorsal subluxation of the middle phalanx." + N7, tags=[_TR17])
_N("A volar base fracture of the middle phalanx results in {{c1::dorsal::dorsal/volar}} subluxation of the middle phalanx.", ["N7_4", "R17_9"],
   x="dorsal base fracture: volar subluxation<br>pilon: dorsal and volar base fractures, depressed center",
   a="Classification of PIP joint fracture dislocations: (A) volar base fracture resulting in dorsal subluxation of the middle phalanx. (B) Dorsal base fracture resulting in volar subluxation of the middle phalanx. (C) Pilon type fracture with dorsal and volar base fractures and comminuted, depressed central articular surface." + N7)
_N("A dorsal {{c1::V sign}} on the lateral radiograph indicates dorsal subluxation of the middle phalanx at the PIP joint.", ["N7_6", "G8_2", "O11_2"],
   x="flexion then occurs by hinging, and the joint surface degenerates",
   a="Lateral radiographs should be carefully evaluated for the V sign, indicative of dorsal subluxation. If there is convergence of the joint space creating a dorsal V, the patient may be able to flex the digit at the PIP joint, but this occurs through a hinge process rather than rotation, and the joint surface will degenerate." + N7 + "<br>Subtle proximal interphalangeal joint subluxation is recognized by dorsal joint widening known as the V sign." + GR8, tags=[_TG8])
_N("A PIP fracture-dislocation involving more than {{c1::40%}} of the middle phalanx articular surface leaves the collateral ligaments attached only to the fragment.", ["G8_4"],
   x="unstable without operative fixation",
   a="A fracture-dislocation with more than 40% involvement of the middle phalangeal articular surface ensures that the collaterals are attached only to the fragment and not to the phalanx. The injury is unstable without operative fixation." + GR8, tags=[_TG8])
_N("After a PIP fracture-dislocation, {{c1::full extension}} is typically the most unstable position.", ["G8_12", "G8_6"],
   a="Full extension is typically the most unstable position." + GR8, tags=[_TG8])
_N("PIP collateral ligaments are tightest with the joint in {{c1::extension}}.", ["O12_1", "NP448", "J772"],
   x="bicondylar head, unlike the cam-shaped metacarpal head",
   a="The head is bicondylar in shape (as opposed to the cam shape of the metacarpal head) and the collateral ligaments of the PIP joint are tightest with the joint in extension." + N7)
_N("Contracted {{c1::checkrein ligaments}} of the PIP volar plate contribute to PIP flexion contractures.", ["O11_1", "G8_17"],
   a="The volar plates of the IP joints have stout proximal extensions known as checkrein ligaments. When contracted, these can contribute to PIP flexion contractures." + N7)
_N("The proximal phalanx has {{c1::no tendon insertions}} and acts as an intercalated segment.", ["NP454", "N7_1"],
   a="The proximal phalanx acts as an intercalated segment, with tendons running on all sides, but nothing inserting on this bone." + N7)
_N("Finger metacarpal physes are at the metacarpal {{c1::neck}}, whereas the thumb metacarpal physis is at the {{c2::base}}.", ["NP446", "N7_2"],
   x="phalangeal physes are at the base",
   a="The physes are located in the metacarpal neck regions in the index, long, ring, and small fingers and at the metacarpal base in the thumb. The physes of the phalanges are located at the base." + N7)
_N("The most common pediatric proximal phalanx fracture is an extra-articular Salter-Harris type {{c1::II}} fracture at its base.", ["N7_2", "TN71"],
   x="from the proximal attachment of the collateral ligament",
   a="An extra-articular fracture of the proximal phalanx is the most common pediatric fracture of the proximal phalanx. This is a Salter-Harris type II fracture with angulation distal to the physis. The physeal fracture is secondary to the proximal attachment of the collateral ligament." + N7)
_N("Heavily contaminated or crushed open hand fractures get an {{c1::aminoglycoside}} added to the cephalosporin.", ["G7_39"],
   x="bite wounds: add penicillin",
   a="Open fractures of other bones in the hand are treated with antibiotics in addition to irrigation and debridement. Cephalosporins are generally used and with crush injuries or heavy contamination, an aminoglycoside is added." + N7)
_N("Calcium phosphate cement and demineralized bone are {{c1::contraindicated}} in infected or potentially infected wounds.", ["G7_2", "J7610"],
   x="add no structural support, need a stabilized defect",
   a="Osteoconductive substrates such as calcium phosphate cement and demineralized bone are contraindicated in infected or potentially infected wounds; they also require a previously stabilized defect, as they will add no structural support." + N7)
_N("Thumb UCL tears occur more often at the {{c1::proximal phalanx insertion}} than at the origin.", ["N7_16", "O09_1"],
   x="avulsion from the proximal phalanx five times more common than midsubstance or metacarpal",
   j="Acute ulnar collateral ligament injury (skier's thumb): more commonly injured at insertion site than at origin." + J7, j7=True,
   a="Avulsion from the proximal phalanx is five times more common than midsubstance tears or avulsion from the metacarpal." + N7)
_N("A thumb UCL avulsion fracture is fixed when it involves over {{c1::10%}} of the articular surface and is displaced over {{c2::2 mm}}.", ["N7_3", "N7_17"],
   x="[JANIS: over 10% of the articular surface and over 2 mm of displacement; NELIGAN: fragments over 2 mm, over 10% of the articular surface, or articular incongruity]",
   j="Fractures involving more than 10% of articular surface and more than 2 mm of displacement require fixation." + J7, j7=True,
   a="Larger fractures (those over 2 mm), those involving over 10% of the articular surface, or those with articular incongruity are best treated with open reduction and stabilization." + N7)
_N("A Stener lesion cannot occur with a {{c1::partial}} UCL tear.", ["N7_15", "G8_33", "O09_2"],
   j="Stener lesion: adductor aponeurosis becomes interposed between distal UCL and base of proximal phalanx. Interposition cannot occur with only partial UCL injuries." + J7, j7=True,
   a="A complete rupture and retraction of the ligament is necessary for the Stener lesion to occur." + N7)
_N("A Stener lesion requires {{c1::operative repair}} because the UCL cannot heal to bone through the interposed aponeurosis.", ["N7_15", "R17_15", "G8_35", "G8_36"],
   j="UCL cannot heal with adductor aponeurosis interposition, requires surgical repair." + J7, j7=True,
   a="Without contact between the ligament and bone, healing cannot occur and chronic instability will result. When a Stener lesion is present, operative treatment is required." + N7, tags=[_TR17])
_N("Skier's thumb is an {{c1::acute}} UCL injury, whereas gamekeeper's thumb is a {{c1::chronic}} one.", ["N7_3", "G8_33"],
   j="Skier's thumb is an acute UCL injury; Gamekeeper's thumb is a chronic UCL injury." + J7, j7=True,
   m="Acute rupture: Skier's thumb. Chronic attenuation: Gamekeeper's thumb, caused by repeated radial deviation, which results in laxity of the UCL." + M,
   a="The term skier's thumb is more accurate and the preferred term when referring to acute injuries; gamekeeper's thumb more accurately defines a chronic injury from repetitive radial-directed stress resulting in attenuation of the ligament." + N7)
_N("Thumb UCL laxity over {{c1::45 degrees}} of radial deviation, or {{c2::15 degrees}} more than the other side, implies complete rupture.", ["N7_3", "R17_15"],
   x="[MICHIGAN: over 45 degrees or over 15 degrees more than the other side; REVIEW OF PRS: operate for over 20 degrees side-to-side or over 35 degrees of opening]",
   m="Laxity more than 45 degrees of radial deviation or more than 15 degrees in comparison to contralateral implies full UCL rupture." + M,
   a="Nonoperative immobilization is acceptable in incomplete UCL tears that have less than 20-degree side-to-side variation of instability. Operative repair is indicated in injuries with more than 20-degree side-to-side variation instability or more than 35 degrees of opening due to a Stener lesion." + RP, tags=[_TR17])
_N("Thumb MCP laxity to radial stress in both {{c1::flexion and extension}} indicates a complete UCL tear.", ["O09_1", "N7_3"],
   a="The proper collateral ligament resists radial deviation of the flexed thumb. The accessory collateral ligament and volar plate resist radial deviation of the extended thumb. Laxity of the thumb in both flexion and extension is consistent with a complete tear of the UCL." + RP, tags=[_TR17])
_N("The thumb MCP proper collateral ligament is taut in {{c1::flexion}}, and the accessory collateral ligament in {{c2::extension}}.", ["O09_1", "N7_16"],
   j="Proper collateral ligaments are tight in flexion, loose in extension. Accessory collateral ligaments are tight in extension, loose in flexion." + J7, j7=True,
   a="The anatomy of the ulnar collateral ligament of the thumb MCP joint. In extension, the accessory collateral ligament is taut. In flexion, the proper collateral ligament is taut." + OTC("P6-09"), tags=[_OT["P6-09"]])
_N("Stener-type lesions are nearly impossible with thumb RCL tears because the {{c1::abductor aponeurosis}} is broad.", ["G8_40"],
   j="Abductor aponeurosis is broader than adductor aponeurosis, making tendon interposition (Stener-type lesions) nearly impossible." + J7, j7=True,
   a="On the radial side of the thumb, the abductor aponeurosis is broad, covering a larger percentage of the joint and there is no interposition of the aponeurosis between the ligament and the bone (Stener lesion)." + N7)
_N("An irreducible thumb MCP dislocation is blocked by the {{c1::volar plate}}, a sesamoid, or the FPL tendon.", ["NP448"],
   j="If closed reduction is impossible, likely due to interposition of the volar plate, a sesamoid bone, or the flexor pollicis longus (FPL) tendon. Avoid traction during closed reduction." + J7, j7=True)
_N("A chronic thumb UCL injury with MCP joint arthritis is treated with {{c1::arthrodesis}}.", ["N7_18", "G8_38"],
   j="Osteoarthritis of the MCP joint precludes reconstruction. Arthrodesis is most reliable option." + J7, j7=True,
   a="With late presentation, radiographs should be evaluated for presence of arthritis and when present, arthrodesis should be considered." + N7)
_N("Compressive forces at the thumb CMC joint are about {{c1::12}} times those at the thumb tip.", ["O10_2", "G8_41"],
   x="CMC incongruence leads to arthritis",
   a="Compressive forces are 12 times greater at the CMC joint than the tip of the thumb, so arthritis may develop if incongruence is present at the CMC joint." + N7)
_N("Dorsal dislocation of the thumb CMC joint requires disruption of the anterior oblique and the {{c1::dorsal radial}} ligaments.", ["G8_42", "O10_2", "G8_41"],
   x="pure thumb CMC dislocations are dorsal",
   a="The anterior oblique (volar beak ligament) and the dorsal radial ligament are disrupted to allow dorsal dislocation of the metacarpal." + N7 + "<br>Dislocations of the thumb carpometacarpal joint are uncommon; they are invariably dorsal and usually unstable." + GR8, tags=[_TG8])
_N("Gedda Bennett fractures are type I large volar-ulnar fragment with subluxation, type II {{c1::impaction}} without subluxation, and type III avulsion with {{c2::dislocation}}.", ["O10_4", "R17_16"],
   a="The Gedda classification for Bennett fractures. Type I: large volar-ulnar fragment with subluxation of the thumb metacarpal. Type II: impaction of the articular surface without subluxation of the thumb metacarpal. Type III: avulsion of volar-ulnar metacarpal with dislocation of thumb metacarpal." + OTC("P6-10"), tags=[_OT["P6-10"]])
_N("A Rolando fracture is a three-part intra-articular thumb metacarpal base fracture in a {{c1::Y or T}} pattern.", ["R17_17", "N7_19", "O10_1", "G7_62"],
   x="now used for any comminuted thumb metacarpal base fracture",
   a="The Rolando fracture, as originally described, is a metacarpal base fracture with a T- or Y-shaped intra-articular pattern. Currently, the term is used to describe any comminuted intra-articular fracture of the base of the thumb metacarpal." + N7)
_N("In a thumb metacarpal shaft fracture, the {{c1::APL}} extends the proximal fragment while the APB, adductor pollicis, and FPB flex the distal fragment.", ["G7_57"],
   a="Deforming forces of thumb metacarpal shaft fracture. Abductor pollicis brevis (APB), adductor pollicis (AP), and flexor pollicis brevis (FPB) flex distal fragment, and abductor pollicis longus (APL) extends proximal fragment." + GR7, tags=[_TG7])
_N("The MCP joint must be splinted in at least {{c1::50 degrees}} of flexion to maintain collateral ligament length.", ["G8_31", "J764"],
   a="Diagram of cam effect of metacarpal head contour and relative length of collateral ligaments with increasing flexion. Shortening or loss of elasticity of collateral ligaments limits flexion. Metacarpophalangeal joint must be splinted in at least 50 degrees of flexion to maintain ligament length." + GR8, tags=[_TG8])
_N("Weiss-Hastings unicondylar proximal phalanx fractures are class I {{c1::oblique volar}}, II long sagittal, III dorsal coronal, and IV volar coronal.", ["G7_29"],
   a="Weiss-Hastings classification of unicondylar fractures of proximal phalanx (Class I oblique volar, Class II long sagittal, Class III dorsal coronal, Class IV volar coronal). These fractures are nearly all unstable and nearly always require operative fixation." + GR7, tags=[_TG7])
_N("Phalangeal condylar fractures need {{c1::two}} points of fixation, as one screw or pin may allow rotation.", ["G7_30", "N7_12", "O06_T1"],
   m="Pitfalls: one screw or pin may lead to rotation, two points of fixation preferred." + M)
_N("Open reduction of a phalangeal condylar fracture is approached between the {{c1::central tendon and lateral band}}.", ["G7_35"],
   x="preserve the central slip insertion and the collateral ligament origin",
   m="Open approach should be between lateral band and central tendon. Preserve the central tendon and collateral ligament attachments." + M,
   a="Method of open reduction of condylar fracture of proximal phalanx. Fracture is exposed between central tendon and lateral band. Care must be taken not to disrupt insertion of central slip from middle phalanx and origin of collateral ligament from condylar fragment." + GR7, tags=[_TG7])
_N("In a displaced pediatric phalangeal neck fracture, the head fragment rotates {{c1::90 degrees}} so the articular surface faces dorsally.", ["N7_20", "G7_38"],
   j="Neck fractures: subcapital fractures uncommon in adults but common in children. Displaced fractures: head fragment often rotated 90 degrees, with articular surface facing dorsal and fracture surface volar." + J,
   a="Fractures of the proximal phalanx neck and occasionally the middle phalanx neck are common in children and result from withdrawal of a finger when caught in a door. The distal fragment can rotate 90°, so the head is directed dorsally, and the fracture surface is volar." + N7)
_N("An unreduced pediatric phalangeal neck fracture blocks flexion with bone in the {{c1::retrocondylar fossa}}.", ["N7_20"],
   x="treated by ostectomy of the volar spike",
   a="If alignment is not restored, a bony block may occur in the retrocondylar fossa resulting in decreased flexion. If this occurs, an ostectomy of the volar spike can be performed to remove the bony block and restore flexion." + N7)
_N("Opening wedge osteotomies for angular malunion in the hand usually require {{c1::bone graft}}.", ["G7_52", "G7_53", "G7_24"],
   x="closing wedge osteotomies are easier and stable",
   a="Correction of an angular malunion involves an opening or closing wedge osteotomy with internal fixation. Closing wedge osteotomies are easier to perform and are stable, while opening wedge osteotomies often require bone graft." + N7 + "<br>Opening wedge osteotomies require bone grafting." + RP, tags=[_TR17])
_N("The most common metacarpal fracture is the metacarpal {{c1::neck}} fracture.", ["O07_T1", "J766"],
   x="more common on the ulnar side, fifth metacarpal",
   a="Metacarpal neck fractures are the most common metacarpal fracture and are more common on the ulnar side of the hand (fifth metacarpal, Boxer's fracture), but can occur in any of the fingers." + N7)
_N("A 30° {{c1::supinated}} oblique view shows the index and middle finger CMC joints.", ["O08_2", "G9"],
   x="30° pronated oblique: ring and small finger CMC joints",
   a="A 30° pronated oblique view improves visualization of the ring and small finger CMC joints, while a 30° supinated view helps visualize the index and middle finger CMC joints." + N7)
_N("The {{c1::Brewerton}} view improves visualization of the metacarpal heads.", ["G7_1"],
   a="Additional images include a Brewerton view to improve visualization of the metacarpal heads." + N7)
_N("In lag screw technique, the near-cortex gliding hole matches the screw's {{c1::outer}} diameter and the far-cortex hole its {{c1::core}} diameter.", ["N5_10", "N5_12", "G7_14"],
   x="the screw head then compresses the near cortex into the far fragment",
   j="Proximal cortex drill hole (gliding hole) should be same diameter as the screw's outer diameter, so screw threads will not have any purchase on this bone. Distal cortex drill hole should be same diameter as the screw's inner diameter." + J,
   a="The near cortex is overdrilled with a drill size equivalent to or slightly larger than the outer thread diameter of the planned screw. The far cortex is drilled with a smaller drill size equivalent to the core diameter of the planned screw." + N5)
_N("Titanium plates corrode less than stainless steel and have a modulus of elasticity closer to {{c1::bone}}.", ["N5_15"],
   j="Most implants are made of stainless steel or titanium. Titanium is more expensive but has lower incidence of corrosion, easier to contour, and modulus of elasticity approaches than that of bone." + J)
_N("External fixation, bridge plating, and intramedullary fixation provide {{c1::relative}} stability with healing through callus.", ["N5_17", "N5_8", "G7_17", "G7_49"],
   x="absolute stability: lag screws, compression plates, tension bands, no callus",
   a="Relative stability is typically achieved with external fixation, bridge plating, or intramedullary fixation. In contrast to primary bone healing via absolute stability, secondary bone healing occurs via progression through cartilaginous intermediaries and fracture callus is typically observed." + N5)
_N("In the hand, a tension band is applied to the {{c1::dorsal}} surface, which is the tension side.", ["N5_5", "N5_6", "G7_43", "G7_11"],
   x="needs an intact cortex on the compression side, best for simple transverse diaphyseal fractures",
   a="This concept is most applicable to simple, transverse fractures in the diaphyseal region and requires an intact cortex (no comminution) on the compression side. The tension band must be placed on the tension surface. Fortunately, in the hand, this is on the dorsal side of the metacarpals and the phalanges, allowing easier surgical access." + N5)
_N("A 0.062-inch K-wire is {{c1::1.6 mm}} in diameter.", ["J767", "TN51"],
   x="hand K-wires range from 0.035 inches (0.9 mm) to 0.079 inches (2.0 mm)",
   a="A 0.062-inch K-wire is the same caliber as a 1.6-mm K-wire. Sizes typically utilized in hand surgery range from 0.035 inches (0.9 mm) to 0.079 inches (2.0 mm)." + N5)
_N("The {{c1::90-90}} intraosseous wire technique is rigid enough for immediate motion and suits arthrodesis, replantation, and transverse fractures.", ["G7_44", "N5_7"],
   a="A specific form of intraosseous wiring, the 90-90 technique, is useful, especially for arthrodesis, replantation, and transverse fractures. Although not a tension band strictly speaking, it is a rigid enough construct that it will permit immediate motion." + N5)
_N("Headless compression screws compress the fracture through {{c1::variable thread pitch}} between their leading and trailing threads.", ["N5_14", "N5_13"],
   a="This screw has threads of varying pitches. The threads with greater pitch within one fragment lead to more travel per turn within that fragment compared to the finer pitch threads in the other fragment. Thus, compression is achieved as the screw is advanced." + N5)
_N("Locking plates form {{c1::angular stable}} constructs that do not rely on screw purchase in bone.", ["N5_18", "N5_17", "G7_15"],
   x="useful in osteoporotic bone, allow unicortical screws",
   a="The resultant angular stable construct is no longer reliant on screw thread purchase within bone and may present an advantage in osteoporotic bone or in low-density metaphyseal bone." + N5)
_N("The third metacarpal shaft is the origin of the {{c1::second}} dorsal interosseous radially and the {{c1::third}} ulnarly.", ["NP455"],
   a="The correct answer is the second dorsal interossei radially and third dorsal interossei ulnarly. All interossei originate from the corresponding metacarpal shafts." + I, tags=[BR])
_N("A Gustilo type I open hand fracture is irrigated in the emergency department and then managed as a {{c1::closed}} injury.", ["G7_39"],
   x="wound under 1 cm",
   a="Appropriate management includes irrigation and debridement of the wound in the emergency room, splint immobilization, and a brief course of antibiotic therapy. This allows the fracture to be managed as if it were a closed injury." + I, tags=[BR])
_N("Antibiotics for open fractures are given for {{c1::3 days}} in Gustilo grade I and II injuries and {{c2::5 days}} in grade III.", ["G7_39"],
   a="The current recommendation from the American Society of Orthopedic surgeons is a 3-day regimen of antibiotics for Grade I/II injuries and 5 days for Grade III." + I, tags=[BR])
_N("DIP dislocations are usually dorsal and are more often {{c1::open}} than PIP dislocations.", ["R17_6", "G8_29"],
   j="Dislocations are much less frequent than PIP joint. More often dorsal or lateral dislocations, and more often associated with an open wound." + J7, j7=True,
   m="DIPJ dislocations: usually a dorsal dislocation, secondary to a hyperextension injury." + M)
_N("An irreducible DIP dislocation is most often blocked by the interposed {{c1::volar plate}}.", ["G8_29", "R17_6"],
   x="also the profundus tendon or a displaced fracture fragment",
   j="Irreducible dislocations are likely due to volar plate rupture and becoming trapped within joint." + J7, j7=True,
   m="Complex (irreducible): open reduction is required. Possible causes include interposition of the profundus tendon (implies disruption of at least one collateral ligament), volar plate, or displaced articular fracture fragment." + M,
   a="If this is unsuccessful, it is often due to tissue interposed in the joint, most commonly the volar plate, and an open reduction is necessary." + N7)
DUP_OK += ["The most common pediatric proximal phalanx fracture is an extra-articular Salter-Harris type II fracture at its base.",
           "The most common Leddy and Packer FDP avulsion is type II."]

# ---------------- pass 2: figures on pass-1 NEW cards, discrepancy notes
_nf("Acceptable angulation for a metacarpal neck fracture is", "TR174", "R17_3")
_nf("Acceptable angulation for a metacarpal shaft fracture is {{c1::10°}}", "TR174", "R17_3", "O07_T5")
_nf("Acceptable angulation for a metacarpal shaft fracture is {{c1::30°}}", "TR174", "R17_3", "O07_T5")
_na("Acceptable angulation for a metacarpal shaft fracture is {{c1::10°}}", "x", "[NELIGAN: under 10 degrees in the index and middle fingers, about 20 in the ring and 30 in the small]")
_na("Acceptable angulation for a metacarpal shaft fracture is {{c1::30°}}", "x", "[NELIGAN: under 10 degrees in the index and middle fingers, about 20 in the ring and 30 in the small]")
_nf("Relative metacarpal shortening causes", "TR174", "G7_18", "G7_24")
_nf("Central digits displace less", "J771", "O08_1")
_nf("Dynamic external fixation of a PIP", "N7_7", "R17_7", "N5_9", "G8_8", "G8_9", "G8_11", "G8_13")
_nf("Hemi-hamate arthroplasty is used", "N7_10", "R17_8", "O12_4", "O12_T1", "O12_T2", "G8_22", "G8_23", "G8_24", "G8_25")
_nf("The hemi-hamate graft is harvested", "O12_2", "O12_T3", "O12_T4", "G8_19", "G8_20", "G8_21")
_nf("Volar plate arthroplasty cannot", "G8_16", "G8_17", "G8_18", "O11_5", "O11_T1", "O11_T2", "O11_T3", "G8_14", "G8_15")
_nf("Articular incongruity over {{c1::1 mm}}", "O08_2", "O08_T1", "N5_18", "G7_22")
_nf("A metacarpal head fracture involving over", "G7_1", "O07_T2")
_nf("Isolated metacarpal head fractures most commonly", "G7_1")
_nf("A malrotated metacarpal is corrected", "G7_26", "G7_50", "G7_51", "N7_21", "R17_1")
_nf("Extra-articular thumb metacarpal fractures tolerate", "G7_57", "G7_58", "G7_56")
_na("Extra-articular thumb metacarpal fractures tolerate", "x", "[NELIGAN: angulation under 20 degrees can be tolerated, more may cause compensatory MCP hyperextension]")
_nf("Distal phalanx fractures most commonly involve", "O05_1", "O05_T3")
_nf("Decompression or nail removal converts", "O05_T3")
_na("Decompression or nail removal converts", "x", "[CONFLICT: JANIS: perioperative antibiotics after decompression; NELIGAN: open distal phalanx fractures with intact circulation in immunocompetent patients need no antibiotics]",
    ["!!PSU::Needs.Review::Hand"])
_na("Decompression or nail removal converts", "a", "Open fractures of the distal phalanx are treated with irrigation and debridement. If the circulation is intact and the patient is immunocompetent, antibiotics are not necessary." + N7)
_nf("A tuft fracture is splinted", "O05_T3")
_nf("A subungual hematoma involving", "G7_28")
_nf("In a Seymour fracture, the avulsed nail plate", "G7_28")
_nf("A bony mallet finger is splinted", "O05_1", "O05_T1", "R17_4")
_na("A bony mallet finger is splinted", "a", "The DIP extension splint is worn continuously for 6 weeks and then only at night for an additional 2 weeks." + OTC("P6-05"), [_OT["P6-05"]])
_nf("After a Jahss reduction", "O07_T1", "R17_13", "G7_3")
_nf("The most common Salter-Harris fracture type", "N7_2", "TN71")
_nf("A complex dorsal MCP dislocation holds", "G8_32", "R17_12")
_nf("Traction on a simple dorsal MCP dislocation", "G8_30", "R17_12")
_nf("A simple dorsal finger MCP dislocation is reduced", "R17_12", "NP448")
_nf("The dorsal approach to a complex MCP", "G8_30", "G8_32")
_nf("In the volar approach to a complex MCP", "G8_32")
_nf("MCP collateral ligaments are", "G8_31", "NP448")
_nf("Isolated collateral ligament ruptures at the finger MCP", "NP448")
_nf("Dislocation of the PIP joint requires", "G8_1", "O11_1", "O12_1")
_nf("Dorsal PIP dislocations are type I", "O11_2", "G8_6")
_nf("Longitudinal traction on a dorsal PIP dislocation", "O11_2", "G8_3")
_nf("In chronic PIP hyperextension", "G8_26", "G8_27")
_nf("A Stener lesion requires", "G8_34", "G8_37", "O09_T1", "O09_T2")
_nf("A chronic thumb UCL injury with MCP joint arthritis", "G8_39", "O09_T3", "O09_T4", "O09_T5", "O09_T6")
_nf("Dorsal dislocation of the thumb CMC joint requires", "G8_43")

_u("uujDGThYS2", "x", "[CONFLICT: GREEN'S Figure 7.29 classifies unicondylar fractures by plane, class I oblique volar, II long sagittal, III dorsal coronal, IV volar coronal]",
   ["!!PSU::Needs.Review::Hand"])
_u("H2dPKZE7jn", "x", "[MICHIGAN: complete rupture over 45 degrees or over 15 degrees more than the other side; REVIEW OF PRS: operate for over 20 degrees side-to-side or over 35 degrees of opening]")

# ---------------- pass 2: figures and tables on existing notes and the earlier NEW cards
for _g, _ks in {
    "txrN/zXND3": ["R17_1", "R17_2"], "Jr0OMTPv7f": ["R17_1", "R17_2"], "9TVQ8xsScp": ["R17_1"], "ku/pHZl/w+": ["R17_2", "G7_26"],
    "ElAiPgtx1T": ["TR171", "R17_1"], "zXXQZex3K4": ["TR171"], "CSkTswAqz6": ["TR171"],
    "Vd4qUMBdar": ["NP446"], "14A4MLI1cq": ["NP446"], "esD3715B7S": ["NP446"],
    "bT,`74V`EU": ["N7_2", "TN71"], "vFIa{j5Vn-": ["N7_2"], "B*Hm6{G(a&": ["N7_2", "NP446"], "hY8`{c]kx@": ["N7_2", "TN71"],
    "l_aXln<Me0": ["N7_2", "TN71"], "rxK:*/.tZH": ["N7_2", "TN71"], "jR(^;Zl+a6": ["N7_2", "TN71"], "G``O}|~0?<": ["N7_2", "TN71"], "t58G6yFyBe": ["N7_2", "TN71"],
    "Dd2rCUdfoI": ["G7_39"], "+ShQyJg/u3": ["TG1", "G7_14"], "Ue1FCi9lu+": ["TG1"], "8PhD9DjXsY": ["TG1", "G7_33"],
    "WKpgkqYaEk": ["N5_4"], "YDfCCrtc/m": ["N5_4"], "DUSoVoS1ZQ": ["N5_4", "N5_2"], "06Q0iTQyMs": ["N5_4"], "M98uFAnEV5": ["N5_4"],
    "A7aSzWvTPd": ["N5_4", "N5_10", "N5_11"], "l8pvvO6Gnz": ["N5_10", "G7_13", "G7_45", "N7_13"], "iQ6ybxPJdJ": ["N5_10", "N5_12", "G7_14", "TN51"],
    "r3XnMhoG1o": ["TR172", "TN51", "G7_9", "G7_11", "G7_20", "O07_T3"], "+dpcFgdcnL": ["TN51", "R17_11"], "Ybok3qgrf9": ["R17_11"],
    "K0nEHD+0T+": ["TR172", "N5_15", "N5_16", "G7_19"], "Tdnh/Uxc2X": ["G7_5", "G7_6", "G7_7", "G7_10", "N7_14", "G7_46"],
    "TY01Jo8+Zp": ["TR172", "N5_8", "G7_16", "N7_7"], "GvlaT4ZHLH": ["O07_T1", "G7_4"],
    "dN2r0jBiEG": ["G7_54", "N5_19"], "FM9ObO+Q67": ["G7_21"], "SLJs8f28OK": ["G7_21", "N5_19"],
    "9G8UV8t8Un": ["G7_8"], "lR3ZLpvbtE": ["G8_31"],
    "48G//5fNrh": ["O05_1"], "YucpG2vnZz": ["R17_4"], "Oy/evR26yg": ["O05_T1", "R17_4"], "kaX/D+1tQI": ["O05_T1"],
    "jUuo9YEN0H": ["O05_T2", "N5_1"], "OHPtzrB3gs": ["R17_4", "G8_26"],
    "gSKFk9AzJ9": ["G7_28"], "5uC8C1IhUe": ["G7_28", "O05_T3"], "MrW0NnjFhk": ["G7_28"],
    "ddacZqSoHS": ["G7_27", "R17_5", "O05_1", "TR173"], "7ZDP2KD/RL": ["R17_5", "O05_1", "G7_27", "TR173"],
    "lrwRxhFkbo": ["O05_T3"], "Lc/2uwjDAk": ["O05_1"], "kixWjBCddP": ["J761", "O05_T3"], "cBauPLnsSS": ["J761"],
    "FmxwlyDDDt": ["J761"], "yrYGH71R6i": ["G7_28"],
    "PUJfmZUMhI": ["O06_1", "N7_1", "R17_3"], "N0LmVKNi0o": ["G7_52", "N7_1"], "c7cEmJRAPb": ["N7_1"], "5dZgzeSXRD": ["N7_1"],
    "YB85H4VfeZ": ["N7_1", "R17_3"], "MH+uEfRLxu": ["N7_1", "R17_3"],
    "ALUq4CLRlg": ["O06_T2", "O06_T3", "O06_T4", "G7_45", "G7_40", "G7_41", "G7_42", "G7_48"],
    "uujDGThYS2": ["G7_29", "O06_T1", "N7_12"], "LG9R/WQ+Uk": ["G7_29", "G7_30", "G7_31", "N7_12", "N7_22"],
    "q0tXGOuOR/": ["G7_36", "G7_47"], "xqEDlpRsxV": ["N7_4", "R17_9", "G8_7", "G7_34", "G8_13", "G8_5"],
    "r/6uCHeUHG": ["G8_3"], "BS+o18NW/e": ["N7_6", "G8_2"], "Yy/JSM0UlT": ["N7_5", "R17_10", "O11_3", "G8_4", "N5_1"],
    "Q2GECViZU3": ["N7_5", "R17_10", "O11_3", "G8_4", "G8_14", "G8_15"], "iqKUgEvl40": ["N7_6", "G8_2", "O11_T3"],
    "YgpGfLUAO/": ["N7_7", "R17_7", "N5_9"], "pABsxHZCJ7": ["N5_9", "G8_13"],
    "ZKvMbsFaQm": ["N7_10", "R17_8", "O12_3", "O12_4"], "JkgQK3Rm0f": ["G8_12", "O11_4", "N7_8", "N7_9"],
    "OkTFhn9ZoF": ["G7_32", "G7_37", "N7_11"],
    "y62gpahHC9": ["G7_1", "G7_2"], "9TgwvoEKvx": ["G7_1", "O07_T2"], "CDiiLtDi1h": ["G7_1"], "wyrGC6mgmb": ["O07_T2", "G7_1"],
    "MIvTtRbhql": ["G7_2", "G7_12"],
    "neFLLz9esS": ["R17_3", "O07_T1"], "USVdPRIFty": ["TR174"], "Vmn10hS8dW": ["TR174"], "nQdqXm+ttB": ["TR174"],
    "ie5h5OcfJP": ["TR174"], "jWkNGC8dmk": ["O07_T1", "R17_13"], "kFQN7C3oIj": ["NP454"],
    "NjL+RkMywN": ["R17_13", "O07_T1", "G7_3"], "eM5TMaCnwr": ["G7_3", "R17_13"],
    "q8K5tu2rD5": ["R17_3", "N7_1", "O07_T5"], "VjLNktuP07": ["G7_13", "N5_10", "O07_T4"],
    "HFK1FsM++O": ["TR174", "O07_T5"], "FCFGjWa5uE": ["TR174"], "cOqkjtDnNw": ["TR174", "G7_18"],
    "aYgqFkZn0E": ["O10_3", "O10_2", "R17_16"], "3BaBi+ID9r": ["O10_1", "R17_17", "N7_19"], "wFz242t9We": ["O10_3"],
    "Xu6reeNReD": ["O10_2", "G8_41"], "gE7ornjteE": ["O10_T1", "G7_59"], "m2gSD6uE8p": ["O10_T1"],
    "ItpvDGwqHV": ["O10_T2", "O10_T3", "G7_60", "G7_61", "G7_62", "G7_63", "G7_64", "G7_56"],
    "0MrfPN6VU0": ["R17_14", "G7_22", "G7_23"],
    "W3itGB0CSy": ["O08_2"], "NmoClkmiEj": ["O08_1", "O08_T1"], "GBhXbonUlB": ["O08_T2", "N5_18"], "IUh0BxmdkK": ["O08_2"],
    "B6rdJc8qwq": ["G7_39"], "lb3bXEKmr5": ["G7_39"], "iI/6RIZeWn": ["G7_39"],
    "Njc9P0859F": ["GEN_SC"], "84nEuC+iMt": ["R17_12", "G8_32", "G8_30"], "PpkomhpUH9": ["NP448", "R17_12"],
    "ik3fWCimLA": ["N7_15", "O09_2", "G8_33", "G8_35"], "0SjQ/XK4Qz": ["GEN_PIP"], "cLcgznsAVJ": ["GEN_MCP"],
    "H2dPKZE7jn": ["N7_3", "N7_17", "R17_15"],
}.items():
    for _k2 in _ks: _A(_k2, _g)

FIGSCOPE = ["grabb 86", "janis 76", "janis 77", "neligan V6-5", "neligan V6-7", "greens 7", "greens 8", "review_prs 17",
            "optech P6-05", "optech P6-06", "optech P6-07", "optech P6-08", "optech P6-09", "optech P6-10", "optech P6-11", "optech P6-12",
            "netter 446", "netter 448", "netter 454", "netter 455"]
TBLSCOPE = ["grabb 86", "janis 76", "janis 77", "neligan V6-5", "neligan V6-7", "greens 7", "greens 8", "review_prs 17"]
FIGSKIP.update({
    "neligan5_6:V6-5:5.3": "arthroscopic views of an intra-articular distal radius fracture, not hand fracture content",
    "greens8:7:7.55": "single case of a volar avulsion of a middle phalanx base with FDP transection, no rule or classification to test",
    "greens8:8:8.28": "photograph of a commercial Digit Widget device for PIP contracture, no board-relevant content",
})
figrun.apply(86, NEW, UPD, K, ASSIGN)
# the Oct-5 NEW cards are rebuilt from NEW, so additions queued in UPD for them are folded into their NEW entries
def _fold():
    gm = _json2.load(open(f"{upd.PLANS}/ch086_guids.json"))
    for c in NEW:
        g = gm.get(upd.norm(c["t"]))
        if not g or g not in UPD: continue
        d = UPD.pop(g)
        for col, txt in d.get("add", {}).items():
            if txt[:60] not in (c.get(col) or ""): c[col] = (c[col] + "<br>" if c.get(col) else "") + txt
        c["tags"] = [t for t in dict.fromkeys(c.get("tags", []) + d.get("tags_add", [])) if t not in d.get("tags_rm", [])]
        assert not d.get("set") and not d.get("sub"), g
_fold()

# ---------------- last notes without an image, raw "<" in quoted sources, accepted similarity
_k("GEN_GS", "j", "Diagram (generated from Janis Ch. 76). Greenstick fracture, an incomplete fracture involving only one cortex.", "Gen_ch086_greenstick_fracture.png", 450, tags=[_GEN])
_A("GEN_GS", "Ue1FCi9lu+"); _A("G7_49", "IQj/tB9X9j"); _A("G3", "ie5h5OcfJP"); _A("G3", "FCFGjWa5uE")
_ex = {g: ASSIGN[g] for g in ("Ue1FCi9lu+", "IQj/tB9X9j", "ie5h5OcfJP", "FCFGjWa5uE")}
figrun.apply(86, NEW, UPD, K, _ex, strict=False)
for _c in NEW:
    for _f in "mgjnax":
        if _c.get(_f): _c[_f] = _re.sub(r"<(?=[\d ])", "&lt;", _c[_f])
for _d in UPD.values():
    for _f, _v in _d.get("add", {}).items(): _d["add"][_f] = _re.sub(r"<(?=[\d ])", "&lt;", _v)
DUP_OK += ["A Rolando fracture is a three-part intra-articular thumb metacarpal base fracture in a Y or T pattern."]
