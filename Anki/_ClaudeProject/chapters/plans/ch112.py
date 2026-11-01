# Chapter 112 - Diagnosis and Treatment of Lymphedema (Grabb 9e ch 112, with Grabb 9e ch 70) - new chapter run 2026-10-12, Card Instructions v15
import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); sys.path.insert(0, os.path.dirname(__file__))
import upd, ch112_figs as FG, ch112_tables as TB
SOURCES = ["Grabb 9e ch112 Diagnosis and Treatment of Lymphedema (read in full)", "Grabb 9e ch70 Management of Breast Cancer-Related Lymphedema (read in full)",
           "Janis ch69 Lymphedema", "Michigan ch15 (lymphedema section)", "PRS Essentials ch26 Lymphedema", "Review of PRS ch14 (lymphedema section)",
           "Neligan V1 ch28, V4 ch3.1 to 3.5, V5 ch47", "Operative Techniques P4-34, P7-45, P7-46, P7-47, P7-48", "Flaps and Reconstructive Surgery ch8",
           "ISE Lymphedema deck (2010-2024), Breast reconstruction s14-15, Skin lesions s161-162", "Hoppe in-service review: Lymphedema", "Netter plates 7, 407, 475"]
G = " [Grabb Ch. 112]"; G70 = " [Grabb Ch. 70]"; J = " [Janis Ch. 69]"; M = " [Michigan Ch. 15]"; PE = " [PRS Essentials Ch. 26]"; RP = " [Review of PRS Ch. 14]"
N1 = " [Neligan V1 Ch. 28]"; N32 = " [Neligan V4 Ch. 3.2]"; N33 = " [Neligan V4 Ch. 3.3]"; N34 = " [Neligan V4 Ch. 3.4]"; N35 = " [Neligan V4 Ch. 3.5]"; N47 = " [Neligan V5 Ch. 47]"
FL = " [Flaps Ch. 8]"; I = " [ASPS in-service rationale]"; H = " [Hoppe in-service review]"
def OT(c): return f" [Operative Techniques Ch. {c}]"
BR = "!!PSU::Board.Recall::Lymphedema"; NR = "!!PSU::Needs.Review::Lymphedema"
XT = dict(j=FG.TJ, m=FG.TM)
K = dict(FG.K)
for _k, (_c, _h, _i) in TB.TBL.items():
    K["T" + _k] = (_c, _h, _i, {"j": [FG.TJ]}.get(_c, []) + ([FG.TPE] if "PRS Essentials" in _i else []) + ([FG.T70] if _i.startswith("Table 70") else []))
NEW = []
def C(t, x="", g="", g70="", j="", m="", a=(), f=(), tags=()):
    c = dict(t=t)
    if x: c["x"] = x
    if isinstance(a, str): a = [a]
    gg = "<br>".join(s for s in (g, g70) if s)
    if gg: c["g"] = gg
    if j: c["j"] = j
    if m: c["m"] = m
    if a: c["a"] = "<br>".join(a)
    tg = list(tags)
    if g70: tg.append(FG.T70)
    allsrc = " ".join(a)
    if PE in allsrc: tg.append(FG.TPE)
    if RP in allsrc: tg.append(FG.TRP)
    if I in allsrc or H in allsrc: tg.append(BR)
    for k in f:
        col, html, ident, ftags = K[k]
        c[col] = (c[col] + "<br>" if c.get(col) else "") + html
        tg += ftags
    c["tags"] = list(dict.fromkeys(tg))
    NEW.append(c)

# ======================================================== anatomy and physiology
C("Besides draining lymph, the lymphatic vasculature absorbs {{c1::dietary lipids}} and coordinates the {{c2::immune response}}.",
  g="The lymphatic vasculature plays three critical roles: (1) draining lymph, (2) absorbing dietary lipids, and (3) coordinating the immune response." + G,
  m="Transport chylomicrons, triglycerides, and fat from the GI tract into the blood stream through the thoracic duct." + M, f=["NT7", "N1_4"])
C("Lymphedema is the buildup of {{c1::proteinaceous}} fluid in the interstitium from an imbalance of lymph production and clearance.",
  j="Lymphedema is the buildup of proteinaceous fluid within the interstitial compartment due to an imbalance of lymphatic fluid production and its clearance by the lymphatic system." + J,
  a=["Lymphedema is an abnormal accumulation of protein-rich fluid in the interstitial compartment resulting in edema formation." + OT("P7-46")], f=["J1", "N1_2"])
C("Lymphedema requires a decrease of at least {{c1::80%}} of lymphatic function.",
  m="Definition: Accumulation of protein-rich fluid within the interstitial space due to a decrease in at least 80% of lymphatic function." + M,
  a=["Lymphatic flow must be decreased by 80% before interstitial fluid begins to accumulate as compensatory mechanisms such as increased macrophage activity and spontaneous lymphovenous anastomoses are exhausted." + I], f=["J1"])
C("Lymphedema arises when capillary filtration exceeds lymphatic absorption by {{c1::2 to 4 liters}} per day.",
  a=["Lymphedema arises when the rate of filtration exceeds absorption by 2 to 4 L/d." + OT("P7-46")], f=["N1_2", "J1"])
C("Nearly {{c1::70%}} of interstitial fluid is removed by the venous system.",
  a=["Vascular obstruction is particularly important since nearly 70% of interstitial fluid is removed by the venous system." + N1], f=["N1_2", "NT7"])
C("The basic functional unit of the lymphatic system is the contractile {{c1::lymphangion}}.",
  j="Basic functional unit is the contractile lymphangion" + J,
  a=["The functional lymphatic unit is defined as a lymphangion and contains a region of collecting lymphatic vessels between two valves." + N1], f=["N1_3"])
C("Lymphatic collectors have bicuspid valves every {{c1::1 to 2 mm}} that ensure one-way flow.",
  a=["Lymphatic collectors also have bicuspid valves located every 1-2 mm that ensure one-way flow of interstitial fluid blocking backflow into the capillary lymphatic system." + N1], f=["N1_3"])
C("Blood vessels have a defined basement membrane, whereas lymphatic capillaries have {{c1::intercellular gaps}} that admit fat and proteins.",
  j="Blood vessels have a defined basement membrane, whereas lymphatic capillaries have several intercellular gaps that allow movement of fat and proteins into the lymphatics" + J,
  a=["Capillary lymphatics are comprised of a single layer of lymphatic endothelial cells (LECs) with little to no basement membrane, are physically tethered to the surrounding tissues by anchoring filaments and to each other by overlapping or intercalating button-like junctions." + N1], f=["N1_2"])
C("Unlike capillary lymphatics, collecting lymphatics have a basement membrane and a {{c1::smooth muscle}} covering that pumps lymph.",
  a=["Collecting lymphatics have a basement membrane and are covered by smooth muscle cells that can contract to propel lymphatic fluid forward." + N1], f=["N1_2", "N1_3"])
C("{{c1::Muscle}} contains no lymphatic vessels but acts as a lymph pump.",
  j="Muscle does not contain lymphatics" + J + "<br>Muscle has no lymphatic vessels but serves as a “lymph pump.”" + J, f=["N1_2"])
C("Lymph is propelled by valves and smooth muscle in the collector wall and by {{c1::skeletal muscle}} contraction.",
  j="Propulsion of lymph relies on valves and smooth muscles in the lymphatic collector vessel wall as well as skeletal muscle contraction to propel fluid from the periphery toward the trunk" + J,
  a=["Lymphatic fluid transportation is under humoral influences and is propelled by a combination of smooth muscle surrounding the collecting vessels, extrinsic compression by neighboring skeletal muscles, and negative intrathoracic pressure." + OT("P7-46")], f=["N1_3"])
C("The lymphatic system can cycle {{c1::half}} of the circulating albumin from the interstitium per day.",
  j="Lymphatic system can cycle half of the circulating albumin from the interstitium per day" + J,
  a=["Up to 50% of the body’s circulating albumin is processed through the lymphatic system every day." + OT("P7-46")], f=["NT7"])
C("A typical adult has about {{c1::600}} lymph nodes.",
  a=["Although the number of lymph nodes is somewhat variable, a typical adult has 600 lymph nodes located in various regions." + N1,
     "There are approximately 600 to 700 lymph nodes located in a human body, and the axilla is one of the most concentrated areas." + OT("P4-34")], f=["NT7", "N1_4"])
C("Lymph enters a node through afferent lymphatics into the {{c1::subcapsular sinus}} and leaves through efferent lymphatics at the hilum.",
  a=["Interstitial fluid is transported centrally by collecting lymphatics and enters the subcapsular sinus of the lymph node via afferent lymphatics. The lymphatic fluid exits the lymph node via efferent lymphatics located at the lymph node medulla." + N1], f=["N1_4"])
C("The superficial lymphatic system has {{c1::no valves::valves/no valves}}, whereas the deep system below the muscular fascia has valves.",
  m="Superficial lymphatic system: Vessels have no valves and drain into the subdermal and subcutaneous lymphatic systems. Deep lymphatic system: Contain valves, located below the muscular fascia." + M,
  a=["The superficial dermal lymphatics are unvalved and drain into the valved subfascial deep dermal system, which run with the superficial veins." + OT("P7-46")], f=["N1_2", "O45_1"])
C("The {{c1::right lymphatic duct}} drains the right head and neck, right arm, and right thorax, and the {{c2::thoracic duct}} drains the rest.",
  m="Thoracic duct drains the lower extremities, left trunk, left upper extremity. Right lymphatic duct drains the right head/neck region, right upper extremity, right thorax." + M,
  a=["The cisterna chyli gives rise to the thoracic duct, which drains the majority of the body with the exception of the right upper limb, chest, and head and neck regions, which are drained by the right lymphatic duct." + FL], f=["NT7"])
C("The thoracic duct and right lymphatic duct end at the junction of the {{c1::internal jugular and subclavian}} veins.",
  a=["The thoracic duct and right lymphatic duct both terminate in large lymphovenous connections at the junction of the internal jugular vein and subclavian veins." + FL], f=["NT7"])
C("The cisterna chyli lies in front of the {{c1::L1-L2}} vertebral bodies and gives rise to the thoracic duct.",
  a=["This lymphatic efflux of fats empties into the cisterna chyli, which is a dilated lymphatic sac that is situated in front of the L1–L2 vertebral bodies. This structure gives rise to the thoracic duct." + FL], f=["NT7", "O45_1"])
C("Ligation of the thoracic duct for refractory chylothorax typically {{c1::does not::does/does not}} cause lymphedema.",
  a=["Ligation of the thoracic duct is the treatment of choice for refractory chylothorax complicating esophagectomy or other thoracic intervention, yet lymphedema is typically not observed following this procedure." + FL], f=["NT7"])
C("Most lower limb lymphatic collectors gather around the {{c1::greater saphenous}} vein and run up the medial thigh.",
  a=["In the lower limb there are lymphatic vessels that travel along the lesser saphenous vein in the posterior leg, which enter the popliteal nodes, but the majority of lymphatic vessels gather around the vicinity of the greater saphenous vein. These collectors continue up the medial thigh." + FL], f=["NT475", "O45_1"])
C("Lower limb lymphatics that follow the lesser saphenous vein drain to the {{c1::popliteal}} nodes.",
  a=["In the lower limb there are lymphatic vessels that travel along the lesser saphenous vein in the posterior leg, which enter the popliteal nodes." + FL], f=["NT475"])
C("Upper limb superficial lymphatics follow the superficial veins into a single large {{c1::sentinel lymph node}} in the axilla.",
  a=["Lymphatic drainage of the upper extremity follows a similar motif: most of the superficial lymphatic flow follows the course of the superficial veins and is ultimately funneled into a single large sentinel lymph node in the axilla." + FL], f=["NT407"])
C("Upper limb lymphatics along the {{c1::cephalic}} vein can bypass the axillary nodes to the supraclavicular nodes.",
  a=["Alternate lymphatic pathways also exist in the upper limb as lymphatics along the cephalic vein can bypass the axillary nodes and pass through the supraclavicular lymph nodes." + FL], f=["NT407", "N5_3"])
C("Lymphedema fluid collects mainly in the {{c1::subcutaneous}} tissues, which hold 60-70% of the excess volume.",
  a=["Interstitial fluid accumulates primarily (60–70% of the total excess volume) in the subcutaneous tissues between adipose tissues and around small veins." + N1], f=["N1_13", "N1_2"])
C("Lymphedema stays in the subcutaneous compartment because the deeper lymphatics are driven by the {{c1::skeletal muscle pump}}.",
  a=["Lymphedema is confined to the subcutaneous compartment as the deeper lymphatics are driven by the skeletal muscle pump." + OT("P7-46")], f=["O45_1", "N1_2"])

# ======================================================== pathophysiology
C("In lymphedema, chronic inflammation causes hypertrophy of lymphatic channel walls and adjacent {{c1::smooth muscle cells}}.",
  g="Subsequently increased resistance within lymphatic channels leads to lymph accumulation within the system. A chronic inflammatory response then ensues resulting in hypertrophy of lymphatic channel walls and of adjacent smooth muscle cells." + G,
  f=["J1", "N1_18"])
C("Untreated lymphedema progresses to irreversible deposition of {{c1::fat and collagen}}.",
  g="When left untreated, lymphedema is a progressive disease that ultimately results in the deposition of macromolecules, hyaluronan, and accumulation of fibroblasts, adipocytes, keratinocytes, and mononuclear cells. The disease progresses to irreversible deposition of fat and collagen." + G,
  f=["N1_13", "N1_6"])
C("Loss of axillary nodes raises lymphatic pressure, causing dilation and valve incompetence that end in {{c1::dermal backflow}}.",
  j="Pathophysiology of lymphedema (Fig. 69.1)" + J,
  a=["In BCRL, lymphedema occurs due to a mechanical disruption of outflow and a rise in lymphatic pressure, caused by the loss of lymph nodes and upstream vessels. This creates a backflow of lymphatic fluid, leading to lymphatic dilation, valve incompetence, and further dilatation. The end-result is dermal backflow." + N47],
  f=["J1", "N1_10"])
C("Dermal backflow collects in the subdermal plexus, a {{c1::high capacitance, low resistance}} system.",
  a=["The subdermal plexus is a high capacitance, low resistance system. This combination allows a large amount of reversed lymphatic fluid to collect within the subcutaneous space." + N47], f=["N1_10", "V3.2.5"])
C("Lymphatic injury is necessary but not {{c1::sufficient}} for lymphedema, which develops in only a subset of patients after lymphadenectomy.",
  a=["This delayed presentation together with the fact that lymphedema develops in only a subset of patients who undergo lymphadenectomy is important since these findings suggest that lymphatic injury is necessary but not sufficient for the development of the disease." + N1], f=["N1_5"])
C("Secondary lymphedema in breast cancer survivors develops on average {{c1::8 months}} after the initial surgery.",
  g70="Average time of lymphedema onset is 8 months with nearly 75% of patients presenting within 3 years." + G70,
  a=["On average, secondary lymphedema in breast cancer survivors develops approximately 8 months after the initial surgery." + N1], f=["N1_5"])
C("Nearly {{c1::75%}} of patients with lymphedema present within {{c2::3 years}} of surgery.",
  g70="Average time of lymphedema onset is 8 months with nearly 75% of patients presenting within 3 years." + G70,
  a=["In addition, the majority of patients (75%) are diagnosed within the first 3 years." + N1], f=["N1_5"])
C("Lower extremity lymphedema develops on average {{c1::3 to 6 months}} after surgery, earlier than in the arm.",
  a=["This process appears to be accelerated somewhat in the lower extremity (perhaps due to the effect of gravity) with lymphedema developing on average 3–6 months after surgery." + N1], f=["N1_5"])
C("Lymphedema incidence peaks {{c1::2 years}} after axillary lymph node dissection.",
  a=["Its incidence peaks 2 years after axillary lymph node dissection." + N33], f=["N1_5"])
C("Differentiation of {{c1::CD4+}} cells into {{c2::Th2}} cells drives the pathology that turns lymphatic injury into lymphedema.",
  a=["Our group has demonstrated that Th2 cells critically influence the pathological mechanisms that translate lymphatic injury to the development of lymphedema, regulating multiple overlapping mechanisms, including lymphatic pump failure, impaired collateral vessel formation, adipose deposition and epidermal changes." + N1,
     "We have shown that CD4+ cell responses are necessary for the initiation and maintenance of lymphedema after lymphatic injury." + N1], f=["N1_7", "N1_8"])
C("Th2 cells in lymphedema produce the profibrotic cytokines {{c1::IL-4, IL-13, and TGF-β1}}.",
  a=["Fibrosis in lymphedema is mediated by proliferation of CD4+ cells and their differentiation into Th2 cells which produce vast amounts of profibrotic cytokines such as IL-4, IL-13, and transforming growth factor beta-1 (TGF-β1)." + N1], f=["N1_8", "N1_7"])
C("In lymphedema, macrophages play an {{c1::antifibrotic}} role by promoting extracellular matrix breakdown.",
  a=["Macrophages, on the other hand, play an antifibrotic role that promotes extracellular matrix breakdown, thus decreasing fibrosis." + N1], f=["N1_7"])
C("In lymphedema, VEGF-C made mainly by {{c1::macrophages}} induces nonfunctional, hyperplastic lymphatic vessels.",
  a=["However, increased VEGF-C concentrations mainly produced by macrophages, induce the formation of nonfunctional hyperplastic, irregularly shaped vessels." + N1], f=["N1_10"])
C("Early after node dissection, superficial dermal {{c1::collateral}} lymphatics can bypass the obstruction and prevent overt lymphedema.",
  a=["In the early stages of injury following lymph node dissection, chronic inflammation and subclinical lymphatic fluid stasis promote proliferation and collateralization of capillary lymphatics in the superficial dermis. These vessels effectively bypass the zone of obstruction and prevent development of overt lymphedema." + N1], f=["N1_9"])
C("Clinically evident lymphedema is thought to require failure of both the {{c1::superficial and deep}} lymphatic systems.",
  a=["We and others hypothesize that development of clinically evident lymphedema is dependent on the failure of both superficial and deep lymphatic systems (i.e., capillary and collecting lymphatics, respectively)." + N1], f=["N1_11", "N1_12"])
C("Collecting lymphatics show {{c1::ectasia}} in ISL stage I, {{c2::contraction}} in stage II, and {{c3::sclerosis}} in stage III.",
  g70="The lymphatic vessels have a classic appearance with each phase, with ectasia in stage I, contraction in stage II, and sclerosis in stage III." + G70,
  a=["These authors classified the progression of secondary lymphedema into four steps based on ICG findings and termed this scheme the NECST system." + N1],
  f=["G70_1", "N1_18", "TN28_4"])
C("Lymphedematous skin shows characteristic {{c1::hyperkeratosis}} and dermal type I collagen deposition.",
  a=["The histological hallmarks of the disease are edema, fibroadipose tissue deposition, chronic inflammation, and hyperkeratosis." + N1], f=["N1_6", "TN28_2"])
C("Obesity and lymphedema are reciprocal, since fat induces inflammation and fibrosis and lymphatic injury induces {{c1::adipose deposition}}.",
  a=["Recent observations have demonstrated a strong reciprocal relationship between obesity and lymphedema on a molecular level demonstrating that fat induces inflammatory responses, adipose deposition and fibrosis after lymphatic injury resulting in a vicious cycle of lymphatic function impairment." + N1], f=["N1_13"])
C("{{c1::Prox-1}} is the transcription factor necessary for embryonic lymphatic differentiation.",
  a=["Prox-1 is a transcription factor that is necessary for embryonic lymphatic differentiation and development." + N1], f=["N1_3", "N1_2"])
C("Adipose tissue deposition begins within the {{c1::first year}} after lymphedema onset.",
  a=["Adipose tissue deposition starts already within the first year after lymphedema onset." + N35], f=["N1_13"])
C("Lymphatic fluid stasis drives adipose-derived stem cells toward {{c1::adipogenic}} differentiation.",
  a=["The underlying pathophysiology of lymphedema drives adipose-derived stem cells toward adipogenic differentiation." + N35], f=["N1_13"])

# ======================================================== epidemiology and classification
C("Lymphedema affects the {{c1::lower}} extremity in 90% of cases, the upper extremity in about 10%, and the genitalia in under 1%.",
  j="Most commonly affects: Lower extremity (90%), Upper extremity (&lt;10%), Genitalia, Trunk, Head and neck" + J,
  m="Common locations: Lower extremities (90%), Upper extremities (10%), Genitalia (&lt;1%)" + M,
  a=["By location: 90% lower extremity, 10% upper extremity, &lt; 1% genitalia" + PE], f=["NT7"])
C("Primary lymphedema affects {{c1::1 in 100,000}} individuals.",
  g="Primary lymphedema is a relatively rare cause of the disease affecting 1 in 100,000 individuals." + G,
  a=["For legs, primary lymphedema is a relatively rare condition, affecting 1 in 100,000 people, while secondary lymphedema is more common." + N35], f=["G1"])
C("Secondary lymphedema, the most common type, affects about {{c1::1 in 1000}} individuals.",
  g="Secondary lymphedema is the most common cause of lymphedema and is an acquired disruption of the lymphatic system affecting 1 in 1000 individuals." + G,
  a=["By etiology: 90% secondary lymphedema (lymphatic filariasis is the most common cause worldwide), 10% primary lymphedema" + PE], f=["G2"])
C("In most patients with primary lymphedema, genetic testing {{c1::does not::does/does not}} identify a known mutation.",
  g="Although genetic anomalies are the root cause of primary lymphedema, in most individuals, genetic testing will not identify a known mutation." + G,
  f=["G1", "TN28_1"])
C("Primary lymphedema is congenital before age {{c1::2}}, praecox from age 2 to 35, and tarda after age {{c2::35}}.",
  x="[GRABB: congenital up to 2 years, praecox 2-35 years; MICHIGAN: praecox 1 to 35 years]",
  g="The classification for primary lymphedema is based on the clinical onset of the disease, being congenital lymphedema (up to 2 years old), lymphedema praecox (2-35 years old), or lymphedema tarda (over 35 years old)." + G,
  m="Lymphedema praecox (75%): Onset at 1 to 35 years of age. Lymphedema tarda (10%): Onset at greater than 35 years of age." + M,
  a=["Primary lymphedema: congenital (less than 2 years), praecox (first to third decade of life), and tarda (greater than fourth decade of life)." + OT("P7-47")], f=["G1"])
C("{{c1::Lymphedema praecox}} accounts for 80% of primary lymphedema and is its most common form.",
  x="[GRABB: 80%; JANIS: 65-80%; MICHIGAN: 75%]",
  g="Lymphedema praecox accounts for 80% of primary lymphedema cases and affects females more than males." + G,
  j="Most common form of primary lymphedema (65–80%)" + J,
  a=["Lymphedema praecox is the most likely form of hereditary lymphedema. It typically manifests at puberty and has a chronic course." + I], f=["G1"])
C("Lymphedema praecox affects {{c1::females::females/males}} more than males.",
  x="female to male ratio 4:1",
  g="Lymphedema praecox accounts for 80% of primary lymphedema cases and affects females more than males." + G,
  j="Female/male ratio is 4:1" + J, f=["G1"])
C("Lymphedema praecox typically presents at {{c1::puberty}}.",
  j="Also known as Meige’s disease. Presents during puberty" + J,
  m="Often occurs with puberty" + M,
  a=["It typically manifests at puberty and has a chronic course." + I, "Lymphedema praecox – puberty, bilateral LE" + H], f=["G1"])
C("Lymphedema praecox commonly involves the lower extremity {{c1::unilaterally}}.",
  x="IN-SERVICE: classic presentation is bilateral lower extremity lymphedema at puberty<br>[VERIFY: Grabb and Janis say usually unilateral; the in-service rationale, Hoppe and Review of PRS call bilaterality classic]",
  g="Lymphedema praecox commonly involves the lower extremity unilaterally but can present with bilateral lower extremity or upper extremity involvement." + G,
  j="Usually unilateral, affecting the foot and calf" + J,
  a=["The scenario describes a classic case of lymphedema praecox—bilaterality, occurring sometime around puberty." + I], f=["G1"], tags=[NR])
C("Lymphedema tarda presents after age 35 and makes up only {{c1::10%}} of primary lymphedema.",
  x="rarest form of primary lymphedema",
  g="Lymphedema tarda, also referred to as “adulthood lymphedema,” usually presents after age 35 years and accounts for only 10% of primary lymphedema cases." + G,
  j="Rarest form of primary lymphedema (&lt;10%)" + J, m="Lymphedema tarda (10%): Onset at greater than 35 years of age." + M, f=["G1"])
C("Congenital lymphedema accounts for {{c1::10-25%}} of primary lymphedema.",
  x="[JANIS: 10-25%; MICHIGAN: 15%]",
  j="Second most common type of primary lymphedema (10–25%)" + J,
  a=["Congenital lymphedemas occur more commonly in females, more commonly involve the lower extremities, and account for 10–25% of all primary lymphedemas." + N1], f=["G1"])
C("Congenital lymphedema often involves multiple extremities, and in the leg it rarely extends above the {{c1::knee}}.",
  g="Congenital lymphedema usually presents at birth with involvement of multiple extremities. If the lower extremity is involved, the disease rarely extends above the knee." + G, f=["G1"])
C("Most congenital lymphedema and lymphedema praecox are inherited in an {{c1::autosomal dominant}} pattern.",
  g="Most cases of congenital lymphedema and lymphedema praecox are inherited in an autosomal dominant pattern." + G, f=["G1", "TN28_1"])
C("Milroy disease, congenital lymphedema, results from mutation of {{c1::FLT4}}, which encodes {{c2::VEGFR-3}}.",
  g="Congenital lymphedema, or Milroy disease, is associated with mutations in the FLT4 gene causing a deficiency in the VEGF3 vascular endothelial growth factor receptor 3 production." + G,
  j="Milroy’s primary congenital lymphedema: Autosomal dominant, incomplete penetrance of inherited inactivation mutation of the FLT4 gene, which encodes the vascular endothelial growth factor receptor 3 (VEGFR-3)" + J,
  a=["Milroy Disease: hereditary form presenting at birth with family history of lymphedema congenita. Genetic mutation in vascular endothelial growth factor receptor-3" + PE,
     "Milroy disease – congenital, present at birth, asymmetric involvement" + H], f=["G1", "TN28_1"])
