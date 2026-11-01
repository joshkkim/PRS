import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Grabb ch8 (already carded)", "Janis ch94 Nerve Injuries", "Michigan ch42 nerve injury section"]
J = " [Janis Ch. 94]"; M = " [Michigan Ch. 42]"
XT = dict(j=upd.tag("janis", 94), m=upd.tag("michigan", 42))
T422 = ('<b>Table 42-2. Nerve injury classification.</b><br><table border="1" cellpadding="3" style="border-collapse:collapse;"><tr><th>Sunderland</th><th>Seddon</th><th>Myelin</th><th>Axon</th><th>Endoneurium</th><th>Perineurium</th><th>Epineurium</th></tr>'
        '<tr><td>I</td><td>Neuropraxia</td><td>+/-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>II</td><td>Axonotmesis</td><td>+</td><td>+</td><td>-</td><td>-</td><td>-</td></tr>'
        '<tr><td>III</td><td>Neurotmesis</td><td>+</td><td>+</td><td>+</td><td>-</td><td>-</td></tr><tr><td>IV</td><td>Neurotmesis</td><td>+</td><td>+</td><td>+</td><td>+</td><td>-</td></tr>'
        '<tr><td>V</td><td>Neurotmesis</td><td>+</td><td>+</td><td>+</td><td>+</td><td>+</td></tr><tr><td>VI</td><td>Mixed</td><td>+/-</td><td>+/-</td><td>+/-</td><td>+/-</td><td>+/-</td></tr></table>+, injured; -, not injured.' + M)
T421 = ('<b>Table 42-1. Nerve fiber classification.</b><br><table border="1" cellpadding="3" style="border-collapse:collapse;"><tr><th>Fiber</th><th>Function</th><th>Diameter</th><th>Conduction velocity</th></tr>'
        '<tr><td>A alpha</td><td>Motor, extrafusal muscle fibers</td><td>Large</td><td>High</td></tr><tr><td>A beta</td><td>Touch, pressure</td><td>Large</td><td>High</td></tr><tr><td>A gamma</td><td>Proprioception and motor, intrafusal fibers</td><td>Large</td><td>High</td></tr>'
        '<tr><td>A delta</td><td>Pain, temperature</td><td>Large</td><td>High</td></tr><tr><td>B</td><td>Preganglionic autonomic</td><td>Small</td><td>Low</td></tr><tr><td>C</td><td>Pain, temperature</td><td>Small</td><td>Low</td></tr></table>' + M)
