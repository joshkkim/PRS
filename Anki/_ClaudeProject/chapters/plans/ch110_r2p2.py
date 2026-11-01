# =====================================================================================================
# CH 110 FIGURE RERUN, PASS 2 (2026-10-24): Neligan 5e V4 ch 1, 2, 4, 5, 7, 8, 9.1, 9.2, 9.3. Executed at the end of ch110_r2.py.
# Figures are cropped from the page (Neligan figures are tiled with vector labels); every crop was checked on a contact sheet.
# =====================================================================================================
SOURCES += ["2026-10-24 figure rerun, pass 2: figures and tables read from the pages of Neligan 5e V4 ch 1, 2, 4, 5, 7, 8, 9.1, 9.2 and 9.3"]
def _nf(key, fig, cap, w=450):
    ch = "V4-" + fig.rsplit(".", 1)[0] if fig.count(".") == 1 else "V4-" + ".".join(fig.split(".")[:2])
    _k(key, "a", f"Neligan V4 Figure {fig}. {cap}", f"Neligan_V4_ch{ch}_fig{fig}.png", w)
# ---- V4-1 anatomy
for _f, _c, _w in [
 ("1.1", "Bony attachments of buttock and thigh muscles.", 500), ("1.2", "Harvest sites for iliac crest bone graft.", 350),
 ("1.3", "Muscles of hip and thigh: posterior views.", 500), ("1.4", "Arteries and nerves of thigh: deep dissection (posterior view).", 500),
 ("1.5", "The medial femoral periosteal bone flap.", 300), ("1.6", "Surface anatomy: superficial veins and nerves.", 500),
 ("1.7", "Muscles of hip and thigh: lateral view.", 450), ("1.8", "Thigh: serial cross-sections.", 500),
 ("1.9", "Arteries and nerves of thigh: anterior views.", 500), ("1.10", "Pes anserinus.", 350), ("1.11", "Segmental blood supply to the sartorius muscle.", 350),
 ("1.12", "Muscles of the thigh.", 500), ("1.13", "Muscles of the thigh, deep dissection: anterior view.", 450), ("1.14", "Femoral and profunda arteries.", 350),
 ("1.15", "Lateral circumflex femoral artery system. ALT, anterolateral thigh; TFL, tensor fascia lata.", 450), ("1.16", "Lateral circumflex femoral artery (LCFA).", 350),
 ("1.17", "Profunda femoris perforating branches.", 350), ("1.18", "Femoral nerve and lateral cutaneous femoral nerves.", 500),
 ("1.19", "Sciatic nerve (L4, L5; S1, S2, S3) and posterior femoral cutaneous nerve (S1, S2, S3).", 500), ("1.20", "Obturator nerve.", 500),
 ("1.22", "Bony attachments of muscles of leg.", 500), ("1.23", "Fibular free flap.", 400), ("1.24", "Leg: cross-sections and fascial compartments.", 500),
 ("1.25", "Muscles of leg (superficial dissection): anterior view.", 550), ("1.26", "Muscles of leg (deep dissection): anterior view.", 500),
 ("1.27", "Tibial nerve.", 500), ("1.28", "Muscles, arteries, and nerves of leg: deep dissection (posterior view).", 500), ("1.29", "The popliteal artery.", 250),
 ("1.30", "Posterior tibial and peroneal artery and tibial nerve.", 350), ("1.31", "Leg vasculature.", 500),
 ("1.32", "Anterior tibial artery incision and deep peroneal nerve (retracted).", 350), ("1.33", "Common fibular (peroneal) nerve.", 500),
 ("1.35", "Muscles of dorsum of foot: superficial dissection.", 500), ("1.36", "Fascial components of foot.", 500), ("1.37", "Sole of foot: superficial dissection.", 450),
 ("1.39", "Muscles of sole of foot: first layer.", 450), ("1.40", "Muscles of sole of foot: second layer.", 550), ("1.41", "Anatomy of the foot: nerves.", 500),
 ("1.42", "The peroneal artery.", 250)]:
    _nf("N" + _f, _f, _c, _w)