C("In Milroy disease, VEGFR-3 deficiency impairs lymphatic fluid absorption but does not affect the {{c1::presence}} of lymphatics.",
  g="The deficiency of VEGF3 results in abnormalities of lymphatic fluid absorption but does not affect the actual presence of lymphatics." + G, f=["G1", "TN28_1"])
C("Milroy disease classically shows upslanting {{c1::ski jump}} toenails from nail bed edema.",
  a=["FLT4 (coding region for vascular endothelial growth factor receptor 3), Milroy disease: Primary lymphedema of the lower extremities. Upslanting “ski jump” toenails due to nail bed edema" + N1], f=["TN28_1", "G1"])
C("Familial lymphedema praecox, Meige disease, is linked to mutation of {{c1::FOXC2}}, which governs lymphatic {{c2::valve}} development.",
  g="Lymphedema praecox is referred to as “Meige disease” in cases of familial presentation and is inherited in an autosomal dominant pattern related to a FOXC2 gene mutation. FOXC2 mutations result in abnormalities involving valvular development within lymphatic vessels." + G,
  j="Autosomal dominant inheritance, linked to a mutation in the family transcription factor (FOXC2) gene, which in turn is linked to lymphatic valve formation" + J, f=["G1", "TN28_1"])
C("Familial lymphedema praecox is associated with a double row of eyelashes called {{c1::distichiasis}}.",
  j="Associated with multiple anomalies: Vertebral, cerebrovascular malformations, hearing loss, and double row of eyelashes (distichiasis)" + J,
  a=["FOXC2, Lymphedema-distichiasis syndrome: Lower-limb lymphedema most often presents at puberty; double row of eyelashes" + N1], f=["TN28_1", "G1"])
C("Lymphedema tarda is associated with loss-of-function mutations in {{c1::FOXC2}}.",
  a=["Although the pathophysiology of this disease remains largely unknown, recent studies have shown an association with loss-of-function mutations in the FOXC2 gene." + N1], f=["TN28_1", "G1"])
C("Turner syndrome and {{c1::Klippel-Trenaunay-Weber}} syndrome predispose to primary lymphedema.",
  g="Other rare genetic syndromes that have predisposition to lymphatic underdevelopment and primary lymphedema include Turner syndrome and Klippel-Trenaunay-Weber syndrome." + G,
  j="Examples: Turner syndrome, choanal atresia and lymphedema, Klippel-Trenaunay-Weber syndrome, tuberous sclerosis" + J, f=["G1", "TN28_1"])
C("{{c1::Hennekam}} syndrome, from CCBE1 mutation, causes severe lymphedema of the limbs, genitalia, and face that often begins in utero.",
  a=["CCBE1, Hennekam syndrome: Severe lymphedema in limbs, genitalia, and face; facial anomalies; seizures, mental retardation; and stunted growth. Symptoms often present in utero" + N1], f=["G1", "TN28_1"])
C("{{c1::Emberger}} syndrome, from GATA2 mutation, combines lower limb lymphedema with severe warts and myelodysplasia.",
  a=["GATA2, Emberger syndrome: Unilateral or bilateral lower limb lymphedema; presents in childhood; severe cutaneous warts; myelodysplasia" + N1], f=["G1", "TN28_1"])
C("In primary lymphedema, the vessels most often reduced in number are the {{c1::collecting}} lymphatics.",
  a=["The lymphatic system is poorly developed with decreased numbers of lymphatic vessels (most commonly collecting lymphatics)." + N1], f=["N1_2", "G1"])

# ======================================================== secondary lymphedema and risk factors
C("Worldwide, the most common cause of lymphedema is {{c1::filariasis}}.",
  g="Worldwide, the most common cause of secondary lymphedema is a parasite infection—filariasis." + G,
  j="Worldwide, the most common cause is filariasis, which affects 90 million people and is caused by the nematode Wuchereria bancrofti" + J,
  a=["Filariasis is the most common cause of lymphedema worldwide, but it is not endemic to nontropical countries." + I], f=["G2"])
C("Lymphatic filariasis is most commonly caused by the parasite {{c1::Wuchereria bancrofti}}.",
  g="The most common cause of lymphedema worldwide is filariasis, caused by a Wuchereria bancrofti parasitic invasion of lymphatic channels resulting in channel obstruction." + G,
  m="Travel to a foreign country: Concern for Wuchereria bancrofti (filariasis)" + M,
  a=["Common organisms: Wucheria bancrofti, Brugia malayi, Brugia timori" + PE], f=["G2"])
C("Filariasis is transmitted by {{c1::mosquitos}}, and the larvae released into the blood are {{c2::microfilariae}}.",
  a=["Filariasis is caused by roundworms (most commonly Wuchereria bancrofti, Brugia malayi, and Brugia timori) that are transmitted by mosquitos. The adult worms grow in the tissues and release larvae into the bloodstream (microfilariae) that are diagnostic for the disease." + N1], f=["G2"])
C("Lymphatic filariasis is diagnosed on a {{c1::nocturnal}} blood smear timed to the peak of microfilariae.",
  a=["Nocturnal blood smear: microscopic identification of microfilariae with Giemsa or hematoxylin & eosin (H&E) stain. Blood collection should be done at night to coincide with peaks levels of microfilariae." + PE], f=["G2"])
C("Circulating filarial antigen is {{c1::pathognomonic}} for filariasis and is used to test treatment efficacy.",
  j="Circulating filarial antigen is pathognomonic and used as a means to test efficacy of treatment." + J, f=["G2"])
C("{{c1::Ivermectin}} kills microfilariae but not the adult filarial worm.",
  x="[JANIS: ivermectin is the drug of choice for W. bancrofti filariasis]",
  j="TIP: The drug of choice for W. bancrofti filariasis is Ivermectin." + J,
  a=["Ivermectin – kills only microfilariae but not adult worm" + PE], f=["G2"])
C("In North America, the first-choice drug for lymphatic filariasis is {{c1::diethylcarbamazine}}.",
  x="[JANIS: ivermectin is the drug of choice; PRS ESSENTIALS: diethylcarbamazine first choice in North America]",
  j="TIP: The drug of choice for W. bancrofti filariasis is Ivermectin." + J,
  a=["Medical management for lymphatic filariasis, if infection present: Diethylcarbamazine (DEC) - #1 choice in North America" + PE], f=["G2"], tags=[NR])
C("In developed countries, the most common cause of secondary lymphedema is cancer treatment, especially {{c1::regional lymph node resection}}.",
  g="In developed countries, the most common cause of secondary lymphedema is cancer extirpations, especially those involving regional lymph node resections." + G,
  a=["Lymph node dissection (sentinel lymph node biopsy, nodal basin dissection): #1 cause in developed countries" + PE,
     "In developed countries, the most common cause of secondary lymphedema is cancer extirpations, especially those involving regional lymph node resections." + I], f=["G2"])
C("In the United States, the most common type of secondary lymphedema is {{c1::breast cancer-related}} lymphedema.",
  g="In the United States, the most common type of secondary lymphedema is breast cancer–related lymphedema (BCRL) based on the relatively high incidence of breast cancer." + G,
  a=["The most common cause in western countries is breast cancer–related lymphedema, which is a sequela of mastectomy, axillary lymph node dissection, and radiation." + RP], f=["G2", "N5_1"])
C("Risk factors for secondary lymphedema include radiation, obesity, {{c1::taxane}}-based chemotherapy, hematoma or seroma, and infection.",
  g="Additional known risk factors include radiation therapy, obesity, taxane-based chemotherapy, postoperative hematoma or seroma, and infection." + G, f=["G2"])
C("Lymphedema incidence after axillary lymph node dissection alone is {{c1::25%}}.",
  x="[GRABB: 25%; NELIGAN: 15-40%]",
  g="The incidence of lymphedema after axillary lymph node dissection (ALND) is 25%." + G,
  a=["It is estimated that 15–40% of all patients who undergo axillary lymph node dissection go on to develop lymphedema (ALND)." + N1,
     "The incidence of lymphedema after axillary lymph node dissection (ALND) is 25%." + I], f=["G2", "N5_1"])
C("Lymphedema incidence after regional lymph node radiation to the axilla alone is {{c1::11%}}.",
  g="The incidence of lymphedema after regional lymph node radiation to the axilla is 11%." + G, f=["G2"])
C("Lymphedema incidence after combined axillary dissection and regional nodal radiation is {{c1::30%}}.",
  g="When both modalities are performed, which is the most common clinical scenario, the incidence of lymphedema jumps to 30%." + G,
  a=["Patients who undergo axillary lymphadenectomy and radiation are at an approximately 30% risk for acquiring lymphedema." + I], f=["G2", "N5_1"])
C("Lymphedema incidence after sentinel lymph node biopsy is {{c1::5-10%}}.",
  x="[JANIS: 5-10%; NELIGAN: 5-7%]",
  j="Incidence after sentinel lymph node biopsy: 5–10%" + J,
  a=["However, lymphedema does develop even after SLNB in 5–7% of patients." + N1], f=["G2"])
C("Complete axillary dissection with adjuvant therapy can cause lymphedema in up to {{c1::65%}} of patients.",
  j="After complete axillary lymph node dissection and adjuvant therapy: Up to 65%" + J, f=["G2"])
C("Lymphedema can follow superficial and deep groin node dissection in up to {{c1::70%}} of patients.",
  j="After superficial and deep groin node dissection: Up to 70%" + J, f=["N1_13", "NT475"])
C("Lymphedema incidence after treatment of sarcoma is {{c1::30%}}.",
  g="The incidence of lymphedema after treatment of other malignancies include 30% for sarcomas, 21% for melanomas, 20% for gynecologic cancers, and 10% for genitourinary tumors." + G,
  j="Sarcomas: 30%" + J, f=["G2"])
C("Lymphedema incidence after melanoma treatment is {{c1::21%}}.",
  x="[GRABB: 21%; JANIS: 16%; NELIGAN: 16%]",
  g="The incidence of lymphedema after treatment of other malignancies include 30% for sarcomas, 21% for melanomas, 20% for gynecologic cancers, and 10% for genitourinary tumors." + G,
  j="Melanoma: 16%" + J, f=["N1_1", "G2"])
C("Lymphedema incidence after gynecologic cancer treatment is {{c1::20%}}.",
  x="[GRABB: 20%; OPERATIVE TECHNIQUES: 41%]",
  g="The incidence of lymphedema after treatment of other malignancies include 30% for sarcomas, 21% for melanomas, 20% for gynecologic cancers, and 10% for genitourinary tumors." + G,
  j="Gynecologic malignancies: 20%" + J, f=["N1_13", "G2"])
C("Lymphedema incidence after genitourinary tumor treatment is {{c1::10%}}.",
  g="The incidence of lymphedema after treatment of other malignancies include 30% for sarcomas, 21% for melanomas, 20% for gynecologic cancers, and 10% for genitourinary tumors." + G,
  j="Genitourinary cancers: 10%" + J, f=["G2"])
C("Lymphedema incidence after head and neck cancer treatment is {{c1::4%}}.",
  j="Head and neck cancers: 4%" + J,
  a=["Lymphedema is not exclusively a disease of breast cancer survivors and occurs as a complication of treatment of most other solid tumors, with reported incidence of 16% in melanoma, 30% in sarcoma, 20% in gynecologic tumors, 10% in genitourinary tumors, and 4% in head and neck cancers." + N1], f=["G2"])
C("Lymphedema can follow sarcoma treatment even without node removal because wide excision and radiation injure the {{c1::superficial}} lymphatics.",
  a=["The development of lymphedema in patients with sarcomas is an interesting phenomenon since lymph nodes are rarely removed in these tumors, suggesting that widespread injury to the superficial lymphatic system (as would occur with a wide excision of a skin sarcoma in combination with radiation therapy) is sufficient to disrupt the lymphatic vasculature." + N1], f=["G2"])
C("The overall incidence of secondary lymphedema after cancer treatments is {{c1::15.5%}}.",
  x="[GRABB: 15.5%; NELIGAN: nearly 1 in 6 patients]",
  g70="The overall incidence of secondary lymphedema following different cancer treatments has been reported at 15.5%." + G70,
  a=["In fact, a recent meta-analysis estimated that nearly 1 in 6 patients treated for a variety of solid tumors go on to develop lymphedema." + N1], f=["G2"])
C("Lymphedema is the most common {{c1::long-term}} complication of cancer treatment.",
  a=["In fact, lymphedema is the most common long-term complication of cancer treatment (even more common than radiation-induced sarcomas, or chemotherapy-induced renal or cardiac failure)." + N1], f=["G2"])
C("A BMI over 30 carries about a {{c1::threefold}} increased risk of lymphedema.",
  g70="For instance, morbid obesity characterized by body mass index >30 has been associated with a 3-fold increased risk of developing lymphedema." + G70,
  a=["Prospective studies have shown that patients with a body mass index (BMI) of >30 have at least a threefold increased risk of developing lymphedema as compared with patients with a similar stage breast cancer but a BMI of &lt;25." + N1,
     "Obesity (BMI >30 kg/m2) is the most significant risk factor for lymphedema from the listed choices." + I], f=["N1_13"])
C("Radiation increases the risk of lymphedema about {{c1::fivefold}} and acts {{c2::additively}} with surgery.",
  g70="Radiation has been associated with a 5 times increase in the risk of developing lymphedema and has an additive effect with surgery." + G70,
  a=["Radiation therapy (RT) in combination with surgery is also a well-known risk factor for development of lymphedema, increasing the risk of disease development by as much as fivefold." + N1], f=["G2"])
C("Weight loss interventions {{c1::reduce::reduce/increase}} the symptoms of secondary lymphedema.",
  g="Of significant note regarding obesity, there is strong evidence to support that weight loss interventions can reduce symptoms of secondary lymphedema." + G,
  g70="In the setting of obesity, a randomized controlled trial showed weight loss programs resulted in significant volume reduction of affected limbs." + G70,
  a=["Randomized clinical trials have shown that diet-induced weight loss over a 12-week period resulted in a significant reduction in arm volumes as compared to controls who did not lose weight." + N1], f=["N1_13"])
C("Obesity-induced lymphedema can develop above a BMI of {{c1::50}} and is likely above a BMI of {{c2::60}}.",
  x="[NELIGAN: spontaneous lower extremity lymphedema above BMI 59]",
  a=["Development of lymphedema in the super morbidly obese can occur above a BMI of 50 kg/m2, and is likely above a BMI of 60 kg/m2." + I,
     "Greene and colleagues have shown that massively obese patients (BMI >59) in some cases spontaneously develop lower extremity lymphedema." + N1], f=["N1_13"])
C("Obesity-related lymphedema may reverse in up to {{c1::50%}} of patients who lose weight to below a BMI of 50.",
  a=["It has been found that the lymphedema may be reversible in up to 50% of these patients with weight loss to a point below a BMI of 50 kg/m2." + I], f=["N1_13"])
C("A super obese patient with bilateral leg lymphedema who fails conservative care and nonsurgical weight loss is referred for {{c1::bariatric surgery}}.",
  a=["If the patient has not been able to lose weight through nonsurgical interventions, the most appropriate next step is referral to a bariatric center for possible weight loss surgery." + I], f=["N1_13"])
C("A blood pressure cuff, IV catheter, drain, or expander reconstruction {{c1::does not::does/does not}} meaningfully raise lymphedema risk.",
  a=["Compression from a blood pressure cuff is unlikely to cause lymphedema. Evidence is lacking that an intravenous catheter increases the risk for lymphedema. Tissue expander reconstruction or any breast reconstruction does not increase the risk for lymphedema and neither does drainage tube placement." + I],
  j="TIP: Benefits from avoidance of venipuncture, limb constriction, limb elevation, heat and cold, air travel, and use of compression while flying have not been substantiated in the literature, and these measures may only provide a theoretical benefit to patients." + J, f=["G2"])
C("Preventive measures for lymphedema with strong evidence are maintaining normal body weight and {{c1::supervised exercise}} programs.",
  j="Preventative measures for lymphedema with strong scientific evidence (levels I and II) include: Maintenance of normal body weight, Participation in supervised exercise programs" + J, f=["G8"])
C("Secondary lymphedema can result from brachioplasty and {{c1::medial thighplasty}}.",
  j="Secondary lymphedema can also result from brachioplasty and medial thighplasty." + J,
  a=["In the medial thigh, where the greater saphenous vein is located deep to the superficial fascial system, the lymphatic collectors were found both superficial and deep to this fascia. This may suggest that even superficial excision of fat in the medial thigh could potentially compromise lymphatic drainage." + FL], f=["NT475"])
C("Women with mutations in the gene for connexin 47 or {{c1::hepatocyte growth factor}} have higher lymphedema risk after mastectomy and ALND.",
  a=["Finegold et al. found that women with mutations in the gene encoding for connexin 47 or hepatocyte growth factor have a significantly increased risk of developing lymphedema after mastectomy and axillary lymph node dissection as compared with normal controls." + N1], f=["G2", "TN28_1"])

# ======================================================== natural history and complications
C("Lymphedema is a {{c1::progressive}} disease when left untreated.",
  g="While each patient’s trajectory is different, it is important to share that lymphedema is a progressive disease when left untreated." + G, f=["J1", "N1_13"])
C("Left untreated, lymphatic dysfunction increases the risk of {{c1::cardiovascular}} and chronic inflammatory diseases.",
  g="Furthermore, left untreated, lymphatic dysfunction can increase a patient’s risk of developing cardiovascular and chronic inflammatory diseases." + G, f=["J1"])
C("The earliest symptom of lymphedema is often a sense of {{c1::heaviness}}, before swelling appears.",
  a=["Contrary to common belief, swelling should not be considered the earliest symptom of lymphedema. Before swelling occurs, the prodrome of lymphedema reported by many patients is a sense of heaviness." + N33],
  f=["TN331", "N1_17"])
C("In upper extremity lymphedema, compression of the {{c1::ulnar}} nerve impairs fine motor tasks such as buttoning shirts.",
  a=["In lymphedema of the upper extremity, compression of the ulnar nerve impairs the ability to perform fine motor movements such as buttoning shirts, combing hair, etc." + N33], f=["TN331", "N5_1"])
C("Cellulitis in lymphedema can progress to sepsis, so treatment starts {{c1::immediately}} with oral antibiotics.",
  x="low threshold for IV antibiotics",
  m="Cellulitis: Can progress aggressively to sepsis and death. Initiate treatment immediately with oral antibiotics. Have low threshold to start IV antibiotic treatment." + M, f=["G2", "TN331"])
C("Prophylactic antibiotics are an option in lymphedema with more than {{c1::three}} episodes of cellulitis per year.",
  m="Consider prophylactic antibiotics in patients who have greater than three episodes of cellulitis per year" + M, f=["G2", "TN331"])
C("In lymphedema, cellulitis typically has a rapid onset, with systemic symptoms within {{c1::24 hours}}.",
  j="Cellulitis: Usually very rapid onset, with systemic symptoms within 24 hours (may precede the appearance of significant cellulitis to the affected extremity)" + J, f=["G2", "TN331"])
C("Erysipelas is a {{c1::streptococcal}} dermal infection.",
  j="Erysipelas: Streptococcal dermal infection" + J, f=["G2", "TN331"])
C("Lymphangitis is infection of the lymphatic vessels that starts {{c1::distally}}.",
  j="Lymphangitis: Infection of the lymphatic vessels that starts distally" + J, f=["G2", "TN331"])
C("Lymphangiosarcoma appears as bruising with multiple {{c1::blue-red subcutaneous nodules}} in the affected limb.",
  j="Lymphangiosarcoma: Rare malignant tumor associated with chronic lymphedema. Appears as bruising with multiple blue-red subcutaneous nodules in the affected extremity" + J, f=["ANGIO"])
C("Mean survival with lymphangiosarcoma ranges from {{c1::8 to 15 months}}.",
  j="Mean survival ranges from 8 to 15 months" + J,
  a=["Despite a historical 5-year survival of less than 1%, cure rates may be improving." + I], f=["ANGIO"])
C("Lymphangiosarcoma occurs in under {{c1::1%}} of lymphedema patients, so all concerning lesions are biopsied.",
  m="Lymphangiosarcoma (&lt;1% incidence): Must biopsy all concerning lesions" + M, f=["ANGIO"])
C("Stewart-Treves syndrome is best treated by {{c1::wide local excision or amputation}}.",
  x="hyperbaric oxygen contraindicated<br>skin-only excision needs margins of at least 1 cm",
  a=["Stewart-Treves Syndrome: cutaneous angiosarcoma that develops in the setting of chronic lymphedema. Best treated by wide local excision or amputation." + PE,
     "Therapeutic options for lymphangiosarcoma are not standardized but include radical ablative surgery and isolated limb perfusion with tumor necrosis factor and melphalan. Hyperbaric oxygen may accelerate growth and is contraindicated." + I], f=["ANGIO"])
C("Massive localized lymphedema, a complication of morbid obesity, most commonly occurs on the {{c1::medial thigh}}.",
  x="also called pseudosarcoma<br>also seen in the abdominal pannus",
  j="Massive local edema, also called pseudosarcoma. In severely obese patients, folds of fat compress lymphatics and lead to edema, thickened epidermis, and dermal fibrosis. Most common location is the medial thigh, but can also occur in abdominal pannus" + J, f=["N1_13"])
C("Massive localized lymphedema of the mons with recurrent cellulitis is treated by {{c1::resection}} with negative pressure wound therapy.",
  a=["Massive localized lymphedema (MLL) is an emerging complication of morbid obesity. Resection is indicated for restoration of mobility, prevention of recurrent infections, or if there is a question of malignancy." + I], f=["N1_13"])
C("Panniculus morbidus with lymphedema and ulceration is treated by conservative panniculectomy with {{c1::primary closure}}.",
  a=["The correct procedure to perform in the scenario described is a conservative panniculectomy with primary closure, although some authors have recently advocated using a negative pressure wound dressing in addition to partial primary closure." + I], f=["N1_13"])
C("First-line surgery for penile and scrotal lymphedema is {{c1::excision of overgrown skin and subcutaneous tissue}}.",
  x="liposuction, LVA, and VLNT are not effective for penile or scrotal disease",
  a=["First-line surgical intervention for penile and/or scrotal lymphedema is resection of the overgrown skin and subcutaneous tissue." + I,
     "Excision of overgrown skin and subcutaneous tissue is the first-line surgical treatment for penile and/or scrotal lymphedema" + RP], f=["NT7"])

# ======================================================== history and examination
C("Bilateral lower extremity edema is more likely {{c1::systemic}}, whereas unilateral edema suggests venous insufficiency or lymphedema.",
  a=["Other conditions may cause peripheral edema, but in general bilateral lower extremity edema is caused by systemic disease. Unilateral edema is more likely a result of venous insufficiency or lymphedema." + I,
     "Bilateral LE edema is more likely to be systemic, whereas unilateral edema is more likely to be related to venous insufficiency or lymphedema" + RP], f=["G1", "NT475"])
C("A positive {{c1::Stemmer}} sign is the inability to pinch the skin at the base of the dorsum of the second toe.",
  j="Positive Stemmer’s sign (inability to grasp the skin of the dorsum of the second digit of the feet)" + J,
  m="Positive stemmer sign: Inability to grasp the base of the second toe or finger due to thickening of the subcutaneous tissues." + M,
  a=["Stemmer sign: inability to grasp skin on dorsum of second digit of foot" + PE, "A positive Stemmer sign indicates an inability to pinch the base of the dorsum of the second toe." + I],
  f=["G1", "O47_1"])
C("The Stemmer sign is {{c1::negative}} in venous insufficiency.",
  a=["Venous insufficiency can also result in extremity swelling, but it is usually associated with skin changes, pruritus, and hemosiderin deposits. Additionally, the Stemmer sign is negative in venous insufficiency." + I], f=["G1"])
C("A positive Stemmer sign {{c1::is not::is/is not}} required to diagnose lymphedema, because the hands or feet can be spared.",
  a=["A positive Kaposi–Stemmer sign is a sensitive predictor for primary and secondary lymphedema of the arms or legs. However, a positive sign is not required for diagnosis since in some patients with extremity lymphedema the hands or feet are spared from swelling." + N1], f=["G1"])
C("Classic signs of lymphedema are peau d'orange skin, a positive Stemmer sign, and {{c1::blunted}} digits.",
  a=["Classic signs include peau d’orange changes in skin, inability to tent the skin over the toes (Stemmer sign), and blunted appearance of the digits." + I],
  j="Peau d’orange skin changes caused by direct swelling of the dermis. Blunting of the involved digits" + J, f=["G1", "TN331"])
C("Venous insufficiency, unlike lymphedema, shows pruritus, varicosities, and {{c1::hemosiderin}} deposits.",
  a=["Venous insufficiency can also result in extremity swelling, but it is usually associated with skin changes, pruritus, and hemosiderin deposits. Patients may also have symptoms of varicosities and ulceration." + I,
     "Evidence of varicosities, and hemosiderin staining suggest venous disease and may exclude the patient from LVA or VLNT." + FL], f=["N1_17", "TN331"])
C("Myxedema is distinguished from lymphedema by dry rough skin, thinning hair, reduced sweating, and {{c1::yellowish}} skin.",
  a=["Myxedema is typically associated with thyroid disease and can be distinguished from lymphedema by finding dry and roughened skin, dry thinning hair, reduced sweat production, and yellowish skin." + I], f=["N1_17", "TN331"])
C("Only {{c1::75%}} of patients referred to a lymphedema specialist actually had lymphedema.",
  j="In a recent study, only 75% of patients referred to a lymphedema specialist actually had lymphedema" + J,
  a=["Consequently, an estimated 27%–33% of patients are misdiagnosed with and treated for lymphedema – some for years – while early lymphedema may go undetected and untreated." + N33], f=["N1_17", "TN331"])
C("Lymphedema fluid has a protein content of {{c1::1 to 5 g/dL}}.",
  m="Fluid protein content is 1 to 5 g/dL" + M, f=["J1"])
