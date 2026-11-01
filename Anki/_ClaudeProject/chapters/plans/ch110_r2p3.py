# =====================================================================================================
# CH 110 FIGURE RERUN, PASS 3 (2026-10-28): Operative Techniques Part 7, Flaps and Reconstructive Surgery ch 13, 22, 48, 50, 51,
# Review of PRS ch 14, PRS Essentials ch 16 and the Netter 7e plates of the thigh, leg and foot. Executed from ch110.py after ch110_r2.py.
# Kim's decision 2026-10-28: finish the staged pass 3 of ch 110; the user's collection copy (Oct 26 2:49 AM) is current
# (all 84 ch 110 notes identical in the copy and the working collection, checked 2026-10-28).
# Every crop was looked at on a contact sheet this session; Flaps 13.6, 13.7, 13.9, 13.19, 48.11, Review of PRS 14.2, 14.11 and
# Op Tech P7-14 Fig 1, P7-25 Fig 1 were re-cut (cut labels, a neighbouring figure, or panels on the facing page).
# =====================================================================================================
import ch110_tables_p3 as T3; importlib.reload(T3)
SOURCES += ["2026-10-28 figure rerun, pass 3: figures and tables read from the pages of Operative Techniques P7-05, P7-11 to P7-16, P7-18, P7-20, "
            "P7-24 to P7-26, P7-32, P7-33, P7-43, Flaps 2e ch 13, 22, 48, 50, 51, Review of PRS ch 14, PRS Essentials ch 16 and Netter 7e plates 482 to 533"]
TR14 = upd.tag("review", 14); TP16 = upd.tag("prs", 16)
def OTAG3(code):   # Part zero-padded to 2 digits (pass 1's OTAG wrote 'Part.7-'; see the tag repair at the end of this block)
    return "!!PSU::Resources::Operative.Technique::Volume.III::Part.%s::(%s)_%s" % (code.split("-")[0][1:].zfill(2), code.split("-")[1].zfill(3), upd.title_us(_OTOC[code]["title"]))

# ---------------------------------------------------------------- Operative Techniques (col 12)
def _o(key, code, n, cap, w=450):
    lab = f"Tech Fig {n[1:]}" if n.startswith("T") else f"Figure {n}"
    _k(key, "a", f"Operative Techniques {lab}. {cap}", f"OpTech_ch{code}_fig{n}.png", w, [OTAG3(code)])