# 1.38: the printed caption ('Muscles of the foot and ankle') does not match the drawing; captioned from the drawing's own labels (see NOTES)
_nf("N1.38", "1.38", "Foot compartments (A); dorsal and medial fasciotomy incisions (B).", 500)
# ---- V4-2 trauma
for _f, _c, _w in [
 ("2.2", "(A) Open tibiofibular fracture of the left leg after a traffic accident in a 74-year-old patient. As the wound is clearly demarcated and clean, emergency flap coverage was planned with a multidisciplinary team via the orthoplastic approach. (B) The patient was transferred from the emergency room to the operation room for fixation and flap coverage within 12 h of trauma.", 500),
 ("2.3", "Open tibiofibular fracture with severe soft-tissue contusion after trauma in a 56-year-old patient. During the emergency operation, the plastic surgeon performed debridement of nonviable tissue, evaluated the soft-tissue injury, and decided to perform delayed reconstruction of soft tissue after demarcation of the wound.", 500),
 ("2.4", "(A) Flap necrosis of the thigh wound 10 days after degloving injury and pelvic bone fracture. (B) Pinpoint bleeding after debridement of nonviable tissue was noticed. (C) Split-thickness skin grafting was performed.", 450),
 ("2.5", "(A) A propeller flap was planned to cover the posterior thigh soft-tissue defect. Color duplex scan was used to locate the perforator and check the axis of the pedicle. The flap was designed along the perforator axis. (B) The perforator was dissected proximally, and the flap was elevated based on the perforator.", 450),
 ("2.6", "(A) The perforator was located using a color duplex scan. (B) The nearest perforator with good pulsation and a long axis was used for the propeller flap. The flap was designed on the medial thigh along the axis of the perforator.", 450),
 ("2.7", "(A) Improper design of the perforator-based propeller flap led to partial necrosis. The tip of the perforator was necrotized and plate was exposed. (B) The necrotic tip was removed and debridement of the wound bed was undertaken.", 450),
 ("2.8", "(A) Gustilo-Anderson type IIIC open tibiofibular fracture with massive soft-tissue contusion and degloving injury. Initially, the external fixator was applied and debridement of necrotic tissue and removal of foreign body were performed. (C) NPWT was temporarily applied in the interval between the debridements as a bridge therapy.", 450),
 ("2.9", "For a long and narrow defect with scarring (A), a gracilis muscle free flap can be used (B). (C) A gracilis muscle flap and skin graft were performed.", 350),
 ("2.10", "(D) The ALT perforator flap was elevated with a piece of vascularized muscle to fill the dead space.", 400),
 ("2.11", "(A) A 30-year-old patient with a soft-tissue defect, total necrosis of the Achilles tendon, and bone exposure was referred for reconstructive surgery. (B) An anterolateral thigh perforator flap was elevated to cover the exposed bone.", 450),
 ("2.14", "(A) A 52-year-old patient had non-union of the femur after three fixation surgeries, including two bone graft surgeries, over 3 years. (C,D) The medial femoral condyle periosteal flap was harvested from the contralateral limb to cover the fracture site to augment the bone healing.", 400),
 ("2.15", "(A,B) A 61-year-old patient with a left leg Gustilo-Anderson type IIIC open tibiofibular fracture was transferred to our hospital for limb salvage. (D) The &ldquo;spare part&rdquo; concept was applied in this patient because of the multiple injuries.", 400)]:
    _nf("N" + _f, _f, _c, _w)
# ---- V4-4 sarcoma
_nf("N4.3", "4.3", "Historical overview of various fibula-pro-tibia techniques for lower leg reconstruction.", 550)
_nf("N4.5", "4.5", "(E) A pedicled medial gastrocnemius muscle flap was used for closure. (F) Serial incision of the muscle tendon and fascia was performed to expand the reach of the flap and to allow supple wound closure.", 400)
_nf("N4.11", "4.11", "(A) The right distal femur of a 12-year-old girl showing an osteosarcoma. (B) A 21 cm fibula bone flap was harvested. (C) The 15 cm long intercalary allograft and a vascularized fibula bone flap placed into the medullary canal of the allograft.", 400)
# ---- V4-5 coverage
for _f, _c, _w in [
 ("5.2", "The reconstructive elevator requires creative thoughts and considerations of multiple variables to achieve the best form and function rather than a sequential climb up the ladder.", 300),
 ("5.5", "Preoperative computed tomographic angiogram revealing collateral flows on bilateral femoral arteries for a patient with diabetes and poor pedal pulses.", 400),
 ("5.6", "(A) A patient with chronic osteomyelitis is noted with soft-tissue defect. (B) Complete debridement including resection of the involved bone was performed. (C) Flap coverage with well-vascularized anterolateral thigh flap combined with vastus lateralis muscle tissue was used with 6 weeks of antibiotic treatment.", 450),
 ("5.7", "A diabetic patient after partial amputation of the foot was noted with a poorly healing stump. (A,B) The angiogram revealed poor flow to the lower leg, and femoral popliteal bypass was performed. (C,D) With improved circulation, the patient underwent reconstruction with anterolateral thigh perforator flap and the foot was salvaged.", 450),
 ("5.8", "(A) A patient with soft-tissue sarcoma of the knee region was noted. (B,C) After wide excision including the bone, a hemi-gastrocnemius muscle was elevated to resurface the knee joint.", 450),
 ("5.9", "A patient with total knee replacement presented with unstable skin and pending exposure of the knee implant. (A) The unstable region of the skin was completely debrided and irrigated. (B) A large anterolateral thigh perforator flap including the deep fascia was taken to resurface the exposed prosthesis.", 300),
 ("5.10", "Tensor fascia lata flap elevation. When based on the dominant pedicle, located 8-10 cm below the anterior superior iliac spine, anterior arc of location will reach the abdominal areas, groin, and perineum while the posterior arc can reach the greater trochanter, ischium, perineum, and sacrum.", 400),
 ("5.11", "Rectus femoris muscle flap elevation. It is a type II pattern of circulation (the dominant pedicle is the descending branch of the lateral circumflex femoral artery with minor pedicles from the ascending branch of the same vessel as well as from muscle branches of the superficial femoral artery).", 350),
 ("5.12", "Gracilis muscle flap elevation. It is a type II circulation pattern (the dominant pedicle is the terminal branch of the medial circumflex femoral artery and one or two minor pedicles arise as branches of the superficial femoral artery).", 450),
 ("5.13", "Soleus muscle flap elevation. (A) It is a type II circulation pattern (with dominant pedicles from the popliteal, posterior tibial, and peroneal arteries and the minor pedicles rise from posterior tibial and peroneal arteries supplying the distal medial and lateral bellies, respectively) and can cover the middle and lower third of the leg.", 450),
 ("5.14", "Gastrocnemius flap elevation. It is a type I circulation pattern (the medial muscle is supplied by the medial sural artery, and the lateral muscle is supplied by the lateral sural artery) and provides coverage to the upper third of the tibia, suprapatellar thigh, and knee regions.", 350),
 ("5.15", "The elevation for fasciocutaneous flaps is made underneath (subfascial dissection) and including the deep fascia. The skin flap can be harvested over the deep fascia (suprafascial dissection) or between the deep and the superficial fat (superficial fascia dissection).", 450),
 ("5.16", "Note the propeller flap rotated up to 180 degrees based on the perforator.", 300),
 ("5.17", "(B) After the cancer resection, a perforator was found near the defect, which enabled a freestyle propeller flap to be designed. (C) A near 180-degree rotation was made based on this perforator.", 300),
 ("5.21", "The lateral thigh flap. This is located along the lateral aspect of the thigh between the greater trochanter and the knee and can be based on the three perforating branches of the profunda femoris.", 300),
 ("5.22", "The anterolateral thigh flap. Numerous perforators are found along the region of the intermuscular septum between the vastus lateralis and the rectus femoris. These perforators usually drain into the descending branch of the lateral femoral circumflex artery, then proximally to the lateral circumflex artery, and then to the profunda femoris artery.", 350),
 ("5.23", "(A,B) The deep fat portion of the anterolateral thigh can be debulked to obtain a thinner pliable flap. (C,D) The patient with a soft-tissue defect of the ankle region is seen with excellent contour after reconstruction without further debulking.", 400),
 ("5.24", "The reverse sural artery flap is a fasciocutaneous flap based on the median superficial sural artery and its communication with the perforating branch of the peroneal artery situated in the region of the lateral malleolar gutter. Reverse flow is established after elevation of the flap and with division of the sural artery and the nerve proximally.", 450)]:
    _nf("N" + _f, _f, _c, _w)
