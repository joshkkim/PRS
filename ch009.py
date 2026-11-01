import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Gap-check of the existing 298-note set against the neuroma, amputation-pain and complex regional pain syndrome items in the ISE Hand nerves, Hand fingertip and amputations, Lower extremity, Microsurgery and Local anesthetic decks (2010-2024), and the Hoppe in-service review: Hand nerves"]
I = " [ASPS in-service rationale]"; H = " [Hoppe in-service review]"
XT = {}
BR = "!!PSU::Board.Recall::Peripheral.Nerve"

NEW = [
dict(t="Complex regional pain syndrome type {{c1::I}} has no identifiable nerve involvement, whereas type {{c2::II}} has identifiable nerve involvement.",
     x="type I: reflex sympathetic dystrophy<br>type II: causalgia<br>more common in smokers and in women",
     a="CRPS is divided into two types. Type I occurs without identifiable nerve involvement (also known as reflex sympathetic dystrophy), and Type II has identifiable nerve involvement (causalgia). It is more common in smokers and in women."+I, tags=[BR]),
dict(t="In complex regional pain syndrome, the third phase of a triple-phase bone scan shows increased {{c1::periarticular}} uptake in multiple joints.",
     x="no test is pathognomonic<br>first and second phases: asymmetric flow",
     a="Although no specific test is pathognomonic, triple-phase bone scans are helpful in adding credence to the diagnosis. First- and second-phase bone scans may show asymmetric flow and autonomic dysfunction, while the third phase demonstrates increased periarticular uptake in multiple joints of the affected extremity."+I+"<br>Bone scan may be helpful in diagnosing CRPS"+H, tags=[BR]),
dict(t="Osteopenia on plain radiographs is typical of stage {{c1::II}} complex regional pain syndrome, the dystrophic phase.",
     x="stage I: pain out of proportion, edema, erythema, hyperhidrosis, lasting 3 months<br>stage II: months 3 to 9, stiffness, hard edema, hair loss, osteopenia<br>stage III: atrophic, months 9 to 18, pale cool dry skin, decreased pain",
     a="Osteopenia is related to disuse and is typical in Stage II of complex regional pain syndrome (CRPS). In Stage I, there is extreme pain out of proportion to the injury, hyperesthesia, edema, erythema, and hyperhidrosis, all of which last for 3 months. Stage II is the dystrophic phase and spans between the third and the ninth month. It is characterized by pain, pronounced stiffness, hard edema, altered blood flow, hair loss, decreased moisture, and osteopenia visible on plain x-ray study. Stage III starts at approximately the ninth month and lasts until 18 months after onset. It represents the atrophic phase, which features increased stiffness and pale, cool, and dry skin, but decreased pain."+I, tags=[BR]),
dict(t="The most common causative event for complex regional pain syndrome is a {{c1::fracture}}.",
     x="women to men 3:1 to 4:1<br>upper extremity more often than lower",
     a="Women are more frequently affected than men, with a ratio of 3:1 to 4:1; the upper extremity is involved more frequently than the lower extremity; and fracture is the most common causative event."+I, tags=[BR]),
]

UPD = {
 "PsbNdL5ISO": dict(add=dict(a="Stellate ganglion blocks may be used to anesthetize the stellate ganglion, which is a cluster of sympathetic nerves at the base of the neck, in an effort to decrease the overactivity of the sympathetic nerves seen in CRPS."+I), tags_add=[BR]),
 "VhG0gapTSz": dict(add=dict(a="C fibers have an afferent function in the mediation of pain (and itch), but also an efferent neurosecretory function. They release neuropeptides such as substance P and calcitonin-gene-related peptide (CGRP). The presence of these neuropeptides might explain trophic and autonomic symptoms such as swelling, erythema, and hyperhidrosis."+I), tags_add=[BR]),
 "UTFzYddn2e": dict(add=dict(a="Administration of 500 mg vitamin C daily was found to significantly decrease the incidence of CRPS in patients with distal radius fracture. The authors recommend treatment for 50 days."+I)),
}
DUP_OK = []
NOTES = [
 "Gap-check only: the chapter already had 298 notes. Neuroma, targeted muscle reinnervation, regenerative peripheral nerve interface, desensitization and gabapentinoid items in the in-service decks were already carded; the four missing facts were all complex regional pain syndrome (types, bone scan, stages, epidemiology).",
 "Nerve-gap, nerve-transfer and compression items in the Hand nerves deck belong to the nerve repair and hand chapters and were not carded here.",
 "The in-service item on botulinum toxin around the palmar digital vessels for Raynaud phenomenon is not carded anywhere in the collection; it belongs with a hand vascular chapter that has no card set yet.",
]

# ======================= v15 figure rerun (2026-10-08): figures and tables only, no new cards, no Text or Extra change =======================
import figrun
SOURCES += ["Figure rerun 2026-10-08 (figures and tables only): Grabb ch9 figures and Table 9.1; Janis ch84 and ch87 (figures 84.1, 84.2, 87.1, Tables 87.1 to 87.5)",
            "Neligan V4 ch6.1, 6.2, 6.3 and V6 ch31 and ch40 figures and tables; Green's ch50 and ch53 figures and tables; Netter plates BP 12, 405, 406, 473, 474",
            "single figures borrowed from Grabb ch8 (existing files), Janis ch71, 83, 94, Michigan ch41, Neligan V1 ch21 and V6 ch22 (and Table 22.4), Green's ch1, 21, 28, 49"]