_o("O05T1", "P7-05", "T1", "Thigh fasciotomy. The medial incision carried deep through the fascia lata releases the adductor compartment. The lateral incision carried deep through the fascia lata releases the anterior compartment. The lateral intermuscular septum is then incised to open the posterior compartment.", 400)
_o("O05T2", "P7-05", "T2", "Lower leg fasciotomy. This figure demonstrates the two-incision approach to a four compartment fasciotomy of the lower leg.", 500)
_o("O05T3", "P7-05", "T3", "Foot fasciotomy. A. Occasionally, a medial incision is required to release the medial and central compartments. B. Typically, a two-incision approach on the dorsal surface of the foot is all that is required.", 500)
_o("O11T2", "P7-11", "T2", "A. Trochar and mallet used to create starting point in iliac crest for cancellous harvest. B-D. Coring reamer used to harvest iliac crest cancellous bone.")
_o("O11T3", "P7-11", "T3", "A. Incision for proximal tibia cancellous graft harvest. B. Cortical window allowing access to cancellous bone of proximal tibia. C. Curettage of cancellous bone from the proximal tibia. D. Sample of typical harvest yield from proximal tibia.")
_o("O11T4", "P7-11", "T4", "A. Incision for calcaneal graft harvest. B. Coring reamer for calcaneal graft harvest. C. Resulting yield of calcaneal graft harvest.")
_o("O121", "P7-12", "1", "Sole of foot.", 450)
_o("O122", "P7-12", "2", "A,B. Anatomy of the foot, vessels, and nerves.", 500)
_o("O123", "P7-12", "3", "Four separate views of foot and ankle demonstrating different aesthetic and functionally different subunits.", 450)
_o("O131", "P7-13", "1", "Design of medial plantar flap.", 400)
_o("O133", "P7-13", "3", "Note that the medial plantar flap is designed in a manner to not include the weight-bearing regions of the foot.", 300)
_o("O13T1", "P7-13", "T1", "A. During flap harvest, the perforators between the abductor hallucis and flexor digitorum brevis muscles are identified. B. The abductor hallucis muscle is retracted medially, and the perforators are traced to their origin.", 450)
_o("O141", "P7-14", "1", "A,B. Anterior tibial-dorsalis pedis artery.", 400)
_o("O144", "P7-14", "4", "A-C. The posterior tibial artery for the recipient vessel.", 450)
_o("O147", "P7-14", "7", "A-D. The lateral calcaneal artery for the recipient vessel.", 450)
_o("O1410", "P7-14", "10", "A,B. CT angiographic image of lateral calcaneal artery.", 450)
_o("O14T2", "P7-14", "T2", "Dissection of lateral calcaneal vessels.", 350)
_o("O151", "P7-15", "1", "Flap markings for a reverse sural artery flap with a fasciocutaneous pedicle.", 400)
_o("O15T1", "P7-15", "T1", "A. Flap dissection with the fasciocutaneous pedicle incised. B. Flap after inset (as a second stage following a delay procedure) with split-thickness skin grafting to the donor site. C. Reverse sural artery flap after flap dissection and elevation.", 450)
_o("O161", "P7-16", "1", "Left: the anterior tibial artery course across the ankle. Right: the posterior tibial artery and peroneal artery course across the ankle.", 500)
_o("O163", "P7-16", "3", "CTA shows normal angiogram of bilateral thighs and three vessel runoff of the legs.", 450)
_o("O164", "P7-16", "4", "The flap has been anastomosed end-to-end to the posterior tibial artery. After flowing through, another end-to-end anastomosis allows circulation to the foot through the posterior tibial artery via the rectus femoris branch.", 400)
_o("O16T1", "P7-16", "T1", "A. The posterior tibial artery and two venae comitantes have been dissected proximal to the zone of injury. B. The descending branch of the lateral circumflex femoral artery has been dissected (blue loop) to its origin along with the rectus femoris branch (red loop). C. The flap has been anastomosed in flow through configuration outside the zone of injury.", 450)
_o("O181", "P7-18", "1", "Wagner scale for foot wound classification showing the natural history of dysvascular foot breakdown.", 500)
_o("O201", "P7-20", "1", "The Achilles tendon is formed by the convergence of the medial, lateral gastrocnemius, and soleus muscles.", 300)
_o("O20T3", "P7-20", "T3", "Flexor hallucis longus tendon used to augment Achilles tendon repair.", 400)
_o("O241", "P7-24", "1", "Cross-sectional anatomy of four compartments at the midtibial level.", 500)
_o("O244", "P7-24", "4", "Intraoperative marking of anatomical landmarks for a contralateral fibula harvest: head of the fibula, lateral malleolus, anteroposterior fibular border, and skin paddle if needed.", 400)
_o("O24T1", "P7-24", "T1", "B. Exposure of peroneus longus and soleus at the midtibial level. C. Dissection around the fibula and lateral muscle compartment. Proceed dissection proximally to identify and protect the superficial peroneal nerve. D. Dissection proceeds anterior to the fibula through the anterior intermuscular septum and protects the deep peroneal nerve and anterior tibial vessels.", 500)
_o("O24T2", "P7-24", "T2", "A. Illustration of pedicled fibula graft with intact peroneal vessels. B. Intraoperative photograph of an ipsilateral pedicled fibula graft. C. Intraoperative photograph showing an allograft spanning the defect and an onlay fibula graft being stabilized with long compression plates and screws.", 450)
_o("O24T3", "P7-24", "T3", "In the double-barrelled fibula repair, free fibula is harvested with the peroneal vessels intact. The graft is then osteotomized at the midpoint and folded.", 350)
_o("O251", "P7-25", "1", "Main arteries and veins of the lower leg and incisions for exposure of recipient vessels. A. Three named arteries of the lower leg. B. Anterior tibial artery. C. Incisions for exposure of the anterior tibial artery. D. Incisions for exposure of the posterior tibial artery. E. Incisions for exposure of the peroneal artery. F. Long (A) and short (B) saphenous veins.", 500)
_o("O257", "P7-25", "7", "CT angiography of the patient described in the surgical technique in the text. All three main vessels of lower legs are patent, and no atherosclerosis or vascular occlusion exists in both lower legs.", 350)
_o("O25T2", "P7-25", "T2", "Recipient vessel preparation. Anterior tibial vessels are exposed through a dissection through the intermuscular septum between the tibialis anterior and extensor digitorum longus muscles.", 450)
_o("O25T4", "P7-25", "T4", "A. Temporary inset of the flap for microvascular anastomosis. B. After completion of microvascular anastomosis. End-to-side anastomosis of the artery and end-to-end anastomosis of the vein were carried out.", 450)
_o("O261", "P7-26", "1", "A schematic diagram shows the vascular anatomy of a soleus muscle.", 350)
_o("O262", "P7-26", "2", "A. Flap dissection and blood supply to the proximally based medial hemisoleus muscle flap. The flap receives its blood supply primarily from the posterior tibial vessels. B. Flap dissection and blood supply to the distally based medial hemisoleus muscle flap. The flap receives its blood supply primarily from the most distal two perforators of the posterior tibial vessels.", 450)
_o("O26T1", "P7-26", "T1", "A. Intraoperative view shows an adjacent perforator (indicated by forceps) from the posterior tibial vessels to the medial hemisoleus muscle flap. B. The spared conjoined tendon is approximated to the remaining lateral half of the soleus muscle with sutures to minimize the functional loss of the leg after flap elevation.", 450)
_o("O26T2", "P7-26", "T2", "Intraoperative view shows the first large perforator (indicated by forceps) from the posterior tibial vessels to the distally based medial hemisoleus muscle flap. This perforator serves as a pivot point of the flap turn over and should be well preserved.", 400)
_o("O263", "P7-26", "3", "A. A 12 x 6-cm soft tissue defect in the middle third of the leg with exposed fracture site. B. A proximally based medial hemisoleus muscle flap was elevated and rotated to cover the defect. C. Completion of the muscle flap inset before placement of skin graft. D. Result at 3.5-month follow-up.", 450)
_o("O264", "P7-26", "4", "A. A 6 x 5-cm soft tissue defect in the distal third of the leg with exposed fracture site. B. A distally based medial hemisoleus muscle flap was elevated and turned over to cover the defect. C. Completion of the muscle flap inset before placement of skin graft.", 450)
_o("O32T1", "P7-32", "T1", "A. Planned medial gastrocnemius muscle flap is exposed through longitudinal incision shown. B. Dissection of the deep surface of the gastrocnemius muscle flap from the underlying soleus muscle. The plantaris tendon is visible distally in the donor site and runs along the border of the gastrocnemius muscle.", 450)
_o("O331", "P7-33", "1", "A. Muscular boundaries and branches of the popliteal artery and deep neurovascular structures in the posterior knee. B. Superior lateral genicular vessel for recipient vessel. C. Medial sural vessel for recipient vessel.", 500)
_o("O332", "P7-33", "2", "A. Anatomy of recipient vessels of anterior knee region. B. Descending genicular vessels for recipient vessel. C. Descending genicular vessel muscular branch to the vastus medialis for recipient vessel. D. Descending branch of the lateral circumflex femoral vessel for recipient vessel.", 500)

