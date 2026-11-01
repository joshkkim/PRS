import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Gap-check of the existing 99-note set against the anatomy lines of the Hoppe in-service review (Hand nerves, Hand fractures, Congenital hand) and the anatomy items of the ISE Hand nerves deck", "Grabb ch 78 figures 78.1 to 78.7, re-read from the PDF to decide which cards each figure illustrates"]
H = " [Hoppe in-service review]"
XT = {}
BR = "!!PSU::Board.Recall::Hand"
def F(n, cap, w=450): return f'Figure 78.{n}. {cap}<br><img src="GrabbSmith9_ch78_fig78.{n}.png" style="width: {w}px;">'
F1 = F(1, "Right forearm demonstrating flexor carpi radialis, palmaris longus tendon, flexor-pronator mass, mobile wad, and biceps tendon.")
F2 = F(2, "Key external wrist anatomy showing carpal bony landmarks, Lister tubercle, Kaplan cardinal line, flexor carpi radialis, and the distal palmar crease.")
F3 = F(3, "Radial wrist surface anatomy with the radial styloid, scaphoid and trapezium, the EPL and EPB/APL ridges, and the dorsal branch of the radial artery.")
F6 = F(6, "The extrinsic wrist, thumb, and finger extensors organized into six compartments, continuing over the digit as the extensor hood.", 500)
F7 = F(7, "The flexor digitorum superficialis splits near its insertion (Camper chiasm), permitting flexor digitorum profundus to pass superficially to the distal phalanx.", 500)

MED = "Course of median n. at elbow -> medial to brachial a. which is medial to biceps tendon; at cubital fossa dives through lacertus fibrosis to lie anterior to brachialis muscle; enters forearm between superficial and deep heads of pronator teres muscle"+H
NEW = [
dict(t="At the elbow the median nerve lies {{c1::medial::medial/lateral}} to the brachial artery, which lies medial to the biceps tendon.", a=MED, g=F1, tags=[BR]),
dict(t="The median nerve enters the forearm between the superficial and deep heads of the {{c1::pronator teres}}.",
     x="at the cubital fossa it passes under the lacertus fibrosus, anterior to the brachialis", a=MED, tags=[BR]),
dict(t="Within the median nerve at the wrist, the motor fibers lie {{c1::volar and radial}}.", a="Motor fibers of median nerve located volar and radial"+H, tags=[BR]),
dict(t="Within the ulnar nerve at the wrist, the motor fibers lie {{c1::dorsal and ulnar}}.", a="Motor fibers of ulnar nerve located dorsal and ulnar"+H, tags=[BR]),
dict(t="The {{c1::posterior}} cord of the brachial plexus gives the radial, axillary, subscapular, and thoracodorsal nerves.",
     x="lateral cord: musculocutaneous and median<br>medial cord: median and ulnar",
     a="Posterior cord -> radial, axillary, subscapular, thoracodorsal nerves<br>Lateral cord -> median, musclulocutaneous nerves<br>Medial cord -> median/ulnar nerves"+H, tags=[BR]),
dict(t="After musculocutaneous nerve injury the elbow can still be flexed in pronation by the {{c1::brachioradialis}}.",
     x="radial nerve innervated", a="In injury to musculocutaneous nerve, pt able to flex elbow in pronanted position due to brachioradialis (radial n.)"+H, g=F1, tags=[BR]),
dict(t="The median-innervated muscle that can be tested in isolation is the {{c1::abductor pollicis brevis}}.", a="Median nerve innervated muscle that can be tested separately is AbPB"+H, tags=[BR]),
dict(t="The landmark for a radial sensory nerve block at the wrist is the {{c1::radial styloid}}.", a="Radial styloid landmark for radial sensory n. block"+H, g=F3, tags=[BR]),
dict(t="Carpal ossification begins with the capitate and hamate and ends with the {{c1::pisiform}}.",
     x="order: capitate and hamate, triquetrum, lunate, trapezium, trapezoid, scaphoid, pisiform",
     a="Order of ossification of carpal bones: capitate/hamate -> triquetrum -> lunate -> trapezium -> trapezoid -> scaphoid -> pisiform"+H, tags=[BR]),
dict(t="The thumb MCP joint and the finger interphalangeal joints are {{c1::hinge}} joints, whereas the finger MCP joints are condyloid.",
     x="thumb CMC: saddle joint", a="CMCJ -> saddle joint<br>MCPJ thumb, IPJ other digits -> Hinge joint<br>MCPJ fingers and wrist joints -> condyloid joint"+H, tags=[BR]),
dict(t="Flexor pulleys {{c1::A2 and A4}} attach to bone, whereas A1, A3, and A5 attach to the volar plates.",
     x="strength, strongest first: A2, A1, A4",
     a="Pulleys A2 and A4 attach to bone. Pulleys A1, A3, and A5 are attached to the volar plates at their respective joints. The strength of pulleys, in order from strongest to weakest, are the A2, A1, and A4 pulleys. The pulleys attached to bone have a higher breaking strength compared with those attached to the volar plates. [ASPS in-service rationale]", tags=[BR]),
]

