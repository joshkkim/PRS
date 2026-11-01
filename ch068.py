import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Grabb ch68", "Grabb ch67 pedicle data", "ISE Breast reconstruction deck (2010-2024), flap items", "Hoppe in-service review: Breast Reconstruction"]
G = " [Grabb Ch. 68]"; G7 = " [Grabb Ch. 67]"; I = " [ASPS in-service rationale]"; H = " [Hoppe in-service review]"
XT = {}
BR = "!!PSU::Board.Recall::Breast.Reconstruction"
def fig(n, cap, w=420): return f'Figure {n}. {cap}<br><img src="GrabbSmith9_ch68_fig{n}.png" style="width: {w}px;">'
F2 = fig("68.2", "A pedicled TRAM flap. Harvest requires a significant portion of the fascia, which may require mesh to close the donor site.", 460)
F6 = fig("68.6", "Profunda artery perforator vascular anatomy with a transversely oriented skin paddle for a posterior and medial thigh flap.", 380)
F7 = fig("68.7", "Transverse upper gracilis flap, a myocutaneous flap of gracilis muscle with skin and soft tissue of the medial upper thigh, based on the medial circumflex femoral vessels.", 360)

NEW = [
# ---------------- pedicled flaps
dict(t="A pedicled TRAM flap is based on the {{c1::superior epigastric}} vessels.",
     g="The abdominal tissue is perfused based on the deep inferior epigastric vessels; however, a pedicle TRAM flap is based on the superior epigastric vessels."+G+"<br>"+F2,
     a="Pedicled transverse rectus abdominis muscle (TRAM) flaps are based on the superior epigastric system, which is often less robust than the deep inferior epigastric system."+I, tags=[BR]),
dict(t="A pedicled TRAM flap is surgically delayed by ligating the {{c1::deep inferior epigastric}} vessels.",
     a="Therefore, surgical delay by ligation of the deep inferior epigastric system may facilitate overall viability of the transferred tissue."+I, tags=[BR]),
dict(t="Compared with free abdominal flaps, the pedicled TRAM flap has a higher rate of {{c1::fat necrosis}} and partial flap loss.", x="but shorter operative time and less total flap loss",
     a="The pedicled TRAM flap is characterized by a shorter operative time and a decreased risk of complete flap loss when compared to the free flaps. However, the pedicled TRAM flap shows a higher incidence of fat necrosis with partial flap loss, as well as an increased length of stay."+I),
dict(t="When the entire rectus abdominis and overlying fascia are harvested, the donor site closure is reinforced with {{c1::mesh}}.",
     g="However, sacrifice of the entire rectus abdominis muscle and overlying fascia is fraught with increased risks, and supplementation with mesh is recommended."+G+"<br>"+F2),
dict(t="Most latissimus dorsi breast reconstructions need a {{c1::prosthesis}} to match the contralateral breast.",
     g="For most patients, reconstruction using the latissimus dorsi requires supplementation with a prosthesis to restore symmetry with the contralateral breast."+G),
dict(t="The most common donor site complication of the latissimus dorsi flap is {{c1::seroma}}.", a="Most common complication following latissimus is seroma."+H, tags=[BR]),
# ---------------- recipient vessels
dict(t="The internal mammary vessels are usually exposed by removing the cartilage of the {{c1::third}} rib.",
     g="The decision to remove or spare the rib is at the discretion of the operating surgeon, and in general, the third rib is removed, allowing access to the internal mammary vessels in the third interspace."+G),
dict(t="The internal mammary vein is smaller on the {{c1::left}} side.", x="a vein under 2 mm in a radiated chest is at higher risk of thrombosis",
     g="Numerous studies have confirmed the internal mammary vein on the left side is smaller than that on the right side and should be considered particularly in the setting of radiation."+G, tags=[BR]),
dict(t="When the internal mammary vein is unusable, alternative recipient veins are the {{c1::cephalic}} and {{c1::external jugular}} veins.",
     g="In the setting the IMV is not usable, an alternate venous outflow is necessary. The cephalic vein and the external jugular vein are two reliable alternative options that can be utilized."+G, tags=[BR]),
dict(t="Using the thoracodorsal vessels as recipients sacrifices the {{c1::latissimus dorsi}} flap as a salvage option.",
     g="Another important consideration is sacrificing the thoracodorsal vessels as the recipient vessels also eliminate the potential use of the latissimus dorsi flap for breast reconstruction in the setting of a flap failure."+G),
# ---------------- abdominal free flaps
dict(t="The gold standard free flap for autologous breast reconstruction is the {{c1::DIEP}} flap.", x="donor morbidity is similar to the muscle-sparing TRAM",
     g="While most studies have not demonstrated significant differences in terms of donor site morbidity between MS-TRAM and DIEP, the DIEP has emerged as the gold standard for autologous free flap breast reconstruction."+G),
dict(t="The abdominal flap with the least donor site morbidity is the {{c1::SIEA}} flap, because the fascia is not violated.",
     a="Of all the abdominally based flaps listed for breast reconstruction, only the superficial inferior epigastric artery (SIEA) flap does not violate the abdominal fascia."+I,
     g="Consequently, the decision to harvest the SIEA, which is a simpler harvest and does not violate the abdominal musculature or fascia at all, must be balanced with the smaller-caliber vessels and increased risks of thrombosis, need for reoperation, and poor salvage rates."+G, tags=[BR]),
dict(t="Compared with the DIEP flap, the SIEA flap has a higher rate of {{c1::arterial thrombosis}} and total flap loss.", x="failure rates 7% to 14%",
     a="Several comparative studies have reported a higher incidence of anastomotic thrombosis and failure with the superficial inferior epigastric artery (SIEA) flap than with flaps based on the deep inferior epigastric artery (DIEA). These failure rates range from 7.35 to 14%. Most of these failures were arterial in nature."+I, tags=[BR]),
dict(t="The superficial inferior epigastric artery is adequate for flap transfer when its diameter is at least {{c1::1.5 mm}} or it has a visible pulse.", x="vessels are present in under one-third of patients",
     g="The superficial inferior epigastric artery (SIEA) is often smaller, but in certain patients, caliber can be considered adequate for transfer (often 1.5 mm diameter or visible pulsatility at the level of the incision is recommended)."+G7,
     a="These vessels are only present in less than one third of patients, and only one half of those patients will have vessels of sufficient diameter to support a free tissue transfer."+I),
dict(t="A bipedicled abdominal flap for a unilateral breast is anastomosed to the internal mammary vessels in {{c1::antegrade and retrograde}} fashion.",
     g="The recipient vessels for a bipedicle flap are still best suited using the internal mammary vessels in an antegrade and retrograde fashion."+G),
dict(t="Free flap success in autologous breast reconstruction exceeds {{c1::95%}} at high-volume centers.", x="clinical examination remains the gold standard for monitoring",
     g="Despite the increased technological advancements, clinical examination still remains the gold standard and prompt returns to the operating room are critical to optimize flap salvage. Success rates for most autologous breast reconstructive surgeons are in excess of 95% at high-volume practices."+G),
# ---------------- thigh flaps
dict(t="The most popular second-line donor site for autologous breast reconstruction is the {{c1::medial thigh}}.",
     g="While a number of different donor sites have been described, the most popular secondary option in the current era of autologous breast reconstruction is the medial thigh."+G+"<br>"+F6),
dict(t="The PAP flap is based on perforators of the {{c1::profunda femoris}} artery.", x="pedicle averages 11.6 cm",
     g="The profunda artery perforator (PAP) flap is based on perforators arising from the profunda femoris artery."+G+"<br>"+F6,
     m="", tags=[BR]),
dict(t="The skin island of the PAP flap lies on the posterior thigh just {{c1::inferior to the gluteal fold}}.",
     a="According to the literature, the skin island of the profunda artery perforator (PAP) flap is inferior to the gluteal fold. An ellipse of the anteromedial thigh with the superior border within the gluteal fold describes the transverse upper gracilis (TUG) flap."+I+"<br>"+F6, tags=[BR]),
dict(t="The transverse upper gracilis flap is based on the {{c1::medial circumflex femoral}} vessels.", x="from the profunda femoris",
     g="A myocutaneous flap consisting of gracilis muscle and skin and soft tissue of the medial upper thigh can be harvested based on the medial circumflex femoral vessels."+G+"<br>"+F7,
     a="The TUG flap is based on the gracilis vessels and perforators from the descending branch of the medial femoral circumflex artery, which forms the dominant pedicle. This arises from the profunda femoris artery."+I, tags=[BR]),
dict(t="The main limitations of the transverse upper gracilis flap are its small {{c1::volume}} and its short, small-caliber pedicle.", x="pedicle under 8 cm, artery 2 mm at best",
     g="Considerations for the gracilis flap are pedicle length and vessel caliber, which tend to be more limited. The pedicle length is often less than 8 cm, and the artery is typically at best 2 mm in diameter."+G+"<br>"+F7,
     a="The amount of tissue that can be transferred, however, is limited. The largest flap harvested in one large series weighed 420 g and measured 30 × 10 cm."+I),
dict(t="Each thigh provides roughly {{c1::100 to 400}} g of tissue for breast reconstruction.",
     g="The thigh flaps are generally crescent shaped and smaller volume than abdominally based flaps. It is possible to obtain between 100 and 400 g approximately per thigh."+G7),
# ---------------- gluteal and lumbar
dict(t="Disadvantages of gluteal artery perforator flaps are firmer fat, a shorter pedicle, and the need for intraoperative {{c1::position changes}}.",
     g="The consistency of the fat is generally firmer than that of the abdominal tissue, and it does not have as much pliability as the abdomen or the medial thigh. Another consideration when using the gluteal donor site is the need for multiple position changes during the operation."+G,
     a="Disadvantage of SGAP/IGAP include difficulty molding gluteal fat."+H),
dict(t="The SGAP flap skin island runs from the {{c1::posterior superior iliac spine}} toward the greater trochanter.",
     a="An ellipse of the middle buttock, from the posterior superior iliac spine to the apex of the greater trochanter, describes the superior gluteal artery perforator (SGAP) flap."+I),
dict(t="The lumbar artery perforator flap is based on perforators of the {{c1::third or fourth}} lumbar arteries.",
     g="Imaging is strongly recommended, but the anatomy of the LAP flap is very consistent with reliably smaller-caliber perforators arising from the third or fourth lumbar arteries."+G),
dict(t="The short pedicle of the lumbar artery perforator flap is lengthened with a vascular graft from the {{c1::deep inferior epigastric}} vessels.", x="pedicle about 4 cm",
     g="As such, the use of vascular grafts is recommended. Since the LAP is generally used when the abdominal donor site is not available, the deep inferior epigastric vessels have become the primary choice as a vascular graft to increase the pedicle length and account for the size mismatch to the recipient vessels."+G,
     a="Lumbar artery perforator (LAP) flaps have short pedicles, with a pedicle length of about 4 cm before difficult dissection in the transverse process region with the risk of nerve root damage."+G7),
dict(t="Compared with DIEP flaps, lumbar artery perforator flaps have a higher total flap loss rate of {{c1::6.6% to 9%}}.", x="DIEP under 2%, most common donor complication is seroma",
     a="LAPs do carry a higher total flap loss rate with reports of 6.6 to 9% compared with less than 2% for DIEPs."+I,
     g="There are significantly higher risks of total flap loss and complications with the donor site, the most common being a seroma."+G),
# ---------------- sensation
dict(t="Recipient nerves for neurotizing a breast free flap are the {{c1::anterior intercostal}} nerve or the fourth lateral intercostal nerve.",
     g="A variety of different recipient nerves have been described using the anterior intercostal nerve that is readily accessible with the internal mammary vessel dissection or the fourth lateral intercostal nerve."+G),
]
for c in NEW:
    if "m" in c and not c["m"]: del c["m"]