C("In lower extremity lymphedema, examination includes the {{c1::perineum}}, since the disease often extends there.",
  g="Similarly, assessment of adjacent regions including the chest wall for upper extremity lymphedema and the perineum for lower extremity lymphedema is important as the disease will often extend into these anatomic regions." + G, f=["G1"])
C("In upper extremity lymphedema, examination includes the {{c1::chest wall}}, since the disease often extends there.",
  g="Similarly, assessment of adjacent regions including the chest wall for upper extremity lymphedema and the perineum for lower extremity lymphedema is important as the disease will often extend into these anatomic regions." + G, f=["G2"])
C("Fluid or solid predominance is assessed by asking whether the limb ever shrinks to {{c1::normal}} with compression or elevation.",
  a=["Fluid or solid predominance can be assessed by asking the patient if the limb ever shrinks to normal with compression or elevation. Such significant fluctuation in limb size indicates reversible, fluid-predominant disease." + N33], f=["A331", "V3.2.11"])

# ======================================================== measurement
C("The most widely used lymphedema assessment tool is circumferential measurement with {{c1::nonstretch flexible}} tape.",
  g="Circumferential limb measurements using nonstretch flexible tape are the most widely used assessment tool in clinical practice." + G, f=["N1_14", "O34_1"])
C("Fixed landmarks for circumferential measurement are the patella and ankle in the leg and the {{c1::radial styloid and elbow}} in the arm.",
  g="Using fixed landmarks for interval measurements, such as the patella and ankle in the lower extremity or radial styloid and elbow in the upper extremity, can reduce error and allows reproducibility." + G, f=["N1_14", "O34_1"])
C("The older definition of lymphedema as a {{c1::2 cm}} or greater increase in circumference has given way to limb volume.",
  g="Importantly, the previously accepted definition of lymphedema as a 2 cm or greater increase in circumference has given way to the reliability of assessing extremity volumes." + G,
  a=["Circumference measurements are performed at distinct anatomic locations (e.g., 5 cm above and below the olecranon) and a difference of more than 2 cm is considered diagnostic." + N1], f=["N1_14"])
C("The {{c1::truncated cone}} formula converts circumferential measurements to limb volume.",
  g="Even with circumferential measurements, the truncated cone formula allows for conversion to volume. Excess volume is calculated as percentage difference compared with the normal side." + G,
  a=["Limb volumes can also be calculated by measuring limb circumferences at 4 cm intervals from the wrist to 44 cm proximally and using the truncated cone formula as described by Brorson." + N1], f=["N1_14", "N1_15"])
C("A {{c1::10%}} volume change compared with the normal side is the cutoff for lymphedema.",
  x="[GRABB: 10%, or 200 cm3 in the arm by water displacement; JANIS: 2 cm, 200 mL, or 5% volume change]",
  g="In general, a 10% volume change is considered a cutoff point for lymphedema (200 cm3 for upper extremity using water displacement)." + G,
  j="Volume excess, usually assessed by circumferential limb measurements or volume displacement with a difference of 2 cm, volume difference of 200 mL, or 5% volume change" + J,
  a=["Volume differences of 200 mL or 10% are the threshold for lymphedema diagnosis." + N1,
     "A 10% difference in volume between the affected and unaffected limbs is consistent with a clinical diagnosis of lymphedema." + N47], f=["N1_14"])
C("By water displacement, an excess of {{c1::200}} mL in the arm defines lymphedema.",
  g="In general, a 10% volume change is considered a cutoff point for lymphedema (200 cm3 for upper extremity using water displacement)." + G,
  a=["Water displacement testing, whereby the affected limb is submerged into large containers, is highly precise, albeit cumbersome. Volume in excess of 200 cc (compared to normal side) is considered diagnostic." + OT("P7-47")], f=["N1_14"])
C("Lymphedema is mild under {{c1::20%}} excess limb volume, moderate at 20-40%, and severe over {{c2::40%}}.",
  g="Mild lymphedema is considered as &lt;20% excess limb volume, moderate lymphedema is defined as a 20% to 40% excess volume, and severe lymphedema is defined as >40% excess volume." + G,
  j="Minimal: &lt;20% volume excess. Moderate: 20–40% volume excess. Severe: >40% volume excess" + J, f=["N1_14"])
C("The American Physical Therapy Association grades lymphedema as mild under {{c1::3 cm}} and severe over {{c2::5 cm}} of circumferential difference.",
  g="The American Physical Therapy Association utilizes a maximal circumferential difference &lt;3 cm, 3 to 5 cm, and >5 cm to grade mild, moderate, and severe lymphedema, respectively." + G, f=["N1_14"])
C("Cheng grading compares circumference at 10 cm above and below the elbow, 15 cm above and below the {{c1::knee}}, and 10 cm above the ankle.",
  g="The Cheng lymphedema grading system bases its five-grade scheme on differential circumference at distinct anatomic landmarks (eg, 10 cm above and below the elbow joint in upper limbs) between the affected and unaffected limbs." + G,
  f=["O34_1", "TG112_2"])
C("In Cheng grading, lymphoscintigraphy shows partial occlusion in grades 0 and I and {{c1::total}} occlusion from grade II on.",
  g="Table 112.2 Cheng's lymphedema grading system: grades 0 and I partial occlusion, grades II to IV total occlusion." + G, f=["O34_1", "TG112_2", "TO34_1"])
C("Cheng grade I lymphedema, a 10-19% circumferential difference, is managed with {{c1::LVA}}, liposuction, or decongestive physiotherapy.",
  a=["Cheng’s grading: grade I, mild, 10–19%, partial occlusion, management LVA, liposuction, CDP; grade II, moderate, 20–29%, total occlusion, VLNT, LVA." + OT("P4-34")], f=["O34_2", "O34_1"])
C("Cheng grade IV lymphedema, over 40% circumferential difference, is managed with {{c1::Charles procedures and VLNT}}.",
  a=["Cheng’s grading: grade III, severe, 30–39%, VLNT + additional procedure; grade IV, very severe, >40%, Charles procedures and VLNT." + OT("P4-34")], f=["O34_2", "O34_1"])
C("Perometry converts circumferential measurements at {{c1::3 mm}} intervals into a summed limb volume.",
  g="The device utilizes a computer program to convert circumferential measurements at 3-mm intervals to a summed volume. Although costly in comparison with circumferential measurements, the perometer produces volumes in seconds and is highly reproducible." + G, f=["N1_15"])
C("{{c1::Water displacement}} is the standard for limb volume but is hard to use clinically.",
  g="Although water displacement (ie, the volume of water displaced by limb when immersed in water tank) is the standard for assessing limb volume as it is reliable and reproducible, it is a challenging modality to implement clinically amid time constraints and hygienic concerns." + G, f=["N1_14"])
C("Volume measurements are more sensitive and specific than {{c1::circumference}} measurements.",
  a=["Volume measurements are more sensitive and specific and therefore considered superior to circumference measurements." + N1], f=["N1_14", "N1_15"])
C("Bioimpedance spectroscopy measures {{c1::extracellular}} fluid, since its low-level current does not enter cells.",
  g="BIS assesses lymph fluid change by measuring the impedance to a low-level electric current traveling through the body. This current travels exclusively through the extracellular fluid, as it is not permeable inside the cells." + G, f=["N1_16"])
C("In bioimpedance spectroscopy, impedance to current {{c1::decreases::increases/decreases}} as extracellular volume increases.",
  g="As the extracellular volume increases, impedance to current flow decreases." + G,
  g70="This technique essentially measures the fluid within the extremity as the opposition to the flow of electric current is inversely proportional to the fluid within the tissue." + G70, f=["N1_16"])
C("Bioimpedance spectroscopy is used mainly for surveillance of {{c1::subclinical}} lymphedema in high-risk patients.",
  g="Of note, this method of edema assessment is primarily described in surveillance of high-risk patients for the development of subclinical lymphedema and is not routinely described for the tracking of patients with active long-standing lymphedema." + G, f=["N1_16"])
C("An L-Dex score of {{c1::7}} or higher now indicates clinical lymphedema.",
  x="historically 10 or greater<br>subclinical lymphedema: 6.5 and higher",
  a=["Historically, an L-DEX score of 10 or greater was consistent with a diagnosis of lymphedema but more recently a score of 7 or higher has been used as the new threshold indicative of clinical lymphedema with subclinical lymphedema occurring at a score of 6.5 and higher." + N1], f=["N1_16"])
C("Data from different limb measurement modalities {{c1::are not::are/are not}} interchangeable, so one tool is used consistently.",
  g="Regardless of which modality or modalities are used, it is important that the same tools are used consistently with patients. Data generated between modalities are not interchangeable." + G, f=["N1_14"])
C("The standardized pitting test presses the thumb for 1 to 2 minutes in the arm and up to {{c1::3 minutes}} in the leg.",
  a=["To standardize the pitting test, an examiner should press as hard as tolerable by the patient with the thumb on the region to be investigated for 1–2 minutes for arms and up to 3 minutes in legs. The amount of depression is estimated in millimeters." + N35], f=["V3.5.11", "P1"])

# ======================================================== imaging
C("{{c1::Lymphoscintigraphy}} remains the standard imaging study for lymphatic function and drainage.",
  g="Lymphoscintigraphy remains the standard of imaging procedures to demonstrate lymphatic function and drainage patterns." + G,
  g70="Nuclear medicine lymphoscintigraphy is the standard and definitive test in achieving a diagnosis of lymphedema." + G70,
  m="Lymphoscintigraphy (Gold standard test): Sensitivity: 97%; specificity: 100%" + M,
  a=["The most appropriate test to confirm the diagnosis of lymphedema is lymphoscintigraphy." + I], f=["V3.2.1", "N5_4", "TN322"])
C("Lymphoscintigraphy is {{c1::96%}} sensitive and 100% specific for lymphedema.",
  x="[MICHIGAN: 97% sensitive; NELIGAN: 92-96% sensitive]",
  m="Lymphoscintigraphy (Gold standard test): Sensitivity: 97%; specificity: 100%" + M,
  a=["The test is 96% sensitive and 100% specific for lymphedema." + I,
     "Studies suggest it is 92–96% sensitive and 100% specific in the diagnosis of lymphedema." + N47], f=["V3.2.1", "N5_4"])
C("Lymphoscintigraphy tracks a peripherally injected {{c1::Tc-99m}}-labeled tracer through the lymphatics into nodal basins.",
  g="Scintigraphy is typically performed by nuclear medicine physicians who track a small amount of peripherally injected Tc-99m labeled tracer, following its movement through the lymphatic channels and its uptake into lymph node basins." + G, f=["V3.2.1", "N5_4"])
C("On lymphoscintigraphy, dermal backflow and failure to reach a proximal nodal station within {{c1::45 to 60 minutes}} indicate lymphatic dysfunction.",
  g="While it is generally accepted that dermal backflow and failure of drainage to a proximal nodal station within 45 to 60 minutes represents lymphatic dysfunction, there remains significant variability in tracers used, imaging protocols, patient preparation, and subjectivity in interpretation." + G, f=["N5_4", "V3.2.1"])
C("The lymphoscintigraphy transport index ranges from 0 when optimal to {{c1::45}} when lymph flow is compromised.",
  j="Calculation of Transport Index semiquantitatively characterizes severity of lymphedema. Measures speed of uptake of contrast agent and time interval to travel to nodal basin" + J,
  a=["The lymphatic transport index (TI) is calculated considering the parameters observed on LS images. TI values range between 0 (optimal) and 45 (compromised lymph flow)." + N32], f=["V3.2.2", "V3.2.1"])
C("Lymphoscintigraphy has poor resolution, about {{c1::1.5 cm}}, and exposes the patient to ionizing radiation.",
  a=["Compared to current technologies, LS images are poorly defined (spatial resolution: ~1.5 cm) and may not give sufficient information on the lymph vessels and nodes." + N32], f=["V3.2.1", "TN322"])
C("The sensitivity of lymphoscintigraphy for {{c1::early}}-stage lymphedema is low, 0.61.",
  a=["Recent reports have suggested that the sensitivity of lymphoscintigraphy (0.61) for early stage lymphedema is lower than other methods, such as magnetic resonance imaging (MRI) and ICG lymphangiography." + N1], f=["V3.2.1", "TN322"])
C("Lymphoscintigraphy is generally {{c1::not::is/is not}} useful for planning lymphaticovenular anastomoses.",
  j="Poor resolution prohibits anatomic evaluation and is unable to quantify changes in the limb. Generally not useful in planning lymphaticovenular anastomoses" + J, f=["V3.2.1"])
C("After lymph node transplantation, lymphoscintigraphy can confirm {{c1::function}} of the transplanted nodes.",
  g="Given the power of lymphoscintigraphy to provide functional data, it can be used after lymphatic surgery, for example, after lymph node transplantation, to confirm function of the transplanted lymph nodes." + G, f=["V3.2.1"])
C("Contrast lymphangiography is rarely used because it is tedious and can {{c1::worsen fibrosis}}.",
  j="Contrast lymphography: Rarely used because it is difficult and tedious, can worsen fibrosis, and is associated with adverse reactions" + J,
  m="Lymphangiogram: Can cause worsening of disease due to injection of contrast." + M, f=["N1_12", "TN322"])
C("MRI shows the extent of edema and {{c1::fat hypertrophy}} in the limb without ionizing radiation.",
  g="Specifically, this modality provides high-resolution anatomical detail of the extent and distribution of edema and fat hypertrophy in an affected limb while avoiding exposure to ionizing radiation. MRI is used as diagnostic tool to differentiate between fluid- and fat-dominant disease prior to planning surgical or nonsurgical interventions." + G, f=["V3.2.14", "N1_13"])
C("The imaging study most helpful to confirm fibrofatty tissue hypertrophy in lymphedema is {{c1::MRI}}.",
  g="MRI is used as diagnostic tool to differentiate between fluid- and fat-dominant disease prior to planning surgical or nonsurgical interventions." + G,
  a=["Patients with severe fibrosis and fat deposition benefit mainly from debulking procedures, and patients with severe fluid accumulation require physiologic reconstruction." + N32], f=["V3.2.14", "N1_13"])
C("The disadvantage of MRI in lymphedema is that it is static and gives no {{c1::functional}} information.",
  g="The disadvantage with MRI is the static nature of the imaging. MRI does not currently provide functional information regarding the lymphatic system." + G, f=["V3.2.14"])
C("MR lymphangiography delineates lymphatic channels with superior {{c1::resolution}} to lymphoscintigraphy.",
  g="An even newer approach, magnetic resonance lymphangiography, offers the ability to delineate specific lymphatic channels with superior resolution to lymphoscintigraphy while providing the anatomic orientation of the channels." + G,
  g70="Magnetic resonance (MR) lymphangiogram is a useful adjunct to obtain detailed, high-definition images of the lymphatic anatomy and proves useful in developing a surgical plan." + G70, f=["V3.2.13", "P2"])
C("MR lymphangiography uses {{c1::gadolinium}} injected into the web spaces.",
  g70="Gadolinium is injected into the web spaces of the hand; scans are completed in early and late phases to provide anatomic information." + G70, f=["V3.2.13"])
C("In MR lymphangiography, IV {{c1::ferumoxytol}} suppresses the venous signal so that only lymphatics appear.",
  j="Intravenous ferumoxytol injection can be used to identify veins and eliminate these signals in final image production" + J,
  a=["MR-Lymphangiogram: high resolution imaging of lymphatic system. Injection of ferumoxytol can help distinguish lymphatics from veins" + PE], f=["V3.2.13", "P2"])
C("On MR lymphangiogram, lymphatic channels look {{c1::beadlike}}, whereas veins look smoother.",
  a=["Magnetic resonance lymphangiogram showing (A) veins with a smoother appearance and (B) lymphatic channels with beadlike characteristics." + PE], f=["P2"])
C("Chronic lymphedema shows a {{c1::honeycomb}} pattern in the epifascial compartment on MRI and CT.",
  j="In chronic lymphedema, the characteristic pattern of “honeycombing” in the epifascial compartment is noted. Computed tomography (CT): Shows honeycombing and location of edema but is not as precise as MRI" + J,
  a=["There is commonly a “honeycomb” appearance above the deep subcutaneous fascia." + OT("P7-46")], f=["V3.2.14"])
C("ICG lymphography visualizes superficial lymphatic vessels with an optical tracer and a {{c1::near-infrared}} camera.",
  g="Indocyanine green (ICG) lymphography has become a vital imaging study for the diagnosis and management of lymphedema. ICG lymphography uses an optical tracer agent to visualize superficial lymphatic vessels utilizing a near-infrared camera." + G,
  f=["V3.2.3", "G70_3"])
C("The greatest limitation of ICG lymphography is its depth of penetration, limited to {{c1::2 cm}} beneath the skin.",
  x="[GRABB: 2 cm; NELIGAN: 1.5-2 cm; OPERATIVE TECHNIQUES: about 1 cm]",
  g="The greatest limitation of ICG lymphography is its depth of penetration, which is limited to 2 cm beneath the skin surface." + G,
  g70="This technique provides appropriate information of the superficial lymphatic channels, typically visualizing to a depth of about 2 cm from the skin." + G70, f=["V3.2.3", "TN322"])
C("On ICG lymphography, {{c1::linear}} channels are normal anatomy, and splash, stardust, and diffuse patterns mark progression.",
  g="Specifically, linear channels represent normal anatomy while backflow patterns of splash, stardust, and diffuse morphologies represent the progression of disease." + G,
  j="Linear patterns relate to normal lymphatics, while splash, stardust, and diffuse patterns indicate increasing severity of lymphedema and fibrosis" + J, f=["V3.2.4", "V3.2.5", "O45_2"])
C("ICG dermal backflow patterns progress from splash to {{c1::stardust}} to {{c2::diffuse}}.",
  g="Disease progression on ICG lymphography is demonstrated as backflow of the tracer. Specifically, linear channels represent normal anatomy while backflow patterns of splash, stardust, and diffuse morphologies represent the progression of disease." + G,
  f=["V3.2.5", "V3.3.1", "O45_2"])
C("The ICG {{c1::splash}} pattern reflects valvular collapse between precollectors and collectors in early lymphedema.",
  g70="A splash pattern is seen in early-stage lymphedema and is because of valvular collapse between lymphatic precollector and collector vessels resulting in reverse flow." + G70, f=["V3.2.5", "V3.3.1"])
C("The ICG {{c1::stardust}} pattern reflects valvular damage with extravasation of lymph from vessels.",
  g70="The stardust pattern is seen in progressive disease and is associated with valvular damage with resultant extravasation of lymph from vessels." + G70, f=["V3.2.5", "G70_3"])
C("The ICG {{c1::diffuse}} pattern marks late irreversible lymphedema with severely damaged valves and stenosed channels.",
  g70="A diffuse pattern is typically seen with late-stage, irreversible lymphedema in which lymphatic valves and channels are severely damaged causing thickening of the vessel wall and stenosis of the lumen." + G70, f=["V3.2.5", "V3.3.1"])
C("Linear lymphatics on near-infrared imaging suit {{c1::LVA}}, whereas stardusting suits VLNT to that area.",
  g70="Linear lymphatic channels visualized on imaging are amenable to lymphovenous anastomosis (LVA), whereas deposition of lymph in the tissues seen with stardusting on imaging is better served with vascularized lymph node transfer (VLNT) to that area." + G70,
  f=["V3.2.7", "A331"])
C("Without MR lymphangiography, the imaging option to evaluate lymphatic anatomy is {{c1::near-infrared imaging}} in clinic.",
  g70="Near-infrared imaging with PDE device (commonly known as SPY) allows for detailed visualization of lymphatic anatomy and characteristic patterns that will provide the surgeon with information on which reconstructive anatomic surgery would best address the patient’s needs." + G70,
  f=["G70_3", "V3.2.3"])
C("ICG lymphography can be done in clinic for diagnosis and in the operating room to plan {{c1::lymphovenous bypass}}.",
  g="Of note, ICG lymphography can be performed in the clinic setting to assist with diagnosis and in the operating room for operative planning especially in lymphovenous bypass procedures." + G,
  f=["V3.2.8", "G70_3"])
C("For lymphography, ICG is injected {{c1::intradermally}}, an off-label use of a drug approved for intravenous injection.",
  a=["It is approved in an aqueous solution for intravenous administration only. For lymphography, it has to be introduced intradermally as an off-label use." + N32,
     "Although this is an off-label use of ICG, which is currently approved by the US Food and Drug Administration for intravenous injection, pathologic changes such as splash/stardust/diffuse patterns demonstrated on ICG were shown to be present even in early-stage disease." + N1], f=["V3.2.3"])
C("For lymphography, ICG binds preferentially to {{c1::HDL and LDL}} lipoproteins and emits near-infrared light.",
  a=["Pharmacokinetically, it binds preferentially to HDL and LDL lipoproteins. Bonded ICG molecules undergo a selective lymphatic uptake, and they emit near-infrared (NIR) light upon excitation by a laser light source." + N32], f=["V3.2.3"])
C("ICG contains sodium iodide, so it is avoided in patients with {{c1::thyroid}} tumors or hyperactivity.",
  a=["The commercially available ICG probes contain sodium iodide, as they should not be used in patients with thyroid tumors or hyperactivity." + N32], f=["V3.2.3"])
C("For ICG lymphography of the limb, dye is commonly injected into the {{c1::second and fourth}} interdigital spaces.",
  a=["ICG can be injected into multiple sites in or around the lymphedema areas, commonly into the second and fourth interdigital spaces of the extremities." + N32,
     "ICG (indocyanine) dye is intradermally injected into the distal hand (often the 2nd and 4th web spaces)." + OT("P4-34")], f=["V3.2.3", "O34_T1"])
C("Dark shadows crossing the lymphatics on ICG lymphography are superficial {{c1::veins}}, used to plan LVA incisions.",
  a=["ICG lymphography of the dorsum of the foot shows a linear pattern, crossed over by shades, suggesting the presence of superficial veins." + N32,
     "Dark areas, which cross the lymphatics are typically veins that Chang uses as a guide to determine where to make the incisions." + FL], f=["V3.2.6"])
C("The optimal LVA site is at the border of the {{c1::linear}} and dermal backflow patterns on ICG lymphography.",
  a=["Our approach is to favorably position LVA sites at the border of linear and dermal backflow patterns, or on the overlapping regions of early ICG and late dermal backflow patterns." + N32], f=["V3.2.7"])
C("On ICG lymphography, normal arm lymphatics run along the course of the {{c1::cephalic}} vein.",
  a=["Normal uptake demonstrates a clear linear pattern running longitudinally toward the proximal arm and ultimately to the axilla, within a few minutes. The normal course of in-line lymphatics occurs near/along the course of the cephalic vein." + N47], f=["N5_3", "NT407"])
C("High-frequency ultrasound can locate lymphatic targets and appropriately sized {{c1::veins}} for lymphovenous anastomosis.",
  g="A more recent implementation of high-frequency ultrasonography (HF U/S) has contributed to further precision in identifying lymphatic targets and recipient veins. HF U/S allows for visualization of dilated lymphatic channels including characterization of the vessel walls and level of disease. Importantly, this technique can also locate appropriately sized adjacent veins for anastomosis." + G, f=["V3.2.10", "V3.2.12"])
C("High-frequency ultrasound added to ICG gives {{c1::faster::faster/slower}} operative times for dissecting lymphatics and veins.",
  g="Clinically, and not surprisingly, implementation of HF U/S compared with ICG alone has demonstrated faster operative times for dissecting lymphatic vessels and veins." + G, f=["V3.2.12"])
C("On ultrasound, lymph vessels appear {{c1::hypoechoic}}, intermittent, and misshapen.",
  a=["Lymph vessels appear as hypoechoic, intermittent, spicular misshapen structures on ultrasound images." + N32], f=["V3.2.9", "TN321"])
C("On high-frequency ultrasound, nerves have a {{c1::honeycomb}} structure with a straight course.",
  a=["Nerves: honeycomb structure: hypoechoic spots embedded in a hyperechoic background; straight course; round/oval shape." + N32], f=["TN321", "V3.2.9"])
C("Among NECST lymphatic types, the {{c1::ectasis}} type is easiest to find on ultrasound and predicts better LVA results.",
  a=["Among the normal-, ectasis-, contraction-, sclerosis-type lymph vessels (NECST histological classification), the ectasis type is the easiest to find with ultrasound. When selecting ectasis-type lymphatics for LVA surgery, the postoperative lymphedema reduction is likelier." + N32], f=["V3.2.10", "N1_18"])
C("Venous pathology must be evaluated and treated {{c1::first}} before physiologic lymphatic reconstruction.",
  a=["First, venous pathology has to be evaluated and treated, if present. A significant number of extremity lymphedema patients (ranging from 4.6% to 15.4%) are proved to have concomitant venous outflow abnormalities." + N32], f=["A321", "TN322"])
C("The most used lymphedema patient-reported outcome measure is the {{c1::LYMQOL}}.",
  g="Most studies use the lymph quality of life PROM for limb lymphedema assessment (LYMQOL). An example of a validated BCRL-specific PROM is the upper limb lymphedema-27 (ULL-27) questionnaire." + G, f=["TN28_3", "G8"])
C("A validated breast cancer-related lymphedema PROM is the upper limb lymphedema-{{c1::27}} questionnaire.",
  g="An example of a validated BCRL-specific PROM is the upper limb lymphedema-27 (ULL-27) questionnaire." + G, f=["TN28_3", "G8"])

C("Microscope-integrated laser tomography shows lymphatic {{c1::valves}} in almost half of cases, so they can be spared during LVA dissection.",
  a=["Microscope-integrated LT has an extremely high resolution (&lt;4 μm) with a low penetration (2.5 mm). It depicts wall thickness, diameter, and the number of the lumen of lymph vessels after skin incision, just before dissection. It can reveal lymphatic valves in almost half of cases (44.7%), so the surgeon can avoid damaging them during dissection." + N32],
  f=["V3.2.15"])
C("Photoacoustic imaging detects ICG-containing lymph vessels to a depth of about {{c1::2.5 cm}}.",
  a=["Photoacoustic imaging (PAI) is an emerging modality, visualizing light-absorbing particles. Although the low quantum yield of ICG is a drawback in NIRF lymphography, it is favorable in photoacoustic imaging, since absorbed light generates more heat. Lymph vessels containing ICG can be detected up to the depth of around 2.5 cm." + N32],
  f=["V3.2.16"])