# ---------------------------------------------------------------- Flaps and Reconstructive Surgery 2e (col 12)
def _fl(key, n, cap, w=450): _k(key, "a", f"Flaps Figure {n}. {cap}", f"Flaps_ch{int(n.split('.')[0]):03d}_fig{n}.png", w)
for _n, _c, _w in [
 ("13.1", "Regional anatomy of the thigh.", 500), ("13.2", "Branching pattern of the deep femoral artery.", 500), ("13.3", "Vascular anatomy of the thigh.", 500),
 ("13.4", "Collateral pathways between the superficial femoral artery and deep femoral artery around the knee.", 450),
 ("13.5", "(A-E) Surgical exposure of the femoral vessels in the groin and proximal thigh.", 450),
 ("13.6", "Cross-sectional anatomy of the lower leg. The four distinct compartments include the anterior compartment (tibialis anterior, extensor hallucis longus, extensor digitorum longus, deep peroneal nerve, anterior tibial artery); the lateral compartment (peroneus longus, peroneus brevis, superficial peroneal nerve); deep posterior compartment (tibialis posterior, flexor hallucis longus, flexor digitorum longus, peroneal artery, posterior tibial artery, tibial nerve); and the superficial posterior compartment (soleus, gastrocnemius, plantaris).", 500),
 ("13.7", "Anatomy of the anterior compartment.", 500), ("13.8", "Anatomy of the common peroneal nerve and its branches.", 500),
 ("13.9", "Anatomy of the (A) superficial posterior compartment; (B) intermediate posterior.", 550),
 ("13.10", "Branching pattern of the popliteal artery and the tibio-peroneal trunk (posterior).", 450), ("13.11", "Anatomy of the tibial nerve and its branches.", 500),
 ("13.12", "(A-F) Surgical exposure (posterior) to the popliteal vessels at the knee.", 450), ("13.13", "(A-F) Surgical exposure of the posterior tibial artery.", 450),
 ("13.14", "(A-F) Surgical exposure of the anterior tibial artery.", 450), ("13.16", "Anatomic structures passing posterior to the medial malleolus.", 450),
 ("13.17", "Arterial branches between the dorsalis pedis and posterior tibialis/medial plantar arteries.", 400), ("13.18", "(A-D) Surgical exposure of the dorsalis pedis artery.", 400),
 ("13.19", "Anatomy of the great and small saphenous veins.", 500),
 ("22.5", "The most common lower extremity defect locations leading to exposure of critical structures (blood vessels, tendon, or bone) requiring reconstruction. The most standard reconstructive approaches are listed for each area.", 450),
 ("22.7", "General algorithmic approach to soft tissue reconstruction of the thigh region. FFMT, functioning free muscle transplantation; VAC, vacuum-assisted closure.", 400),
 ("22.8", "General algorithmic approach to soft tissue reconstruction of the knee and upper-third leg region. VAC, vacuum-assisted closure; MSAP, medial sural artery perforator; ALT, anterolateral thigh.", 400),
 ("22.10", "General algorithmic approach to soft tissue reconstruction of the middle-third leg region. FFMT, functioning free muscle transplantation; VAC, vacuum-assisted closure.", 400),
 ("22.11", "General algorithmic approach to soft tissue reconstruction of the ankle and lower-third leg region. VAC, vacuum-assisted closure.", 400),
 ("22.12", "General algorithmic approach to soft tissue reconstruction of the foot region.", 400),
 ("48.11", "The extensor digitorum brevis muscle flap. This type 2 muscle has a blood supply derived from the lateral tarsal artery, which is a branch of the dorsalis pedis artery.", 300),
 ("48.13", "Harvest of the extensor digitorum brevis muscle. The dorsalis pedis artery can be divided distal to the origin of the lateral tarsal vessels to provide for increased arc of the rotation for muscle transposition. The four slips of the muscle are broad and thin, measuring 4.5 x 6 cm in the adult, making the flap useful for relatively small wounds.", 300)]:
    _fl("F" + _n, _n, _c, _w)

