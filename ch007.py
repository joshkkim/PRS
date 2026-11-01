import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Grabb ch7", "ISE Microsurgery deck flap-anatomy items (2010-2024)", "Hoppe in-service review: Flaps", "Janis ch4 and ch5 figures already in the collection"]
G = " [Grabb Ch. 7]"; I = " [ASPS in-service rationale]"; H = " [Hoppe in-service review]"
XT = dict(j=upd.tag("janis", 4))
J5 = upd.tag("janis", 5)
BR = "!!PSU::Board.Recall::Flaps"; NF = "!!PSU::Needs.Figure::Flaps"
F47 = 'Figure 4.7. Patterns of vascular anatomy of muscle.<br><img src="Janis_ch04_fig4.7.png" style="width: 500px;">'
F510 = 'Figure 5.10. Propeller flap concept.<br><img src="Janis_ch05_fig5.10.png" style="width: 450px;">'
F511 = 'Figure 5.11. Keystone flap.<br><img src="Janis_ch05_fig5.11.png" style="width: 450px;">'
T71 = ('<b>Table 7.1. Mathes and Nahai muscle flap classification.</b><br><table border="1" cellpadding="3" style="border-collapse:collapse;"><tr><th>Type</th><th>Vascular pedicle</th><th>Examples</th><th>Considerations</th></tr>'
       '<tr><td>I</td><td>One dominant</td><td>Gastrocnemius, rectus femoris, tensor fascia lata</td><td>No pedicle division needed for transposition</td></tr>'
       '<tr><td>II</td><td>One dominant with minor supplemental</td><td>Gracilis, soleus, trapezius, vastus lateralis, biceps femoris, semitendinosus, sternocleidomastoid, temporalis, platysma, abductor digiti minimi, abductor hallucis, peroneus longus and brevis</td><td>Most common; variable survival of skin over distal muscle</td></tr>'
       '<tr><td>III</td><td>Two dominant</td><td>Gluteus maximus, rectus abdominis, serratus anterior, semimembranosus</td><td>Two arcs of rotation; one portion can be transferred on its pedicle to preserve function</td></tr>'
       '<tr><td>IV</td><td>Segmental</td><td>Sartorius, tibialis anterior, extensor digitorum longus, extensor hallucis longus, flexor digitorum longus, flexor hallucis longus</td><td>Multiple pedicles must be preserved, so arc of rotation is limited</td></tr>'
       '<tr><td>V</td><td>One dominant and secondary segmental</td><td>Pectoralis major, latissimus dorsi</td><td>Two arcs of rotation including a safe reverse arc on the secondary supply</td></tr></table>' + G)
T72 = ('<b>Table 7.2. Cormack and Lamberty fasciocutaneous flap classification.</b><br><table border="1" cellpadding="3" style="border-collapse:collapse;"><tr><th>Type</th><th>Vascular anatomy</th><th>Examples</th></tr>'
       '<tr><td>A</td><td>Multiple, codominant fasciocutaneous perforators</td><td>Sartorius, upper arm</td></tr><tr><td>B</td><td>Single, dominant fasciocutaneous perforator</td><td>Supraclavicular, medial arm, antecubital forearm, parascapular</td></tr>'
       '<tr><td>C</td><td>Single or multiple septocutaneous perforators, ladder type including the supplying artery</td><td>Radial forearm</td></tr><tr><td>D</td><td>Type C extended to include bone and muscle</td><td>Osteomyocutaneous radial forearm</td></tr></table>' + G)