# ======================================================== staging
C("The most popular lymphedema staging system is that of the {{c1::International Society of Lymphology}}.",
  g="The most popular staging system remains the International Society of Lymphology staging system. The staging system goes from 0 to 3 and is based on soft tissue changes in the limb and the reversibility of swelling with limb elevation." + G,
  f=["G70_1", "TG112_1", "TG70_1"])
C("ISL stage {{c1::0}} lymphedema is latent, with impaired lymph transport but no evident swelling.",
  g="Stage 0 is latent or subclinical lymphedema despite impaired lymph transport." + G,
  j="Stage 0 (or Ia): Latent or subclinical condition. No edema is evident, but lymph transport is impaired." + J,
  a=["Stage 0 (or Ia): Latent or subclinical condition where swelling is not evident despite impaired lymph transport. It may exist months or years before overt edema occurs (Stages I–III)" + PE],
  f=["G70_1", "TG112_1", "TG70_1", "TP26_1", "TN28_2"])
C("ISL stage {{c1::1}} lymphedema is spontaneously reversible, with edema that resolves with limb elevation.",
  g="Stage 1 is reversible edema that resolves with limb elevation." + G,
  j="Stage I: Early accumulation of proteinaceous fluid (as compared to “venous” edema) with edema that resolves with limb elevation. Pitting edema can occur" + J,
  f=["P1", "N1_17", "TG112_1", "TP26_1"])
C("In ISL stage 2 lymphedema, limb elevation {{c1::does not::does/does not}} reduce the swelling.",
  g="Stage 2 is spontaneously irreversible lymphedema in which limb elevation does not reduce swelling and the pitting test can help differentiate between the fluid and fat content of the extremity." + G,
  a=["Stage 2 represents pitting edema that does not resolve with elevation, but no evidence of fibrotic skin changes. Late in Stage 2, the limb may not pit as excess fat and fibrosis begins." + I],
  f=["V3.5.11", "TG112_1", "TP26_1"])
C("Pitting edema that does not improve with elevation, with no fibrotic skin change, is ISL stage {{c1::2}}.",
  a=["A 43-year-old woman demonstrates pitting edema, which does not improve with limb elevation. Her skin feels otherwise normal, with no evidence of fibrotic change. The correct response is stage 2." + I],
  f=["V3.5.11", "TG112_1"])
C("ISL stage {{c1::2}} is the most frequently encountered stage in clinical practice.",
  g="Of note, stage 2 lymphedema is the most frequently encountered stage in clinical practice." + G, f=["TG112_1", "V3.5.11"])
C("Late ISL stage II loses its pitting because of fibrosis and {{c1::lymphadiposal}} tissue deposition.",
  j="Stage II: Limb elevation alone rarely relieves edema. Pitting may be present in early Stage II. Later, limb may not pit due to increased subcutaneous fat and progressive fibrosis" + J,
  a=["Stage II (late): Loss of pitting edema due to fibrosis and deposition of lymphadiposal tissue." + PE], f=["V3.5.11", "TP26_1"])
C("ISL stage 3, lymphostatic elephantiasis, shows severe fibrosis and {{c1::trophic}} skin changes.",
  x="acanthosis, hyperkeratosis, warty overgrowths",
  g="In stage 3, the patient demonstrates “elephantiasis” with severe fibrosis and trophic skin changes." + G,
  j="Stage III: Lymphostatic elephantiasis, pitting not always present. Trophic skin changes include acanthosis, hyperkeratosis, change in character and thickness of skin, continued fat and fibrotic accumulation, and warty overgrowths" + J,
  f=["N1_1", "O47_1", "G70_8", "TG112_1", "TG70_1", "TP26_1", "TN28_2"])
C("A single lymphedematous limb can have more than one {{c1::ISL stage}} present.",
  j="NOTE: A single limb may have more than a single stage present." + J, f=["N1_10", "TG112_1"])
C("ISL stage correlates {{c1::poorly::well/poorly}} with quality of life, limb volume difference, ICG stage, and bioimpedance.",
  a=["Recent studies have revealed that the International Society of Lymphology (ISL) stage does not correlate with quality of life (QoL), limb volume difference, indocyanine green (ICG) stage, and bioimpedance spectroscopy findings." + N32],
  f=["N1_10", "TN332", "TG112_1"])
C("In the MD Anderson ICG classification, stage {{c1::1}} shows many patent lymphatic vessels with minimal, patchy dermal backflow.",
  g="Figure 112.3. A. Stage 1: many patent lymphatic vessels, with minimal, patchy dermal backflow." + G,
  j="M.D. Anderson Lymphedema Classification Based on ICG Lymphangiography for Upper Extremity: Stage 1: Many patent lymphatic vessels, with minimal, patchy dermal backflow" + J,
  f=["G3", "N1_19", "TN28_5"])
C("In the MD Anderson ICG classification, stage 2 shows a moderate number of patent vessels with {{c1::segmental}} dermal backflow.",
  g="Figure 112.3. B. Stage 2: moderate number of patent lymphatic vessels, with segmental dermal backflow." + G,
  j="Stage 2: Moderate number of patent lymphatic vessels, with segmental dermal backflow" + J, f=["G3", "N1_19", "TN28_5"])
C("In the MD Anderson ICG classification, stage 3 shows few patent vessels with {{c1::extensive}} dermal backflow.",
  g="Figure 112.3. C. Stage 3: few patent lymphatic vessels, with extensive dermal backflow." + G,
  j="Stage 3: Few patent lymphatic vessels, with extensive dermal backflow involving the entire arm" + J, f=["G3", "N1_19", "TN28_5"])
C("In the MD Anderson ICG classification, stage {{c1::4}} shows no patent vessels and severe dermal backflow extending to the dorsum of the hand.",
  g="Figure 112.3. D. Stage 4: no patent lymphatic vessels seen, with severe dermal backflow involving the entire arm and extending to the dorsum of the hand." + G,
  j="Stage 4: No patent lymphatic vessels seen, with severe dermal backflow involving the entire arm and extending to dorsum of hand" + J, f=["G3", "G70_2", "N1_19", "TN28_5"])
C("In ICG dermal backflow staging, stage I is a splash pattern around the axilla or groin, and stage {{c1::V}} is a diffuse pattern.",
  a=["Indocyanine green appearance to classify severity of lymphedema: 0 no dermal backflow; I splash pattern around the axilla/groin region; V diffuse pattern." + OT("P7-46"),
     "ICG lymphographic patterns are categorized from normal linear pattern (stage 0) to abnormal dermal backflow patterns; splash (stage I), stardust (stages II–IV), and diffuse stardust (stage V) patterns with lymphedema progression of the lower extremity." + OT("P7-45")],
  f=["V3.3.1", "O45_2", "TO46_1"])
C("In ICG dermal backflow staging, stardust proximal to the elbow is stage II, distal to it stage III, and the entire limb stage {{c1::IV}}.",
  a=["Stage II stardust pattern proximal to the patella/elbow; stage III stardust pattern distal to the patella/elbow; stage IV stardust pattern in the entire limb." + OT("P7-46")],
  f=["V3.3.1", "TO46_1"])
C("Clinical- and image-based lymphedema staging systems all describe the same disease, and choice among them is largely {{c1::personal preference}}.",
  a=["Choice of scale is based largely upon personal preference; insufficient evidence exists to recommend one system over others. These scales all describe the same disease process." + N33], f=["TN332", "V3.3.1"])

# ======================================================== nonsurgical management
C("The standard of care for lymphedema remains {{c1::conservative therapy}}, with surgery serving as an adjunct.",
  g="Even during surgical consultations, emphasizing to patients that the standard of care remains conservative therapy and that surgery serves as an adjunct is important." + G,
  a=["While conservative treatments, including complete decongestive therapy and compression garments, remain the initial standard of care, innovative surgical techniques such as LVB and VLNT are novel adjuncts to care." + N47,
     "Rather than categorize CDT as first line and surgery as second line, we view them as two equivalent options in the right candidates." + N33],
  x="[CONFLICT: Neligan V4 ch3.3 treats CDT and surgery as two equivalent options in the right candidates]", f=["N5_2", "TN333"])
C("Lymphedema management begins with education on ideal body weight, exercise in a fitted garment, and {{c1::skin care}} with limb monitoring.",
  g="Management begins with educating the patient regarding various aspects of living with lymphedema such as the importance of maintaining an ideal body weight, the value of exercise while wearing a properly fitted garment, and the importance of caring for and monitoring their limb including skin care." + G,
  a=["Patients should be educated about lymphedema and its complications, and given responsibility for their own care." + OT("P7-46")], f=["N5_2"])
C("A lymphedema patient who adheres to nonsurgical care with stable objective limb measures is likely to {{c1::stabilize}} the disease without surgery.",
  g="As long as the patient actively participates in the nonsurgical management of their disease and obtains objective measures of their diseased limb at set time intervals to demonstrate stability of girth and edema, they are likely to stabilize their disease with nonsurgical management alone." + G,
  a=["In a compliant patient, this helps to slow down the progress of lymphedema." + OT("P7-46")], f=["N5_2"])
C("Even with aggressive nonsurgical therapy and full compliance, lymphedema {{c1::can::can/cannot}} still progress.",
  a=["Recent evidence suggests that even with aggressive nonsurgical therapy and a fully compliant patient, lymphedema disease progression can still occur resulting in morbidity." + PE], f=["V3.5.7", "N5_2"])
C("The four main components of active nonsurgical lymphedema management are compression, MLD, CDT, and {{c1::intermittent pneumatic compression}}.",
  g="Aside from education regarding exercise, ideal body weight, and methods of monitoring and preventing further insults to the affected limb, the four most discussed components of active nonsurgical management include compression therapy, MLD, CDT, and intermittent pneumatic compression (IPC), which are all administered in concert with a certified lymphedema therapist." + G,
  a=["The mainstays of non-surgical treatment are complete decongestive therapy (CDT), compression therapy, and advanced pneumatic compression pumps, which are most effective in symptom reduction in early-stage lymphedema." + N47,
     "Nonoperative management strategies include manual massage, complex decongestive physiotherapy (CDP), and compression garments." + OT("P4-34")], f=["N5_2"])
C("The most appropriate initial management of newly diagnosed lymphedema is {{c1::elevation and compression}}.",
  a=["In general, simpler methods are recommended for patients with newly diagnosed lymphedema, such as elevation and a compression garment, with or without manual lymphatic drainage or massage therapy." + I,
     "However, these should be reserved for patients who have failed conservative management with compression therapy, lifestyle modification, and therapeutic exercise." + I,
     "Compression and elevation: mainstay of management" + RP,
     "Elevation, compression, and intermittent pneumatic pump therapy useful, especially in early diagnosis" + H],
  m="Elevation with proper skin hygiene. Useful for most patients" + M, f=["A351", "N5_2"])
C("The most common indication for lymphedema surgery is {{c1::failure of medical management}}.",
  g="The surgical management of lymphedema should only be considered after nonsurgical optimization." + G,
  a=["By far, the most common approach to lymphedema (either primary or secondary) is medical management. However, the most common indication for surgery is failure of medical management." + I,
     "Surgery is generally recommended for patients who have failed conservative therapy." + I,
     "Although significant advances have been made in the surgical treatment of lymphedema, no surgical technique offers a cure, and an aggressive trial of nonsurgical therapy should first be done." + OT("P7-46")],
  f=["G9", "TN333"])
C("Lymphedema surgery is indicated for loss of function, frequent infections, failed conservative care, and significant {{c1::psychological morbidity}}.",
  m="Surgical management. Indications: Significant loss of function, Frequent infections, Failure of conservative/medical management, Significant psychological morbidity" + M,
  a=["Indications for surgical treatment include failed conservative therapy, grossly impaired limb function, debilitating extremity size and weight, recurrent lymphangitis (greater than 3 episodes of infection per year), and uncontrolled pain." + OT("P7-46")],
  f=["G9", "TN333"])
C("Recurrent lymphangitis with more than {{c1::three}} infections per year is an indication for lymphedema surgery.",
  a=["Indications for surgical treatment include failed conservative therapy, grossly impaired limb function, debilitating extremity size and weight, recurrent lymphangitis (greater than 3 episodes of infection per year), and uncontrolled pain." + OT("P7-46")],
  f=["G9", "TO46_3"])
C("Lymphedema surgery has traditionally followed a failed {{c1::3- to 6-month}} trial of CDT, a timeframe that is arbitrary.",
  a=["Surgery has traditionally been deemed a second-line treatment, to be offered after an unsuccessful 3- to 6-month trial of CDT. However, this timeframe is arbitrary." + N33,
     "Mounting evidence shows that early surgical intervention with LVB can delay, prevent, or even reverse lymphatic degeneration." + N33],
  f=["TN333", "A331"])
C("Operative rather than nonoperative lymphedema therapy favors patients who cannot afford or tolerate rigorous therapy, {{c1::younger}} patients, and advanced disease.",
  a=["Operative therapy: Patients who will not be able to afford or tolerate a rigorous nonoperative therapeutic regimen. Younger patients who may experience significant long-term benefit from reconstruction. Patients with advanced disease. Nonoperative therapy: Patients with the resources and willingness to commit to nonoperative long-term therapy. Poor surgical candidates." + N33,
     "In fact, CDT used preoperatively can optimize the limb and facilitate surgery." + N33],
  f=["G9", "TN333"])
C("{{c1::Compression garments}} are the mainstay of nonsurgical lymphedema management.",
  g="Compression garments are the mainstay in the nonsurgical management of lymphedema. Garments are either obtained over the counter or custom fitted." + G,
  a=["Decongestive physiotherapy and compression garments have been the most common nonsurgical treatment methods in reducing edema volumes, although they are not curative." + OT("P7-45")],
  f=["V3.5.6", "N5_2"])
C("Lymphedema compression garments loosen over time, so replacing them every {{c1::3 to 6 months}} is the standard of care.",
  g="Of note, garments will loosen over time and obtaining new garments every 3 to 6 months is considered the standard of care." + G,
  g70="To maintain the volume reduction long term, the patient must wear continuous compression therapy for their lifetime, with new compression garments ordered every 4 to 6 months to maintain adequate compression." + G70,
  x="[CONFLICT: Grabb ch70 gives every 4 to 6 months after liposuction]", f=["V3.5.6"])
C("Wearing over-the-counter compression garments overnight risks {{c1::ulceration}} and {{c2::deep vein thrombosis}}.",
  g="It is important to note that wearing over-the-counter garments overnight can cause significant complications such as ulcerations and deep vein thrombosis as these garments are not custom fitted. As such, patients will often have nighttime garments that are usually of lower pressure and more comfortable. Of note, an appropriately custom-fitted garment can be worn safely during both daytime and nighttime hours." + G,
  x="A custom-fitted garment can be worn safely day and night", f=["V3.5.6"])
C("Compression garments may be removed while sleeping as long as the limb is {{c1::elevated}}.",
  a=["Compression garments may be removed while sleeping as long as the extremity is elevated." + I,
     "For maximal efficacy, garments must be well-fitting and must be worn throughout the day, with wrapping or a nighttime garment used at night." + N47],
  f=["V3.5.6", "N5_2"])
C("Compression garment classes are class I 20-30, class II 30-40, class III {{c1::40-50}}, and class IV over {{c2::50}} mm Hg.",
  a=["In the US, these are designated by class: 1) 20-30 mm Hg; class II) 30-40 mmHg, class III) 40-50 mmHg; and class IV) >50 mmHg. Generally, more severe cases of lymphedema require higher-class sleeves." + I,
     "Compression garments available in multiple classes, with more severe cases requiring higher class sleeves. Class 1: 20–30 mmHg. Class 2: 30–40 mmHg. Class 3: 40–50 mmHg. Class 4: >50 mmHg" + RP],
  f=["V3.5.6"])
C("The factor most critical to compression garment effectiveness is a minimum pressure of {{c1::20 mm Hg}}.",
  a=["The correct response is Option C. Compression should be a minimum of 20 mmHg." + I], f=["V3.5.6"])
C("Compression in a lymphedema garment should be {{c1::graduated from distal to proximal}}.",
  a=["In addition, compression should be graduated from distal to proximal." + I], f=["V3.5.6", "N5_2"])
C("Custom-fit compression garments {{c1::are not::are/are not}} better than off-the-shelf garments, provided a good fit is achieved.",
  a=["Garments can be custom fit or purchased over the counter in standard sizes; there is no evidence that custom garments are better so long as a good fit is achieved." + I], f=["V3.5.6"])
C("An open wound or infection {{c1::is not::is/is not}} a contraindication to wearing a compression garment.",
  a=["An open wound or infection is not a contraindication to wearing a compression garment." + I],
  x="[CONFLICT: Grabb ch70 avoids reductive-phase bandaging in cellulitis, and Michigan defers pneumatic massage while infected]", f=["V3.5.6"])
C("Reductive-phase compression bandaging is avoided in known vascular disease, uncontrolled congestive heart failure, and {{c1::cellulitis}}.",
  g70="Bandaging occurs sequentially from distal to proximal and can be left in place for a determined amount of time. This technique should be avoided in patients with known vascular disease, uncontrolled congestive heart failure, and cellulitis." + G70,
  f=["N5_2"])
C("Intermittent pneumatic massage of a lymphedematous limb is deferred while the limb is {{c1::infected}}.",
  m="If the lymphedema progresses, application of intermittent pneumatic massage unless the extremity is infected, in which case massage is deferred until the infection resolves." + M, f=["N5_2"])
C("In upper extremity lymphedema, compression of {{c1::30}} mm Hg is typically sufficient to raise interstitial pressure.",
  a=["Garments can vary in pressure between 20 and 60 mmHg, although 30 mmHg is typically sufficient to increase the interstitial pressure and decrease extracellular fluid accumulation in the upper extremity." + N47], f=["V3.5.6", "N5_2"])
C("Compression can reduce extremity volume by {{c1::25% to 60%}} depending on the device used.",
  m="Compression: Bandages, stockings, massage, pneumatic compression devices. Can reduce the volume of the extremity by 25% to 60% depending on the device used." + M,
  a=["Analyses have shown up to 40% to 60% reduction in lymphedema volume." + OT("P7-46")],
  x="Operative Techniques gives 40% to 60% for CDT", f=["V3.5.7", "N5_2"])
C("Manual lymphatic drainage is massage that reroutes edema fluid toward areas with {{c1::functioning}} lymphatics.",
  g="MLD is a form of skin massage performed by certified therapists that aims to reroute edema fluid along lymphatic pathways that optimize drainage." + G,
  m="Manual lymph compression enhances drainage through unaffected lymphatics." + M,
  a=["MLD is a hands-on massage technique that applies gentle pressure to reorient fluid to proximal areas with properly functioning lymphatics." + N47], f=["N5_2"])
C("Evidence supports MLD in the {{c1::early postoperative}} period after breast cancer surgery to prevent lymphedema progression.",
  g="Available evidence supports the use of MLD in the early postoperative period after breast cancer surgery to help prevent the progression of lymphedema. MLD may also have additional advantages such as volume reduction in mild lymphedema." + G, f=["N5_2"])
C("Evidence for MLD efficacy in {{c1::moderate to severe}} lymphedema is less convincing.",
  g="However, the evidence for the efficacy of MLD in cases of moderate to severe lymphedema is less convincing." + G, f=["N5_2"])
C("ICG-guided MLD uses light massage to reveal patent vessels, then firmer massage to move dye through areas of {{c1::dermal backflow}}.",
  g="Specifically, a two-technique MLD has been described following ICG injection to guide lymphatic drainage. The first technique involves light massage that elucidates patent lymphatic vessels by the passage of ICG dye; the second technique requires a slower and firmer massage to move the ICG dye through bridging areas with notable dermal backflow." + G,
  f=["N5_2", "V3.3.1"])
C("{{c1::Complete decongestive therapy}} is the benchmark of conservative lymphedema treatment.",
  j="Benchmark is complete decongestive therapy (CDT). Administered by a certified lymphedema therapist" + J,
  a=["CDT remains the gold standard of non-surgical lymphedema treatment." + N47,
     "Complete decongestive therapy: includes manual lymphatic drainage, daily bandaging, exercise, and skin care; CDT is mainstay of initial treatment for lymphedema" + RP],
  f=["N5_2"])
C("Complete decongestive therapy combines education, MLD, skin care, specialized exercise, and {{c1::multilayered compression bandaging}}.",
  g="CDT is a nonsurgical approach involving patient education, MLD, skin care, specialized exercise, and multilayered compression bandaging." + G,
  a=["Complete decongestive therapy: combination of lymphatic massage and compression" + PE,
     "CDT is a therapist-driven modality that incorporates a multimodality approach including manual lymphatic drainage, daily bandaging, exercise, and skin care." + I],
  f=["N5_2"])
C("Postmastectomy arm lymphedema with nonpitting edema, prior cellulitis, and normal BMI is first managed with {{c1::complete decongestive therapy}}.",
  a=["The mainstay of initial treatment for this condition is complete decongestive therapy (CDT)." + I,
     "Imaging modalities such as magnetic resonance lymphangiography may provide high-resolution visualization of the lymphatic system and assist in procedure selection, but should not be employed as a portion of the initial treatment of a patient with lymphedema." + I],
  f=["N5_2"])
C("CDT has a reductive phase I and a {{c1::maintenance}} phase II.",
  g="CDT is divided into two phases: phase I, treatment, and phase II, maintenance." + G,
  g70="There are two phases of nonoperative lymphedema management. The reductive phase employs techniques such as low stretch bandage, manual lymph drainage (MLD), and potential use of sequential gradient pump." + G70,
  j="Initial reductive phase, then a maintenance phase" + J, f=["N5_2"])
C("The reductive phase of CDT lasts {{c1::3 to 8 weeks}}.",
  j="Reductive phase (3–8 weeks): Manual lymph drainage, Multilayer short stretch compression bandaging, Therapeutic exercise, Skin care, Education in self-management, Elastic compression" + J,
  a=["Initial reductive phase (up to 8 weeks)" + OT("P7-46")], f=["N5_2"])
C("Phase I of CDT uses 24-hour compression bandaging with {{c1::nonelastic}} bandages.",
  g="Phase I includes patient education, meticulous skin and nail care, MLD, and 24-hour compression bandaging with nonelastic bandages." + G,
  a=["The first phase is an intensive regimen guided by a certified lymphedema therapist (CLT) who aids with manual lymphatic drainage (MLD), short-stretch bandaging for gradient compression, and skin hygiene." + N47],
  f=["N5_2"])
C("In CDT, compression garments are fitted once the limb volume reduction is {{c1::stable}}.",
  g="After limb volume reduction is stable, the patient is fitted with garments that maintain the volume reduction." + G,
  a=["Volume reduction occurs primarily during the first phase. Once limb volume stabilizes, therapy transitions to the maintenance phase." + N47],
  f=["N5_2", "V3.5.7"])
C("The maintenance phase of CDT includes {{c1::lifelong}} self-administered lymph drainage, exercise, skin care, and compression garments.",
  j="Maintenance phase: Lifelong self-administered lymph drainage, Exercise, Skin care, Compression garments/bandages" + J,
  a=["The maintenance phase involves the lifelong use of compression garments, in addition to continuing exercises and skin care." + N47], f=["N5_2"])
C("In CDT phase II, nonelastic appliances can be worn at night in {{c1::moderate to severe}} lymphedema.",
  g="Phase II includes use of compression garments; compression bandages or nonelastic appliances can be used during nighttime in cases of moderate to severe lymphedema. Phase II also includes exercising in garments or bandages according to disease severity." + G, f=["N5_2"])
C("CDT disadvantages are reliance on physical therapy, high cost, and outcomes that depend on {{c1::patient compliance}}.",
  g="CDT disadvantages include extensive reliance on physical therapy to deliver the treatment with eventual high cost and outcomes depending on patient compliance." + G,
  a=["CDT is safe and effective at achieving maximal reduction in upper extremity volume; however, it can be expensive and time-consuming, therefore leading to low patient compliance over time." + N47], f=["N5_2"])
C("CDT {{c1::has not::has/has not}} been shown to significantly improve long-term volume reduction.",
  a=["Only a minority of patients sustain the minimum volume attained, and CDT has not been shown to significantly impact long-term volume reduction." + N47,
     "Complete decongestive therapy consistently demonstrated effectiveness in limb volume reduction but requires ongoing treatment and compression to maintain its benefits." + I],
  f=["N5_2", "V3.5.7"])
C("CDT should be started early and is useful in lymphedema below ISL stage {{c1::III}}.",
  a=["Conservative treatment of lymphedema has been well researched and the regimen described is complete decongestive therapy (CDT). This should be started early to have the most benefit and is useful in cases of lesser than stage III lymphedema." + OT("P7-46")],
  f=["N5_2", "TG112_1"])
C("Intermittent pneumatic compression uses cuffs that inflate to squeeze the limb in a {{c1::distal to proximal}} direction.",
  g="IPC is performed utilizing a device that places cuffs around the affected extremity, which intermittently fill with air to squeeze the extremity in a distal to proximal manner assisting with lymphatic drainage." + G,
  a=["The pump mimics the effect of muscle contractions on the lymphatic system, with variable pressure and timing settings that are personalized to prevent skin injury from application." + N47],
  f=["N5_2"])
C("IPC is usually reserved for {{c1::more severe}} lymphedema because the pump is hard to apply and immobilizes the patient.",
  g="IPC is usually reserved for more severe cases of lymphedema as applying the pneumatic pump can be challenging (especially in lower extremity cases) and the patient is immobilized during usage." + G,
  a=["Pneumatic compression can be useful as an adjunct to CDT in either early or late-stage lymphedema; however, tissue fibrosis from advanced disease can impair pressure transmission." + N47],
  x="[CONFLICT: Neligan V5 calls pumps most effective in early-stage lymphedema, and the in-service answer uses IPC as initial treatment]", f=["N5_2"])
C("Intermittent pneumatic compression reduces rates of {{c1::cellulitis}}, the need for MLD, and total lymphedema costs.",
  g="While the efficacy of IPC has been long debated, more recent evidence demonstrates that it is effective in reducing the rates of cellulitis, decreasing the need for MLD, and reducing total lymphedema-related costs." + G, f=["N5_2"])