# ---- V4-7 bone
for _f, _c, _w in [
 ("7.2", "A double-barrel fibular flap is prepared. Periosteal elevation (A) and cut with piezosurgery are performed (B,C). A double-barrel fibular flap with a thin periosteal bridge is then available for reconstruction (D).", 450),
 ("7.3", "Femoral reconstruction with DBF. (A) A 63-year-old man presented with a high-energy open fracture of the distal metaphysis of the left femur. A fibular flap was harvested from the contralateral leg and prepared in a double-barrel fashion, then fixed with screws and plate.", 400),
 ("7.4", "The type of assemblage between the fibula and the allograft changes according to the size of the recipient bone and the level of resection: for femoral diaphyseal reconstruction, the fibular flap may be located either medially to the allograft or placed in the medullar canal of the allograft.", 300),
 ("7.5", "Intramedullar location of the fibula in a concentric fashion is the most frequently used type of assemblage for femoral reconstruction.", 250),
 ("7.6", "Femoral reconstruction with fibular flap plus allograft. (A) A 9-year-old male presented with a Ewing sarcoma of the left femur. A fibular flap from the contralateral leg was placed into the medullary canal of a frozen allograft (B-D).", 450),
 ("7.7", "Tibial reconstruction with fibular free flap. (A) A 62-year-old female was affected by adamantinoma located at the mid shaft of her right tibia. A fibular flap was harvested from the contralateral leg and placed into the medullary canal of the tibial bony stumps.", 450),
 ("7.8", "Ankle fusion with osteocutaneous fibular flap. An osteocutaneous fibular flap was harvested from the contralateral leg (C) and placed into the medullary canal proximally and distally.", 450),
 ("7.9", "Tibial reconstruction with fibular free flap plus allograft. (C,D) The bone defect was reconstructed with fibular flap plus an allograft.", 450),
 ("7.10", "Calcaneal reconstruction with iliac crest free flap.", 400), ("7.11", "Navicular bone reconstruction with MFC free flap.", 400)]:
    _nf("N" + _f, _f, _c, _w)
