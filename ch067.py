import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Grabb ch67", "ISE Breast reconstruction deck (2010-2024), autologous planning items", "Hoppe in-service review: Breast Reconstruction"]
G = " [Grabb Ch. 67]"; I = " [ASPS in-service rationale]"; H = " [Hoppe in-service review]"
XT = {}
BR = "!!PSU::Board.Recall::Breast.Reconstruction"

NEW = [
dict(t="The most common inherited thrombophilia is {{c1::factor V Leiden}}, a relative contraindication to microvascular breast reconstruction.", x="autosomal dominant, factor V resistant to degradation by protein C",
     g="Examples of inherited thrombophilia include protein C and S deficiency, antithrombin III deficiency, and factor V Leiden, which is the most common one. Factor V Leiden is inherited in an autosomal dominant fashion and produces a factor V that is resistant to degradation from protein C. This is a relative contraindication for microvascular breast reconstruction."+G, tags=[BR]),
dict(t="Factor V Leiden is carried by {{c1::3% to 7%}} of people of Northern European descent.",
     g="Approximately 3% to 7% of those of Northern European or Scandinavian descent are carriers."+G),
dict(t="Women with collagen vascular disease have up to {{c1::10 times}} the risk of thrombosis of the general population.",
     g="Women with CVD have up to 10× the risk of thrombosis compared with the general population."+G),
dict(t="In patients with lupus, free flap failure rates are {{c1::similar}} to other patients, but thromboembolic risk is higher.",
     a="The statement which best describes the surgical risks for a patient with lupus undergoing free tissue transfer for breast reconstruction is that the patient has a higher risk of a thromboembolic event than the average patient. The rate of free flap failure in patients with lupus is similar to patients without lupus."+I,
     g="However, a study published by Wu et al reported a series of 32 patients who underwent microvascular reconstruction without flap loss."+G, tags=[BR]),
dict(t="Patients on chronic immunosuppression undergoing reconstruction are given {{c1::vitamin A}} to counter wound-healing complications.",
     g="If patients are on chronic immunosuppression, vitamin A should be given in order to combat wound-healing complications."+G),
dict(t="A subcostal scar makes a pedicled TRAM flap on that side high risk because the {{c1::superior epigastric}} vessels are disrupted.",
     g="Due to disruption of the superior epigastric vessel, a pedicled transverse rectus abdominis myocutaneous (TRAM) flap would be of high risk for flap loss, and therefore, free tissue transfer is more appropriate."+G,
     a="In this patient, the subcostal incision excludes right-sided pedicled flap reconstruction, so an ipsilateral pedicled TRAM would not be the right choice, nor would a bipedicled TRAM flap."+I, tags=[BR]),
dict(t="A prior Pfannenstiel incision is {{c1::not}} a contraindication to abdominal free flaps and may protect against fat necrosis.", x="a delay-type effect from division of the superficial epigastric system",
     a="Pfannenstiel incisions are the preferred access for cesarean deliveries. They are not a contraindication for abdominal-based flaps for breast reconstruction because the deep inferior epigastric circulation is not disturbed. The net result appears to be a more robust venous circulation with a protective effect against fat necrosis in the flap."+I, tags=[BR]),
dict(t="A prior {{c1::abdominoplasty}} is a contraindication to TRAM, DIEP, and SIEA flaps.", x="thigh-based flaps are used instead",
     g="Surgical history of an abdominoplasty or panniculectomy is a contraindication to flap reconstruction with the low abdominal donor site, including TRAM, msTRAM, DIEP, and SIEA flaps. Thigh flaps, including gracilis-based flaps and profunda artery perforator flaps, can be transferred in patients with a history of abdominal surgery."+G, tags=[BR]),
dict(t="The most common complication of abdominally based free flap breast reconstruction is {{c1::delayed healing of the abdominal donor site}}.",
     g="Thrombosis of the pedicle artery and vein is relatively rare compared with issues with the flap donor site. Of the complications at abdominal free-tissue transfer donor sites, delayed wound healing is much more common than hernia or bulge."+G,
     a="The highest risk is for delayed wound healing of the donor site. This risk can be as high as 50 to 60% for morbidly obese patients."+I, tags=[BR]),
dict(t="Moving from the free TRAM to the DIEP flap reduced the abdominal bulge rate by more than {{c1::half}}.",
     g="The evolution of this flap from free myocutaneous TRAM flap to perforator deep inferior epigastric perforator (DIEP) flap has decreased the abdominal bulge rate by more than half."+G),
dict(t="Smokers undergoing free flap breast reconstruction have more {{c1::mastectomy skin loss}} and donor site complications, but not more flap loss.", x="smoking is stopped at least 4 weeks before surgery",
     a="Patients who smoke cigarettes and who undergo breast reconstruction with a free flap have a higher rate of mastectomy skin loss. In addition, they have a high rate of donor site abdominal flap necrosis, umbilical necrosis, and hernias. There is no increase in microsurgical complications, flap-related complications (partial flap loss or fat necrosis), infections, or hematomas. Current recommendations are for patients to stop smoking at least 4 weeks prior to breast reconstruction."+I, tags=[BR]),
dict(t="The deep inferior epigastric pedicle is typically {{c1::11 to 12}} cm long, the longest of the common breast free flaps.",
     g="Reported average diameters are 1.6 and 3.4 mm, respectively. Pedicle length can be 11 to 12 cm, depending on the location and number of perforators included in the flap. Pedicle length of the DIEP flap is most often the longest of the flaps commonly employed in breast reconstruction."+G),
dict(t="A venous coupler smaller than {{c1::1.5}} mm is associated with higher free flap failure rates.",
     g="It is important to note, although, that there is evidence that overall venous anastomosis size is important, with a venous coupler size smaller than 1.5 leading to higher flap failure rates in a large series of multiple free-flap types."+G),
dict(t="Internal mammary perforators used as recipient vessels arise in the {{c1::second or third}} intercostal space.", x="reported success 99.8%, spares cartilage and the internal mammary artery",
     g="A recent meta-analysis reports a high success rate of 99.8%, using perforators ranging from 0.85 to 1.9 mm in size, from the second or third intercostal space."+G),
dict(t="Mean arterial pressure in the retrograde internal mammary artery averages {{c1::77%}} of systemic pressure.",
     g="In situ manometry revealed mean arterial pressure in the retrograde IMA to be on average 76.6% of systemic mean arterial pressure."+G),
dict(t="When a valve is present in the internal mammary vein, it usually lies at the {{c1::second}} intercostal space.", x="does not impede a retrograde venous anastomosis",
     g="Anatomic studies have shown that if a valve is present in the IM vein, it is usually at the level of the second intercostal space and would not affect venous drainage following a retrograde IM vein anastomosis."+G),
dict(t="The usual additional recipient vessels for stacked or bipedicled flaps are the {{c1::retrograde internal mammary}} vessels.",
     g="The retrograde IMVs are now a well-established recipient vessel option and are the most frequent additional recipients in the instance of bipedicle or stacked flap reconstruction."+G,
     a="It has been demonstrated that the retrograde intermammary vessels are a viable and reliable choice for stacked flap reconstruction. The benefit of using these as the recipient vessels is that it does not add another recipient site to the operation."+I, tags=[BR]),
dict(t="A congested DIEP flap with a patent venous anastomosis is treated with a second venous anastomosis using the {{c1::superficial inferior epigastric vein}}.", x="superficial venous dominance",
     g="This scenario describes venous congestion or venous insufficiency of the flap, in the setting of a patent venous anastomosis to the antegrade IMV. In this situation, a second venous anastomosis should be performed to augment venous drainage of the flap. This could be accomplished using anastomosis between the SIEV and a second IMV, the retrograde IMV, or the thoracodorsal vein."+G,
     a="The most appropriate next step in management is to supercharge the flap using an additional anastomosis of the superficial inferior epigastric vein. This is a clinical example of persistent superficial venous system dominance."+I, tags=[BR]),
dict(t="Veins connecting the superficial and deep venous systems of the lower abdomen are seen on CT angiography in about {{c1::90%}} of patients.",
     a="Venous drainage of the lower abdominal skin and subcutaneous tissue occurs primarily through the superficial venous system and secondarily through the deep venous system, with perforating veins interconnecting the two systems. These communicating veins have been identified on computed tomography angiography in approximately 90% of abdominal walls in vivo."+I),
dict(t="Free flap breast reconstruction into a previously irradiated field has a higher rate of intraoperative {{c1::vascular}} complications.",
     g="Fosnot et al found significantly increased vascular complications during free-flap breast reconstruction to an irradiated site compared to a nonirradiated site (9.6% vs 17.3%; P = .001). In fact, prior radiation therapy was an independent risk factor for vascular complications."+G),
dict(t="Expander and implant reconstruction in a previously irradiated breast has complication rates as high as {{c1::70%}} and a 40% failure rate.",
     a="Although these patients may present with a reasonable skin envelope, complication rates associated with tissue expander/prosthesis have been reported as high as 70%, with a 40% rate of failure or conversion to flap."+I, tags=[BR]),
dict(t="Surgery within {{c1::8 weeks}} of completing neoadjuvant chemotherapy is associated with better survival.",
     g="A 2021 meta-analysis including 8794 patients revealed improved overall survival and disease-free survival if surgery is performed within 8 weeks of NAC completion, with no advantage to having surgery less than 4 weeks after NAC."+G),
dict(t="In delayed-immediate reconstruction, expander complications occur in about {{c1::14.5%}} and are more frequent with radiation.",
     g="It is notable that there were TE complications in 14.5% of the staged reconstruction patients, and this was significantly more frequent in patients that received PMRT."+G),
]