C("In pneumatic compression, tissue fibrosis from advanced lymphedema can impair {{c1::pressure transmission}}.",
  a=["Pneumatic compression can be useful as an adjunct to CDT in either early or late-stage lymphedema; however, tissue fibrosis from advanced disease can impair pressure transmission." + N47], f=["N5_2"])
C("The most appropriate initial treatment of new unilateral lower extremity lymphedema is {{c1::intermittent pneumatic pump compression}}.",
  a=["Intermittent pneumatic pump compression therapy should be instituted on an outpatient basis and/or in the home. The mainstay of treatment is medical; this includes meticulous hygiene and regular inspection, as well as encouraging patients to lose weight, avoid even minor trauma, and avoid constrictive clothing and elevation of the affected extremity." + I,
     "In general, simpler methods are recommended for patients with newly diagnosed lymphedema, such as in this patient. Surgery is generally recommended for patients who have failed conservative therapy." + I],
  f=["N5_2"])
C("{{c1::Diuretics}} play no role in the treatment of lymphedema.",
  a=["Diuretics play no role in the treatment of lymphedema." + I, "Diuretics are not effective in the treatment of lymphedema" + RP, "Diuretics useless" + H,
     "Unsubstantiated nonoperative measures include coumarin (5,6 benzo-a- pyrone), diuretic use, microwave heating, and intra-arterial injection of lymphocytes." + OT("P7-46")],
  f=["N5_2"])
C("Coumarin, vitamin E, pentoxifylline, and NSAIDs {{c1::have not::have/have not}} shown efficacy in treating lymphedema.",
  a=["Various pharmacotherapies have been investigated in the treatment of lymphedema. These include diuretics, coumarin, vitamin E, pentoxifylline, and nonsteroidal anti-inflammatory drugs (NSAIDs). None have been demonstrated to provide efficacy in the treatment of lymphedema." + I],
  f=["N5_2"])
C("Benzopyrones such as coumarin bind interstitial proteins and induce macrophage {{c1::phagocytosis and proteolysis}}.",
  a=["Benzopyrenes, including flavonoids and coumarin, have become a useful adjuvant in other countries but are currently not available for clinical use in the United States. These drugs bind to accumulated interstitial proteins, inducing macrophage phagocytosis and proteolysis." + I],
  x="Not available for clinical use in the United States<br>Source spells benzopyrenes, the drug class is benzopyrones, coumarin being 1,2-benzopyrone", f=["N5_2"])
C("{{c1::Unna boots}} are used for venous stasis ulcers, not lymphedema.",
  a=["All patients should also use compression garments continuously during the day; Unna boots are used for venous stasis ulcers of the lower extremity." + I], f=["N5_2"])
C("Lymphedema skin care uses a {{c1::low pH}}, water-based lotion to prevent fungal infection.",
  a=["Skin and foot care: Low pH, water-based lotion to prevent fungal infection. Topical +/- systemic antifungal agents" + PE],
  m="Elevation with proper skin hygiene. Use low pH solutions and water-based products" + M, f=["N5_2"])
C("Experimental VEGF-C therapy for lymphedema is not indicated in cancer patients because it can promote {{c1::tumor growth}}.",
  a=["Experimental: Low level laser therapy, VEGF-C therapy – not indicated in cancer pts as can promote tumor growth, Stem cell therapy with bone marrow or adipose-derived mesenchymal stem cells" + PE],
  f=["N5_2"])
C("Low-level laser therapy may improve lymphedema volume and pain by stimulating new {{c1::lymph vessel}} formation and preventing fibrosis.",
  a=["Recent clinical trials have reported that low-level laser therapy (LLLT) may improve measurable volume as well as subjective pain in lymphedema patients. LLLT is thought to increase lymphatic drainage by stimulating the formation of new lymph vessels and preventing tissue fibrosis." + N47],
  f=["N5_2"])
C("Weight loss may help lymphedema by reducing {{c1::fatty acid}} flow through lymphatics and subcutaneous fat deposition.",
  a=["Weight loss may help with lymphedema by reducing the flow of fatty acids through lymphatic channels and decreasing fatty deposition in the subcutaneous tissue." + OT("P7-46"),
     "Exercises such as swimming can be useful in reducing the severity of lymphedema." + OT("P7-46")],
  g70="In the setting of obesity, a randomized controlled trial showed weight loss programs resulted in significant volume reduction of affected limbs." + G70, f=["N5_2"])
C("A patient who gave up on conservative care after fat hypertrophy developed {{c1::should not::should/should not}} be immediately labeled noncompliant.",
  g="For example, a patient who has developed significant fat hypertrophy can understandably grow frustrated over time as compliance with conservative measures does not result in volume improvement. The surgeon must be careful not to immediately label this patient as noncompliant." + G,
  x="Educate, then document improved compliance before surgery", f=["V3.5.7"])
C("Prospective lymphedema surveillance programs give a {{c1::twofold}} increase in early detection compared with no surveillance.",
  g="Postoperative assessments include PROMs as well as circumferential limb measurements of both limbs for 3 to 5 years following surgery. These surveillance programs have demonstrated a twofold increase in the early detection of lymphedema compared with no surveillance." + G,
  f=["G8", "N5_2"])
C("Postoperative lymphedema surveillance measures both limbs for {{c1::3 to 5 years}} after cancer surgery.",
  g="Postoperative assessments include PROMs as well as circumferential limb measurements of both limbs for 3 to 5 years following surgery." + G,
  f=["G8", "N5_2"])
C("Early nonsurgical interventions for lymphedema include programmed exercise, MLD, and {{c1::physiotherapy}}.",
  g="Early nonsurgical interventions include programmed exercise, MLD, and physiotherapy. High-risk patients should be educated about the disease process and early signs." + G, f=["N5_2"])
C("After ALND with ILR, objective measures are taken at 4 to 6 weeks, then every {{c1::3 months}} for 2 years, then every 6 months for 2 years.",
  g="Patients are evaluated with noninvasive objective measures preoperatively, 4 to 6 weeks postoperatively, and then every 3 months for 2 years. If all the patients' objective measures are normal during this period, they will be surveyed every 6 months for 2 additional years." + G,
  f=["G8", "G7"])
C("Starting in 2024, the {{c1::Lymphedema Treatment Act}} improves insurance coverage for prescribed compression supplies.",
  g="Of note, starting in 2024, a federal law “The Lymphedema Treatment Act” will be in place to improve insurance coverage for prescribed compression supplies." + G, f=["V3.5.6"])
C("The first United States medical policy covering lymphatic surgery passed in {{c1::Massachusetts}} in 2019.",
  g="In 2019, the first medical policy in the United States providing coverage for lymphatic surgery operations was passed in Massachusetts, and other States have since followed suit." + G, f=["G9"])

# ======================================================== surgery: general principles
C("Before lymphedema surgery, nonsurgical optimization is confirmed clinically by {{c1::minimal pitting}} on examination.",
  g="The optimization implies a reduction in fluid volume usually via CDT and regular use of compression garments according to physical therapy recommendations. Clinically, optimization can be confirmed by the surgical team with minimal pitting on examination." + G,
  f=["A351", "G9"])
C("The two families of lymphedema operations are {{c1::debulking}} and {{c2::physiologic}} procedures.",
  g="In general, there are two families of lymphatic surgery operations, debulking and physiologic. Debulking procedures aim to remove the excess fibroadipose tissue of the affected extremity. Physiologic procedures aim to restore lymphatic function." + G,
  g70="There are two main categories of surgical interventions for the patient with lymphedema, which include restorative (physiologic) and reductive." + G70,
  a=["Surgical techniques for the treatment of lymphedema are classified as excisional and physiological." + OT("P7-46")], f=["G9", "J4"])
C("The greatest drawback of debulking lymphedema surgery is the need for {{c1::constant compression}} to sustain the volume reduction.",
  g="These procedures are excellent at obtaining volume reduction, reducing the risk of infection, and improving quality of life. The greatest drawback to this approach is the need for constant compression to sustain a long-term reduction in limb volume." + G,
  f=["G4", "V3.5.6"])
C("In an optimized patient, a physiologic lymphedema procedure produces a {{c1::negligible}} change in limb volume.",
  g="However, in the optimized patient, a patient undergoing a physiologic procedure will experience a negligible change in volume as the fluid component of the disease has already been optimized via nonsurgical approaches." + G,
  x="Benefits are better quality of life, less cellulitis, and less compression", f=["G9"])
C("Pitting edema indicates the need for a {{c1::restorative::restorative/reductive}} lymphatic procedure such as LVA or VLNT.",
  g70="Pitting edema is consistent with lymphatic obstruction resulting in lymph deposition in the tissues. Patients with pitting edema will benefit from anatomic procedures to provide a bypass of lymph flow through lymphovenous bypass or direct drainage over time with a vascularized lymph node transfer." + G70,
  a=["The finding of pitting edema on physical examination indicates presence of lymphatic fluid in the tissues, thus indicating that physiological procedures may be effective." + I],
  f=["J4", "A351", "A471"])
C("Nonpitting lymphedema from fibroadipose tissue is treated with {{c1::reductive::restorative/reductive}} surgery, since a restorative procedure gives no benefit.",
  g70="As the disease progresses, fibroadipose tissue is deposited in the extremity and sclerosis of lymphatic vessels progresses resulting in the presentation of nonpitting edema. In this setting, a restorative procedure will not provide a benefit for the patient." + G70,
  j="Barcelona Lymphedema Algorithm: Non-Pitting Edema. Treatment: Reductive/Ablative Surgery - Liposuction" + J,
  a=["Physiologic procedures such as LVB are most effective in fluid-predominant disease. In solid-predominant disease, re-establishment of lymphatic drainage of the limb does not achieve any meaningful reduction of the lipodystrophy and fibrosis that have already accumulated." + N33],
  f=["J4", "A331", "A351"])
C("In the Barcelona algorithm, pitting edema with no active lymphatic channels on imaging is treated with CDT and consideration of {{c1::VLNT}}.",
  j="Fig. 69.4 Barcelona Lymphedema Algorithm for Surgical Treatment of Lymphedema. No active lymphatic channels based on imaging: Treatment: CDT, Consider VLNT. Active lymphatic channels based on imaging: Physiologic surgery" + J,
  f=["J4"])
C("Physiologic lymphedema surgery is most effective in early disease, before {{c1::fibrosis and excess adipose}} deposition.",
  a=["Most effective in early stages of disease prior to development of fibrosis and excess adipose tissue deposition as noted on imaging (e.g., fluid predominant lymphedema with presence of pitting)" + RP,
     "Vascularized lymph node transfers are thus most effective early in the disease process when changes of \"lipedema\" have not yet occurred. Once there is extensive fatty tissue in the limb, excisional procedures like liposuction or direct excision may be more effective." + I],
  f=["A331", "J4"])
C("On lymphoscintigraphy-based selection, a nonfunctional lymphatic system is treated with {{c1::reductive}} surgery.",
  a=["Lymphoscintigraphy-based selection: functional lymphatic system with impaired flow for LVB or VLNT, nonfunctional system for reductive surgery." + N47],
  f=["A471"])
C("Many surgeons treat lymphatic dysfunction first and {{c1::debulking}} later.",
  a=["However, it is still worthwhile, and many surgeons opt to deal with the lymphatic dysfunction first and debulking (usually with liposuction) later." + N33],
  g="For surgical decision making, our center will first debulk patients with excess fibroadipose tissue and await stabilization of volumes over 1 to 2 years prior to consideration of physiologic approaches." + G,
  x="[CONFLICT: Grabb ch112 debulks first, then waits 1 to 2 years before physiologic surgery]", f=["G9", "A331"])
C("At the Boston center, patients with excess fibroadipose tissue are debulked first, with volumes stabilized over {{c1::1 to 2 years}} before physiologic surgery.",
  g="For surgical decision making, our center will first debulk patients with excess fibroadipose tissue and await stabilization of volumes over 1 to 2 years prior to consideration of physiologic approaches (Figure 112.9). Our preferred surgical approach for debulking is the Brorson technique." + G,
  f=["G9"])
C("Choosing LVA versus lymph node transplant, a history of {{c1::infections}} leans the decision toward lymph node transplant.",
  g="For patients who have completed debulking or who do not have excess fibroadipose tissue, the decision of lymphovenous bypass versus lymph node transplantation is based on ICG lymphography and HF U/S findings and the identification of potential targets. We also take into careful consideration a history of infections, which would lean our decision making toward lymph node transplantation." + G,
  f=["G9"])
C("Before lymphedema surgery, the multidisciplinary workup routinely includes MRI, lymphoscintigraphy, and {{c1::ICG lymphography}}.",
  g="Our team utilizes perometry, BIS, and the LYMQOL for assessments. For patients being considered for surgical intervention, they will routinely undergo MRI, nuclear lymphoscintigraphy, and ICG lymphography." + G,
  f=["G8", "G9"])
C("Debulking surgery {{c1::does not::does/does not}} treat the underlying lymphatic dysfunction.",
  g70="Although these debulking procedures do not treat the underlying lymphatic dysfunction, they focus upon improving the patient's overall functionality and quality of life." + G70,
  a=["Unfortunately, as the primary disease process is not addressed, there is a high risk of recurrence with these techniques, and the appearance can be undesirable." + OT("P7-46")],
  f=["G4", "G70_8"])
C("Lymphedema excisional procedures include liposuction, serial excision, the Charles procedure, and radical resection with preservation of {{c1::perforators}}.",
  a=["Excisional techniques aim to reduce the amount of lymphatic tissue and tighten the skin envelope. They are described elsewhere in this book and include but are not limited to excision and skin grafting (eg, Charles procedure), staged excision, liposuction, and, more recently, radical resection with preservation of perforators (RRPP)." + OT("P7-46"),
     "Serial Excision – useful for skin/fat accumulation and removal of festoons" + PE],
  f=["G70_8", "O47_1"])
C("Physiologic lymphedema procedures include lymphovenous anastomosis, vascularized lymph node transfer, and axillary vein {{c1::decompression}}.",
  a=["Physiological Procedures: restore lymphatic outflow. Axillary vein decompression. Lymphaticovenular anastomosis (LVA). Vascularized lymph node transfer (VLNT). Vascularized lymphatic channel transfer (VLCT) – transfer of vascularized lymph channels, replaces segmental gap in lymphatics" + PE],
  f=["P3", "J2"])

# ======================================================== liposuction (suction-assisted lipectomy)
C("Liposuction is the only method that can completely reduce a {{c1::nonpitting}} chronic lymphedema dominated by adipose tissue.",
  a=["Liposuction is the only method to completely reduce a chronic non-pitting lymphedema. The result is maintained with compression garments." + N35,
     "Liposuction is effective for volume reduction in setting of fibrosis and excess adipose tissue deposition with minimal fluid component" + RP],
  j="It is utilized for volume reduction in patients with well-controlled fluid component of lymphedema (i.e., minimal residual pitting) and volume excess that is largely due to fat hypertrophy in the affected limb" + J,
  f=["G4", "A351", "V3.5.7"])
C("For arm lymphedema refractory to compression and massage after breast cancer, the most appropriate procedure is {{c1::liposuction}}.",
  a=["Liposuction has been reliably shown to improve lymphedema post-breast cancer therapy. Lymphatico-venous bypass is a procedure that is gaining popularity, but the literature is still controversial with regard to its efficacy." + I,
     "Liposuction useful in post-mastectomy lymphedema" + H],
  f=["G4", "O48_T3"])
C("Severe primary leg lymphedema with nonpitting edema and adipose hypertrophy is treated with suction-assisted lipectomy and {{c1::compression garments}}.",
  a=["Therefore, suction-assisted lipectomy followed by the use of compression garments is the correct answer since this option involves surgical intervention." + I,
     "Often considered mainstay of treatment for severe primary lymphedema, and requires postsuction compression garment use" + RP],
  f=["G4", "O48_T3"])
C("Liposuction is generally the first-line operative treatment for {{c1::extremity}} lymphedema but does not work for penile or scrotal disease.",
  a=["Liposuction is generally considered first-line operative treatment for extremity lymphedema but does not have efficacy for penile/scrotal disease." + I],
  f=["G4"])
C("A brachioplasty alone {{c1::will not::will/will not}} improve arm lymphedema, but it can be an adjunct to liposuction.",
  a=["Brachioplasty is a technique to address excess skin of the upper arm and will not improve lymphedema." + I],
  g70="Brachioplasty with direct excision of skin and subcutaneous tissues of the proximal arm can also be performed to reduce the volume of the upper extremity. This procedure is often used as an adjunct to liposuction either at the time of an extensive liposuction procedure or during a staged procedure." + G70,
  f=["G4"])
C("Liposuction for lymphedema is indicated for primary or secondary lymphedema with an excess volume of at least {{c1::10%}}.",
  a=["Typical indications: All primary and secondary lymphedema with an excess volume of 10%. Minimal pitting: 4–5 mm in arms and 5–6 mm in legs. No active cancer. No effect of conservative treatment. No wounds. No age limit." + N35],
  f=["A351", "V3.5.7"])
C("Before lymphedema liposuction, accepted residual pitting is about 4 to 5 mm in the arm and {{c1::5 to 6 mm}} in the leg.",
  a=["In a patient with an arm lymphedema, the authors accept around 4–5 mm of pitting, and in a leg lymphedema 5–6 mm. Patients with more pitting should be treated conservatively until the pitting has been reduced." + N35],
  f=["A351"])
C("Liposuction {{c1::should not::should/should not}} be done in a limb that pits markedly, since lymph can be removed conservatively.",
  a=["Liposuction should not be performed in a patient who shows pits on pressure, as it is dominated by accumulated lymph, which can be removed by conservative treatment." + N35,
     "Also, a patient who has never worn compression garments preoperatively would be less inclined to wear postoperative compression." + N35],
  f=["A351"])
C("On the lymphedema pitting test, pitting indicates lymph treated conservatively, and no pitting indicates {{c1::adipose tissue}} treated with liposuction.",
  a=["Pitting test: pitting means lymph (conservative treatment), no pitting means adipose tissue (liposuction)." + N35,
     "The pitting test refers to the amount of depression of the tissue (in millimeters) after the thumb is pressed as hard as possible on the extremity for 60 seconds." + OT("P7-48")],
  f=["A351"])
C("Under controlled compression therapy, an excess volume plateau without pitting means the remaining excess is {{c1::adipose tissue}}.",
  a=["Note the plateau phase where pitting is no longer present, which means that the excess volume consisted of adipose tissue." + N35],
  f=["V3.5.7"])
C("Liposuction candidates have late ISL stage {{c1::II}} to stage III lymphedema refractory to decongestive therapy and garments.",
  a=["Candidates for liposuction are those with late stage II (spontaneously irreversible) to stage III lymphedema (lymphostatic elephantiasis). These patients have been treated and are refractory to complex decompressive physiotherapy (CDPT) and compression garments." + OT("P7-48")],
  f=["O48_T3", "TG112_1"])
C("Patients who cannot commit to {{c1::lifelong compression}} should not be offered liposuction, since fat hypertrophy will recur.",
  g="It is of utmost importance that patients be counseled appropriately preoperatively regarding the need to wear compression garments for the rest of their life to maintain these results as well as the potential lifetime cost of garments. Patients who have not demonstrated compliance and/or are unable to financially commit to postoperative garments should not be offered this procedure as the fat hypertrophy will recur without appropriate postoperative nonsurgical management." + G,
  a=["The success of the surgery relies on the patient being reliable and compliant with compression garment use 24/7 for life." + OT("P7-48"),
     "If the patient has any doubts about continued CCT, the patient is not accepted for treatment." + N35],
  j="Compression garments must be utilized at all times postoperatively to control excess fluid accumulation and maintain surgically achieved volume reduction" + J,
  f=["G4", "V3.5.6"])
C("Removing the arm compression garment for only {{c1::one week}} after lymphedema liposuction can cause significant arm edema.",
  j="TIP: Removal of arm compression garment for only a week has resulted in significant arm edema as long as 1 and 3 years after liposuction. However, arm edema is reduced with reapplication of compression garment." + J,
  f=["V3.5.6"])
C("In the Brorson technique, circumferential power-assisted liposuction of the distal limb is done {{c1::dry}} under a proximal tourniquet.",
  g="In Dr. Brorson's approach, circumferential power-assisted liposuction is performed on the distal extremity utilizing proximal tourniquet control and a dry technique." + G,
  f=["G4", "O48_T3"])
C("In the Brorson technique, the custom garment is applied {{c1::before}} tourniquet release, then the proximal limb is suctioned with tumescence.",
  g="Once the distal extremity has been adequately debulked, custom- fitted compression is placed onto the extremity by the surgeon prior to release of the tourniquet. The tourniquet is then removed, and tumescence is instilled into the proximal extremity and power- assisted liposuction is performed on the remainder of the proximal extremity." + G,
  g70="The extremity distal to the tourniquet is treated, and the custom compression dressing is placed intraoperatively to assist with hemostasis and postoperative swelling." + G70,
  a=["The tourniquet is then released once the garment is pulled to the level of the proximal thigh and secured." + OT("P7-48")],
  f=["G4", "O48_T2", "O48_T3"])
C("After lymphedema liposuction, patients stay {{c1::2 to 4}} days as inpatients, until they can remove and replace garments themselves.",
  g="Patients are admitted as inpatients until they demonstrate the ability to remove and replace their garments independently. On average, patients will spend 2 to 4 days in the inpatient unit, with upper extremity debulking patients usually requiring the shorter stays." + G,
  a=["Due to the large amount of fluid (sometimes in excess of 10 L, depending on severity of lymphedema) removed from liposuction, overnight observation is indicated due to potential fluid shifts and for pain control." + OT("P7-48")],
  f=["G4"])
C("Complications of lymphedema liposuction include transfusion, skin necrosis, self-limited paresthesia, and temporary {{c1::peroneal}} nerve palsy.",
  g="Risks and complications described from liposuction procedures for lymphedema include the need for blood transfusions, skin necrosis, self-limited paresthesia, and temporary peroneal nerve palsies." + G,
  j="Suction lipectomy: Damage of superficial sensory nerves, Skin necrosis, Damage to vital structures from cannulas, Persistence of fluid accumulation and pitting edema" + J,
  a=["Blistering, particularly at the ankles, for which Mepilex may be used to protect areas of sensitive skin as needed. Infection. Contour irregularity. DVT. Paresthesias." + OT("P7-48")],
  f=["G4"])
C("Brorson liposuction reduces excess arm lymphedema volume by {{c1::101% to 108%}}.",
  g="Outcomes following the Brorson technique have demonstrated excess volume reductions of 101% to 108% in upper extremity cases and 86 to 114% in lower extremity cases." + G,
  j="Liposuction of upper extremity lymphedema after breast cancer treatment reduced lymphedema volume by 104% after 1 year and maintained results after 4 years with compression therapy" + J,
  g70="The percentage of volume reduction varies from complete excess volume reduction to an average of 118% volume reduction at 1 year." + G70,
  f=["G4", "V3.5.7"])
C("After lymphedema liposuction, the LYMQOL domain with the greatest improvement is {{c1::appearance}}.",
  g="In a recent report comparing LYMQOLs pre- and postoperatively, patients demonstrated a significant improvement across all four measured domains (appearance, symptoms, function, and mood) with the greatest improvement on appearance." + G,
  f=["G4", "TN28_3"])
C("After liposuction for postmastectomy lymphedema, the incidence of erysipelas fell by {{c1::87%}}.",
  a=["In addition, data from a prospective study that evaluated 130 patients with postmastectomy lymphedema treated with liposuction showed that the incidence of erysipelas was reduced by 87%." + N35],
  g="Of note, a decreased incidence of cellulitis has also been demonstrated following this technique." + G,
  f=["G4"])
C("Liposuction for lymphedema {{c1::does not::does/does not}} further reduce lymph transport.",
  a=["Today, chronic non-pitting arm lymphedema of more than 4 L in excess can be effectively removed by use of liposuction without any further reduction in lymph transport." + N35,
     "In conclusion, it was found that the already decreased lymph transport was not further reduced after liposuction." + N35],
  g70="The limb volume is reduced; however, the lymphatic dysfunction does not change with reductive surgery. Thus, patients require life- long decongestive therapy for their lymphedematous extremity to maintain the same level of volume reduction." + G70,
  f=["G4"])
C("After liposuction for arm lymphedema, long-term follow-up up to {{c1::21}} years has shown no recurrence.",
  a=["For arm lymphedema, long-term outcome up to 21 years has not shown any recurrence." + N35,
     "Regarding primary and secondary leg lymphedema, over 7 liters in excess volume can be completely reduced with long-lasting results up to 10 years." + N35],
  j="Reduction in volumes was shown to have been sustained in 15-year follow-up studies" + J, f=["G4"])
C("Liposuction aspirate from nonpitting lymphedema after 24 hours of sedimentation contains {{c1::90% to 100%}} adipose tissue.",
  a=["Normally the aspirate contains 90%–100% adipose tissue." + N35], f=["V3.5.5"])
C("Washing a made-to-measure compression garment {{c1::increases::increases/decreases}} its compression by shrinking it.",
  a=["Washing “activates” the garment by increasing the compression due to shrinkage. It also removes products of perspiration that can cause dry and irritated skin." + N35],
  f=["V3.5.6"])
C("The larger the diameter of the leg, the more compression is needed according to the law of {{c1::Laplace}}.",
  a=["For legs it is often necessary to use up to two to three compression garments on top of each other, depending on what is needed to keep pitting away. The larger the diameter of the leg, the more compression is needed according to the law of Laplace." + N35],
  f=["V3.5.6"])
C("After lymphedema liposuction, controlled compression therapy is a {{c1::lifelong, 24-hour}} garment regimen.",
  a=["A prerequisite to maintaining the effect of liposuction, and, for that matter, conservative treatment, is the life-long, continuous (24 hr/day) use of a compression garment." + N35,
     "No manual lymph drainage (MLD) is given since numerous publications have shown that it has no effect on excess volume reduction because the reduction depends solely on compression." + N35],
  x="[CONFLICT: Brorson reports MLD has no effect on excess volume, whereas Grabb ch112 supports MLD early after breast cancer surgery]", f=["V3.5.6", "V3.5.7"])