# ---------------------------------------------------------------- Review of PRS ch 14 (col 12)
for _n, _c, _w in [
 ("14.1", "Major arterial supply to the lower extremities.", 450), ("14.2", "Femoral and profunda arteries.", 300),
 ("14.3", "Thigh. (A) Line drawing of the compartmental anatomy of the thigh. The three compartments comprise the medial (adductor), posterior (hamstring flexor), and anterior (extensor). (B) Transverse sonogram of the medial compartment of the thigh at the level of the pubis. (C) Transverse sonogram of the posterior compartment of the thigh.", 450),
 ("14.4", "Leg: cross-sections and fascial compartments.", 450), ("14.5", "Muscles of the foot and ankle.", 450), ("14.6", "Muscles of thigh: anterior view.", 500),
 ("14.7", "Muscles of leg (deep dissection): anterior view.", 450), ("14.8", "Sciatic nerve (L4, L5; S1, S2, S3) and posterior femoral cutaneous nerve (S1, S2, S3).", 500),
 ("14.9", "Common fibular (peroneal) nerve (L4, L5; S1, S2).", 500), ("14.10", "Tibial nerve (L4, L5; S1, S2, S3).", 500), ("14.11", "Anatomy of the foot: nerves.", 500),
 ("14.12", "(A) The tarsal tunnel and its neural contents, the terminal portion of the tibial nerve, medial plantar nerve, lateral plantar nerve, and medial calcaneal nerve, as well as the digital nerves. (B) The sensory distribution of the five nerves that supply sensation to the sole of the foot.", 400)]:
    _k("R" + _n, "a", f"Review of PRS Figure {_n}. {_c}", f"ReviewPRS_ch014_fig{_n}.png", _w, [TR14])

# ---------------------------------------------------------------- Netter 7e plates (col 11)
for _p, _ti in [(482, "Muscles of thigh: anterior views"), (483, "Muscles of thigh: anterior views (continued)"), (485, "Muscles of hip and thigh: posterior views"),
                (490, "Arteries and nerves of thigh: anterior views"), (491, "Arteries and nerves of thigh: anterior views (continued)"), (492, "Arteries and nerves of thigh: posterior view"),
                (496, "Thigh: serial cross sections"), (503, "Arteries of lower limb: schema"), (507, "Muscles of leg (superficial dissection): posterior view"),
                (508, "Muscles of leg (intermediate dissection): posterior view"), (509, "Muscles of leg (deep dissection): posterior view"), (510, "Muscles of leg: lateral view"),
                (511, "Muscles of leg (superficial dissection): anterior view"), (512, "Muscles of leg (deep dissection): anterior view"), (514, "Leg: cross sections and fascial compartments"),
                (520, "Tendon sheaths of ankle"), (521, "Muscles of dorsum of foot: superficial dissection"), (523, "Plantar region of foot: superficial dissection"),
                (524, "Muscles of plantar region of foot: first layer"), (525, "Muscles of plantar region of foot: second layer"), (527, "Interosseous muscles and deep arteries of foot"),
                (529, "Femoral nerve and lateral femoral cutaneous nerve"), (531, "Sciatic nerve and posterior femoral cutaneous nerve"), (532, "Tibial nerve"), (533, "Common fibular nerve")]:
    _k(f"NP{_p}", "n", f"Netter Plate {_p}. {_ti}.", f"Netter_plate{_p}.png", 500)

# ---------------------------------------------------------------- tables
_t("TF223", "a", T3.TF223, "<b>Flaps Table 22.3."); _t("TF224", "a", T3.TF224, "<b>Flaps Table 22.4.")
_t("TR141", "a", T3.TR141, "<b>Review of PRS Table 14.1.", [TR14]); _t("TR142", "a", T3.TR142, "<b>Review of PRS Table 14.2.", [TR14])
_t("TP161", "a", T3.TP161, "<b>PRS Essentials Table 1.", [TP16])

