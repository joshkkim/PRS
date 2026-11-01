import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Gap-check of the existing 128-note set against the abdominal wall items of the ISE Chest and abdomen deck (2010-2024) and the Hoppe in-service review: Chest/abdomen/gyn",
           "Existing Grabb ch 109 and Janis ch 62 figures reused on new cards; no new figures extracted"]
I = " [ASPS in-service rationale]"; H = " [Hoppe in-service review]"
XT = {}
BR = "!!PSU::Board.Recall::Abdominal.Wall"
JX = dict(j=upd.tag("janis", 62))
J3 = 'Figure 62.3. Technique for posterior components separation.<br><img src="Janis_ch62_fig62.3_p885.png" style="width: 450px;">'
G1 = 'Figure 109.1. Muscular layers, fascial layers, and neurovascular bundles of the abdominal wall.<br><img src="109.1.png" style="width: 450px;">'
G5 = 'Figure 109.5. Open anterior component separation technique.<br><img src="GrabbSmith9_ch109_fig109.5_p3685.png" style="width: 450px;">'

NEW = [
# ---- desmoid tumor
dict(t="A {{c1::desmoid}} tumor, or aggressive fibromatosis, is benign and locally aggressive and does not {{c2::metastasize}}.",
     x="usually ages 10 to 40<br>frequently recurs",
     a="The lesion in this patient is a recurrent desmoid tumor, also known as aggressive fibromatosis. It is a benign tumor, usually found in younger patients between 10 and 40 years of age, and is locally aggressive." + I + "<br>It does not metastasize but can have a very unpredictable and aggressive natural history." + I, tags=[BR]),
dict(t="Abdominal wall desmoid tumors are often associated with {{c1::pregnancy}} and {{c1::previous surgery}}.",
     a="It is often associated with pregnancy and previous surgery and can frequently recur." + I, tags=[BR]),
dict(t="Surgical management of an abdominal wall desmoid tumor is en bloc, {{c1::full-thickness}} wide local excision.",
     x="frozen section to confirm negative margins<br>no role for neoadjuvant chemotherapy or radiation<br>small or slowly changing tumors may be observed",
     a="Management is en bloc, full-thickness, wide local excision (usually with frozen section confirmation of negative margins)." + I + "<br>There is no role for neoadjuvant chemotherapy or radiation therapy in the treatment of these tumors." + I + "<br>Primary treatment is frequently observation for small or slowly changing tumors. For rapidly growing tumors, radical excision is frequently performed." + I + "<br>Desmoid tumors treated by WLE, no role for chemo/XRT" + H, tags=[BR]),
dict(t="Desmoid tumors are associated with random mutations of the beta-catenin gene {{c1::CTNNB1}} and of the {{c2::APC}} gene.",
     x="APC: adenomatous polyposis coli",
     a="There does not appear to be a genetically inherited component for desmoid tumors, although they are associated with random mutations of the beta-catenin (CTNNB1) and adenomatous polyposis coli (APC) genes." + I),
# ---- congenital abdominal wall defects
dict(t="{{c1::Gastroschisis}} is a full-thickness, {{c2::paraumbilical}} abdominal wall defect associated with eviscerated bowel.",
     a="GS is characteristically a full-thickness, paraumbilical abdominal wall defect associated with eviscerated bowel." + I, tags=[BR]),
dict(t="{{c1::Omphalocele}} is a midline defect within the umbilical ring that is covered by a membrane of {{c2::amnion and peritoneum}}.",
     a="OC is characteristically a midline partial-thickness abdominal wall defect covered by a membrane of amnion and peritoneum occurring within the umbilical ring and containing abdominal contents." + I, tags=[BR]),
dict(t="Chromosomal abnormalities accompany at least {{c1::60%}} of omphalocele cases but only about {{c2::1%}} of gastroschisis cases.",
     x="omphalocele: trisomy 18, 13 and 21, Turner syndrome, triploidy",
     a="Multiple chromosomal abnormalities have been associated with at least 60% OC cases, including trisomy -18, -13, -21, Turner syndrome, and triploidy. By contrast, GS is associated with abnormal karyotype in about 1% of cases, usually in the setting of other congenital abnormalities." + I, tags=[BR]),
dict(t="Both omphalocele and gastroschisis are associated with an elevated maternal serum {{c1::alpha-fetoprotein}}.",
     a="Both OC and GS are associated with elevated maternal serum alpha fetoprotein (MSAFP)." + I),
dict(t="Large omphalocele and gastroschisis defects are managed with a temporary abdominal {{c1::silo}} that is gradually reduced before delayed closure.",
     x="primary closure is preferred when it does not compromise intestinal blood flow or ventilation",
     a="Large defects are frequently managed with temporary abdominal silos which are gradually reduced over the course of days to weeks in a form of visceral tissue expansion followed by delayed abdominal wall closure." + I),
dict(t="For most omphaloceles under {{c1::5 cm}} in diameter, a single anterior {{c2::component separation}} is sufficient.",
     x="over 5 cm: staged tissue expansion and flap advancement<br>mesh only after autologous options fail",
     a="For most patients with omphaloceles less than 5 cm in diameter, a single operation involving a traditional anterior component separation from costal margin to iliac crest is sufficient to reduce the omphalocele and reapproximate the rectus diastasis." + I + "<br>Once the abdominal wall defect extends past 5 cm in diameter, a staged procedure involving the placement of tissue expanders and subsequent flap advancement must be considered." + I, tags=[BR]),
# ---- component separation
dict(t="In component separation, the least advancement is obtained in the {{c1::subxiphoid and subcostal}} regions.",
     x="greatest advancement: at the waist, level of the umbilicus",
     g=G5,
     a="The least amount of advancement is in the subxiphoid and subcostal regions, often making more cranially located defects more difficult to close." + I + "<br>Least advancement possible in subcostal region with component separations" + H, tags=[BR]),
dict(t="In component separation, incising the posterior rectus sheath longitudinally adds another {{c1::1 to 2 cm}} of mobilization.",
     a="The posterior rectus sheath can be incised longitudinally to provide an additional 1 to 2-cm mobilization if needed." + I),
dict(t="In posterior component separation, the {{c1::transversus abdominis}} is divided because dividing the internal oblique would denervate the rectus.",
     j=J3, xt=JX,
     a="To extend this dissection laterally for use in larger defects, either the internal oblique or the transversus abdominis muscle can be divided. Division of the internal oblique divides the nerves to the rectus muscle. Division of the transversus abdominis can preserve these nerves." + I, tags=[BR]),
dict(t="Posterior component separation begins with a vertical incision of the posterior rectus sheath {{c1::0.5 cm}} medial to the {{c2::linea semilunaris}}.",
     x="dissection continues laterally behind the transversus abdominis, as far as the psoas if needed",
     j=J3, xt=JX,
     a="The technique of posterior component separation begins with a vertical incision of the posterior rectus sheath 0.5 cm medial to the linea semilunaris and continues laterally in the avascular plane posterior to the transversalis muscle. It can extend as far posteriorly as the psoas muscle if needed." + I, tags=[BR]),
dict(t="The Rives-Stoppa retrorectus repair is associated with a hernia recurrence rate of {{c1::3 to 6%}}.",
     a="The posterior approach reinforces hernia repair with a sublay mesh placed between the rectus muscle and posterior sheath. The Rives-Stoppa approach is associated with a 3 to 6% recurrence rate." + I),
dict(t="Below the arcuate line, all three aponeuroses pass {{c1::anterior}} to the rectus, leaving no distinct posterior rectus sheath.",
     x="the rectus is separated from the viscera only by transversalis fascia and peritoneum",
     g=G1,
     a="Below the arcuate line, the anterior rectus sheath is derived from the aponeuroses of all three muscles: the external oblique, the internal oblique, and the transversus abdominis muscles. The posterior rectus sheath does not exist below the arcuate line." + I, tags=[BR]),
# ---- mesh
dict(t="With biologic mesh, 3-year hernia recurrence is about {{c1::33%}} for a bridged repair versus {{c2::6.2%}} with midline fascial closure.",
     x="fascial closure at the midline is the most important predictor of recurrence",
     a="When the technique of bilateral component separation and inlay biologic mesh repair is being performed, the most important predictor of recurrence is whether the rectus muscle and fascia will be able to be closed at midline, creating a total submuscular repair, or whether the mesh will be bridged. A bridged repair is associated with a 33% chance of recurrence at 3 years compared to 6.2% for total muscle coverage with fascial closure at midline." + I, tags=[BR]),
dict(t="Biologic scaffolds are degraded over time by {{c1::collagenase}}, which contributes to their higher recurrence rate than synthetic mesh.",
     x="cross-linking resists collagenase<br>higher cost than synthetic mesh",
     a="Biologic scaffolds, unlike synthetic mesh, are degraded over time by collagenase. This accounts for at least some of the higher recurrence rates seen with biologics compared to synthetic mesh. Cross-linking of the scaffold may provide resistance to collagenase and improve long-term stability." + I, tags=[BR]),
dict(t="Acellular dermal matrix succeeds in contaminated fields most likely because it can {{c1::revascularize}}, which helps clear bacteria.",
     a="The ability of acellular dermal matrix (ADM) to revascularize is most likely the key to its successful application in contaminated scenarios. Revascularization subsequently helps clear bacteria." + I, tags=[BR]),
dict(t="Dermal matrix grafts can stretch {{c1::50%}} or more under tension, so postoperative {{c2::bulging}} without true herniation is common.",
     x="prevention: suture the graft under maximal stretch<br>porcine rather than human dermal grafts",
     a="One recognized drawback in the stretchable nature of dermal matrix grafts is that they can often stretch under tension to 50% or more of their initial dimensions. Postoperative bulging without true herniation is common. Strategies for prevention include suturing the graft under maximal stretch and use of porcine dermal grafts rather than human grafts." + I),
# ---- perioperative
dict(t="In prerenal failure, the BUN to creatinine ratio is above {{c1::20 to 1}} and the fractional excretion of sodium is under {{c2::1%}}.",
     x="urinary sodium under 20 mEq/L<br>urine osmolality over 500 mOsmol/kg<br>normal urinalysis<br>causes: hypovolemia, cardiac failure, sepsis",
     a="In prerenal failure, the urinalysis is normal, the ratio of blood urea nitrogen (BUN) to serum creatinine is elevated above 20:1, the urinary sodium concentration is less than 20 mEq/L, urine osmolality is higher than 500 mOsmol/kg H2O, and the fractional excretion of sodium (FENa), which compares the differences of the sodium and creatinine in the plasma and urine, is less than 1%." + I),
]

