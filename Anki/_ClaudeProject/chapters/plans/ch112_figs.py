# Figure library for chapter 112 (lymphedema). key -> (column, html, identity file, extra tags)
import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
def _f(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
TJ = upd.tag("janis", 69); TM = upd.tag("michigan", 15); TPE = upd.tag("prs", 26); TRP = upd.tag("review", 14)
T70 = "!!PSU::Resources::Grabbs.Smith::Part.VI::(070)_" + upd.title_us("Management of Breast Cancer–Related Lymphedema")
K = {}
def g(k, cap, n, w=450): K[k] = ("g", _f(f"Figure {n}. {cap}", f"GrabbSmith9_ch112_fig{n}.png" if n.startswith("112") else f"GrabbSmith9_ch070_fig{n}.png", w),
                                f"GrabbSmith9_ch112_fig{n}.png" if n.startswith("112") else f"GrabbSmith9_ch070_fig{n}.png", [] if n.startswith("112") else [T70])
g("G1", "Primary lymphedema of the left lower extremity, first symptoms at age 11, volume difference of 55%.", "112.1", 350)
g("G2", "Secondary lymphedema, 12-year history of breast cancer-related lymphedema of the right upper extremity, volume difference of 37%.", "112.2", 500)
g("G3", "Lymphedema classification based on patent lymphatics and obstruction on indocyanine lymphography. A. Stage 1: many patent vessels, minimal patchy dermal backflow. B. Stage 2: moderate number, segmental backflow. C. Stage 3: few patent vessels, extensive backflow. D. Stage 4: no patent vessels, severe backflow involving the entire arm and dorsum of the hand.", "112.3", 450)
g("G4", "Power-assisted liposuction for debulking of excess fibroadipose tissue, before and 1 year after removal of 1.7 L.", "112.4", 400)
g("G5", "Lymphovenous anastomosis. A. End-to-end anastomosis with 12-0 nylon at the midanterior lower leg. B. Patency confirmed with intraoperative ICG lymphography (blue arrow, vein; yellow arrow, lymphatic).", "112.5", 350)
g("G6", "Harvested omental flap of 35 g with seven lymph nodes along the gastroepiploic vessels.", "112.6", 450)
g("G7", "Immediate lymphatic reconstruction. A. Arm lymphatics intussuscepted into a vein after ALND. B. ICG lymphography confirms patency.", "112.7", 500)
g("G8", "Multidisciplinary approach for the prevention and treatment of lymphedema.", "112.8", 500)
g("G9", "Lymphatic surgery management algorithm.", "112.9", 500)
g("G10", "Placement of lymph node transplants in the distal extremity: medial sural recipient vessels dissected for 6 cm and the medial head of gastrocnemius over them resected.", "112.10", 400)
g("G11", "Omental lymph node transplant inset in a flow-through configuration to the medial sural vessels and lesser saphenous vein.", "112.11", 500)
g("G70_1", "Lymphatic vessel changes: normal type (step 0), ectasia type (step 1), contraction type (step 2), and sclerosis type (step 3).", "70.1", 450)
g("G70_2", "Lymphedema classification on indocyanine lymphography, MD Anderson stages 1 to 4.", "70.2", 450)
g("G70_3", "In-clinic ICG lymphangiogram. A. Toe web space injection with linear pattern. B. Linear channels in the ankle and leg. C. Stardust dermal backflow in the upper calf.", "70.3", 500)
g("G70_4", "LYMPHA. A. Telescopic anastomosis of lymphatic channels into a branch of the axillary vein at axillary dissection. B. Two lymphatics into two branches of one vein, with blue dye in the vein showing patency.", "70.4", 500)
g("G70_5", "Lymphovenous anastomosis. A. ICG-mapped incision over the lymphatic and end-to-end drawing. B. End-to-side. C. Fluorescent confirmation of patency. D. Telescoping of three lymphatics into a vein.", "70.5", 450)
g("G70_6", "Supraclavicular VLNT: incision 2 cm above the clavicle, nodes on the transverse cervical artery and vein, omohyoid divided, and inset to the posterior tibial vessels.", "70.6", 450)
g("G70_7", "Inguinal VLNT: marking with reverse mapping, nodes on the superficial circumflex pedicle, and inset at the wrist on the radial vessels.", "70.7", 500)
g("G70_8", "Charles procedure: direct excision and skin grafting of the foot, calf, and thigh.", "70.8", 400)

def j(k, cap, n, file, w=450): K[k] = ("j", _f(f"Figure {n}. {cap}", file, w), file, [TJ])
j("J1", "Pathophysiology of lymphedema.", "69.1", "Janis_ch069_fig69.1.png", 250)
j("J2", "Microvascular lymph node transfer.", "69.2", "Janis_ch069_fig69.2.png")
j("J3", "Lymphovenous shunt: anastomosis of distal subdermal lymphatic vessels and adjacent venules (less than 0.8 mm).", "69.3", "Janis_ch069_fig69.3.png")
j("J4", "Barcelona lymphedema algorithm for surgical treatment of lymphedema.", "69.4", "Janis_ch069_fig69.4.png")
def a(k, cap, file, w=450, tags=()): K[k] = ("a", _f(cap, file, w), file, list(tags))
a("P1", "PRS Essentials Figure 1. Finger pressure produces pitting edema in stage 1 lymphedema.", "PRSEssentials_ch026_fig1.png", 400, [TPE])
a("P2", "PRS Essentials Figure 2. MR lymphangiogram: veins smooth (A), lymphatic channels beadlike (B); ICG laser angiography of lymphatic channels (C).", "PRSEssentials_ch026_fig2.png", 500, [TPE])
a("P3", "PRS Essentials Figure 3. Schematic and microscope view of a lymphatic channel anastomosed to a venule.", "PRSEssentials_ch026_fig3.png", 450, [TPE])
for p, c in [(7, "Overview of the Lymphatic System"), (407, "Lymph Vessels and Nodes of Upper Limb"), (475, "Lymph Vessels and Nodes of Lower Limb")]:
    K[f"NT{p}"] = ("n", _f(f"Netter Plate {p}. {c}.", f"Netter_plate{p}.png", 500), f"Netter_plate{p}.png", [])
N1 = {"28.1": "Severe (grade III) lymphedema of the left leg after melanoma resection.",
      "28.2": "Microscopic anatomy of the lymphatic system: superficial capillaries and pre-collectors, deep collecting vessels.",
      "28.3": "Anatomy of a lymphangion, the segment of lymphatic collector between two valves.",
      "28.4": "Schematic of a lymph node: afferent lymphatics to the subcapsular sinus, exit via efferent lymphatics at the hilum.",
      "28.5": "Timing of lymphedema: development occurs in a delayed fashion after surgery.",
      "28.6": "Histology of lymphedema: hyperkeratosis (A) and dermal type I collagen (B).",
      "28.7": "The role of Th2 cells in lymphedema: pump failure, impaired collaterals, fibroadipose deposition, and epidermal changes.",
      "28.8": "CD4+, IL-4+, and IL-13+ cells in lymphedematous versus normal arm biopsies.",
      "28.9": "Canine lymphangiography after axillary dissection: hyperplastic superficial lymphatics bypassing the axilla.",
      "28.10": "ICG lymphography of normal, stage I, II, and III lymphedema arms.",
      "28.11": "Hypothetical model: lymphedema after failure of both deep and superficial lymphatic function.",
      "28.12": "Cadaver lymphangiography after axillary dissection: loss of superficial lymphatics.",
      "28.13": "End-stage lymphedema with subcutaneous adipose deposition and regional obesity.",
      "28.14": "Lymphedema measurements: circumference (A) and water displacement (B).",
      "28.15": "Lower and upper limb perometer measurements.",
      "28.16": "Bioimpedance compares electrical transmission between the lymphedematous and normal limbs.",
      "28.17": "Pitting edema of the upper extremity from breast cancer-related lymphedema.",
      "28.18": "NECST (normal, ectasis, contraction, sclerosis) classification of collecting lymphatics.",
      "28.19": "M.D. Anderson ICG lymphedema classification, stages 1 to 4."}
for n, c in N1.items(): a("N1_" + n.split(".")[1], f"Neligan V1 Figure {n}. {c}", f"Neligan_V1_chV1-28_fig{n}.png", 450)
N4 = {"3.2.1": "Lymphoscintigraphy: isotope uptake in popliteal and inguinal nodes, reduced on the affected right side.",
      "3.2.2": "Quantitative lymphoscintigraphy: inguinal uptake rate on the healthy versus affected side.",
      "3.2.3": "ICG lymphography: a functional lymph vessel as a linear pattern.",
      "3.2.4": "Early-phase ICG patterns: linear (A) and reticular (B).",
      "3.2.5": "Late-phase ICG patterns: splash (A), stardust (B), diffuse (C).",
      "3.2.6": "ICG lymphography of the foot: shades crossing the linear pattern suggest superficial veins.",
      "3.2.7": "Optimal LVA spot where the linear pattern ends in dermal backflow.",
      "3.2.8": "LVA under the microscope, with microscope-integrated NIRF confirming patency.",
      "3.2.9": "A lymph vessel on ultrasound at 30 MHz.",
      "3.2.10": "A lymph vessel and nearby venule on ultra-high-frequency ultrasound, with Doppler confirming the venule.",
      "3.2.11": "Ultrasound of fat-dominant (A) and fluid-dominant (B) excess limb volume.",
      "3.2.12": "Ultrasound-only preoperative markings of lymph vessel and vein matching the operative findings.",
      "3.2.13": "MR angiography showing lymph vessels and veins (A), and after IV iron contrast suppressing the venous signal (B).",
      "3.2.14": "Lower limb MRL showing fluid-predominant and fat-predominant tissue compositions.",
      "3.2.15": "Microscope-integrated laser tomography showing lymphatic valves.",
      "3.2.16": "Photoacoustic lymphangiography of a healthy and a lymphedema limb.",
      "3.3.1": "Arm dermal backflow lymphographic staging (Yamamoto): linear, splash, stardust, diffuse.",
      "3.3.2": "Absence of linear ICG patterns is not an absolute contraindication to LVB; incisions planned on vein-finder markings.",
      "3.3.3": "Incisions of 2 to 3 cm near ICG-mapped lymphatics and near-infrared-mapped veins.",
      "3.3.4": "LVB configurations: end-to-end, side-to-side, side-to-end, lambda, double end-to-side, octopus.",
      "3.3.5": "Anastomotic configuration by pressure gradient: when venous pressure exceeds lymphatic pressure, do not do end-to-end.",
      "3.3.6": "Supermicrosurgical suturing technique with the needle tip everting the vessel edge.",
      "3.3.7": "Washout sign in the vein (patent, favorable gradient) versus backflow sign in the lymphatic.",
      "3.4.1": "Groin VLNT anatomy: superficial inferior epigastric, superficial circumflex iliac, and medial vessels.",
      "3.4.2": "Groin flap: landmarks, isolation on the superficial circumflex pedicle, and harvest with a DIEP flap.",
      "3.4.3": "Supraclavicular VLNT anatomy: transverse cervical vessels, omohyoid, internal and external jugular veins.",
      "3.4.4": "Supraclavicular flap landmarks: external jugular vein laterally, sternocleidomastoid medially, clavicle inferiorly.",
      "3.4.5": "Lateral thoracic VLNT anatomy.",
      "3.4.6": "Lateral thoracic node flap marked as an extension of a muscle-sparing latissimus flap.",
      "3.4.7": "Submental VLNT anatomy.",
      "3.4.9": "Mesenteric VLNT anatomy.",
      "3.5.5": "Liposuction aspirate after 24 hours of sedimentation contains 90% to 100% adipose tissue.",
      "3.5.6": "Two made-to-measure compression garments: the washed one has shrunk several centimeters.",
      "3.5.7": "Excess volume falls quickly with controlled compression, then plateaus without pitting before liposuction.",
      "3.5.11": "Pitting arm lymphedema dominated by lymph (A) versus nonpitting arm lymphedema dominated by adipose tissue (B)."}
for n, c in N4.items(): a("V" + n, f"Neligan V4 Figure {n}. {c}", f"Neligan_V4_chV4-{n.rsplit('.',1)[0]}_fig{n}.png", 450)
a("N348", "Neligan V4 Figure 3.4.8. Omentum VLNT anatomy.", "Neligan_V4_chV4-3.4_fig3.4.8.png", 400)
for k, n, c, f in [("A321", "3.2.1", "Imaging modality selection before lymphatic surgery.", "Neligan_V4_chV4-3.2_alg3.2.1.png"),
                   ("A331", "3.3.1", "Management of extremity lymphedema by ICG pattern and fluid versus solid predominance.", "Neligan_V4_chV4-3.3_alg3.3.1.png"),
                   ("A341", "3.4.1", "VLNT recipient site selection for lower extremity lymphedema.", "Neligan_V4_chV4-3.4_alg3.4.1.png"),
                   ("A342", "3.4.2", "VLNT recipient site selection for upper extremity lymphedema.", "Neligan_V4_chV4-3.4_alg3.4.2.png"),
                   ("A351", "3.5.1", "Pitting test: pitting means lymph (conservative treatment), no pitting means adipose tissue (liposuction).", "Neligan_V4_chV4-3.5_alg3.5.1.png")]:
    a(k, f"Neligan V4 Figure (Algorithm {n}). {c}", f, 500)
a("A471", "Neligan V5 Figure (Algorithm 47.1). Lymphoscintigraphy-based selection: functional system with impaired flow for LVB or VLNT, nonfunctional system for reductive surgery.", "Neligan_V5_chV5-47_alg47.1.png", 500)
N5 = {"47.1": "Breast cancer-related lymphedema of the right arm, volume difference 2050 mL.",
      "47.2": "Manual lymphatic drainage by a certified therapist, then short-stretch bandaging from the digits.",
      "47.3": "ICG mapping of arm lymphatics, which run along the cephalic vein, with splash patterns of dermal backflow.",
      "47.4": "Lymphoscintigraphy of breast cancer-related lymphedema: no axillary uptake on the right with forearm and arm dermal backflow.",
      "47.5": "CT angiography showing superficial inguinal nodes and the SIEA and SCIA pedicles.",
      "47.6": "End-to-side (A) and end-to-end (B) lymphovenous bypasses.",
      "47.7": "Distal forearm VLNT recipient site with excision of fibrofatty tissue.",
      "47.8": "Double omentum lymph node transplant after axillary scar release.",
      "47.9": "Combined breast reconstruction with superficial inguinal lymph node transfer."}
for n, c in N5.items(): a("N5_" + n.split(".")[1], f"Neligan V5 Figure {n}. {c}", f"Neligan_V5_chV5-47_fig{n}.png", 450)
OT = {"O34_1": ("P4-34", "1", "FIG 1. Circumference measured 10 cm above and below the elbow to calculate the difference before and after surgery."),
      "O34_2": ("P4-34", "2", "FIG 2. Algorithm for surgical approaches to breast cancer-related lymphedema."),
      "O34_T1": ("P4-34", "T1", "TECH FIG 1. LVA: ICG-mapped lymphatics, a 0.5 mm lymphatic, 6-0 nylon intravascular stent, side-to-end anastomosis, ICG confirmation."),
      "O34_T2": ("P4-34", "T2", "TECH FIG 2. Free submental lymph node flap harvest with the marginal mandibular nerve dissected off the facial vessels."),
      "O34_T3": ("P4-34", "T3", "TECH FIG 3. Wrist recipient site through a lazy S incision."),
      "O45_1": ("P7-45", "1", "FIG 1. Lower limb lymphatics drain to the inguinal and pelvic nodes and the cisterna chyli; dermal capillaries drain to deeper collectors."),
      "O45_2": ("P7-45", "2", "FIG 2. Leg lymphedema ICG flow patterns: linear, stardust, and diffuse."),
      "O45_T1": ("P7-45", "T1", "TECH FIG 1. LVA in the leg: first web space ICG, subdermal venule and lymphatic, 6-0 nylon stent, 12-0 end-to-end anastomosis, Y-shaped vein configurations."),
      "O46_T1": ("P7-46", "T1", "TECH FIG 1. Supraclavicular lymph node transfer: surface marking and harvest."),
      "O46_T2": ("P7-46", "T2", "TECH FIG 2. Thoracic lymph node harvest anterior to latissimus dorsi, with ICG-identified nodes."),
      "O46_T3": ("P7-46", "T3", "TECH FIG 3. Inguinal lymph node transfer: nodes lateral to the SIE vessels and around the SCI vessels, harvested with an abdominal flap."),
      "O47_1": ("P7-47", "1", "FIG 1. Lower extremity with severe lymphedema."),
      "O47_T1": ("P7-47", "T1", "TECH FIG 1. Lower leg after adipofascial excision, with a layer of adipose tissue preserved over the muscle fascia."),
      "O47_2": ("P7-47", "2", "FIG 2. Six months after the Charles procedure: complete take with a hyperkeratotic appearance."),
      "O48_T2": ("P7-48", "T2", "TECH FIG 2. Tumescent liposuction of the proximal thigh."),
      "O48_T3": ("P7-48", "T3", "TECH FIG 3. Dry liposuction below the midthigh under tourniquet, in segments, removing a large volume of fibrofatty tissue.")}
for k, (ch, n, c) in OT.items(): a(k, f"Operative Techniques {c}", f"OpTech_ch{ch}_fig{n}.png", 450)
# existing collection images reused by name
a("ANGIO", "Neligan V1 Figure 29.71. Angiosarcoma on the axilla.", "Neligan_V1_chV1-29_fig29.71.png", 350)