# ---------------------------------------------------------------- pass 3 assignment, most relevant first
_A3 = {}
def _a3(keys, guids):
    for g in guids: _A3[g] = _A3.get(g, []) + [k for k in keys if k not in _A3.get(g, [])]
_LEGC = ["M.t)WR0hBG", "4FmmpcDOQI", "AjI46T8cZH", "bhCoHjjFiz"]
_FASC = ["SzrTp/xF/+", "N6uPFkmTtZ"]
_PLANT = ["mb9Fr4bUYw", "pqN4fI4fnT", "S3wd1uyeOY", "4IIh95JJRq"]
# thigh
_a3(["R14.3", "F13.1", "NP496"], ["yPNYl9@qhe"] + _THIGH[1:]); _a3(["O05T1"], ["yPNYl9@qhe"] + _FASC)
_a3(["NP482", "NP483", "R14.6"], ["fqk+W3#U:}", "C37#Tci2}I"]); _a3(["NP482", "NP483"], ["sW4##KB6p<"])
_a3(["NP485", "NP492", "R14.8", "F13.3"], ["z%/fICDaGS"]); _a3(["NP531"], ["z%/fICDaGS", "J+i7rPeSio"])
_a3(["NP490", "NP491"], ["sW4##KB6p<", "t{|X!/7u2w", "j{d/]]cx|k", "vXa[Pw#!*b"] + _CANAL); _a3(["F13.1", "NP496"], _CANAL)
_a3(["NP529"], ["sW4##KB6p<", "8xgFXyKRFx"])
_a3(["R14.1", "NP503"], ["t{|X!/7u2w", "j{d/]]cx|k", "xj<.0%Rwln"]); _a3(["NP503"], ["D1kRNGVcOE"])
_a3(["F13.2", "R14.2"], ["j{d/]]cx|k", "hzJi.(5TaI"]); _a3(["R14.2", "F13.5"], ["t{|X!/7u2w"]); _a3(["F13.3"], ["j{d/]]cx|k"]); _a3(["F13.5"], ["Cv@WU:K+:H", "j{d/]]cx|k"])
_a3(["F13.4"], ["vXa[Pw#!*b", "pBzj67TPVG", "BDK3Jvom_&", "j{d/]]cx|k"]); _a3(["O332"], ["vXa[Pw#!*b", "pBzj67TPVG"])
# leg compartments and fasciotomy
_a3(["O241", "F13.6", "R14.4", "NP514"], _LEGC); _a3(["O05T2", "F13.6", "NP514", "O241", "R14.4"], _FASC + ["M.t)WR0hBG"]); _a3(["O05T3", "R14.5"], _FASC)
_a3(["F13.7", "NP511", "NP512", "R14.7"], ["4FmmpcDOQI", "qDfciZHTjl"]); _a3(["NP510"], ["AjI46T8cZH"])
_a3(["F13.9", "NP507", "NP508", "NP509"], ["bhCoHjjFiz", "a1g1ihf8Vs", "euZ9/hVKC6", "zV0s3N6SCw"]); _a3(["NP507", "NP508", "NP509"], ["eH2K[z(-zr", "zUf3Aj43vF", "apkm+IQGd4"])
# leg vessels and nerves
_a3(["F13.10", "F13.12", "O331"], ["xj<.0%Rwln"]); _a3(["F13.12", "O331"], ["eH2K[z(-zr"]); _a3(["F13.10"], ["90JqgLQL7R", "a1g1ihf8Vs"])
_a3(["F13.14", "O25T2", "O251"], ["xj<.0%Rwln"]); _a3(["F13.14", "O25T2"], ["qDfciZHTjl"]); _a3(["O25T2"], ["4FmmpcDOQI"])
_a3(["F13.13"], ["a1g1ihf8Vs", "PVRBe7zIaW"]); _a3(["F13.16", "O161", "NP520", "R14.12"], ["PVRBe7zIaW"])
_a3(["O161", "O141", "F13.18", "NP520"], ["qDfciZHTjl"]); _a3(["O161"], ["90JqgLQL7R", "6XmLOC0RZg"]); _a3(["NP520"], ["eY1zBFeZoY"])
_a3(["O147", "O1410", "O14T2"], ["90JqgLQL7R"])
_a3(["F13.8", "R14.9", "NP533"], ["J+i7rPeSio", "bWLB4qDM+8", "UB9aAnhEJw"]); _a3(["F13.8", "NP533"], ["AjI46T8cZH"]); _a3(["F13.8", "R14.9"], ["SWva2admqM"])
_a3(["F13.11", "R14.10", "NP532"], ["M68TNIYclF"]); _a3(["F13.11", "NP532"], ["S3wd1uyeOY"]); _a3(["F13.11"], ["apkm+IQGd4"])
_a3(["F13.19"], ["9gP2UqkiDV", "806jX1bGw2", "8xgFXyKRFx"]); _a3(["R14.11"], ["S3wd1uyeOY", "SWva2admqM", "pqtW9rqE0f"])
# open fractures and mangled extremity
_GUST3 = ["hiBxT4Nt7y", "+VwQLsG18m", "q8wnLJZ/jy", "TjX5iSWdcT", "rPdmWHFF+o", "D1kRNGVcOE", "m3G/rHyPsv", "+nfOy0bERF"]
_a3(["TR141", "TP161"], _GUST3); _a3(["TR142"], ["hiBxT4Nt7y", "+VwQLsG18m", "q8wnLJZ/jy", "TjX5iSWdcT"])
_a3(["TF224", "TF223"], ["3ZNnkkkqNs", "JZOt9cX3U0", "7T25gr5uEg"])
_a3(["O163", "O257"], ["m3G/rHyPsv"])
# diabetic and vascular
_a3(["O181"], ["LgBpG3zaNt", "MMNdyFt5+x"])
_a3(["O25T4", "O164", "O16T1", "O144", "O251"], ["GR/3xKtPYp"]); _a3(["O16T1"], ["hzJi.(5TaI"]); _a3(["O144"], ["PVRBe7zIaW"])
_a3(["O141", "F13.17", "O122"], ["hVNz0Ou5n2"])
# bone
_a3(["O11T2", "O11T3", "O11T4"], ["/LR0t5MvDP"]); _a3(["O244", "O24T1"], ["WwSvuXQxv8", "hOWYRncUzG"])
_a3(["O24T2"], ["AqrNcAT2Vg", "QjYIqHXPq1"]); _a3(["O24T3"], ["Uf7DQn7/az"])
# leg flaps
_a3(["F22.7"], ["ONkkDIcml/"]); _a3(["F22.5"], ["sn2t/p3EOd", "zUf3Aj43vF", "zV0s3N6SCw", "mb9Fr4bUYw"]); _a3(["O251"], ["sn2t/p3EOd"])
_a3(["F22.8", "O32T1"], ["zUf3Aj43vF", "XdjK8Ly0D1"]); _a3(["F22.10"], ["zV0s3N6SCw"]); _a3(["F22.11"], ["sn2t/p3EOd", "6XmLOC0RZg"])
_a3(["O261", "O262", "O26T1", "O26T2", "O263", "O264"], ["zV0s3N6SCw", "euZ9/hVKC6"])
_a3(["O151", "O15T1"], ["6XmLOC0RZg", "9gP2UqkiDV", "1J/dN/rFFv", "806jX1bGw2"])
_a3(["O201", "O20T3"], ["u2VRzffBvR"])
# foot
_a3(["O121", "NP523", "NP524", "NP525", "NP527"], _PLANT); _a3(["O122"], ["pqN4fI4fnT", "S3wd1uyeOY", "qDfciZHTjl", "SWva2admqM"])
_a3(["O131", "O133"], ["mb9Fr4bUYw", "S3wd1uyeOY"]); _a3(["O13T1"], ["pqN4fI4fnT", "mb9Fr4bUYw"]); _a3(["O141", "F13.17"], ["pqN4fI4fnT"])
_a3(["O123", "F22.12"], ["mb9Fr4bUYw", "4IIh95JJRq"]); _a3(["F48.11", "F48.13", "NP521", "R14.5"], ["4IIh95JJRq"]); _a3(["NP521"], ["qDfciZHTjl", "SWva2admqM"])
figrun.apply(110, NEW, UPD, K, _A3, strict=False)