C("For lymphedema liposuction, the tourniquet is inflated to 175 mm Hg in the arm and {{c1::275 mm Hg}} in the leg.",
  a=["The tourniquet should be inflated to 175 mm Hg in the arm and 275 mm Hg in the leg." + OT("P7-48"), "Total tourniquet time should be 120 minutes or less." + OT("P7-48")],
  x="Total tourniquet time 120 minutes or less<br>Brorson sets the thigh tourniquet 100 mm Hg above systolic pressure", f=["O48_T3"])
C("Proximal lymphedema liposuction above the tourniquet uses superwet infiltration in a {{c1::1:1}} ratio of infiltrate to aspirate.",
  a=["Superwet liposuction uses a 1:1 mL ratio of infiltrate-to-aspirate for large volume aspirate removal, decrease blood loss, avoidance of lidocaine toxicity, and to minimize resultant fluid shifts." + OT("P7-48"),
     "Wetting solution is used in the proximal limb to minimize bleeding because tourniquet is not possible in this location." + OT("P7-48")],
  g70="At present, tourniquet and low volumes of tumescence solution (1-2 L) that contains epinephrine and lidocaine are being used to minimize blood loss." + G70,
  f=["O48_T2"])
C("During lymphedema liposuction of the leg, avoid the femoral triangle, popliteal fossa, and {{c1::ankles}}.",
  a=["The key anatomical areas to avoid during liposuction in the upper extremity are the axilla, antecubital region, and the wrist. In the lower extremity, liposuction at the femoral triangle, popliteal fossa, and ankles should be avoided." + OT("P7-48")],
  x="Arm: avoid axilla, antecubital region, and wrist", f=["O48_T2", "O48_T3"])
C("Before lymphedema liposuction, {{c1::DXA}} estimates the excess fat in the limb and the tumescent volume to infuse.",
  a=["Dual-energy x-ray absorptiometry (DXA) is used to estimate the excess fat, muscle, and bone tissue in the lymphedema limb." + OT("P7-48"),
     "The amount of tumescent infused is the same as the expected amount of lipoaspirate removed. This is determined preoperatively by DXA scan." + OT("P7-48")],
  f=["O48_T2"])
C("Lymphedema liposuction uses long {{c1::3- to 5-mm}} cannulas, with garments made preoperatively from the unaffected limb.",
  g70="Prior to undergoing minimal invasive tissue excision or suction- assisted lipectomy to remove the excess adipose tissue, custom compression garments are made using the unaffected limb as a template. Typically power-assisted liposuction using long 3- to 5-mm cannulas is used to perform circumferential suction-assisted lipectomy to the affected lymphedematous extremity." + G70,
  a=["Liposuction set to include 3 and 4-mm cannulas." + OT("P7-48")], f=["O48_T3", "G4"])
C("After lymphedema liposuction, the limb is kept in garments and elevated for {{c1::48 hours}}, then in continuous compression with elevation for 4 weeks.",
  g70="Postoperatively, the patient remains in compression garments and completes elevation for 48 hours. The patient then removes the postoperative dressing and remains in continuous custom compression therapy with extremity elevation for the first 4 weeks following surgery." + G70,
  f=["G4"])
C("After lymphedema liposuction with 24-hour garment compliance, complete volume reduction is achieved by about {{c1::1.5 years}}.",
  a=["In patients who can remain compliant with 24/7 compression garment use, complete volume reduction can be achieved after 1.5 years and maintained long term." + OT("P7-48")],
  f=["O48_T3"])

# ======================================================== excisional procedures
C("The Charles procedure excises all skin and soft tissue down to {{c1::muscle fascia}}, which is grafted with skin from the specimen.",
  g="In this highly morbid procedure, all the skin and soft tissue down to the muscle fascia is excised and the muscle fascia is skin grafted usually with skin harvested from the excised specimen." + G,
  j="Described radical circumferential excision of lymphedematous tissue above the deep fascial layer, with immediate coverage by a split-thickness skin graft from the excised skin" + J,
  m="Charles operation: Excision of all tissue to the level of the muscle with skin grafting for coverage; uncommonly performed today." + M,
  a=["Charles Procedure – radical excision of lymphedematous tissue, limb resurfaced with split thickness skin graft" + PE],
  f=["G70_8", "O47_T1", "O47_1"])
C("The Charles procedure was first described in {{c1::1912}}.",
  j="First described by Charles in 1912" + J,
  a=["Charles first described this resection method in 1912, and variations of this technique of radical excision of the subcutaneous tissue and primary or delayed skin grafting are still used today." + I],
  f=["G70_8"])
C("After a Charles procedure, the patient remains at high risk for {{c1::cellulitis}} of the grafted tissue.",
  g="Of note, this procedure can result in significant blood loss and the patient remains at high risk for cellulitis of the grafted tissue." + G,
  g70="Radical debulking procedures can have significant risks of fluid shift, blood loss, wound complications, wound infections, and poor aesthetic outcomes." + G70,
  f=["G70_8", "O47_2"])
C("The Charles procedure is typically reserved for severe lymphedema and limited to the {{c1::lower}} extremity.",
  g70="Charles procedure is typically reserved for patients with severe lymphedema. Despite the increased risk of potential postoperative complications, the Charles procedure continues to have use for some patients with severe lymphedema despite persistent use of conservative treatments, although this is typically limited to the lower extremity." + G70,
  a=["The Charles procedure is rarely performed and is used only for extremity lymphedema and not penile/scrotal disease." + I],
  f=["G70_8", "O47_1"])
C("In the modified Charles procedure, negative-pressure dressings follow debulking, with skin grafting by day {{c1::5 or 7}}.",
  j="The modified Charles procedure uses negative-pressure dressings after the initial debulking surgery, with skin grafting performed by day 5 or 7" + J,
  g70="Modifications to the Charles procedure have been described to decrease complication risk, such as application of negative-pressure dressings, staged excision and skin grafting, or serial excisions." + G70,
  a=["Of note, skin grafting can be delayed for 1 week if there is concern for problems in graft take (ie, concern for serous drainage or infection). In this scenario, skin grafts are banked, and negative pressure wound therapy is applied to the circumferential wound." + OT("P7-47")],
  f=["O47_T1", "G70_8"])
C("The most common complication of the Charles procedure is {{c1::suboptimal skin graft take}}, often from hematoma or seroma.",
  a=["Suboptimal skin graft take is the most common complication that often results from local hematomas and seroma. Meticulous hemostasis along with meshed grafts can reduce this risk." + OT("P7-47")],
  f=["O47_2", "O47_T1"])
C("After a Charles procedure, the skin grafts commonly become {{c1::hyperkeratotic}}.",
  a=["Additionally, the skin grafts can become hyperkeratotic." + OT("P7-47"), "Note the hyperkeratotic appearance that is common following the Charles procedure." + OT("P7-47"),
     "Lymphedema can cause hyperkeratotic skin, which is poor quality for skin grafting. In this event, split-thickness skin grafts may be harvested from a noninvolved area of the same leg (eg, upper thigh) or other sites such as contralateral leg, trunk, etc." + OT("P7-47")],
  f=["O47_2"])
C("During a Charles procedure, the {{c1::sural}} and {{c2::common peroneal}} nerves are preserved.",
  a=["Also be careful to preserve the sural nerve and common peroneal nerve." + OT("P7-47"),
     "Be cautious when excising in the posterior calf and lateral upper lower leg to avoid the sural and common peroneal nerves." + OT("P7-47")],
  f=["O47_T1", "NT475"])
C("After a Charles procedure, DVT risk is high because all venous blood is diverted into the {{c1::deep}} system.",
  a=["These patients are at elevated risk of deep venous thrombosis given postoperative mobility limitations, diverting all venous blood into the deep system, and the significant inflammation from extremity excision." + OT("P7-47"),
     "All patients should be started on deep venous thrombosis prophylaxis such as subcutaneous heparin or low molecular weight heparin." + OT("P7-47")],
  f=["O47_T1"])
C("A Charles procedure is done only when the patient is free of {{c1::infection}}, since cellulitis raises the risk of graft failure.",
  a=["This is an elective procedure and should only occur when the patient is free of infection (ie, cellulitis) and healthy. If soft tissue infection exists, there is higher likelihood of graft failure." + OT("P7-47")],
  f=["O47_1"])
C("Skin grafts in a Charles procedure should not be placed directly on {{c1::muscle fascia}}, which interferes with graft take.",
  a=["Surgeons have the choice of preserving a thin film of adipose tissue overlying the fascia or excising the muscle fascia in entirety. Either way, avoid skin grafting directly on muscle fascia as this interferes with graft take." + OT("P7-47")],
  f=["O47_T1"])
C("The {{c1::Sistrunk}} procedure excises full-thickness wedges of skin and subcutaneous tissue to fascia with primary closure.",
  g="Another less aggressive direct excision approach was introduced by Sistrunk where wedges of skin and subcutaneous tissue were excised full thickness down to the muscle fascia and the incisions were closed primarily. A more modern approach to this technique has been described as radical reduction of lymphedema with preservation of perforators. This ablative procedure is not as difficult as the Charles procedure." + G,
  f=["G70_8"])
C("In staged excision, the leg is excised in at least two operations about {{c1::3 months}} apart under thick skin flaps.",
  a=["Staged excision: the lower extremity is excised in at least two operations staged 3 months apart. Thick tissue flaps are elevated 1 to 2 cm in thickness and then underlying soft tissue is excised down to muscle fascia. This procedure shares eponyms including Homans, Sistrunk, and Thompson procedure." + OT("P7-47"),
     "If necessary, a lateral procedure may be performed 3 months after the initial operation." + I],
  m="Staged subcutaneous excision: Skin flaps are maintained, only subcutaneous tissue is excised, most commonly performed excisional technique." + M,
  f=["O47_T1"])
C("In Homans staged excision, the {{c1::medial}} side is resected first because more tissue can be removed there.",
  a=["Homan described and popularized subcutaneous excision beneath flaps. This may be performed in two stages on a single extremity. A medial resection may be performed first, as more tissue can be removed from the medial than from the lateral aspect of both the arm and the leg." + I],
  f=["O47_T1"])
C("For fibrotic nonpitting leg lymphedema failing conservative care, the operation of choice is {{c1::staged skin and subcutaneous excision}}.",
  a=["Staged skin and subcutaneous excision has become the option of choice for many authors. This procedure is safe, reliable, and has shown the most consistent improvement with the lowest incidence of complications." + I,
     "Surgical management involves staged excision" + H],
  f=["O47_T1"])
C("The {{c1::Miller}} procedure is a longitudinal medial excision of skin and subcutaneous tissue with layered closure and drains.",
  j="The Miller procedure is also used for excision. It involves a longitudinal medial excision of skin and subcutaneous tissue with a layered closure and placement of closed-suction drains" + J,
  f=["O47_T1"])
C("The primary benefit of a buried dermal flap for lymphedema is believed to be the {{c1::tissue excision}}, not the flap.",
  a=["The placement of a buried dermal flap has been performed in an attempt to reestablish lymphatic communications. It is generally believed that the primary benefit is excision of the tissue, rather than the flap component." + I],
  f=["O47_T1"])
C("Lymphedema excision complications include dehiscence, lymphocele, skin necrosis, and worsening of distal lymphedema to the {{c1::foot}}.",
  j="Resection procedures: Wound dehiscence, Lymphocele, Infection, Hematoma, Skin necrosis, Worsening of distal lymphedema to the foot" + J,
  f=["G70_8"])
C("Satisfaction after limb-reducing lymphedema surgery is {{c1::63%}}, and 70% would choose it again.",
  a=["The largest series evaluating quality of life outcomes showed 63% satisfaction with limb-reducing surgery. 70% of all limb-reducing patients would opt for the surgery again." + OT("P7-47")],
  f=["O47_2"])

# ======================================================== lymphovenous anastomosis
C("The two basic physiologic lymphedema operations are lymphovenous anastomosis and {{c1::lymph node transplantation}}.",
  g="Unlike debulking procedures, which address the sequela of the disease, physiologic approaches aim to address the root problem of lymphatic dysfunction by restoring the drainage function of the lymphatic system. There are two basic physiologic approaches: lymphovenous anastomosis (LVA) and lymph node transplantation." + G,
  f=["G5", "J3", "J2"])
C("In lymphovenous anastomosis, a lymphatic vessel is anastomosed to a {{c1::vein}} to bypass lymph into the venous system.",
  g="In LVA, a lymphatic vessel is anastomosed to a vein to bypass lymphatic fluid into the venous system. This procedure requires a small incision, can be performed expeditiously, and is an outpatient procedure." + G,
  j="Describes supermicrosurgical techniques to anastomose distal subdermal lymphatic vessels to adjacent venules of &lt;0.8 mm" + J,
  a=["Lymphaticovenular anastomosis (LVA) – anastomose lymphatic channel to venule for improved outflow" + PE],
  f=["G5", "J3", "P3"])
C("Lymphovenous anastomosis is typically an {{c1::outpatient}} procedure through small incisions.",
  g="This procedure requires a small incision, can be performed expeditiously, and is an outpatient procedure." + G,
  j="Benefits: Minimally invasive, minimal pain, usually discharged within 24 hours" + J,
  a=["It can be performed as an outpatient procedure under general anesthesia or under local anesthesia, depending on patient and physician preference." + N33],
  f=["G5", "V3.3.3"])
C("Lymphovenous bypass is most effective in {{c1::early-stage}} lymphedema, before extensive fibrosis of the lymphatics.",
  g="Most lymphatic surgeons agree that lymphovenous bypasses are most effective in early-stage lymphedema when lymphatic vessels still have preserved function and have not developed extensive fibrosis." + G,
  j="Volume reductions were significantly greater in patients with preoperative Stage 1 or 2 lymphedema as compared to Stage 3 or 4" + J,
  f=["G5", "TN28_5"])
C("LVA candidates need imaging showing {{c1::linear}} lymphatics, which are often present in earlier-stage lymphedema.",
  g70="Not all patients are candidates for such an intervention, as upper extremity imaging must clearly display linear lymphatics that are often present in earlier-stage lymphedema." + G70,
  j="Indicated in patients with functioning lymphatic channels with a proximal obstruction, which can be identified using ICG lymphangiography, revealing linear patterns, or with MRL" + J,
  a=["Patients showing a linear pattern of lymphatic vessels with ICG lymphography can be selected for LVA with predictably good outcomes." + OT("P4-34")],
  f=["G70_5", "V3.3.1"])
C("Absence of linear patterns on ICG {{c1::is not::is/is not}} an absolute contraindication to lymphaticovenular bypass.",
  a=["Absence of linear patterns on ICG is not an absolute contraindication to LVB." + N33,
     "Because the superficial lymphatic system resembles the superficial venous system, LVB incisions (red) can be marked using the localized veins." + N33],
  x="[CONFLICT: Operative Techniques P4-34 operates only on patients with a linear ICG pattern]", f=["V3.3.2"])
C("In Cheng's algorithm, partial obstruction with functional lymphatics favors LVA, and complete obstruction favors {{c1::VLNT}}.",
  a=["If the lymphatic obstruction is partial and functional lymphatic vessels can still be identified in ICG lymphography, LVA can be considered a good surgical option. However, if the lymphatic obstruction is complete and functional lymphatic vessels are not identifiable, VLNT is the best surgical option." + OT("P4-34")],
  f=["O34_2", "TO34_1"])
C("For lymphovenous bypass, the vein is usually found first in the subdermal tissue, and the lymphatics lie deeper, just below the {{c1::superficial fascia}}.",
  g="Generally, the vein is encountered first in the subdermal or subcutaneous tissues. The lymphatics are usually located deeper just below the superficial fascia. While the veins are readily identified, the injection of optical dyes such as ICG, blue dye, and/or fluorescein isothiocyanate can aid in the identification of the otherwise clear lymphatic channels in situ." + G,
  f=["G5", "O45_T1"])
C("LVA is performed through small transverse incisions of {{c1::2 to 3 cm}} placed by targeted imaging.",
  g="Especially with the targeted imaging approaches detailed earlier, the procedure only requires a small transverse incision (2-3 cm)." + G,
  a=["Incisions of 2–3 cm are marked in close proximity to ICG-mapped lymphatics and near-infrared-mapped veins." + N33],
  f=["V3.3.3", "G5"])
C("Lymphovenous anastomoses are sewn with {{c1::11-0 or 12-0}} nylon.",
  g="The anastomosis is performed utilizing standard microsurgical technique and has been aided by the development of superfine microsurgical instruments, the evolution of smaller sutures (eg, 11-0 and 12-0 nylon sutures) with smaller associated needles, and higher-magnification microscopes." + G,
  j="A surgical bypass is performed using 11–0 or 12–0 nylon with a 50-micron needle" + J,
  a=["12-0 nylon on a 50-μm needle is generally preferred for anastomosis, but 11-0 nylon can be used for vessels 0.5 mm or larger in diameter." + N33],
  f=["G5", "V3.3.6"])
C("Lymphatic vessels encountered during LVA measure {{c1::0.3 to 0.8 mm}}.",
  g70="The lymphatic vessels encountered during this intervention measure 0.3 to 0.8 mm; therefore, specialized microsurgical equipment, high-magnification microscope, and surgeon expertise are all necessary for the success of this operation." + G70,
  a=["A stent using 6-0 nylon suture that is placed into the lumen of the vessels may be used to facilitate anastomosis of the vessels, which range from 0.3 to 0.8 mm." + OT("P7-45")],
  f=["G70_5", "O45_T1"])
C("In LVA, a {{c1::6-0}} nylon intravascular stent can be placed to prevent back-wall suturing.",
  a=["Intravascular stent of lymphatic vessel using 6-0 nylon to prevent back wall suture" + OT("P4-34"),
     "Some surgeons use intravascular stenting (IVaS) with a 3-0 to 10-0 monofilament nylon suture to stabilize the vessels and prevent lumen collapse." + N33],
  f=["O45_T1", "O34_T1"])
C("Patency of a lymphovenous anastomosis is confirmed by seeing {{c1::dye pass}} across the anastomosis.",
  g="Patency of the anastomosis can be confirmed by demonstrating the passage of dyes across the anastomosis (Figure 112.5)." + G,
  g70="After the anastomosis is complete, the fluorescent setting of the microscope can be used to visualize drainage of lymph into the venous system confirming patency of the anastomosis." + G70,
  f=["G5", "G70_5"])
C("A washout sign in the vein after lymphaticovenular bypass shows a patent anastomosis with a {{c1::favorable}} lymph-to-vein pressure gradient.",
  a=["Washout sign is seen in the labeled vein, indicating a patent anastomosis and favorable lymph-to-vein pressure gradient." + N33,
     "Diseased lymphatic vessels may display a particularly delayed washout phenomenon owing to their compromised smooth muscle function. Therefore, anastomoses should be re-assessed several minutes after completion before declaring failure." + N33],
  f=["V3.3.7"])
C("Blood backflow into the lymphatic after LVA means venous pressure exceeds lymphatic pressure, risking anastomotic {{c1::thrombosis}}.",
  a=["If backflow of blood into the lymphatic vessel is observed, venous pressure has exceeded lymphatic pressure, and the anastomosis is at risk of thrombosis." + N33,
     "Backflow sign is seen in the labeled lymphatic vessel, indicating patency but an unfavorable lymph-to-vein pressure gradient that may lead to thrombosis and anastomotic failure. This retrograde flow can be converted to anterograde flow with postoperative limb compression." + N33],
  f=["V3.3.7"])
C("A good LVA recipient vein shows {{c1::minimal backflow}} when cut, to prevent venous reflux into the lymphatics.",
  a=["To prevent postoperative venous reflux, a suitable recipient vein should present with minimal backflow after it is cut. Strong backflow from the subdermal veins may result in venous blood backflowing into the lymphatics. This results in a limited chance for lymphedema recovery, ecchymosis, and discomfort." + OT("P4-34"),
     "Choose small venules to avoid venous backflow." + OT("P7-45")],
  g70="Prior to anastomosis, it is helpful to ensure venous competence and absence of backflow." + G70,
  f=["O45_T1", "V3.3.7"])
C("When venous pressure exceeds lymphatic pressure, an {{c1::end-to-end}} lymphovenous anastomosis should not be done.",
  a=["When lymphatic pressure exceeds venous pressure, all configurations should work; end-to-end will often be chosen as it is the most technically straightforward." + N33,
     "When the pressure gradient is unfavorable, Bernoulli's principle indicates that side-to-side or end-to-side maximize the chance of overcoming venous pressure and creating anterograde flow." + N33],
  f=["V3.3.5", "V3.3.4"])
C("LVB configurations are named in a {{c1::lymphatic-to-vein}} convention, such as side-to-end, lambda, and octopus.",
  a=["A variety of anastomotic configurations have been developed to overcome these obstacles, named in a lymph-to-vein convention." + N33,
     "Named in a lymphatic-to-vein convention: (A) simple end-to-end anastomosis; (B) side-to-side anastomosis; (C) side-to-end anastomosis; (D) lambda anastomosis; (E) double end-to-side anastomosis; (F) octopus anastomosis." + N33],
  f=["V3.3.4", "G70_5", "N5_6"])
C("A {{c1::Y-shaped}} venule allows both afferent and efferent lymphatic flow to drain into the same venule.",
  a=["The first choice is an end-to-end anastomosis. If a Y-shaped venule is available, both afferent and efferent lymphatic flow can be diverted into the same venule." + OT("P7-45")],
  f=["O45_T1"])
C("For LVA in the leg, ICG is injected intradermally into the {{c1::first}} web space of the foot.",
  a=["A volume of 0.3 to 1.0 mL ICG is injected intradermally into the first web space of the affected leg to locate lymphatic vessels suitable for anastomosis. Similarly, the technique can be used for upper extremity lymphedema, performed with intradermal injection into the first and fourth web space." + OT("P7-45")],
  x="[CONFLICT: Neligan V4 ch3.2 injects the second and fourth interdigital spaces]", f=["O45_T1", "O45_1"])
C("Good LVA sites are the dorsum of the foot and lower leg, and in the arm, the dorsum of the hand and the {{c1::forearm}}.",
  a=["The dorsum of the foot and lower leg are usually good locations to perform LVAs in the lower extremity. The upper extremity presents a similar pattern, where it is easier to find suitable vessels on the dorsum of the hand and in the forearm compared to the upper arm." + OT("P7-45"),
     "LVAs may be more difficult to perform in the thigh area due to the greater width of the epifascial compartment." + OT("P7-45")],
  f=["O45_T1", "O45_1"])
C("Healthy lymphatics for bypass are most likely found in the {{c1::distal}} limb, because lymphatic injury progresses proximal to distal.",
  a=["Because of the proximal-to-distal progression of lymphatic injury described earlier, healthy lymphatics are most likely to be found in the distal aspect of the limb though the use of ultra high frequency (UHF) ultrasound has more recently challenged that belief. The most distally marked incision is made first." + N33,
     "Because the degeneration of lymphatic smooth muscle begins proximally in lymphedema, it was often difficult to find healthy, functionally preserved lymphatics in these regions." + N33],
  f=["V3.3.3", "V3.3.1"])
C("Lymphaticovenular bypass may be done under {{c1::local}} anesthesia.",
  a=["The procedure may be performed under local anesthesia, whereas general anesthesia is recommended if any movement during surgery is to be avoided." + OT("P7-45"),
     "It can be performed as an outpatient procedure under general anesthesia or under local anesthesia, depending on patient and physician preference." + N33],
  f=["V3.3.3"])
C("After LVA, {{c1::56% to 85%}} of patients can discontinue or decrease the class of compression.",
  g="Importantly, 56% to 85% of patients were able to discontinue or decrease the class of compression postoperatively. Complications following lymphovenous bypass were infrequent with an infection rate of 3.9% and lymphorrhea of 4.1%." + G,
  a=["A 2014 meta-analysis demonstrated a 48.9% reduction in limb circumference, with symptomatic improvement in 89.2% of patients and 56.3% able to discontinue compression therapy entirely." + N33],
  f=["G5"])
C("After lymphovenous bypass, the infection rate is {{c1::3.9%}} and lymphorrhea {{c2::4.1%}}.",
  g="Complications following lymphovenous bypass were infrequent with an infection rate of 3.9% and lymphorrhea of 4.1%." + G,
  a=["Reported complications include the need for additional procedures, lymphorrhea, minor wound healing problems, and cellulitis." + N33], f=["G5"])
C("After lymphovenous anastomosis, all studies report a {{c1::decrease}} in postoperative infections.",
  g="Similarly, quality-of-life scores utilizing both LYMQOL and SF-36 consistently demonstrated improvement across all domains for both upper and lower extremity lymphedema. All studies reported a decrease in the number of infections reported postoperatively." + G,
  a=["Reduced number of episodes of erysipelas after LVAs has been reported." + OT("P7-45")], f=["G5"])
C("The final improvement in limb circumference and pitting after LVA can take up to {{c1::12 to 18 months}}.",
  g70="Of note, it can take up to 12 to 18 months postoperatively to visualize the ultimate improvement in limb circumference and pitting edema. The minimal risk profile and overall patient benefit make this procedure a standard of care for patients with favorable anatomy." + G70,
  f=["G70_5"])
C("After LVA for arm lymphedema, mean volume differential reduction rises from 33% at 3 months to {{c1::42%}} at 12 months.",
  j="Mean volume differential reduction was 33% at 3 mos, 36% at 6 mos, and 42% at 12 mos" + J,
  a=["Constant improvement of volume reduction was observed from 33% 3 months after surgery to 42% after 1 year." + OT("P4-34")],
  f=["J3"])
C("Outcomes of lymphovenous bypass are {{c1::inferior::superior/inferior}} in the leg compared with the arm.",
  a=["A number of studies have demonstrated inferior outcomes after LVB for lower extremity versus upper extremity edema. This is thought to be due to the dependent position and higher venous pressure of the legs." + N33],
  j="In seven lower extremity patients, only 57% reported symptom improvement" + J,
  f=["V3.3.5", "O45_1"])
