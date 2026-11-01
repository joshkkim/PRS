import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Gap-check of the existing 91-note set against the tendon transfer, spasticity and functional muscle items of the ISE Hand tendon and tendon transfer deck (2010-2024) and the Hoppe in-service review: Hand tendons, Hand nerves", "Grabb ch 92 figures 92.1, 92.2, 92.3, 92.4, 92.6, 92.7, 92.9 extracted from the PDF"]
I = " [ASPS in-service rationale]"; H = " [Hoppe in-service review]"
XT = {}
BR = "!!PSU::Board.Recall::Hand"; NF = "!!PSU::Needs.Figure::Hand"
def F(n, cap, w=450): return f'Figure 92.{n}. {cap}<br><img src="GrabbSmith9_ch92_fig92.{n}.png" style="width: {w}px;">'
F1 = F(1, "Flexor carpi radialis tendon transfer set for radial nerve palsy.", 300)
F2 = F(2, "Extensor indicis proprius opponensplasty.", 500)
F3 = F(3, "Huber transfer of the abductor digiti minimi on its neurovascular pedicle.")
F4 = F(4, "Patient with ulnar nerve palsy. A, ring and small finger clawing. B, Froment sign.")
F6 = F(6, "Dynamic tenodesis for claw hand correction.", 300)
F7 = F(7, "Transfer of extensor carpi radialis tendon elongated with tendon graft to the radial lateral bands of the ring and small fingers.", 300)
F9 = F(9, "Insertion sites for tendon transfers to correct clawing: lateral band, bone, and A1 pulley.", 300)

NEW = [
dict(t="EPL rupture after a distal radius fracture presents on average {{c1::7 weeks}} after the injury.",
     x="attritional rupture from devascularization<br>range 2 weeks to 11 months<br>thumb retropulsion lost",
     a="Extensor pollicis longus (EPL) rupture is most commonly caused by late effects of distal radius fractures. Devascularization is the most likely cause leading to attritional rupture. Rupture can present 2 weeks to 11 months after fracture; the average is 7 weeks. Tendon transfer of the extensor indicis proprius to distal EPL stump is the first-line treatment."+I, tags=[BR]),
dict(t="Volkmann contracture with no functioning forearm flexor muscle is treated with debridement and a {{c1::free functioning muscle}} transfer.",
     x="gracilis: good strength and excursion match for the finger flexors<br>flexor pronator slide or tendon lengthening only when some muscle still functions",
     a="At this point, there is no functioning flexor muscle. The most appropriate management is thorough debridement of the volar forearm muscles and free functioning muscle transfer to restore extrinsic finger flexion. Flexor pronator slide or lengthening of the flexor tendons is only indicated when there is a contracture but still some functioning muscle.<br>A free gracilis muscle would provide a good strength and excursion match to the native finger flexors it would replace."+I, tags=[BR]),
dict(t="A functional gracilis transfer is inset at {{c1::the same tension}} it was under in the leg.",
     x="overstretched or slack fibers lose actin and myosin overlap and contract weakly",
     a="To optimize the outcome, the muscle should be inset at the same tension it was under in the leg. The physiologic basis for this technique is that muscle fibers function best at a particular length/tension relationship. Muscles are typically under ideal tension in their donor position."+I+"<br>Gracilis transfer should be inset under same amount of tension as in the leg"+H, tags=[BR]),
dict(t="A spastic clenched fist with palmar hygiene problems is opened with a {{c1::superficialis-to-profundus}} tendon transfer.",
     x="botulinum toxin to the flexors first",
     a="Flexor digitorum superficialis to flexor digitorum profundus tendon transfer is a useful treatment to open a nonfunctional hand due to severe spasticity.<br>The flexor digitorum profundus to superficialis transfer is used to treat flexor spastic contracture, typically with palmar hygiene issues, in a patient who still has some voluntary motor control."+I+"<br>Spastic clenched fist in TBI pts treated first by botox in flexors then muscle release of transfer of FDS to FDP"+H, tags=[BR]),
dict(t="Spiral oblique retinacular ligament reconstruction is used to treat {{c1::swan neck}} deformity.",
     x="links PIP and DIP extension with a free tendon graft",
     a="Spiral oblique retinacular ligament (SORL) reconstruction is used to address digital swan-neck deformity. The procedure is predicated on surgically recreating the proposed function of the oblique retinacular ligament (ORL); linking proximal interphalangeal (PIP) joint and distal interphalangeal (DIP) joint flexion and extension."+I, tags=[BR]),
dict(t="In an anesthetized patient, digital extensor continuity is tested by passive wrist {{c1::flexion}}, which should extend the MCP joints by tenodesis.",
     x="passive wrist extension flexes the fingers and tests the flexors",
     a="Passive flexion as demonstrated in the photograph demonstrates the effect of tenodesis. With passive wrist flexion, intact digital extensors should be put under tension and bring the metacarpophalangeal joints into extension. In an uninjured hand, when the wrist is passively flexed the fingers and thumb will extend. With wrist extension, the fingers are brought into flexion."+I, tags=[BR]),
dict(t="The Brand transfer for clawing must pass {{c1::volar}} to the deep transverse metacarpal ligament to have the correct vector of pull.",
     x="ECRL or ECRB lengthened with a tendon graft to the lateral bands",
     a="The Brand transfer uses the extensor carpi radialis longus or brevis as a donor motor to correct clawing of the fingers. A tendon graft is needed to bridge the gap to the transfer insertion on the lateral band at the proximal phalanx level. The transfer must pass volar to the deep transverse metacarpal ligament to have the correct vector of pull."+I, g=F7, tags=[BR]),
dict(t="In cerebral palsy with loss of wrist extension, the transfer of choice is {{c1::FCU to ECRB}}.", a="FCU to ECRB good for CP loss of wrist extension"+H, tags=[BR]),
dict(t="The most useful function to restore in tetraplegia is {{c1::elbow extension}}.", a="Elbow extension most useful in tetraplegia"+H, tags=[BR]),
dict(t="A supination deformity in tetraplegia is corrected by rerouting the {{c1::biceps}} tendon through the interosseous membrane.", a="Biceps tendon may be redirected through interosseous membrane to correct supination deformity in tetraplegia"+H, tags=[BR]),
]