T14 = "Tamoxifen is metabolized by cytochrome P450 into several active metabolites, which have a half-life of approximately 14 days. In an effort to minimize the risk of thrombosis and consequently flap loss, this should be paused at least 2 weeks prior to autologous reconstruction and restarted 2 weeks after surgery." + G
DP = "When designing the skin paddle for this flap, a low transverse incision should be drawn with the superior extent of the flap being the at level of the umbilicus. The height of the flap should generally be no more than 13 cm, which would account for the base width of the breast plus projection." + G
RV = "Both the internal mammary artery (IMA) and thoracodorsal artery (TDA) are approximately 1 to 2.5 mm in size, and veins 1 to 4 mm in size." + G
UPD = {
 "PnUdbnK2D7": dict(add=dict(g=T14, a="It is recommended that the patient stop tamoxifen at least 28 days before surgery."+I, x="[CONFLICT: Grabb 2 weeks, in-service rationale 28 days]"), why="source discrepancy on the tamoxifen hold interval recorded in Extra", tags_add=[BR]),
 "o#wCG$g-C<": dict(add=dict(g="If chemotherapy is required, final reconstruction may be performed 1 month after completion. Radiation will delay reconstruction by at least 6 months after therapy."+G)),
 "El@~;GU08n": dict(add=dict(g="If chemotherapy is required, final reconstruction may be performed 1 month after completion. Radiation will delay reconstruction by at least 6 months after therapy."+G)),
 "qjkY+@Bqv[": dict(add=dict(g="Women with CVD have up to 10× the risk of thrombosis compared with the general population. Historically, for these reasons, patients with CVD have not been considered optimal flap candidates."+G)),
 "zw(=/Q_d-*": dict(add=dict(g="The subcostal scar has historically been associated with open cholecystectomy, which thankfully has become less common due to advances in laparoscopic surgery."+G)),
 "e6&9%W^u2*": dict(add=dict(g="Efforts should be made for patients to lose weight and obtain a BMI <35 prior to surgery in order to minimize risk."+G)),
 "c3M2p_n5F`": dict(add=dict(g=DP)), "F*%GxT!3Xa": dict(add=dict(g=DP)),
 "Q93bh-7`}a": dict(add=dict(g="Abdominal bulge is a common complication of abdominally based free flaps."+G)),
 "C[Brtih&TT": dict(add=dict(g=RV)), "Kvw{n#p&eG": dict(add=dict(g=RV)),
 "eQ?J&a@B~Z": dict(add=dict(g="Performing an intraflap anastomosis is another accepted option for vascularization of the second pedicle in stacked or bipedicle flaps. This avoids an anastomosis dependent on the retrograde IMV system, but arterial inflow in both flaps is dependent on the patency of the first anastomosis."+G)),
 "nEzEWG7RI5": dict(add=dict(g="While the TDVs may take little time to dissect in the immediate setting, they are reported to have a higher conversion rate than the IMVs due to size or damage from adjuvant treatment."+G)),
 "M8tUW2;#P9": dict(add=dict(g="It is notable that literature supports improved patient-reported outcome measures with autologous reconstruction compared to implant-based reconstruction in the setting of prior radiation."+G)),
 "[F:@?]S1{": dict(add=dict(g="This includes decreased esthetic ratings, as well as increased fat necrosis, fibrosis, flap contracture, and requirement for revision procedures."+G)),
}
DUP_OK = []
NOTES = [
 "Discrepancy recorded on PnUdbnK2D7: tamoxifen held 2 weeks before and after (Grabb, 14-day metabolite half-life) versus at least 28 days before surgery (in-service rationale).",
 "Janis ch57 and Michigan ch37 were not mined in this run.",
]