C("Immediate distal-to-proximal compression after lymphovenous bypass can help ensure {{c1::patency}}, especially with mild venous back-bleeding.",
  g="Immediate postoperative distal-to-proximal compression can help ensure patency especially when mild venous back-bleeding is encountered. The ideal number of bypasses to perform on a given affected extremity remains a matter of debate." + G,
  g70="Given the fragile nature of the anastomosis, patients are instructed to avoid use of compression garments and wraps for 1 month following surgery." + G70,
  a=["Other surgeons avoid compression for up to a month after LVB, being afraid of the shearing forces of pulling on a tight garment over the recent incisions." + N33],
  x="[CONFLICT: Grabb ch70 avoids compression garments and wraps for 1 month after LVA, and Operative Techniques P4-34 does not use garments]",
  f=["G5", "V3.3.7"], tags=[NR])
C("After lymphaticovenular bypass, patients are fitted for {{c1::30-40}} mm Hg garments at 3 or 4 weeks, when CDT resumes.",
  a=["Three or 4 weeks postoperatively, the patient is fitted for new 30–40 mmHg pressure garments. CDT is re-initiated at this time. The pressure garment is continued until sustained improvement is seen after which both the compression class/pressure and wear time may be weaned." + N33],
  f=["V3.3.7"])
C("The ideal number of lymphovenous anastomoses per limb {{c1::remains debated}}.",
  g="The ideal number of bypasses to perform on a given affected extremity remains a matter of debate." + G,
  g70="There is no consensus on the ideal number of anastomosis. Some studies suggested efficacy is proportional to the number of anastomoses, whereas some note two to three anastomoses per limb are adequate for decompression." + G70,
  j="Chang described lymphovenular bypass in 20 breast cancer patients and noted effective symptomatic improvement in 19 patients and quantitative lymphedema improvement in 13 patients using an average of 3.5 bypasses per patient" + J,
  f=["G70_5", "G5"])
C("A systematic review of LVA for arm lymphedema reported over {{c1::90%}} improvement in objective measurements.",
  g70="A systematic review of outcomes following LVA for management of upper extremity edema reported >90% improvement in objective measurements with many studies showing improvement in episodes of cellulitis as well." + G70,
  f=["G70_5"])
C("Reported LVA patency ranges from {{c1::0%}} at 3 weeks to 93% at 7 years.",
  a=["The most important consideration in performing LVA is that it is difficult to ensure a 100% patency rate after surgery. Patency has been reported as low as 0% patency 3 weeks after surgery by Puckett to 93% after 7 years of follow-up by Campisi et al." + OT("P4-34")],
  f=["O45_T1"])
C("LVA risks include bleeding, infection, dehiscence, anastomotic sclerosis, and {{c1::lymphocele}} often needing surgical ligation.",
  g70="Risks of the surgery include but are not limited to bleeding, infection, wound dehiscence, sclerosis of the anastomosis, and lymphocele often requiring surgical ligation." + G70,
  a=["Temporary local redness can occur due to venous backflow into the anastomosis. Deterioration of the lymphedema is a very rare complication, but can occur, after LVA surgery." + OT("P7-45")],
  f=["G70_5"])
C("LVA efficacy in {{c1::primary}} lymphedema is controversial, though harvesting node flaps in these patients risks donor lymphedema.",
  a=["LVB's efficacy in primary lymphedema is controversial. The abnormal structure and function of these patients' lymphatics may theoretically decrease the efficacy of LVB, leading many surgeons to recommend VLNT instead. Harvesting lymph node flaps from these patients may put them at risk for iatrogenic donor site lymphedema. LVB is a viable, safer alternative following a thorough workup of these patients' unique anatomy." + N33],
  f=["V3.3.1"])
C("Supermicrosurgical lymphaticovenular bypass was first described by {{c1::Koshima}}.",
  a=["First described by Koshima et al., supermicrosurgical LVB allowed for the anastomosis of smaller lymphatics with venules ranging from 0.1 to 0.6 mm in diameter." + N33,
     "Microsurgical lymphovenous bypass was first described by Jacobson and Suarez in a canine model in 1962." + N33],
  f=["V3.3.6"])
C("A Barcelona cocktail combines breast reconstruction with groin node transfer to the axilla and {{c1::LVA in the forearm}}.",
  a=["A “Barcelona cocktail” is a combination of microsurgical breast reconstruction with superficial groin lymph node transfer to the axilla and LVA in the forearm, which aims to complete surgical treatment at one stage." + OT("P4-34"),
     "Some surgeons advocate for the combination of two physiologic treatments – LVB and proximal VLNT – in moderate to severe lymphedema." + N33],
  f=["N5_9", "O34_2"])
C("Microsurgical lymphedema treatments achieve {{c1::less::more/less}} volume reduction than liposuction but gradually stop disease progression.",
  a=["Microsurgical treatments may not achieve the same degree of volume reduction as liposuction; instead, they gradually stop the disease progression by effectively draining lymphatic fluid into the venous system." + OT("P4-34")],
  f=["O34_2", "G4"])
C("After LVA in the leg, normal physical activity resumes after {{c1::3 weeks}}.",
  a=["Postop day 1, the patient is allowed to ambulate with full weight bearing with a low-pressure bandage applied (about 30 mm Hg), but with reduced physical activity. Normal physical activity can be resumed after 3 weeks." + OT("P7-45"),
     "Low molecular weight heparin is indicated the first postoperative week due to immobilization during surgery." + OT("P7-45")],
  f=["O45_T1"])

# ======================================================== vascularized lymph node transfer
C("In vascularized lymph node transplant, healthy nodes are moved as a {{c1::free tissue transfer}} with arterial and venous anastomoses.",
  g="In a lymph node transplant, healthy lymph nodes are transferred to the affected extremity as a free tissue transfer with standard arterial and venous anastomoses." + G,
  j="A flap containing lymph nodes is harvested from the donor site with an artery and vein and microsurgically anastomosed to a recipient artery and vein in the affected area" + J,
  a=["Vascularized lymph node transfer (VLNT) – selective transfer of lymph nodes on a vascular pedicle from non-lymphedematous region" + PE],
  f=["J2", "G6", "N5_8"])
C("Compared with LVA, lymph node transplant needs a separate donor site, longer operative time, and an {{c1::inpatient}} stay.",
  g="In contrast to the LVA procedure, this operation is more involved as it requires a separate donor site with larger incisions and longer intraoperative times and is an inpatient procedure." + G,
  f=["J2", "G6"])
C("The two proposed VLNT mechanisms are a lymphatic {{c1::pump}} and stimulation of {{c2::lymphangiogenesis}}.",
  a=["VLNT is thought to have two main mechanisms of action – as a lymphatic pump and through stimulation of lymphangiogenesis. Within the lymph node, there is a plexus through which the lymphatic and venous systems communicate." + N34],
  g70="Some suggest that the nodes transferred act as a lymphatic pump ultimately providing lymphovenous shunting, with one showing lymph drainage into the venous anastomosis. The other theory is resultant local reconstitution of lymphatic flow through the promotion of lymphangiogenesis, which is stimulated by growth factors such as VEGF and IL-10 produced by the transferred nodes." + G70,
  j="Addition of lymph nodes producing lymphangiogenic VEGF-C (vascular endothelial growth factor C) and acting as lymph pumping mechanism" + J,
  f=["J2", "V3.4.1"])
C("Transplanted lymph nodes stimulate lymphangiogenesis by delivering {{c1::VEGF-C}} to the recipient site.",
  a=["Transplanted nodes deliver growth factors such as VEGF-C to the recipient site, stimulating the generation of new lymphatic channels and repairing damaged lymphatics." + N34,
     "Over time, reported mechanisms of lymphedema reduction include reduction of scarring at the recipient site, hydrostatic “pumping” of intraflap lymph via arterial inflow and venous outflow, and lymphangiogenesis aided by the production of VEGF-C by the transplanted lymph nodes." + OT("P7-46")],
  f=["J2"])
C("ICG injected into a lymph node flap drains out through the {{c1::flap vein}}, supporting an inherent lymphaticovenous connection.",
  a=["By injection of ICG dye into the subcutaneous tissue of lymph node containing flaps, ICG is eventually drained via the flap donor vein. Conversely, drainage is absent when the dye is injected into non–lymph node-containing flap." + OT("P4-34")],
  f=["O34_T3", "O34_2"])
C("Lymph nodes placed in a dependent distal position act through a {{c1::catchment}} effect, shunting fluid to the low-pressure flap.",
  a=["Particularly when nodes are placed in a dependent, non-anatomic position within an affected extremity, lymph nodes have been shown to work through a catchment effect. Fluid is shunted from the diseased, high-pressure interstitium to the low-pressure environment of the lymph node flap." + N34,
     "Combined with “catchment effect” and “gravity” effect, VLNT placed in the distal recipient site would offer the most benefit for lymphatic drainage." + OT("P4-34")],
  f=["O34_T3", "A341"])
C("Proximal VLNT placement in a prior dissection site allows {{c1::scar release}}.",
  j="The proximal recipient bed in the lymphedematous extremity is prepared through scar release" + J,
  a=["In cases of secondary lymphedema with previous lymph node dissection, tumor removal, or traumatic scar, proximal placement facilitates scar release." + N34,
     "The proximal site is chosen when there is a definite area of scarring from previous surgery or radiation." + OT("P7-46")],
  f=["A342", "N5_8"])
C("Proximal versus distal VLNT placement shows {{c1::no::a/no}} significant difference in outcome.",
  g70="Placement distally or proximally in the extremity is an individualized process, and both have been shown to be effective in decreasing limb circumferences throughout the extremity with one meta-analysis citing no difference." + G70,
  a=["Available data seem to adhere to the following trends – upper extremity lymphedema responds better than lower extremity, and no significant difference in outcome is observed with anatomic vs. non-anatomic node placement." + N34],
  j="Distal versus proximal placement is controversial and some advocate dual flap placement in select patients" + J,
  f=["A341", "A342", "TO46_3"])
C("VLNT responds better in the {{c1::upper::upper/lower}} extremity.",
  a=["Available data seem to adhere to the following trends – upper extremity lymphedema responds better than lower extremity, and no significant difference in outcome is observed with anatomic vs. non-anatomic node placement." + N34],
  f=["A342"])
C("VLNT is generally considered for ISL stage {{c1::II to IV}} lymphedema, with earlier stages managed nonoperatively or with LVB.",
  a=["Generally, VLNT is considered for patients with International Society of Lymphology (ISL) stage II–IV lymphedema, with earlier stages managed nonoperatively or with LVB. Patients with active malignancy should not undergo VLNT." + N34],
  x="[VERIFY: ISL staging runs 0 to III, so the stage IV in this source sentence does not fit the ISL scale]", f=["A341", "TG112_1"], tags=[NR])
C("Patients with active {{c1::malignancy}} should not undergo VLNT.",
  a=["Patients with active malignancy should not undergo VLNT." + N34], f=["A341"])
C("Unlike LVB, VLNT {{c1::does not::does/does not}} rely on functional native lymphatic vessels.",
  a=["In contrast, VLNT does not rely upon functional native lymphatic vessels. Therefore, it may be used in these patients." + N34,
     "LVB may not be appropriate for patients with more advanced disease or those with congenital lymphedema." + N34],
  g70="Although LVA is useful in earlier stages with functioning lymphatic channels in the upper extremity, vascularized lymph node transfers can be used as an adjunct treatment or in those patients with more advanced disease without available targets for direct anastomosis." + G70,
  f=["A341", "O34_2"])
C("Before VLNT, at least {{c1::3 months}} of active physical therapy is required to reduce limb fluid.",
  a=["All patients considered for physiologic surgery to address lymphedema should be optimized non-surgically. This optimization includes weight loss, physical exercise, and effective decongestive therapy. A minimum of three months of active involvement in a physical therapy program is required, resulting in the reduction of limb fluid prior to surgery." + N34],
  f=["A341"])
C("In advanced-stage lymphedema, VLNT gives {{c1::better::better/worse}} results than LVA.",
  a=["In patients with advanced stage lymphedema, it has been reported that VLNT has better results than does LVA." + OT("P4-34"), "VLNT can be effective in patients with different stages of lymphedema, including advanced stage." + OT("P4-34")],
  f=["O34_2"])
C("Where reported, {{c1::53% to 78%}} of patients discontinue conservative therapy after lymph node transplant.",
  g="In the studies that reported on discontinuation of the need for conservative therapy, this ranged from 53% to 78% of patients. Subjective improvement was noted in 84% to 100% of patients." + G,
  f=["G6", "G11"])
C("In the randomized trial, lymph node transplant improved infection, function, and quality of life {{c1::more::more/less}} than conservative therapy alone.",
  g="For the included randomized controlled trial, the improvement in infection, function, and quality of life was higher in the lymph node transplant group versus conservative therapy alone." + G, f=["G6"])
C("VLNT flap loss rates in larger series are under {{c1::1%}}.",
  a=["Universal to all free flap VLNT is the risk of vascular pedicle thrombosis and flap failure, though reports of these complications appear to be under 5%, with larger series reporting flap loss rates under 1%." + N34],
  f=["J2"])
C("Objective results after VLNT are typically not seen until {{c1::1 year}} after surgery.",
  a=["The VLNT is like any free flap, requiring time for neovascularization and lymphangiogenesis. Typically, objective measurement results are not seen until 1 year postoperatively. Patients often report symptomatic improvement almost immediately postoperatively, especially in cases where scar tissue has been excised and vascularized flap is placed." + OT("P7-46")],
  f=["O46_T1"])
C("After VLNT, symptom and objective improvement ranges from {{c1::60% to 88%}}.",
  g70="Improvement in symptoms and objective measurements can range between 60% and 88% in a variety of studies." + G70,
  a=["In her 20-year experience in over 1500 patients, Becker has reported some degree of improvement in 98% of patients, with 40% of patients with ISL stage I–II disease experiencing “complete normalization” of the affected extremity after VLNT." + N34],
  f=["G70_7"])
C("In the upper extremity, common VLNT recipient sites are the axilla, elbow, and {{c1::wrist}}.",
  g70="In the upper extremity, common targets for transfer include the axilla, elbow, or wrist." + G70,
  a=["In the upper extremity, nodes may be transplanted to the axilla, elbow, or wrist, and in the lower extremity, to the groin, distal thigh, proximal leg, or ankle." + N34],
  f=["A342", "TO46_3", "G70_7"])
C("For a wrist VLNT recipient site, the artery is the radial artery branch in the snuffbox and the vein is the {{c1::cephalic}} vein.",
  a=["To use the wrist as the recipient site, the dorsal branch of radial artery in the snuffbox is often selected as a recipient artery, and the cephalic vein is often selected as a recipient vein." + OT("P4-34"),
     "Arterial microanastomosis is done ETE to a superficial branch of the radial artery at the anatomical snuffbox. Venous microanastomosis is done ETE to a branch of the cephalic vein." + OT("P7-46")],
  f=["O34_T3", "G70_7"])
C("At the medial elbow VLNT recipient site, the anterior recurrent ulnar artery and the {{c1::basilic}} vein are used.",
  a=["The anterior recurrent ulnar artery and the basilic vein are identified and used for ETE anastomosis." + OT("P7-46")], f=["TO46_3", "A342"])
C("In the axilla, VLNT recipient vessels are the {{c1::thoracodorsal or lateral thoracic}} vessels.",
  a=["The TD or LT vessels are identified and preserved. Arterial and venous anastomosis is done end to end (ETE) to these vessels." + OT("P7-46")],
  g70="In the setting of axillary radiation, fibrosis can be quite extensive and careful dissection is needed of recipient vessels such as the thoracodorsal and lateral thoracic systems." + G70,
  f=["N5_8", "TO46_3"])
C("At the dorsal ankle, the VLNT recipient vessels are the {{c1::dorsalis pedis}} vessels.",
  a=["The dorsalis pedis (DP) vessels are identified and preserved for microanastomosis. This can be done in an ETE or ETS fashion for both the flap artery and vein." + OT("P7-46")],
  f=["TO46_3", "A341"])
C("Distal VLNT recipient sites such as wrist and ankle allow tension-free closure with a {{c1::skin paddle}}, but look displeasing.",
  a=["Wrist: Tension-free closure with skin paddle, Ease of monitoring. Aesthetically displeasing skin paddle, May require skin graft." + OT("P7-46"),
     "A skin paddle can be helpful when closure of native skin over the lymph nodes is tight, such as at the wrist, but is not cosmetically appealing. This can be resolved by excision of the skin paddle at a second stage." + OT("P7-46")],
  f=["TO46_3", "O34_T3"])
C("A distal forearm VLNT recipient site requires excision of {{c1::fibrofatty}} tissue to make a pocket for the flap.",
  a=["Recipient site markings in distal forearm. Recipient site undergoes significant excision of fibrofatty tissue." + N47,
     "The fibrotic tissue should be removed to create a pocket with adequate space for a lymph node flap inset and adequate space to compensate for swelling of the lymph node flap after absorbing the lymphatic fluid inside the flap." + OT("P4-34")],
  j="The distal recipient site is prepared by removing an adequate amount of lymphedematous fat and superficial fascia to allow tension-free inset of the VLNT" + J,
  f=["N5_7", "O34_T3"])
C("Distal leg VLNT at the Boston center uses the {{c1::medial sural}} vessels, with resection of the overlying medial gastrocnemius head.",
  g="Placement of lymph node transplants in the distal extremity often requires intraoperative debulking of soft tissues to accommodate the flap. In this case of lower extremity lymphedema, the medial sural recipient vessels are identified and dissected for a length of 6 cm. Once the vessels are isolated, the head of the medial gastrocnemius muscle superficial to the vessels is resected." + G,
  f=["G10", "G11"])
C("The preferred omental lymph node inset is a {{c1::flow-through}} configuration to the medial sural vessels.",
  g="Our preferred inset of the omental lymph node transplant is in a flow-through configuration." + G,
  f=["G11"])
C("The Boston center prefers the {{c1::omental}} lymph node flap for its minimal donor lymphedema and immunogenic properties.",
  g="Our preferred donor site for lymph node transplantation is the omental lymph node flap based on the minimal risk of donor site lymphedema and its immunogenic properties. Our preferred recipient site for lymph node transplants is the distal extremity given the prevalence of a distal distribution of edema on MRIs of these patients." + G,
  f=["G6", "G11"])
C("For lower extremity lymphedema, lymph nodes are traditionally harvested from the {{c1::upper torso}}.",
  g="Traditionally, in lower extremity lymphedema, the lymph nodes are harvested from the upper torso. Conversely, for upper extremity lymphedema, the most common approach is to obtain lymph nodes from the lower body such as the groin." + G,
  a=["For lower extremity lymphedema, groin nodes are not harvested, but all other donor sites may be employed." + N34],
  f=["V3.4.3", "V3.4.5", "TN341", "TJ69_1"])
C("For upper extremity lymphedema, {{c1::ipsilateral supraclavicular}} nodes are usually not recommended as a VLNT donor.",
  a=["In the case of upper extremity lymphedema, ipsilateral supraclavicular nodes are usually not recommended, but contralateral supraclavicular, ipsilateral lateral thoracic, groin, submental, or intra-abdominal nodes may be used." + N34],
  f=["TN341", "V3.4.3"])
C("The workhorse lower torso VLNT donor site is the groin flap, based on the {{c1::superficial circumflex iliac}} artery and vein.",
  g="From the lower torso, the groin flap is the donor site workhorse for lymph node harvest, and the flap is based on the superficial circumflex iliac artery and vein." + G,
  j="Inguinal: Superficial circumflex iliac. 2–4 nodes. Well-hidden groin crease scar. 1.6% iatrogenic lower extremity lymphedema risk" + J,
  a=["Superficial inguinal: Superficial circumflex iliac or superficial inferior epigastric vessels" + N47],
  f=["V3.4.1", "V3.4.2", "TJ69_1", "TN471"])
C("Groin lymph node flap drawbacks are donor site lymphedema of the leg and a {{c1::short}} pedicle.",
  g="Advocates of this approach note the ability to harvest these lymph nodes in concert with a deep inferior epigastric perforator flap for breast reconstruction as well as the relatively inconspicuous scar. However, a significant drawback is the risk of causing donor site lymphedema of the lower extremity and a short pedicle." + G,
  a=["Disadvantages: Thick flap, Short pedicle" + OT("P4-34")],
  f=["V3.4.2", "TO34_2"])
C("Iatrogenic lower extremity lymphedema after groin lymph node harvest is about {{c1::1.6%}}.",
  j="1.6% iatrogenic lower extremity lymphedema risk" + J,
  a=["Of all the lymph node donor sites discussed, the groin carries the second greatest risk of iatrogenic lymphedema, reported at 1.6%. To minimize this risk, reverse lymphatic mapping is recommended." + N34],
  f=["TJ69_1", "V3.4.1"])
C("Groin VLNT nodes lie just deep to {{c1::Scarpa}} fascia, lateral to the superficial inferior epigastric vessels.",
  a=["The flap is developed by dissecting through the adipose tissue lateral to the superficial inferior epigastric vein. Here, lymph nodes are identified just deep to Scarpa's fascia." + N34,
     "The lymph nodes are located in the fat lateral to the SIE vessels and around the SCI vessels, superior to the inguinal ligament. Their superficial border is the Scarpa fascia and the deep boundary is the muscular aponeurosis." + OT("P7-46")],
  f=["O46_T3", "V3.4.1"])
C("Groin nodes draining the leg, excluded from the flap, lie {{c1::medial}} to the superficial inferior epigastric vessels, deeper, and below the inguinal ligament.",
  a=["These nodes, which should be carefully excluded from the flap, typically lie medial to the superficial inferior epigastric vessels, in a deeper plane, and inferior to the inguinal ligament. Gamma probe is used to identify these sentinel nodes." + N34],
  x="Dissection never crosses the groin crease", f=["V3.4.1", "O46_T3"])
C("In reverse lymphatic mapping, {{c1::technetium}} injected in the foot marks the leg sentinel nodes, while ICG in the abdomen marks flap nodes.",
  a=["Reverse lymphatic mapping is done for the side that lymph nodes are to be harvested from. This first involves the preoperative injection of technitium-99–labeled albumin into the medial thigh." + OT("P7-46"),
     "In any cases of lymph node flap harvest where donor site lymphedema is a possibility, reverse lymphatic mapping is recommended." + G,
     "Reverse lymphatic mapping an option to prevent unintentional harvest of sentinel lymph nodes, reducing the risk of lymphedema in donor site" + PE,
     "The morning of surgery, the patient is injected in the first and second web space of the foot on the side of the inguinal donor site. Four 0.1 mL intradermal injections of indocyanine green dye are administered across the lower abdomen on the donor side, halfway between the umbilicus and the inguinal ligament." + FL],
  x="Operative Techniques P7-46 injects technetium-labeled albumin into the medial thigh", f=["G70_7", "O46_T3"])
C("In groin reverse lymphatic mapping, the site is abandoned if flap technetium signal exceeds {{c1::30%}} of the leg sentinel node.",
  a=["If there is an intense signal present (>30% of the lower limb sentinel node), the site is abandoned and an alternative site (often the supraclavicular donor site) is used." + FL,
     "The radioactive count of the flap should be no more than 10% of the sentinel lymph node, and ideally, as low as possible." + FL],
  x="Flap count should be no more than 10% of the sentinel node", f=["O46_T3", "V3.4.1"])
C("The supraclavicular lymph node flap is based on the {{c1::transverse cervical}} artery and vein.",
  g="The supraclavicular flap is primarily based on the transverse cervical artery and vein." + G,
  g70="Supraclavicular lymph nodes base on the transverse cervical artery (red arrow) and vein (blue arrow). Omohyoid muscle divided (black arrow)." + G70,
  a=["The supraclavicular flap is based on the supraclavicular artery, a branch of the transverse cervical artery (TCA) arising from the subclavian artery. This flap includes lymph nodes from the neck level Vb." + N34],
  f=["V3.4.3", "G70_6", "O46_T1", "TN471"])
C("The supraclavicular lymph node flap includes nodes from neck level {{c1::Vb}}.",
  a=["This flap includes lymph nodes from the neck level Vb. There is minimal donor site morbidity, as these nodes typically drain intrathoracic structures." + N34],
  f=["V3.4.3"])
C("The supraclavicular flap lies in a triangle bordered by the external jugular vein laterally, the {{c1::sternocleidomastoid}} medially, and the clavicle inferiorly.",
  a=["The flap is found within an anatomical triangle bordered by the external jugular vein laterally, the sternocleidomastoid muscle medially, and the clavicle inferiorly." + N34],
  f=["V3.4.4", "O46_T1"])
C("During supraclavicular node harvest, the {{c1::omohyoid}} is divided, and the phrenic nerve is protected on the anterior scalene.",
  a=["The omohyoid muscle is identified and transected. Deep dissection is carried out medially until the anterior scalene muscle is identified. This is the deepest plane of dissection, and the phrenic nerve is visualized on the anterior surface of the muscle and protected." + N34],
  f=["V3.4.3", "G70_6"])
C("The {{c1::right::right/left}} neck is the preferred supraclavicular donor, to avoid the thoracic duct.",
  a=["Given the presence of the thoracic duct on the left, the right neck donor site is preferred. However, in cases of right upper extremity lymphedema, the left neck is used to avoid any further injury to the affected side." + N34,
     "Lymph node harvest from the right neck is preferable to avoid the risk of damaging the thoracic duct in the left side of the neck." + OT("P7-46")],
  f=["V3.4.3", "O46_T1"])
C("The major risk of supraclavicular node harvest is injury to the thoracic duct, the {{c1::phrenic}} nerve, and sensory nerves.",
  g="Although reports of upper extremity donor site lymphedema have been reported from this flap, the risk is considered less than for a groin flap. Instead, the major risk of this approach is injury to nearby critical structures including the thoracic duct, phrenic nerve, and sensory nerves." + G,
  g70="Supraclavicular lymph node harvest can result in damage to critical vascular structures such as the internal jugular vein, phrenic nerve injuries causing paralysis of the diaphragm, and thoracic duct injuries." + G70,
  f=["V3.4.3", "TN341"])
C("A chyle leak after groin or supraclavicular node harvest is typically managed with a {{c1::low fat}} diet.",
  a=["Chyle leak is typically managed with a low fat diet, but leaks that fail to resolve within a few days or that have large volume output require surgical exploration for ligation of lymphatics." + N34],
  f=["V3.4.3"])