# ---- V4-8 foot
for _f, _c, _w in [
 ("8.1", "(A) Each of the three branches of the posterior tibial artery supply specific parts of the plantar foot: the calcaneal branch supplies the plantar heel, the medial plantar artery supplies the instep, and the lateral plantar artery supplies the rest of the plantar foot. (B) The dorsalis pedis supplies the dorsal foot. (C) The calcaneal branch of the peroneal artery feeds the lateral heel, and the anterior perforating branch feeds the anterior lateral ankle.", 450),
 ("8.2", "(A) The important arterial-arterial connection between the dorsalis pedis and lateral plantar artery via a patent arch between the first and second proximal metatarsal. (B) The arterial-arterial connection between the anterior perforating branch of the peroneal with the anterior tibial artery via the lateral malleolar artery. (C) The arterial-arterial connection between the posterior tibial and peroneal arteries at the level of the ankle.", 450),
 ("8.3", "(A) The angiogram picture of the three important arterial-arterial connections. (B) The peroneal artery can restore blood flow to both an occluded anterior tibial artery and a severely diseased posterior tibial artery via the arterial-arterial connections.", 400),
 ("8.4", "(A) An ulcer over the distal anterior tibial artery angiosome that is not healing despite a palpable posterior tibial pulse. (B) Angiogram shows that both the anterior tibial artery and the peroneal artery are occluded.", 400),
 ("8.6", "Applying blue dye (methylene blue or surgical marker) to paint the entire surface of the wound so that no area is missed during debridement is critical for removal of all surface biofilm.", 450),
 ("8.7", "(A) Serial excision of a chronic and/or infected wound with a scalpel, rongeur, and saw to normal-color tissue (red, yellow, white) is critical to establishing a clean base. This is the technique to successfully convert a chronic wound into an acute wound.", 450),
 ("8.8", "Ilizarov is useful both in immobilizing joints and offloading the foot (especially useful for plantar or posterior heel wounds).", 400),
 ("8.11", "(A) Patient had a large plantar heel ulcer. (B) A full-thickness skin graft 30/1000 inch was harvested from the instep to be placed over the plantar heel. (C) The donor site was then grafted with a split-thickness skin graft.", 450),
 ("8.12", "(A) This is a distal anterior tibial tendon wound recalcitrant to closure. (B) The extensor digitorum tendon is harvested and rotated 180&deg; to cover the exposed anterior tibial tendon. (C) The muscle is skin grafted.", 450),
 ("8.18", "(A) Patient had a large traumatic wound with a defect between the midfoot and heel plantar surface. A large rotation flap was performed from the instep and the donor site was skin grafted.", 400),
 ("8.19", "(A) Patient has a chronic ulcer over the proximal fifth metatarsal head. (B) After excision and debridement to clean healthy tissue, the flexor digitorum brevis was dissected out. (C) It was rotated 100&deg; to cover the proximal fifth metatarsal and the donor site is closed.", 250),
 ("8.21", "(A) Patient developed an infected Charcot midfoot that was not salvageable. (B) She underwent resection of the midfoot bones and in the process, three flaps remained. The medial plantar flap was used to close the amputation site (C).", 400),
 ("8.22", "Patient presented with a medial malleolar wound with osteomyelitis. (A) After adequate debridement, the abductor hallucis brevis (AHB) was harvested and used to cover the defect. The muscle was then skin grafted and the ankle immobilized.", 450),
 ("8.23", "(A) A diabetic patient developed a plantar heel ulcer due to calcaneal gait. Her Achilles tendon was tightened and the flexor digitorum flap was drawn out (B) and dissected (C). The muscle was covered with overlying thin glabrous skin flaps.", 350),
 ("8.24", "Patient had extensive osteomyelitis of the calcaneus removed. (A) When the wound was clean, it was packed with methyl-methacrylate beads. (B) The abductor digital minimi flap was harvested. (C) The wound was then closed and the muscle was skin grafted.", 450),
 ("8.25", "(A) Plantar heel melanoma excised. (B) Medial plantar artery flap dissected out and rotated in position. Note that the abductor hallucis brevis (AHB) muscle was preserved as a suitable bed for skin graft. (C) The flap was inset, and the donor site was skin grafted.", 450),
 ("8.26", "This is an ulcer over the distal end of the Achilles tendon insertion into the calcaneus that was excisionally debrided. (A) A lateral calcaneal flap was elevated without disturbing the lateral calcaneal artery. The flap was rotated to cover the defect. (B) The donor site was skin grafted.", 450),
 ("8.29", "(A) The patient had an exposed distal medial tibial fracture. (B) A medial plantar flap was harvested. (C) It was rotated in position, and the donor site over the intact abductor hallucis muscle was skin grafted.", 450),
 ("8.30", "The bone cut is measured from the tibial tubercle and should be between 12 and 18 cm. In the ischemic limb with an open popliteal artery but no distal runoff, it can be as short as 8 cm. The skin cut is 3-4 cm more distal to the bone cut to allow the suture line to be off the distal tibial cut.", 300),
 ("8.31", "The tibia is cut, and then the fibula is cut 1-2 cm shorter than the tibia. The underlying peroneal muscles and deep posterior tibial muscles remain undisturbed.", 350),
 ("8.38", "Ertl below-knee amputation. The fibula is cut 1.5 to 2 cm distal to the tibia to bridge the distal gap between the two. Great care is taken to avoid damaging the peroneal artery in the process.", 450)]:
    _nf("N" + _f, _f, _c, _w)
# ---- V4-9.2 diabetic foot
_k("N9.2.4", "a", "Neligan V4 Figure 9.2.4. Total contact cast (TCC): clinical images (A,B). The total contact cast (TCC) can be a useful short-term off-loading treatment modality for balancing aberrant force distribution, especially about the plantar foot, while simultaneously permitting patient ambulation.", "Neligan_V4_chV4-9.2_fig9.2.4.png", 400)
_k("N9.2.5", "a", "Neligan V4 Figure 9.2.5. External fixator: clinical image, AP view. Postoperative status post application of combined offloading and static immobilizing and compressive circular external fixator.", "Neligan_V4_chV4-9.2_fig9.2.5.png", 300)
_k("N9.2.11", "a", "Neligan V4 Figure 9.2.11. Posterior tibial tendon transfer (PTTT). Sequential cadaveric performance of the PTTT into the cuboid bone via a four-incision approach (A,B), with harvesting of the PT tendon at its insertion (C), passing of the tendon to the deep posterior leg compartment, proximal to the flexor retinaculum.", "Neligan_V4_chV4-9.2_fig9.2.11.png", 450)
# ---- Neligan tables
for _key, _h, _id in [("TN11", TT.TN11, "Neligan V4 Table 1.1."), ("TN12", TT.TN12, "Neligan V4 Table 1.2."), ("TN13", TT.TN13, "Neligan V4 Table 1.3."),
                      ("TN14", TT.TN14, "Neligan V4 Table 1.4."), ("TN15", TT.TN15, "Neligan V4 Table 1.5."), ("TN16", TT.TN16, "Neligan V4 Table 1.6."),
                      ("TN21", TT.TN21, "Neligan V4 Table 2.1."), ("TN22", TT.TN22, "Neligan V4 Table 2.2."), ("TN911", TT.TN911, "Neligan V4 Table 9.1.1.")]:
    _t(_key, "a", _h, _id)