UPD = {
"hUGGV1nMHz": dict(add=dict(a="Above the arcuate line, the anterior rectus sheath is derived from the external oblique aponeurosis and the anterior component of the internal oblique aponeurosis. The posterior rectus sheath is derived from the posterior component of the internal oblique aponeurosis and the aponeurosis of the transversus abdominis muscle." + I), tags_add=[BR]),
"nI)SnIFQ{E": dict(add=dict(a="The internal oblique has two leaves, the deeper of which contributes to the posterior rectus sheath along with the transversus abdominis and transversalis fascia." + I)),
"5FV2cgjrsZ": dict(add=dict(a="At the level of the arcuate line, the posterior leaf of the internal oblique aponeurosis and the transversus abdominis aponeurosis travel superficially to the rectus abdominis, making the posterior sheath very weak. When the anterior rectus sheath is defective at this level, the likelihood for bulging or hernia is high." + I)),
"r2aKF9IG5/": dict(add=dict(a="The primary vascular supply to the rectus muscles are the deep inferior epigastric artery and vein, which arise from the external iliac vessels. The internal mammary vessels give rise to the superior epigastric arteries and veins, which is a secondary, nondominant vascular supply of the rectus muscles." + I), tags_add=[BR]),
"f6Y+llsGhd": dict(add=dict(a="Huger later classified the vascular supply into simple zones for use in abdominal lipectomy. This classification can be applied to abdominal reconstruction. The mid-abdomen is supplied primarily by the deep epigastric arcade." + I), tags_add=[BR]),
"4u65w4Nwxe": dict(add=dict(a="Placement above the plane of the rectus muscle requires division of vascular perforators that traverse the rectus muscle and perfuse the overlying skin flaps. These perforating branches of the epigastric circulation are most dense in the periumbilical zone." + I)),
"Hv1MEFzOmX": dict(add=dict(a="The plane below the external oblique and above the internal oblique is an avascular plane that will allow for medial advancement of the rectus muscle flaps while protecting the intercostal nerves that run under the internal oblique." + I), tags_add=[BR]),
"Famyuolk7P": dict(add=dict(a="The segmental neurovascular bundles course deep to the internal oblique muscle and penetrate into the rectus muscle 10 to 25 mm medial to its lateral margin." + I)),
"+wHwTmLzgg": dict(add=dict(a="A component separation is performed by making an incision longitudinally in the external oblique aponeurosis, just lateral to the linea semilunaris." + I + "<br>Incision of the anterior rectus sheath is not part of component separation, although some modifications include incision of the posterior rectus sheath to release more fascia available for primary closure." + I), tags_add=[BR]),
"kAmU2LPefp": dict(add=dict(a="In the classically described procedure, the external oblique aponeurosis is released lateral to the linea semilunaris, allowing for medial advancement of the rectus abdominis along with the internal oblique and transversus muscles." + I), tags_add=[BR]),
"QXE1SEC323": dict(add=dict(x="IN-SERVICE: one rationale gives about 4 cm epigastric and suprapubic and 10 cm at the waist per side - greatest advancement is at the waist in every source",
                            a="Per rectus muscle, approximately 4 cm can be gained at the epigastric and suprapubic areas; 10 cm can be advanced at the waist." + I + "<br>Under ideal conditions, mobilization of the rectus-internal oblique muscle flap on both sides allows for closure of defects at the epigastrium, mid abdomen, and low abdomen of 10, 20, and 6 cm, respectively." + I),
                   tags_add=[BR], why="Extra: in-service advancement figures recorded beside the Grabb and Janis figures; the keyed answer (greatest advancement at the waist) is the same in every source, so no review flag"),
"HHB7KvaGmC": dict(add=dict(a="Component separation for closure of large abdominal wall defects was first described by Ramirez in 1990. The purpose of the surgery is to achieve abdominal wall closure with well-vascularized, innervated muscle flaps." + I)),
"Wi7p3ol1Fh": dict(add=dict(a="The posterior components separation technique involves dissection in the retro-rectus plane to release the transversus abdominis muscle medial to the linea semilunaris, allowing medialization of the posterior rectus sheath-transversalis fascia complex." + I), tags_add=[BR]),
"ApaV1oqbI/": dict(add=dict(a="Although recurrence rates are generally very high for large ventral hernias, placement of mesh in the retrorectal position appears to have the most decreased rate of recurrence compared with other methods." + I + "<br>Placement of mesh between rectus and posterior sheath results in decreased recurrence by preserving perforators" + H), tags_add=[BR]),
"rIBMbSNZdP": dict(add=dict(a="Regarding onlay mesh placement, in which the mesh is placed superficial to the fascia, hernia recurrence rates have been shown to be higher in obese patients than when the mesh is placed as an underlay." + I)),
"Vo2vKaZXY3": dict(add=dict(a="Inlay mesh reconstruction, in which primary fascial closure is not possible and the mesh serves as a bridge, is associated with the highest rates of abdominal hernia formation." + I), tags_add=[BR]),
"EMrfYUCyZp": dict(add=dict(a="The use of bridging mesh without approximation of the fascia is not recommended due to a high recurrence rate. Instead the Ventral Hernia Working Group (VHWG) recommends reapproximation of the rectus muscle at the midline whenever possible without undue tension." + I + "<br>An interposition of acellular dermal matrix is appropriate to bridge the fascial gap if primary fascial closure cannot be achieved." + I)),
"zVrk1bIMRr": dict(add=dict(a="Long-term hernia risk is lowest following primary fascial closure and placement of mesh, either in the retrorectus position or as an underlay." + I + "<br>Primary fascial closure alone or with component separation results in a higher recurrence rate than primary fascial closure with mesh reinforcement." + I), tags_add=[BR]),
"UWybFO8Tyr": dict(add=dict(a="If midline fascia can be reapproximated, it should be, as primary fascial closure is associated with the lowest hernia recurrence rates. Reinforcement with mesh has been prospectively demonstrated to reduce recurrence rates even further, especially in defects over 4 cm." + I)),
"vMBgyFVhuc": dict(add=dict(a="Basic principles, after obtaining proper margins after resection of the tumor, would then be reduction in defect size to the maximal extent possible and wide bridging underlay of mesh with at least 4- to 5-cm margins in all directions." + I)),
"FTzKfItqCv": dict(add=dict(a="In general, the indication to use biologic scaffolds in hernia repairs and abdominal reconstruction is in contaminated beds." + I + "<br>Their high cost compared with synthetic mesh does not justify their routine use, and the recommendation for their use by the Ventral Hernia Working Group is in contaminated fields, with infected mesh and septic dehiscence." + I), tags_add=[BR]),
"LhK5nNtptI": dict(add=dict(a="Cross-linking of the scaffold may provide resistance to collagenase and improve long-term stability." + I)),
"Rm0UH/zAiJ": dict(add=dict(a="Three mechanisms present in ACS lead to multiple organ failure: vascular compression, elevation of the diaphragm, and direct organ compression." + I + "<br>Left untreated, these forces eventually lead to renal failure, respiratory failure, intracranial hypertension, and intestinal and hepatic ischemia." + I)),
}
DUP_OK = []
NOTES = ["In-service component separation advancement figures differ slightly between rationales (4/10/4 cm per side in one, 10/20/6 cm bilateral in another, which equals the Grabb and Janis 5/10/3 cm per side). Recorded on QXE1SEC323; the keyed answer is the same, so no review flag.",
         "Posterior rectus sheath above the arcuate line: Grabb names internal oblique aponeurosis and transversalis fascia with a transversus contribution; Janis and the in-service rationales name the posterior internal oblique leaf plus the transversus abdominis aponeurosis. The in-service wording is now on hUGGV1nMHz and nI)SnIFQ{E; card text unchanged.",
         "In-service renal failure rationale: only the prerenal indices were carded. The intrinsic and postrenal lines in that rationale read inconsistently and were left out.",
         "Chest wall, gynecomastia, Poland, vaginal and perineal reconstruction, panniculectomy and abdominoplasty items in the same in-service deck belong to other chapters and were not carded here.",
         "The three notes already tagged Needs.Review (JFW4fqBsAk, +vED8iu4gJ, ZPGj6wzcWC) were left as they are."]

# ======================= v15 update + figure rerun (2026-10-08): new cards from every resource, figures and tables on every note =======================
import json as _json, figrun
SOURCES += ["Update and figure rerun 2026-10-08: Grabb ch109 read in full, Janis ch62 read in full (incl. Box 62.1), Neligan V4 ch13 Abdominal wall reconstruction read in full",
            "Michigan ch49 Thoracic and Abdominal Reconstruction (abdominal half), PRS Essentials ch13 Trunk Reconstruction, Review of PRS ch12 (abdominal wall section)",
            "Operative Techniques P5-07, P5-08, P5-09, P5-10, P5-11, P8-65 Gastroschisis and Omphalocele, P8-66 Management of the Open Abdomen; Flaps and Reconstructive Surgery ch18 tables and figures",
            "Netter plates 252 to 256 and 258 to 260; single figures from Grabb ch1 (Fig 1.2), Janis ch120 (Fig 120.10), Review of PRS ch12 (Figs 12.5, 12.6), Neligan V2 ch28 (Fig 28.15), Neligan V3 ch32 (Fig 32.1), Michigan ch49 (Figs 49-3, 49-4)"]