# ---------------------------------------------------------------- repair of pass 1's Operative Techniques cross-tags ('Part.7-' -> 'Part.07')
_BADTAG = {}
def _fixtags(ts):
    out = []
    for x in ts:
        y = x.replace("::Part.7-::", "::Part.07::")
        if y != x: _BADTAG[x] = y
        out.append(y)
    return list(dict.fromkeys(out))
for _c in NEW: _c["tags"] = _fixtags(_c.get("tags", []))
for _g, _d in UPD.items():
    if "tags_add" in _d: _d["tags_add"] = _fixtags(_d["tags_add"])

# ---------------------------------------------------------------- scope, omissions
_P3 = ["flaps 13", "flaps 22", "flaps 48", "flaps 50", "flaps 51", "review_prs 14", "prs_essentials 16",
       "optech P7-05", "optech P7-11", "optech P7-12", "optech P7-13", "optech P7-14", "optech P7-15", "optech P7-16", "optech P7-18", "optech P7-20",
       "optech P7-24", "optech P7-25", "optech P7-26", "optech P7-32", "optech P7-33", "optech P7-43", "optech P7-44",
       "netter 482", "netter 483", "netter 485", "netter 490", "netter 491", "netter 492", "netter 496", "netter 503", "netter 507", "netter 508", "netter 509",
       "netter 510", "netter 511", "netter 512", "netter 513", "netter 514", "netter 520", "netter 521", "netter 522", "netter 523", "netter 524", "netter 525",
       "netter 527", "netter 529", "netter 531", "netter 532", "netter 533"]