NEW = [
# ---- classification
dict(t="The most common Mathes and Nahai vascular pattern is type {{c1::II}}.", g=T71, j=F47),
dict(t="A type V muscle can be transposed on a {{c1::reverse}} arc of rotation based on its secondary segmental pedicles.", g=T71, j=F47),
dict(t="The radial forearm flap is a Cormack and Lamberty type {{c1::C}} fasciocutaneous flap.", g=T72),
dict(t="A perforator-based propeller flap can be rotated up to {{c1::180°}} around a skeletonized perforator.",
     g="In 2006, Hallock demonstrated the perforator-based propeller flap, in which the island skin flap can be rotated up to 180° around a skeletonized perforator."+G, j=F510, xt=dict(j=J5)),
dict(t="If a propeller flap becomes congested intraoperatively, the vessels are dissected back to the source to release {{c1::fascial attachments}}.",
     a="If propeller flap becomes congested intraop, dissect vessels back to source to release fascial attachments."+H, j=F510, xt=dict(j=J5), tags=[BR]),
dict(t="The keystone flap is made of two opposing {{c1::V-Y}} advancement flaps oriented parallel to the long axis of the defect.",
     g="Described by Behan in 2003, the keystone flap is a curvilinear trapezoidal flap comprised of two opposing V-Y advancement flaps oriented parallel to the longitudinal axis of the defect."+G, j=F511, xt=dict(j=J5)),
dict(t="The keystone flap is designed with a width {{c1::equal}} to the width of the defect.",
     g="It is essentially a type A multiperforator fasciocutaneous flap that is designed by creating a right angle at the limits of the defect and marking a width that is equivalent to the width of the defect."+G, j=F511, xt=dict(j=J5)),
dict(t="Supermicrosurgery is the anastomosis of vessels of {{c1::0.3 to 0.8 mm}} and single nerve fascicles.",
     g="Supermicrosurgery is defined as the dissection and anastomosis of small vessels ranging from 0.3 to 0.8 mm and single nerve fascicles."+G),
dict(t="In paraplegic patients, flaps that compromise {{c1::upper extremity and trunk}} strength are avoided.", x="needed for mobilization",
     g="It is generally accepted that flaps that compromise upper extremity and trunk strength should be avoided in paraplegic patients, as they require these muscles for mobilization."+G),
# ---- trunk flaps
dict(t="The pectoralis major flap remains the first choice for {{c1::sternal}} wound defects.",
     g="The advent of microvascular free flaps has led to its use as a last resort or salvage technique in the head and neck, but it often remains as the first choice for sternal wound defects."+G),
dict(t="The pedicled vertical rectus abdominis myocutaneous flap is most commonly used for {{c1::perineal}} reconstruction.",
     x="bulk fills pelvic dead space after exenteration",
     g="It is most commonly applied as a pedicled VRAM flap for perineal reconstruction but can also be a good option as a free flap for head and neck reconstruction."+G),
dict(t="The SIEA flap is less reliable than the DIEP flap because of a higher risk of {{c1::arterial thrombosis}}.",
     x="variable pedicle diameter, length, and arterial adequacy",
     g="The SIEA perforator flap is an alternate for breast reconstruction, but is less reliable because of anatomic variability in pedicle diameter, pedicle length, and arterial adequacy with a consequent higher risk of arterial thrombosis."+G),
dict(t="Among abdominal flaps, the {{c1::SIEA}} flap has the lowest risk of bulge and hernia because the rectus muscle and fascia are not incised.",
     g="This risk is the highest with muscle or myocutaneous flaps and lowest with SIEA flap, which does not require any incision of the rectus abdominis muscle or fascia."+G),
dict(t="The superficial inferior epigastric vein lies superficially {{c1::0 to 8 cm}} from the midline, with the artery slightly deeper and more lateral.",
     g="In the case of the SIEA flap, the vein is often found 0 to 8 cm from the midline and relatively superficial, so it is important to avoid injury during the initial incision; the artery is often slightly deeper and more lateral."+G),
dict(t="Thoracodorsal artery perforators from the descending branch lie {{c1::8 to 10 cm}} below the posterior axillary fold and {{c2::2 to 4 cm}} behind the lateral latissimus edge.",
     g="Perforators from the descending branch are typically identified 8 to 10 cm inferior to the posterior axillary fold and 2 to 4 cm posterior to the free lateral edge of the latissimus dorsi muscle."+G, tags=[NF]),
dict(t="Shoulder weakness and impaired motion after latissimus dorsi harvest typically improve by {{c1::12 months}}.",
     g="Patients may experience impaired shoulder motion, strength, and function, but studies demonstrate that these symptoms typically improve by 12 months postoperatively."+G),
dict(t="The circumflex scapular artery passes through the {{c1::triangular space}}, bounded by teres major, teres minor, and the long head of triceps.",
     a="Circumflex scapular a. supplies scapular, passes through triangular space (teres major/minor, long head of triceps)."+H, tags=[BR, NF]),
dict(t="The trapezius is supplied by the {{c1::transverse cervical}} artery, with the inferior portion supplied by the dorsal scapular artery.",
     a="Transverse cervical a. supplies trapezius (inferior portion dorsal scapular)."+H, tags=[BR]),
# ---- upper extremity flaps
dict(t="The radial artery pedicle of the radial forearm flap lies between the {{c1::brachioradialis}} and {{c1::flexor carpi radialis}}.",
     g="The distal border is typically incised first, and the radial vessels are identified between the muscle bellies of the brachioradialis and flexor carpi radialis muscles."+G,
     a="Radial a. located between tendons of brachioradialis and FCR."+H, tags=[BR, NF]),
dict(t="The radial forearm free flap is the most common choice for {{c1::phalloplasty}}.", x="neurotized with the lateral antebrachial cutaneous nerve",
     g="It can also be made into a tube, making it the most common choice for phalloplasty. The radial forearm free flap should be neurotized using the lateral antebrachial cutaneous nerve."+G),
dict(t="During radial forearm flap harvest, the {{c1::fascial covering}} over the tendons is preserved so the donor site skin graft takes.",
     g="It is important to preserve the fascial covering over the tendons to maximize subsequent skin graft take for donor site coverage."+G),
dict(t="Radial forearm flap donor morbidity includes cold intolerance, decreased range of motion, and decreased {{c1::grip strength}}.", x="harvest from the nondominant arm after an Allen test",
     g="The overall donor site morbidity is low, but not negligible as patients may experience cold intolerance, decreased range of motion, and decreased grip strength. It is preferable to harvest the flap from the patient's nondominant arm."+G),
dict(t="Bone for an osteocutaneous radial forearm flap is taken from the radial aspect between the insertions of {{c1::brachioradialis}} and {{c1::pronator teres}}.",
     a="Radial forearm bone should be harvested from radial aspect between insertions of brachioradialis and pronator teres, perforators from brachioradialis and FCR supply bone."+H, tags=[BR]),
dict(t="The posterior interosseous artery pedicle lies between the {{c1::extensor digiti minimi}} and {{c1::extensor carpi ulnaris}}.",
     a="The location of the posterior interosseous artery pedicle is between the extensor digiti minimi and the extensor carpi ulnaris."+I+"<br>Posterior interosseus artery located between ECU and EDM."+H, tags=[BR, NF]),
dict(t="The reverse posterior interosseous artery flap pivots {{c1::2 cm}} proximal to the ulnar styloid, at its communication with the anterior interosseous artery.",
     x="axis: lateral epicondyle to the radial aspect of the ulnar styloid<br>no major hand artery sacrificed",
     a="Retrograde perfusion through the flap relies on an intact communication of the PIA with the dorsal branch of the anterior interosseous artery. This anastomosis is located 2 cm proximal to the radial aspect of the ulnar styloid; therefore, it corresponds to the pivot point of the flap."+I, tags=[BR]),
dict(t="The anterior interosseous artery lies between the {{c1::flexor digitorum profundus}} and {{c1::flexor pollicis longus}}.",
     a="Anterior interosseus artery located between FDP and FPL."+H, tags=[BR]),
dict(t="Compared with the radial forearm flap, the ulnar artery perforator flap donor site is more often closed {{c1::primarily}}.", x="less hair-bearing skin, useful intraorally<br>radial forearm flap: longer pedicle",
     a="On the basis of the more proximal location of the flap, the donor site is able to be closed primarily more commonly than a radial forearm flap. Another benefit of the ulnar artery perforator flap is that the ulnar side of the arm is less hair-bearing."+I, tags=[BR]),
dict(t="The pivot point of the radial forearm adipofascial perforator flap is {{c1::4 cm}} proximal to the radial styloid.", x="spares the radial artery",
     a="The most distal perforator arises approximately 1.5 cm proximal to the radial styloid. Therefore, the pivot point for this flap is safely 4 cm proximal to the radial styloid."+I, tags=[BR]),
dict(t="The lateral arm flap is based on the {{c1::posterior radial collateral}} artery, and the reverse flap on the radial recurrent artery.",
     a="Lateral arm flap: posterior radial collateral a. (radial recurrent for reverse)."+H, tags=[BR]),
# ---- thigh and leg flaps
dict(t="The gracilis pedicle is found between the {{c1::adductor longus}} and {{c1::adductor magnus}}, about 10 cm distal to the pubic symphysis.",
     x="[GRABB: 10 cm, between adductor longus and magnus; HOPPE: medial circumflex femoral between adductor longus and brevis; IN-SERVICE: 7 cm]",
     g="The pedicle can be identified approximately 10 cm distal to the pubic symphysis between the adductor longus and adductor magnus muscles."+G,
     a="During harvesting of the flap, the nerve and vascular pedicle can be reliably identified between the adductor longus and adductor magnus muscles, approximately 7 cm distal to the pubic symphysis."+I+"<br>Medial circumflex femoral located between adductor longus and brevis."+H, tags=[BR, NF]),
dict(t="Profunda artery perforators are found within {{c1::8 cm}} of the gluteal crease and course through the {{c2::adductor magnus}}.",
     g="Perforators are identified within 8 cm of the gluteal crease, between adductor magnus and semitendinosus. These perforators typically have a short intramuscular course through the adductor magnus that requires dissection for harvest of the vessels at the origin."+G,
     a="Proximal thigh profunda artery perforators most commonly course through the adductor magnus muscle not the adductor longus muscle."+I, tags=[BR, NF]),
dict(t="An anterolateral thigh flap skin paddle up to {{c1::8 by 25 cm}} allows primary closure of the donor site.",
     g="The skin paddle can be as large as 8 by 25 cm with primary closure or even larger with skin graft closure."+G),
dict(t="Anterolateral thigh perforators lie within {{c1::5 cm}} of the midpoint of the line from the ASIS to the superolateral patella.",
     g="Perforators can typically be found near and within 5 cm proximally and distally of the midpoint of this line."+G),
dict(t="After anterolateral thigh flap harvest, many patients have numbness in the distribution of the {{c1::lateral femoral cutaneous}} nerve.",
     g="A significant proportion of patients may experience numbness in the distribution of lateral femoral cutaneous nerve."+G),
dict(t="Rectus femoris harvest leaves about {{c1::15 degrees}} of knee extensor lag.", a="Rectus femoris results in about 15 degrees of extensor lag despite repair of remaining ligaments."+H, tags=[BR]),
dict(t="Fibula flap harvest preserves {{c1::4 to 6 cm}} of fibula proximally and {{c2::6 cm}} distally for knee and ankle stability.",
     a="Preservation of 4 to 6 cm of length proximally and 6 cm distally is important for the maintenance of stability of the knee and ankle."+I, tags=[BR]),
dict(t="During proximal fibula dissection, the nerve at highest risk is the {{c1::common peroneal}} nerve at the fibular neck.",
     a="The peroneal nerve should be identified prior to proximal dissection as it wraps around the fibular neck. At this level, the nerve can be palpated and marked out to avoid injury during proximal dissection."+I, tags=[BR]),
dict(t="In the anterior approach to the fibula flap, the muscle met just before the interosseous septum is the {{c1::extensor hallucis longus}}.",
     a="Just prior to incising the interosseous septum, the surgeon would be in the anterior compartment of the leg. The muscle lying just anterior to that septum would be the extensor hallucis longus."+I, tags=[BR]),
dict(t="The {{c1::lateral calcaneal}} flap is useful for coverage of lateral ankle defects.", a="Lateral calcaneal flap useful for coverage of lateral ankle defects."+H, tags=[BR]),
# ---- head and neck flaps (Hoppe)
dict(t="The submental flap is based on a branch of the {{c1::facial}} artery that runs with the anterior belly of the digastric.",
     a="Submental flap a branch of facial a. and runs with anterior belly of digastric."+H, tags=[BR]),
dict(t="The FAMM flap includes the {{c1::buccinator}} muscle.", x="facial artery musculomucosal flap", a="Buccinators included in FAMM flaps."+H, tags=[BR]),
dict(t="Free flap reconstruction after electrical burns is delayed about {{c1::6 weeks}} because of a hypercoagulable state.",
     a="Free flap reconstruction should be delayed in electrical burns until about 6 weeks due to hypercoagulable."+H, tags=[BR]),
]
_pec = "The pectoralis major originates along the anterior surface of the medial clavicle, the anterior surface of the sternum, the costal cartilages of ribs 1 to 6, and the anterior layer of the rectus sheath; it inserts at the crest of the greater tubercle of the humerus."+G
_pecb = "It is a Mathes and Nahai type V muscle. Its major blood supply arises from the thoracoacromial artery, with secondary supply from the lateral thoracic artery, branches of the internal mammary artery, and perforating branches of the anterior intercostal arteries."+G
_grac = "The gracilis is a Mathes and Nahai type II muscle with a dominant blood supply from the descending branch of the medial circumflex femoral artery via the profunda femoris artery. It runs in the medial thigh, originating from the pubic symphysis, inferior pubic ramus, and ischium and inserting into the medial condyle of the knee."+G
_alt = "The anterolateral thigh (ALT) flap is most commonly known as a perforator flap supplied by the descending branch of the lateral circumflex femoral artery via the profunda femoris artery."+G
_altl = "The most important landmarks for ALT harvest are the supralateral corner of the patella and the most prominent point of the anterior superior iliac spine. The line between these two points permits approximation of the septum between the rectus femoris and the vastus lateralis, in which the descending branch of the lateral circumflex femoral pedicle is found."+G
_lat = "Mathes and Nahai classified it as a type V muscle, with a dominant blood supply from the thoracodorsal artery and secondary segmental circulation from the posterior intercostal perforators."+G
UPD = {}
for g_ in ["0PfoojgR8k", "NPo+TlvVqL", "C<)0zM/M0@", "nz&>^$9:}C", "DFr34d.00S", "f~^B+>}~{L", "p1K(4,8e;", "b}^s2l<^i9", "so!f-4[YwX"]: UPD[g_] = dict(add=dict(g=T71, j=F47))
for g_ in ["ltC[j~es~l", "L&dpg)yI/Z", "cO/BO*n]r4", "I2`|9y<@zE", "wFz7;9fMp("]: UPD[g_] = dict(add=dict(g=T72))
UPD.update({
 "O:H!0C,$qF": dict(add=dict(g=_pec)), "rb(1Dv:O[e": dict(add=dict(g=_pec)), "d6?n<yX*9t": dict(add=dict(g=_pecb)), "pRjbS$V>K3": dict(add=dict(g=_pecb)), "FHyw8h`)Wo": dict(add=dict(g=_pecb)),
 "d/`?J-/aN0": dict(add=dict(g="The overlying skin is supplied by branches of the internal mammary and anterior intercostal arteries primarily."+G)),
 "Q}Vzb,Ua[[": dict(add=dict(g="Alternatively, the pectoralis muscle can be utilized as turnover flap based on multiple medial intercostal perforators."+G)),
 "NL`jg{knT6": dict(add=dict(g="Sternal reconstruction is often achieved with unilateral or bilateral muscle advancement based on the thoracoacromial artery."+G)),
 "m<)K6fxH^a": dict(add=dict(g="If just the muscle is being harvested, the incision is usually made in the inframammary fold in women or along the inferior border of the muscle in men."+G)),
 "Ps>AW{1a!n": dict(add=dict(g="If a myocutaneous flap is required, the skin paddle is most often centered over the inferior portion of the muscle."+G)),
 "It:aQw,9O&": dict(add=dict(g="A counterincision is often made just below and parallel to the clavicle to facilitate the skin tunnel to the defect superiorly."+G)),
 "ALDhqa^DI9": dict(add=dict(g="The scar from flap harvest may be easily covered by clothing, but harvest may result in breast asymmetry in female patients."+G)),
 "z.z4ZF?C,F": dict(add=dict(g="It is also possible that pectoralis major harvest may result in compromised pulmonary function, although it is likely to only be evident in those with severe pulmonary disease."+G)),
 "QfI,;[5f:K": dict(add=dict(g="The course of the thoracoacromial artery is approximated by a line from the acromion to the xiphoid process."+G)),
 "gw7yBVs*K?": dict(add=dict(g=_alt)), "uVzPz~}!@v": dict(add=dict(g=_alt)),
 "IUc+UXj&wo": dict(add=dict(g="If desired, the lateral femoral cutaneous nerve can be included for sensory reinnervation."+G)),
 "cpjf9[c5SK": dict(add=dict(g=_altl)), "Jpj.I8HAzM": dict(add=dict(g=_altl)),
 "Pk6Rrh{QV;": dict(add=dict(g="It can be limited by its thickness in more obese patients; a fascia-only flap or flap thinning may be utilized in these cases."+G)),
 "(/Af1U1:M": dict(add=dict(g=_lat)), "A&2(TmFo`L": dict(add=dict(g=_lat)),
 "us=@?4235^": dict(add=dict(g="The latissimus dorsi muscle is the largest muscle in the body, so it is particularly useful for reconstruction of broad wounds."+G)),
 "CW.wYC?%ID": dict(add=dict(g=_grac)), "EMS~@zi%pb": dict(add=dict(g=_grac)), "pf-+sx>zcD": dict(add=dict(g=_grac)), "nX)x3yz-4b": dict(add=dict(g=_grac)),
 "Qz6zbqSQOy": dict(add=dict(g="The gracilis muscle is generally 2 to 3 cm posterior to the adductor longus, which should be palpable in the frog leg position."+G)),
 "MtvNS@M]tC": dict(add=dict(g="The obturator nerve innervates the gracilis muscle and can be used when a functional free flap is required."+G, a="Gracilis innervated by branch of obturator n."+H)),
 "g||Bs(i3ct": dict(add=dict(g="In 2006, Hallock demonstrated the perforator-based propeller flap, in which the island skin flap can be rotated up to 180° around a skeletonized perforator."+G)),
 "h-^G-E|biS": dict(add=dict(g="Perforator flaps were first described in 1989 by Koshima and Soeda, who demonstrated that the vascularity of a flap could be maintained without the inclusion of muscle or the underlying fascia."+G)),
 "PviA./kZEf": dict(add=dict(g="Fasciocutaneous flaps refer to flaps comprised of skin, subcutaneous tissue, and deep fascia, including the prefascial and subfascial vascular plexuses."+G)),
 "dY#JEyKO8(": dict(add=dict(g="Wei and Mardini used Doppler ultrasonography to map out cutaneous vessels and develop freestyle flaps with skin islands designed over an identified perforator or cutaneous vessels."+G)),
 "kTD1rRtU/Y": dict(add=dict(x="[GRABB: Table 7.1 lists rectus abdominis as type III; the chapter text calls it type II]", g=T71)),
 "b8caKhzYgu": dict(add=dict(x="[GRABB: Table 7.1 lists rectus femoris as type I]", g=T71)),
})
NOTES = ["Grabb ch7 has no figures. The Mathes-Nahai and Cormack-Lamberty tables were rendered and attached to the 12 classification cards, with the Janis vascular-pattern figure already in the collection.",
         "Grabb is internally inconsistent on rectus abdominis (Table 7.1 type III, text type II) and lists rectus femoris as type I; both are recorded on the existing cards, not changed.",
         "Gracilis pedicle interval: Grabb and the in-service rationale say adductor longus and magnus; the Hoppe review says longus and brevis. Recorded on the new card.",
         "Seven anatomy cards are tagged Needs.Figure::Flaps: no figure for them exists in Grabb ch7."]