_THIGH = ["yPNYl9@qhe", "fqk+W3#U:}", "C37#Tci2}I", "vSU{4+N@6O", "z%/fICDaGS", "nF/dwV?2,P", "sW4##KB6p<"]
_CANAL = ["Mr[96xZaQ)", "Cv@WU:K+:H", "COATy)q1dE", "b2(t*%LgUw"]
_GUSTILO = ["hiBxT4Nt7y", "+VwQLsG18m", "q8wnLJZ/jy", "TjX5iSWdcT", "rPdmWHFF+o", "D1kRNGVcOE", "m3G/rHyPsv", "+nfOy0bERF"]
_A2 = {}
def _add(keys, guids):
    for g in guids: _A2[g] = _A2.get(g, []) + [k for k in keys if k not in _A2.get(g, [])]
_add(["N1.1"], ["yPNYl9@qhe", "C37#Tci2}I", "HCw84Ri0Qn"]); _add(["N1.2"], ["/LR0t5MvDP", "Uf7DQn7/az"])
_add(["N1.3", "N1.4"], ["z%/fICDaGS"]); _add(["N1.4"], ["BDK3Jvom_&"]); _add(["N1.5"], ["pBzj67TPVG", "vXa[Pw#!*b"])
_add(["N1.6"], ["8xgFXyKRFx", "pqtW9rqE0f", "SWva2admqM", "9gP2UqkiDV"]); _add(["N1.7"], ["u2VRzffBvR", "yPNYl9@qhe"])
_add(["N1.8"], ["yPNYl9@qhe", "fqk+W3#U:}", "vSU{4+N@6O", "z%/fICDaGS"] + _CANAL)
_add(["N1.9"], ["sW4##KB6p<", "t{|X!/7u2w", "j{d/]]cx|k", "vXa[Pw#!*b", "BDK3Jvom_&"] + _CANAL)
_add(["N1.10"], ["HCw84Ri0Qn"]); _add(["N1.11"], ["NPo+TlvVqL", "Cv@WU:K+:H"]); _add(["N1.12"], ["fqk+W3#U:}", "C37#Tci2}I", "vSU{4+N@6O", "z%/fICDaGS"])
_add(["N1.13"], ["C37#Tci2}I", "fqk+W3#U:}", "vSU{4+N@6O", "BDK3Jvom_&"]); _add(["N1.14"], ["j{d/]]cx|k", "t{|X!/7u2w", "hzJi.(5TaI", "vXa[Pw#!*b"])
_add(["N1.15", "N1.16"], ["hzJi.(5TaI"]); _add(["N1.15"], ["u2VRzffBvR"]); _add(["N1.17"], ["j{d/]]cx|k", "hzJi.(5TaI"])
_add(["N1.18"], ["sW4##KB6p<", "8xgFXyKRFx", "u2VRzffBvR"]); _add(["N1.19"], ["z%/fICDaGS", "J+i7rPeSio", "M68TNIYclF"]); _add(["N1.20"], ["nF/dwV?2,P", "vSU{4+N@6O"])
_add(["N1.22"], ["M.t)WR0hBG", "4FmmpcDOQI"]); _add(["N1.23"], ["WwSvuXQxv8", "hOWYRncUzG", "AqrNcAT2Vg", "Uf7DQn7/az"])
_add(["N1.24"], ["M.t)WR0hBG", "4FmmpcDOQI", "AjI46T8cZH", "bhCoHjjFiz", "SzrTp/xF/+", "N6uPFkmTtZ", "a1g1ihf8Vs"])
_add(["N1.25"], ["4FmmpcDOQI", "qDfciZHTjl", "AjI46T8cZH"]); _add(["N1.26"], ["4FmmpcDOQI", "qDfciZHTjl", "xj<.0%Rwln", "SWva2admqM"])
_add(["N1.27"], ["M68TNIYclF", "S3wd1uyeOY", "apkm+IQGd4"]); _add(["N1.28"], ["a1g1ihf8Vs", "PVRBe7zIaW", "bhCoHjjFiz", "euZ9/hVKC6", "90JqgLQL7R"])
_add(["N1.29"], ["xj<.0%Rwln", "eH2K[z(-zr"]); _add(["N1.30"], ["a1g1ihf8Vs", "PVRBe7zIaW", "90JqgLQL7R", "6XmLOC0RZg"])
_add(["N1.31"], ["xj<.0%Rwln", "D1kRNGVcOE", "6XmLOC0RZg", "a1g1ihf8Vs"]); _add(["N1.32"], ["xj<.0%Rwln", "4FmmpcDOQI"])
_add(["N1.33"], ["J+i7rPeSio", "bWLB4qDM+8", "UB9aAnhEJw", "AjI46T8cZH", "4FmmpcDOQI", "SWva2admqM"])
_add(["N1.35"], ["qDfciZHTjl", "4IIh95JJRq", "SWva2admqM"]); _add(["N1.36"], ["PVRBe7zIaW", "eY1zBFeZoY"]); _add(["N1.37"], ["mb9Fr4bUYw", "S3wd1uyeOY", "pqN4fI4fnT"])
_add(["N1.38"], ["N6uPFkmTtZ", "SzrTp/xF/+"]); _add(["N1.39"], ["4IIh95JJRq", "pqN4fI4fnT"]); _add(["N1.40"], ["pqN4fI4fnT", "S3wd1uyeOY"])
_add(["N1.41"], ["S3wd1uyeOY", "SWva2admqM", "pqtW9rqE0f", "8xgFXyKRFx"]); _add(["N1.42"], ["90JqgLQL7R", "6XmLOC0RZg"])
_add(["N2.2"], ["EWQmSi+u7f", "2FI4ij+HAT"]); _add(["N2.3"], ["2FI4ij+HAT", "b1YBhxputC"]); _add(["N2.4"], ["b1YBhxputC"])
_add(["N2.7", "N2.5", "N2.6", "N5.16", "N5.17"], ["Dl+vEmkhc+"]); _add(["N2.8"], ["TjX5iSWdcT", "2FI4ij+HAT"]); _add(["N2.9", "N2.10"], ["ONkkDIcml/"])
_add(["N2.11"], ["u2VRzffBvR"]); _add(["N2.14"], ["pBzj67TPVG"]); _add(["N2.15"], ["TjX5iSWdcT", "3ZNnkkkqNs"])
_add(["N4.3"], ["Uf7DQn7/az", "AqrNcAT2Vg"]); _add(["N4.5"], ["XdjK8Ly0D1", "zUf3Aj43vF"]); _add(["N4.11"], ["QjYIqHXPq1", "AqrNcAT2Vg"])
_add(["N5.2"], ["sn2t/p3EOd", "ONkkDIcml/"]); _add(["N5.5"], ["m3G/rHyPsv", "SGU2vxEh1I"]); _add(["N5.6"], ["ONkkDIcml/", "b1YBhxputC"]); _add(["N5.7"], ["SGU2vxEh1I"])
_add(["N5.8", "N5.9"], ["zUf3Aj43vF"]); _add(["N5.10"], ["u2VRzffBvR"]); _add(["N5.11"], ["C37#Tci2}I", "hzJi.(5TaI"]); _add(["N5.12"], ["HCw84Ri0Qn", "vSU{4+N@6O"])
_add(["N5.13"], ["zV0s3N6SCw", "euZ9/hVKC6"]); _add(["N5.14"], ["zUf3Aj43vF", "eH2K[z(-zr", "XdjK8Ly0D1", "bWLB4qDM+8"]); _add(["N5.15"], ["ONkkDIcml/"])
_add(["N5.21"], ["j{d/]]cx|k"]); _add(["N5.22"], ["hzJi.(5TaI", "u2VRzffBvR", "ONkkDIcml/"]); _add(["N5.23"], ["sn2t/p3EOd", "u2VRzffBvR"])
_add(["N5.24"], ["6XmLOC0RZg", "9gP2UqkiDV", "1J/dN/rFFv", "806jX1bGw2"])
_add(["N7.2"], ["Uf7DQn7/az", "WwSvuXQxv8"]); _add(["N7.3", "N7.7", "N7.8", "N7.10"], ["Uf7DQn7/az"]); _add(["N7.4", "N7.5", "N7.6", "N7.9"], ["AqrNcAT2Vg", "QjYIqHXPq1"])
_add(["N7.11"], ["pBzj67TPVG"])
_add(["N8.1"], ["mb9Fr4bUYw", "pqN4fI4fnT", "S3wd1uyeOY", "90JqgLQL7R", "hVNz0Ou5n2"]); _add(["N8.2", "N8.3"], ["hVNz0Ou5n2", "GR/3xKtPYp"])
_add(["N8.4"], ["8IugdtAJw6", "RyEyvr3p9M"]); _add(["N8.6", "N8.7"], ["b1YBhxputC"]); _add(["N8.8", "N9.2.4", "N9.2.5"], ["MMNdyFt5+x"])
_add(["N8.25", "N8.29", "N8.11", "N8.18", "N8.21"], ["mb9Fr4bUYw"]); _add(["N8.25", "N8.29"], ["S3wd1uyeOY"]); _add(["N8.25"], ["pqN4fI4fnT"])
_add(["N8.22", "N8.24", "N8.19", "N8.23", "N8.12"], ["4IIh95JJRq"]); _add(["N8.26"], ["90JqgLQL7R"]); _add(["N8.30", "N8.31", "N8.38"], ["8AjrHZGE8B"])
_add(["N9.2.11"], ["BQZ+iprSWP"])
# tables
_add(["TN11"], ["NPo+TlvVqL", "eH2K[z(-zr", "euZ9/hVKC6", "zV0s3N6SCw", "zUf3Aj43vF", "HCw84Ri0Qn"])
_add(["TN12"], _THIGH + ["HCw84Ri0Qn", "NPo+TlvVqL", "u2VRzffBvR"])
_add(["TN13"], ["M.t)WR0hBG", "4FmmpcDOQI", "AjI46T8cZH", "bhCoHjjFiz", "BQZ+iprSWP", "apkm+IQGd4", "zV0s3N6SCw", "euZ9/hVKC6", "eH2K[z(-zr", "zUf3Aj43vF", "hOWYRncUzG"])
_add(["TN14"], ["PVRBe7zIaW", "qDfciZHTjl", "eY1zBFeZoY"]); _add(["TN15"], ["SzrTp/xF/+", "N6uPFkmTtZ"]); _add(["TN16"], ["4IIh95JJRq", "pqN4fI4fnT", "S3wd1uyeOY"])
_add(["TN21"], _GUSTILO); _add(["TN22"], ["3ZNnkkkqNs", "JZOt9cX3U0", "7T25gr5uEg"]); _add(["TN911"], ["MMNdyFt5+x", "LgBpG3zaNt", "8IugdtAJw6", "RyEyvr3p9M"])
figrun.apply(110, NEW, UPD, K, _A2, strict=False)