_TB = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
def _fig(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
def _tbl(cap, head, rows, foot=""):
    h = _TB + ("<tr>" + "".join(f"<th>{c}</th>" for c in head) + "</tr>" if head else "") + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</table>"
    return f"<b>{cap}</b><br>{h}" + (f"<br>{foot}" if foot else "")
_TJ84 = upd.tag("janis", 84); _TJ87 = upd.tag("janis", 87); _TJ94 = upd.tag("janis", 94); _TJ71 = upd.tag("janis", 71); _TJ83 = upd.tag("janis", 83)
_TM41 = upd.tag("michigan", 41)
_TG1 = upd.tag("greens", 1); _TG21 = upd.tag("greens", 21); _TG28 = upd.tag("greens", 28); _TG49 = upd.tag("greens", 49); _TG50 = upd.tag("greens", 50); _TG53 = upd.tag("greens", 53)
_G = "GrabbSmith9_ch09_fig9."
_GC = {1: ("Diagnostic criteria for symptomatic neuroma.", 500), 2: ("Surgical techniques categorized based on availability of the distal nerve end.", 500),
       3: ("Scenarios where the distal nerve is intact, including neuroma in continuity (A), and active reconstructive techniques after resection of the neuroma (B).", 500),
       4: ("Surgical options when the distal target is unavailable for reconstruction after neuroma excision.", 450),
       5: ("Cable autograft from the sural nerve donor site for reconstruction of the tibial nerve.", 450),
       6: ("Symptomatic neuroma of the medial antebrachial cutaneous nerve before excision (A), excision back to healthy fascicles (B), and reconstruction with nerve allograft (C) across a 4 cm gap (D).", 450),
       7: ("Neuroma-in-continuity of the second intermetatarsal plantar nerve (A), and excision with allograft and connector-assisted neurorrhaphy across a 4 cm gap (B).", 450),
       8: ("Painful digital neuromas of the index finger previously treated with traction neurectomy (A), and centrocentral neurorrhaphy performed between the digital nerves (B).", 450),
       9: ("Large symptomatic sciatic neuroma after above-knee amputation (A), excision back to healthy fascicles (B), internal neurolysis into four fascicular groups reconstructed with relocation nerve grafting using long allografts (C), and distal allograft ends buried deep into muscle away from the prosthesis working surface (D).", 450),
       10: ("Neuroma of a radial sensory nerve branch (A), and end-to-side neurorrhaphy to the adjacent intact radial sensory nerve branch after resection (B).", 450),
       11: ("Nerve cap reconstruction of symptomatic digital nerve neuromas of the thumb after prior amputation (A-C).", 300),
       12: ("Median neuroma after midforearm injury treated with implantation into muscle (A), excision to healthy fascicles with preparation of a free skeletal muscle graft (B), and the completed regenerative peripheral nerve interface (C).", 300),
       13: ("Targeted muscle reinnervation demonstrating the size mismatch of the larger donor and smaller recipient motor nerve.", 450),
       14: ("Ring finger ray amputation with dissection of the radial and ulnar digital nerves (A), and targeted muscle reinnervation of the ulnar digital nerve to a motor branch of the dorsal interosseous muscle (B).", 450),
       15: ("Targeted muscle reinnervation combined with a vascularized regenerative peripheral nerve interface, showing size mismatch of the larger proximal mixed nerve and smaller distal motor target nerve.", 450),
       16: ("The transferred nerve coaptation wrapped with a vascularized but freshly denervated muscle cuff to completely cover the coaptation.", 450)}
_K = {f"G{n}": ("g", _fig(f"Figure 9.{n}. {c}", f"{_G}{n}.png", w), f"{_G}{n}.png", []) for n, (c, w) in _GC.items()}
_K["T91"] = ("g", _tbl("Table 9.1. Categorization of surgical intervention for painful neuroma.", ["Passive/Ablative", "Active/Reconstructive"],
             [["Excision only or traction neurectomy", "Hollow tube reconstruction"], ["Excision and implantation (muscle, bone)", "Allograft or autograft reconstruction"],
              ["Centrocentral connector-assisted neurorrhaphy", '"End-to-side" neurorrhaphy'], ["Nerve cap", "TMR"], ["Relocation nerve grafting", "RPNI"]]), "Table 9.1.", [])
# Grabb ch8 figures already in the collection under pasted file names (identified by the caption that follows each image on the hand-written ch8/ch9 notes)
_F81 = "Grabb Smith 9th I copy-5119638047797692cd0fd117c934dfa3e5ff0e7c.png"; _F82 = "Grabb Smith 9th I copy 2.png"
_K["G81"] = ("g", _fig("Figure 8.1. Nerve anatomy. The normal peripheral nerve consists of myelinated and unmyelinated axons organized into bundles of fascicles. Peripheral neural tissue is supported by three major connective tissue sheaths: the endoneurium, perineurium, and epineurium.", _F81), _F81, [])
_K["G82"] = ("g", _fig("Figure 8.2. Direct nerve coaptation. A. In an epineural repair, the fascicles must be appropriately trimmed so that they do not buckle, which will result in misdirection of the regenerating fibers. B. Well-performed nerve repairs will result in good alignment of fascicles without the need for fascicular sutures.", _F82), _F82, [])
# Janis (col j)
for k, cap, f, w, tg in [
    ("J841", "Figure 84.1. A fish-mouth incision design creates volar and dorsal skin flaps for amputation stump coverage. The volar skin flap should be designed slightly longer, such that it can be wrapped over the distal stump, to provide more durable and sensate coverage.", "Janis_ch084_fig84.1.png", 450, _TJ84),
    ("J842", "Figure 84.2. A, Racquet-shaped incision for ray amputation. B, Metacarpal transposition and C, deep transverse intermetacarpal ligament (DTIL) reconstruction are two techniques that can be used to stabilize the palm and close the gap that results from central (long and ring finger) ray amputations.", "Janis_ch084_fig84.2.png", 300, _TJ84),
    ("J871", "Figure 87.1. Schematic of targeted muscle reinnervation technique. A, Muscle segment innervated by single motor nerve and a newly amputated major mixed nerve. B, The motor nerve innervating the target muscle segment is divided, creating a denervated muscle segment (shaded area), and the nerves are coapted. C, After targeted muscle reinnervation, the major mixed nerve reinnervates the target muscle segment.", "Janis_ch087_fig87.1.png", 300, _TJ87),
    ("J941", "Figure 94.1. Nerve anatomy and regeneration. A, The normal nerve consists of myelinated and unmyelinated axons. B, When a myelinated axon is injured, degeneration occurs distally and for a variable distance proximally. C, Multiple regenerating fibers sprout from the proximal axon, forming a regenerating unit. A growth cone at the tip of each regenerating fiber samples the environment and advances the growth process distally. D, Schwann cells eventually myelinate the regenerating fibers. E, Because it is from a single nerve fiber, a regenerating unit that contains several fibers is formed, and each fiber is capable of functional connections.", "Janis_ch094_fig94.1.png", 500, _TJ94),
    ("J942", "Figure 94.2. Nerve suturing techniques.", "Janis_ch094_fig94.2.png", 450, _TJ94),
    ("J7124", "Figure 71.24. Tinel's sign, suggestive of carpal tunnel syndrome.", "Janis_ch071_fig71.24.png", 300, _TJ71),
    ("J833", "Figure 83.3. The Oberlin transfer involves coapting flexor carpi ulnaris motor fascicles from the ulnar nerve to the biceps branch of musculocutaneous. The double fascicular transfer combines this with transfer of flexor carpi radialis motor fascicles from the median nerve to brachialis branch.", "Janis_ch083_fig83.3.png", 450, _TJ83)]:
    _K[k] = ("j", _fig(cap, f, w), f, [tg])
_DN = ["Donor nerve", "Target motor nerve branch"]
_K["JT871"] = ("j", _tbl("Table 87.1. Nerve transfers for below-knee amputation TMR.", _DN, [["Posterior tibial", "Medial or lateral gastrocnemius"], ["", "Tibialis posterior"], ["", "Medial or lateral soleus"],
               ["Deep peroneal", "Tibialis anterior"], ["", "Peroneus longus"], ["", "Peroneus brevis"], ["", "Medial soleus"], ["Superficial peroneal", "Peroneus longus"], ["", "Peroneus brevis"], ["Sural", "Tibialis posterior"], ["", "Soleus"]]), "Table 87.1.", [_TJ87])
_K["JT872"] = ("j", _tbl("Table 87.2. Nerve transfers for above-knee amputation TMR.", _DN, [["Tibial component of sciatic nerve", "Biceps femoris"], ["Common peroneal component of sciatic nerve", "Semitendinosus"], ["Saphenous", "Gracilis"]]), "Table 87.2.", [_TJ87])
_K["JT873"] = ("j", _tbl("Table 87.3. Nerve transfers for forequarter amputation TMR.", _DN, [["Median nerve", "Pectoralis major"], ["Musculocutaneous nerve", "Clavicular head nerve branch of pectoralis major"], ["Ulnar nerve", "Pectoralis minor"], ["Radial nerve", "Long thoracic"], ["", "Thoracodorsal"]]), "Table 87.3.", [_TJ87])
_K["JT874"] = ("j", _tbl("Table 87.4. Nerve transfers for transhumeral amputation TMR.", _DN, [["Medial antebrachial cutaneous nerve", "End-to-side motor nerve branch of distal brachialis"], ["Lateral antebrachial cutaneous nerve", "Motor nerve branch of radial nerve innervating brachialis"],
               ["Median nerve", "Musculocutaneous nerve motor branch to short head of biceps brachii"], ["Ulnar nerve", "Musculocutaneous nerve motor branch to brachialis"], ["Musculocutaneous nerve", "End-to-side musculocutaneous motor nerve branch of long head of biceps brachii"], ["Radial nerve", "Motor nerve branch of lateral head of triceps"]]), "Table 87.4.", [_TJ87])
_K["JT875"] = ("j", _tbl("Table 87.5. Nerve transfers for transradial amputation TMR.", _DN, [["Median nerve", "Flexor digitorum superficialis"], ["Ulnar", "Flexor carpi ulnaris"], ["Superficial radial nerve", "Anterior interosseous nerve"], ["", "Flexor digitorum profundus"]]), "Table 87.5.", [_TJ87])
# Michigan (col m)
_K["M415"] = ("m", _fig("Figure 41-5. Anatomy of the amputated finger. Knowing the anatomy of the amputated digit will make replantation faster.", "Michigan_ch041_fig41.5.png"), "Michigan_ch041_fig41.5.png", [_TM41])
# Netter (col n)
for k, n, t in [("NET12", "BP12", "Plate BP 12. Features of a typical peripheral nerve."), ("NET405", "405", "Plate 405. Cutaneous nerves and superficial veins of proximal upper limb."),
                ("NET406", "406", "Plate 406. Cutaneous nerves and superficial veins of forearm and hand."), ("NET473", "473", "Plate 473. Superficial nerves and veins of lower limb: anterior view."),
                ("NET474", "474", "Plate 474. Superficial nerves and veins of lower limb: posterior view.")]:
    _K[k] = ("n", _fig("Netter " + t, f"Netter_plate{n}.png", 500), f"Netter_plate{n}.png", [])
# Neligan (col a, no cross-tag namespace)
_N4 = "Neligan_V4_chV4-6."; _N6 = "Neligan_V6_chV6-"; _N1 = "Neligan_V1_chV1-21_fig21."
for k, cap, f, w in [
    ("N611", "Neligan V4 Figure 6.1.1. (A) A transection injury to a peripheral nerve results in degeneration of the axon distal to the site of transection (Wallerian degeneration). (B) The Schwann cells along this distal segment of the axon survive, upregulate, and produce nerve growth factor, while the axons of the proximal segment produce sprouts for distal regeneration. (C) When neural regeneration proceeds unimpeded, the axons will return to their distal target organ, with the creation of an in-continuity neuroma. (D) When neural regeneration is impeded by scar tissue from the injury, distal regeneration does not occur and an end-bulb neuroma forms.", _N4 + "1_fig6.1.1.png", 500),
    ("N612", "Neligan V4 Figure 6.1.2. Identification and excision of a terminal SPN neuroma in a patient with chronic RLP and PLP following a BKA.", _N4 + "1_fig6.1.2.png", 300),
    ("N613", "Neligan V4 Figure 6.1.3. (A) Patient with a symptomatic sciatic nerve stump neuroma is accessed proximally in the posterior thigh. The CPN and tibial components of the nerve are separated. Nearby motor branches to the medial and lateral hamstring groups are identified for TMR. (B) TMR performed between the CPN and a motor branch to the biceps femoris and the tibial nerve to a motor branch to the semimembranosus.", _N4 + "1_fig6.1.3.png", 300),
    ("N614", "Neligan V4 Figure 6.1.4. (A) Patient with a symptomatic sciatic nerve stump neuroma is accessed proximally in the posterior thigh. The CPN and tibial components of the nerve are separated. Nearby motor branches to the medial and lateral hamstring groups are identified for TMR and muscle grafts prepared to wrap the coaptations for RPNI effect. (B) TMR performed between the CPN and a motor branch to the biceps femoris and the tibial nerve to a motor branch to the semimembranosus with both coaptations wrapped with a muscle graft to give an RPNI effect to capture any escaping sprouting axons.", _N4 + "1_fig6.1.4.png", 300),
    ("N621", "Neligan V4 Figure 6.2.1. During the amputation, the superficial peroneal nerve, saphenous nerve, and tibial nerve are identified and dissected out to length to allow for transfer.", _N4 + "2_fig6.2.1.png", 300),
    ("N622", "Neligan V4 Figure 6.2.2. (A) Schematic of right lower extremity demonstrating the oblique incision underneath the fibular head to access the common peroneal nerve to allow for interfascicular transfer and a nerve coaptation away from the weight-bearing stump. (B) Schematic demonstrating the transposition of the distal sensory portion of the superficial peroneal nerve into common peroneal access incision. An interfascicular dissection is performed and with a nerve stimulator, a motor branch to an expendable muscle, most commonly in our practice the extensor digitorum longus, is identified. The nerve coaptation is performed between the distal sensory component of the superficial peroneal nerve and the selected motor branch.", _N4 + "2_fig6.2.2.png", 500),
    ("N623", "Neligan V4 Figure 6.2.3. (A) Decompression and identification of the common peroneal nerve for interfascicular nerve transfer. (B) Transposition of the distal sensory component of the superficial peroneal nerve to allow for transfer to a nerve stimulator-identified motor branch to the extensor digitorum longus.", _N4 + "2_fig6.2.3.png", 450),
    ("N624", "Neligan V4 Figure 6.2.4. The superficial peroneal nerve TMR can be performed distally in the stump by identifying a motor branch to the lateral compartment, generally peroneus brevis, via retrograde dissection on the undersurface of the muscle.", _N4 + "2_fig6.2.4.png", 300),
    ("N625", "Neligan V4 Figure 6.2.5. The tibial nerve TMR can be performed to a motor branch to the deep or superficial posterior compartment by performing retrograde dissection along the course of the tibial nerve.", _N4 + "2_fig6.2.5.png", 300),
    ("N626", "Neligan V4 Figure 6.2.6. (A) The interval between the deep and superficial posterior compartments can be opened up to allow for identification of a motor branch for a saphenous nerve TMR. (B) Saphenous nerve TMR to a motor branch to tibialis posterior.", _N4 + "2_fig6.2.6.png", 450),
    ("N627", "Neligan V4 Figure 6.2.7. The common peroneal nerve, tibial nerve, and saphenous nerve are dissected out with length when performing a knee disarticulation.", _N4 + "2_fig6.2.7.png", 300),
    ("N628", "Neligan V4 Figure 6.2.8. (A) Transposition of the CPN to the tibial nerve tunnel allows for TMR to a motor branch to a muscle in the posterior compartments, similar to the tibial nerve in a BKA. (B) CPN TMR for a KDA.", _N4 + "2_fig6.2.8.png", 450),
    ("N629", "Neligan V4 Figure 6.2.9. (A) The sciatic nerve is split into the peroneal and tibial components. Motor branches to the hamstring muscles are identified for TMR. (B) Sciatic nerve TMR in an AKA.", _N4 + "2_fig6.2.9.png", 450),
    ("N6210", "Neligan V4 Figure 6.2.10. (A) Identification of superficial peroneal nerve neuroma. (B) Translocation of the superficial peroneal nerve to the common peroneal nerve access incision and identification of motor branch for transfer.", _N4 + "2_fig6.2.10.png", 450),
    ("N6211", "Neligan V4 Figure 6.2.11. (A) Identification of saphenous nerve in the medial distal thigh. Excision of neuroma distally is not necessary. (B) Identification of motor branch to vastus medialis for TMR. (C) Saphenous nerve to motor branch to vastus medialis TMR.", _N4 + "2_fig6.2.11.png", 450),
    ("N6212", "Neligan V4 Figure 6.2.12. (A) Translocation of sural nerve neuroma to a more proximal and lateral incision to be transferred to motor branch to peroneus brevis. (B) Sural nerve TMR to motor branch to peroneus brevis.", _N4 + "2_fig6.2.12.png", 450),
    ("N631", "Neligan V4 Figure 6.3.1. RPNIs of the superficial peroneal nerve (left, complete) and deep peroneal nerve (right, in progress). After excision of neuroma (if present) and trimming the nerve to healthy appearing axons, RPNIs are created by securing the epineurium of the terminal end of the peripheral nerve (or its fascicle) to the epimysium of the skeletal muscle graft using non-absorbable monofilament sutures. The edges of the muscle graft are then secured to each other using non-absorbable monofilament sutures. Final RPNIs are placed in a well-vascularized wound bed and away from sites of compression.", _N4 + "3_fig6.3.1.png", 300),
    ("N632", "Neligan V4 Figure 6.3.2. Symptomatic terminal neuroma of the common peroneal nerve with the distal end embedded in scar tissue (asterisk). Proximal to the site of neuroma and scar tissue, meticulous interfascicular dissection is performed to separate the nerve into its superficial peroneal and deep peroneal components in order to perform fascicular RPNIs.", _N4 + "3_fig6.3.2.png", 300),
    ("N633", "Neligan V4 Figure 6.3.3. Harvest of autologous free skeletal muscle grafts in the direction of the muscle fibers of the donor muscle (e.g., vastus lateralis). Skeletal muscle grafts should be approximately 3.0-4.0 cm long, 1.5-2.0 cm wide, and no more than 0.5 cm thick. Muscle grafts that are too thick, or placed in a poorly vascularized wound bed may degenerate during the imbibition phase of graft survival and undergo central necrosis. In such cases, failure of the RPNI is likely.", _N4 + "3_fig6.3.3.png", 300),
    ("N311", "Neligan V6 Figure 31.1. Principles of surgical intervention in post-traumatic neuropathic pain.", _N6 + "31_fig31.1.png", 450),
    ("NV403", "Neligan V6 Figure 40.3. Multiple digit prostheses for cosmesis.", _N6 + "40_fig40.3.png", 300),
    ("NV404", "Neligan V6 Figure 40.4. In order for surface sensors to accurately record EMG signals, there must be a very tight socket fit. (A) A transhumeral socket with embedded electrodes. (B) The socket of this transhumeral myoelectric prosthesis has matching electrodes with pattern recognition capabilities.", _N6 + "40_fig40.4.png", 450),
    ("NV405", "Neligan V6 Figure 40.5. (A,B) Low-profile sensing electrodes can be embedded into the liners in order to improve signal detection for myoelectric prostheses.", _N6 + "40_fig40.5.png", 450),
    ("NV406", "Neligan V6 Figure 40.6. Regenerative peripheral nerve interface (RPNI). (A) Two sensory nerves after neuroma excision with two free muscle grafts. (B) The free muscle grafts are wrapped around the ends of the terminal nerves to create the RPNI constructs.", _N6 + "40_fig40.6.png", 450),
    ("NV4010", "Neligan V6 Figure 40.10. (A) The fat and fascia of the pectoralis major are raised as medially based adipofascial flaps for (B) interposition between the sternal and clavicular heads for improved signal acquisition.", _N6 + "40_fig40.10.png", 450),
    ("NV4011", "Neligan V6 Figure 40.11. (A) Patient with small humeral remnant undergoing shoulder-level TMR with the incision marked two fingerbreadths caudal to the clavicle. (B) Within the interspace between the clavicular and sternal heads of the pectoralis major, the radial, median, and ulnar nerves are dissected free with hemostats holding them laterally. (C) The musculocutaneous nerve is visible just inferior to the Army-Navy retractor. TMR nerve transfers have been performed to distinct motor nerves to the sternal and clavicular heads of the pectoralis major, along with the thoracodorsal nerve.", _N6 + "40_fig40.11.png", 450),
    ("NV4012", "Neligan V6 Figure 40.12. (A) Anterior exposure of transhumeral TMR with the median, ulnar, and medial antebrachial cutaneous (MABC) nerves dissected free. (B) TMR nerve transfers of the median nerve to the medial head of the biceps, ulnar nerve to the brachialis, and MABC to a secondary motor point within the medial head of the triceps have been performed. (C,D) The radial nerve is transferred to the motor branch to the lateral head of the triceps.", _N6 + "40_fig40.12.png", 450),
    ("NV4013", "Neligan V6 Figure 40.13. (A) In a long transradial amputee, all TMR nerve transfers can be performed through a single volar incision in the proximal forearm with an ulnar curve to gain access to the ulnar nerve and motor branch of the flexor carpi ulnaris (FCU). (B) Median nerve branches of the anterior interosseous nerve (AIN) and the motor branch to the flexor digitorum superficialis (FDS) have been dissected and marked with vessel loops. (C) The ulnar nerve has been dissected, along with a motor branch to the FCU, marked with a vessel loop. (D) TMR nerve transfers are then performed. In this view, the radial sensory nerve will be transferred to the motor branch to FDS, and the median nerve will be transferred to the AIN.", _N6 + "40_fig40.13.png", 450),
    ("NV4014", "Neligan V6 Figure 40.14. In a short transradial amputee, the TMR nerve transfers can be performed through the wound in the acute setting. (A) TMR nerve transfers of the median nerve to AIN and radial sensory nerve to FDS are pictured. (B) The Army-Navy retractor exposes the ulnar to FCU nerve transfer. (C) Primary skin closure has been performed after TMR nerve transfers through the wound.", _N6 + "40_fig40.14.png", 450),
    ("NV4015", "Neligan V6 Figure 40.15. (A) A large radial sensory neuroma has been dissected in the distal forearm. (B) The radial sensory nerve has been mobilized proximally and free muscle graft has been harvested. (C) After neuroma excision, the cut end of the radial sensory nerve is wrapped with the muscle graft to create the RPNI construct.", _N6 + "40_fig40.15.png", 450),
    ("NV4018", "Neligan V6 Figure 40.18. TMR nerve transfers of the digital nerves to motor branches in the hypothenar muscles after amputation of the long and small fingers. (A) Two separate motor branches were identified within the hypothenar muscles as TMR targets. (B) The digital neuromas that used to go to the amputated long finger were dissected and (C) mobilized toward the hypothenar region for TMR.", _N6 + "40_fig40.18.png", 450),
    ("NV4019", "Neligan V6 Figure 40.19. Ray resections of the index and long fingers with acute TMR. (A,B) Motor branches within the lumbricals were identified and marked with vessel loops during the sarcoma resection. (C) TMR nerve transfers of the digital nerves were then performed to the motor branches of the lumbricals, followed by (D) primary closure of the skin.", _N6 + "40_fig40.19.png", 450),
    ("NV4020", "Neligan V6 Figure 40.20. (C) Acute TMR of the volar and dorsal sensory branches of the ulnar nerve has been planned to the anterior interosseous nerve (AIN) as it enters the pronator quadratus, sparing the motor fascicle of the ulnar nerve. (D) TMR nerve transfers of the volar and dorsal sensory fascicles of the ulnar nerve were performed into the AIN. (A,B,E) Partial hand amputation specimen and reverse ulnar forearm flap.", _N6 + "40_fig40.20.png", 450),
    ("NV223", "Neligan V6 Figure 22.3. An anatomical preparation of the palmar communicating branch according to Berrettini in the palm. This variable, although common, anastomosis between the median nerve and the deep ulnar nerve provides a potential pathway for variation in area of finger skin innervation.", _N6 + "22_fig22.3.png", 300),
    ("NV225", "Neligan V6 Figure 22.5. Schematic presentation of a peripheral nerve.", _N6 + "22_fig22.5.png", 450),
    ("NV226", "Neligan V6 Figure 22.6. Principal blood supply of nerve segment, highlighted in red.", _N6 + "22_fig22.6.png", 450),
    ("NV227", "Neligan V6 Figure 22.7. As the nerve is severed (A), activated macrophages and Schwann cells will immediately start the removal of myelin and remnants of the disintegrated axon, to allow for a conducive environment for the regenerating axons (B). Within just a few hours numerous sprouts emerge from the distal part of each axon and form the sprout growth cone that will guide the regeneration process distally (C), until nerve regeneration is complete (D).", _N6 + "22_fig22.7.png", 450),
    ("NV228", "Neligan V6 Figure 22.8. Schematic of damaged structures within an axon according to the classification of Sunderland grades 1-5. Change in color (red) and pattern indicates damage to each structure. Yellow represents an axon and its neuron.", _N6 + "22_fig22.8.png", 450),
    ("NV2210", "Neligan V6 Figure 22.10. A lacerated nerve and the cut-off line for debridement. The dashed line illustrates suggested resection line to reach healthy nerve tissue.", _N6 + "22_fig22.10.png", 450),
    ("NV2211", "Neligan V6 Figure 22.11. Standard epineurial repair with nylon sutures. To get proper fascicular alignment, nerve endings are aligned based on the pattern of the blood vessels within the epineurium.", _N6 + "22_fig22.11.png", 450),
    ("NV2216", "Neligan V6 Figure 22.16. End-to-end coaptation. Note that the epineurial vessels match.", _N6 + "22_fig22.16.png", 450),
    ("NV2217", "Neligan V6 Figure 22.17. Group fascicular repair with nylon sutures. Corresponding groups of fascicles are sutured through the interfascicular epineurium.", _N6 + "22_fig22.17.png", 450),
    ("NV2219", "Neligan V6 Figure 22.19. Schematic presentation of autograft repair. Each segment is coapted to the corresponding group of fascicles of the nerve endings. Note how the individual grafts are applied quite loosely.", _N6 + "22_fig22.19.png", 450),
    ("NV2220", "Neligan V6 Figure 22.20. Course of the sural nerve in the lower leg, shown in orange.", _N6 + "22_fig22.20.png", 300),
    ("NV2221", "Neligan V6 Figure 22.21. Incisions to enable harvest of the sural nerve, shown by dotted lines.", _N6 + "22_fig22.21.png", 300),
    ("NV2222", "Neligan V6 Figure 22.22. Area of diminished or absent sensation after harvest of the sural nerve.", _N6 + "22_fig22.22.png", 300),
    ("NV2223", "Neligan V6 Figure 22.23. Medial antebrachial cutaneous nerve shown in orange, and basilic vein.", _N6 + "22_fig22.23.png", 300),
    ("NV2225", "Neligan V6 Figure 22.25. Lateral antebrachial cutaneous nerve shown in orange and cephalic vein.", _N6 + "22_fig22.25.png", 300),
    ("NV2228", "Neligan V6 Figure 22.28. Superficial sensory branch of the radial nerve.", _N6 + "22_fig22.28.png", 300),
    ("NV2230", "Neligan V6 Figure 22.30. A nerve defect bridged by a nerve conduit.", _N6 + "22_fig22.30.png", 450),
    ("NV2231", "Neligan V6 Figure 22.31. Brain plasticity. Repeated sessions of cutaneous anesthesia of the forearm increase the effects of sensory re-education and result in expansion of representation of the cortical hand. The hand is given more brain space, which enables the improved processing of sensory impulses.", _N6 + "22_fig22.31.png", 450),
    ("N211", "Neligan V1 Figure 21.1. Relationship between muscle function, percentage of intact motor neurons and its correspondence to the Sunderland and Seddon classifications of nerve injury.", _N1 + "1.png", 500),
    ("N212", "Neligan V1 Figure 21.2. Schematic depicting an epineurial (B) versus perineurial (C) repair after transection of the nerve (A). The native artery and the fascicular pattern are used to align the neurorrhaphy properly. The fewest number of 9-0 nylon epineurial sutures that ensure accurate fascicular alignment is advocated.", _N1 + "2.png", 300),
    ("N213", "Neligan V1 Figure 21.3. Good alignment of the fascicles (A) is crucial to optimal outcome, whereas bunching and overlap (B) produces an inferior result.", _N1 + "3.png", 300),
    ("N214", "Neligan V1 Figure 21.4. Nerve autograft. A patient presenting with (A) a neuroma-in-continuity of the median nerve at the level of the carpal tunnel. The neuroma (B) was resected and treated with (C) cable grafting using the medial antebrachial cutaneous nerve (MABC) as a donor.", _N1 + "4.png", 300),
    ("N215", "Neligan V1 Figure 21.5. Nerve allograft. A patient with (A) neuromas of bilateral digital nerves. (B) The neuromas were resected, and allografts of differing diameters were chosen to match the width of the injured nerve.", _N1 + "5.png", 300)]:
    _K[k] = ("a", _fig(cap, f, w), f, [])
# Green's (col a)
for k, cap, f, w, tg in [
    ("GR502", "Green's Figure 50.2. The increased width provided by the metaphysis of the distal radius allows for easier prosthetic suspension with a wrist disarticulation in comparison with a transradial amputation.", "Greens_ch050_fig50.2.png", 300, _TG50),
    ("GR503", "Green's Figure 50.3. Artist's rendition of a planned, elective transradial amputation. A, A fish-mouth incision is designed 1 to 2 cm distal to the level of the planned osteotomies, which are usually 8 cm from the ulnar styloid. B, Soft tissues are elevated, and osteotomies completed with an oscillating saw. C, A myodesis is completed with the deep musculature to the bone. D and E, Superficial musculature is sutured in agonist/antagonist pairing over top, trying to re-create physiologic tension.", "Greens_ch050_fig50.3.png", 500, _TG50),
    ("GR504", "Green's Figure 50.4. A, A major peripheral nerve is split along fascicular planes with careful microsurgical dissection. B, Muscle grafts are sutured to the terminal nerve ends to create regenerative peripheral nerve interfaces (RPNIs).", "Greens_ch050_fig50.4.png", 450, _TG50),
    ("GR505", "Green's Figure 50.5. Intraoperative photo of muscle grafts with split peripheral nerve, in the process of RPNI creation.", "Greens_ch050_fig50.5.png", 300, _TG50),
    ("GR509", "Green's Figure 50.9. Terminal ulnar nerve transferred to the motor branch along undersurface of split pectoralis major, in targeted-muscle reinnervation (TMR) case.", "Greens_ch050_fig50.9.png", 300, _TG50),
    ("GR5010", "Green's Figure 50.10. A body-powered hook terminal device is durable and requires very little maintenance; it is therefore attractive to manual laborers.", "Greens_ch050_fig50.10.png", 300, _TG50),
    ("GR5012", "Green's Figure 50.12. Transhumeral amputees can have reasonable function with the use of a hybrid prosthesis.", "Greens_ch050_fig50.12.png", 300, _TG50),
    ("GR5013", "Green's Figure 50.13. The Utah multielectrode array has become a benchmark for multichannel, high-density neural recordings and is one of the peripheral nerve interfaces being used for prosthetic control.", "Greens_ch050_fig50.13.png", 300, _TG50),
    ("GR531", "Green's Figure 53.1. A, Hand of a patient with complex regional pain syndrome (CRPS) showing swelling and autonomic dysfunction. B, Hand and forearm of a patient with CRPS showing trophic changes and arthrofibrosis.", "Greens_ch053_fig53.1.png", 450, _TG53),
    ("GR532", "Green's Figure 53.2. A, Abnormal central nervous system modulation of afferent sensory stimuli may contribute to the development of a dystrophic response after an injury that produces a peripheral nociceptive focus or trigger. B, Ascending and descending pathways in the spinal cord and brain. PAG, Periaqueductal gray matter; VPL, ventral posterolateral nucleus.", "Greens_ch053_fig53.2.png", 450, _TG53),
    ("GR533", "Green's Figure 53.3. Abnormal physiologic events after trauma are normal; the majority of patients (solid line) recover spontaneously from the trauma. Abnormal prolongation of the intensity of these events and dystrophic pain of varying magnitude and duration (broken lines) are pathologic. Irreversible changes may occur and convert sympathetically maintained pain to sympathetically independent pain.", "Greens_ch053_fig53.3.png", 300, _TG53),
    ("GR535", "Green's Figure 53.5. Plain radiograph of a patient with type 1 complex regional pain syndrome after fracture of the distal ends of the radius and ulna. The fracture line is visible. There is diffuse osteopenia in addition to juxtacortical demineralization and subchondral erosions and cysts.", "Greens_ch053_fig53.5.png", 300, _TG53),
    ("GR536", "Green's Figure 53.6. Three-phase bone scans. A, Phase I, a dynamic phase, evaluates vascular perfusion by visual or quantitative analysis or by uptake of radiotracer after an intravenous injection. Each image represents a 3- to 5-second interval and allows assessment of flow dynamics. B, Phase II, a blood pool image, documents total tissue uptake of tracer during the first 3 to 5 minutes after injection. Phase III is a conventional bone scan (see Fig. 53.7).", "Greens_ch053_fig53.6.png", 300, _TG53),
    ("GR537", "Green's Figure 53.7. Abnormal (phase III) bone scan demonstrating increased periarticular uptake throughout the hand.", "Greens_ch053_fig53.7.png", 300, _TG53),
    ("GR538", "Green's Figure 53.8. Segmental periarticular uptake confined to a digit in a bone scan of a patient with complex regional pain syndrome isolated to the long finger.", "Greens_ch053_fig53.8.png", 300, _TG53),
    ("GR539", "Green's Figure 53.9. In a warm, swollen hand with increased total digital blood flow and in a cold, stiff hand with decreased digital flow, abnormal arteriovenous (AV) control through an arteriovenous anastomosis (AVA) may produce or contribute to abnormally decreased nutritional blood flow and pain.", "Greens_ch053_fig53.9.png", 450, _TG53),
    ("GR5312", "Green's Figure 53.12. Laser Doppler fluxmetry in a patient with clinical RSD before (A) and after (B) sympathetic blockade. After sympathetic blockade, digital temperatures were increased markedly during all phases of the testing procedure. The amplitude of laser Doppler flux was increased after the block, thus confirming modulation of sympathetic input (chemical sympathectomy).", "Greens_ch053_fig53.12.png", 450, _TG53),
    ("GR5313", "Green's Figure 53.13. Placement for continuous blockade with a brachial plexus catheter (A) and continuous cervical epidural blockade (B).", "Greens_ch053_fig53.13.png", 450, _TG53),
    ("GR5314", "Green's Figure 53.14. Authors' preferred treatment of a neuroma of the superficial branch of the radial nerve. A, Resection of the neuroma. B, Repair with a sural nerve graft and ligation of the cephalic vein. C, Longitudinal split in the resected segment of vein. D, Cephalic vein wrapped loosely around the nerve repair.", "Greens_ch053_fig53.14.png", 300, _TG53),
    ("GR5315", "Green's Figure 53.15. Options for modifying the environment surrounding an injured median nerve at the wrist include transposition of (A) pedicled hypothenar fat, the pronator quadratus muscle, or (B) the abductor digiti quinti muscle.", "Greens_ch053_fig53.15.png", 450, _TG53),
    ("GR5316", "Green's Figure 53.16. Alternative methods of covering a nerve with an autologous vein. A, The vein is split and sewn together around the nerve. B, If the vein is large enough, branches may be managed by a second longitudinal slit in the nerve, which is closed to form two sleeves. C, For a larger nerve, the vein may be wrapped in barber pole fashion.", "Greens_ch053_fig53.16.png", 300, _TG53),
    ("GR17", "Green's Figure 1.7. Ultrasound image of median nerve (MN) at the level of the elbow.", "Greens_ch001_fig1.7.png", 300, _TG1),
    ("GR213", "Green's Figure 21.3. Anatomic relationships of the posterior interosseous and superficial sensory branches of the radial nerve in the forearm. DSN, dorsoradial sensory nerve; PIN, posterior interosseous nerve.", "Greens_ch021_fig21.3.png", 450, _TG21),
    ("GR2835", "Green's Figure 28.35. Magnetic resonance neurography with curved multiplanar reformatting demonstrates the axillary nerve as it branches from the posterior cord and travels over the triceps through the axillary recess. There is a near 100% constriction of the axillary nerve at the 6 o'clock position, affecting almost exclusively the anterior branch.", "Greens_ch028_fig28.35.png", 300, _TG28),
    ("GR4912", "Green's Figure 49.12. Use of volar and dorsal skin flaps for coverage when a distal amputation in the finger is indicated. The digital nerve is sectioned after distal traction to allow the inevitable neuroma to form at a location proximal to the cutaneous scar. A, Fish-mouth incision. B, Traction neurectomy. C, Closure of incision.", "Greens_ch049_fig49.12.png", 300, _TG49),
    ("GR4938", "Green's Figure 49.38. Wrist disarticulation. With modern prosthetic techniques, this is a very functional level of amputation. Care must be taken in the course of the operation to preserve the distal radioulnar joint ligaments and the triangular fibrocartilage complex to maintain distal radioulnar joint stability. A, Skin markings demonstrating fish-mouth incision. B, Wrist disarticulation.", "Greens_ch049_fig49.38.png", 450, _TG49),
    ("GR4946", "Green's Figure 49.46. A digital nerve neuroma after an amputation.", "Greens_ch049_fig49.46.png", 300, _TG49)]:
    _K[k] = ("a", _fig(cap, f, w), f, [tg])
# Tables (col a for Neligan and Green's)
_K["NT611"] = ("a", _tbl("Neligan V4 Table 6.1.1. Diagnostic criteria for a symptomatic neuroma, as defined by a meta-analysis performed by Eberlin et al.", ["3 of 3 Major Criteria", "1 of 3 Minor Criteria"],
               [["1. Pain with at least 3 neuropathic characteristics: burning, sharp, shooting, electric, paresthesias, numbness, temperature intolerance.<br>2. Pain confined to a named nerve's anatomical distribution.<br>3. Known or suspected nerve injury.",
                 "1. Positive Tinel sign.<br>2. Positive response to local anesthetic.<br>3. US or MRI identification of neuroma."]]), "Neligan V4 Table 6.1.1.", [])
_K["NT612"] = ("a", _tbl("Neligan V4 Table 6.1.2. Budapest Criteria for the diagnosis of CRPS.", None,
               [["1. Chronic pain, disproportionate to any inciting event.", ""],
                ["2. At least one symptom in three of the four categories.", "Sensory: Hyperesthesia.<br>Vasomotor: Skin temperature or color irregularities or asymmetries.<br>Sudomotor: Edema or sweating irregularities or asymmetries.<br>Motor or trophic: Decreased strength, range of motion, tremor, or dystonia and/or trophic changes of the skin, hair, or nails."],
                ["3. At least one sign in two of the four categories.", "Sensory: Hyperalgesia or allodynia.<br>Vasomotor: Skin temperature or color asymmetries between another extremity.<br>Sudomotor: Edema or sweating asymmetries between another extremity.<br>Motor or trophic: Decreased strength, range of motion, tremor, or dystonia and/or trophic changes of the skin, hair, or nails."],
                ["4. No other diagnosis that better explains the patient's symptoms and signs.", ""]]), "Neligan V4 Table 6.1.2.", [])
_TH = ["", "Donor nerve", "Recipient nerve", "Muscle innervated", "Prosthetic signal generated"]
_K["NT401"] = ("a", _tbl("Neligan V6 Table 40.1. Example pattern of targeted muscle reinnervation nerve transfers in a shoulder disarticulation amputee.", _TH,
               [["<b>New innervation via nerve transfers</b>", "Musculocutaneous nerve", "Pectoral nerve", "Clavicular head of pectoralis", "Elbow flexion"],
                ["", "Median nerve", "Pectoral nerve", "Upper sternal head of pectoralis", "Hand close<br>Wrist flexion"],
                ["", "Ulnar nerve", "Pectoral nerve", "Lower sternal head of pectoralis", "Intrinsic hand<br>Wrist flexion"],
                ["", "Radial nerve", "Thoracodorsal nerve", "Latissimus", "Elbow extension<br>Hand open"],
                ["<b>Native innervation to preserve</b>", "Radial nerve", "", "Residual triceps fibers if humeral head present", "Elbow extension"]]), "Neligan V6 Table 40.1.", [])
_K["NT402"] = ("a", _tbl("Neligan V6 Table 40.2. Example pattern of targeted muscle reinnervation nerve transfers in a transhumeral amputee.", ["", "Donor nerve", "Recipient nerve", "Muscle(s) innervated", "Prosthetic signal generated"],
               [["<b>New innervation via nerve transfers</b>", "Median nerve", "Musculocutaneous nerve motor branch", "Short head of biceps", "Hand close<br>Wrist flexion"],
                ["", "Ulnar nerve*", "Musculocutaneous nerve motor branch*", "Brachialis*", "Intrinsic hand*<br>Wrist flexion*"],
                ["", "Radial nerve", "Radial nerve motor branch", "Lateral head of triceps", "Hand open"],
                ["<b>Native innervation to preserve</b>", "Musculocutaneous nerve", "", "Long head of biceps", "Elbow flexion"],
                ["", "Radial nerve", "", "Long and medial heads of triceps", "Elbow extension"]], "*Performed if sufficient arm length exists that innervated brachialis is present."), "Neligan V6 Table 40.2.", [])
_K["NT403"] = ("a", _tbl("Neligan V6 Table 40.3. Example pattern of targeted muscle reinnervation nerve transfers in a transradial amputee.", ["", "Donor nerve", "Recipient nerve", "Muscle(s) innervated", "Prosthetic signal generated"],
               [["<b>New innervation via nerve transfers</b>", "Median nerve", "Anterior interosseus nerve", "FPL, FDP to index and long fingers", "Thumb opposition"],
                ["", "Ulnar nerve (&plusmn;dorsal branch)", "Ulnar nerve motor branch", "FCU", "Finger abduction"],
                ["", "Superficial branch of the radial nerve", "Radial nerve motor branch<br>Median nerve motor branch", "Brachioradialis<br>FDS", "N/A (sensory only)"],
                ["", "LABC", "Median nerve motor branch", "FCR", "N/A (sensory only)"],
                ["", "MABC", "Ulnar nerve motor branch", "FCU", "N/A (sensory only)"],
                ["<b>Native innervation to preserve</b>", "Radial nerve", "", "ECRL, ECRB", "Wrist extension"],
                ["", "Posterior interosseus nerve", "", "ECU, EDC, EIP, EDM, EPL, APL", "Wrist extension, hand open"],
                ["", "Median nerve", "", "FCR, FDS", "Wrist flexion, finger flexion"]],
               "APL, Abductor pollicis longus; ECRB, extensor carpi radialis brevis; ECRL, extensor carpi radialis longus; ECU, extensor carpi ulnaris; EDC, extensor digitorum communis; EDM, extensor digiti minimi; EIP, extensor indicis proprius; EPL, extensor pollicis longus; FCR, flexor carpi radialis; FCU, flexor carpi ulnaris; FDP, flexor digitorum profundus; FDS, flexor digitorum superficialis; FPL, flexor pollicis longus."), "Neligan V6 Table 40.3.", [])
_K["NT224"] = ("a", _tbl("Neligan V6 Table 22.4. The Highet Scale from 1954, adopted by the British Medical Research Council (BMRC).", ["Grade", "Level of recovery"],
               [["<b>Motor grade</b>", ""], ["M0", "No recovery"], ["M1", "Perceptible contraction in proximal muscles"], ["M2", "Perceptible contraction in proximal and distal muscles"],
                ["M3", "Contraction possible against gravity"], ["M4", "Contraction possible against resistance"], ["M5", "Full recovery in all muscles"],
                ["<b>Sensory grade</b>", ""], ["S0", "No recovery"], ["S1", "Recovery of deep cutaneous sensibility"], ["S1+", "Recovery of superficial pain and sensibility"],
                ["S2", "Recovery of superficial pain and some touch"], ["S2+", "S2 recovery with hypersensitivity"], ["S3", "Recovery of pain and touch without hypersensitivity"],
                ["S3+", "S3 recovery with localization and some two-point discrimination"], ["S4", "Complete recovery with normal two-point discrimination"]]), "Neligan V6 Table 22.4.", [])
_K["GT501"] = ("a", _tbl("Green's Table 50.1. Comparison of benefits of different prosthetic options.", ["Terminal Device", "Passive Hand", "Body-Powered Hook", "Body-Powered Hand", "Myoelectric Hand"],
               [["Cosmesis", "+++", "+", "++", "++"], ["Durability", "++", "+++", "", "+"], ["Weight", "+", "++", "++", "+++"], ["Key Pinch", "&minus;", "+", "+", "+++"], ["Tripod Grasp", "&minus;", "&minus;", "", ""]]), "Green's Table 50.1.", [_TG50])
_K["GT531"] = ("a", _tbl("Green's Table 53.1. Types of complex regional pain syndromes.", ["Type", "Description"],
               [["Type 1", "Reflex sympathetic dystrophy (pain, functional impairment, autonomic dysfunction, dystrophic changes without clinical peripheral nerve lesion/injury)"],
                ["Type 2", "Causalgia (pain, functional impairment, autonomic dysfunction, dystrophic changes with a diagnosable peripheral nerve injury)"],
                ["Type 3<sup>a</sup>", "Other pain dysfunction problems (e.g., myofascial pain)"]], "<sup>a</sup>Not discussed in this chapter."), "Green's Table 53.1.", [_TG53])
_K["GT532"] = ("a", _tbl("Green's Table 53.2. Terms used in complex regional pain syndrome.", ["Term", "Definition"],
               [["Pain", "Unpleasant perception associated with actual or potential cellular damage"], ["Analgesia", "Absence of pain in response to an insult that should produce pain"],
                ["Neuropathic pain", "Pain initiated or produced by a primary lesion or lesions or dysfunction of the peripheral or central nervous system"],
                ["Nociception", "Response to an unpleasant (noxious) stimulus that produces pain in humans under normal circumstances because of thermal, mechanical, chemical, or other irritants of nonneural tissues"],
                ["Allodynia", "Pain in a specific dermatomal or autonomous distribution associated with light touch to the skin; a stimulus that is not normally painful"],
                ["Hyperalgesia", "Increased sensitivity to stimulation (includes allodynia and hyperesthesia)"], ["Hyperesthesia", "Increased sensitivity to stimulation (pain on response to a mild nonnoxious stimulus)"],
                ["Sympathetic pain", "Pain in the presence of or associated with overaction of sympathetic fibers; by definition, the pain is relieved by sympatholytic interventions"],
                ["Hypoesthesia", "Decreased sensitivity to stimulation"], ["Hyperpathia", "Abnormally painful reaction to a stimulus"], ["Dysesthesia", "An unpleasant abnormal sensation"], ["Paresthesia", "An abnormal sensation"]]), "Green's Table 53.2.", [_TG53])
K = _K

def _A(keys, *guids): return {g: list(keys) for g in guids}
ASSIGN = {}
# nerve injury classification
ASSIGN.update(_A(["NV228", "N211", "G81"], "EXr}#_X6Ue", "cF]Nq{dGz>", "kR,xm,CfKZ", "rxLa~Q&-p*", "wFLfKNt6Y[", "fSXO?I!ur%", "E:oF!}i5xw", "JjU=QgJ}#v", "n/6dXDs<nh", "Bw+/E{BX*~", "KX22#V>^P_"))
ASSIGN.update({"vTrC8llGHD": ["NV228", "G7", "N211"], "zqbgmD3O(d": ["NV228", "G7", "N611"]})
# Wallerian degeneration and regeneration
ASSIGN.update(_A(["J941", "NV227", "N611"], "OeW`eM@i=~", "jO9J]y/r>", "v(P$8CrHXJ", "D0N0B3=b@&", "ff7Cz/5KLD", "byyo1RT8W1", "c/deut9nb3", "LJB298Ym7U", "qHTkSMrCXf", "vsfe3O7DTZ", "VKzPMjd1uG", "OJxcjZtU6i", "NtE2tI71C5", "yyg7e2d1gA"))
ASSIGN.update({"x3,7mIc1QK": ["J7124", "J941", "NV227"], "lahTMDPvvp": ["J7124", "NV227"], "ASkWI55/z5": ["J7124", "NV227"], "kxbsmzXTzl": ["J7124", "N211"]})
# nerve anatomy
ASSIGN.update(_A(["NV225", "J941", "G81", "NET12"], "3Fp1QUOFmQ", "ezsH2w7B87", "fs2BzbWvoC", "td03AvjVmw"))
ASSIGN.update({"BRiuKiJpOE": ["NV226", "NV225", "NET12"], "eoEDIRV9Vm": ["NV226", "NV225", "J941"], "JiYJEJ9ole": ["NV223"], "2+gESwQXHz": ["NV225", "J941"],
               "Q5VgDH1X32": ["NV225", "NV2217"], "Y5ApcQEgrH": ["NV225", "J941"]})
# timing, denervation, prognosis
ASSIGN.update(_A(["N211", "NV227"], "d!o5_(%*P!", "sZEmweS9L~", "x&GK^?e{iw", "ky8dn8SHJA", "0NElJ5tEbj", "P0Z5bPkzrJ", "xY0LdVcwUo", "9bYRi9f/7N", "f0W/vBnYC3", "fi6/jXMtTl"))
ASSIGN.update(_A(["N611", "N211"], "yF0y/53+ks", "5AHysoAqPZ", "ytqAFg1QWO", "pytCkSYMmV", "142JVGrpuO", "3IismRZ7I6"))
ASSIGN.update({"6uSbtC+DoP": ["NV227", "N611"], "pgjSwxEG4+": ["NV2210", "NV2211"], "8lK+9+7BmW": ["NV2231", "N211"], "JNNtjgGtc9": ["N211"], "WnA6NLfVtx": ["N211", "NV2231"]})
# electrodiagnosis
ASSIGN.update(_A(["N211", "NV228"], "YhPIJjpDA+", "CYS58sEm+P", "wuK/kkAEEo", "2rncmiZJUS", "DhAG3sIKYG", "RYJA19oLqO", "kL9IEQmkdG"))
# imaging
ASSIGN.update({"Co6R5WOA3b": ["GR17", "GR2835"], "AoZOHut7D3": ["GR17"], "JlTUyrD2lp": ["GR17", "J7124"], "0gxP2d5wvf": ["GR17", "GR2835"], "8cOxBhSDId": ["GR2835"], "YEAtQ/FTfh": ["GR2835"]})
# outcome scales
ASSIGN.update({"w6K417Q9pT": ["NV2231", "NT224"], "rR9HjewGiP": ["NV2231", "NT224"], "3mx8TjMSpA": ["N211", "NT224"], "5nvzvjnXrB": ["N211", "NT224"], "8bnZVo8xIr": ["N211", "NT224"]})
# nerve repair technique
ASSIGN.update({"JaQ7bSkcsM": ["NV2210", "NV2211", "G82"], "UfYu0yVv9J": ["NV226", "NV2211"], "wQE7vu1B4U": ["NV226", "NV2211"], "5SKDK++Z6J": ["NV2210", "G82"],
               "nRiOYGCi5w": ["NV2211", "J942", "N212", "G82"], "6sniySifL8": ["NV2211", "N212", "G82"], "2OqoX0kSLf": ["NV2216", "NV2211", "N212"], "NbaBi1GyP9": ["NV2211", "G82"],
               "tIG2lEeRNV": ["J942", "NV2211"], "2CWEdLq5CZ": ["N212", "J942"], "yosWUY2CMG": ["N212", "J942", "N213"], "7vh0NnnbXl": ["NV2217", "J942"], "bXn1yWuRb8": ["NV2217", "J942"],
               "fjOOAbQ/rH": ["NV2217", "J942"], "WyxSRnNriW": ["NV2211", "G82"], "ZyrqN40HiK": ["NV2211"], "Kl9MWiChwL": ["G3", "NV2219"], "UjO1Tgbc0Y": ["NV2211"], "rJVbaKk4Qz": ["NV2211"],
               "HU3buIf+vN": ["N213", "NV2216", "NV2211"], "tVOWfiqObv": ["NV2211", "G82"], "Guamz16Mhh": ["NV2211"], "MV5t4Aehvf": ["NV2231"], "rQXSWiMpX1": ["NV2216"]})
# grafts and donors
ASSIGN.update({"b4IX4SyO71": ["G5", "G6", "N214", "N215", "NV2219"], "Dv5Djj8CrC": ["N214", "NV2219", "G5"], "SoVNpdTb/X": ["NV2221", "NV2222", "N214"], "Rtm2TBXrEH": ["N215", "G6"],
               "v7hBubE4os": ["N215", "N214", "NV2230"], "qLOwipWncw": ["N215", "G6"], "qvQluxTbPy": ["N215", "G6"], "juPTimYIzJ": ["NV2219", "N214"], "5QE57WILmf": ["NV2219", "G5"],
               "HjkI7g+/es": ["NV2219", "G5"], "GRLAaAd87W": ["G5", "NV2219", "N214"], "TM/2e1dIYM": ["NV2219", "G5"], "FR1O843TiH": ["NV2220", "NV2223", "NV2225"],
               "IIZsbI1PUP": ["NV2220", "NV2221", "G5", "NET474"], "gQ1Yr+YA6s": ["NV2220", "NET474"], "WgqQNu35/B": ["NV2220", "NET474"], "SWe2dmennL": ["NV2220", "NET474"],
               "mI7pu05gQ0": ["NV2222", "NV2220"], "+7xVw1OUUa": ["NV2220"], "Bfy86GAA4B": ["NV2225", "NET406", "NET405"], "KVFQrgcGPV": ["NV2223", "NET405", "N214"],
               "5NTDp+c9hW": ["G6", "NV2223"], "qpMvJ2fSU1": ["GR213"], "EdY1/yfpKz": ["NV2228", "GR213", "NET406", "G10"], "QWXJyz3SFM": ["NV2219", "G5"], "V4/DsuRY1y": ["NV2219", "N214"],
               "WVOSo6pKo6": ["NV2230", "NV2219"]})
# conduits and vein grafts
ASSIGN.update(_A(["NV2230", "G3"], "OEE9eI2Nhn", "oPuQQ9JU1w", "zmOQTm4Gkc", "6Ly8xrapRr", "jF2fDFXXz5", "Gma2+UdZCo", "mxpHamP2Vc", "7mMrkXk1Np", "LUscPopWvA"))
ASSIGN.update({"iJTEBq1bGh": ["G7", "NV2230"], "SAeiKILiyt": ["GR5316", "NV2230"], "XAwFQtr3E5": ["GR5316", "NV2230"]})
# symptomatic neuroma: formation and diagnosis
ASSIGN.update(_A(["N611", "G1"], "85JkDrZPpX", "9YbfWMkzxL", "eYWgFAMAY8"))
ASSIGN.update(_A(["N611", "NV227"], "p6SkDH6Tdn", "fotPoVD8kY"))
ASSIGN.update(_A(["N611"], "5F+XE0QL5V", "fo5xUHBfvQ"))
ASSIGN.update(_A(["G1", "NT611"], "So8eqaYOhs", "v27QJEObBr", "ndfOwaKTSS", "fOUH/J500x", "cgFUcxcvMa", "oP5ylIG5AZ", "eVZG7sNnsL", "R+iYDzIMtF"))
ASSIGN.update({"IZvaqRFtyU": ["G1", "NT611", "GT532"], "A0nb3DI8oH": ["G1", "NT611", "J7124"], "I9XSe0pg8m": ["G10", "NV2228", "NV2220", "NET406"],
               "NDMBO3Nx/T": ["GR4946", "N612"], "SHGVSRwAzU": ["NV2225", "NET406"], "+0HmTrmU1G": ["NV2225", "NET406"], "0LLnwVapAn": ["J7124", "G1", "GR4946"],
               "zHExnGX37v": ["GR4946", "NV2211"]})
# nonsurgical treatment and centralization
ASSIGN.update(_A(["GR532"], "TUyFKSu753", "dCv8Hl7abm", "LvppKb9FiT", "qcNpUw0vyO", "WTGaFkptkk", "Fek0Mv4EFC"))
ASSIGN.update({"pUX4GQdmgF": ["GR532", "NV2231"], "vLrn1akC7T": ["GR532", "NV2231"], "hQx/JeoKIV": ["GR532", "NV2231", "GT532"], "Pl6mAh5Cpc": ["NV2231", "GR532"],
               "kGZ1XYIwxF": ["NV2231", "GR532"], "jvjeioxAZ9": ["GR4946", "N612"]})
# surgical principles, passive and active
ASSIGN.update({"XFgZCQMUlJ": ["G2", "G3", "G4", "N311"], "WJsJ8M7QRu": ["G6", "N612", "G2"], "gCIdT9V0oz": ["G6", "N612"], "rDDSczXgEI": ["T91", "G2"], "R03D2fRjqL": ["T91", "G2"],
               "31RqBVl0q3": ["T91", "G2"], "4OpvGSdzgt": ["G4", "T91", "GR4912"], "ToWGsOmvrA": ["G4", "T91"], "Yed4SbfI3I": ["T91", "G3", "G2"], "TRa1tRU5h7": ["G2", "G3", "G4"],
               "6Bs+ZsNJS6": ["G3", "G2"], "+UI8c7Tb26": ["G3", "G6", "N215"], "7wwHhZirsP": ["G2", "T91"], "uOqWYjSJKW": ["N311"], "Uwc5gNuxJh": ["G3", "N214", "G4"], "UEFBzhP8YE": ["G4", "G12"],
               "N1jrmds2uY": ["N621", "GR505", "G2"], "ge4uKkliZ0": ["N311"], "ji8jNskBZn": ["N611", "N311"], "e3bPJvWaPw": ["G3", "N214"], "wHoWpTjPvZ": ["G3", "N214"],
               "2XgkHoCgFe": ["J833", "N211"], "dweSWDQjjF": ["J833", "N211"], "pp1sanBfKe": ["J833", "N211"]})
# neuroma-in-continuity
ASSIGN.update(_A(["G7", "N214", "N611"], "DHDqD9KiPK", "GMqyKoilRh", "Y4SOUduLZ8"))
ASSIGN.update(_A(["G7", "N214"], "DWA5reIhgB", "PgdjMSsMQi", "L9f+Fl4oIt", "HQlkbp4mLK"))
ASSIGN.update({"wLjKSeh+GO": ["G7", "G3", "N611", "N214"], "6mV/nyUsm6": ["G7", "N215"], "e6/zeozfeb": ["G3", "G7"]})
# implantation, historic outcomes, vascularized coverage
ASSIGN.update(_A(["G12", "G4"], "4B8WAszhXQ", "dv1ewby4qr", "A/HytCr6ki", "47PUuQUZIX", "Ye1Rr2/osv", "GbELSbDeuU"))
ASSIGN.update({"l4VLt4COBS": ["G2"], "ER0pwDlWzr": ["GR4912", "G4"], "DLo01c43j5": ["GR5314", "NV2228", "GR213", "G10"], "V5d/2CdXuv": ["GR5315", "GR5316"], "zEuqpERBSN": ["G4", "G3"],
               "cDeFrFDLvy": ["G2", "T91"], "oOqkL6UJNh": ["G2", "T91"]})
# centrocentral, relocation, end-to-side, caps
ASSIGN.update(_A(["G8", "G4"], "wriJ1IXICj", "iYlrsVZjRv"))
ASSIGN.update(_A(["G9", "G4"], "kCWZDAJXgb", "XkOIM7mt7t", "z+8lVcreMD", "RhPl/Gkyyg", "eWSPK0fDim"))
ASSIGN.update(_A(["G10", "G3"], "S03UhaslF6", "53R/2hpcwd", "M15XuzqR3d"))
ASSIGN.update(_A(["G11", "G4"], "W2lmiqwwa+", "o2MXQSnOrL", "5FWVv8OG6r", "CBwZUw6YHD"))
ASSIGN.update({"q1lJtZJ5s1": ["G8", "GR4912", "GR4946"], "BXiApTev21": ["G8", "G9"], "8BGCHy8wds": ["G9", "N613", "N614", "N629"]})
# RPNI
_RP = ["G12", "N631", "GR504", "GR505", "NV406", "NV4015", "N632"]
ASSIGN.update(_A(_RP, "wrcWjW7LO+", "Kuvqx6gES/", "l1ZMJKuMsh", "GT5EIn5x4a"))
ASSIGN.update({"8DJ2R7WZLd": ["G12", "N633", "N631"], "sOsfATi/4y": ["G16", "G12"], "tUE+kiq262": ["N633", "GR504", "G12"], "GZ8UXSAUWx": ["N633", "GR504", "G12"],
               "S67ryHAQwm": ["N631", "GR504", "GR505"], "Vlyw7UWWJ0": ["N631", "GR505"], "FqOvgjR0uM": ["GR504", "N632", "GR505"], "4O6FZ/EmR6": ["G12", "GR504"], "qrnchYAzY2": ["J871", "G12"]})
# TMR
ASSIGN.update(_A(["J871", "G13"], "aTVNVYjpNG", "sfj6fOgT/U", "HgCkyQJu8l", "mhOzIcLlWm"))
ASSIGN.update({"X9IQf0rJ36": ["J871", "G13", "NV4011", "GR509", "NV4010", "NT401", "JT873"],
               "0pFly36bAI": ["J871", "G14", "NV4011", "NV4012", "NV4013", "N622", "N623", "N624", "N625", "N626", "N628", "N629", "N6210", "N6211", "N6212", "JT871", "JT872", "NET473"],
               "1qgSV0N3Uk": ["G13", "G15", "J871"], "9+tNyDdZNY": ["G15", "G16", "J871"], "Ah6T4m5bgl": ["G16", "G15", "J871"], "xOGcLxMqn0": ["G14", "NV4018", "NV4019", "NV4020"],
               "8YuV00dB/T": ["J871", "NV4012", "JT874", "NT402", "NV404"], "ircp5JF4qC": ["J871", "GR509", "N621"], "FzP3Fn3UrP": ["N621", "N627", "NV4014", "J871"],
               "q3oRlh72BR": ["J871", "NV4012"], "0V/eJyZWkG": ["NV4012", "J871"], "0AhzWN7fMy": ["J871", "NV4010"], "cXza55/EPH": ["NV4012", "JT874", "NT402"],
               "TIqwkRLGRi": ["NV4012", "JT874", "NT402"], "ujVgx6axF8": ["J871", "G12"], "hqVul/fdl4": ["N621", "N627", "GR504", "J871"],
               "pssD/ojepd": ["NV4013", "NV4014", "JT875", "NT403", "GR503"], "rDSeTJ7J2W": ["N621", "N627", "N613"]})
# amputation technique
ASSIGN.update({"HCGAP479HM": ["J841", "GR4912", "GR4946"], "pDR5FgcwPi": ["J842", "G14", "GR4946"], "HapO5bn8Wu": ["J841", "GR4946"], "JiMuRlgS5l": ["J841", "M415"], "/ckZZmCGi7": ["J841"],
               "8hbj2F0Ysc": ["GR4938", "GR502", "GR503"], "FQiO/MB+zG": ["GR502", "GR4938", "GT501"], "vVSTs2ok42": ["J841", "M415"], "J/+Dp9m1P5": ["M415", "J841"], "BxDCIVpo/J": ["M415"]})
# prostheses and interfaces
ASSIGN.update({"xytl+gKcxQ": ["GR503"], "49lqF3o9y0": ["G14", "NV4018"], "AlEBwlUkC5": ["GR5013", "NV404"], "fKEr8cxC8j": ["GR5013"], "VNDV1Iw+L/": ["GR5010", "GT501"],
               "m1Ww9TX+ya": ["NV404", "NV405", "GT501"], "SpxQdB1+TW": ["NV403", "GT501"], "B5EI7RN00D": ["GR5012", "NV404", "JT874"]})
# complex regional pain syndrome
ASSIGN.update({"hkSrJadwim": ["GR531", "GT531", "NT612", "GT532"], "dfflHIe+b9": ["GR537", "GR536", "GR538", "NT612"], "oSjfY25OZp": ["GR535", "GR531", "NT612"],
               "8V+YpqRLzt": ["GR535", "GR531"], "UTFzYddn2e": ["GR531", "NT612"], "PsbNdL5ISO": ["GR5312", "GR5313", "GR533"], "VhG0gapTSz": ["GR539", "GR532", "GR531"]})
_nadd = figrun.apply(9, NEW, UPD, K, ASSIGN)

FIGSCOPE = ["grabb 9", "janis 84", "janis 87", "neligan V4-6.1", "neligan V4-6.2", "neligan V4-6.3", "neligan V6-31", "greens 53", "greens 50", "neligan V6-40",
            "netter BP12", "netter 405", "netter 406", "netter 473", "netter 474"]
FIGSKIP = {
 "neligan5_6:V6-31:31.2": "intraoperative photographs of spinal nerve root reimplantation after brachial plexus avulsion; brachial plexus surgery, no neuroma or neuropathic pain finding tested in this chapter",
 "neligan5_6:V6-40:40.1": "case photographs of tissue expansion and advancement flap over a shoulder disarticulation stump for prosthesis suspension; soft-tissue result, no nerve, neuroma or prosthetic-control finding",
 "neligan5_6:V6-40:40.2": "case photographs of a pedicled parascapular flap deepening the axilla for prosthesis suspension; soft-tissue result, no nerve or neuroma finding",
 "neligan5_6:V6-40:40.7": "case of a free ALT flap resurfacing a short transradial stump with a painful ulnar neuroma; case-specific flap reconstruction, the amputee TMR transfers are shown in Figures 40.11 to 40.14",
 "neligan5_6:V6-40:40.8": "case of a pedicled latissimus flap resurfacing a painful axillary skin graft in a shoulder disarticulation amputee; case-specific flap reconstruction, shoulder-level TMR is shown in Figure 40.11",
 "neligan5_6:V6-40:40.9": "case of a pedicled paraumbilical perforator flap covering exposed bone of transradial stumps; soft-tissue coverage, no nerve content",
 "neligan5_6:V6-40:40.16": "case photograph of a skin-grafted hand later amputated at the transradial level; result only, no finding or step",
 "neligan5_6:V6-40:40.17": "avulsion amputation specimen, radiograph and wrist helper-hand result; case result, no nerve, neuroma or prosthetic finding",
 "greens8:50:50.1": "case photographs of bilateral transradial amputation stumps after burns; result only",
 "greens8:50:50.6": "frontal and lateral photographs of an elderly transhumeral amputee; result only",
 "greens8:50:50.7": "case of a multilevel traumatic upper extremity injury with radiographs and closure; no sign, measurement or step tested",
 "greens8:50:50.8": "incision design for elective forequarter amputation for vascular access and closure; no nerve, neuroma or prosthetic content and no card in this chapter on forequarter access",
 "greens8:50:50.11": "product photograph of a commercial multigrip myoelectric hand",
 "greens8:53:53.4": "carpal tunnel questionnaire scores plotted over time in a dystrophic patient; outcome-monitoring instrument, no CRPS sign or criterion",
 "greens8:53:53.10": "equipment set-up for an isolated cold stress test with digital thermistors and laser Doppler probes; instrument set-up",
 "greens8:53:53.11": "set-up for capillary microscopy of nutritional capillaries; instrument set-up",
 "greens8:53:53.17": "operative steps of MCP and PIP capsulotomy for late-stage CRPS joint contracture; joint release technique, no CRPS card in this chapter tests contracture release",
}
FIGUSED = {}
TBLSCOPE = list(FIGSCOPE)
TBLSKIP = {
 "greens8:53:tbl53.3": "blank rating template of the Budapest symptom categories with 0 to 4 severity columns; the criteria themselves are placed from Neligan V4 Table 6.1.2",
 "greens8:53:tbl53.4": "blank template for grading clinical and radiographic signs of CRPS from none to very severe; no criterion or threshold",
 "greens8:53:tbl53.5": "mechanism and side-effect grid of nine antidepressants used in pain management; drug-level pharmacology not tested on this chapter's cards",
 "greens8:53:tbl53.6": "mechanism and side effects of four selective serotonin reuptake inhibitors; drug-level pharmacology",
 "greens8:53:tbl53.7": "mechanisms, side effects and contraindications of phenytoin, carbamazepine, valproate and gabapentin; its gabapentin mechanism (unknown, assumed GABA related) contradicts the calcium-channel mechanism on LvppKb9FiT, see NOTES",
 "greens8:53:tbl53.8": "side effects and contraindications of lidocaine, mexiletine and tocainide; drug-level pharmacology",
 "greens8:53:tbl53.9": "mechanisms and side effects of five adrenergic agents; drug-level pharmacology",
 "greens8:53:tbl53.10": "administration, mechanism and contraindications of five parenteral agents (bretylium, clonidine, phentolamine, cortisone, reserpine); drug-level pharmacology",
 "greens8:53:tbl53.11": "mechanism and side effects of nifedipine, amlodipine and corticosteroids; drug-level pharmacology",
 "greens8:53:tbl53.12": "mechanism and side effects of calcitonin, alendronate and ketamine; drug-level pharmacology",
}
TBLUSED = {}
NOTES += [
 "Figure rerun 2026-10-08 under Card Instructions v15, figures and tables only: no new cards, no Text or Extra change, nothing removed. Every chapter note ends with at least one image.",
 "Scope edited in figures/chapter_scopes.json (user decision): Green's ch50 and Neligan V6 ch40 added, plus Netter plates BP 12, 405, 406, 473 and 474.",
 "About 110 notes are nerve injury and repair facts tagged to this chapter. They take borrowed single figures from chapter 8's scope (Neligan V1 ch21, Neligan V6 ch22 and its Highet Table 22.4, Janis ch94, Grabb Figures 8.1 and 8.2); those chapters stay open for chapter 8's rerun.",
 "Grabb Figures 8.1 and 8.2 are reused under the pasted file names already in the collection (Grabb Smith 9th I copy-5119...png and Grabb Smith 9th I copy 2.png). They were identified by the Figure 8.1 and 8.2 captions that sit beneath them on the hand-written notes and could not be opened from here: check one card.",
 "Single figures also borrowed from outside the scope: Janis 71.24 (Tinel sign), Janis 83.3 (Oberlin transfer), Michigan 41-5 (amputated finger anatomy), Green's 1.7 (nerve ultrasound), 21.3 (PIN and radial sensory anatomy), 28.35 (MR neurography), 49.12 (traction neurectomy), 49.38 (wrist disarticulation), 49.46 (digital neuroma after amputation).",
 "Neligan V4 Figure 6.2.5 (tibial nerve TMR) is not in the figure index; it is placed on 0pFly36bAI all the same.",
 "Discrepancy, not resolved: the RPNI muscle graft is 30 x 15 x 5 mm on tUE+kiq262 (Green's), and 3.0-4.0 cm long, 1.5-2.0 cm wide and up to 0.5 cm thick in Neligan V4 Figure 6.3.3. Both are on the card.",
 "Discrepancy, not resolved: transhumeral TMR transfers the median nerve to the short head of biceps on cXza55/EPH, Janis Table 87.4 and Neligan V6 Table 40.2, but to the medial head of the biceps in the caption of Neligan V6 Figure 40.12.",
 "Discrepancy, not resolved: the Highet S4 grade is two-point discrimination of 2 to 6 mm on rR9HjewGiP (Janis), and complete recovery with normal two-point discrimination in Neligan V6 Table 22.4.",
 "Green's Table 53.7 gives the mechanism of gabapentin as unknown, assumed GABA related; LvppKb9FiT says gabapentin and pregabalin bind calcium channels. The table is omitted and the card is unchanged.",
 "Highet and MRC cards have no textbook figure of the scale; they carry Neligan V6 Table 22.4 with a topic figure (Neligan V1 Figure 21.1 or V6 Figure 22.31).",
 "Topic-level figures only (no figure shows the tested fact): electrodiagnostic timing cards (Neligan V1 Figure 21.1, V6 Figure 22.8), nonsurgical neuroma treatment cards (Green's Figure 53.2), the AMI card (Green's Figure 50.3 agonist/antagonist myoplasty), the double crush and Starfish cards.",
 "Green's Table 53.1 and Box 53.3 (Budapest) overlap Neligan V4 Table 6.1.2; the boxes are not numbered tables and are not placed.",
 "No cross-tag namespace exists for Neligan or Netter, so those figures carry no cross-tag.",
]