UPD = {}
for g, fig in (("S75WE9ogw8", F1), ("ObAcPHGcMD", F1), ("v6oXKPfEHP", F1),
               ("FXeyiSuLKs", F2), ("OW2VJLyV9E", F2), ("kB6UOJvOam", F2),
               ("4AK0QFH05a", F3),
               ("2FAC4VpzD0", F6), ("SKGLbOupL9", F6), ("eJXsIUysdv", F6), ("ZLr4XE6tfK", F6),
               ("0BB3m8fAeq", F7), ("uIAFBChFAB", F7)):
    UPD[g] = dict(add=dict(g=fig))
DUP_OK = []
NOTES = [
 "Gap-check only: the chapter already had 99 notes from Grabb. Ten anatomy facts from the Hoppe in-service review and one from the in-service Hand tendon deck (pulley attachments) that were not carded anywhere were added.",
 "Figures: the seven Grabb ch 78 figures were already in the collection on 30 notes. Each was re-read from the PDF and propagated to 13 more cards whose tested structure is visible in it; three new cards carry figures 78.1 and 78.3.",
 "Not carded here: the compression neuropathy lines of the Hoppe review (Osborne ligament, arcade of Frohse, ligament of Struthers, anterior and posterior interosseous nerve syndromes, radial tunnel, pronator syndrome, intersection syndrome, thoracic outlet). They belong to a chapter that has no card set yet and are a ready-made list for it.",
 "Two Hoppe lines on radial nerve position (between ECRB and EDC in the forearm, between triceps and brachialis in the arm) were not carded: the wording is too compressed to card without a textbook sentence to confirm it.",
]

# ---- 2026-10-23 update run 2 (passes in ch078_r2.py)
exec(compile(open(os.path.expanduser("~/mnt/Anki/_ClaudeProject/chapters/plans/ch078_r2.py")).read(), "ch078_r2.py", "exec"))
exec(compile(open(os.path.expanduser("~/mnt/Anki/_ClaudeProject/chapters/plans/ch078_r2p2.py")).read(), "ch078_r2p2.py", "exec"))
exec(compile(open(os.path.expanduser("~/mnt/Anki/_ClaudeProject/chapters/plans/ch078_r2p3.py")).read(), "ch078_r2p3.py", "exec"))
# ---- the full figure scope restated as a literal for scripts/figmanifest.py (equal to the list the passes build)
assert FIGSCOPE == ["grabb 78", "janis 70", "janis 71", "michigan 38", "neligan V6-1", "neligan V6-2", "neligan V6-3", "primus 1", "primus 2", "primus 3", "primus 4", "primus 5", "primus 6", "primus 7", "primus 8", "primus 9", "netter 421", "netter 422", "netter 423", "netter 424", "netter 425", "netter 426", "netter 427", "netter 428", "netter 431", "netter 432", "netter 433", "netter 434", "netter 435", "netter 436", "netter 437", "netter 438", "netter 440", "netter 449", "netter 450", "netter 457", "netter 458", "netter 461", "netter 463", "netter 464", "netter 468"], FIGSCOPE
FIGSCOPE = ["grabb 78", "janis 70", "janis 71", "michigan 38", "neligan V6-1", "neligan V6-2", "neligan V6-3", "primus 1", "primus 2", "primus 3", "primus 4", "primus 5", "primus 6", "primus 7", "primus 8", "primus 9", "netter 421", "netter 422", "netter 423", "netter 424", "netter 425", "netter 426", "netter 427", "netter 428", "netter 431", "netter 432", "netter 433", "netter 434", "netter 435", "netter 436", "netter 437", "netter 438", "netter 440", "netter 449", "netter 450", "netter 457", "netter 458", "netter 461", "netter 463", "netter 464", "netter 468"]