HZ = "In the Hartrampf description, the second best perfused area was on the contralateral side across the midline, which is in contrast to the Hughes zones of perfusion where the next best perfused area is lateral to the pedicle on the ipsilateral side of the muscle." + G
UPD = {
 "s/IWfQefo[": dict(add=dict(g=HZ)),
 "KJU$G+*~4j": dict(add=dict(g=HZ, a="In medial perforator-based flaps, the zones are perfused in the order I – II – III – IV as shown in the image. In lateral perforator-based flaps, however, the zones are perfused in the order I – III – II – IV."+I), tags_add=[BR]),
 "h@=lvzL!e#": dict(add=dict(a="Preservation of the superficial inferior epigastric veins (SIEV) during flap harvest is a useful preventive measure in microsurgical free tissue transfer operations. These veins can serve as important lifeboats to augment venous outflow in the setting of venous congestion."+I), tags_add=[BR]),
 "PF7O(R!d1j": dict(add=dict(g="The muscle-sparing TRAM (MS-TRAM) and the deep inferior epigastric perforator (DIEP) flap represent two iterations using the same abdominal tissue for autologous breast reconstruction. A meticulous dissection of perforators arising from the main deep inferior epigastric vessels preserves the entire rectus abdominis muscle."+G)),
 "jW5AD4&6Z^": dict(add=dict(g="The latissimus dorsi flap remains a workhorse flap for autologous breast reconstruction based on the thoracodorsal vessels arising from the axillary vessels."+G)),
}
DUP_OK = []
NOTES = [
 "Grabb 9e chapter 68 calls the DIEP perfusion model the Hughes zones; existing cards call it the Holm modification. Left unchanged.",
 "Janis ch57 and Michigan ch37 were not mined in this run.",
]
