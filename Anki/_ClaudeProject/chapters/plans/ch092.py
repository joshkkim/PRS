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

# =====================================================================================================
# 2026-10-19 update run under Card Instructions v15 (figure and table mandates). Everything above this line is the
# 2026-10-05 gap-check plan and is kept unchanged. Pass 1: Grabb 92, Janis 82, Green's 31, Review of PRS 20.
# =====================================================================================================
import re as _re, json as _json, figrun
SOURCES = SOURCES + [
 "Grabb ch92 (read in full, Tables 92.1 to 92.6 typed from the page images p3061-3085)",
 "Janis ch82 Tendon Transfers (read in full, Tables 82.1 and 82.2 typed from the page images p1186-1187)",
 "Michigan ch42, Tendon Transfers section (read in full)",
 "Green's ch31 Tendon Transfers for Median, Radial, and Ulnar Nerve Palsy (read in full; Tables 31.1, 31.4, 31.7, 31.8 typed from the page images)",
 "Review of PRS ch20 Tendon Injuries and Reconstruction (tendon transfer section read; Tables 20.1 and 20.2 typed from the page images)",
 "ISE Hand tendon and tendon transfer deck and ISE Hand nerves deck (isegap: transfer items handled)"]
G = " [Grabb Ch. 92]"; J = " [Janis Ch. 82]"; M = " [Michigan Ch. 42]"; GR = " [Green's Ch. 31]"; RP = " [Review of PRS Ch. 20]"
TJ, TM, TG, TR = upd.tag("janis", 82), upd.tag("michigan", 42), upd.tag("greens", 31), upd.tag("review", 20)
XT = dict(j=TJ, m=TM)
NR = "!!PSU::Needs.Review::Hand"