C("The lateral thoracic lymph node flap uses level {{c1::I}} axillary nodes, lateral and inferior to the pectoralis minor.",
  g="The lateral thoracic lymph node flap is based on the lateral thoracic artery and vein and utilizes level 1 axillary lymph nodes. This flap offers the advantage of being able to be tailored to the donor site but does carry the potential for upper extremity donor site lymphedema as well as sacrifice of terminal branches of the thoracodorsal nerve." + G,
  a=["The lateral thoracic lymph nodes may be harvested off the lateral thoracic artery or a branch of the thoracodorsal axis, with care taken to harvest only level I nodes lateral and inferior to the pectoralis minor muscle." + N34],
  f=["V3.4.5", "V3.4.6", "O46_T2"])
C("The lateral thoracic lymph node flap risks arm donor lymphedema and sacrifice of terminal branches of the {{c1::thoracodorsal}} nerve.",
  g="This flap offers the advantage of being able to be tailored to the donor site but does carry the potential for upper extremity donor site lymphedema as well as sacrifice of terminal branches of the thoracodorsal nerve." + G,
  f=["V3.4.5", "TO34_2"])
C("Iatrogenic lymphedema after lateral thoracic node harvest is as high as {{c1::13%}}.",
  j="Axillary/Lateral thoracic: Lateral thoracic artery: 87.5%, Thoracodorsal artery: 12.5%. 3 nodes. Iatrogenic lymphedema as high as 13%. Should be performed only with reverse node mapping" + J,
  a=["This flap has been most strongly associated with iatrogenic lymphedema, and therefore, reverse mapping is advocated." + N34],
  f=["TJ69_1", "V3.4.5"])
C("The lateral thoracic node flap is supplied by the lateral thoracic artery in {{c1::87.5%}} and the thoracodorsal artery in 12.5%.",
  j="Axillary/Lateral thoracic: Lateral thoracic artery: 87.5%, Thoracodorsal artery: 12.5%" + J,
  a=["If the lymph nodes alone are harvested, the LT pedicle is preferred as they are the preferential supply." + OT("P7-46")],
  f=["TJ69_1", "V3.4.5"])
C("The submental lymph node flap carries cervical level {{c1::Ia and Ib}} nodes on the submental artery.",
  g="The submental lymph node flap involves the cervical level Ia and Ib lymph nodes and is based on the submental artery. The risk of donor site lymphedema is minimal with this procedure; however, it does risk injury to the marginal mandibular nerve and may result in a conspicuous scar." + G,
  a=["Cheng and colleagues modified the submental flap harvest to include lymph nodes at neck levels Ia and Ib and transferred it to a distal recipient site for treatment of lower extremity lymphedema." + OT("P4-34")],
  f=["V3.4.7", "O34_T2", "TN471"])
C("The main risk of submental lymph node harvest is injury to the {{c1::marginal mandibular}} nerve, with a visible scar.",
  g="The risk of donor site lymphedema is minimal with this procedure; however, it does risk injury to the marginal mandibular nerve and may result in a conspicuous scar." + G,
  j="Submental: Submental artery. 2–3 nodes. Reliable anatomy. Low donor site morbidity. Marginal mandibular nerve at risk. Visible scar" + J,
  a=["The disadvantage of this flap is the potential injury to the marginal mandibular branch during flap dissection. To prevent this, meticulous dissection of the nerve off the facial vessels is required with the assistance of an operative microscope." + OT("P4-34")],
  f=["O34_T2", "V3.4.7", "TJ69_1"])
C("Partial {{c1::platysma}} preservation during submental node harvest prevents marginal mandibular pseudoparalysis.",
  a=["Additionally, the platysma muscle may be completely or partially sacrificed, resulting in pseudoparalysis of the marginal mandibular nerve. For prevention, the authors recommend partial platysma preservation during flap harvesting." + OT("P4-34")],
  f=["O34_T2"])
C("Compared with the groin flap, the submental node flap has a {{c1::longer}} pedicle, larger vessels, and a thinner flap.",
  a=["Compared to the groin lymph node flap, the submental flap has a longer vascular pedicle with a larger vessel size for microsurgical anastomosis and lymphatic drainage. The flap thickness is less than that of the groin flap, making it a better choice in terms of postoperative appearance of the recipient site when distal transfer is selected." + OT("P4-34")],
  f=["TO34_2", "O34_T2"])
C("The omentum itself has no lymph nodes but lymphatic {{c1::lakes}}, and the omental node flap rides on the gastroepiploic vessels.",
  g="While the omentum itself does not have lymph nodes, and instead lymphatic lakes, the omental lymph node flap is based on the gastroepiploic vessels and their associated lymph nodes. This flap can be harvested from the abdomen laparoscopically, and the flap can be tailored to the recipient site with minimal risk of donor site lymphedema." + G,
  j="Omental: Right, middle, or left omental vessels. 3–5 nodes. Flap may be split based on lymph node clusters and vascular arcades. Reliable anatomy. No skin paddle. Nodes only along the gastroepiploic vessels. Risks associated with laparotomy, pancreatic injury" + J,
  f=["G6", "N348", "TJ69_1"])
C("Major risks of omental lymph node harvest are hernia, bowel injury, and {{c1::pancreatitis}}.",
  g="The major risks of this approach are intra-abdominal complications including hernia, bowel injury, and pancreatitis." + G,
  a=["Furthermore, in the case of greater omental harvest, some of the more serious reported complications are pancreatitis and ileus, and for mesenteric node harvest, internal hernia and bowel obstruction are known risks." + N34],
  f=["G6", "N348", "TO34_2"])
C("The omental lymph node flap can be {{c1::split}} into two flaps for multiple affected sites.",
  g70="Of note, the gastroepiploic lymph node transfer can be separated into two flaps in the event of multiple affected sites." + G70,
  a=["Double omentum lymph node transplant after axillary scar release." + N47],
  f=["N5_8", "N348"])
C("Neither intra-abdominal lymph node donor site offers a {{c1::skin paddle}}.",
  g="It should be noted that neither intra-abdominal donor site offers a skin paddle." + G,
  a=["Compared with the cutaneous lymph node flaps, the omentum flap lacks a skin paddle for replacing skin defects or flap monitoring after transfer." + OT("P4-34")],
  f=["G6", "V3.4.9"])
C("The jejunal mesenteric lymph node flap is based on branches of the {{c1::superior mesenteric}} vessels.",
  g="Similarly, the jejunal mesenteric lymph node flap is based on branches of the superior mesenteric vessels. This flap offers minimal risk of donor site lymphedema but carries the same risk of intra-abdominal complications." + G,
  j="Mesenteric: Jejunal or appendiceal mesentery. Vascular arcade and nodes identified via transillumination. Nodes found within the proximal third of jejunal mesentery" + J,
  f=["V3.4.9", "TJ69_1"])
C("Mesenteric lymph nodes for transfer are found within the proximal {{c1::third}} of the jejunal mesentery.",
  j="Nodes found within the proximal third of jejunal mesentery. No donor site lymphedema. Ability for multiple node bundles to be transferred. Risk of damaging the blood supply of the adjacent small bowel" + J,
  f=["V3.4.9", "TJ69_1"])
C("Intraoperative ultrasound on the back table confirms the {{c1::lymph nodes}} in a harvested omental flap.",
  g="A back table photograph of a harvested omental flap weighing 35 g. Intraoperative ultrasound scan was used to confirm the presence of seven lymph nodes (LNs) along the gastroepiploic vessels." + G,
  f=["G6"])
C("The most common VLNT combined with autologous breast reconstruction is the superficial {{c1::inguinal}} node flap with a DIEP flap.",
  g70="Autologous breast reconstruction with superficial inguinal lymph nodes remains the most common VLNT combined with autologous breast reconstruction. These groin lymph nodes can be transferred en bloc with a DIEP (deep inferior epigastric artery perforator flap) without additional incisions or donor sites." + G70,
  a=["For patients with lymphedema who are also seeking delayed breast reconstruction, the authors advocate for combined abdominal free flap-based breast reconstruction with superficial inguinal lymph node transfer." + N47],
  f=["N5_9", "V3.4.2"])
C("When DIEP flap and groin nodes are combined, a second {{c1::venous}} anastomosis of the superficial circumflex iliac vein goes to the axilla.",
  a=["A second venous anastomosis is performed between the superficial circumflex iliac vein and a branch of the thoracodorsal or axillary vein, with nodes placed in the axilla." + N34,
     "The pedicle of the abdominal flap is then anastomosed to the internal mammary vessels, with supercharging of the lymph node vein to an axillary recipient vein." + OT("P7-46")],
  g70="However, if perfusion is limited in the inguinal lymphatics harvested with the flap, a secondary anastomosis typically to the thoracodorsal vessels is necessitated." + G70,
  f=["V3.4.2", "N5_9", "O46_T3"])
C("For combined breast reconstruction and groin nodes, a {{c1::contralateral}} flap lets the nodes reach the axilla.",
  a=["The authors typically harvest a contralateral flap to ensure the lymph nodes are able to reach the axilla, after flap inset and rotation in the breast pocket. An additional venous anastomosis is performed in the axilla to prevent venous congestion, as well as provide drainage of the lymph node basin." + N47],
  f=["N5_9"])
C("CT angiography for inguinal node harvest targets the most {{c1::cranial and lateral}} nodes, avoiding caudal nodes that drain the leg.",
  a=["The lymph nodes supplied by the superficial circumflex iliac vessels are targeted, typically selecting the most cranial and lateral inguinal nodes, avoiding the caudal nodes that drain the lower extremity to reduce the risk of secondary lymphedema." + N47],
  f=["N5_5"])
C("After breast reconstruction with VLNT, direct pressure and massage of the {{c1::axilla}} are avoided.",
  g70="Postoperatively, the patient is instructed to maintain use of compression and other conservative measurements with avoidance of direct pressure/massage in the axilla." + G70,
  f=["N5_9"])
C("Axillary vein compression by scar can be treated by scar release at the time of axillary {{c1::VLNT}}.",
  g70="Should axillary vein extrinsic compression be identified, an option for surgical intervention includes direct scar contracture release of the axillary vein at the time of axillary VLNT. By placing the lymph node flap along the axillary vein, the goal is to provide healthy, well-vascularized tissue to prevent recurrent contracture." + G70,
  a=["Ultrasonography is frequently used in the axilla after lymphadenectomy to evaluate for narrowing or strictures of the axillary vein." + N47],
  f=["N5_8"])
C("Distally transferred lymph node flaps may need {{c1::no}} postoperative compression garment.",
  a=["In contrast to the need for a compression garment after surgery in patients receiving lymph node transfer to the axilla, the authors do not recommend a compression garment for patients with a distally transferred lymph node flap." + OT("P4-34")],
  x="[CONFLICT: Operative Techniques P7-46 continues compression after VLNT]", f=["O34_T3"])
C("Frequent upper extremity cellulitis {{c1::is not::is/is not}} a contraindication to VLNT and can be an indication for it.",
  a=["Frequency of upper extremity cellulitis has been shown to decrease after vascularized lymph node transfers, and is not a contraindication for surgery. It can, in fact, be considered an indication for lymph node transfer." + I],
  g="We also take into careful consideration a history of infections, which would lean our decision making toward lymph node transplantation." + G,
  f=["A342", "G9"])
C("Extensive lipomatous change on MRI makes a patient a {{c1::poor}} candidate for vascularized lymph node transfer.",
  a=["Vascularized lymph node transfers are thus most effective early in the disease process when changes of \"lipedema\" have not yet occurred. Once there is extensive fatty tissue in the limb, excisional procedures like liposuction or direct excision may be more effective." + I],
  f=["A341", "G9"])
C("VLNT complications include donor lymphedema, lymphorrhea, flap failure, and lymphedema {{c1::recurrence}}.",
  a=["Complications of vascularized lymph node transfer: Lymphedema of donor site, Donor site pain, Lymphorrhea, Wound infection, Flap failure, Hematoma, Recurrence of lymphedema" + OT("P7-46")],
  j="Microsurgical techniques: Donor site lymphedema, Lymphocele, Local infection and wound breakdown, Hematoma, Vascular anastomotic thrombosis (2% risk), Donor site complications" + J,
  f=["J2"])
C("Lymph vessel transplantation, first reported by {{c1::Baumeister}}, harvests ventromedial thigh lymphatics as interposition grafts.",
  j="Baumeister et al first reported lymph vessel transplantation in 1986. Technique: Patent blue dye is subcutaneously injected into the first and second web spaces of the foot. Two or three ventromedial thigh lymph vessels are harvested." + J,
  f=["J2"])

# ======================================================== immediate lymphatic reconstruction
C("Immediate lymphatic reconstruction bypasses severed lymphatics into a {{c1::vein}} right after nodal dissection.",
  g="Originally termed the lymphatic microsurgical preventive healing approach, and more recently referred to as ILR, this technique aims to identify severed lymphatics intraoperatively, immediately following nodal dissection, and then bypass them into a native vein." + G,
  g70="LYMPHA performs a prophylactic lymphovenous anastomosis at the time of an axillary dissection." + G70,
  j="NOTE: Consider prophylactic LVA at the time of node dissection to minimize the risk of developing lymphedema." + J,
  f=["G7", "G70_4"])
C("LYMPHA stands for {{c1::lymphatic microsurgical preventive healing approach}}.",
  g70="The lymphatic microsurgical preventative healing approach (LYMPHA) was first described in 2009 as a method of immediate lymphatic reconstruction to reduce the risk of lymphedema." + G70,
  g="A modern approach to surgical risk reduction was described in 2009 by Boccardo et al." + G, f=["G70_4", "G7"])
C("LYMPHA reduces lymphedema rates after axillary dissection by at least {{c1::50%}}.",
  g70="LYMPHA has been shown to reduce rates of lymphedema by at least 50% with some studies documenting ~10% risk of lymphedema development after this surgical intervention." + G70,
  g="A systematic review in 2022 identified 11 studies reporting outcomes after ILR and noted a significant reduction in lymphedema incidence compared with no prophylactic surgical intervention." + G,
  f=["G70_4", "G7"])
C("Lymphedema incidence after LYMPHA is as low as {{c1::2.1%}} in a systematic review.",
  g70="Lymphedema incidence following LYMPHA has demonstrated to be as low as 2.1% in a recent systematic review, whereas other studies report rates between 3.1% and 12.5%." + G70,
  a=["Immediate lymphatic reconstruction shows an incidence of 9.1% at short-term follow-up." + N35],
  f=["G70_4"])
C("Immediate lymphatic reconstruction is not limited to breast cancer and is used in {{c1::melanoma}} and gynecologic cancers.",
  g70="Of note, this technique has also been successfully used for immediate lymphatic reconstruction in melanoma and gynecologic cancers, not just in patients with breast cancer." + G70,
  f=["G70_4"])
C("In LYMPHA, blue dye is injected in the medial proximal arm for axillary {{c1::reverse mapping}} of arm lymphatics.",
  g70="Prior to incision, Lymphazurin was injected into the dermal, subdermal, and subcutaneous fat levels at three sites of the medial proximal arm for axillary reverse mapping. During the axillary dissection, blue dye– labeled lymphatics were identified and ligated at maximal length by the surgical oncologist as they performed the level I and II axillary lymph node dissection." + G70,
  f=["G70_4"])
C("LYMPHA anastomoses are typically done by a {{c1::telescope}} method or direct end-to-end.",
  g70="Anastomoses are typically performed using a telescope method or direct end-to-end anastomosis." + G70,
  g="The arm lymphatics have been intussuscepted into a vein immediately following ALND." + G,
  f=["G70_4", "G7"])
C("In immediate lymphatic reconstruction, recipient veins are most often branches of the {{c1::thoracodorsal}} system.",
  a=["Most often, branches of the thoracodorsal system are easily identified and dissected to sufficient length to reach the transected ends of the lymphatics. When there is insufficient length and/or the veins are too small in caliber, a vein graft may be used to bridge the gap between the lymphatic and recipient veins." + N47],
  f=["G7", "G70_4"])
C("In the Campisi technique, lymphatics are drawn into the recipient vein with a {{c1::U-stitch}}.",
  a=["A Campisi technique is employed for the lymphovenous bypass. The lymphatic vessels are captured by a 9-0 or 10-0 nylon U-stitch and intussuscepted into the recipient vein. Additional peripheral sutures using an 11-0 nylon are placed between the vein border and the perilymphatic adipose tissue to secure the anastomosis. Fibrin glue is applied to prevent any leakage." + N47],
  f=["G7"])
C("Transient edema after LYMPHA appears more than {{c1::2 weeks}} after surgery and resolves within 6 months.",
  g70="There is a transient edema phenomenon described as the presence of arm swelling on clinical examination, or patient-reported swelling or heaviness, more than 2 weeks after surgery and typically resolving within 6 months of onset." + G70,
  f=["G70_4"])
C("ILR results need caution because lymphedema incidence after axillary dissection peaks at {{c1::2 years}}, beyond most follow-up.",
  a=["However, most studies have not implemented an adequately long follow-up period to catch the development of lymphedema; its incidence peaks 2 years after axillary lymph node dissection. Therefore, the promising results of ILR must be interpreted with caution until further, more rigorous follow-up can be done." + N33],
  f=["G7"])
C("Rerouting lymph from near a proximal tumor raises {{c1::oncologic}} concern with ILR, as in groin ILR for leg melanoma.",
  a=["Concerns have arisen regarding the unknown oncologic implications of rerouting lymph vessels associated with proximal malignant tumors into the systemic circulation. Such a situation exists, for example, when doing ILR in the groin of a patient with a lower leg melanoma. The axilla, on the other hand, is distal to the breast tumor so the risk is less." + N33],
  f=["G7"])
C("At the Boston center, all breast cancer patients having ALND get preoperative ICG lymphography and {{c1::ILR}}.",
  g="For prevention, all patients with breast cancer undergoing an ALND at our institution are entered into our surveillance program, undergo a preoperative ICG lymphography to map their lymphatic anatomy, and undergo ILR." + G,
  f=["G8", "G7"])

# ======================================================== updates to existing notes (additive only)
UPD = {
"MhI9fWVFmx": dict(add=dict(j="Known as Stewart-Treves syndrome, if it occurs after mastectomy" + J,
                            a="Stewart-Treves Syndrome: cutaneous angiosarcoma that develops in the setting of chronic lymphedema. Best treated by wide local excision or amputation." + PE),
                   tags_add=[FG.TPE]),
"ynZYRYByCw": dict(add=dict(g="Anastomoses of vessels smaller than 0.8 mm is considered super- microsurgery." + G)),
}
DUP_OK = []

# ======================================================== figure and table scope
FIGSCOPE = ["grabb 112", "grabb 70", "janis 69", "prs 26", "neligan V1-28", "neligan V4-3.1", "neligan V4-3.2", "neligan V4-3.3", "neligan V4-3.4",
            "neligan V4-3.5", "neligan V5-47", "optech P4-34", "optech P7-45", "optech P7-46", "optech P7-47", "optech P7-48", "flaps 8",
            "netter 7", "netter 407", "netter 475"]
FIGSKIP = {
 "neligan5_4:V4-3.1:3.1.1": "historical illustration of early lymphatic anatomy, no testable sign, step or structure beyond what the anatomy figures show",
 "neligan5_4:V4-3.5:3.5.1": "before and after photographs of one arm liposuction case, a case result with no sign or step",
 "neligan5_4:V4-3.5:3.5.2": "before and after photographs of leg liposuction cases, case results with volumes only",
 "neligan5_4:V4-3.5:3.5.3": "photograph of one primary lymphedema leg before and after liposuction to the tourniquet, a case result",
 "neligan5_4:V4-3.5:3.5.4": "case photographs of one leg treated with liposuction after failed LVA and flap, a case course",
 "neligan5_4:V4-3.5:3.5.9": "before and after photographs of one patient treated with compression and liposuction, a case result",
 "neligan5_4:V4-3.5:3.5.10": "MRI images of one patient before and after treatment, a case result whose point (fat on MRI) is carded from the text",
 "optech3:P4-34:3": "before and after photographs of one LVA case with reduction rates, a case result",
 "optech3:P4-34:4": "before and after photographs of one submental VLNT case, a case result",
 "optech3:P4-34:5": "photographs of one groin VLNT case, a case course",
 "optech3:P4-34:6": "before and after photographs of one submental VLNT case, a case result",
 "optech3:P7-48:T1": "positioning photograph of the limb on a hand table, no testable step",
 "optech3:P7-48:1": "before and after photographs of two liposuction cases with DXA volumes, case results",
 "flaps2:8:8.1": "the Flaps PDF page carries only the caption, no image is embedded (pdfimages finds none), so the figure cannot be extracted",
 "flaps2:8:8.2": "the Flaps PDF page carries only the caption, no image is embedded (pdfimages finds none), so the figure cannot be extracted",
 "flaps2:8:8.3": "the Flaps PDF page carries only the caption, no image is embedded (pdfimages finds none), so the figure cannot be extracted",
 "flaps2:8:8.4": "the Flaps PDF page carries only the caption, no image is embedded (pdfimages finds none), so the figure cannot be extracted",
 "flaps2:8:8.5": "the Flaps PDF page carries only the caption, no image is embedded (pdfimages finds none), so the figure cannot be extracted",
 "flaps2:8:8.6": "the Flaps PDF page carries only the caption, no image is embedded (pdfimages finds none), so the figure cannot be extracted",
 "flaps2:8:8.7": "the Flaps PDF page carries only the caption, no image is embedded (pdfimages finds none), so the figure cannot be extracted",
 "flaps2:8:8.8": "the Flaps PDF page carries only the caption, no image is embedded (pdfimages finds none), so the figure cannot be extracted",
 "flaps2:8:8.9": "the Flaps PDF page carries only the caption, no image is embedded (pdfimages finds none), so the figure cannot be extracted",
 "flaps2:8:8.10": "the Flaps PDF page carries only the caption, no image is embedded (pdfimages finds none), so the figure cannot be extracted",
 "flaps2:8:8.11": "the Flaps PDF page carries only the caption, no image is embedded (pdfimages finds none), so the figure cannot be extracted",
 "flaps2:8:8.12": "the Flaps PDF page carries only the caption, no image is embedded (pdfimages finds none), so the figure cannot be extracted",
 "flaps2:8:8.13": "the Flaps PDF page carries only the caption, no image is embedded (pdfimages finds none), so the figure cannot be extracted",
 "flaps2:8:8.14": "the Flaps PDF page carries only the caption, no image is embedded (pdfimages finds none), so the figure cannot be extracted",
 "flaps2:8:8.15": "the Flaps PDF page carries only the caption, no image is embedded (pdfimages finds none), so the figure cannot be extracted",
 "flaps2:8:8.17": "the Flaps PDF page carries only the caption, no image is embedded (pdfimages finds none), so the figure cannot be extracted",
 "flaps2:8:8.18": "the Flaps PDF page carries only the caption, no image is embedded (pdfimages finds none), so the figure cannot be extracted",
 "flaps2:8:8.19": "the Flaps PDF page carries only the caption, no image is embedded (pdfimages finds none), so the figure cannot be extracted",
 "flaps2:8:8.20": "the Flaps PDF page carries only the caption, no image is embedded (pdfimages finds none), so the figure cannot be extracted",
 "flaps2:8:8.22": "the Flaps PDF page carries only the caption, no image is embedded (pdfimages finds none), so the figure cannot be extracted",
 "flaps2:8:8.23": "the Flaps PDF page carries only the caption, no image is embedded (pdfimages finds none), so the figure cannot be extracted",
}
TBLSCOPE = [s for s in FIGSCOPE if not s.startswith("netter")]
TBLSKIP = {}
NOTES = [
 "Run 2026-10-12/13 under Card Instructions v15: new chapter run for Grabb ch112 (lymphedema) with Grabb ch70 (breast cancer-related lymphedema) included by the user's choice; ch70 facts carry the ch070 tag beside the ch112 primary tag.",
 "The pressure-injury update run that had used the 112 slot was archived (chapters/plans/_archive_ch112_pressure_injury/), not moved or rebuilt, per the user's instruction to ignore it.",
 "Neligan V1 Table 28.1 lists FOXC2 under lymphedema-distichiasis and GJC2 under Meige disease, whereas Grabb and Janis link Meige disease to FOXC2. Carded per Grabb and Janis with the Neligan table on the card.",
 "Neligan gives lymphedema after radiation alone as under 7%, Grabb gives 11%. Grabb figure carded.",
 "Post-LVA compression conflicts: Grabb ch112 immediate distal-to-proximal compression, Grabb ch70 none for 1 month, Neligan both practices, Operative Techniques P4-34 no garment. Card tagged Needs.Review.",
 "Compression in infection: in-service says infection is not a contraindication to a garment, Grabb ch70 avoids reductive bandaging in cellulitis, Michigan defers pneumatic massage while infected. Recorded as CONFLICT lines.",
 "MLD efficacy: Brorson (Neligan V4 ch3.5) reports no effect on excess volume, Grabb ch112 supports early postoperative MLD. Recorded as a CONFLICT line.",
 "Garment replacement: Grabb ch112 every 3 to 6 months, Grabb ch70 every 4 to 6 months after liposuction, Brorson garment life span 3 to 6 months.",
 "IPC: Grabb ch112 reserves it for severe disease, Neligan V5 calls pumps most effective early, and the in-service keys IPC as initial treatment of new leg lymphedema. Recorded as a CONFLICT line.",
 "ICG web-space injection: Operative Techniques P7-45 uses the first web space of the foot (first and fourth of the hand), Neligan V4 ch3.2 the second and fourth interdigital spaces, Flaps ch8 the first and second web spaces of the foot for reverse mapping.",
 "In-service rationale spells the drug class benzopyrenes; the class is benzopyrones (coumarin is 1,2-benzopyrone). Stem uses benzopyrones with an Extra note.",
 "Lymphatic malformation items in the in-service lymphedema deck and the Hoppe review belong to the vascular anomalies chapter and were not carded here.",
 "Flaps and Reconstructive Surgery ch8 PDF has no embedded images, so its figures are omitted; a few of its text facts (reverse lymphatic mapping thresholds, injection sites) are carded with a [Flaps Ch. 8] token and no Flaps cross-tag, as for earlier chapters.",
]
