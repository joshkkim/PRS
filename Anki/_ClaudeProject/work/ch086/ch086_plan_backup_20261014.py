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