G = " [Grabb Ch. 109]"; JJ = " [Janis Ch. 62]"; MM = " [Michigan Ch. 49]"; NL = " [Neligan V4 Ch. 13]"
PE = " [PRS Essentials Ch. 13]"; RP = " [Review of PRS Ch. 12]"
def OT(c): return f" [Operative Techniques Ch. {c}]"
TJ = upd.tag("janis", 62); TM = upd.tag("michigan", 49); TPE = upd.tag("prs", 13); TRP = upd.tag("review", 12); TJ120 = upd.tag("janis", 120)
GEN = "!!PSU::Generated.Figure::Abdominal.Wall"
_TB = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
def _fig(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
def _gen(cap, file): return f'Diagram (generated from {cap[0]}). {cap[1]}<br><img src="{file}" style="width: 500px;">'
_NV = "Neligan V4 Figure 13."; _NF = "Neligan_V4_chV4-13_fig13."; _O = "Operative Techniques "

# ---- figure and table library: key -> (field, html, identity, tags the figure brings)
K = {
 "G1":  ("g", _fig("Figure 109.1. Muscular layers, fascial layers, and neurovascular bundles of the abdominal wall.", "109.1.png"), "109.1.png", []),
 "G2":  ("g", _fig("Figure 109.2. Distribution of abdominal vascular perforators, with most perforators being periumbilical.", "GrabbSmith9_ch109_fig109.2_p3675.png"), "GrabbSmith9_ch109_fig109.2_p3675.png", []),
 "G3":  ("g", _fig("Figure 109.3. Ventral Hernia Working Group risk stratification.", "GrabbSmith9_ch109_fig109.3_p3677.png"), "GrabbSmith9_ch109_fig109.3_p3677.png", []),
 "G4":  ("g", _fig("Figure 109.4. Kanters risk stratification, including risk of surgical site occurrences for each grade.", "GrabbSmith9_ch109_fig109.4_p3678.png"), "GrabbSmith9_ch109_fig109.4_p3678.png", []),
 "G5":  ("g", _fig("Figure 109.5. Open anterior component separation technique. A. Layers of the abdominal wall. B. Dissection for open component separation. C. After medialization and closure of the rectus complexes.", "GrabbSmith9_ch109_fig109.5_p3685.png"), "GrabbSmith9_ch109_fig109.5_p3685.png", []),
 "G6":  ("g", _fig("Figure 109.6. Illustration of the subcutaneous tunnels created to access the external oblique aponeurosis to perform minimally invasive anterior components separation.", "GrabbSmith9_ch109_fig109.6_p3686.png"), "GrabbSmith9_ch109_fig109.6_p3686.png", []),
 "G7":  ("g", _fig("Figure 109.7. Intraoperative view of minimally invasive anterior components separation.", "GrabbSmith9_ch109_fig109.7_p3687.png"), "GrabbSmith9_ch109_fig109.7_p3687.png", []),
 "G8":  ("g", _fig("Figure 109.8. Recommendations from the Ventral Hernia Working Group regarding mesh use.", "GrabbSmith9_ch109_fig109.8_p3689.png"), "GrabbSmith9_ch109_fig109.8_p3689.png", []),
 "G9":  ("g", _fig("Figure 109.9. Intraperitoneal (underlay) mesh placement with transfascial suture fixation.", "109.9.png"), "109.9.png", []),
 "G10": ("g", _fig("Figure 109.10. Retrorectus (sublay) mesh placement with transfascial suture fixation.", "109.10.png"), "109.10.png", []),
 "G11": ("g", _fig("Figure 109.11. Onlay (overlay) mesh placement.", "109.11.png"), "109.11.png", []),
 "G12": ("g", _fig("Figure 109.12. Inlay (bridging) mesh placement.", "GrabbSmith9_ch109_fig109.12_p3694.png"), "GrabbSmith9_ch109_fig109.12_p3694.png", []),
 "GPTS": ("g", _fig("Figure 1.2. Illustration of progressive tension suture.", "GrabbSmith9_ch001_fig1.2.png"), "GrabbSmith9_ch001_fig1.2.png", []),
 "J1": ("j", _fig("Figure 62.1. Huger zones.", "Janis_ch62_fig62.1_p879.png"), "Janis_ch62_fig62.1_p879.png", [TJ]),
 "J2": ("j", _fig("Figure 62.2. Horizontal and vertical subcutaneous tunnels for minimally invasive anterior components separation.", "Janis_ch62_fig62.2_p884.png"), "Janis_ch62_fig62.2_p884.png", [TJ]),
 "J3": ("j", _fig("Figure 62.3. Technique for posterior components separation.", "Janis_ch62_fig62.3_p885.png"), "Janis_ch62_fig62.3_p885.png", [TJ]),
 "J4": ("j", _fig("Figure 62.4. A, Mesh placement in overlay position. B, Mesh placement in intraperitoneal underlay position. C, Mesh placement in retrorectus position.", "Janis_ch62_fig62.4_p888.png"), "Janis_ch62_fig62.4_p888.png", [TJ]),
 "J5": ("j", _fig("Figure 62.5. Mesh placement as interpositional bridge.", "Janis_ch62_fig62.5_p889.png"), "Janis_ch62_fig62.5_p889.png", [TJ]),
 "JB": ("j", "<b>Table (unnumbered). Box 62.1 Kanters' hernia grading system.</b><br>" + _TB +
        "<tr><th>Grade 1<br>Low Risk</th><th>Grade 2<br>Comorbid</th><th>Grade 3<br>Contaminated</th></tr>"
        "<tr><td>Low risk of complications<br>No history of wound infection</td><td>Smoker<br>Obese<br>COPD<br>Diabetes mellitus<br>History of wound infection</td><td>A. Clean-contaminated<br>B. Contaminated<br>C. Dirty</td></tr>"
        "<tr><td>Surgical site occurrence: 14%</td><td>Surgical site occurrence: 27%</td><td>Surgical site occurrence: 46%</td></tr></table>", "Box 62.1", [TJ]),
 "J120": ("j", _fig("Figure 120.10. Fleur-de-lis abdominoplasty.", "Janis_ch120_fig120.10.png"), "Janis_ch120_fig120.10.png", [TJ120]),
 "M3": ("m", _fig("Figure 49-3. Arterial anatomy of the hemiabdominal wall.", "Michigan_ch049_fig49.3.png", 500), "Michigan_ch049_fig49.3.png", [TM]),
 "M4": ("m", _fig("Figure 49-4. Separation of parts (component separation) technique. A: The anterior rectus sheath is often accessed through a vertical midline abdominal incision. B: The external oblique fascia is divided at the semilunar line. Note that the nerve supply to the abdominal wall musculature is preserved.", "Michigan_ch049_fig49.4.png"), "Michigan_ch049_fig49.4.png", [TM]),
 "RP5": ("a", _fig("Review of PRS Figure 12.5. Anatomy of the anterior and posterior rectus sheath.", "ReviewPRS_ch012_fig12.5.png", 500), "ReviewPRS_ch012_fig12.5.png", [TRP]),
 "RP6": ("a", _fig("Review of PRS Figure 12.6. Maximal unilateral rectus complex mobility in the upper, middle, and lower abdominal levels by means of component separation of the external and internal oblique muscles to the posterior axillary line.", "ReviewPRS_ch012_fig12.6.png", 300), "ReviewPRS_ch012_fig12.6.png", [TRP]),
 "NV2": ("a", _fig("Neligan V2 Figure 28.15. Rectus abdominis diastasis plication.", "Neligan_V2_chV2-28_fig28.15.png"), "Neligan_V2_chV2-28_fig28.15.png", []),
 "NV3": ("a", _fig("Neligan V3 Figure 32.1. Thoraco-abdominal ectopia cordis and omphalocele in a patient with pentalogy of Cantrell.", "Neligan_V3_chV3-32_fig32.1.png", 300), "Neligan_V3_chV3-32_fig32.1.png", []),
}
for _p, _c in [(252, "Anterior Abdominal Wall: Superficial Dissection"), (253, "Anterior Abdominal Wall: Intermediate Dissection"), (254, "Anterior Abdominal Wall: Deep Dissection"),
               (255, "Rectus Sheath: Cross Section"), (256, "Anterior Abdominal Wall: Internal View"), (258, "Arteries of Anterior Abdominal Wall"),
               (259, "Veins of Anterior Abdominal Wall"), (260, "Nerves of Anterior Abdominal Wall")]:
    K[f"NT{_p}"] = ("n", _fig(f"Netter Plate {_p}. {_c}.", f"Netter_plate{_p}.png", 500), f"Netter_plate{_p}.png", [])
for _n, _c, _w in [(1, "Linea alba seen both above and below umbilicus in a female undergoing an abdominoplasty for rectus diastasis.", 300),
                   (3, "The same patient as in Fig. 13.2 after wound closure with a split-thickness skin graft. Scar now exists widely across the abdominal wall.", 300),
                   (4, "Incisional hernia that occurred at the extraction site for a robot prostatectomy. The abdominal wall incision was made in the center of a zone of rectus diastasis.", 300),
                   (6, "The retrorectus space is developed for the length of the abdominal wall, and the posterior sheath is closed to exclude bowel from the mesh.", 450),
                   (7, "A 7.5 cm narrow well-fixed mesh is in the process of being sutured in place.", 450),
                   (8, "The mesh is now secured with transfascial sutures into the retrorectus space.", 450),
                   (9, "Lateral incision at inferior aspect of rib cage made to perform anterior components release with perforator preservation.", 300),
                   (10, "A narrow Deaver retractor with blunt retraction exposes the entire semilunar line for release of the external oblique muscle and fascia.", 300),
                   (11, "Massive hernia with visible skin-grafted bowel and diverting colostomy.", 450),
                   (14, "CT scan showing 12.7 cm of separation of medial borders of rectus muscles.", 450),
                   (16, "Patient with full-thickness abdominal skin loss after anterior components release without perforator preservation.", 450),
                   (17, "Lower abdominal painful bulge after bilateral DIEP flap tissue harvest.", 450),
                   (20, "Strips of mesh used as a mesh suture are used to reapproximate the medial borders of the rectus muscle.", 300),
                   (21, "The mesh suture has been tied.", 300),
                   (24, "Lateral flank hernia after motor vehicle accident.", 450),
                   (25, "Lateral abdominal wall defect exposed. There is good abdominal wall above and below the defect, and so drill holes through the iliac crest are not necessary.", 450),
                   (26, "Strips of mesh used as a mesh suture are placed across the defect.", 450),
                   (27, "Mesh strips are tied down to achieve tissue approximation.", 450),
                   (29, "Chronic draining sinus due to a permanent suture treated in the office with exploration and removal.", 300),
                   (30, "Patient with fascial dehiscence and enterocutaneous fistula that developed after laparotomy for a bowel obstruction.", 450),
                   (31, "Temporary closure of the wound with a skin graft, to convert the complex wound into a shape that will be fitted with an ostomy appliance.", 300),
                   (32, "Pedicled anterolateral thigh flap for full-thickness left lower quadrant defect.", 300),
                   (33, "Complex abdominal wall defect with diverting ostomy and full-thickness tissue loss after liver transplant. The open abdominal wound received a skin graft for closure previously.", 450),
                   (34, "Tissue expanders now in place over rib cage to provide full-thickness skin coverage of a bridging mesh.", 450),
                   (35, "Abdominal defect closed with suture closure and bridging mesh.", 300)]:
    K[f"N{_n}"] = ("a", _fig(f"{_NV}{_n}. {_c}", f"{_NF}{_n}.png", _w), f"{_NF}{_n}.png", [])
for _k, _f, _c, _w in [
 ("O7T1", "P5-07_figT1", "Tech Fig 1. A. “Tube of toothpaste” maneuver: the rectus complex is displaced laterally in order to accentuate the linea semilunaris. B. Marking of the external oblique aponeurotomy in classic “Ramirez-style” open anterior component separation. C. Elevation of the external oblique muscle off the underlying internal oblique muscle in an areolar, avascular plane, up to the midaxillary line in classic “Ramirez-style” open anterior component separation. D. Closure of the anterior rectus sheath after bilateral classic “Ramirez-style” open anterior component separation.", 450),
 ("O7T2", "P5-07_figT2", "Tech Fig 2. Endoscopic anterior component separation, as described by Lowe et al.", 450),
 ("O7T3", "P5-07_figT3", "Tech Fig 3. A. Transverse abdominis release steps: (1) enter retrorectus space. (2) Elevate rectus abdominis muscle and fat off the posterior rectus sheath. (3) Incise posterior leaflet of internal oblique aponeurosis medial to the intercostal nerves. (4) Transect transversus abdominis muscle. (5) Dissect extraperitoneal plane deep to transversus abdominis muscle. B. Dissection plane in posterior component separation. C. Transection of transversus abdominis muscle fibers in transversus abdominis release (TAR).", 500),
 ("O8T1", "P5-08_figT1", "Tech Fig 1. Open component separation. Subcutaneous flaps are elevated off the anterior rectus sheath to expose the external oblique aponeurosis. The external oblique aponeurosis is released from the inguinal ligament inferiorly to above the costal margin superiorly.", 450),
 ("O8T2", "P5-08_figT2", "Tech Fig 2. Laparoscopic component separation. A. Access to the external oblique aponeurosis is achieved through a small incision at the costal margin through which a balloon dissector is placed. The external oblique aponeurosis is then divided from the pubis to above the costal margin.", 450),
 ("O8T3", "P5-08_figT3", "Tech Fig 3. Minimally invasive component separation (MICS).", 450),
 ("O8T4", "P5-08_figT4", "Tech Fig 4. Posterior component separation. A. The initial release is completed by incising the posterior rectus sheath approximately 1 cm lateral to the linea alba, and the posterior rectus sheath is separated from the overlying rectus abdominis muscle. B. Next, the transversus abdominis muscle is incised just medial to the intercostal nerves, and the underlying transversalis fascia and peritoneum are identified.", 500),
 ("O9F1", "P5-09_fig1", "Figure 1. A,B. Anatomy of the abdominal wall.", 450),
 ("O9F2", "P5-09_fig2", "Figure 2. CT Scan demonstrating an incisional hernia.", 300),
 ("O9F3", "P5-09_fig3", "Figure 3. Suture pull-through or “cheese wiring” due to high focal stress placed by the suture on the tissues.", 300),
 ("O9T2", "P5-09_figT2", "Tech Fig 2. A. Transverse incisions for perforator sparing anterior components release located at the inferior aspect of the costal margins. B. Narrow Deaver retractor permitting release of external oblique muscle and fascia over the rib cage.", 450),
 ("O9T3", "P5-09_figT3", "Tech Fig 3. A,B. Development of retrorectus space. C. Closure of posterior rectus sheath.", 450),
 ("O9T4", "P5-09_figT4", "Tech Fig 4. A. Illustration of retrorectus mesh position. B. Mesh positioning in the retrorectus space with placement of upper transfascial sutures. C. Narrow mesh placed flat and tight in the retrorectus space. D. Diagram of placement of narrow mesh. E. Rectus muscles and anterior rectus sheath closed over the mesh. F. Diagram of the abdominal wall reconstruction.", 500),
 ("O10F1", "P5-10_fig1", "Figure 1. A. Muscular anatomy of the thigh. B. The rectus femoris muscle originates from the anteroinferior iliac spine and the acetabulum. C. The rectus femoris muscle is supplied by the descending branch of the lateral femoral circumflex artery.", 450),
 ("O10T1", "P5-10_figT1", "Tech Fig 1. Surgical markings. RF, rectus femoris; TFL, tensor fascia lata; ITB, iliotibial band.", 450),
 ("O10T2", "P5-10_figT2", "Tech Fig 2. A. Main pedicle of the rectus femoris muscle (branch coming off the descending branch of the lateral femoral circumflex vessels). B. Passing the rectus femoris flap deep to the sartorius muscle in order to allow for greater advancement.", 450),
 ("O10T3", "P5-10_figT3", "Tech Fig 3. Bilateral pedicled subtotal thigh flaps can be used to reconstruct the entire surface area of the abdominal wall.", 450),
 ("O10T4", "P5-10_figT4", "Tech Fig 4. A. Full-thickness abdominal defect and preoperative marking. B. Free rectus femoris myocutaneous flap. C. Inset of flap to the abdomen via saphenous arteriovenous loop. D. Final result demonstrating healed flap and skin graft donor site.", 450),
 ("O11F1", "P5-11_fig1", "Figure 1. Layers of the abdominal wall. A. Axial view of abdominal wall above the arcuate line. B. Axial view of abdominal wall below the arcuate line.", 500),
 ("O11F2", "P5-11_fig2", "Figure 2. Lateral thigh-based flaps are a versatile option for a variety of lower abdominal wall defects.", 300),
 ("O11F3", "P5-11_fig3", "Figure 3. External anatomic landmarks for an ALT flap from the left leg.", 300),
 ("O11F4", "P5-11_fig4", "Figure 4. Perforator location based on center of axis line. The red portion of the circle depicts the most likely location of perforators.", 300),
 ("O11T4", "P5-11_figT4", "Tech Fig 4. The tunnel for the flap should pass below the rectus femoris and sartorius and then through the soft tissue.", 450),
 ("O11T5", "P5-11_figT5", "Tech Fig 5. This suprapubic soft tissue defect resulted from a sarcoma resection. An ALT flap was harvested for closure.", 450),
 ("O11T6", "P5-11_figT6", "Tech Fig 6. This 9- × 13-cm full-thickness defect of the abdominal is secondary to sarcoma resection. A vastus lateralis muscle flap was then harvested based on the descending branch of the lateral femoral circumflex system (E) and transposed under the rectus femoris muscle (F).", 450),
 ("O65F1", "P8-65_fig1", "Figure 1. A. Omphalocele presents with a membrane covering and the umbilicus originating from this membrane. B. Gastroschisis presents with a defect in the abdominal wall without a membrane covering the extruded intestines.", 450),
 ("O65T1", "P8-65_figT1", "Tech Fig 1. Initial management of gastroschisis involves placing a spring-loaded silo below the fascia and the intestines are suspended. This is serially reduced over the next few days until the abdominal contents are completely reduced and closure can be completed.", 300),
 ("O65T2", "P8-65_figT2", "Tech Fig 2. Sutureless closure. A. The intestines are reduced completely into the abdominal cavity. B. The umbilical cord remnant is then placed over the defect and (C) secured in place with Tegaderm.", 450),
 ("O66F2", "P8-66_fig2", "Figure 2. Cross-sectional anatomy of the abdominal wall superior and inferior to the arcuate line.", 450),
 ("O66F3", "P8-66_fig3", "Figure 3. Anterior and lateral views of a patient with abdominal loss of domain. The rectus and oblique muscles have retracted laterally over time. The exposed viscera is skin grafted in anticipation of delayed abdominal wall reconstruction.", 450),
 ("O66F4", "P8-66_fig4", "Figure 4. Computed tomography images from a patient with an open abdomen and associated lateral musculofascial retraction (loss of domain) (left) as well as a patient with an incisional ventral hernia after laparotomy (right).", 450),
 ("O66T1", "P8-66_figT1", "Tech Fig 1. Artistic rendition of the Wittmann patch for management of the temporary open abdomen in situations where fascial approximation is anticipated during present hospital admission.", 300),
 ("O66T2", "P8-66_figT2", "Tech Fig 2. A. Abdominal wall closure with bilateral component separation and bridged bioprosthetic mesh. B to D. Series of photographs demonstrating temporary abdominal closure with a split-thickness skin graft.", 450),
 ("O66T3", "P8-66_figT3", "Tech Fig 3. Negative pressure therapy for management of the open abdomen. A sterile fenestrated plastic drape is placed over the exposed viscera, followed by a macroporous sponge, and covered with an occlusive plastic dressing.", 450)]:
    K[_k] = ("a", _fig(_O + _c, f"OpTech_ch{_f}.png", _w), f"OpTech_ch{_f}.png", [])
K["F1"] = ("a", _fig("Flaps Figure 18.1. (A) Preoperative view of planned composite full thickness resection of the abdominal wall including anterior reflection of diaphragm. (B) Bioprosthetic mesh inlay bridging repair of the thoraco-abdominal defect. (C) Free chimeric latissimus myocutaneous flap with serratus muscle flap. (D) Serratus muscle flap inset covering the bioprosthetic mesh with the latissimus myocutaneous flap providing skin coverage. Right internal mammary vessels used as recipient vessels.", "Flaps_ch018_fig18.1.png"), "Flaps_ch018_fig18.1.png", [])
K["F2"] = ("a", _fig("Flaps Figure 18.2. (A) Preoperative view of open abdomen treated with negative pressure wound therapy (NPWT). (B,C) A right-sided ALT flap with vastus lateralis muscle was harvested on the descending branch of the lateral femoral circumflex system. (D) A sapheno-femoral A-V loop was delivered into the lower abdominal defect to serve as recipient vessels.", "Flaps_ch018_fig18.2.png"), "Flaps_ch018_fig18.2.png", [])
_FROWS = ('<tr><th></th><th>Local</th><th>Pedicled</th><th>Free</th></tr>'
          '<tr><td>{reg}</td><td>Transposition: {tr}</td><td>Rectus</td><td>Thigh-based: ALT, AMT, VL, TFL, RF, STF</td></tr>'
          '<tr><td></td><td>Keystone</td><td>Omentum</td><td>Back-based: LD, TAP, Scap/Para</td></tr>'
          '<tr><td></td><td>Bipedicled fasciocutaneous</td><td>Thigh-based</td><td></td></tr></table>')
K["FT1"] = ("a", "<b>Flaps Table 18.1. Abdominal wall flap reconstruction algorithm: epigastric defects.</b><br>" + _TB + _FROWS.format(reg="Epigastric", tr="IM, IC, SE") +
            "<br>Transposition: IM, internal mammary artery perforator flap; IC, intercostal artery perforator flap; SE, superior epigastric artery perforator flap. Thigh-based: ALT, anterolateral thigh flap; AMT, anteromedial thigh flap; VL, vastus lateralis flap; TFL, tensor fascial lata flap; RF, rectus femoris flap; STF, subtotal thigh flap. Back-based: LD, latissimus dorsi flap; TAP, thoracodorsal artery perforator flap; Scap/Para, scapular/parascapular flap.", "Flaps Table 18.1.", [])
K["FT2"] = ("a", "<b>Flaps Table 18.2. Abdominal wall flap reconstruction algorithm: periumbilical defects.</b><br>" + _TB + _FROWS.format(reg="Periumbilical", tr="DIEP, SIEA, TLP") +
            "<br>Transposition: DIEP, deep inferior artery perforator flap; SIEA, superficial inferior epigastric artery flap; TLP, thoracolumbar perforator flap. Thigh-based: ALT, anterolateral thigh flap; AMT, anteromedial thigh flap; VL, Vastus lateralis flap; TFL, tensor fascia lata flap; RF, rectus femoris flap; STF, subtotal thigh flap. Back-based: LD, latissimus dorsi flap; TAP, thoracodorsal artery perforator flap; Scap/Para, scapular/parascapular flap.", "Flaps Table 18.2.", [])
K["FT3"] = ("a", "<b>Flaps Table 18.3. Abdominal wall flap reconstruction algorithm: hypogastric defects.</b><br>" + _TB + _FROWS.format(reg="Hypogastric", tr="DIEP, SIEA, TLP") +
            "<br>Transposition: DIEP, deep inferior artery perforator flap; SIEA, superficial inferior epigastric artery flap; TLP, thoracolumbar perforator flap. Thigh-based: ALT, anterolateral thigh flap; AMT, anteromedial thigh flap; VL, vastus lateralis flap; TFL, tensor fascia lata flap; RF, rectus femoris flap; STF, subtotal thigh flap. Back-based: LD, latissimus dorsi flap; TAP, thoracodorsal artery perforator flap; Scap/Para, scapular/parascapular flap.", "Flaps Table 18.3.", [])
K["OTB"] = ("a", "<b>Operative Techniques Table 1. Temporary Abdominal Closure Techniques.</b><br>" + _TB +
  "<tr><th></th><th>Materials/Technique</th><th>Advantages</th><th>Disadvantages</th></tr>"
  "<tr><td>Skin-only closure</td><td>Suture; staples</td><td>Inexpensive; fast; minimizes fluid and heat loss</td><td>100% hernia rate; high risk of evisceration; risk of abdominal compartment syndrome</td></tr>"
  "<tr><td>Silo technique</td><td>“Bogota” bag; 3 L IV bag; suture; drains; bag secured to edges of fascia to contain viscera within “silo”</td><td>Inexpensive; visualization of intra-abdominal contents; minimizes fluid and heat loss</td><td>Risk of evisceration; loss of domain; poor fluid management</td></tr>"
  "<tr><td>Absorbable synthetic mesh</td><td>Polyglactin 910 mesh, suture; mesh placed as bridge between fascial edges</td><td>Absorbable, can apply skin graft once granulation tissue forms over mesh</td><td>100% ventral hernia rate; risk of enterocutaneous fistula and evisceration</td></tr>"
  "<tr><td>Bioprosthetic mesh</td><td>Acellular dermal matrix; mesh placed as bridge between fascial edges</td><td>Incorporates; low risk of infection or extrusion in contaminated settings; can be skin grafted once granulation tissue forms</td><td>Expensive; extremely high ventral hernia rate at 5 years if used in bridging format</td></tr>"
  "<tr><td>Nonabsorbable synthetic mesh</td><td>Polypropylene; polytetrafluoroethylene patch; patch anchored to fascia laterally and serial plication of the patch at the midline progressively medializes the fascial edges</td><td>Extends the life span of the temporary abdominal closure; inexpensive; limits loss of domain</td><td>Fascial trauma; adhesions; enterocutaneous fistula formation; compartment syndrome possible if plication too aggressive</td></tr>"
  "<tr><td>Patch</td><td>Wittmann patch (Starsurgical, Inc., Burlington, WI); two pieces of mesh approximated to lateral fascial edges, two pieces latch onto each other similar to Velcro; mesh is sequentially tightened</td><td>Limits loss of domain; high rate of primary fascial approximation; allows for extended open abdomen</td><td>Requires multiple fascial manipulations; requires special equipment; adhesions can occur to undersurface of mesh</td></tr>"
  "<tr><td>Vacuum pack closure</td><td>Nonadherent sheet placed over bowel, followed by surgical towels, drains, and iodoform-impregnated occlusive dressing; wall suction</td><td>Inexpensive; ability to monitor fluid losses; temperature control</td><td>Poor control of domain; theoretical potential for massive exsanguination. Enterocutaneous fistula formation</td></tr>"
  "<tr><td>Commercial negative pressure system</td><td>V.A.C. Therapy (KCI, San Antonio, TX)</td><td>Plastic-encased sponge designed to be placed in contact with the viscera; prevents adhesions; fluid management; temperature control; minimizes visceral edema; high rate of success with primary fascial reapproximation if used in conjunction with fascial retention sutures</td><td>Theoretical potential for massive exsanguination. Enterocutaneous fistula formation; expensive</td></tr></table>",
  "Operative Techniques Table 1.", [])
for _k, _f, _src, _cap in [
 ("GD1", "desmoid_features", "ASPS in-service rationale", "Desmoid tumor features."),
 ("GD2", "desmoid_associations", "ASPS in-service rationale", "Associations of abdominal wall desmoid tumor."),
 ("GD3", "desmoid_management", "ASPS in-service rationale", "Management of abdominal wall desmoid tumor."),
 ("GD4", "desmoid_genetics", "ASPS in-service rationale", "Mutations associated with desmoid tumor."),
 ("GPR", "prerenal_failure", "ASPS in-service rationale", "Indices of prerenal failure."),
 ("GAK", "aki_risk", "Grabb Ch. 109", "Acute kidney injury after abdominal wall reconstruction."),
 ("GVT", "vte", "Grabb Ch. 109 and Janis Ch. 62", "Venous thromboembolism after abdominal wall reconstruction."),
 ("GCP", "chronic_pain", "Grabb Ch. 109", "Chronic pain after abdominal wall reconstruction."),
 ("GDR", "drains", "Grabb Ch. 109", "Closed suction drain management."),
 ("GNP", "incisional_npwt", "Grabb Ch. 109", "Incisional negative pressure wound therapy."),
 ("GBI", "binder", "Grabb Ch. 109 and Janis Ch. 62", "Abdominal binder after abdominal wall reconstruction."),
 ("GLA", "laplace", "Neligan V4 Ch. 13", "Laplace's law and abdominal wall tension.")]:
    K[_k] = ("a", _gen((_src, _cap), f"Gen_ch109_{_f}.png"), f"Gen_ch109_{_f}.png", [GEN])
K["O11T3"] = ("a", _fig(_O + "Tech Fig 3. Dissection is performed back to the origin of the descending branch of the lateral femoral circumflex trunk.", "OpTech_chP5-11_figT3.png", 300), "OpTech_chP5-11_figT3.png", [])

# ---- new cards (update run): each carries its source sentence, then its figures and tables, most relevant first
def _card(t, keys=(), tags=(), **f):
    c = dict(t=t, **f); tg = list(tags)
    for k in keys:
        col, htm, ident, kt = K[k]
        c[col] = (c[col] + "<br>" if c.get(col) else "") + htm; tg += kt
    if c.get("j"): tg.append(TJ)
    if c.get("m"): tg.append(TM)
    if "[PRS Essentials" in c.get("a", ""): tg.append(TPE)
    if "[Review of PRS" in c.get("a", ""): tg.append(TRP)
    c["tags"] = list(dict.fromkeys(tg)); NEW.append(c)
_ISE = " [ASPS in-service rationale]"
# anatomy and vascular zones
_card("Huger {{c1::Zone II}} is supplied by deep inferior epigastric perforators and three superficial branches of the {{c2::common femoral}} artery.", ["J1", "M3", "G2"],
      x="branches: superficial circumflex, superficial inferior epigastric, external pudendal<br>zone II: below the line between the anterior superior iliac spines, above the pubic symphysis and groin creases",
      j="Zone II: Overlaps inferior aspect of zone I, bordered superiorly by a line connecting the right and left anterior superior iliac crests, and inferiorly by the pubic symphysis and paired groin creases. Supplied by deep inferior epigastric artery (DIEA) perforators, as well as three arteries that originate from the common femoral artery and travel in superficial plane: superficial circumflex femoral artery, superficial inferior epigastric artery, external pudendal artery." + JJ,
      a="Zone 2: region between anterior superior iliac spines bilaterally, pubic symphysis, and groin creases. Perfused by superficial circumflex femoral arteries, external pudendal arteries, and superficial inferior epigastric artery." + PE)
_card("Huger Zone III vascularity can supply the {{c1::entire abdominal wall}} when zones I and II are compromised, as in abdominoplasty.", ["J1", "M3"],
      j="Zone III: Area superior to zone II and lateral to the lateral border of the rectus abdominis. Supplied by both thoracic intercostal perforators originating from T7 to T12, as well as the first lumbar neurovascular pedicle. Robust vascularity in this zone can adequately supply the entire abdominal wall if zone I and II blood supply should become compromised (as in abdominoplasty)." + JJ)
_card("ACNES is a compression neuropathy of the {{c1::anterior sensory nerve branches}} as they emerge through the abdominal wall.", ["NT260", "G1"],
      x="ACNES: anterior cutaneous nerve entrapment syndrome",
      a="The sensory component of the thoracoabdominal nerves travel through the rectus muscle and rectus fascia to innervate the anterior skin. “ACNES syndrome” is a compression neuropathy of the anterior sensory nerve branches as they emerge through the abdominal wall." + NL)
_card("The hallmark of abdominal wall denervation on CT is {{c1::loss of rectus abdominis thickness}} compared with the contralateral side.", ["NT260", "G1"],
      a="The hallmark of abdominal wall denervation is a loss of thickness of the rectus abdominis muscle when compared to the contralateral rectus muscle by CT scan." + NL)
_card("Flank hernias are often hernias of the {{c1::internal oblique and transversus abdominis}} with an intact {{c2::external oblique}}.", ["N24", "N25", "N26", "N27"],
      x="especially when the incision parallels the dermatome lines",
      a="While many believe that denervation of the musculature occurs leading to these defects, a close inspection of CT scans demonstrates that flank hernias are often hernias of the internal oblique and transversus abdominis muscles, with an intact external oblique. This is especially true when the incision parallels the dermatome lines." + NL)
_card("By Laplace's law, tension on the abdominal wall is {{c1::lower::lower/higher}} near the pubic symphysis than near the xiphoid.", ["GLA"],
      x="the radius of the abdominal cylinder decreases from epigastrium to hypogastrium<br>near 0% hernia risk for Pfannenstiel incisions",
      a="Continuing with the concept that the abdomen is a pressurized cylinder, the radius of the cylinder decreases from the epigastrium to the hypogastrium. By Laplace’s law, there is less tension on the abdominal wall near the symphysis pubis than adjacent to the xyphoid. This may in part explain the near 0% hernia risk for Pfannenstiel incisions after Cesarean section." + NL)
_card("Unlike a ventral hernia, rectus diastasis has no palpable {{c1::fascial edge}}.", ["N1", "NV2"],
      m="Diastasis recti: Spreading of the linea alba. Do not confuse with a ventral hernia. There is no palpable fascial edge with rectus diastasis. May be amenable to physical therapy, fascial plication." + MM)
# risk stratification and optimization
_card("Ventral Hernia Working Group grade {{c1::II}} is {{c2::comorbid}}, with risk factors such as smoking, obesity, or diabetes but no contamination.", ["G3", "JB", "G8"],
      j="Grade 2 (comorbid): Includes patients with comorbidities for increased risk of SSOs (smoking, obesity, diabetes, immunosuppression, COPD) but without infection/contamination" + JJ,
      a="VHWG grade 2 hernias were in patients with comorbidities such as smoking." + NL)
_card("Ventral Hernia Working Group grade {{c1::III}} is {{c2::potentially contaminated}}, with prior wound infection, a stoma, or violation of the gastrointestinal tract.", ["G3", "JB", "G8"],
      j="Grade 3 (potentially contaminated): Includes patients with evidence of wound contamination (previous wound infection, presence of a stoma, violation of the gastrointestinal tract)" + JJ,
      a="VHWG grade 3 hernias were in CDC 2 and 3 situations with bacteria present." + NL)
_card("Kanters grades I, II, and III carry surgical site occurrence rates of {{c1::14%}}, {{c2::27%}}, and {{c3::46%}}.", ["G4", "JB"],
      g="Another classification scheme, the Kanters classification, is validated and has predictive value for the risk of SOSs (Figure 109.4)." + G,
      j="Kanters et al published the first validated and predictive grading system, which is a modification of the VHWG grading system (Box 62.1)." + JJ)
_card("The Kanters system moves patients with a prior wound infection from grade {{c1::III}} to grade {{c2::II}}.", ["JB", "G4", "G3"],
      x="number of grades becomes 3<br>clean-contaminated, contaminated and dirty wounds combined into grade III",
      j="Number of grades becomes 3. Patients with prior wound infection move from grade 3 to grade 2. All patients with a clean-contaminated, contaminated, or dirty wound are combined into grade 3." + JJ)
_card("Infection increases the rate of hernia recurrence {{c1::4.3-fold}}.", ["G4", "JB"],
      j="Infection increases rates of hernia recurrence by 4.3-fold" + JJ)
_card("In ventral hernia repair, COPD carries an {{c1::11.5-fold}} increased risk of infection.", ["JB", "G3"],
      j="Comorbidities associated with increased SSO rates: chronic obstructive pulmonary disease (COPD) (11.5-fold increased risk of infection)" + JJ)
_card("Surgical site occurrences rise significantly when the BMI is over {{c1::32}}.", ["JB", "G3"],
      j="Obesity: Significant SSO increase when body mass index (BMI) over 32" + JJ)
_card("After tobacco cessation, tissue perfusion is restored after {{c1::1 hour}}, platelet aggregation falls after {{c2::2 weeks}}, and endothelial dysfunction after {{c3::4 weeks}}.", ["JB", "G3"],
      j="Tobacco cessation restores normal tissue perfusion after 1 hour, reduces platelet aggregation after 2 weeks, and reduces endothelial dysfunction after 4 weeks" + JJ)
_card("Risk factors for chronic pain after abdominal wall reconstruction include preoperative pain, pain at {{c1::1 month}}, younger age, and {{c2::female}} sex.", ["GCP"],
      x="also recurrent hernia repair",
      g="The development of chronic pain (persistent pain 1 year after surgery) is a feared complication after abdominal wall reconstruction. Risk factors for chronic pain development include presence of preoperative pain, presence of pain at 1 month postoperatively, younger age, female sex, and recurrent hernia repair." + G)
# laparotomy closure and suture
_card("A fascial gap over {{c1::12 mm}} at {{c2::30 days}} after laparotomy predicts later incisional hernia.", ["O9F3"],
      a="Over time, as there is some healing that occurs, suture pull-through within the first 30 days after laparotomy leads to “gap formation” between the medial borders of the rectus muscle. In a classic study, 17 of 18 patients with gapping more than 12 mm at day 30 after laparotomy developed an incisional hernia, while only 5% of patients with less than 12 mm of gapping did so." + NL)
_card("Small-bite laparotomy closure pairs 5 to 8 mm bites and travels with a suture length to wound length ratio of {{c1::4:1}}.", ["O9F3"],
      a="A classic level one study demonstrated improved outcomes including decreased SSI and incisional hernia incidence when laparotomies were closed using a suture with 5 to 8 mm bites and 5 to 8 mm travels, as compared to the standard teaching of 1 cm bites and 1 cm travels. The study using “small bites” and a high 4:1 suture length to wound length ratio has been replicated many times and shown to decrease incisional hernia rates by 50%." + NL)
_card("A sutured midline laparotomy regains about {{c1::70%}} of its initial strength {{c2::6 to 9 months}} after repair.", ["O9F3"],
      a="Late incisional hernia formation occurs because even with optimal conditions and an optimal host, a midline laparotomy incision closed only with sutures regains 70% of its initial strength approximately 6 to 9 months after repair." + NL)
_card("Slowly absorbing monofilament is preferred for laparotomy closure because it causes fewer {{c1::chronic draining sinuses}} than permanent suture.", ["N29"],
      x="such as polydioxanone<br>SSI and incisional hernia rates do not differ",
      a="The suture material chosen is typically a slowly absorbing monofilament such as polydioxanone. The reason for this choice is not from an SSI or incisional hernia rate, but rather because there are statistically fewer chronic draining sinuses with slowly absorbing as opposed to permanent sutures." + NL)
_card("For a stiff abdominal wall, onabotulinumtoxin A can be injected preoperatively at {{c1::150 units}} per side.", ["N14"],
      x="stiff wall: rectus separation over 6 to 8 cm",
      a="Preoperative and intraoperative maneuvers must be employed for stiff abdominal walls where the transverse separation of the medial border of the rectus muscle is over 6 to 8 cm. Preoperatively, patients are encouraged to lose weight. Onabotulinumtoxin A (Botox, AbbVie, Lake Bluff, IL) 150 units a side can be injected by interventional radiology." + NL)
_card("Direct hernia repair without mesh is reserved for defects under {{c1::3 cm}} or with easily opposed edges.", ["J4", "G10"],
      x="[MICHIGAN: direct repair under 3 cm; OPERATIVE TECHNIQUES: mesh in defects over 4 cm]",
      m="Direct repair: Reserved for defects under 3 cm or with easily opposable edges. Hernias over 3 cm may be amenable to laparoscopic versus open repair with mesh." + MM,
      a="Primary closure without prosthetic material: Use for defects that are under 3 cm." + PE + "<br>Mesh decreases recurrence rates in all cases and should be used in defects larger than 4 cm." + OT("P5-07"))
# mesh
_card("Absorbable polyglactin mesh gives temporary coverage and support but eventually results in a {{c1::hernia}}.", ["O66T2", "OTB"],
      x="acceptable in contaminated wounds as a temporary solution",
      j="Polyglactin 910 (Vicryl) or polyglycolic acid (Dexon): Absorbable meshed alloplastic material. Provides excellent temporary coverage and support. Eventually result in hernia because of lack of permanence" + JJ,
      m="Polyglactin (Vicryl): Satisfactory in contaminated wounds, but only as a temporary solution, since it is biodegradable" + MM)
_card("Expanded PTFE is not meshed, so it {{c1::encapsulates}} rather than incorporates, and it does not allow egress of {{c2::fluid}}.", ["G8"],
      x="soft, pliable, fewer adhesions, easier removal",
      j="Expanded polytetrafluoroethylene (ePTFE) (Gore-Tex): Nonabsorbable, nonmeshed alloplastic sheet. Allows no fibrous ingrowth (not meshed) and therefore does not incorporate (it encapsulates). Does not allow egress of fluid" + JJ,
      a="PTFE: Advantages: does not incorporate completely into tissues, so easy to remove if needed. Disadvantages: does not allow for fluid egress and can lead to wounds" + PE)
_card("Infected microporous meshes such as expanded PTFE must be {{c1::completely removed}}.", ["G8"],
      a="A problem with these microporous meshes is the wrinkling and encapsulation (as opposed to incorporation) that occurs as a response to implantation. These microporous meshes must be completely removed when they become infected, limiting their current usefulness in AWR." + NL)
_card("With prosthetic mesh as an intraperitoneal underlay, {{c1::omentum}} is interposed between the bowel and the mesh.", ["J4", "G9"],
      j="When using prosthetic mesh as an intraperitoneal underlay, omentum should be interposed between the bowel and the mesh." + JJ)
_card("Intraperitoneal underlay mesh is pressed against the abdominal wall by {{c1::intra-abdominal pressure}}, which offloads tension from the fascia.", ["G9", "J4"],
      g="Intraperitoneal mesh placement enjoys a biomechanical advantage, as intra-abdominal pressure pushes the mesh against the fascia, and allows it to offload tension from the fascia." + G,
      j="Intraperitoneal underlay: Mesh is forced to adhere to the undersurface of the abdominal wall through intra-abdominal pressure (Law of LaPlace)" + JJ)
_card("Exposed biologic mesh can be managed with {{c1::local wound care}} rather than removal.", ["G8"],
      j="Biologic materials resist infection: Thought to be better suited for use in contaminated wounds. Mesh exposure can be managed with local wound care (as opposed to removal)" + JJ)
_card("{{c1::Lightweight}} meshes are prone to central mesh failure, whereas {{c2::heavyweight}} meshes form scar plates that resist infection poorly.", ["G8"],
      g="Lightweight meshes are more prone to central mesh failure, while heavyweight meshes tend to form heavy scar plates that do not resist infection well." + G)
_card("Non-cross-linked biologic meshes are populated by recipient fibroblasts and vessels within {{c1::2 weeks}}, so they resist bacterial inoculation.", ["G8"],
      g="In general, non-cross-linked biologic meshes start to become populated with recipient fibroblasts and blood vessels within 2 weeks of implantation. Therefore, those meshes are able to resist bacterial inoculation with bacteria much better than synthetic meshes." + G)
_card("In the retrorectus space, {{c1::barrier-coated}} mesh is associated with more complications than standard uncoated mesh.", ["G10", "O9T4", "J4"],
      a="The most favored mesh position is in the retrorectus space. The posterior fascia and rectus muscles sandwich the mesh, encouraging a rapid fibrovascular incorporation. Standard uncoated meshes do well in this space, and in fact the use of a barrier coated mesh is associated with increased complications." + NL)
# components separation
_card("In anterior components separation, the internal oblique is not dissected off the {{c1::transversus abdominis}}, to protect the neurovascular bundles.", ["G1", "G5", "M4", "O8T1"],
      g="Innervation to the rectus abdominis muscle originates segmentally from the lower intercostal and lumbar nerves, which travel in the layer between the internal oblique and transversus abdominis muscles." + G,
      a="The IO should not be dissected off of the transversus abdominis muscle to avoid injury to neurovascular bundles" + RP)
_card("Anterior components separation is complete only when the external oblique is elevated off the internal oblique laterally to the {{c1::axillary line}}.", ["O7T1", "G5", "G7"],
      x="anterior, mid, or posterior axillary line, depending on the patient<br>external oblique aponeurotomy alone is not a components separation",
      g="The avascular plane between the external and internal oblique muscles is then entered and dissected from medial to lateral until the posterior axillary line is reached." + G,
      a="Anterior component separation is only complete after the external oblique muscle has been completely elevated off the underlying internal oblique muscle laterally to the level of the anterior axillary, midaxillary, or posterior axillary line, depending on the patient. External oblique aponeurotomy alone does not constitute component separation." + OT("P5-07"))
_card("When a bridged mesh repair is unavoidable, components separation is still done to reduce the {{c1::defect size}}, which lowers recurrence.", ["G12", "J5", "G5"],
      a="Even in cases in which fascial reapproximation is not possible despite component separation, and where a bridged mesh repair is therefore necessary, the defect size should be reduced using component separation, as this has been shown to reduce recurrence rates." + OT("P5-07"))
_card("Transversus abdominis release starts {{c1::superiorly::superiorly/inferiorly}}, where the transversus abdominis has the most muscle fibers.", ["O7T3", "O8T4", "J3"],
      a="When performing a posterior component separation/TAR, start as superiorly as possible (where the transversus abdominis has the most muscle fibers and is easier to identify) and proceed inferiorly." + OT("P5-07"))
_card("In retrorectus dissection, the fatty layer is lifted with the rectus, leaving the posterior sheath, to protect the {{c1::deep inferior epigastric}} vessels.", ["O7T3", "J3", "O9T3"],
      a="When dissecting the retrorectus space, the fatty layer should be elevated with the rectus muscle, leaving behind the white posterior rectus sheath. This is very important to protect the deep inferior epigastric vessels from iatrogenic injury." + OT("P5-07"))
# soft tissue and flaps
_card("Abdominal wall tissue expanders are usually placed {{c1::subcutaneously}} on both sides of the defect.", ["N34", "N33", "N35"],
      x="submuscular placement can thin and attenuate the musculofascial layer",
      g="Tissue expanders are usually placed subcutaneously on both sides of the defect. Some surgeons have advocated placing tissue expanders in the submuscular plane, but such techniques may cause thinning and attenuation of the musculofascial layer." + G)
_card("When a pedicled thigh flap cannot reach the abdominal defect, its pedicle is passed under the {{c1::rectus femoris}} or the flap is converted to a {{c2::free flap}}.", ["O11T4", "O10T4", "F2", "F1", "O11T6", "FT1"],
      x="recipient vessels: deep epigastric or internal mammary",
      g="If these thigh-based flaps are unable to reach their recipient site without undue tension, the pedicle can be transposed under the rectus femoris muscle, or they can be converted to microsurgical free flaps, with the deep epigastric vessels and internal mammary vessels being excellent recipient options." + G,
      j="Regional flap (rectus femoris, tensor fascia lata, anterolateral thigh): If unable to reach epigastrium, tunnel under rectus femoris, or transfer as free flap" + JJ,
      a="The shortest path for a lateral thigh flap to the lower abdomen is subrectus femoris, subsartorius, and then subcutaneous." + OT("P5-11"))
_card("For a full-thickness abdominal defect, the {{c1::fascia lata}} of a thigh flap can reconstruct the abdominal fascia.", ["N32", "O10T3", "O11T5"],
      x="usually in addition to mesh reinforcement",
      g="Large fasciocutaneous flaps from the thigh can be especially useful when there is a full-thickness defect including skin and fascia. In those cases, the fascia lata included in the flap can be used to reconstruct the abdominal fascia." + G,
      j="Fascia of anterolateral thigh flap can be used for fascial repair (usually in addition to mesh reinforcement)" + JJ)
_card("Passing a pedicled rectus femoris flap deep to the {{c1::sartorius}} gives about {{c2::5 cm}} of additional advancement.", ["O10T2", "O10F1", "O10T1"],
      a="The sartorius muscle will be found obliquely crossing over the muscle. The main pedicle enters the rectus femoris muscle on its deep and lateral surface at the level of the sartorius. Passing the flap deep to the sartorius will allow for approximately 5 cm of additional advancement." + OT("P5-10"))
_card("An abdominal binder after abdominal wall reconstruction {{c1::has not::has/has not}} been shown to lower seroma or recurrence rates.", ["GBI"],
      x="provides comfort and reduces postoperative pain",
      g="Other interventions that have been shown to reduce postoperative pain include the use of abdominal binders." + G,
      j="Abdominal binder to provide comfort. Not shown to lower seroma or recurrence rates" + JJ)
# open abdomen and staged repair
_card("When a skin graft covers granulating viscera, formal abdominal wall reconstruction follows {{c1::6 to 12 months}} later.", ["O66T2", "O66F3", "N3", "N11"],
      a="Stage 3: formal hernia repair and abdominal wall reconstruction after the wound has settled. Generally performed 6 to 12 months after skin graft closure" + RP +
        "<br>In situations where delayed primary abdominal closure cannot be obtained, a bridged biologic or synthetic absorbable mesh repair is performed, followed by skin grafting over the mesh once granulation tissue has formed. This controlled ventral hernia is then repaired 6 to 12 months later." + OT("P8-66"))
_card("In staged closure of the open abdomen, the granulating wound is skin grafted after {{c1::2 to 3 weeks}} of negative pressure therapy.", ["O66T3", "O66T2", "OTB"],
      x="when the granulation scar is strong enough to prevent evisceration",
      a="Stage 1: temporary fascia closure (e.g., Vicryl mesh) and VAC therapy. Stage 2: skin grafting of the granulating abdominal wound. Generally performed after 2 to 3 weeks of VAC therapy, when the granulation scar is strong enough to prevent evisceration" + RP)
_card("Delayed primary fascial closure of an open abdomen is most often possible within {{c1::8 days}}.", ["O66T1", "O66T3", "OTB", "O66F3", "O66F4"],
      x="bowel adheres to the abdominal wall within 7 to 10 days",
      a="Delayed primary closure of the abdominal wall is most possible if performed within 8 days of initial open abdomen." + OT("P8-66") +
        "<br>The authors describe that within 7 to 10 days, the bowel would adhere to the abdominal wall, preventing primary reapproximation." + OT("P8-66"))
_card("Normal intra-abdominal pressure is {{c1::0 to 5 mm Hg}} and is measured as {{c2::bladder}} pressure.", ["OTB", "O66T3"],
      a="Normal intra-abdominal pressure is 0 to 5 mm Hg and can easily be quantified by measuring bladder pressure." + OT("P8-66"))
_card("With eviscerated bowel, {{c1::wet-to-dry}} or other debriding dressings are not placed on the bowel.", ["O66T3", "O66T2"],
      m="Evisceration principles: Delay definitive closure until wound decontaminated. Avoid wet-dry or other debriding dressings on bowel. Vacuum assist devices effective for swelling (not used in grossly contaminated, infected, or malignant wounds)" + MM)
_card("Enterocutaneous fistula management is tube drainage and grafting, with closure after {{c1::3 to 6 months}}.", ["N30", "N31"],
      m="Fistula management: Tube drainage, grafting, closure after 3 to 6 months" + MM)
# congenital
_card("Congenital umbilical hernia repair is delayed until {{c1::4 to 5 years}} of age because many resolve spontaneously.", ["O65F1"],
      m="Congenital umbilical/inguinal hernias: Most pediatric surgeons recommend repair of inguinal hernia. Delay repair of congenital umbilical hernias until 4 to 5 years of age with conservative observation, as many resolve spontaneously" + MM)
_card("{{c1::Beckwith-Wiedemann}} syndrome combines omphalocele with {{c2::macroglossia}} and gigantism.", ["O65F1"],
      x="chromosome 11<br>hemihypertrophy, increased cancer risk",
      m="Beckwith-Wiedemann syndrome: Sporadic syndrome related to mutations on chromosome 11, characterized by increased tissue growth (large features: tongue, gigantism, hemihypertrophy), increased cancer risk, and midline abdominal defects. Diastasis recti, umbilical hernia, or omphalocele may occur" + MM,
      a="Omphalocele is associated with multiple different syndromes including Beckwith-Wiedemann (omphalocele, macroglossia, and gigantism), and trisomy 13, 18, and 21." + OT("P8-65"))
_card("The gastroschisis defect is usually under {{c1::4 cm}} and lies more commonly to the {{c2::right::right/left}} of midline.", ["O65F1", "O65T1", "O65T2"],
      x="omphalocele: defect over 4 cm, covered by a membrane of peritoneum",
      a="Gastroschisis is the most common congenital abdominal wall defect in the newborn period. The abdominal wall defect is usually less than 4 cm in diameter and is more commonly located to the right of midline." + OT("P8-65"))
_card("Pentalogy of Cantrell combines ectopia cordis, {{c1::omphalocele}}, sternal cleft, anterior {{c2::diaphragmatic hernia}}, and an intracardiac defect.", ["NV3", "O65F1"],
      a="Pentalogy of Cantrell is a rare constellation of ectopia cordis, omphalocele, sternal cleft, anterior diaphragmatic hernia, and intracardiac defect." + OT("P8-65"))
# ---- additive source sentences on existing notes (no Text change; Extra only gains discrepancy lines)
def _add(guid, why=None, tags=(), **adds):
    d = UPD.setdefault(guid, {}); a = d.setdefault("add", {})
    for k, v in adds.items(): a[k] = (a[k] + "<br>" if a.get(k) else "") + v
    tg = list(tags)
    if "j" in adds: tg.append(TJ)
    if "m" in adds: tg.append(TM)
    if "[PRS Essentials" in adds.get("a", ""): tg.append(TPE)
    if "[Review of PRS" in adds.get("a", ""): tg.append(TRP)
    if tg: d["tags_add"] = list(dict.fromkeys(d.get("tags_add", []) + tg))
    if why: d["why"] = (d["why"] + " | " if d.get("why") else "") + why
_add("nx@aY=dQ:U", a="Sutures alone are insufficient for the repair of midline incisional hernias with level one evidence in a randomized clinical trial of a 42% hernia rate for sutures as opposed to 24% for spanning mesh for hernias up to 6 cm in width at 3 years. In the same study, additional follow-up at 10 years documented a 63% recurrence rate for sutures, while bridging mesh failed 32% for those patients." + NL)
_add("mEH7DXrl30",
     j="Obesity: Risk of recurrence increases 10% for every unit increase in BMI. Risk of recurrence becomes prohibitive with BMI of 42 or more" + JJ,
     a="Body mass index should be 42 or less, and preferably less than 40." + OT("P5-07"))
_add("4Lv2glDee5", j="Poor nutrition: Preoperative serum albumin levels under 2.0 leads to 10-fold increase in infection. Low serum albumin is the most powerful predictor of 30-day postoperative mortality (cut-off is 3.25 g/dL)" + JJ)
_add("AvNiEoh2Oh", j="Iatrogenic: Failure of laparotomy incisions (in absence of other risk factors, incidence of primary failure rates of laparotomy incisions is 11%)" + JJ,
     a="Between 11% and 23% of laparotomy closures develop an incisional hernia and up to 40% hernia rates are documented in high-risk individuals such as the morbidly obese or abdominal aortic aneurysm patients." + NL)
_add("vMBgyFVhuc", x="[GRABB: usually 5 cm; JANIS: at least 3 to 5 cm]",
     j="Regardless of mesh position, need at least 3 to 5 cm of overlap between material and fascia" + JJ,
     m="Hernias over 3 cm may be amenable to laparoscopic versus open repair with mesh. Allow additional 3 cm of overlap of mesh and posterior rectus sheath." + MM,
     why="Extra: discrepancy line only (Grabb 5 cm, Janis 3 to 5 cm)")
_add("zChvrzEtwl", x="[JANIS: 2 cm per side; REVIEW OF PRS: 2 to 3 cm]",
     j="Advancement for each hemi-abdomen (add 2 cm per side if separation of rectus abdominis muscle from posterior rectus sheath is also performed)" + JJ,
     a="The posterior rectus sheath can also be incised internally (preferably at a site distant from the location of the anterior release) to allow for an extra 2 to 3 cm of advancement" + RP,
     why="Extra: discrepancy line only (in-service 1 to 2 cm on the stem, Janis 2 cm, Review of PRS 2 to 3 cm); same order of magnitude, no review flag")
_add("Rm0UH/zAiJ", a="Abdominal compartment syndrome is defined as a sustained bladder pressure of 20 mmHg or greater with dysfunction of 1 or more organ systems OR a sustained bladder pressure of greater than 25 mmHg without organ dysfunction." + OT("P8-66"))
_add("IJ2i92Fch3", a="Biologic mesh is useful in cases of fascial defects, or inadequate fascia for direct supported closure (e.g., bridging defects) or in contaminated cases. The most likely complication from use of biologic mesh is abdominal bulge" + RP)
_add("5FV2cgjrsZ", a="The arcuate line, located 3 to 6 cm below the umbilicus, delineates the point below which the posterior rectus sheath is absent and is composed of the transversalis fascia and peritoneum." + OT("P5-08"))
_add("IzxaYSEYfb", a="Innervation is via subcostal nerves (from T12) and thoracoabdominal nerves from T7 to T11. These ventral primary rami branches travel between the internal oblique and transverse abdominal muscles. This is the target for the TAP (transverse abdominis plane) block that is used to anesthetize the abdominal wall in select procedures." + OT("P5-11"))
_add("bYrTPJlmff", g="Risk factors for kidney injury include higher baseline serum creatinine, diabetes mellitus, hypertension, American Society of Anesthesiologists score greater than 2, and longer operative time." + G)
_add("aDcoVTy6Hq", g="Several factors place patients undergoing abdominal wall reconstruction at high risk of venous thromboembolism: immobility, increased intra-abdominal pressure, and venous stasis." + G)
_add("VactkpINe5", g="Risk factors for chronic pain development include presence of preoperative pain, presence of pain at 1 month postoperatively, younger age, female sex, and recurrent hernia repair." + G)
_add("ay5HnP/Ta7", a="Omphalocele is the second most common abdominal wall defect. This is characterized by a large defect, greater than 4 cm, and is covered by a membrane of peritoneum. This can contain intestines, as well as liver, spleen, and gonads." + OT("P8-65"))
_add("15m3owOplX", a="Maternal serum and amniotic fluid demonstrates elevated alpha fetoprotein (AFP). Amniotic fluid demonstrates elevated acetylcholinesterase. There is a higher specificity of elevated AFP for gastroschisis compared to omphalocele." + OT("P8-65"))
_add("u3dGr8H2u8", a="Gastroschisis defects placed in a silo bag can typically be reduced over 24 to 72 hours." + OT("P8-65"))
_add("vDkfwoGrrC", a="Unlike gastroschisis, omphalocele has a high rate of associated anomalies, including chromosomal abnormalities and cardiac defects." + OT("P8-65"))
_add("OcILdA+qnN", a="Gastroschisis presents with a defect in the abdominal wall without a membrane covering the extruded intestines." + OT("P8-65"))

# ---- figures and tables for every existing note of the chapter, most relevant first
_ARC = ["O66F2", "O11F1", "RP5", "NT255", "G1"]; _MUS = ["NT253", "NT254", "G1", "O9F1"]; _NRV = ["G1", "NT260", "O7T3", "J3"]
_RISK = ["G3", "JB", "G4", "G8"]; _OPT = ["JB", "G3"]; _SSO = ["G4", "G3"]; _ETI = ["N4", "O9F2"]; _CLOSE = ["O9F3"]
_TAR = ["J3", "O7T3", "O8T4", "G10"]; _MP = ["G8"]; _ACS = ["OTB", "O66T3"]
ASSIGN = {
 # layers, sheath, arcuate line
 "IO%ofi0;Tk": _ARC, "nI)SnIFQ{E": _ARC, "hUGGV1nMHz": _ARC, "kDEMes6A/x": _ARC, "5FV2cgjrsZ": _ARC, "BXAFq/h0wR": _ARC, "Z0gcke+r56": ["O66F2", "RP5", "NT255", "G1"],
 "+vED8iu4gJ": ["G1", "O9F1", "O11F1", "NT254"], "OxWf+0qlem": ["NT253", "G1", "O9F1", "NT255"], "7B6nsPeKiu": ["NT252", "O11F1", "GPTS"],
 # muscles
 "BlswD7_F!D": _MUS, "6[/)rC7nt": _MUS, "umIqDT1DNY": _MUS, "V5GQZh9uBY": _MUS, "Bv8GS9hImL": _MUS, "y46ZzbeCpM": _MUS,
 # nerves
 "KLOui]xU@B": _NRV, "cH!k8?Z^,R": _NRV, "JtA+]MA9#S": _NRV, "Hv1MEFzOmX": _NRV, "Famyuolk7P": _NRV, "Rm4WfS22b/": ["NT260", "G1"], "IzxaYSEYfb": ["G1", "NT260", "O11F1"],
 # vessels and Huger zones
 "A;.dVfN1[%": ["NT258", "NT259", "M3", "G1"], "P6OS6:iu&*": ["NT256", "O66F2", "NT258", "G1"], "i}pmO^,~#:": ["NT258", "M3", "G1"], "r2aKF9IG5/": ["M3", "NT258", "NT256", "G1"],
 "y1KJJ/X7qo": ["M3", "NT258"], "srR7zfNBiO": ["G2", "J1"], "4u65w4Nwxe": ["G2", "J1"], "f6Y+llsGhd": ["J1", "M3", "G2"], "E5XW11WovT": ["J1", "M3", "G2"],
 # hernia, bulge, diastasis
 "Bex>><8&eD": ["N17"], "zpz~(CC,WG": ["N17", "G1"], "h^5vRZSiZb": ["O9F2", "O66F4"], "FQaK0rqEPa": ["O9F2", "N17"], "tuGEI[F,A6": ["N1", "NV2"], "cq)f|7xS=*": ["N1", "NV2"],
 # etiology, incarceration, laparotomy closure
 "JFW4fqBsAk": _ETI, "NI*Rv<k2ca": _ETI, "e&Q1d=E}1D": _ETI, "DdAG.7t9.Q": _ETI, "m<0nJ0QsL>": _ETI, "TRn5Yxpvv2": _ETI, "AvNiEoh2Oh": _ETI, "p%c.P$27;c": _ETI,
 "QzLjChXJR9": ["O9F2", "N4"], "j0[kS=M4p[": ["O9F2", "N4"], "k:UFV/juKO": ["O9F2", "N4"],
 "Or7c_X,9Nw": _CLOSE, "4EiVk2fa8F": _CLOSE, "nJhvTG5NSs": _CLOSE, "l._LABj}|2": ["G10", "G11"],
 # risk stratification, complications, optimization
 "VhAhigBhtn": ["G4", "JB"], "WyRZAZbiJx": ["G4", "N30", "JB"], "5/TTiJKhPk": _RISK, "nAuhas4pUE": _RISK, "s8Q=qens4i": _RISK, "I`}z.X|hnF": _RISK, "TuiIVWAGhk": ["G4", "JB", "G3"],
 "+DKfLksdcf": _OPT, "ZxeIX0UDjk": _OPT, "mEH7DXrl30": _OPT, "uOscNNf7UM": _OPT, "EGek4fzGD7": _OPT, "baOVGQx2Lo": _OPT, "DnLuDXu6nk": _OPT,
 "4Lv2glDee5": _SSO, "/PalfHUo/m": _SSO, "BlgGy0QHIw": _SSO, "JpUyTQ5rt2": _SSO, "sZMhb55OfF": _SSO, "Fu7w4OgYmf": _SSO,
 "RZcXN5L4+v": ["G3", "JB"], "aDcoVTy6Hq": ["GVT"], "VactkpINe5": ["GCP"], "bYrTPJlmff": ["GAK"], "xpB7MTodKM": ["GPR"], "TIoGXVyECw": _ACS, "Rm0UH/zAiJ": _ACS, "6o6lD+qhy/": ["O9F3", "N20", "N21"],
 # anterior components separation
 "kAmU2LPefp": ["G5", "M4", "O8T1", "O7T1"], "+wHwTmLzgg": ["G5", "O7T1", "O8T1", "M4"], "QXE1SEC323": ["G5", "M4", "O7T1"], "MOnTsW8m/O": ["N16", "G5", "G2", "O8T1"],
 "Pzfgfz0e5s": ["G6", "G7", "J2", "O8T3", "O9T2", "N9", "N10", "O8T2", "O7T2"], "ieBFyXpT4d": ["G5", "M4"], "zChvrzEtwl": ["RP6", "G5", "M4"], "fbr6b4TFWr": ["J3", "G5", "O8T4"],
 "HHB7KvaGmC": ["G5", "M4"], "ebXG/QoJ1P": ["O65F1", "G5"],
 # posterior components separation
 "Wi7p3ol1Fh": _TAR, "qYiwnpOdl2": ["J3", "O7T3", "O8T4"], "JbFaW8AGJQ": _TAR, "OIzZTO9gR3": _TAR, "r2yYQuKNGO": _TAR,
 # mesh position and fixation
 "nx@aY=dQ:U": ["G10", "J4", "G12"], "k$)[?Gc{Xp": ["G9", "G10"], "qu@{XXun8S": ["G9", "J4"], "LOYIYAdQ=;": ["G11", "J4"], "o2L/XHg@iQ": ["G10", "J4", "O9T4", "N6"],
 "N=6.lwAr$S": ["J4", "G9", "G10"], "eIUulW#Pw|": ["G9", "J4"], "XeCTV/RPI3": ["G9", "J4"], "ApaV1oqbI/": ["G10", "J4", "O9T4", "N6", "N7", "N8"], "rIBMbSNZdP": ["G11", "J4"],
 "Vo2vKaZXY3": ["J5"], "EMrfYUCyZp": ["G12", "J5", "O9F3"], "UWybFO8Tyr": ["G10", "J4"], "vMBgyFVhuc": ["J4", "G9", "G10"], "lkSqtVnQ1c": ["G9", "G10", "N8"], "J55WEr2LNY": ["G9"],
 "DzPGg30esI": ["G10", "J4"], "zVrk1bIMRr": ["G10", "G9", "J4"], "uUjnnU9/1t": ["G10", "O9T4", "J4"], "sDt4yInJkG": ["G12", "J5", "G8"], "YN6x40AwxN": ["G10", "G2"],
 # mesh types and properties
 "E0zHMG:I7o": _MP, "QqFw0=IX&r": _MP, "K`WS1>$^Qg": _MP, "KepzaJZbLu": _MP, "+Cv4J7n191": _MP, "LhK5nNtptI": _MP, "lz6Q0znYxI": _MP, "l8iiE4Gya+": _MP,
 "ZPGj6wzcWC": _MP, "R6kBgYrFOm": _MP, "UnU2VsFxXA": _MP, "CbgU+x49LF": _MP, "FTzKfItqCv": _MP, "IJ2i92Fch3": ["G8", "J5"],
 # skin, soft tissue, flaps, staging
 "iV+PUaDK8l": ["G2", "G6", "N16"], "EYsD7z10rY": ["G2", "N16"], "ANXaHzZVck": ["J120"], "aOgVX05lg3": ["GPTS"], "2EY2fIuzPc": ["GDR"], "bIU9FTyxP4": ["GNP"],
 "q+KXxDgV4L": ["N32", "O11F2", "O10F1", "O10T3", "FT3", "FT2", "FT1", "O11T5", "O11T3", "O11F3", "O11F4"], "j5|Cl4Cx&Z": ["FT1", "FT2", "FT3", "O11F2", "N34"],
 "BZWXiYRVxd": ["O66T2", "O66F3", "N11", "OTB"],
 # desmoid and congenital defects
 "SrE5CdzGHp": ["GD1"], "AyzNQ5abCO": ["GD2"], "s+/wBMGXIJ": ["GD3"], "WP7tzZJg9J": ["GD4"],
 "OcILdA+qnN": ["O65F1", "O65T1"], "ay5HnP/Ta7": ["O65F1", "NV3"], "vDkfwoGrrC": ["O65F1"], "15m3owOplX": ["O65F1"], "u3dGr8H2u8": ["O65T1", "O65F1"],
}
# notes created as NEW in the 2026-10-05 run: their additions go on the NEW card, not into UPD (two rows for one GUID would drop one of them)
_gm = _json.load(open(f"{upd.PLANS}/ch109_guids.json")); _newg = {_gm[upd.norm(c["t"])]: c for c in NEW if upd.norm(c["t"]) in _gm}
for _g in [g for g in UPD if g in _newg]:
    _d = UPD.pop(_g); _c = _newg[_g]
    assert not _d.get("set") and not _d.get("sub"), _g
    for _k, _v in _d.get("add", {}).items(): _c[_k] = (_c[_k] + "<br>" if _c.get(_k) else "") + _v
    _c["tags"] = list(dict.fromkeys(_c.get("tags", []) + _d.get("tags_add", [])))
figrun.apply(109, NEW, UPD, K, ASSIGN)

FIGSCOPE = ["grabb 109", "janis 62", "neligan V4-13", "flaps 18", "optech P5-07", "optech P5-08", "optech P5-09", "optech P5-10", "optech P5-11", "optech P8-65", "optech P8-66",
            "netter 252", "netter 253", "netter 254", "netter 255", "netter 256", "netter 258", "netter 259", "netter 260"]
FIGUSED = {"grabb9:109:109.1": "109.1.png", "grabb9:109:109.9": "109.9.png", "grabb9:109:109.10": "109.10.png", "grabb9:109:109.11": "109.11.png"}
FIGSKIP = {
 "neligan5_4:V4-13:13.2": "clinical photograph of an open abdominal wound after infected mesh removal, a case course with no sign, marking or step",
 "neligan5_4:V4-13:13.5": "intraoperative case photograph of midline excision and skin flap elevation, no sign, marking or step",
 "neligan5_4:V4-13:13.12": "postoperative result photograph after restoration of domain",
 "neligan5_4:V4-13:13.13": "preoperative case photograph of a wide incisional hernia; its measured finding is the CT of Figure 13.14, which is placed",
 "neligan5_4:V4-13:13.15": "one-year postoperative result photograph",
 "neligan5_4:V4-13:13.18": "one-year postoperative result photograph after posterior component release",
 "neligan5_4:V4-13:13.23": "six-month postoperative result photograph",
 "neligan5_4:V4-13:13.28": "preoperative and two-year postoperative result photographs",
 "optech3:P5-08:1": "case series photographs of one patient's abdominal wall reconstruction, result only",
 "optech3:P5-08:2": "case series photographs of one patient's hernia repair, result only",
 "optech3:P5-08:3": "case series photographs of pelvic reconstruction and donor-site management, result only",
 "optech3:P5-09:T1": "photograph of a midline laparotomy incision with division of the hernia sac, an approach with no sign or measurement",
 "optech3:P5-09:T5": "caption only: the image is absent from the PDF page (redundant soft tissue and pumpkin-teeth umbilicoplasty)",
 "optech3:P5-10:2": "clinical photographs of abdominal wall defects of various etiologies, no sign or step",
 "optech3:P5-10:3": "CT angiogram cross-section of the thigh with no measurement or sign",
 "optech3:P5-10:4": "preoperative and postoperative result photographs of two patients",
 "optech3:P5-11:T1": "intraoperative photograph of Allis clamps marking estimated ALT perforator sites, a harvest step with no anatomic label",
 "optech3:P5-11:T2": "intraoperative photograph of an extra septocutaneous perforator on the vastus lateralis, a variant seen in one case",
 "optech3:P8-66:1": "clinical photographs of four open-abdomen scenarios, no sign or step",
}
TBLSCOPE = [s for s in FIGSCOPE if not s.startswith("netter")]
TBLSKIP = {}
TBLUSED = {}
NOTES += [
 "Run 2026-10-08 under Card Instructions v15: update run (new cards from every resource) combined with the figure rerun, by the user's choice. Text and Extra of existing notes are unchanged except one new discrepancy line in Extra (zChvrzEtwl) and the 6.2% stem correction on sDt4yInJkG; mEH7DXrl30 and vMBgyFVhuc already carried their Grabb and Janis discrepancy lines from the earlier run, so none was added.",
 "Operative Techniques P8-65 (Gastroschisis and Omphalocele) was in no chapter's scope; it is added to this chapter's scope in figures/chapter_scopes.json and all three of its figures are placed.",
 "Single figures from outside the scope are placed where they show a card's fact: Grabb Fig 1.2 (progressive tension sutures), Janis Fig 120.10 (fleur-de-lis), Review of PRS Figs 12.5 and 12.6, Neligan V2 Fig 28.15 (diastasis plication), Neligan V3 Fig 32.1 (pentalogy of Cantrell), Michigan Figs 49-3 and 49-4. Michigan ch49, Review of PRS ch12 and PRS Essentials ch13 remain in chapter 108's scope.",
 "Review of PRS Figure 12.6 gives unilateral advancement of 4, 8 and 3 cm plus 2 cm with posterior sheath release, which differs from Grabb's 5, 10 and 3 cm on QXE1SEC323; per section 7.0 rule 5 it is not placed on QXE1SEC323 or ieBFyXpT4d, only on zChvrzEtwl (the +2 cm release).",
 "ieBFyXpT4d (least advancement subxiphoid and subcostal, in-service and Review of PRS) and Grabb's numbers (3 cm suprapubic is the smallest) disagree on which region gains least; left as it is, since the in-service keyed answer is subcostal.",
 "Michigan ch49 calls gastroschisis a midline umbilical defect; the in-service rationale (OcILdA+qnN) and Operative Techniques P8-65 call it paraumbilical, more commonly right of midline. The new gastroschisis card follows Operative Techniques; Michigan's sentence was not used.",
 "Janis and PRS Essentials name the Huger zone II branch the superficial circumflex femoral artery; Michigan Figure 49-3 labels it the superficial circumflex iliac artery. The new zone II card clozes only the common femoral origin and leaves the branch name in Extra without the femoral or iliac qualifier.",
 "Janis Box 62.1 prints 'Diabeted mellitus'; it is typed as 'Diabetes mellitus' on the recreated table.",
 "Flaps Table 18.1 lists thigh-based pedicled flaps for epigastric defects; j5|Cl4Cx&Z says the upper abdomen is limited to local tissue and the latissimus. The table is attached and the card is unchanged.",
 "Twelve generated diagrams (tag Generated.Figure::Abdominal.Wall) carry cards no textbook figure fits: four desmoid cards, prerenal indices, AKI, VTE, chronic pain (two cards), drains, incisional NPWT, abdominal binder, and Laplace's law. Every label is copied from the card's own source sentence.",
 "No textbook figure shows a thinned rectus on CT (denervation card) or ACNES; those two cards carry Netter plate 260 and Figure 109.1 at topic level. A published CT figure would be tier 2 and cannot be downloaded from this shell.",
 "Optimization cards (BMI, tobacco, glucose, albumin, antibiotics, skin preparation) carry the VHWG and Kanters risk figures as the wider topic; no textbook has a figure of these thresholds.",
 "No cross-tag namespace exists for Neligan, Operative Techniques, Flaps or Netter, so their figures carry no cross-tag, as in the chapter 6 rerun.",
 "Operative Techniques figures are indexed one to two pages early; they were cropped from the pages where the images sit (for example P5-07 Tech Fig 1 on PDF page 3771).",
 "Flaps Figure 18.2 panel D has a corrupted strip at its lower edge in the PDF itself.",
 "Neligan V4 Figures 13.19 (explanted infected umbilical hernia mesh, a case photograph) and 13.22 (pumpkin-teeth neo-umbilicus closure) are missing from the figure index, so the build does not track them. Neither is placed: 13.19 shows no sign or step, and no chapter 109 card tests umbilical reconstruction.",
 "sDt4yInJkG (created 2026-10-05): stem corrected from 6% to 6.2%, the value printed in its own in-service rationale (section 0.1, numbers are not rounded).",
 "Seven notes created by the 2026-10-05 run (OcILdA+qnN, ay5HnP/Ta7, vDkfwoGrrC, 15m3owOplX, u3dGr8H2u8, zChvrzEtwl, IJ2i92Fch3) receive their added source sentences and Extra discrepancy line on the plan card itself rather than through UPD.",
]
