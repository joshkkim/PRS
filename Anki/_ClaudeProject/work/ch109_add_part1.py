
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