FIGSCOPE += ["neligan V4-1", "neligan V4-2", "neligan V4-4", "neligan V4-5", "neligan V4-7", "neligan V4-8", "neligan V4-9.1", "neligan V4-9.2", "neligan V4-9.3"]
TBLSCOPE += ["neligan V4-1", "neligan V4-2", "neligan V4-4", "neligan V4-5", "neligan V4-7", "neligan V4-8", "neligan V4-9.1", "neligan V4-9.2", "neligan V4-9.3"]
_N = "neligan5_4:"
_NOCARD = "; no ch 110 card tests it"
FIGSKIP.update({
 _N + "V4-1:1.21": "knee joint ligaments and menisci (lateral, medial and anterior views)" + _NOCARD,
 _N + "V4-1:1.34": "osteology of the foot (tarsal and metatarsal bones)" + _NOCARD,
 _N + "V4-2:2.1": "schematic of the cellular inflammatory response to injury; wound-healing physiology is carded under ch 2" + _NOCARD,
 _N + "V4-2:2.12": "case of a superficial circumflex iliac artery perforator free flap over exposed plate" + _NOCARD.replace("it", "the SCIP flap"),
 _N + "V4-2:2.13": "case of a superficial circumflex iliac artery perforator free flap to a forefoot friction injury" + _NOCARD.replace("it", "the SCIP flap"),
 _N + "V4-2:2.16": "pediatric case of a superficial circumflex iliac artery perforator free flap within 6 h" + _NOCARD.replace("it", "the SCIP flap"),
 _N + "V4-2:2.17": "pediatric case healed by secondary intention; result photographs, no finding or step",
 _N + "V4-2:2.18": "case of vasopressor-induced gangrene covered with an ALT flap; result photographs, no finding or step",
 _N + "V4-2:2.19": "Morel-Lavallee lesion treated by capsulectomy and quilting sutures" + _NOCARD + " (gap logged in NOTES)",
 _N + "V4-4:4.1": "pie chart of extremity sarcoma histologic subtype frequencies; epidemiology" + _NOCARD,
 _N + "V4-4:4.2": "radiologic features of benign and malignant bone tumors" + _NOCARD,
 _N + "V4-4:4.4": "case of thigh liposarcoma resection with free functional latissimus transfer" + _NOCARD,
 _N + "V4-4:4.6": "case of thigh sarcoma resection with femoral nerve resection; MRI and specimen photographs",
 _N + "V4-4:4.7": "case of calf sarcoma resection with vessel and nerve resection; resection photographs",
 _N + "V4-4:4.8": "case of a liposarcoma resected with a fibula segment; MRI, angiogram and specimen photographs",
 _N + "V4-4:4.9": "case of a congenital rhabdomyosarcoma of the foot dorsum; MRI and resection photographs",
 _N + "V4-4:4.10": "case of a foot dorsum mass excised with extensor tendons; MRI and result photographs",
 _N + "V4-5:5.1": "case of a degloved leg whose skin was defatted and regrafted after below-knee amputation; result photographs",
 _N + "V4-5:5.3": "case of a dermal allograft and skin graft 3 years later; result photograph",
 _N + "V4-5:5.4": "case of a perforator-based advancement flap over a failed knee arthroplasty; result photographs",
 _N + "V4-5:5.18": "groin flap pedicle (superficial circumflex iliac artery)" + _NOCARD.replace("it", "the groin flap"),
 _N + "V4-5:5.19": "superficial circumflex iliac perforator flap" + _NOCARD.replace("it", "the SCIP flap"),
 _N + "V4-5:5.20": "medial thigh flap pedicle" + _NOCARD.replace("it", "the medial thigh flap"),
 _N + "V4-5:5.25": "thoracodorsal artery perforator flap perforator locations" + _NOCARD.replace("it", "the TDAP flap"),
 _N + "V4-5:5.26": "classification of compound flaps" + _NOCARD.replace("it", "compound flap classes"),
 _N + "V4-5:5.27": "chimeric ALT and vastus lateralis flap on the descending LCFA" + _NOCARD.replace("it", "chimeric flaps"),
 _N + "V4-5:5.28": "supermicrosurgical perforator-to-perforator anastomosis case" + _NOCARD.replace("it", "supermicrosurgery"),
 _N + "V4-7:7.1": "case of pelvic ring reconstruction with a double-barrel fibula; pelvis, outside the lower extremity cards",
 _N + "V4-8:8.5": "case of forefoot necrotizing fasciitis debrided to a transmetatarsal amputation; result photographs",
 _N + "V4-8:8.9": "vertical mattress closure of foot wounds and suture removal times" + _NOCARD,
 _N + "V4-8:8.10": "case of Integra and skin graft on the foot dorsum; result photographs",
 _N + "V4-8:8.13": "lateral supramalleolar fascial flap on the anterior perforating branch of the peroneal artery" + _NOCARD.replace("it", "the supramalleolar flap") + " (gap logged in NOTES)",
 _N + "V4-8:8.14": "case of a plantar rotation flap with Achilles lengthening for a first MTP ulcer" + _NOCARD,
 _N + "V4-8:8.15": "case of a V-Y advancement flap over a cement spacer" + _NOCARD,
 _N + "V4-8:8.16": "case of a hallux fillet flap" + _NOCARD.replace("it", "fillet flaps"),
 _N + "V4-8:8.17": "case of a transmetatarsal amputation padded with dorsal tissue; result photographs",
 _N + "V4-8:8.20": "case of a lateral plantar flap closing a Lisfranc amputation" + _NOCARD,
 _N + "V4-8:8.27": "Syme amputation revision" + _NOCARD.replace("it", "Syme amputation"),
 _N + "V4-8:8.28": "case of Achilles gangrene treated with NPWT then skin graft; result photographs",
 _N + "V4-8:8.32": "intraoperative step of the authors' below-knee amputation (muscle shaving); no card tests the steps",
 _N + "V4-8:8.34": "intraoperative step of the authors' below-knee amputation (tibial bevel and drill holes); no card tests the steps",
 _N + "V4-8:8.35": "intraoperative step of the authors' below-knee amputation (peroneal tenodesis); no card tests the steps",
 _N + "V4-8:8.36": "intraoperative step of the authors' below-knee amputation (posterior flap myodesis); no card tests the steps",
 _N + "V4-8:8.37": "intraoperative step of the authors' below-knee amputation (Achilles tenodesis); no card tests the steps",
})
for _f in ["9.2.1", "9.2.2"]: FIGSKIP[_N + "V4-9.2:" + _f] = "gait cycle phases and rockers" + _NOCARD
for _f in ["9.2.3", "9.2.9", "9.2.13", "9.2.14", "9.2.15"]: FIGSKIP[_N + "V4-9.2:" + _f] = "clinical and radiographic case images of diabetic foot deformity reconstruction" + _NOCARD
for _f in ["9.2.6", "9.2.7", "9.2.8"]: FIGSKIP[_N + "V4-9.2:" + _f] = "Achilles lengthening, gastrocnemius recession and Silfverskiold test" + _NOCARD + " (gap logged in NOTES)"
FIGSKIP[_N + "V4-9.2:9.2.10"] = "anterior tibial tendon transfer to the lateral cuneiform" + _NOCARD
FIGSKIP[_N + "V4-9.2:9.2.12"] = "Charcot neuroarthropathy radiographs" + _NOCARD + " (gap logged in NOTES)"
for _f in ["9.2.16", "9.2.17", "9.2.18", "9.2.19", "9.2.20", "9.2.21", "9.2.22", "9.2.23", "9.2.24", "9.2.25", "9.2.26", "9.2.27", "9.2.28", "9.2.29"]:
    FIGSKIP[_N + "V4-9.2:" + _f] = "partial foot amputation levels (toe, ray, transmetatarsal, Lisfranc, Chopart, calcanectomy)" + _NOCARD + " (gap logged in NOTES)"