FIGSCOPE += _P3; TBLSCOPE += _P3
_NOIMG = "no image in the PDF (caption, labels and leader lines only)"
_F = "flaps2:"; _O = "optech3:"
for _n in ["22.1", "22.2", "22.3", "22.4", "22.9", "22.15", "22.16", "22.17", "22.18"]: FIGSKIP[_F + "22:" + _n] = _NOIMG + "; case photographs of open fracture and bone reconstruction"
for _n in ["22.6", "22.14"]: FIGSKIP[_F + "22:" + _n] = _NOIMG + "; functioning free muscle transfer, no ch 110 card tests it (gap logged in NOTES)"
FIGSKIP[_F + "22:22.13"] = _NOIMG + "; tibialis posterior transfer case photographs"
for _i in range(1, 22):
    if _i not in (11, 13): FIGSKIP[_F + "48:48.%d" % _i] = _NOIMG + ("; foot local flap markings and dissections" if _i <= 15 else "; foot local flap case photographs")
for _i in range(1, 13): FIGSKIP[_F + "50:50.%d" % _i] = _NOIMG + ("; gastrocnemius flap anatomy and harvest" if _i <= 7 else "; gastrocnemius flap case photographs")
for _i in range(1, 16): FIGSKIP[_F + "51:51.%d" % _i] = _NOIMG + ("; soleus flap anatomy and harvest" if _i <= 12 else "; soleus flap case photographs")
FIGSKIP.update({
 _O + "P7-11:1": "radiographs and CT of a tibial nonunion; case imaging, no finding tested", _O + "P7-11:2": "tagged WBC scan of a nonunion; case imaging, no finding tested",
 _O + "P7-11:3": "radiograph of a nonunion; case imaging", _O + "P7-11:4": "coring reamer instrument set; equipment photograph", _O + "P7-11:5": "prep and drape of the iliac crest; set-up photograph",
 _O + "P7-11:T1": "clinical photograph of a bone defect; case photograph", _O + "P7-11:T5": "bone marrow aspirate with a Jamshidi needle" + _NOCARD,
 _O + "P7-12:T1": "forefoot reconstruction case photographs", _O + "P7-12:T2": "forefoot reconstruction case photographs", _O + "P7-12:T3": "forefoot reconstruction case photographs",
 _O + "P7-12:T4": "forefoot reconstruction case photographs", _O + "P7-12:T5": "forefoot reconstruction case photographs",
 _O + "P7-13:4": "heel defect photograph; case", _O + "P7-13:5": "lateral plantar midfoot defect photograph; case", _O + "P7-13:T2": "skin graft to the donor site; case photograph",
 _O + "P7-13:6": "long-term result photographs", _O + "P7-13:7": "long-term result photographs", _O + "P7-13:8": "long-term result photographs",
 _O + "P7-14:2": "dorsalis pedis recipient exposure in a case; no card tests foot recipient vessel choice (gap logged in NOTES)",
 _O + "P7-14:3": "first plantar metatarsal recipient exposure; no card tests foot recipient vessel choice (gap logged in NOTES)",
 _O + "P7-14:5": "medial plantar recipient exposure; no card tests foot recipient vessel choice (gap logged in NOTES)",
 _O + "P7-14:6": "lateral plantar recipient exposure; no card tests foot recipient vessel choice (gap logged in NOTES)",
 _O + "P7-14:8": "superficial venous system of the foot" + _NOCARD, _O + "P7-14:9": "melanoma heel case photograph",
 _O + "P7-14:11": "lateral decubitus positioning for TDAP harvest; set-up photograph", _O + "P7-14:12": "total heel reconstruction with a TDAP flap; result photographs",
 _O + "P7-14:T1": "heel defect after tumor excision; case photograph", _O + "P7-14:T3": "TDAP flap design and elevation in a case" + _NOCARD.replace("it", "the TDAP flap"),
 _O + "P7-14:T4": "microanastomosis photograph; no finding", _O + "P7-14:T5": "flap inset after defatting; case photograph",
 _O + "P7-16:2": "exposed medial malleolus defect; case photograph", _O + "P7-16:5": "healed result photograph",
 _O + "P7-20:2": "Achilles rupture ultrasound and MRI" + _NOCARD.replace("it", "Achilles rupture imaging"), _O + "P7-20:3": "prone positioning; set-up photograph",
 _O + "P7-20:T1": "suture pattern for Achilles repair" + _NOCARD.replace("it", "primary Achilles repair"), _O + "P7-20:T2": "end-to-end Achilles repair" + _NOCARD.replace("it", "primary Achilles repair"),
 _O + "P7-24:2": "MRI of a proximal tibial tumor; case imaging", _O + "P7-24:3": "positioning for contralateral fibula harvest; set-up",
 _O + "P7-25:2": "medial sural recipient vessels in a case; no card tests leg recipient vessel choice (gap logged in NOTES)",
 _O + "P7-25:3": "anterior tibial recipient vessels in a case; exposure shown on the placed Tech Fig 2 and Figure 1",
 _O + "P7-25:4": "posterior tibial recipient vessels in a case; no card tests leg recipient vessel choice (gap logged in NOTES)",
 _O + "P7-25:5": "peroneal recipient vessels with a chimeric TDAP flap; case photographs", _O + "P7-25:6": "peroneal perforators as recipients" + _NOCARD.replace("it", "perforator recipients"),
 _O + "P7-25:8": "positioning for flap harvest; set-up photograph", _O + "P7-25:T1": "wound preparation; case photograph", _O + "P7-25:T3": "flap design with transparent film; case photograph",
 _O + "P7-25:T5": "defatting of a perforator flap; case photograph", _O + "P7-25:9": "cases of lower leg reconstruction; result photographs",
 _O + "P7-32:1": "healed medial gastrocnemius flap; result photograph",
 _O + "P7-33:T1": "wound preparation of the posterior knee; case", _O + "P7-33:T2": "lateral decubitus positioning; set-up", _O + "P7-33:T3": "chimeric TDAP flap outline; case",
 _O + "P7-33:T4": "harvested chimeric TDAP flap; case", _O + "P7-33:T5": "transferred chimeric TDAP flap; case", _O + "P7-33:3": "result of a chimeric free flap to the knee; result photographs",
 _O + "P7-43:1": "midfoot amputation levels" + _NOCARD.replace("it", "partial foot amputation levels") + " (gap logged in NOTES)",
 _O + "P7-43:2": "hindfoot and ankle amputation levels" + _NOCARD.replace("it", "partial foot amputation levels") + " (gap logged in NOTES)",
 _O + "P7-43:T1": "transmetatarsal amputation technique" + _NOCARD.replace("it", "partial foot amputation levels") + " (gap logged in NOTES)",
})
TBLSKIP.update({
 _F + "22:tbl22.1": "two-column list of acute and chronic etiologies of lower extremity defects; no classification, threshold or decision rule",
 _F + "22:tbl22.2": "general trauma Injury Severity Score worksheet with the AIS severity labels; not specific to the lower extremity and no card tests the ISS",
})
NOTES += [
 "Pass 3 (Operative Techniques, Flaps, Review of PRS, PRS Essentials, Netter): every crop looked at on contact sheets on 2026-10-28; nine re-cut. Flaps 13.9 panel B and Op Tech P7-14 Fig 1 panel A and P7-25 Fig 1 panels A to C sit on the facing page and were stacked onto the figure.",
 "Flaps ch 22 photographs and ch 48, 50 and 51 figures (all but 48.11 and 48.13) have no image in the PDF, only the caption, labels and leader lines (looked at: p388-406, 815-837, 855-861, 869-878). Omitted for that reason.",
 "Flaps Table 22.3 (MESS) is not in the table index; typed and placed on the mangled-extremity cards with the Neligan MESS table.",
 "Review of PRS Table 14.1 prints the type 1 wound size as '1 cm' (Janis and Grabb: less than 1 cm); typed as printed with a VERIFY line under the table. Review of PRS uses 3a to 3c with 'usually >10 cm' wounds; Grabb defines type II as 1 cm or more without extensive damage.",
 "MESS points: Neligan V4 Table 2.2 prints shock 1, 2, 3 and age 1, 2, 3 (looked at on the page, p109); Flaps Table 22.3 (from McNamara 1994) prints shock 0, 1, 2 and age 0, 1, 2. Both typed as printed and both are on the same cards; no card tests the shock or age points. Recorded, not resolved.",
 "PRS Essentials Table 1 is a raster image in the PDF; it was checked against the page by eye, not by the text check.",
 "Netter plates 485, 492, 529 and Op Tech P7-11 Tech Fig 3 are already in the user's media from earlier runs; referenced by file name, not shipped again.",
 "Operative Techniques cross-tags written by pass 1 read 'Part.7-' (OTAG sliced the code); pass 3 rewrites them to 'Part.07' on the notes of this chapter, matching the collection's other Op Tech tags.",
 "Card gaps for a future update run (pass 3 figures omitted because no card tests them): foot and leg recipient vessel choice (dorsalis pedis, first plantar metatarsal, medial and lateral plantar, medial sural, posterior tibial), functioning free muscle transfer, partial foot amputation levels, primary Achilles rupture repair, TDAP flap.",
]