NEW = [
dict(t="The cell body of a motor neuron lies in the {{c1::ventral horn}} of the spinal cord, and that of a sensory neuron in the {{c2::dorsal root ganglion}}.",
     m="The large, multipolar cell body of the motor neuron is located within the ventral horn of the spinal cord. The pseudounipolar cell body of the sensory neuron is located within the dorsal root ganglion."+M),
dict(t="Nodes of Ranvier raise conduction velocity from 1 m/s to over 100 m/s by {{c1::saltatory}} conduction.",
     m="Schwann cells are separated from one another by a small gap (node of Ranvier), which increases conduction velocity from 1 m/s to over 100 m/s by allowing action potentials to jump from node to node in a process known as saltatory conduction."+M),
dict(t="Pain and temperature are carried by {{c1::A delta}} and {{c1::C}} nerve fibers.", m=T421),
dict(t="{{c1::C}} fibers are the unmyelinated nerve fibers, with small diameter and low conduction velocity.", m="C Group: small diameter, low conduction velocity, and unmyelinated."+M+"<br>"+T421),
dict(t="The connective tissue sutured in a fascicular nerve repair is the {{c1::perineurium}}, and in an epineural repair the {{c2::epineurium}}.",
     m="Perineurium: surrounds individual fascicles within the nerve. The substance that is sutured together in fascicular repair. Epineurium: the substance that is sutured together in epineural repair."+M,
     j="Perineurium: sutured in fascicular repair. Outer epineurium: sutured in epineurial repair."+J),
dict(t="The {{c1::mesoneurium}} is the outermost connective tissue layer of a nerve, carrying its segmental blood supply and allowing nerve gliding.",
     m="Mesoneurium: outermost layer of connective tissue analogous to the mesentery of the intestine. Contains the segmental blood supply of the nerve and is continuous with the epineurium."+M,
     j="Mesoneurium: outer adventitial layer of nerve. Critical for nerve excursion and gliding."+J),
dict(t="Wallerian degeneration can involve up to {{c1::2 cm}} of the proximal nerve stump.", m="Wallerian degeneration occurs at and distal to the site of nerve injury (may also involve up to 2 cm of the proximal stump)."+M),
dict(t="A growth cone with axonal sprouts forms at the proximal nerve segment within {{c1::24 hours}} of injury.",
     m="Within 24 hours post-injury, a growth cone is formed at the proximal nerve segment containing an abundance of axonal sprouts."+M,
     j="Growth cone formed by individual regenerating axons creating numerous axonal sprouts (5 to 24 hours after injury)."+J),
dict(t="About {{c1::50%}} of regenerating axonal sprouts make incorrect connections.", j="Approximately 50% of axonal sprouts make incorrect connections."+J),
dict(t="In adults, axons regenerate at about {{c1::1 mm}} per day, or roughly 1 inch per month.", x="children: 1 to 3 mm per day",
     j="Axonal regeneration occurs at the rate of 1 mm/day or roughly 1 inch/month in adults; 1 to 3 mm/day in children."+J),
dict(t="A minimum of {{c1::25%}} of motor endplates is required for functional muscle contraction.",
     j="Denervated muscles lose 1% of motor endplates per week. A minimum of 25% of motor endplates are required for functional muscle contraction."+J),
dict(t="Functional reinnervation of motor endplates is possible up to {{c1::18 months}} after injury.", x="atrophy and fibrosis complete by 2 to 3 years",
     j="Functional reinnervation of the motor endplates is possible up to 18 months after injury. Muscle denervation results in atrophy and interstitial fibrosis that is complete by 2 to 3 years after injury."+J),
dict(t="Sensory nerve repair delayed more than {{c1::1 year}} achieves only protective sensation.", j="Delayed repairs (after more than 1 year): only protective sensation achieved."+J),
dict(t="Nerve repair outcomes are best in patients younger than {{c1::20 years}}.", j="Outcomes are improved with younger age (under 20 years) and directed exercise/therapy."+J),
dict(t="{{c1::Berrettini}} connections are sensory connections between the ulnar and median nerves in the palm.", x="present in about 80% of cadaver specimens",
     j="Berrettini's connection: sensory connections between the ulnar and median nerves in the palm. Present in approximately 80% of all cadaver specimens."+J),
dict(t="Nerve ends can be safely mobilized {{c1::1 to 2 cm}} to reduce tension on a repair.", x="4 to 25% of nerve length",
     j="Proximal and distal nerve can be safely mobilized for 1 to 2 cm (4 to 25% of nerve length) to allow increased length and decreased tension on repair."+J),
dict(t="A closed nerve injury is followed with serial examinations for {{c1::10 to 12 weeks}}, with electrodiagnostic studies at 12 weeks.",
     j="Unexplored, closed injuries: serial examinations for 10 to 12 weeks to assess recovery and allow for effective electrodiagnostic studies at 12 weeks."+J),
dict(t="Primary nerve repair of a sharp, clean laceration is ideally done within the first {{c1::24 hours}}.", x="contaminated or wide zone of injury: tag ends for secondary repair",
     j="Primary repair: ideal to occur within the first 24 hours for potential primary end-to-end direct nerve repair. Best for sharp lacerations, clean wounds, minimal to no crush component."+J),
dict(t="{{c1::Neurotization}} is direct implantation of the proximal nerve into the target muscle.", j="Neurotization: direct implantation of proximal nerve into target muscle."+J),
]
UPD = {g: dict(add=dict(m=T422)) for g in ['wFLfKNt6Y[', 'fSXO?I!ur%', 'E:oF!}i5xw', 'JjU=QgJ}#v', 'n/6dXDs<nh', 'Bw+/E{BX*~']}
NOTES = ["Grabb ch8 and most of Janis ch94 were already carded; this pass adds nerve anatomy, fiber types and a few regeneration numbers, and puts the Michigan classification table on the six Sunderland-degree cards.",
         "Seddon mapping differs between books (Grabb: degrees II to IV are axonotmesis; Janis and Michigan: degree II only). The existing cards follow Grabb and were left as written."]
_drop = ("A growth cone", "About {{c1::50%}}", "In adults, axons", "A minimum of", "Functional reinnervation", "Sensory nerve repair delayed", "Nerve repair outcomes", "{{c1::Berrettini}}", "Nerve ends can be safely", "A closed nerve injury", "Primary nerve repair of a sharp")
NEW = [c for c in NEW if not c["t"].startswith(_drop)]
NOTES.append("Eleven drafted Janis ch94 cards were dropped at the dedupe step: the collection already had them.")