for _f in ["9.3.1", "9.3.2", "9.3.3", "9.3.4", "9.3.6", "9.3.7", "9.3.8"]:
    FIGSKIP[_N + "V4-9.3:" + _f] = "case photographs of an ALT free flap to a diabetic foot after amputation; result only"
TBLSKIP.update({
 _N + "V4-4:tbl4.1": "predisposing factors for soft-tissue sarcomas" + _NOCARD,
 _N + "V4-4:tbl4.2": "Musculoskeletal Tumor Society staging system" + _NOCARD + " (gap logged in NOTES)",
 _N + "V4-4:tbl4.3": "WHO classification of tumor types" + _NOCARD,
 _N + "V4-4:tbl4.4": "prognostic factors in soft-tissue sarcoma therapy" + _NOCARD})
NOTES += [
 "Pass 2 (Neligan V4): 110 figures placed (8.33 already in pass 1), 75 omitted; 9 tables placed, 4 omitted (V4-4 sarcoma tables). Neligan V4-9.1 has no numbered figures.",
 "Neligan V4 Figure 1.38: the PDF prints 'Muscles of the foot and ankle' under a drawing of the foot compartments and fasciotomy incisions; the text cites Fig. 1.38 for the compartments. Captioned from the drawing's labels.",
 "Neligan V4 Table 1.2 prints 'Long head: extends knee' for biceps femoris and 'Vastus intermedialis'; Table 1.5 prints 'flexor digit minimi brevis'. Typed as printed.",
 "BKA length: Neligan V4 Fig. 8.30 gives a tibial cut 12 to 18 cm below the tubercle (8 cm in the ischemic limb); Michigan gives an ideal BKA 10 cm below the tibial tuberosity. No card tests either; recorded only.",
 "Card gaps for a future update run (figures omitted because no card tests them): Morel-Lavallee lesion, Charcot neuroarthropathy, partial foot amputation levels, Achilles lengthening and gastrocnemius recession for diabetic foot offloading, lateral supramalleolar flap, Enneking/MSTS sarcoma staging.",
]