UPD = {
 "qK8FjFbNUz": dict(add=dict(g=F1, a="The most appropriate muscle to transfer for restoration of wrist extension is the pronator teres."+I), tags_rm=[NF], tags_add=[BR]),
 "KSGEyrEaAx": dict(add=dict(g=F1, a="If present, the palmaris longus tendon is transferred to the extensor pollicis longus tendon to allow for thumb extension. The flexor carpi radialis is transferred to the extensor digitorum communis for finger extension. The pronator teres is transferred to the extensor carpi radialis brevis to add support for wrist extension."+I)),
 "JcoQypsYjn": dict(add=dict(a="The most appropriate muscle to transfer for restoration of finger extension is the flexor carpi ulnaris."+I+"<br>FCU most appropriate tendon transfer for restoration of finger extension"+H), tags_add=[BR]),
 "QES7qG7w43": dict(add=dict(g=F2), tags_rm=[NF]),
 "CA2n9SxluV": dict(add=dict(g=F3), tags_rm=[NF]),
 "9ZKxlSFsqJ": dict(add=dict(g=F4), tags_rm=[NF]),
 "6A6FjrMc2N": dict(add=dict(g=F4), tags_rm=[NF]),
 "/aSdDQI3QA": dict(add=dict(g=F6+"<br>"+F7), tags_rm=[NF]),
 "zUgZYPFsE0": dict(add=dict(g=F9), tags_rm=[NF]),
 "VVm6jzm07c": dict(add=dict(a="Extensor indicis proprius (EIP) transfer is the most common procedure for the treatment of chronic ruptures of the extensor pollicis longus (EPL) tendon. The EIP is the preferred tendon for the transfer because it has an appropriate direction and excursion."+I+"<br>EIP to EPL transfer for restoration of thumb extension following delayed presentation of EPL laceration"+H), tags_add=[BR]),
}
DUP_OK = []
NOTES = [
 "Gap-check only: the chapter already had 91 notes from Grabb. Ten facts were added from the in-service Hand tendon deck and the Hoppe review: EPL rupture timing, free functioning muscle transfer, spasticity and tetraplegia procedures, the tenodesis examination and the Brand transfer vector.",
 "Figures: seven Grabb ch 92 figures were extracted and placed on eight existing cards and one new card; seven cards lost their Needs.Figure tag.",
 "Still Needs.Figure::Hand: Rx9SLrcr/x Pulvertaft weave, gIVJXvqb5h Wartenberg sign, octIcYsMXt adductorplasty, m6fup9qAeg negative Bouvier test. Grabb ch 92 has no figure for them.",
 "Not carded: the flexor tendon items of the Hand tendon deck (zones, repair, rupture after repair, staged grafting, rehabilitation protocols, jersey finger types). They belong to the flexor tendon chapter, which has no card set yet.",
 "The cerebral palsy and tetraplegia cards rest on one-line Hoppe review notes only.",
]