# ---------------- figure and table library
_TB = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
def _tbl(cap, head, rows, foot=""):
    h = ("<tr>" + "".join(f"<th>{c}</th>" for c in head) + "</tr>") if head else ""
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<b>{cap}</b><br>" + _TB + h + b + "</table>" + (f"<br>{foot}" if foot else "")
def _fig(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
K = {}
def _k(key, col, cap, file, w=450, tags=()): K[key] = (col, _fig(cap, file, w), file, list(tags))
def _t(key, col, html, ident, tags=()): K[key] = (col, html, ident, list(tags))
def B(s): return f"<b>{s}</b>"

# Grabb figures (92.1-92.4, 92.6, 92.7, 92.9 are already in the collection under their 2026-10-05 names)
_k("G1", "g", "Figure 92.1. Flexor carpi radialis tendon transfer set for radial nerve palsy.", "GrabbSmith9_ch92_fig92.1.png", 300)
_k("G2", "g", "Figure 92.2. Extensor indicis proprius opponensplasty.", "GrabbSmith9_ch92_fig92.2.png", 500)
_k("G3", "g", "Figure 92.3. Huber transfer of the abductor digiti minimi on its neurovascular pedicle.", "GrabbSmith9_ch92_fig92.3.png")
_k("G4", "g", "Figure 92.4. Patient with ulnar nerve palsy. A, ring and small finger clawing. B, Froment sign.", "GrabbSmith9_ch92_fig92.4.png")
_k("G5", "g", "Figure 92.5. Extensor carpi radialis brevis adductorplasty. Extensor carpi radialis brevis is extended with a free tendon graft and passed around the third metacarpal (as a pulley) before inserting into the adductor tubercle or adductor pollicis tendon.", "GrabbSmith9_ch092_fig92.5.png", 350)
_k("G6", "g", "Figure 92.6. Dynamic tenodesis for claw hand correction.", "GrabbSmith9_ch92_fig92.6.png", 300)
_k("G7", "g", "Figure 92.7. Transfer of extensor carpi radialis tendon elongated with tendon graft to the radial lateral bands of the ring and small fingers.", "GrabbSmith9_ch92_fig92.7.png", 300)
_k("G8", "g", "Figure 92.8. Brand extensor carpi radialis tendon transfer for ulnar nerve palsy. A, a free tendon graft is divided into four equal slips. B, the radial lateral bands are isolated. C, the slips are passed through the lumbrical canal of each finger. D, tension is set using a rolled towel to simulate a functional grasp position.", "GrabbSmith9_ch092_fig92.8.png", 500)
_k("G9", "g", "Figure 92.9. Insertion sites for tendon transfers to correct clawing: lateral band, bone, and A1 pulley.", "GrabbSmith9_ch92_fig92.9.png", 300)

# Green's ch31 figures (col 12)
def _g(n, cap, w=450): _k(f"R{n}", "a", f"Green's Figure 31.{n}. {cap}", f"Greens_ch031_fig31.{n}.png", w, tags=[TG])
_g(1, "A-D, Techniques of distal attachment of opponensplasty as described by Brand, Littler, Riordan, and Royle-Thompson. AdP, adductor pollicis; APB, abductor pollicis brevis; EPB, extensor pollicis brevis; EPL, extensor pollicis longus; FDS, flexor digitorum superficialis.", 350)
_g(2, "A patient with bilateral T1 neuropathy. A, before extensor indicis proprius (EIP) opponensplasty, lateral squeeze between the retroposed thumb and the side of the index finger. B, after EIP opponensplasty, thumb-to-index pulp pinch is possible.", 350)
_g(3, "Extensor indicis proprius (EIP) transfer, harvested with a 1 to 2 cm slip of extensor hood, passed around the ulnar border of the distal forearm and subcutaneously across the palm to the abductor pollicis brevis insertion.", 450)
_g(4, "Huber abductor digiti minimi (ADM) opponensplasty. The neurovascular structures enter the muscle proximally on its deep and radial aspect. The ADM is rotated 180 degrees on its long axis and passed subcutaneously to the area of the thumb MCP joint.", 500)
_g(5, "Camitz transfer. The palmaris longus is elongated with a strip of palmar aponeurosis and attached to the abductor pollicis brevis insertion.", 400)
_g(6, "A and B, long-standing carpal tunnel syndrome with thenar muscle atrophy and loss of abduction and opposition. A Camitz transfer at the same time as carpal tunnel release restored excellent thumb abduction.", 450)
_g(7, "High median and ulnar nerve injuries after an EIP opponensplasty and an ECRL to lateral band transfer: the thumb IP joint goes into marked flexion when pinching and opposing.", 350)
_g(8, "With hyperflexion of the interphalangeal joint, a moment for supination of the thumb occurs if the index finger contacts the thumb with power. Brand calls this the crank-handle effect.", 300)
_g(9, "Flexor pollicis longus (FPL) opponensplasty (Mangus). The distal FPL tenodeses the IP joint in 15 degrees of flexion, and the proximal FPL is passed around the flexor carpi ulnaris tendon to the thumb.", 500)
_g(10, "Makin's flexor pollicis longus (FPL) opponensplasty, passing the FPL through an oblique osteotomy of the proximal phalanx.", 500)
_g(11, "Oberlin's flexor pollicis longus (FPL) opponensplasty, passing the FPL through the MCP joint, which is then fused.", 500)
_g(12, "Extensor pollicis longus (EPL) opponensplasty. The transfer is passed around the ulnar border of the wrist, and the thumb MCP joint is fused.", 450)
_g(13, "If the thumb metacarpophalangeal joint is fused in flexion, the index finger exerts a powerful supinatory effect on it during pinch.", 300)
_g(14, "Extrinsic reconstruction using brachioradialis-to-flexor pollicis longus (A) and extensor carpi radialis longus-to-index finger profundus (B) transfers.", 400)
_g(16, "Omer's modification of Zancolli's capsulodesis of the metacarpophalangeal joint in static correction of claw-finger deformity.", 300)
_g(17, "A, Parkes static tenodesis uses tendon grafts to connect the flexor retinaculum to the radial lateral bands of the extensor apparatus of each finger, passing palmar to the deep transverse metacarpal ligament. B, Omer's modification.", 500)
_g(18, "Fowler's dynamic tenodesis to control claw-finger deformity.", 300)
_g(19, "Transfer of flexor digitorum superficialis (FDS) to correct claw deformity. The FDS is split into four tails that pass palmar to the deep transverse metacarpal ligament and are inserted onto either (A) the lateral band, (B) the proximal phalanx, or (C) the A1 or A2 pulley. D, extended lasso insertion using the A1 and A2a pulleys.", 500)
_g(20, "A, Dorsal route transfer of the extensor carpi radialis longus (ECRL) that is lengthened with a free graft. B, The wraparound technique for anastomosis of the ECRL and free graft. C, The slips are inserted into the radial lateral bands.", 500)
_g(21, "Flexor route transfer of extensor carpi radialis longus (ECRL) tendon for claw-hand correction, passed through the carpal tunnel and the lumbrical canals.", 500)
_g(22, "Transfer of the extensor carpi radialis brevis extended with a free tendon graft for thumb adduction.", 300)
_g(23, "Transfer of the flexor digitorum superficialis (FDS) to restore thumb adduction. This transfer will add power to key pinch but will weaken power grip.", 300)
_g(24, "Tendon transfer to improve index finger abduction. An accessory slip of the abductor pollicis longus (APL) is lengthened with a free tendon graft that is inserted into the tendon insertion of the first dorsal interosseous.", 300)
_g(25, "Split FPL tenodesis to stabilize the interphalangeal joint in a complete intrinsic minus hand.", 500)
_g(26, "Technique described by Rath. A radial slip of the FPL is passed under and folded back over the A1 pulley while the MCP joint is held in 30 degrees flexion.", 500)
_g(27, "Transfer of the ulnar half of the extensor digiti minimi (EDM) to correct persistent abduction of the little finger.", 350)
_g(28, "Tenodesis of the paralyzed ulnar-innervated profundus tendons of the ring and little fingers to the median-innervated flexor digitorum profundus of the middle finger to restore active distal interphalangeal joint flexion of the ring and little fingers.", 300)
_g(30, "Tenodesis effect: after loss of all finger extensors, a tight fist only with the wrist extended (A) and full finger extension only with the wrist flexed (B).", 400)
_g(31, "Incisions used in a flexor carpi ulnaris combination of transfers.", 250)
_g(32, "Pronator teres (PT)-to-extensor carpi radialis brevis (ECRB) transfer. It is vital to take a strip of periosteum in continuity with PT insertion to ensure adequate length for transfer.", 300)
_g(33, "Flexor carpi ulnaris (FCU)-to-extensor digitorum communis (EDC) transfer. FCU must be freed up extensively to create a direct line of pull from its origin to the new insertion into EDC tendons proximal to dorsal retinaculum.", 300)
_g(34, "Palmaris longus (PL) to rerouted extensor pollicis longus (EPL) transfer. By rerouting EPL out of dorsal retinaculum, the transfer creates a combination of abduction and extension force on the thumb.", 300)
_g(35, "Flexor carpi radialis (FCR)-to-extensor digitorum communis (EDC) transfer, with the EDC tendons transposed superficial to the dorsal retinaculum for a straight-line, end-to-end juncture.", 300)
_g(36, "Tendon transfer for radial nerve palsy through a single radial incision: PL to EPL, FCR to EDC and EDM, and PT to ECRB, each end-to-side with a Pulvertaft weave.", 450)
_g(37, "Calculation of time that must elapse before signs of recovery can be expected after fractures of the shaft of the humerus that cause axonotmesis of the radial nerve.", 300)
# Review of PRS ch20 figures (col 12)
def _r(n, cap, w=450): _k(f"P{n}", "a", f"Review of PRS Figure 20.{n}. {cap}", f"ReviewPRS_ch020_fig20.{n}.png", w, tags=[TR])
_r(1, "The anatomy of the flexor muscles: superficial to deep.", 400)
_r(2, "The anatomy of the flexor muscles: superficial to deep.", 450)
_r(3, "The anatomy of the flexor muscles: superficial to deep.", 450)
_r(4, "The flexor tendon pulley system for fingers and thumb.", 400)
_r(5, "All interossei act as prime flexors of the metacarpophalangeal joints because they pass palmar to the joint axis. Extensions into the lateral bands result in extension of the interphalangeal joints.", 350)
_r(6, "Insertions and relative positions of the flexor digitorum superficialis (FDS) and flexor digitorum profundus (FDP) tendons and vincula. Each of the FDS and FDP tendons has two vincula, one short and one long.", 400)
_r(7, "Division of the flexor tendons into five zones according to anatomical structures of the flexor tendons, presence of the synovial sheath, and the transverse carpal ligament.", 300)
_r(8, "The anatomy of the extensor muscles: superficial to deep.", 450)
_r(9, "The anatomy of the extensor muscles: superficial to deep.", 450)
_r(10, "The extensor mechanism of the fingers. Black arrows indicate pull of long extensor tendon; red arrows indicate pull of interosseous and lumbrical muscles; dots indicate axis of rotation of joints.", 450)
_r(11, "The zones of extensor tendon injuries.", 250)
_r(12, "Skin incision and the method of free tendon grafting to reconstruct the function of digital flexion. The junction is placed at either palm or distal forearm.", 300)

# ---------------- tables (typed from the page images, checked cell by cell)
_t("T1", "g", _tbl("Table 92.1. Relative force potential of donor and recipient muscles in the forearm.", ["Muscle", "Relative Force Potential"], [
    [B("Donor"), ""], ["Flexor carpi ulnaris (FCU)", "8.4"], ["Pronator teres (PT)", "6.9"], ["Extensor carpi ulnaris (ECU)", "5.6"], ["Flexor carpi radialis (FCR)", "5.1"],
    ["Extensor carpi radialis longus (ECRL)", "4.4"], ["Flexor digitorum superficialis, middle (FDS-M)", "4.3"], ["Brachioradialis (BR)", "3.0"],
    ["Flexor digitorum superficialis, ring (FDS-R)", "2.5"], ["Palmaris longus (PL)", "1.5"], ["Extensor indicis proprius (EIP)", "1.3"],
    [B("Recipient"), ""], ["Extensor carpi radialis brevis (ECRB)", "5.3"], ["Abductor pollicis longus (APL)", "3.9"], ["Flexor pollicis longus (FPL)", "3.4"],
    ["Extensor digitorum communis (EDC)", "2.3"], ["Extensor pollicis longus (EPL)", "1.6"], ["Abductor pollicis brevis (APB)", "1.4"], ["Extensor pollicis brevis (EPB)", "1.0"]]),
    "<b>Table 92.1.")
_t("T2", "g", _tbl("Table 92.2. Relative excursion potential of donor and recipient muscles in the forearm.", ["Muscle", "Relative Excursion Potential"], [
    [B("Donor"), ""], ["Brachioradialis (BR)", "4.4"], ["Extensor carpi radialis longus (ECRL)", "2.5"], ["Flexor digitorum superficialis, ring (FDS-R)", "2.0"],
    ["Flexor digitorum superficialis, middle (FDS-M)", "1.9"], ["Extensor indicis proprius (EIP)", "1.5"], ["Flexor carpi radialis (FCR)", "1.4"], ["Pronator teres (PT)", "1.4"],
    ["Palmaris longus (PL)", "1.4"], ["Extensor carpi ulnaris (ECU)", "1.2"], ["Flexor carpi ulnaris (FCU)", "1.1"],
    [B("Recipient"), ""], ["Extensor carpi radialis brevis (ECRB)", "1.6"], ["Extensor digitorum communis (EDC)", "1.6"], ["Flexor pollicis longus (FPL)", "1.6"],
    ["Extensor pollicis longus (EPL)", "1.5"], ["Abductor pollicis longus (APL)", "1.2"], ["Extensor pollicis brevis (EPB)", "1.2"], ["Abductor pollicis brevis (APB)", "1.0"]]),
    "<b>Table 92.2.")
_t("T3", "g", _tbl("Table 92.3. Functional reconstructive goals by injured nerve.", ["Injured Nerve", "Reconstructive Goals"], [
    [B("Radial"), ""], ["Low Radial", "Finger extension<br>Thumb extension"], ["High Radial", "Finger extension<br>Thumb extension<br>Wrist extension"],
    [B("Median"), ""], ["Low Median", "Thumb opposition"], ["High Median", "Thumb opposition<br>Thumb interphalangeal flexion<br>Index finger distal interphalangeal (DIP) flexion (± middle finger DIP flexion)"],
    [B("Ulnar"), ""], ["Low Ulnar", "Clawing<br>Key pinch (Thumb adduction ± index finger abduction)"], ["High Ulnar", "Clawing<br>Key pinch (Thumb adduction ± index finger abduction)<br>Ring and small finger DIP flexion"]]),
    "<b>Table 92.3.")
_t("T4", "g", _tbl("Table 92.4. Common sets of tendon transfers for radial nerve palsy.", ["Donor", "Recipient"], [
    [B("Jones Transfer"), ""], ["Pronator teres (PT)", "Extensor carpi radialis brevis (ECRB)<br>Extensor carpi radialis longus (ECRL)"],
    ["Flexor carpi ulnaris (FCU)", "Extensor digitorum communis to middle, ring, and small fingers (EDC—III-V)"],
    ["Flexor carpi radialis (FCR)", "EDC to index (II)<br>Extensor indicis proprius (EIP)<br>Extensor pollicis longus (EPL)"],
    [B("FCU Transfer"), ""], ["PT", "ECRB"], ["FCU", "EDC"], ["Palmaris longus (PL)", "EPL"],
    [B("FCR (Starr) Transfer"), ""], ["PT", "ECRB"], ["FCR", "EDC"], ["PL", "EPL"],
    [B("Superficialis (Boyes) Transfer"), ""], ["PT", "ECRB"], ["Flexor digitorum superficialis to middle (FDS-III)", "EDC"],
    ["Flexor digitorum superficialis to ring (FDS-IV)", "EIP<br>EPL"], ["FCR", "Abductor pollicis longus (APL)<br>Extensor pollicis brevis (EPB)"]]),
    "<b>Table 92.4.")
_t("T5", "g", _tbl("Table 92.5. Common sets of tendon transfers for median nerve palsy.", ["Donor", "Recipient"], [
    [B("Low Median Nerve"), ""], [B("Opponensplasties"), ""], ["Palmaris longus (Camitz)", "Abductor pollicis brevis (APB)"],
    ["Flexor digitorum superficialis (FDS) ring (Royle-Thompson/Bunnell)", "APB"], ["Extensor indicis proprius (EIP) (Zancolli, Burkhalter)", "APB"], ["Abductor digiti minimi (ADM) (Huber)", "APB"],
    [B("High Median Nerve"), ""], [B("Smith and Hastings"), ""], ["EIP", "APB"], ["Brachioradialis (BR)", "Flexor pollicis longus (FPL)"],
    ["Flexor digitorum profundus (FDP), ring and small", "FDP index and middle (side-to-side tenodesis)"],
    [B("Burkhalter"), ""], ["EIP", "APB"], ["BR", "FPL"], ["Extensor carpi radialis longus (ECRL)", "FDP index and middle"],
    [B("Boyes"), ""], ["Extensor carpi ulnaris (ECU) with graft", "Thumb proximal phalanx"], ["BR", "FDP index and middle"], ["ECRL or extensor carpi radialis brevis (ECRB)", "FPL"],
    [B("Brand"), ""], ["ECU with graft", "Thumb proximal phalanx"], ["FDP, ring and small", "FDP index and middle (side-to-side tenodesis)"], ["ECRL", "FPL"],
    ["Flexor carpi ulnaris (FCU)", "Split to flexor carpi radialis (FCR) and FCU to balance wrist"]]),
    "<b>Table 92.5.")
_t("T6", "g", _tbl("Table 92.6. Examples of dynamic tendon transfers for claw correction in ulnar nerve palsy.", ["Donor/Technique", "Description", "Comments"], [
    ["Dynamic tenodesis (Fowler, Tsuge)", "Free tendon graft attached to central extensor retinaculum and passed from dorsal to palmar, deep to deep transverse metacarpal ligaments (DTMLs), and inserted into lateral bands", "Tenodesis loosens with time"],
    ["Flexor digitorum superficialis (modified Stiles-Bunnell)", "Long finger flexor digitorum superficialis split into four slips, routed through lumbrical canal of each finger volar to the DTMLs, sutured to the lateral bands", "Alternative insertions include Phalanx (Burkhalter), Pulley (Riordan, Zancolli), and Interosseous insertion (Zancolli, Palande).<br>PIP extensor lag can occur in donor finger."],
    ["Extensor indicis proprius and extensor digiti minimi (Fowler)", "Extensor indicis proprius and extensor digiti minimi tendons are transferred to lateral bands", "May produce excessive tension in extensor mechanism (intrinsic plus deformity) and reverse metacarpal arch<br>Does not add grip strength"],
    ["Extensor carpi radialis brevis (Brand)", "Extensor carpi radialis brevis lengthened by free tendon graft (split into two/four tails); passed through intermetacarpal spaces, deep to DTMLs, and attached to lateral bands", "Uses tendon graft for length (adhesions)<br>Does not improve metacarpal arch or grip strength<br>Extensor carpi radialis longus (ECRL) can also be used."],
    ["ECRL (flexor route) (Brand)", "ECRL is used as the motor and brought around the forearm to the volar side with free tendon graft passed through the carpal tunnel and split for lateral band insertion", "Uses tendon graft for length (adhesions)<br>Requires extensive therapy Postoperatively<br>Possible crowding of carpal tunnel can occur."],
    ["Flexor carpi radialis (FCR; Riordan)", "FCR is augmented with free tendon graft brought dorsally around the forearm and then routed in similar fashion to dorsal Brand transfer", "Removes FCR, a strong wrist flexor"]]),
    "<b>Table 92.6.")
_JAB = "Abbreviations: <i>BR</i>, brachioradialis; <i>ECRB</i>, extensor carpi radialis brevis; <i>ECRL</i>, extensor carpi radialis longus; <i>ECU</i>, extensor carpi ulnaris; <i>EDC</i>, extensor digiti communis; <i>EDQ</i>, extensor digiti quinti; <i>EIP</i>, extensor indicis proprius; <i>EPL</i>, extensor pollicis longus; <i>FCR</i>, flexor carpi radialis; <i>FCU</i>, flexor carpi ulnaris; <i>FDP</i>, flexor digitorum profundus; <i>FDS</i>, flexor digitorum superficialis; <i>FPL</i>, flexor pollicis longus; <i>PL</i>, palmaris longus; <i>PQ</i>, pronator quadratus; <i>PT</i>, pronator teres."
_t("J1", "j", _tbl("Table 82.1. Relative excursion potential of muscle-tendon units.", ["Muscle-tendon units", "Relative excursion"], [
    ["PQ", "1.0"], ["PT", "1.6"], ["FPL, EPL, FCU", "1.9"], ["EDQ, EDC, PL, ECU, FCR, ECRB, EIP", "2.2"], ["FDP, FDS", "2.8"], ["ECRL", "3.3"], ["BR", "5.2"]],
    _JAB + "<br>(Data from Lieber RL, Jacobson MD, Fazeli BM, et al. Architecture of selected muscles of the arm and forearm: anatomy and implications for tendon transfer. J Hand Surg Am 1992; 17:787-798.)"),
    "<b>Table 82.1.", tags=[TJ])
_t("J2", "j", _tbl("Table 82.2. Relative force potential of muscle-tendon units.", ["Muscle-tendon units", "Relative excursion"], [
    ["EDQ, EIP, PL", "1.0"], ["EDC, EPL", "1.5"], ["ECRL, BR", "2.2"], ["FDP, FPL, PQ, FCR", "3.1"], ["ECRB, ECU, FDS", "4.0"], ["FCU", "5.3"], ["PT", "6.4"]],
    _JAB + "<br>(Data from Sammer DM, Chung KC. Tendon transfers: Part I. Principles of transfer and transfers for radial nerve palsy. Plast Reconstr Surg 2009; 123:169e-177e.)"),
    "<b>Table 82.2.", tags=[TJ])
_a = "<sup>a</sup>"
_t("RT1", "a", _tbl("Green's Table 31.1. Resting muscle-fiber lengths and tension fractions of muscles with functions commonly restored with tendon transfers and potential transfer motors.",
    ["", "Resting Muscle-Fiber Length (cm)", "Tension Fraction (%)"], [
    [B("Radial Nerve Palsy"), "", ""], ["Brachioradialis", "16.1 (10.9-21.3)", "2.4"], ["Extensor carpi radialis brevis" + _a, "6.1", "4.2"], ["Extensor carpi radialis longus", "9.3", "3.5"],
    ["Extensor carpi ulnaris", "4.5", "4.5"], ["Extensor digitorum communis" + _a, "5.5-6.0", "0.9-1.7"], ["Extensor indicis proprius", "5.5", "1.0"], ["Extensor digiti minimi", "5.9", "1.0"],
    ["Extensor pollicis longus" + _a, "5.7", "1.3"], ["Extensor pollicis brevis", "4.3", "0.8"], ["Abductor pollicis longus", "4.6", "3.1"],
    [B("Median"), "", ""], [B("<i>Intrinsic (Paralyzed in Low and High Palsy)</i>"), "", ""], ["Abductor pollicis brevis" + _a, "3.7", "1.1"], ["Flexor pollicis brevis" + _a, "3.6", "1.3"], ["Opponens pollicis" + _a, "2.4", "1.9"],
    [B("<i>Extrinsic (Paralyzed in High Palsy)</i>"), "", ""], ["Pronator teres", "5.1", "5.5"], ["Palmaris longus", "5.0", "1.2"], ["Flexor carpi radialis" + _a, "5.2", "4.1"], ["Flexor pollicis longus" + _a, "5.9", "2.7"],
    ["Flexor digitorum profundus, index" + _a, "6.6", "2.7"], ["Flexor digitorum profundus, middle" + _a, "6.6", "3.4"], ["Flexor digitorum superficialis, middle", "7.0", "3.4"], ["Flexor digitorum superficialis, ring", "7.3", "3.0"],
    [B("Ulnar"), "", ""], [B("<i>Intrinsic (Paralyzed in Low and High Palsy)</i>"), "", ""], ["Adductor pollicis brevis" + _a, "3.6", "3.0"], ["First dorsal interosseous" + _a, "2.5", "3.2"],
    ["Second and fourth dorsal interossei (combined)" + _a, "1.5", "6.2"], ["First and third palmar interossei (combined)" + _a, "1.6", "3.5"], ["Abductor digiti minimi" + _a, "4.0", "1.4"], ["Ring and little finger lumbricals (combined)", "5.5", "0.2"],
    [B("<i>Extrinsic (Paralyzed in High Palsy)</i>"), "", ""], ["Flexor carpi ulnaris", "4.2", "6.7"], ["Flexor digitorum profundus (ring)", "6.8", "3.0"], ["Flexor digitorum profundus (little)", "6.2", "2.8"]],
    _a + "Muscles with functions that are commonly restored with tendon transfers.<br>From Brand PW, Beach RB, Thompson DE. Relative tension and potential excursion of muscles in the forearm and hand. J Hand Surg. 1981;6(3):209-219."),
    "<b>Green's Table 31.1.", tags=[TG])
_t("RT4", "a", _tbl("Green's Table 31.4. Summary of possible opponensplasties.", ["Motor", "Pulley", "Reference"], [
    ["Ring FDS", "Angle between flexor retinaculum and palmar aponeurosis<br>FCU tendon<br>FCU loop<br>FCU/ECU sling", "Jacobs and Thompson<sup>51</sup>; Thompson<sup>33</sup><br>Beasley<sup>2</sup>; Littler<sup>93</sup><br>Bunnell<sup>32</sup>; Jensen<sup>24</sup><br>Sakellarides<sup>58</sup>"],
    ["", "Flexor retinaculum window", "Bohr<sup>59</sup>; Michelinakis and Vourexakis<sup>60</sup>; Snow and Fink<sup>61</sup>"],
    ["", "Guyon canal", "Anderson et al.<sup>54</sup>; Brand<sup>62</sup>; Palande<sup>63</sup>"],
    ["EIP", "Ulnar border of wrist/forearm", "Aguirre and Caplan<sup>35</sup>; Anderson et al.<sup>44</sup>; Anderson et al.<sup>54</sup>; Burkhalter et al.<sup>45</sup>"],
    ["ADM", "None", "Huber<sup>29</sup>; Littler and Cooley<sup>68</sup>; Nicolaysen<sup>30</sup>; Wissinger and Singsen<sup>72</sup>"],
    ["PL", "None", "Braun<sup>74</sup>; Camitz<sup>31</sup>; Foucher et al.<sup>25</sup>; Littler and Li<sup>23</sup>; Terrono et al.<sup>75</sup>"],
    ["", "Window in flexor retinaculum", "MacDougal<sup>76</sup>"], ["", "Near pisiform", "Bunnell<sup>4</sup>"],
    ["ECU", "Ulnar border of wrist/forearm", "Kessler<sup>77</sup>; Ney<sup>28</sup>; Phalen and Miller<sup>48</sup>; Wood and Adams<sup>78</sup>"],
    ["ECRL", "Ulnar border of wrist/forearm", "Baek et al.<sup>80</sup>; Henderson<sup>79</sup>; Kaplan and Singer<sup>97</sup>"],
    ["EDM", "Ulnar border of wrist/forearm", "Schneider<sup>82</sup>"],
    ["EPL", "Ulnar border of wrist/forearm", "Riley et al.<sup>86</sup>"], ["", "Intraosseous membrane", "Gerard et al.<sup>89</sup>; Mennen<sup>88</sup>; Moutet et al.<sup>87</sup>"],
    ["FPL", "Thumb proximal phalanx/MCP joint", "Makin<sup>84</sup>; Oberlin and Alnot<sup>85</sup>"]]),
    "<b>Green's Table 31.4.", tags=[TG])
_GAB7 = "<i>APB</i>, Abductor pollicis brevis; <i>APL</i>, abductor pollicis longus; <i>BR</i>, brachioradialis; <i>ECRB</i>, extensor carpi radialis brevis; <i>ECRL</i>, extensor carpi radialis longus; <i>EDM</i>, extensor digiti minimi; <i>EIP</i>, extensor indicis proprius; <i>EPB</i>, extensor pollicis brevis; <i>EPL</i>, extensor pollicis longus; <i>FCR</i>, flexor carpi radialis; <i>FDS</i>, flexor digitorum superficialis; <i>IP</i>, interphalangeal; <i>MCP</i>, metacarpophalangeal; <i>PL</i>, palmaris longus."
_t("RT7", "a", _tbl("Green's Table 31.7. Combined low (distal) median and ulnar palsy.", ["Needed Function", "Preferred Transfer", "Alternative Transfer"], [
    ["Thumb adduction—key pinch", "ECRB with free tendon graft between third and fourth metacarpals to abductor tubercle of thumb (APB tendon)", "FDS (long) to abductor tubercle of the thumb with palmar fascia and flexor tendons as pulleys"],
    ["Thumb abduction—opposition", "EIP around pisiform pulley through thenar muscle tunnel to APB tendon insertion and EPL tendon", "PL to APB tendon insertion<br>or<br>FDS (ring) to APB tendon"],
    ["Thumb–index tip pinch", "APL slip with free tendon graft to first dorsal interosseous tendon and arthrodesis of thumb MCP joint", "EPB or PL to first dorsal interosseous tendon (if thumb MCP joint has been arthrodesed)"],
    ["Metacarpal (palmar) transverse arch and adduction for little finger", "EDM tendon split and ulnar half-passed palmar to deep transverse metacarpal ligament to radial collateral ligament of MCP joint of little finger or A2 pulley of flexor sheath", "FDS (little) to deep transverse metacarpal ligament between fourth and fifth metacarpal<br>or<br>FDS (long or ring) combined as single transfer for thumb adduction and metacarpal arch"],
    ["Power flexion for proximal phalanges and integration of MCP and IP motion (clawed fingers)", "ECRL or BR to all four fingers using four-tailed free tendon graft and flexor sheath insertion (A2 pulley) or lateral bands of dorsal apparatus", "FCR (if wrist flexion contracture) with four-tailed free tendon graft to either flexor sheath (A2 pulley) or dorsal apparatus"],
    ["Radial and ulnar palmar sensibility", "Superficial radial nerve translocation or cutaneous neurovascular island", "Cross-finger index-to-thumb fillet flap (superficial radial nerve)"]], _GAB7),
    "<b>Green's Table 31.7.", tags=[TG])
_GAB8 = "<i>APB</i>, Abductor pollicis brevis; <i>APL</i>, abductor pollicis longus; <i>BR</i>, brachioradialis; <i>ECRB</i>, extensor carpi radialis brevis; <i>ECRL</i>, extensor carpi radialis longus; <i>ECU</i>, extensor carpi ulnaris; <i>EDC</i>, extensor digitorum communis; <i>EDM</i>, extensor digiti minimi; <i>EIP</i>, extensor indicis proprius; <i>EPB</i>, extensor pollicis brevis; <i>EPL</i>, extensor pollicis longus; <i>FCR</i>, flexor carpi radialis; <i>FCU</i>, flexor carpi ulnaris; <i>FDP</i>, flexor digitorum profundus; <i>FPL</i>, flexor pollicis longus; <i>IP</i>, interphalangeal; <i>MCP</i>, metacarpophalangeal; <i>PIP</i>, proximal interphalangeal; <i>PL</i>, palmaris longus."
_t("RT8", "a", _tbl("Green's Table 31.8. Combined high (distal) median and ulnar palsy.", ["Needed Function", "Preferred Transfer", "Alternative Transfer"], [
    ["Thumb adduction—key pinch (AP)", "ECRB with free tendon graft between third and fourth metacarpals to abductor tubercle of thumb", "BR or EIP with free tendon graft between third and fourth metacarpals to abductor tubercle of thumb (APB tendon)"],
    ["Thumb flexion (IP joint)", "BR to FPL in forearm", "Tenodesis of FPL distal to MCP joint of thumb"],
    ["Thumb abduction—opposition (APB)", "EIP around pisiform pulley to insertion of APB <i>plus</i> EPL tendons", "EPL or ECU with graft around pisiform pulley to APB tendon (thumb MCP joint is fused and no active motion at IP joint)"],
    ["Thumb–index (or long) pinch (tip pinch)", "Arthrodesis of thumb MCP joint and APL slip with free tendon graft to first dorsal interosseous tendon", "EPB or PL to dorsal interosseous tendon <i>and</i> fusion of thumb MCP joint"],
    ["Finger flexion (FDP)", "ECRL to all four tendons of FDP with possible tenodesis of distal IP of ulnar three fingers", "Biceps brachii extended with FCR tendon to tendons of FDP"],
    ["Clawed fingers—power for flexion of proximal phalanx <i>and</i> integration of MCP and IP motion", "Tenodesis of all four digits with free tendon grafts, which run either (a) from the extensor retinaculum to lateral bands of extensor apparatus, passing volar to deep transverse metacarpal ligaments or (b) from the deep transverse metacarpal ligaments to the extensor apparatus", "Capsulodesis of MCP volar capsule<br><i>or</i><br>Arthrodesis of PIP joints<br><i>or</i><br>Arthrodesis of MCP joints"],
    ["Metacarpal (palmar) arch and adduction for little finger", "EDM to deep transverse metacarpal ligament 2 (EDC of little finger must be active)", "EDM to radial lateral bands (extensor hood) of ring and little fingers (Fowler-Bunnell)"],
    ["Wrist flexion", "", "ECU to insertion of FCU"],
    ["Radial and ulnar volar sensibility", "Superficial radial-innervated index fillet flap to palm<br><i>or</i><br>First dorsal-metacarpal artery neurovascular island", "Superficial radial nerve translocation<br><i>or</i><br>Free vascularized nerve graft"]], _GAB8),
    "<b>Green's Table 31.8.", tags=[TG])
_t("PT1", "a", _tbl("Review of PRS Table 20.1. Tendon transfers for radial nerve palsy.", ["Standard FCU Transfer", "FCR Transfer", "Boyes Superficialis Transfer"], [
    ["PT to ECRB", "PT to ECRB", "PT to ECRB"], ["FCU to EDC", "FCR to EDC", "FDS of ring finger to EDC middle, ring, and small fingers"],
    ["PL to EPL", "PL to EPL", "FDS middle finger to EIP and EPL"], ["", "", "FCR to APL and EPB"]],
    "<i>APL</i>, abductor pollicis longus; <i>ECRB</i>, extensor carpi radialis brevis; <i>EDC</i>, extensor digitorum communis; <i>EIP</i>, extensor indicis proprius; <i>EPB</i>, extensor pollicis brevis; <i>EPL</i>, extensor pollicis longus; <i>FCR</i>, flexor carpi radialis; <i>FCU</i>, flexor carpi ulnaris; <i>FDS</i>, flexor digitorum superficialis; <i>PL</i>, palmaris longus; <i>PT</i>, pronator teres."),
    "<b>Review of PRS Table 20.1.", tags=[TR])
_t("PT2", "a", _tbl("Review of PRS Table 20.2. Classifications of thumb-in-palm deformity.", ["Type", "Description", "Involved Elements"], [
    ["1", "Simple metacarpal adduction contracture", "Spastic adductor and 1st dorsal interosseous"],
    ["2", "Metacarpal adduction contracture with MP flexion deformity", "Spastic adductor, 1st dorsal interosseous, FPB"],
    ["3", "Metacarpal adduction contracture with MP hyperextension/instability", "Spastic adductor, 1st dorsal interosseous, EPB"],
    ["4", "Metacarpal adduction contracture, MP and IP flexion deformities", "Spastic adductor, 1st dorsal interosseous, FPL"]],
    "<i>EPB</i>, extensor pollicis brevis; <i>FPB</i>, flexor pollicis brevis; <i>FPL</i>, flexor pollicis longus; <i>IP</i>, interphalangeal; <i>MP</i>, metacarpophalangeal."),
    "<b>Review of PRS Table 20.2.", tags=[TR])

# ---------------- NEW cards (2026-10-19), each with its source sentence; figures appended after it, most relevant first
def _N(t, figs=(), x="", m="", g="", j="", a="", tags=()):
    c = dict(t=t, x=x, m=m, g=g, j=j, a=a, n="", tags=list(tags))
    if GR.strip() in a: c["tags"].append(TG)
    if RP.strip() in a: c["tags"].append(TR)
    for key in figs:
        col, htm, ident, ft = K[key]
        c[col] = (c[col] + "<br>" if c[col] else "") + htm
        c["tags"] += [tg for tg in ft if tg not in c["tags"]]
    c["tags"] = list(dict.fromkeys(c["tags"]))
    NEW.append(c)
IS = I   # " [ASPS in-service rationale]"

# --- radial nerve palsy
_N("The PT to ECRB transfer needs a strip of {{c1::periosteum}} taken with the PT insertion to gain enough length.", ["R32", "R36", "G1", "T4"],
   x="periosteal strip alone may be too weak: reinforce the juncture with a strip of ECRL tendon graft",
   g="Common examples are traumatic avulsions where tendon length is lost or with the PT to ECRB tendon transfer, which requires an extension of periosteum to create sufficient PT length." + G,
   a="It is vital that the PT tendon be elongated by freeing up its insertion with an attached long strip of periosteum. This ensures that it has sufficient length to create a strong tendon juncture." + GR + "<br>I believe the periosteal strip aids weaving of PT into ECRB but has insufficient strength for the pull of the transfer, such that it is imperative that tendon (not just periosteum) be woven into the tendon. If this cannot be achieved, then I believe a graft is mandatory." + GR)
_N("PT is woven into ECRB rather than ECRL because ECRB inserts more {{c1::centrally}} on the {{c2::third}} metacarpal.", ["R32", "G1", "T4", "PT1"],
   x="ECRL: strong radial deviator",
   g="Although there are many variations in how to reconstruct finger and thumb extension in radial nerve palsy, the many described sets of radial nerve tendon transfers all utilize the pronator teres for wrist extension, with typical attachment to ECRB given its more central insertion onto the third metacarpal." + G,
   a="Suture only into the ECRB—do not include the ECRL—just distal to the musculotendinous junction." + GR + "<br>This condition is likely to be aggravated further if the PT is inserted into the ECRL, which is a strong radial deviator." + GR)
_N("In PIN palsy, FCU should not be transferred because it is the only remaining {{c1::ulnar deviator}} of the wrist.", ["R33", "R35", "G1", "T4"],
   x="PIN palsy: strong ECRL intact, FCU harvest worsens radial deviation<br>PIN palsy finger extension: FCR to EDC<br>PIN palsy: no PT to ECRB needed",
   a="Removing the FCU (an important wrist flexor and the only remaining ulnar deviator after radial nerve injury) from the wrist may contribute to radial deviation of the hand." + GR + "<br>Radial deviation is particularly severe in patients with PIN palsy who have a normally functioning, strong ECRL; removal of the FCU of these patients can seriously aggravate the radial deviation problem." + GR + "<br>For a patient with PIN palsy, the PT transfer is unnecessary to restore wrist extension. In addition, an isolated PIN palsy provides perhaps the most compelling indication for the FCR transfer." + GR)
_N("FCU is a poor finger extensor donor because its excursion is too {{c1::short}} and it is the prime {{c2::ulnar stabilizer}} of the wrist.", ["R33", "T1", "T2", "T4", "RT1"],
   x="FCU harvest also loses the dart thrower's motion of flexion with ulnar deviation<br>no measured loss of power grip with the FCU set",
   g="Proponents of the FCR to EDC tendon transfer argue that use of the FCU tendon eliminates the stronger of the two wrist flexors as well as the dart thrower's motion of flexion with ulnar deviation, a wrist motion which is more frequently used than flexion with radial deviation." + G,
   a="Brand's biomechanical and clinical studies that led him to believe that the FCU should not be used as a tendon transfer for two reasons: (1) the FCU is too strong and its excursion is too short for transfer to the finger extensors, and (2) its function as the prime ulnar stabilizer of the wrist is too important to sacrifice." + GR + "<br>Among the disadvantages are loss of flexor carpi ulnaris (FCU) as an important ulnar wrist stabilizer and weakness in flexion/ulnar deviation, which is a very important wrist motion. Additionally, the short excursion of FCU is inadequate to fully extend the fingers when transferred to extensor digitorum communis (EDC)." + IS,
   tags=[BR])
_N("Using FDS rather than a wrist flexor to drive the EDC removes the need for wrist {{c1::tenodesis}} to achieve full digit extension.", ["R30", "T2", "T4", "PT1"],
   g="The use of an FDS tendon to drive digit extension better balances the excursion lengths of the donor and recipient tendons and eliminates the need for wrist tenodesis for full digit extension." + G,
   a="Because the amplitude of the wrist flexors is only ∼33 mm and the amplitude of the finger extensors is 50 mm, full active extension of the fingers with an FCU or FCR transfer can be achieved only by simultaneous flexion of the wrist, relying on the tenodesis effect of the transfer." + GR)
_N("In the PL to EPL transfer, EPL is rerouted {{c1::radial}} to Lister tubercle, giving a combined {{c2::abduction}} and extension force.", ["R34", "R36", "G1", "T4"],
   j="Transpose EPL radial to Lister's tubercle and direct volarly" + J,
   a="By rerouting EPL out of dorsal retinaculum, the transfer creates a combination of abduction and extension force on the thumb." + GR)
_N("Low radial nerve palsy gives more radial wrist deviation than a high palsy because the {{c1::ECRL}} acts unopposed.", ["R32", "T3"],
   m="Low radial nerve injury: Greater radial wrist deviation than higher level injury due to unopposed ECRL function with loss of other extensors" + M)
_N("After radial nerve injury, the first muscle to be reinnervated is the {{c1::brachioradialis}} and the last is the {{c2::EIP}}.", ["R37", "P9"],
   a="The order of reinnervation of the radial-innervated muscles is most commonly brachioradialis, extensor carpi radialis longus, supinator, extensor carpi radialis brevis, extensor digitorum communis, extensor carpi ulnaris, extensor digiti quinti, abductor pollicis longus, extensor pollicis longus, extensor pollicis brevis, and extensor indicis proprius." + IS,
   tags=[BR])
_N("Expected days to nerve recovery equal the distance from injury to muscle in millimeters plus {{c1::30}}.", ["R37"],
   j="Measure distance from point of injury to muscle in millimeters. Distance in millimeters plus 30 provides the number of days in the expected recovery period" + J,
   a="The work of Seddon regarding nerve regeneration after axonotmesis suggests nerve-fiber regeneration occurs at the rate of approximately 1 mm/day following a latent period of 30 days." + GR)
_N("A radial palsy with a closed humeral shaft fracture treated nonoperatively is explored only after {{c1::4 to 5 months}} without recovery.", ["R37"],
   x="most recover spontaneously<br>exploration at 6 to 12 weeks is too early",
   a="Therefore, if the decision is to treat the fracture nonoperatively, it is logical to wait 4 to 5 months before proceeding with exploration if there is no return of nerve function." + GR + "<br>Studies from major trauma centers, where a consecutive series of patients with humeral shaft fractures complicated by radial nerve palsy are studied, find that most regain radial nerve function spontaneously and agree that nonoperative management is the treatment of choice." + GR)
_N("When a humeral shaft fracture with radial nerve palsy needs plate fixation, the nerve should be {{c1::explored}} during the procedure.", ["R37"],
   a="If the surgeon feels that the fracture characteristics make operative fixation preferable, then the nonfunctioning radial nerve should be explored at the same time." + GR + "<br>If, however, the fracture requires plate fixation, the radial nerve should be identified and examined during the procedure." + GR)
_N("Tendon transfers for radial nerve palsy are the most {{c1::predictable}} tendon transfers in the upper extremity.", ["R36", "G1"],
   a="Tendon transfers to restore function in radial nerve palsy are the best and the most predictable in the upper extremity." + GR)
_N("Early radial palsy transfers without nerve repair are advised for a nerve defect over {{c1::4 cm}}, extensive scarring, or skin loss over the nerve.", ["R36"],
   a="He advised ignoring the nerve and proceeding directly to the tendon transfers if there was a nerve defect of more than 4 cm, a large wound or extensive scarring, or skin loss over the nerve." + GR)
_N("Extensor tendon transfers are set slightly too {{c1::tight::tight/loose}} because the extensors stretch over time.", ["R36", "R32"],
   a="Generally, one should err on the side of suturing extensor tendon transfers too tight rather than too loose because the extensors tend to stretch over time." + GR + "<br>The power of the transferred muscle tendon is typically downgraded one level after the transfer procedure; therefore, place the transferred tendon at slightly greater resting tension than that in the donor site" + RP)

# --- median nerve palsy
_N("The Camitz transfer restores palmar {{c1::abduction}} rather than true opposition because it has no pulley.", ["R5", "R6", "T5", "RT4"],
   g="The Camitz transfer also does not produce a true opposition vector; however, it can place the thumb well in palmar abduction and, thus, is still a good candidate for a donor." + G,
   a="The procedure restores palmar abduction rather than opposition, but it can be performed under regional anesthesia at the same time as carpal tunnel release." + GR + "<br>The Camitz procedure does not classically employ a pulley and thus is less effective in providing true opposition." + GR)
_N("The Camitz transfer is avoided after traumatic median nerve injury at the wrist because the {{c1::palmaris longus}} and overlying skin are usually damaged.", ["R5", "T5"],
   g="Its disadvantages are poor donor muscle strength and a high risk of simultaneous injury with the median nerve in mechanisms of sharp laceration." + G,
   a="This transfer is not recommended for traumatic median nerve injuries at the wrist because the PL, which lies directly over the median nerve, and the overlying skin are usually scarred and damaged." + GR)
_N("During Camitz harvest, the palmar cutaneous branch of the median nerve lies just {{c1::radial::radial/ulnar}} to the PL tendon.", ["R5"],
   a="Care needs to be taken to identify and avoid injury to the palmar cutaneous branch of the median nerve, which lies just radial to the PL tendon." + GR)
_N("Ring FDS opponensplasty is not an option in a {{c1::high median}} nerve palsy or after FDS laceration.", ["R1", "T5", "RT4"],
   g="The FDS ring finger opponensplasty is another popular thumb opposition transfer; however, it is not an option in a high median nerve palsy or if the FDS tendon has been lacerated (such as a spaghetti wrist injury)." + G,
   j="FDS ring finger: Loop around FCU as pulley. Unavailable in high median nerve injury" + J)
_N("Ring FDS opponensplasty is contraindicated in combined low median and high ulnar palsy, where ring FDS is the only remaining ring finger {{c1::flexor}}.", ["R1", "RT7"],
   x="low median and low ulnar palsy: ring FDS is needed to correct clawing",
   a="Bunnell transfer: ring-finger FDS to APB. Contraindicated if concomitant injury to FDS, combined low median/high ulnar nerve palsy (ring-finger FDS is only remaining ring-finger flexor), or low median/low ulnar nerve palsy (ring-finger FDS needed to correct clawing)" + RP)
_N("Extrinsic opponensplasties pass around a fixed pulley near the {{c1::pisiform}} so the transfer runs across the palm parallel to the APB.", ["R1", "R3", "RT4"],
   a="Because true thumb opposition is restored best by transfers that run subcutaneously across the palm, parallel to the APB muscle, all extrinsic opponensplasties should pass around a stout fixed pulley in the region of the pisiform on the ulnar border of the wrist." + GR)
_N("A superficialis opponensplasty looped around the FCU tendon loses efficiency because the pulley migrates {{c1::proximally}}.", ["R1", "RT4"],
   a="Passing the superficialis tendon around the FCU tendon in the distal forearm was a popular and simple pulley design, but this technique has fallen out of favor because the pulley is not fixed and migrates proximally. Thus the transfer gradually adopts an increasingly longitudinal line of action and becomes less efficient with time." + GR)
_N("An opponensplasty pulley at the FCU maximizes palmar {{c1::abduction}}, whereas Guyon canal brings the thumb tip closest to the {{c2::little finger}}.", ["R1", "RT4"],
   a="Use of the FCU tendon or an FCU loop maximizes palmar abduction, whereas use of a Guyon canal, or the angle created by the distal edge of the flexor retinaculum and the ulnar border of the palmar aponeurosis, produces the closest approximation of the thumb tip to the little finger." + GR)
_N("In EIP opponensplasty, the tendon is routed around the {{c1::ulnar border of the wrist}} to create the opposition vector.", ["G2", "R3", "T5", "RT4"],
   g="EIP is routed around the ulnar side of the wrist to create the thumb palmar abduction/opposition vector." + G,
   j="EIP: Tunnel subcutaneously around ulnar side of hand, across palm at level of pisiform. Radial innervation, so generally available" + J)
_N("The EIP opponensplasty is passed superficial to the FCU, because routing it beneath the FCU can compress the {{c1::ulnar nerve}}.", ["R3", "G2"],
   a="The extensor indicis tendon is passed through this tunnel, running superficial to the EDC and FCU tendons. Inadvertently passing it beneath the FCU tendon may later result in compression of the ulnar nerve." + GR)
_N("EIP opponensplasty is increasingly preferred over the FDS transfer in low median palsy because it does not weaken {{c1::grip}}.", ["R3", "G2", "T5"],
   a="It has become increasingly preferable to the superficialis transfer in low median nerve palsies because it does not weaken grip and causes little, if any, functional disability." + GR)
_N("In the Huber transfer, the ADM is turned {{c1::180 degrees}} on its long axis, like the page of a book, to protect its pedicle.", ["R4", "G3", "T5"],
   a="The ADM muscle is then turned through 180 degrees on its long axis to reduce the tension on its neurovascular bundle (as if turning the page of a book), passed through the subcutaneous tunnel, and attached to the APB insertion." + GR)
_N("Brachioradialis must be freed from fascia over the distal {{c1::two-thirds}} of the forearm to gain 30 mm of excursion for a BR to FPL transfer.", ["R14", "T2", "RT1"],
   a="To achieve 30-mm excursion, the BR muscle must be freed of all soft tissue and fascial attachments throughout the distal two-thirds of the forearm." + GR)
_N("A BR to FPL transfer gives stronger thumb flexion with the elbow {{c1::extended::extended/flexed}}.", ["R14"],
   x="BR prime function: elbow flexion",
   a="Because the prime function of the BR is elbow flexion, its usefulness as a transfer depends on elbow position. When the elbow is extended, reasonably powerful thumb flexion is usually provided, but thumb flexion is much weaker when the elbow is flexed." + GR)
_N("In high median palsy, FCU should not be used for opposition because it is the only functioning {{c1::wrist flexor}}.", ["R3", "RT4"],
   a="Although strong opposition can be restored with the FCU, which may be elongated with a paralyzed superficialis tendon, this is not advised because it eliminates the only functioning wrist flexor." + GR)
_N("A high median palsy patient who substitutes forearm {{c1::pronation}} to pick up objects should be considered for an opposition transfer.", ["R2", "R3"],
   a="In a high median nerve injury, the surgeon should consider performing an opposition transfer if forearm pronation is used as a substitute motion." + GR)
_N("After high median palsy, hyperextensible PIP joints can develop {{c1::swan neck}} deformities from unopposed intrinsic action.", ["P10", "P6"],
   a="Swan neck deformities can develop in patients with hyperextensible PIP joints after high median paralysis due to unopposed intrinsic action on the PIP joint with paralysis of the FDS and median lumbricals." + GR)

# --- ulnar nerve palsy
_N("Ulnar nerve palsy causes a {{c1::75-80%}} loss of power pinch.", ["G5", "R22", "G4"],
   a="Biomechanical studies suggest that a 75% to 80% loss of power pinch occurs in patients with ulnar nerve palsy." + GR)
_N("In ulnar palsy grasp, the {{c1::DIP}} joints flex first, so the fingertips push the object out of the palm.", ["G4", "P10", "P5"],
   g="In ulnar nerve motor loss, the extrinsic finger flexors initiate grasp distally at the DIP, followed by PIP then MP flexion, which can push an object out of the palm." + G,
   a="In ulnar nerve paralysis, the DIP joints flex first, followed by the PIP joints and then the MCP joints, such that the object is not guided into the palm but instead is pushed out of the palm by the fingertips." + GR)
_N("The {{c1::Jeanne}} sign is thumb MCP hyperextension during forceful pinch in ulnar nerve palsy.", ["G4"],
   a="Compensatory activation of FPL, producing IP flexion (Froment's sign) and MCP hyperextension (Jeanne's sign) with forceful pinch" + RP)
_N("The {{c1::Duchenne}} sign is the resting claw posture of the ring and small fingers in ulnar nerve palsy.", ["G4", "P10"],
   a="Clawing, with hyperextension at MCP joint and flexion at IP joints, is the characteristic resting posture of the ring and little fingers (Duchenne sign)." + GR + "<br>Hyperextension of the MCP joint, flexion at the PIP and DIP joints (Duchenne sign) secondary to flexor/extensor imbalance" + RP)
_N("Weak, clumsy side-to-side abduction of the middle finger with the hand flat on a table is the {{c1::Pitres-Testut}} sign.", ["P5", "G4"],
   a="A sensitive way of detecting mild, as well as severe, loss of ulnar nerve function is to place the hand flat on a tabletop with the fingers abducted. The patient is then asked to abduct the middle finger from side to side (Pitres-Testut sign)." + GR)
_N("The ring finger lumbrical has dual innervation in {{c1::50%}} of limbs, so complete ulnar palsy may claw only the little finger.", ["G4", "P5"],
   a="The ring finger lumbrical has dual innervation in 50% of upper extremities, and in such a hand a complete ulnar nerve palsy only results in clawing of the little finger." + GR)
_N("A Riche-Cannieu connection can give median innervation of all the lumbricals, so complete ulnar palsy causes no {{c1::clawing}}.", ["G4"],
   a="Its presence can result in median nerve innervation of all of the lumbricals, such that finger clawing does not occur after a complete ulnar nerve injury." + GR)
_N("In long-standing clawing, stretched transverse retinacular fibers let the lateral bands slip {{c1::palmar::palmar/dorsal}} to the PIP axis and act as flexors.", ["P10", "R19", "G9"],
   x="reposition the lateral bands dorsal to the PIP axis before a lateral band transfer",
   a="This is because the dorsal transverse retinacular fibers of the extensor mechanism, which normally prevent palmar migration of the lateral bands, may have stretched, allowing the lateral bands to migrate palmar to the axis of rotation of the PIP joint. The lateral bands then become flexors, rather than extensors of these joints." + GR)
_N("Static claw corrections do not restore normal finger flexion, because the IP joints still flex {{c1::before::before/after}} the MCP joints.", ["R16", "R17", "T6"],
   a="However, they do not restore the normal pattern of flexion of the fingers because IP flexion will continue to occur prior to MCP flexion. In addition, there is apprehension that they will stretch out over time, leading to recurrence of the deformity." + GR)
_N("The Zancolli capsulodesis advances a distally based flap of {{c1::palmar plate}} into the metacarpal neck to block MCP hyperextension.", ["R16"],
   a="This creates a distally based capsular flap with its base attached to the base of the proximal phalanx." + GR + "<br>Advance the palmar plate/capsular flap sufficiently to flex the MCP joint 10 to 15 degrees." + GR,
   m="Static block procedures can be done to prevent MCP hyperextension, including MCP arthrodesis, MCP joint capsulodeses, or bone blocks on the dorsum of the MCP head." + M)
_N("The main criticism of the Zancolli volar MP capsulodesis is {{c1::stretch}} of the tissue over time with relapse of clawing.", ["R16"],
   g="One example is the Zancolli volar MP capsulodesis though the main criticism of this technique is the risk of tissue stretch over time, resulting in relapse of the deformity." + G)
_N("The Parkes static tenodesis runs a tendon graft from the {{c1::flexor retinaculum}} to the lateral bands.", ["R17"],
   g="Alternative reconstructions include the static tenodeses described by Riordan (transfer of a distally based wrist extensor to the lateral bands) and Parkes (tendon graft from the flexor retinaculum to the lateral bands)." + G,
   a="Parkes static tenodesis uses tendon grafts to connect the flexor retinaculum (FR) to the radial lateral bands of the extensor apparatus of each finger. The tendon graft passes palmar to the deep transverse metacarpal ligament (DTML)." + GR)
_N("A claw transfer inserted on the {{c1::A2}} pulley has a greater moment arm and stronger MCP flexion than one on the A1 pulley.", ["R19", "G9", "T6"],
   a="Insertion of the transfer to the proximal phalanx or onto the A1 pulley of the flexor sheath will provide pure flexion of the MCP joints. Insertion onto the A2a or entire A2 pulley will produce a greater moment arm and thus, theoretically, stronger flexion of the MCP joints." + GR)
_N("Inserting a claw transfer into the {{c1::lateral bands}} is ideal when the Bouvier test is negative but may add too much power to the extensor mechanism.", ["R19", "G9", "G7"],
   j="Lateral band: Most anatomically accurate, ideal if Bouvier's test is negative, but may add too much power to the extensor mechanism" + J)
_N("The ring FDS must not be used for a claw transfer in {{c1::high ulnar}} palsy or when the ring FDP is weak.", ["R19", "T6"],
   a="The use of the ring, but not the middle, finger superficialis tendon for this procedure is contraindicated in high ulnar nerve palsy or when the profundus of the ring finger is weak." + GR)
_N("Superficialis transfers for clawing do not increase {{c1::grip strength}} and risk donor finger deformity.", ["R19", "T6"],
   j="Long finger FDS: Modified Stiles-Bunnell procedure. Weakens grip and can cause PIP joint hyperextension because PIP joint flexor has been removed" + J,
   a="Superficialis transfers do not increase grip strength and risk donor-site morbidity, such as the development of swan neck and other deformities." + GR)
_N("The Brand flexor-route ECRL claw transfer passes through the {{c1::carpal tunnel}} and tightens with wrist extension, which eases rehabilitation.", ["R21", "G8", "T6"],
   g="ECRL is used as the motor and brought around the forearm to the volar side with free tendon graft passed through the carpal tunnel and split for lateral band insertion." + G,
   a="Brand did not report his results for this transfer but found reeducation/rehabilitation easier than after the dorsal ECRB transfer, probably because the transfer tightens with wrist extension (passes palmar to the wrist joint)." + GR)
_N("For a flexor-route claw transfer, {{c1::ECRL}} is preferred to ECRB because ECRB is the most important wrist extensor.", ["R21", "G8"],
   a="The ECRL tendon is preferred over the ECRB, which is the most important wrist extensor." + GR)
_N("Clawing after combined median and ulnar injury with lacerated FDS is corrected with an {{c1::ECRL or ECRB}} transfer lengthened by a graft.", ["R20", "R21", "G7", "G8"],
   a="The flexor digitorum superficialis and flexor carpi radialis musculotendinous units were lacerated in the original injury. They would not be appropriate donor motors due to this." + IS + "<br>Both the extensor carpi radialis longus and brevis have been described as a tendon transfer. Neither muscle has been affected by the initial injury. Whichever tendon is not harvested can power wrist extension along with the extensor carpi ulnaris. The tendon does need to be elongated with a graft." + IS,
   tags=[BR])
_N("The Riordan FCR claw transfer may be contraindicated in high ulnar palsy because it removes the only {{c1::wrist flexor}}.", ["R20", "T6"],
   a="This operation removes the only wrist flexor in a high ulnar palsy, so in this situation may be contraindicated." + GR)
_N("After a claw transfer, the hand is immobilized 3 to 4 weeks in the {{c1::intrinsic-plus}} position.", ["R19", "R21"],
   a="It is standard to immobilize the hand after transfer for 3 to 4 weeks with the wrist close to neutral, the MCP joints fully flexed, and the IP joints extended (i.e., intrinsic-plus position)." + GR)
_N("Using FDS for thumb adduction gives weaker pinch than ECRB or BR and weakens an already compromised {{c1::grip}}.", ["R23", "G5"],
   g="Potential concerns for using FDS for thumb adduction include weaker donor strength for pinch compared to ECRB or BR, weakening of grip in an already compromised hand, possible predisposition for PIP hyperextension of the finger, and avoidance of FDS ring finger in high ulnar nerve palsy because of loss of FDP function." + G,
   j="FDS long/ring finger (Littler): Retrieved in the palm, passed deep to flexor tendons. FDS ring finger not available if high ulnar nerve injury (because FDP ring finger will be injured). Weak power and poor vector of pull" + J,
   a="This transfer will add power to key pinch but will weaken power grip." + GR)
_N("Tendon transfers or fusions to improve thumb pinch are unlikely to restore more than {{c1::50%}} of normal thumb strength.", ["G5", "R22"],
   a="I also feel that transfers or fusions to improve thumb strength are unlikely to restore more than 50% of normal thumb strength, and I am thus cautious when discussing these procedures." + GR)
_N("Index abduction for key pinch is restored with an accessory {{c1::APL}} slip, lengthened by a graft, to the first dorsal interosseous.", ["R24", "RT7"],
   m="Index Abduction for Key Pinch: Slip of APL to first dorsal interosseous. Main part of the APL remains attached to thumb; may use tendon graft to augment" + M,
   a="Neviaser et al. described this technique as an alternative to the use of an EIP transfer." + GR)
_N("EIP transfer to the first dorsal interosseous is often inadequate because of its short {{c1::moment arm}}.", ["R24"],
   a="Neviaser et al. and others considered this transfer unsatisfactory and inadequate, perhaps because of its short moment arm and narrow angle of approach." + GR)
_N("For pinch in ulnar palsy, thumb {{c1::MCP}} fusion is preferred to IP fusion, because IP motion lets small objects be rolled between the thumb and fingers.", ["R13", "R7"],
   a="This procedure is often preferred to IP joint fusion because the retained IP joint motion better preserves the ability to roll small objects between the thumb and fingers during pinch." + GR)
_N("A thumb MCP fusion for ulnar palsy is set in no more than {{c1::15 degrees}} of flexion to avoid a crank-handle effect.", ["R13", "R8"],
   a="The MCP joint should be fused in no more than 15 degrees of flexion; otherwise, a crank handle action may occur during pinch, resulting in external rotation of the thumb so that only end-to-side pinch, and not tip-to-tip pinch, is possible with the index finger." + GR)
_N("Brand's {{c1::crank-handle}} effect is thumb supination when the index finger presses on a hyperflexed thumb IP joint.", ["R8", "R7", "R13"],
   a="With hyperflexion of the interphalangeal joint, a moment for supination of the thumb occurs if the index finger contacts the thumb with power. Brand calls this the crank-handle effect." + GR)
_N("A split {{c1::FPL}} tenodesis stabilizes the thumb IP joint in an intrinsic-minus thumb as an alternative to IP fusion.", ["R25", "R26"],
   a="Split FPL tenodesis to stabilize the interphalangeal joint in a complete intrinsic minus hand." + GR + "<br>Mohammed et al. devised an alternative to IP fusion to stabilize the thumb IP joint, prevent hyperflexion, and retain a small (30-degree) arc of IP movement in tetraplegia." + GR)
_N("Persistent small finger abduction is corrected by transferring the ulnar half of the {{c1::EDM}} palmar to the deep transverse metacarpal ligament.", ["R27", "RT7"],
   m="Little Finger Adduction: EDM to LF. Ulnar half of EDM is passed through the metacarpal space to attach to either bone or the A2 pulley" + M,
   a="Correct ulnar deviation of small finger: ulnar half of EDM passed volar and sutured to the insertion of the radial collateral ligament of the MCP or looped under the A2 pulley and secured to itself" + RP)
_N("Suturing the ring and small FDP side to side to the middle FDP in high ulnar palsy can make clawing {{c1::worse}}.", ["R28"],
   x="does not increase grip strength",
   j="Reconstruct by suturing these two tendons to the adjacent long finger FDP tendon. Reconstruction will make clawing worse" + J,
   a="He recommends a side-to-side suture of the middle FDP to the ring and little FDP in the distal forearm, but he warns the patient that this operation probably will exaggerate the claw deformity." + GR)
_N("Tendon transfers in leprosy most often treat {{c1::clawing}}, loss of {{c1::opposition}}, and loss of {{c1::key pinch}}.", ["G4", "R2"],
   j="Leprosy (Hansen's disease): Most common deficits requiring tendon transfer are clawing, loss of opposition, and key pinch. Disease must be under control before surgery" + J)

# --- combined palsies and compromise procedures
_N("The most common combined nerve injury is a {{c1::low median and low ulnar}} palsy, typically from a spaghetti wrist.", ["R2", "RT7"],
   a="Low median/low ulnar: Most common combined nerve injury (extrinsic flexors intact). Typically a result of open laceration/spaghetti wrist" + RP)
_N("After combined median and ulnar palsy, patients often prefer lateral squeeze pinch, using the {{c1::EPL}} to adduct the thumb, to a restored opposition.", ["R2", "RT8"],
   a="This is especially the case with combined median and ulnar nerve palsies, where the patient frequently finds it easier and faster to hold objects between the sides of the thumb and hand (lateral pinch) by using the EPL to adduct and supinate the thumb." + GR)
_N("In a completely intrinsic-minus thumb, a rerouted {{c1::FPL}} opponensplasty with IP tenodesis or fusion can restore short flexor action.", ["R9", "R10", "R11", "RT4"],
   a="An FPL transfer only provides limited pronation and is used for patients with severe hand paralysis for whom pinch of the thumb pulp to the sides of the index or long fingers is more important than pinch to the pulp." + GR + "<br>This can be produced by a single-tendon transfer in conjunction with either thumb joint fusion or an IP joint tenodesis." + GR)
_N("An EPL opponensplasty is routed around the ulnar wrist and combined with thumb {{c1::MCP}} fusion.", ["R12", "RT4"],
   a="The EPL tendon is passed through a wide subcutaneous tunnel that runs around the ulnar border of the wrist and across the palm to the initial thumb incision. Next, the thumb MCP joint is fused in almost full extension and some pronation." + GR)

# --- principles and complications
_N("A tendon transfer should not change direction more than {{c1::once}}.", ["R3", "R1"],
   m="Simpler procedures have better results; that is, never introduce more than one change of direction in a tendon" + M,
   a="If the transfer cannot perform its new function with a straight line of pull from its origin to its insertion, it should pass through no more than one pulley. Acute angulation of the transfer at the pulley should be avoided." + GR)
_N("Therapy can improve a donor muscle's strength but not its {{c1::excursion}}.", ["R30", "T2", "RT1"],
   m="Therapy can improve muscle strength, but not excursion." + M)
_N("Delayed tendon transfer is usually performed {{c1::9 to 12 months}} after nerve injury to allow potential nerve regrowth.", ["R37"],
   m="Delayed TT: Usually performed 9 to 12 months following injury to allow for potential regrowth of the nerve before proceeding with TT. The higher the nerve injury, the longer regrowth will take" + M)
_N("Conventional tendon transfer is performed about {{c1::3 months}} after the expected time of reinnervation has passed.", ["R37"],
   a="Conventional: performed after failed reinnervation (typically 3 months after the expected time of reinnervation)" + RP)
_N("A transfer with two insertions of dissimilar function acts mainly on the {{c1::tighter}} insertion.", ["R1"],
   a="A single transferred tendon cannot be expected to perform two dissimilar active actions. If a transfer has two insertions that perform dissimilar active functions, it will act predominantly on the tighter insertion." + GR)
_N("Tendon transfers glide best when passed between the subcutaneous fat and the {{c1::deep fascia}}.", ["R3"],
   a="Tendon transfers work best when passed between the subcutaneous fat and deep fascial layer and are unlikely to work at all in a scar pathway." + GR)
_N("A ruptured tendon transfer is treated by {{c1::immediate operative repair}}.", ["R36"],
   x="causes: excessive tension, inadequate immobilization",
   j="Transfer rupture: Excessive tension or inadequate immobilization. Immediate operative repair" + J)
_N("A weak tendon transfer can be improved by moving its insertion {{c1::farther from}} the joint axis to lengthen the moment arm.", ["G9", "R19"],
   j="Transfer weakness: Poor power match/injured/atrophied donor muscle, inadequate tension, inadequate moment arm length. Operative repair: Reset tension or move insertion farther from joint axis of rotation to lengthen moment arm" + J)
_N("Adhesions after tendon transfer are treated with hand therapy, then {{c1::tenolysis}} once inflammation has resolved.", ["R3"],
   j="Tendon adhesions: Usually if tendon passes through inflamed tissue bed. Management with aggressive hand therapy. Tenolysis once inflammation resolved" + J)
_N("Closed EPL rupture after a distal radius fracture classically occurs at the {{c1::Lister tubercle}}.", ["P9", "P8", "P11"],
   x="ischemia from tenosynovial edema and attrition over the radial cortex",
   a="Closed EPL rupture after distal radius fracture: Classically occurs at Lister's tubercle. Etiology: ischemia of tendon secondary to tenosynovial edema and attrition over the radial cortex. Treatment: EIP-to-EPL transfer" + RP,
   tags=[BR])
_N("EPL rupture treated before the muscle shortens does equally well with a PL {{c1::interposition graft}} or EIP transfer, but later needs a transfer.", ["P9", "P8"],
   a="Reconstruction of the EPL tendon can be accomplished either by tendon transplantation, typically the palmaris interposition between the proximal and distal healthy segments of the EPL tendon, or by transfer of the EIP to the distal segment of EPL tendon. When identified and treated before the EPL muscles retract and shorten, equivalent outcomes can be achieved. Later treatment necessitates tendon transfer." + IS,
   tags=[BR])

# ---------------- updates to existing notes (2026-10-19)
_con = upd.ro()
_FLDS = {g: f for g, f in _con.execute("select guid, flds from notes where mid=?", (upd.MID,))}
_con.close()
_sf = os.path.expanduser("~/mnt/Anki/_ClaudeProject/work/state_ch092.json")
if os.path.exists(_sf):
    for _g0, (_f0, _t0) in _json.load(open(_sf)).items(): _FLDS[_g0] = _f0
def _fld(g, k): return _FLDS[g].split("\x1f")[upd.FIDX[k]]
def _u(g, why=None, subs=None, tags=(), tags_rm=(), **add):
    d = UPD.setdefault(g, {}); a = d.setdefault("add", {})
    for k, v in add.items():
        if v: a[k] = (a[k] + "<br>" + v) if a.get(k) else v
    if subs:
        for k, pair in subs.items(): d.setdefault("sub", {})[k] = pair
    if why: d["why"] = why
    tg = list(tags)
    if "[Janis Ch. 82]" in add.get("j", ""): tg.append(TJ)
    if "[Michigan Ch. 42]" in add.get("m", ""): tg.append(TM)
    if "[Green's Ch. 31]" in add.get("a", ""): tg.append(TG)
    if "[Review of PRS Ch. 20]" in add.get("a", ""): tg.append(TR)
    if tg: d["tags_add"] = list(dict.fromkeys(d.get("tags_add", []) + tg))
    if tags_rm: d["tags_rm"] = list(dict.fromkeys(d.get("tags_rm", []) + list(tags_rm)))
def _oldtbl(g, k, num):
    m = _re.search(r"<b>Table " + _re.escape(num) + r"\..*?</table>", _fld(g, k), _re.S)
    assert m, ("old table not found", g, k, num); return m.group(0)
def _newtbl(key): return K[key][1]

# faithful tables replace the abridged versions typed on 2026-07 (book's words, every cell, footnotes kept)
for g, k, num, key in [("P2k9f/ivMp", "g", "92.1", "T1"), ("P2k9f/ivMp", "j", "82.2", "J2"), ("8ERr83CGUQ", "g", "92.2", "T2"), ("8ERr83CGUQ", "j", "82.1", "J1"),
                       ("qK8FjFbNUz", "g", "92.4", "T4"), ("rP2dxxCf49", "g", "92.5", "T5"), ("/aSdDQI3QA", "g", "92.6", "T6")]:
    UPD.setdefault(g, {}).setdefault("sub", {})[k] = (_oldtbl(g, k, num), _newtbl(key))

# text correction (logged)
_u("RewzrZMtno", why="Green's Ch. 31 gives about 12% of humeral shaft fractures complicated by radial nerve injury, and its review shows most of these palsies recover spontaneously; Grabb's word 'laceration' overstates the lesion.",
   subs=dict(t=("radial nerve laceration", "radial nerve injury")),
   x="[GRABB: laceration; GREEN'S: injury, most recover spontaneously]",
   a="About 12% of these fractures are complicated by radial nerve injury, and there is at least one published article supporting virtually any plan of management, but common sense must prevail, and patient preference must be considered." + GR)
# discrepancy lines and source sentences (additive)
_u("P2k9f/ivMp", x="[GRABB: FCU 8.4, PT 6.9; JANIS: PT 6.4, FCU 5.3]", tags=[NR])
_u("WaHGs5+FCW", x="[GRABB: digit extension and abduction with wrist flexion; JANIS: finger extension and adduction with wrist flexion]", tags=[NR],
   j="Synergy: Two tendon groups tend to act together. Supination, wrist flexion, finger extension, and adduction. Pronation, wrist extension, finger flexion, and abduction" + J,
   m="Synergism: If possible, use muscles that naturally work together (i.e., wrist extensors and finger flexors); this makes post-op rehabilitation easier" + M,
   a="Wrist extension usually occurs with finger flexion, and both sets of muscles are activated concurrently by the brain when gripping. On this premise, it is argued that patients find it easiest to train a wrist flexor to restore finger extension." + GR)
_u("aTwJ3nOBmA", x="[GRABB: absent in 15-30%; JANIS: absent bilaterally in 9%, unilaterally in 16%; MICHIGAN: present in 80%]",
   j="PL absent bilaterally in 9%, unilaterally in 16% of patients" + J, m="PL to EPL: PL is present in 80% of patients." + M)
_u("hCvwc/4d4V", x="[GRABB: 5 to 8 cm from the lateral epicondyle; MICHIGAN: 6 to 8 cm distal to the medial epicondyle]",
   m="The anterior interosseous nerve then branches off and innervates the flexor pollicis longus (FPL), pronator quadratus, and radial head of the FDP. Comes off of the median nerve 6-8cm distal to the medial epicondyle." + M)
_u("pTnHvTDZgG", x="[GRABB: 12 to 24 months; MICHIGAN: 18 to 24 months]", tags=[BR],
   m="No functional recovery is expected if motor end plates are not reinnervated within 18 to 24 months due to muscle atrophy." + M,
   a="After 12 to 18 months, useful motor recovery is unlikely due to intraneural fibrosis, loss of Schwann cells, muscle atrophy, and motor end-plate degeneration." + IS)
_u("8YvQHlpJl7", x="[GRABB: FDS-III to EDC, FDS-IV to EIP and EPL; REVIEW OF PRS, NELIGAN and OP TECH: ring FDS to EDC, middle FDS to EIP and EPL]",
   j="Boyes: Middle FDS to EDC, ring FDS to EIP and EPL, FCR to APL and EPB" + J)
_u("CA2n9SxluV", x="[GRABB: good replication of the opposition vector; JANIS: minimal abduction, mostly flexion and pronation]",
   j="Abductor digiti minimi (Huber): Insertion detached, turned over 180 degrees. Ulnar innervations, good power match, provides thenar bulk. Provides minimal abduction (mostly flexion and pronation)" + J,
   m="ADM to APB: The Huber procedure. Also used for thumb hypolasia, combined nerve palsies and trauma" + M)
# in-service rationales (Board.Recall)
_u("VVm6jzm07c", tags=[BR], j="EIP to EPL: Used in EPL rupture associated with rheumatoid arthritis, and distal radius fractures" + J,
   a="The treatment for this problem is a tendon transfer of the extensor indicis proprius to the EPL. Although some surgeons use a tendon graft, a primary repair is not feasible due to fraying of the EPL." + IS)
_u("KZMPJPnjaX", tags=[BR], a="This patient is presenting with a rupture of the extensor pollicis longus (EPL) tendon, which occurs in as much as 5% of patients with mildly displaced distal radius fractures about 7 weeks after the initial injury." + IS)
_u("9ZKxlSFsqJ", tags=[BR], a="A Froment sign is observed when the patient attempts to pinch but is unable to activate the adductor pollicis (ulnar innervated) and compensates by activating the flexor pollicis longus by flexing the interphalangeal joint (median nerve innervated)." + IS,
   m="Weak key pinch: Due to denervation of the first dorsal interosseous and AP muscles. To compensate, patients use FPL flexion to stabilize the thumb and EPL to adduct the thumb. Exaggerated thumb IP flexion during key pinch is termed Froment's sign." + M)
_u("6A6FjrMc2N", tags=[BR], a="The pathophysiology includes paralysis of the interossei and third and fourth lumbricals. Unopposed long extensors cause the metacarpophalangeal joints to fall into extension while the long flexors pull the proximal interphalangeal joints into flexion." + IS,
   m="Clawing of the hand: Specifically, MP hyperextension and IP flexion in the ring and little fingers due to loss of intrinsic musculature in the setting of intact extrinsic function" + M)
_u("kp3JJ0Iqyn", tags=[BR], a="Thumb opposition is a composite movement comprised of palmar abduction, flexion, and pronation." + IS,
   j="Thumb opposition: Combination of thumb abduction, flexion, pronation" + J)
_u("zUgZYPFsE0", tags=[BR], a="Passive transfers re-create the intrinsic function of metacarpophalangeal joint flexion (similar to externally blocking hyperextension) but do not extend the interphalangeal joints." + IS,
   j="Proximal phalanx: No power added to the extensor mechanism" + J)
_u("j3u72OhY3P", tags=[BR], a="Tendon transfers may be done at any time assuming that there are suitable donor tendons (at least 4/5 strength and full excursion) and that full passive mobility is present." + IS)
# source sentences from Janis, Michigan, Green's and Review of PRS
_u("tpboszz/zL", m="Only donor muscles with British Medical Research Council (MRC) power grades of 4 or 5 should be used for TT." + M)
_u("TetYKwKPp7", a="Transfer of a muscle to replace the function of another inevitably weakens it, typically by one grade on the rather imprecise Medical Research Council (MRC) grading system." + GR)
_u("2UNOI8vbUS", j="Range of motion after transfer will not be greater than the passive range of motion (ROM) before surgery" + J,
   m="Joints affected need to have a good passive range of motion; joint contractures need to be either prevented or repaired" + M)
_u("hozalMRc9i", m="Soft tissue coverage has to be supple and stable—tissue equilibrium—TT through scar tissue do poorly and any soft tissue reconstruction should be done prior to TT" + M)
_u("s+rWtZnDOd", j="Each transferred tendon should restore only one function. Attempting to carry out multiple movements with a transferred tendon causes decreased strength and movement" + J,
   m="Each transfer should have the goal of one function" + M)
_u("V6s8x7ylgt", m="Control: Tendons to be transferred should have independent power (e.g., the flexor digitorum profundus (FDP) tendon slips do not have independent function and therefore are poor donor choices)" + M)
_u("RQvb49Y7Yl", j="Expendable: Transferred tendon should have adequate backups so that no critical function is lost (e.g., use only one of the three wrist extensors or one of the two wrist flexors)" + J)
_u("8ERr83CGUQ", m="Specific excursions: Digits—70 mm. Wrist—30 mm." + M, j="Use the 3–5–7 rule as a practical guide, based on the insertion of the various hand tendons. Wrist level (e.g., wrist extensors, flexors): 3.3 cm long. Metacarpophalangeal (MCP) joint level (e.g., finger extensors): 5.0 cm long. Fingertips (e.g., FDP, FDS): 7.0 cm long" + J)
_u("gqVfEz68Jq", j="Wrist tenodesis increases excursion by 2.5 cm" + J, m="Tenodesis can increase excursion by approximately 25 mm" + M)
_u("hnftL/zwVq", a="This tenodesis effect explains the adage that the wrist should never, if at all possible, be fused in a person requiring tendon transfers." + GR)
_u("WI13Kuw0gC", j="Lack of patient motivation or reliability (results are dependent on postoperative therapy and retraining)" + J)
_u("F07gmypq9T", j="Athetoid movement: Involuntary movement that varies from spastic to flaccid. Tendon transfers typically too unpredictable to be useful" + J)
_u("PpdAe3dKou", j="Advanced age (relative contraindication) makes retraining more difficult" + J)
_u("RIrW8R+2l6", a="If there is any prospect of recovery, then an end-to-side attachment is preferred." + GR)
_u("z7NnxdDrqX", j="For temporary function while waiting for nerve repair: PT to ECRB transfer (e.g., after radial nerve palsy). Serves as internal splint. Obviates need for external splint. Supplements extension once recovery begins" + J,
   m="Alternatively, some surgeons advocate doing an end-to-side TT of pronator teres (PT) to ECRB to facilitate grip strength during nerve recovery, termed an internal splint procedure" + M)
_u("LlnZVVeOKL", j="Poliomyelitis: Muscles often regain function, particularly those affected early. Delay tendon transfers until no recovery of weakness is documented for at least 6 months" + J)
_u("lHyTpr057Y", j="Tendon rupture associated with rheumatoid arthritis: Tendon rubbing over bone damaged by chronic synovitis attenuates and ruptures" + J,
   m="Patients often rupture extensor tendons due to synovial invasion of the tendon or to attrition from a subluxed ulnar head" + M)
_u("sa8E/82SmF", j="Nerve injury: Most common indication" + J, m="Nerve injury: The most common indication." + M)
_u("qK8FjFbNUz", a="Perhaps the only universally accepted best transfer to restore a specific function is transfer of pronator teres (PT) to extensor carpi radialis brevis (ECRB) to restore wrist extension." + GR,
   m="Wrist extension (High nerve palsies): PT to ECRB. PT is the optimal donor for wrist extension. It may not be needed if the injury is below the level of ECRB innervation." + M)
_u("KSGEyrEaAx", j="Brand: FCR to EDC, PT to ECRB, PL to EPL" + J, m="Digit extension: FCR to EDC. FCR is favored, as ulnar deviation is preserved. FCU has twice the force of FCR but less excursion." + M)
_u("JcoQypsYjn", j="FCU transfer: FCU to EDC, PT to ECRB, PL to EPL" + J)
_u("WVQAfemAjo", j="Merle d'Aubigné: FCU to EPL and EDC, PT to ECRB, PL to APL and EPB" + J)
_u("8d6VM/QEK1", m="The superficial radial nerve is purely sensory, while the deep radial nerve innervates the extensor carpi radialis brevis, supinator, abductor pollicis longus (APL), and all finger extensors" + M)
_u("rP2dxxCf49", j="All options involve inserting donor tendon into the APB insertion (dorsoradial aspect of thumb metacarpal head)" + J)
_u("Rq7FHhSF8K", j="Palmaris longus (Camitz): PL + palmar fascia passed under APB origin as pulley. No loss of function, but weak motor action" + J,
   m="PL to APB: The Camitz procedure. Used after longstanding CTS and can be performed at the time of CTR" + M)
_u("QES7qG7w43", m="EIP to APB: EIP is usually preferred to avoid using a tendon from a potentially scarred volar area" + M)
_u("nK7U1gHpDX", j="BR, ECRL, or FDS to ring finger; most commonly BR is used" + J, m="Thumb flexion (High palsy): BR to FPL. Allows thumb IP flexion" + M)
_u("imtdaSLVTF", m="Index flexion (High palsy): FDP (LF, RF) to FDP (MF, IF). Tenorrhapy (not transfer) allows DIP flexion of MF and IF. ECRL to FDP (IF): Provides strength to index flexion" + M)
_u("jPLqD83E9m", m="High ulnar nerve palsy: Less clawing than with low ulnar palsies, as the paralysis of the FCU and FDP to ring and little fingers decreases the deforming force" + M)
_u("PIbxbDbgF+", a="A low ulnar nerve palsy demonstrates more severe clawing of the ring and small digits than a high palsy because of unopposed IP flexion of the FDP." + GR)
_u("2XYHnd9xWP", j="Ring, small finger DIP joint flexion: Caused by high ulnar nerve injury, or C8–T1 roots. Reconstruct by suturing these two tendons to the adjacent long finger FDP tendon" + J)
_u("octIcYsMXt", j="ECRB (Smith), BR (Boyes): Passed between index finger/middle finger metacarpals into palm, around index finger metacarpal as pulley. Will need tendon graft to provide length. Good power match, minimal donor-site deficit" + J,
   m="Thumb Key Pinch: ECRB or BR to abductor tubercle of the first metacarpal. Adductorplasty through the second intermetacarpal space. A PL tendon graft is usually required." + M)
_u("s6j01Pd+sq", j="To perform the Bouvier's test, block the MCP joints of the fingers from hyperextending, and attempt active extension of the IP joints" + J)
_u("b1JKarVO9l", j="In a positive test, the IP joints can extend, implying that the extensor mechanism is intact" + J)
_u("m6fup9qAeg", j="In a negative test, the IP joints are unable to extend" + J)
_u("esgdp0Cc6G", j="Long finger FDS: Modified Stiles-Bunnell procedure. Divide tendon distally, split it into four slips to reconstruct each lumbrical. Weakens grip and can cause PIP joint hyperextension because PIP joint flexor has been removed" + J)
_u("MQYRt2U4bp", a="Whichever muscle is selected as the motor for transfer, its tendon must pass palmar to the axis of rotation of the finger MCP joints to achieve flexion; this is accomplished by passing the transfer palmar to the transverse metacarpal ligament." + GR)
_u("3GbgLZtEfh", a="Correct clawing: if above transfers have been performed, there are no expendable wrist extensors for correction of clawing." + RP)
_u("hKkGbseErg", j="4 weeks: Start gentle active ROM of involved joints, place thermoplastic splint. 6 weeks: Muscle retraining, activation of transferred muscle-tendon unit. 8 weeks: Strengthening exercises, wean splint. 12 weeks: Full activity" + J)
_u("+4zWziTNcn", j="Outcome data are limited with few large comparative studies, but overall outcomes tend to be excellent or good in 80 to 90% of cases" + J)
_u("yRY2FuVRnn", j="Complications: Tendon adhesions. Transfer rupture. Transfer weakness" + J)
_u("TUbZbnMSJi", a="Fist-in-palm deformity: classically treated with FDS to FDP transfer (superficialis-to-profundus [STP] transfer)" + RP)
_u("OPeAUpnXxK", j="Spasticity: Generally requires augmentation of wrist or digits extensors. FCU to ECRB. ECU to ECRB. FCU to EDC. BR to ECRB" + J)
_u("U25lSXRWLS", a="The flexor pollicis longus tendon courses through the vicinity of the scaphoid. Scaphoid fracture malunion or scaphoid arthritic spurs can result in ruptures to the flexor pollicis longus tendon." + IS, tags=[BR])

# ---------------- figures and tables on existing notes (most relevant first); pass 1 = Grabb, Janis, Green's, Review of PRS
ASSIGN = {
 # principles
 "/jIBp9tLSU": ["G1", "R36"], "ViQr59m0fi": ["R36"], "sa8E/82SmF": ["G1"], "j3u72OhY3P": ["R37"], "pPdBM4gs7y": ["R37"], "pTnHvTDZgG": ["R37"],
 "z7NnxdDrqX": ["R32", "T4"], "2UNOI8vbUS": ["R30"], "hozalMRc9i": ["R3"], "s+rWtZnDOd": ["R1"], "HOLLvqNKAU": ["R35", "R36", "T2"],
 "RQvb49Y7Yl": ["T1", "J2"], "V6s8x7ylgt": ["P3", "T1"], "x2zfye4lf4": ["T1", "J2", "RT1"], "TetYKwKPp7": ["T1", "J2"], "tpboszz/zL": ["T1", "RT1"],
 "A5PNEXaEXf": ["T1", "T2", "RT1"], "P2k9f/ivMp": ["RT1"], "8ERr83CGUQ": ["RT1"], "gqVfEz68Jq": ["R30", "T2", "J1"], "hnftL/zwVq": ["R30"],
 "rOIC3jP9nJ": ["R33", "R3"], "4UMp7cZ9VG": ["R33"], "JiJnnwW55W": ["R3", "R1", "RT4"], "WaHGs5+FCW": ["R30"], "8yzqSOS+qp": ["T3"],
 "Rx9SLrcr/x": ["P12", "R36"], "M6Gi4Ak0tk": ["P12"], "RIrW8R+2l6": ["R32", "R14"], "hKkGbseErg": ["R3"], "rdoyrkYZtR": ["R14", "T1", "T2", "RT1"],
 "usVmu0K8j6": ["RT1", "R1", "RT4"],
 # radial
 "65lEyuO4As": ["R37", "P9"], "RewzrZMtno": ["R37"], "8d6VM/QEK1": ["P9", "P8"], "3jPBjPwaQm": ["T3", "R32"], "okLL0vlumo": ["T3", "P10"],
 "qK8FjFbNUz": ["R32", "R36", "PT1"], "V05on/qJ7G": ["T4", "R33"], "KSGEyrEaAx": ["R35", "R34", "R32", "R36", "T4", "PT1"],
 "8YvQHlpJl7": ["T4", "PT1"], "aTwJ3nOBmA": ["R34", "R5"], "JcoQypsYjn": ["R33", "R31", "R32", "R34", "T4", "PT1"], "WVQAfemAjo": ["R33", "T4"],
 # median
 "hCvwc/4d4V": ["P2", "P3"], "h71J+fvA/v": ["R5"], "m8h7/CZExJ": ["R1", "RT1"], "gShyu8JxSP": ["T3", "R6"], "kp3JJ0Iqyn": ["R1", "G2"],
 "rP2dxxCf49": ["R1", "R3", "R4", "R5", "RT4"], "Rq7FHhSF8K": ["R5", "R6", "T5", "RT4"], "Oqag3AzHb0": ["R1", "T5", "RT4"], "QES7qG7w43": ["R3", "T5", "RT4"],
 "CA2n9SxluV": ["R4", "T5", "RT4"], "nK7U1gHpDX": ["R14", "T5", "RT8"], "imtdaSLVTF": ["R14", "R28", "T5", "RT8"], "I8hqaqkLJS": ["R9"],
 # ulnar
 "xuV1cFmh4t": ["P5"], "9ZKxlSFsqJ": ["R7"], "gIVJXvqb5h": ["R27"], "jPLqD83E9m": ["T3"], "6A6FjrMc2N": ["P10", "P5"], "2XYHnd9xWP": ["R28"],
 "octIcYsMXt": ["G5", "R22", "R23", "RT7", "RT8"], "s6j01Pd+sq": ["G4", "P10"], "b1JKarVO9l": ["R16", "R17", "T6"], "m6fup9qAeg": ["G7", "G8", "R19", "R20", "T6"],
 "esgdp0Cc6G": ["R19", "T6"], "zUgZYPFsE0": ["R19", "T6"], "/aSdDQI3QA": ["R18", "R19", "R20", "R21", "G8"], "3GbgLZtEfh": ["RT8", "R14", "R3"], "PIbxbDbgF+": ["G4", "R28"],
 # combined, ruptures, spasticity (2026-10-05 cards included)
 "VVm6jzm07c": ["P9", "P8"], "lHyTpr057Y": ["P8"], "KZMPJPnjaX": ["P9", "P8"], "gebYlCfnH9": ["P10"], "0qv0u4FU69": ["R30"],
 "MQYRt2U4bp": ["G8", "R20", "R21", "T6"], "OPeAUpnXxK": ["R33", "PT2"], "TUbZbnMSJi": ["PT2"],
 # Review of PRS ch20 anatomy figures on the tendon anatomy notes of other chapters
 "72XS5RAnR6": ["P4"], "PFl+JextL4": ["P4"], "gacBAAejC6": ["P4", "P6", "P7"], "7ZDP2KD/RL": ["P4", "P7"], "UxXCWMDH6j": ["P4", "P6", "P7"], "I0aTAqrkJJ": ["P7", "P4"],
 "2Gj1ujVeKE": ["P6", "P3"], "jisefOYQcS": ["P10", "P5"], "UCmktuYhld": ["P5"], "A17A1HR3fl": ["P5"], "Dy4ei0v8KM": ["P10"], "wKMp/+kvSw": ["P10"],
 "6hlwxlJBzm": ["P1"], "0BB3m8fAeq": ["P1"], "rBULxLTAoa": ["P2", "P3"], "wf3CevTa+G": ["P2"],
 "l5mWTa69s2": ["P8", "P9", "P11"], "3lrHmwZA5b": ["P9"], "eJXsIUysdv": ["P9"], "63McpAMKUH": ["P8"], "Baxkysyjpc": ["P9"],
 "NNkbvgdrt+": ["P11"], "dNkytdQSpv": ["P11"], "oSvcTwWMld": ["P11"], "yepad70Qxv": ["P11"], "U25lSXRWLS": ["P3"],
}

# ---------------- pass 2 (2026-10-19): Neligan V6-25, Operative Techniques P6-31 to P6-34, Netter plates of the forearm and hand
SOURCES = SOURCES + [
 "Neligan V6 ch25 Tendon transfers in the upper extremity (read in full; Tables 25.1 to 25.4 typed from the page images p744, 747, 756, 760)",
 "Operative Techniques P6-31 to P6-34 (tendon transfers for median, ulnar, radial and combined nerve injury): figures and captions, and the text on forearm pronation and thumb MCP arthrodesis",
 "Netter plates 420, 462, 466, 467, 469; Neligan V6 Figures 1.32 and 1.34; Green's Figure 6.20"]
NL = " [Neligan V6 Ch. 25]"
def OTC(c): return f" [Operative Techniques Ch. {c}]"
_OTT = {"P6-31": "Tendon_Transfers_for_Median_Nerve_Injury", "P6-32": "Tendon_Transfers_for_Ulnar_Nerve_Injury",
        "P6-33": "Tendon_Transfers_for_Radial_Nerve_Injury", "P6-34": "Tendon_Transfers_for_Combined_Median_and_Ulnar_Nerve_Injury"}
_OTG = {c: f"!!PSU::Resources::Operative.Technique::Volume.III::Part.06::({int(c[-2:]):03d})_" + t for c, t in _OTT.items()}
_CP = _json.load(open(os.path.expanduser("~/mnt/Anki/_ClaudeProject/chapters/plans/ch092_captions.json")))
_W = {8: 350, 13: 330, 16: 330, 21: 400, 27: 330, 31: 330, 12: 380, 36: 400, 3: 380, 34: 400}
for _i in range(1, 38):
    _k(f"N{_i}", "a", _CP[f"neligan5_6:V6-25:25.{_i}"], f"Neligan_V6_chV6-25_fig25.{_i}.png", _W.get(_i, 450))
_k("NB", "a", _CP["neligan5_6:V6-1:1.32"], "Neligan_V6_chV6-1_fig1.32.png", 400)
_k("NM", "a", _CP["neligan5_6:V6-1:1.34"], "Neligan_V6_chV6-1_fig1.34.png", 450)
for _c, _ids in [("P6-31", ["T1", "T2", "T3", "T4", "T5", "T6"]), ("P6-32", ["T1", "T2", "T3", "T4", "T5", "T6"]),
                 ("P6-33", ["T1", "T2", "T3", "T4", "T5"]), ("P6-34", ["1", "2", "3", "4", "T1", "T2", "T3", "T4", "T5", "T6", "T7", "T8", "T9"])]:
    for _f in _ids:
        _k(f"O{_c[-2:]}_{_f}", "a", _CP[f"optech3:{_c}:{_f}"], f"OpTech_ch{_c}_fig{_f}.png", 450, tags=[_OTG[_c]])
for _p, _tt in [(420, "Brachial plexus: schema."), (462, "Cutaneous innervation of wrist and hand."), (466, "Median nerve."), (467, "Ulnar nerve."), (469, "Radial nerve in forearm and hand.")]:
    _k(f"NP{_p}", "n", f"Netter Plate {_p}. {_tt}", f"Netter_plate{_p}.png", 500)
_TG6 = upd.tag("greens", 6)
_k("G620", "a", "Green's Figure 6.20. Localized area of tendon adhesion permits simple tenolysis to restore full tendon gliding.", "Greens_ch006_fig6.20.png", 400, tags=[_TG6])

# Neligan tables, typed cell for cell from the page images
_t("NT1", "a", _tbl("Neligan V6 Table 25.1. General principles of tendon transfers.", [], [
    ["Soft-tissue and bony “equilibrium”"], ["Full passive range of motion of the involved joints"], ["Donor muscle-tendons must be expendable"],
    ["Adequate amplitude of the donor muscle"], ["Direct line of pull"], ["Single function for each transferred tendon"], ["Synergy of the transfer"]]),
    "<b>Neligan V6 Table 25.1.")
_t("NT2", "a", _tbl("Neligan V6 Table 25.2. Tendon transfers for radial nerve palsy.", ["Standard FCU transfer", "FCR transfer", "Boyes superficialis transfer"], [
    ["PT to ECRB", "PT to ECRB", "PT to ECRB"], ["FCU to EDC", "FCR to EDC", "FDS of ring finger to EDC long, ring, and small fingers"],
    ["PL to EPL", "PL to EPL", "FDS long finger to EIP and EPL (FCR to APL and EPB)"]],
    "APL, Abductor pollicis longus; ECRB, extensor carpi radialis brevis; EDC, extensor digitorum communis; EIP, extensor indicis proprius; EPB, extensor pollicis brevis; EPL, extensor pollicis longus; FCR, flexor carpi radialis; FCU, flexor carpi ulnaris; FDS, flexor digitorum superficialis; PL, palmaris longus; PT, pronator teres."),
    "<b>Neligan V6 Table 25.2.")
_t("NT3", "a", _tbl("Neligan V6 Table 25.3. Opposition tendon transfers for median nerve palsy.", [], [
    ["Bunnell", "Flexor digitorum superficialis ring finger (FDS<sub>R</sub>)"], ["Burkhalter", "Extensor indicis proprius (EIP)"], ["Huber", "Abductor digiti minimi (ADM)"],
    ["Camitz", "Palmaris longus (PL) extended by palmar fascia"], ["Schneider", "Extensor digiti minimi (EDM)"],
    ["Phalen and Miller", "Extensor carpi ulnaris (ECU) to distal-based extensor pollicis brevis (EPB)"], ["Henderson", "Extensor carpi ulnaris (ECU) extended by free tendon graft"]]),
    "<b>Neligan V6 Table 25.3.")
_t("NT4", "a", _tbl("Neligan V6 Table 25.4. Tendon transfers for ulnar nerve palsy.", ["Function to be restored", "Preferred tendon transfer"], [
    ["Clawing of the ring and small fingers", "Two slips of the ring finger or long finger FDS to the radial lateral bands, or proximal phalanges, or A1 or A2 pulleys of the ring and small fingers"],
    ["Clawing of all four fingers", "EF4T or PL4T transfers to the radial lateral bands of the long, ring and small fingers and the ulnar lateral band of the index finger; or to the combined interosseous tendon insertions"],
    ["Thumb adduction", "ECRB + tendon graft to adductor pollicis"], ["Index finger abduction", "Accessory APL + tendon graft to first dorsal interosseous"],
    ["Severe thumb MCP joint hyperextension", "MCP joint arthrodesis"], ["Fixed thumb IP joint contracture", "IP joint arthrodesis"],
    ["Weak flexion DIP joint of the ring and small fingers", "Side-to-side tenorrhaphy of the long finger FDP tendon to the ring and small finger FDP tendons"]],
    "DIP, Distal interphalangeal; ECRB, extensor carpi radialis brevis; EF4T, extensor tendon, flexor route, four-tailed graft; FDP, flexor digitorum profundus; FDS, flexor digitorum superficialis; IP, interphalangeal; MCP, metacarpophalangeal; PL4T, palmaris four-tailed graft."),
    "<b>Neligan V6 Table 25.4.")

# new cards (pass 2)
_N("In high ulnar nerve palsy, weak DIP flexion of the ring and small fingers is called {{c1::Pollock's}} sign.", ["NP467", "O31_T5", "NT4"],
   a="If there is significant weakness of DIP joint flexion of the ring and small fingers (Pollock's sign), power grip can be restored by side-to-side tenorrhaphy of the ring and small finger FDP tendons to the median-innervated long finger FDP tendon." + NL)
_N("After high median nerve injury, forearm pronation can be restored by rerouting the {{c1::brachioradialis}} around the radius.", ["O34_T9"],
   a="Forearm pronation is lost following a high median nerve injury. To re-establish pronation, the biceps tendon insertion can be rerouted around the neck of the radius. We prefer to reroute the BR, it is less technically challenging than biceps rerouting and it provides greater active pronation than other techniques." + OTC("P6-34"),
   tags=[_OTG["P6-34"]])
_N("Thumb flexion lost to a missed FPL laceration is usually restored by transferring the ring finger {{c1::FDS}}.", ["N35"],
   a="However, with a missed diagnosis, the muscle fibers undergo significant shortening, atrophy, and fibrosis within 6 months to a year from injury. In these situations it is preferable to restore thumb flexion using a tendon transfer, usually the FDS of the ring finger." + NL)

# source lines added to existing notes (pass 2)
_u("e18FiU5imm", a="Only transfers using wrist flexors or extensors have been shown to increase grip strength." + NL)
_u("8ERr83CGUQ", a="Great care has to be exercised in adjusting the tension when suturing the ECRL to all four FDP tendons, since the ECRL only has 30 mm amplitude and the FDP tendons require 70 mm of excursion for full finger flexion." + NL)
_u("8YvQHlpJl7", tags=[NR])
for _g in ["octIcYsMXt", "m6fup9qAeg", "Rx9SLrcr/x", "gIVJXvqb5h"]: _u(_g, tags_rm=["!!PSU::Needs.Figure::Hand"])
_NF = "!!PSU::Needs.Figure::Hand"
for _g in ["F07gmypq9T", "PpdAe3dKou", "HX4x60iiNI", "sMLCbLl5TI"]: _u(_g, tags=[_NF])

_A2 = ({
 # principles
 "/jIBp9tLSU": ["NT1"], "s+rWtZnDOd": ["NT1"], "rOIC3jP9nJ": ["NT1"], "2UNOI8vbUS": ["NT1"], "hozalMRc9i": ["NT1"], "V1wj/DTDTT": ["NT1"],
 "HOLLvqNKAU": ["N8", "O33_T2", "NT1"], "WaHGs5+FCW": ["N1", "NT1"],
 "8ERr83CGUQ": ["N36", "N1", "NT1"], "gqVfEz68Jq": ["N1"], "hnftL/zwVq": ["N1"], "LwggB0yIQn": ["N9", "O33_T4", "N1"], "0qv0u4FU69": ["N1"], "d+7bOJgb0g": ["N36"],
 "RQvb49Y7Yl": ["N8", "N4", "NT1"], "P2k9f/ivMp": ["N4", "N6"], "8yzqSOS+qp": ["N7"], "x2zfye4lf4": ["NB", "NT1"], "TetYKwKPp7": ["NB"], "tpboszz/zL": ["NB"],
 "A5PNEXaEXf": ["NB"], "hrV/zOFl7v": ["NB"], "84ySnKYHti": ["NB"], "4Cjehu0kPo": ["NB"], "+4zWziTNcn": ["N7", "N11"], "LlnZVVeOKL": ["N14"],
 "WI13Kuw0gC": ["O34_4"], "yRY2FuVRnn": ["G620", "NM"], "5kkv7clR0u": ["G620"], "bf+stEH8O1": ["NM"], "KQ1xPh9TZ0": ["NM", "O34_T4", "N32"], "2Yn98dtLZi": ["NM", "N26"],
 "HX4x60iiNI": ["NT1"], "V6s8x7ylgt": ["N9"],
 # sensation and nerve anatomy
 "rPR6m1jfnQ": ["O34_1", "NP462"], "OJOutdx/D/": ["O34_1", "NP462"], "AVk7PolJMF": ["O34_1", "NP462"],
 "OknP7arone": ["NP420", "NP467"], "65lEyuO4As": ["NP420", "NP469"], "sMLCbLl5TI": ["NP466", "NP467"], "eYIqKRnols": ["NP466", "NP467"],
 "jPLqD83E9m": ["NP467"], "xuV1cFmh4t": ["NP467"], "vG4rk9ysQ5": ["NP466", "NP467"], "hCvwc/4d4V": ["NP466"], "h71J+fvA/v": ["NP466"], "m8h7/CZExJ": ["NP466"],
 "8d6VM/QEK1": ["NP469"], "3jPBjPwaQm": ["NP469"], "okLL0vlumo": ["N2", "NP469"], "pgXqtu4nM+": ["N2", "NP469"], "nv+3fNcnM5": ["N14", "N11"],
 "29udmmMRpm": ["NP467"],
 # radial
 "z7NnxdDrqX": ["N3", "O33_T1"], "qK8FjFbNUz": ["N3", "O33_T1", "NT2"], "K0imcy3kYw": ["N3", "O33_T1"], "cP482dBH29": ["N3"], "V05on/qJ7G": ["O33_T1"],
 "JcoQypsYjn": ["N6", "N4", "N5", "O33_T3", "NT2"], "KSGEyrEaAx": ["N8", "O33_T2", "O33_T5", "NT2"], "8YvQHlpJl7": ["N9", "O33_T4", "NT2"],
 "WVQAfemAjo": ["N4", "N3"], "2g3JKiQjy9": ["N4", "O33_T3"], "yHJ2uiF7OK": ["N4"], "4PUc2U995F": ["N5", "O33_T5"], "aTwJ3nOBmA": ["N5"], "2kKZMUFF3V": ["N7"],
 # median
 "wiZfDdXSTd": ["N10", "O34_T1", "O31_T4"], "tyLl2G4HYV": ["N10", "O34_T1", "O31_T4"], "+99nm1643R": ["N10", "N11"], "QES7qG7w43": ["N10", "O31_T4", "NT3"],
 "rP2dxxCf49": ["NT3", "N17"], "kp3JJ0Iqyn": ["N11"], "gShyu8JxSP": ["N14"],
 "Oqag3AzHb0": ["N12", "N13", "O31_T2", "NT3"], "qU48kkD4G3": ["N13", "O31_T2"], "yrD0WW5VBL": ["N12", "O31_T2", "N16"], "fUmPJa3g2X": ["N12", "N13", "O31_T2"],
 "sGdIfmi8Mx": ["N12", "N18"], "R3YTVwSeOI": ["N12"], "I8hqaqkLJS": ["NT3"],
 "Rq7FHhSF8K": ["N15", "N16", "O31_T1", "NT3"], "Y/ckdsnXj4": ["N16", "N15", "O31_T1"], "myyLj7PAwR": ["N15", "O31_T1"], "wP8t2n1j99": ["N15", "O31_T1"],
 "CA2n9SxluV": ["O31_T3", "NT3"], "bKC3sz00SA": ["O31_T3"],
 "nK7U1gHpDX": ["N19", "N20", "O31_T6", "O34_T7"], "imtdaSLVTF": ["N19", "N20", "O31_T5", "N36", "O34_T8"], "d6+k1beiHA": ["N19", "O31_T6"], "YwP+lOViTH": ["N19", "O31_T6"],
 "uQwTjtVTbf": ["N18"], "jNlipsaOP1": ["N18"], "K28sAeY1UT": ["N18"],
 "3GbgLZtEfh": ["N36", "N37", "O34_T7", "O34_T8", "O34_T1"],
 # ulnar
 "6A6FjrMc2N": ["N21", "O34_2", "O34_4"], "eD4I7uhRsz": ["N21"], "PIbxbDbgF+": ["N21"], "Xa88grDSFR": ["N22"], "2akhV6JZHb": ["N22"], "XFrlfEZxIj": ["N22", "O34_2"],
 "9ZKxlSFsqJ": ["N23"], "O9i8c4KDel": ["N23"], "r1DJD+6h8s": ["N23"],
 "6hsSb2AIHj": ["N24", "O32_T1", "O34_T5"], "mEGT9+1H8F": ["N24", "O32_T1", "O34_T5"], "b1JKarVO9l": ["N25", "O34_3", "N24", "O32_T2", "O34_T6"],
 "s6j01Pd+sq": ["N25", "O34_3"], "m6fup9qAeg": ["N25", "O34_3"], "NOeqO7qIF+": ["N26", "N25", "O32_T3"],
 "zUgZYPFsE0": ["N26"], "/aSdDQI3QA": ["N26", "N27", "N28", "NT4", "O32_T4"], "esgdp0Cc6G": ["N27", "O32_T3", "NT4"], "wGTgyjMq7+": ["N27"], "e18FiU5imm": ["N27", "O32_T3"],
 "MQYRt2U4bp": ["N29", "O32_T4", "NT4"], "bTRGPEq37w": ["N29", "N30", "NT4"], "Iub22+SXMD": ["N29", "N30"], "3Fz0JefeAT": ["N28", "N29"],
 "octIcYsMXt": ["N31", "N33", "O34_T3", "O32_T5", "O34_T2", "NT4"], "FsM9CGmRTL": ["O34_T2", "N31"], "tPXLhLQDML": ["N33", "N31"],
 "ReEtWwaIIJ": ["N32", "N33", "O34_T4", "NT4"], "ozNX/nLGez": ["NT4"], "PuhB20ADrt": ["O32_T6"], "2XYHnd9xWP": ["O31_T5", "N19", "NT4"], "4G5nMlMTa7": ["N19"],
 # tendon rupture
 "VVm6jzm07c": ["N34"], "KZMPJPnjaX": ["N34"], "fAT2zCyx8h": ["N34"], "6j1YOCXAlh": ["N34"],
})
_PRE = {"8ERr83CGUQ", "P2k9f/ivMp", "RQvb49Y7Yl", "x2zfye4lf4", "TetYKwKPp7", "tpboszz/zL", "A5PNEXaEXf", "8yzqSOS+qp"}
for _g, _ks in _A2.items():
    _old = ASSIGN.get(_g, [])
    ASSIGN[_g] = list(dict.fromkeys((_ks + _old) if _g in _PRE else (_old + _ks)))


# content added to two of these notes by the Grabb ch88 run (2026-10-06) after the 2026-10-05 plan; kept so a rebuild does not drop it
for _c in NEW:
    if _c["t"].startswith("EPL rupture after a distal radius fracture presents"): _c["g"] = ('EPL tendon injury can occur independently of surgery with a reported incidence of 0.2% to 4% following a distal radius fracture. It is more commonly noted in nondisplaced fractures, approximately 6 to 7 weeks post injury. [Grabb Ch. 88]' + "<br>" + _c["g"]) if _c.get("g") else 'EPL tendon injury can occur independently of surgery with a reported incidence of 0.2% to 4% following a distal radius fracture. It is more commonly noted in nondisplaced fractures, approximately 6 to 7 weeks post injury. [Grabb Ch. 88]'
_u("VVm6jzm07c", m='Tendon rupture: Most commonly an attritional rupture of EPL in the third dorsal compartment; Tx with extensor indicis proprius transfer to EPL. [Michigan Ch. 39]', tags=["!!PSU::Resources::Michigan.Manuel::(039)_Fractures_and_Dislocations_of_the_Hand_and_Wrist"])
# additions aimed at this plan's own NEW cards (2026-10-05 set) go into the NEW entries, not UPD
_gm = _json.load(open(os.path.expanduser("~/mnt/Anki/_ClaudeProject/chapters/plans/ch092_guids.json")))
_newby = {_gm[upd.norm(c["t"])]: c for c in NEW if upd.norm(c["t"]) in _gm}
for _g in [g for g in UPD if g in _newby]:
    _d = UPD.pop(_g); _c = _newby[_g]
    assert not _d.get("sub") and not _d.get("set"), _g
    for _k2, _v2 in _d.get("add", {}).items(): _c[_k2] = (_c[_k2] + "<br>" + _v2) if _c.get(_k2) else _v2
    _c["tags"] = list(dict.fromkeys(_c.get("tags", []) + _d.get("tags_add", [])))
# figures from outside the scope for the 2026-10-05 cards that had none (FFMT, spasticity, tetraplegia)
_TG51, _TG32, _TG33 = upd.tag("greens", 51), upd.tag("greens", 32), upd.tag("greens", 33)
_OT855 = "!!PSU::Resources::Operative.Technique::Volume.III::Part.08::(055)_Secondary_Neonatal_Brachial_Plexus_Palsy_Reconstruction"
_k("X5119", "a", "Green's Figure 51.19. Schematic drawing of gracilis muscle used for free functional muscle transfer for reconstruction of finger flexion.", "Greens_ch051_fig51.19.png", 400, tags=[_TG51])
_k("X5114", "a", "Green's Figure 51.14. A, Cross-sectional representation of severe Volkmann's contracture (according to Tsuge classification) at the midforearm level. B, Patient with severe contracture with extensive intrinsic wasting secondary to neurologic involvement at the forearm.", "Greens_ch051_fig51.14.png", 450, tags=[_TG51])
_k("X3211", "a", "Green's Figure 32.11. A, Superficialis to profundus tendon transfer. The four superficialis tendons are sutured together distally and transected for transfer. The profundus tendons are sutured together proximally and cut. The fingers are extended, and the distal ends of the superficialis tendons are sutured en masse to the proximal end of the profundus tendons. B to F, Intraoperative photographs.", "Greens_ch032_fig32.11.png", 450, tags=[_TG32])
_k("X3310", "a", "Green's Figure 33.10. Restoration of strong elbow extension via biceps to triceps transfer.", "Greens_ch033_fig33.10.png", 250, tags=[_TG33])
_k("XOT6", "a", "Operative Techniques Tech Fig 6. Biceps tendon rerouting.", "OpTech_chP8-55_figT6.png", 350, tags=[_OT855])
ASSIGN.update({"Dz50yFjWhC": ["X5114", "X5119"], "4Cjehu0kPo": ["X5119"], "TUbZbnMSJi": ["X3211", "PT2"], "OPeAUpnXxK": ["R33", "PT2", "X3211"],
               "uh+OjcRyWh": ["X3310"], "3Esq0jVIU2": ["XOT6"]})
figrun.apply(92, NEW, UPD, K, ASSIGN, strict=False)

FIGSCOPE = ["grabb 92", "janis 82", "greens 31", "review_prs 20", "neligan V6-25", "optech P6-31", "optech P6-32", "optech P6-33", "optech P6-34",
            "netter 420", "netter 462", "netter 466", "netter 467", "netter 469"]
TBLSCOPE = ["grabb 92", "janis 82", "greens 31", "review_prs 20", "neligan V6-25"]
FIGSKIP = {
 "greens8:31:31.15": "six hand postures Brand used to grade outcome series of claw correction, an outcome-scoring device with no sign, marking or step",
 "greens8:31:31.29": "photographs of an off-the-shelf wrist splint and a commercial dynamic extension splint, product photographs",
}
FIGUSED = {}
TBLSKIP = {
 "greens8:31:tbl31.2": "two grading schemes for opponensplasty results used in published series, no technique, threshold or classification used clinically",
 "greens8:31:tbl31.3": "satisfactory-outcome percentages of opponensplasty case series",
 "greens8:31:tbl31.5": "satisfactory-outcome percentages of claw-hand correction case series",
 "greens8:31:tbl31.6": "pinch strength achieved in three adductorplasty case series",
}
TBLUSED = {}
DUP_OK = []
NOTES = [
 "Gap-check only: the chapter already had 91 notes from Grabb. Ten facts were added from the in-service Hand tendon deck and the Hoppe review: EPL rupture timing, free functioning muscle transfer, spasticity and tetraplegia procedures, the tenodesis examination and the Brand transfer vector.",
 "Figures: seven Grabb ch 92 figures were extracted and placed on eight existing cards and one new card; seven cards lost their Needs.Figure tag.",
 "Still Needs.Figure::Hand: Rx9SLrcr/x Pulvertaft weave, gIVJXvqb5h Wartenberg sign, octIcYsMXt adductorplasty, m6fup9qAeg negative Bouvier test. Grabb ch 92 has no figure for them. (2026-10-19 update run: all four now carry figures from Green's, Neligan and Operative Techniques, and the tag was removed.)",
 "Not carded: the flexor tendon items of the Hand tendon deck (zones, repair, rupture after repair, staged grafting, rehabilitation protocols, jersey finger types). They belong to the flexor tendon chapter, which has no card set yet.",
 "The cerebral palsy and tetraplegia cards rest on one-line Hoppe review notes only.",
]
NOTES = NOTES + [
 "2026-10-19 update run (pass 1 of 2: Grabb 92, Janis 82, Green's 31, Review of PRS 20). Pass 2 adds Neligan V6-25, Operative Techniques P6-31 to P6-34 and the Netter plates of the forearm and hand, and puts an image on the chapter notes still without one.",
 "Michigan ch42 (tendon transfer section) was read and used as a source; its figures belong to the Grabb ch8 figure scope.",
 "Tables 92.1, 92.2, 92.4, 92.5, 92.6 and Janis 82.1, 82.2 were already on notes in an abridged form (abbreviated muscle names, merged rows, Janis footnotes dropped). They were replaced, on the notes that carry them, by versions typed cell for cell from the page images.",
 "Janis Table 82.2 is titled Relative Force Potential but its value column is headed 'Relative excursion' in the book; the table is reproduced as printed.",
 "Discrepancies recorded on cards: strongest donor (Grabb FCU 8.4, Janis PT 6.4), wrist-flexion synergy with digit abduction (Grabb) or adduction (Janis), palmaris longus absence, AIN take-off, motor end plate window, Boyes set (Review of PRS reverses middle and ring FDS), Huber opposition vector, adductorplasty pulley (Grabb around the third metacarpal; Janis between index and middle metacarpals; Green's tables between third and fourth metacarpals; no card states the pulley site beyond Grabb's).",
 "Needs.Review: P2k9f/ivMp (strongest donor differs between Grabb and Janis); WaHGs5+FCW (synergy: abduction or adduction with wrist flexion).",
 "Existing cards that test who described a procedure rather than a finding (A5PNEXaEXf Brand and Lieber, V05on/qJ7G Jones, I8hqaqkLJS Steindler) were left as they are; consider suspending them under the section 8b rule.",
 "Review of PRS ch20 flexor and extensor anatomy figures were placed on the tendon anatomy notes of other chapters (pulleys, vincula, extensor mechanism, compartments, fight bite and mallet notes), at Kim's direction (2026-10-19).",
 "Green's Fig. 31.33 (FCU to EDC transfer) is missing from the figure index (its caption is run into Fig. 31.31's); it was cropped and placed all the same.",
 "2026-10-19 pass 2: Neligan V6 ch25 read in full and its 37 figures and 4 tables placed; Operative Techniques P6-31 to P6-34 (30 figures) and Netter plates 420, 462, 466, 467, 469 placed; three new cards (Pollock sign, BR rerouting for pronation, ring FDS to FPL for a missed FPL laceration). Out-of-scope figures used for image-less notes: Neligan V6 Figs 1.32 (Blix curve) and 1.34 (moment arm), Green's Fig. 6.20 (tenolysis).",
 "Boyes set: Grabb and Janis give middle FDS to EDC and ring FDS to EIP and EPL; Review of PRS, Neligan (Table 25.2) and Operative Techniques (Tech Fig 4) give ring FDS to EDC and middle FDS to EIP and EPL. 8YvQHlpJl7 now carries Needs.Review.",
 "Operative Techniques P6-33 Tech Fig 1 weaves PT through both ECRL and ECRB; it was not placed on cP482dBH29 (PT into ECRB rather than ECRL) and sits on the PT to ECRB and Jones cards instead.",
 "Operative Techniques P6-34 fuses the thumb MCP at 15 to 20 degrees of flexion for hyperextension after median palsy; the Green's card 3JLRIhePCZ (no more than 15 degrees, ulnar palsy, crank-handle) was left as written because the indications differ.",
 "Still without an image after the textbook tier (Needs.Figure::Hand): F07gmypq9T athetoid movements, PpdAe3dKou advanced age, HX4x60iiNI Steindler tissue equilibrium. sMLCbLl5TI (Martin-Gruber and Riche-Cannieu) carries Netter 466 and 467 as topic figures but no figure shows either connection, so it is also tagged Needs.Figure. The web tier could not be fetched from this session.",
 "Neligan and Operative Techniques crops were saved at 200 dpi to keep the package near 110 MB."
]

# ---------------- 2026-10-25 close-out: the three notes still without an image, and a diagram for the median-ulnar connections card
# Tier 1 searched (figidx.py find for athetoid, age, equilibrium, Martin-Gruber, Riche-Cannieu, communicating, anomalous innervation): no textbook figure.
# Tier 2 cannot be downloaded from either shell; Kim chose generated diagrams for these cards (2026-10-25).
GENT = "!!PSU::Generated.Figure::Hand"
_TM38 = upd.tag("michigan", 38)
_k("GEN1", "a", "Diagram (generated from Grabb Ch. 92 and Janis Ch. 82). Athetoid movement and tendon transfer.", "Gen_ch092_athetoid_movement.png", 450, tags=[GENT])
_k("GEN2", "a", "Diagram (generated from Grabb Ch. 92 and Janis Ch. 82). Advanced age as a relative contraindication to tendon transfer.", "Gen_ch092_advanced_age.png", 450, tags=[GENT])
_k("GEN3", "a", "Diagram (generated from Green's Ch. 31). Steindler's tissue equilibrium before tendon transfer.", "Gen_ch092_tissue_equilibrium.png", 450, tags=[GENT])
_k("GEN4", "a", "Diagram (generated from Grabb Ch. 92 and Michigan Ch. 38). Martin-Gruber and Riche-Cannieu connections between the median and ulnar nerves.", "Gen_ch092_median_ulnar_connections.png", 450, tags=[GENT])
# source sentences the diagrams are drawn from, added to the notes that carry them (additive)
_SRC_HX4 = "Steindler’s expression, “tissue equilibrium,” implies that soft tissue induration has resolved, the wounds have matured, the joints are supple, and the scars are as soft as they are likely to become. Performing tendon transfers, or any elective operation, before tissue equilibrium has been reached is to invite disaster. [Green's Ch. 31]"
_SRC_MG = "Martin–Gruber anastomosis: An anatomic variant in which the median nerve crosses over to contribute to the ulnar nerve.<br>Riche–Cannieu anastomosis: More distal, ulnar fibers contribute to the median nerve branches in the palm.<br>[Michigan Ch. 38]"
_t("SHX4", "a", _SRC_HX4, "Steindler’s expression, “tissue equilibrium,” implies")
_t("SMG", "m", _SRC_MG, "Martin–Gruber anastomosis: An anatomic variant", tags=[_TM38])
figrun.apply(92, NEW, UPD, K, {"F07gmypq9T": ["GEN1"], "PpdAe3dKou": ["GEN2"], "HX4x60iiNI": ["SHX4", "GEN3"], "sMLCbLl5TI": ["SMG", "GEN4"]}, strict=False)
for _g in ["F07gmypq9T", "PpdAe3dKou", "HX4x60iiNI", "sMLCbLl5TI"]:
    UPD[_g]["tags_rm"] = list(dict.fromkeys(UPD[_g].get("tags_rm", []) + [NF]))
NOTES = NOTES + [
 "2026-10-25 close-out: generated diagrams (Generated.Figure::Hand) on F07gmypq9T athetoid movement, PpdAe3dKou advanced age, HX4x60iiNI Steindler tissue equilibrium and sMLCbLl5TI median-ulnar connections; Needs.Figure removed from all four. No textbook figure shows any of these facts, and web figures cannot be downloaded from this session.",
 "Source sentences added for the diagrams: Green's Ch. 31 tissue-equilibrium sentence on HX4x60iiNI (col 12), Michigan Ch. 38 Martin-Gruber and Riche-Cannieu lines on sMLCbLl5TI (col 8, Michigan Ch. 38 tag). The connection diagram is a box schematic of direction and level, not of anatomic course.",
 "Prevalence of the connections differs by book and is not on the card or the diagram: Martin-Gruber 10-25% (Janis Ch. 70), up to 17% (Janis Ch. 94), as many as 15% (Neligan V6 Ch. 22), about 25% (Michigan Ch. 47); Riche-Cannieu up to 70% (Janis Ch. 94), about 70% (Michigan Ch. 47), 50% to 77% (Primus).",
]
# keep the additions that later chapters (ch078, ch088 on 2026-10-23) made to notes this plan also touches (scripts/carry.py)
import carry; carry.apply(92, UPD)
NOTES = NOTES + ["2026-10-25: a rebuild of this plan had reverted the 2026-10-23 additions of ch078 and ch088 on 25 shared notes; carry.py restores them from those chapters' packages (Janis Table 70.x on l5mWTa69s2 taken whole from ch078)."]
