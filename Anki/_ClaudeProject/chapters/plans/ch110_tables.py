# Tables for the ch 110 figure rerun (2026-10-24), typed from the page images and checked cell by cell. En dashes written as hyphens.
_TB = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
def _tbl(cap, head, rows, foot="", sub=None):
    h = ""
    if sub: h += f'<tr><th colspan="{len(head)}">{sub}</th></tr>'
    if head: h += "<tr>" + "".join(f"<th>{c}</th>" for c in head) + "</tr>"
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<b>{cap}</b><br>" + _TB + h + b + "</table>" + (f"<br>{foot}" if foot else "")
B = "&bull; "
def _bl(*items): return "<br>".join(B + i for i in items)

# ---------------- Grabb 110
T1102 = _tbl("Table 110.2. How timing of free flap coverage affects outcome in the treatment of open fractures.",
  ["Timing", "Failure Rate", "Infection Rate", "Bone Healing Time", "Hospital Time"], [
  ["&lt;72 h", "1%", "2%", "68 mo", "27 d"],
  ["72 h to 3 wk", "12%", "18%", "123 mo", "130 d"],
  ["&gt;3 wk", "10%", "6%", "29 mo", "256 d"]],
  foot="[VERIFY: bone healing time column typed as printed]")
T1103 = _tbl("Table 110.3. Specific demands and tissue needs for each subunit.",
  ["Subunit", "Demands: Tissue Needs", "Optimal Flaps<sup>a</sup>"], [
  ["1", "Low functional, moderate aesthetic: small, thin, and pliable", "Radial forearm &gt; lateral arm"],
  ["2", "High functional, low aesthetic: durable and minimal bulk", "Radial forearm &gt; lateral arm &gt; gracilis with STSG &gt; ALT<sup>b</sup>"],
  ["3/4", "Low functional, high aesthetic: smooth, thin, and pliable", "Radial forearm &gt; ALT &gt; scapular &gt; latissimus dorsi"],
  ["5", "High functional, low aesthetic: durable and moderate bulk", "ALT &gt; gracilis with STSG &gt; latissimus dorsi &gt; scapula &gt; lateral arm &gt; radial forearm<sup>b</sup>"],
  ["6/7", "Moderate functional, moderate aesthetic: may vary from smooth, thin, and pliable to large and bulky", "Gracilis with STSG, latissimus dorsi, ALT, rectus abdominis, lateral arm, radial forearm, scapular"]],
  foot="<i>ATL</i>, anterolateral thigh flap; <i>STSG</i>, split-thickness skin graft.<br><sup>a</sup> Flap choices for each option are listed more to less optimal.<br><sup>b</sup> Nerve coaptation may be considered.")

# ---------------- Janis 67
TJ671 = _tbl("Table 67.1. Gustilo classification of open fracture.", ["Type", "Criteria"], [
  ["I", "Open fracture with clean laceration &lt;1 cm long"],
  ["II", "Open fracture with clean laceration &gt;1 cm long without extensive soft tissue injury, flaps, or avulsions"],
  ["III", "Open fractures with extensive damage to soft tissue, including muscle, skin, and neurovascular structures"],
  ["A", "Adequate coverage available despite extensive damage"],
  ["B", "Extensive injury with periosteal stripping, bone exposure, and/or massive contamination"],
  ["C", "Open fracture with arterial injury requiring repair"]])
TJ672 = _tbl("Table 67.2. Byrd classification of lower extremity trauma.", ["Type", "Criteria"], [
  ["I", "Low-energy forces causing a spiral or oblique fracture pattern with skin lacerations &lt;2 cm and a relatively clean wound"],
  ["II", "Moderate-energy forces causing a comminuted or displaced fracture pattern with skin lacerations &gt;2 cm and moderate adjacent skin and muscle contusion but <i>without</i> devitalized muscle"],
  ["III", "High-energy forces causing a significantly displaced fracture pattern with severe comminution, segmental fracture, or bone defect with extensive associated skin loss and devitalized muscle"],
  ["IV", "Fracture pattern as in type III but with extreme-energy forces as in high-velocity gunshot or shotgun wounds, a history of crush or degloving, or associated vascular injury requiring repair"]])
TJ673 = _tbl("Table 67.3. Biologic phases of open-fracture wounds.", ["Category", "Clinical Features", "Time Since Injury"], [
  ["Acute", "Contaminated but not infected<br>Hemorrhagic and edematous<br>Presence of ischemic and devitalized soft tissue and bone<br>Serosanguinous drainage", "1-5 days"],
  ["Subacute", "Colonized and infected wound<br>Seropurulent drainage<br>Erythema, increased swelling, cellulitis<br>Exudative wound surfaces late", "1-6 weeks"],
  ["Chronic", "Infection limited to scar and sequestra in fracture<br>Granulating, contracting wound<br>Soft tissues stuck to healthy bone outside of fracture", "&gt;6 weeks"]])

# ---------------- Janis 68
TJ681 = _tbl("Table 68.1. Characteristics of ulcers.", ["", "Venous", "Arterial", "Diabetic"], [
  ["Ulcer location", "Medial malleolus<br>Trauma or infection may localize ulcers laterally or more proximally", "Distal, over bony prominences<br>Trauma may localize ulcers proximally", "Pressure points on feet (e.g., junction of great toe and plantar surface, metatarsal head, heel)"],
  ["Ulcer appearance", "Shallow, irregular borders<br>Base may be initially fibrinous but later develops granulation tissue", "Round or punched-out, well-demarcated border<br>Fibrinous yellow base or true necrotic eschar<br>Bone and tendon exposure may be seen", "Callus surrounding the wound and undermined edges are characteristic<br>Blister, hemorrhage, necrosis, and exposure of underlying structures are commonly seen"],
  ["Physical examination", "Varicose veins<br>Leg edema<br>Atrophie blanche<br>Dermatitis<br>Lipodermatosclerosis<br>Pigmentary changes<br>Purpura", "Loss of hair<br>Shiny, atrophic skin<br>Dystrophic toenails<br>Cold feet<br>Femoral bruit<br>Absent or decreased pulses<br>Prolonged capillary refilling time", "No sensation to monofilament<br>Bone resorption<br>Claw toes<br>Flatfoot<br>Charcot joints"],
  ["Frequent symptoms", "Pain, odor, and copious drainage from the wound<br>Pruritus", "Claudication<br>Resting ischemic pain", "Food numbness<br>Burning<br>Paresthesia"],
  ["Ankle-to-brachial blood pressure ratio (ABI measured by Doppler ultrasonography)", "&gt;0.9", "ABI &lt;0.7 suggests arterial disease<br>Calcification of vessels gives falsely high Doppler readings", "Normal, unless associated with arterial component"],
  ["Risk factors", "Deep venous thrombosis<br>Significant leg injury Obesity", "Diabetes<br>Hypertension<br>Cigarette smoking Hypercholesterolemia", "Diabetes<br>Leprosy<br>Frostbite"],
  ["Complications", "Allergic contact dermatitis<br>Cellulitis", "Gangrene", "Underlying osteomyelitis"],
  ["Treatment pearl", "Compression therapy<br>Leg elevation", "Pentoxifylline<br>Vascular surgery Assessment if ABI &lt;0.5", "Vigorous surgical debridement<br>Pressure avoidance"]],
  foot="<i>ABI</i>, Ankle-brachial index.")
TJ682 = ("<b>Table 68.2. University of Texas wound classification system.</b><br>" + _TB
  + '<tr><th colspan="2"></th><th colspan="4">Wound Depth</th></tr><tr><th colspan="2"></th><th>0</th><th>1</th><th>2</th><th>3</th></tr>'
  + '<tr><td rowspan="4">Comorbidities, infection, PAD</td><td>A</td><td>Preulcerative lesion or healed ulcer site</td><td>Superficial wound No tendon, capsule, or bone involvement</td><td>Wound extends to tendon or capsule</td><td>Wound extends to bone or into joint</td></tr>'
  + "<tr><td>B</td>" + "<td>+ Infection<br>- PAD</td>" * 4 + "</tr>"
  + "<tr><td>C</td>" + "<td>- Infection<br>+ PAD</td>" * 4 + "</tr>"
  + "<tr><td>D</td>" + "<td>+ Infection<br>+ PAD</td>" * 4 + "</tr>"
  + "</table><br><i>PAD</i>, Peripheral arterial disease.")
TJ683 = _tbl("Table 68.3. Classification and treatment of infected diabetic foot wounds.", ["Clinical Manifestations of Infection", "PEDIS", "IDSA", "Treatment"], [
  ["No clinical features of infection", "1", "Uninfected", "Not necessary"],
  ["Local infection of skin and subcutaneous tissue (if erythema, &gt;0.5 cm and &lt;2 cm)", "2", "Mild", "1-2 weeks oral antibiotics (narrow spectrum)<br>Outpatient treatment"],
  ["Local infection involving tissues deeper to subcutaneous plane (abscess, bone, joints, fascia)", "3", "Moderate", "2-3 weeks IV/oral broad-spectrum antibiotics<br>Admit if associated complicating features like PAD, lack of home support"],
  ["Local infection with systemic inflammatory response syndrome (SIRS)", "4", "Severe", "2-3 weeks IV broad-spectrum antibiotics for soft tissue<br>4-6 weeks for bone<br>Needs hospitalization"]],
  foot="Empiric MRSA treatment is recommended if infection is severe, there is a prior history of MRSA infection or colonization within last year, or local microbiology of the hospital suggests high MRSA prevalence. Empiric treatment for <i>Pseudomonas</i> is unnecessary except for patients with risk factors.<br><i>IDSA</i>, Infectious Disease Society of America; <i>IWGDF</i>, International Working Group on the Diabetic Foot; <i>PEDIS</i>, Perfusion, extent/size, depth/tissue loss, infection, sensation.")

# ---------------- Michigan 51
def _rows(rows):
    # rows: list of lists of (text, rowspan) or plain text; None = cell covered by a rowspan above
    out = ""
    for r in rows:
        out += "<tr>"
        for c in r:
            if c is None: continue
            if isinstance(c, tuple): out += f'<td rowspan="{c[1]}">{c[0]}</td>'
            else: out += f"<td>{c}</td>"
        out += "</tr>"
    return out
def _mt(cap, head, rows, foot=""):
    return f"<b>{cap}</b><br>" + _TB + "<tr>" + "".join(f"<th>{h}</th>" for h in head) + "</tr>" + _rows(rows) + "</table>" + (f"<br>{foot}" if foot else "")
TM511 = _mt("Table 51-1. Thigh musculature and innervation.", ["Muscle", "Function", "Innervation"], [
  ["Tensor fasciae latae", "Extends knee, stabilizes leg with standing", "Superior gluteal nerve"],
  ["Sartorius<br>Quadriceps: Rectus femoris, Vastus lateralis, Vastus medialis, Vastus intermedius<br>Pectineus (lateral)<br>Pectineus (medial)", "Extensor group", "Femoral nerve"],
  ["Adductor longus<br>Adductor brevis<br>Adductor magnus<br>Obturator externus<br>Gracilis", "Adductor group", "Obturator nerve"],
  ["Biceps femoris<br>Semimembranosus<br>Semitendinosus", "Flexor group", "Sciatic nerve"]])
TM512 = _mt("Table 51-2. Lower leg anatomy.", ["Compartment", "Muscle", "Function", "Innervation"], [
  [("Anterior", 4), "Tibialis anterior", "Dorsiflex foot, invert foot", ("Deep peroneal nerve", 4)],
  [None, "Extensor digitorum longus", "Extend toes II-V, dorsiflex foot", None],
  [None, "Extensor hallucis longus", "Extend great toe, dorsiflex foot", None],
  [None, "Peroneus tertias", "Dorsiflex foot, evert foot", None],
  [("Lateral", 2), "Peroneus longus", "Plantar flex foot, evert foot", ("Superficial peroneal nerve", 2)],
  [None, "Peroneus brevis", "Plantar flex foot, evert foot", None],
  [("Superficial Posterior", 4), "Gastrocnemius", "Plantar flex foot, flex knee", ("Tibial nerve", 4)],
  [None, "Soleus", "Plantar flex foot", None],
  [None, "Plantaris", "Plantar flex foot", None],
  [None, "Popliteus", "Flex knee, rotate tibia", None],
  [("Deep Posterior", 3), "Flexor hallucis longus", "Flex great toe, flex foot", ("Tibial nerve", 3)],
  [None, "Flexor digitorum longus", "Flex toes II-V, flex foot", None],
  [None, "Tibialis posterior", "Plantar flex foot, invert foot", None]])
TM513 = _mt("Table 51-3. Plantar foot anatomy.", ["Layer", "Muscles", "Innervation"], [
  [("1 (Superficial)", 3), "Flexor digitorum brevis", "Medial plantar N."],
  [None, "Abductor hallucis", ""],
  [None, "Abductor digiti minimi", "Lateral plantar N."],
  [("2", 4), "(FHL tendon)", ""],
  [None, "(FDL tendon)", ""],
  [None, "Lumbricals", "1 = Medial plantar<br>2-5 = Lateral plantar N."],
  [None, "Flexor digitorum accessorius (also known as quadratus plantae)", "Lateral plantar N."],
  [("3", 3), "Flexor hallucis brevis", "Medial plantar N."],
  [None, "Flexor digiti minimi brevis", "Lateral plantar N."],
  [None, "Adductor hallucis", ""],
  [("4 (Deep)", 3), "(Tibialis posterior tendon)", "Lateral plantar N."],
  [None, "(Peroneus longus tendon)", ""],
  [None, "Interossei", ""]])
TM514 = ("<b>Table 51-4. Gustilo classification of open tibial fractures and Byrd's classification of soft tissue injury.</b><br>" + _TB
  + '<tr><th colspan="2">Gustilo classification</th><th colspan="2">Byrd\'s classification</th></tr><tr><th>Type</th><th>Criteria</th><th>Type</th><th>Criteria</th></tr>'
  + "<tr><td>I</td><td>Open fracture with wound &lt;1 cm</td><td>I</td><td>" + _bl("Low energy", "Spiral or oblique fracture", "Skin laceration &lt;2 cm") + "</td></tr>"
  + "<tr><td>II</td><td>Open fracture with wound &gt;1 cm without extensive soft tissue damage</td><td>II</td><td>" + _bl("Moderate energy", "Comminuted or displaced fracture", "Skin laceration &gt;2 cm with contusion to muscle and skin; no devitalized tissue") + "</td></tr>"
  + '<tr><td rowspan="2">III</td><td rowspan="2">Open fracture with extensive soft tissue damage<br>A) with adequate soft tissue coverage<br>B) with soft tissue loss with periosteal stripping and bone exposure<br>C) with arterial injury requiring repair</td><td>III</td><td>' + _bl("High energy", "Severe displacement or comminution, segmental fx, or bone defect", "Skin loss/devitalized muscle") + "</td></tr>"
  + "<tr><td>IV</td><td>" + _bl("Highest energy, high velocity", "Degloving, crush, or severe vascular injury", "Otherwise, see Type III") + "</td></tr></table>")
TM515 = _tbl("Table 51-5. The Godina timing considerations for open fracture coverage and outcomes.",
  ["Timing to close", "Failure rate", "Infection rate", "Bone healing time", "Hospital time"], [
  ["&lt;72 h", "1%", "2%", "68 mo", "27 d"],
  ["72 h-3 wk", "12%", "18%", "123 mo", "130 d"],
  ["&gt;3 wk", "10%", "6%", "29 mo", "256 d"]],
  foot="[VERIFY: bone healing time column typed as printed]")
TM516 = _mt("Table 51-6. Thigh flaps.", ["Flap type", "Flap", "Class", "Pedicle and comments"], [
  [("Fasciocutaneous", 2), "Posterior thigh", "B", "Descending inferior gluteal a. [good for perineal wounds; can be raised as sensate flap with posterior femoral cutaneous n.]"],
  [None, "Anterior lateral thigh", "B&amp;C", "Branches (septocutaneous and musculocutaneous) of descending branch of lateral circumflex femoral a."],
  [("Muscle and musculocutaneous", 7), "Rectus abdominis", "III", "Superior and inferior epigastric aa. [reliable, large skin paddle; good free flap]"],
  [None, "Vastus lateralis", "II", "Lateral femoral circumflex a. [good for infected hip wounds; good for middle and lower thigh; skin paddle rarely used]"],
  [None, "Vastus medialis", "II", "Profunda femoris branch [good for middle &amp; lower thigh; skin paddle rarely used]"],
  [None, "Rectus femoris", "I", "Medial femoral circumflex and distal segmentals [must reconstruct quadriceps/patellar tendon after harvest]"],
  [None, "Gracilis", "II", "Medial femoral circumflex a. and SFA segmentals [reliable skin paddle; good for perineal wounds; good free flap]"],
  [None, "Sartorius", "IV", "8 to 10 segmental pedicles from superficial femoral vessels [flap of choice for small anterior defects, exposed groin vessels]"],
  [None, "Tensor fasciae latae", "I", "Terminal branch of lateral femoral circumflex a. [flap of choice for posterior defects; reliable skin paddle to 10 cm above knee; can be raised as a sensate flap with lateral femoral cutaneous n.]"]])
TM517 = _mt("Table 51-7. Lower leg flaps.", ["Flap Type", "Flap", "Class", "Pedicle [Comments]"], [
  [("Fasciocutaneous", 3), "Medial calf flap", "A", "Perforators from saphenous a., medial geniculate a., and posterior tibial a. [unsightly donor site; requires skin graft]"],
  [None, "Retrograde peroneal flap", "C", "Retrograde peroneal a. [depends on distal communication between peroneal and anterior and/or posterior tibial aa.]"],
  [None, "Reverse superficial sural artery flap", "B", "Superficial sural a. [can cover nearly any ankle or proximal foot defect]"],
  [("Muscle and musculocutaneous", 8), "Gastrocnemius: medial (larger) and lateral heads", "I", "Paired (medial/lateral) sural branches of the popliteal a.: [pedicle enters just below knee joint; skin paddle can extend to 5 cm above medial malleolus; ugly donor defect when skin taken]"],
  [None, "Soleus: medial and lateral heads", "II", "Medial portion: posterior tibial &amp; popliteal aa.; lateral portion: peroneal a. [delicate muscle; harder to elevate than gastrocnemius; distal end unreliable]"],
  [None, "Tibialis anterior", "IV", "Anterior tibial a. [not expendable; raise as bipedicled flap or &ldquo;book flap&rdquo; for middle or distal one-third]"],
  [None, "Extensor digitorum longus", "IV", "Anterior tibial a. [not expendable; must preserve function]"],
  [None, "Flexor digitorum longus", "IV", "Posterior tibial a. [used with soleus for small tibial defects]"],
  [None, "Peroneus longus", "II", "Peroneal a. [can be used for small middle one-third defects]"],
  [None, "Extensor hallucis longus", "IV", "Anterior and posterior tibial aa. [for small defects in distal one-third]"],
  [None, "Peroneus brevis", "II", "Peroneal a. [for small defects in distal one-third]"],
  ["Any", "Cross-leg flap", "N/A", "Varies [rarely used; can be fasciocutaneous, musculocutaneous, or muscle alone]"]])
TM518 = _mt("Table 51-8. Foot flaps.", ["Flap Type", "Flap", "Pedicle [Comments]"], [
  [("Skin/subcutaneous", 6), "Reversed dermis flap", "Dermal/subdermal plexus [turn-over flap of dermis to cover adjacent wound; may be useful for Achilles coverage]"],
  [None, "Fillet of toe flap", "Digital a. [sensate flap via deep peroneal n. or digital nerves]"],
  [None, "Lateral calcaneal artery skin flap", "Lateral calcaneal a. (branch of peroneal a.) [can cover Achilles tendon and posterior heel]"],
  [None, "Suprafascial rotational flap", "Proximal subcutaneous vascular plexus via dorsalis pedis and medial calcaneal aa. [sensate flap via medial calcaneal n.]"],
  [None, "Cross-foot flap (also cross-thigh and cross-groin flaps)", "Multiple musculocutaneous perforators [seldom used; can transfer plantar skin to opposite foot in theory]"],
  [None, "Medial plantar flap", "Cutaneous branch of medial plantar a. [versatile; can elevate abductor hallucis brevis m. with flap]"],
  ["Fasciocutaneous", "Flexor digiti minimi brevis", "Lateral plantar a. [can reach proximal 5th metacarpal]"],
  [("Muscle", 5), "Abductor digiti minimi", "Lateral plantar a. enters near origin [can reach lateral heel and beneath lateral malleolus]"],
  [None, "Flexor digitorum longus", "Perforators from posterior tibial a. [may reach distal one-third anteromedial ankle wounds]"],
  [None, "Flexor hallucis brevis", "Medial plantar a. and 1st plantar metatarsal a. [can reach around to dorsum of foot; often used in combination flaps]"],
  [None, "Extensor digitorum brevis", "Dorsalis pedis a. via lateral tarsal a. [thin; ok for local defects of dorsum]"],
  [None, "Abductor hallucis brevis flap (w/skin = medial plantar flap)", "Medial plantar a. enters on lateral side [can reach to posterior heel; sensate flap if medial plantar n. preserved]"],
  ["Muscle or musculocutaneous", "Flexor digitorum brevis (w/skin = plantar artery-skin-fascia flap)", "Dominant = lateral plantar a.: enters undersurface of the proximal 1/3 muscle; minor = reverse flow via plantar arch [can reach to heel and Achilles if dominant pedicle divided (risky); harvest results in loss of arch support]"]])

# Grabb Table 110.1: the hand-written notes carry it as a pasted screenshot; typed here for the leg-compartment notes that lack it
T1101 = _mt("Table 110.1. Compartments of the leg.", ["Compartment", "Muscle", "Function", "Nerve", "Artery"], [
  [("Anterior", 4), "Anterior tibialis", "Extend, invert foot", ("Deep peroneal", 4), ("Anterior tibial", 4)],
  [None, "Extensor hallucis longus", "Extend great toe, dorsiflex foot", None, None],
  [None, "Extensor digitorum longus", "Extend toes II-V, extend foot", None, None],
  [None, "Peroneus tertius", "Extend, evert foot", None, None],
  ["Lateral", "Peroneus longus<br>Peroneus brevis", "Flex, evert foot", "Superficial peroneal", "Anterior tibial, peroneal"],
  [("Superficial posterior", 4), "Gastrocnemius", "Flex foot, flex knee", ("Tibial", 4), "Posterior tibial, peroneal, sural"],
  [None, "Soleus", "Plantar flex foot", None, "Sural"],
  [None, "Popliteus", "Flex knee, rotate tibia", None, "Popliteal, genicular branches"],
  [None, "Plantaris", "Flex foot", None, "Peroneal"],
  [("Deep posterior", 3), "Flexor hallucis longus", "Flex foot, great toe", ("Tibial", 3), "Peroneal"],
  [None, "Flexor digitorum profundus", "Flex foot, toes II-V", None, "Posterior tibial"],
  [None, "Tibialis posterior", "Flex, invert foot", None, "Peroneal"]])

# ---------------- Neligan V4 (col 12: caption names the book)
TN11 = _tbl("Neligan V4 Table 1.1. Mathes-Nahai classification system for muscle vascular supply.", ["Muscle vascular supply type", "Description"], [
  ["I", "Single vascular pedicle"], ["II", "Dominant vascular pedicle and one or more minor pedicles"], ["III", "Two dominant pedicles"],
  ["IV", "Segmental vascular pedicles"], ["V", "Single dominant vascular pedicle and secondary segmental pedicles"]])
_H12 = ["", "", "Muscle", "Origin", "Insertion", "Function", "Blood supply", "Flap blood supply type", "Innervation"]
_T2 = "One dominant and minor pedicles (type II)"
TN12 = _mt("Neligan V4 Table 1.2. Thigh musculature.", _H12, [
  [("<b>Hip-related</b>", 2), "1", "<b>Iliacus</b>", "Pelvis - iliac fossa", "Lesser trochanter of femur - inferior edge", "Hip flexion and internal rotation", "-", "-", "Femoral nerve - intra-abdominal"],
  [None, "2", "<b>Psoas major</b>", "Thoracic and lumbar spine (T12-L5)", "Lesser trochanter of femur - middle region", "Hip flexion and internal rotation", "-", "-", "Lumbar spinal nerves"],
  [("<b>Anterior compartment</b>", 6), "3", "<b>Sartorius</b>", "Anterior superior iliac spine (ASIS)", "Medial, proximal tibia (pes anserinus)", "Flexes, abducts, and external rotates thigh at hip; flexes, internally rotates leg at knee", "Multiple branches for the superficial femoral artery", "Segmental (type IV)", "Femoral nerve (anterior division)"],
  [None, "4", "<b>Rectus femoris</b>", "ASIS and ilium", "Quadriceps tendon-patella tendon-tibial tuberosity", "Hip flexion and knee extension", "Descending branch of LCFA (dominant); ascending branch of LCFA (minor), muscular branch of superficial femoral artery (minor)", _T2, "Femoral nerve (posterior division)"],
  [None, "5", "<b>Vastus lateralis</b>", "Shaft of femur - upper intertrochanteric line, base of greater trochanter, lateral linea aspera, lateral supracondylar ridge, and lateral intermuscular septum", "Quadriceps tendon-patella tendon-tibial tuberosity (lateral aspect)", "Knee extension", "Descending branch of LCFA (dominant); transverse branch of LCFA (minor), posterior branches of profunda femoris (minor), branch of superior genicular artery (minor)", _T2, "Femoral nerve (posterior division)"],
  [None, "6", "<b>Vastus medialis</b>", "Shaft of femur - lower intertrochanteric line, spiral line, medial linea aspera, and medial intermuscular septum", "Quadriceps tendon-patella tendon-tibial tuberosity", "Knee extension, patellar stabilization", "Branch of superficial femoral artery (dominant); distal branches of the superficial femoral artery (minor), branches of descending genicular artery (minor)", _T2, "Femoral nerve (posterior division)"],
  [None, "7", "<b>Vastus intermedialis</b>", "Shaft of femur - inferior one-third", "Quadriceps tendon-patella tendon-tibial tuberosity", "Knee extension", "Lateral direct branch from the profunda femoris (dominant); medial direct branch from the profunda femoris (minor)", _T2, "Femoral nerve (posterior division)"],
  [None, "8", "<b>Articularis genu</b>", "Femur - anterior, distal surface of shaft", "Apex of suprapatellar bursa", "Retracts bursa as knee extends", "Direct branch of profunda femoris", "-", "Femoral nerve (posterior division)"],
  [("<b>Posterior compartment</b>", 3), "9", "<b>Biceps femoris</b>", "Long head: ischial tuberosity - posterior surface<br>Short head: linea aspera - middle third and lateral supracondylar ridge of femur", "Lateral condyle of tibia &amp; head of fibula", "Long head: extends knee<br>Both heads: flexes and laterally rotates knee", "Long head: first perforating branch of profunda femoris (dominant); inferior gluteal artery branch (minor), second perforating branch of profunda (minor); short head: second or third perforating branch of profunda (dominant); superior lateral genicular artery (minor)", _T2, "Long head: tibial nerve<br>Short head: common peroneal nerve"],
  [None, "10", "<b>Semitendinosus</b>", "Ischial tuberosity - medial surface", "Medial, proximal tibia (pes anserinus) - below gracilis insertion", "Extends hip, flexes, and medially rotates the knee", "First perforating branch of profunda femoris (dominant); inferior gluteal artery branch (minor), second or third perforating branch of profunda (minor), superficial femoral artery branch (minor)", _T2, "Tibial nerve"],
  [None, "11", "<b>Semimembranosus</b>", "Ischial tuberosity - lateral surface", "Medial condyle", "Extends hip, flexes, and medially rotates the knee", "First perforating branch of profunda femoris (dominant); muscular branch of inferior gluteal artery (minor), descending branch of MCFA, inferior medial genicular artery", _T2, "Tibial nerve"],
  [("<b>Adductor compartment</b>", 5), "12", "<b>Adductor magnus</b>", "Pubic bone - ischiopubic ramus", "Femoral shaft, inferior - lower gluteal line and linea aspera", "Hip adduction, internal hip rotation", "Branches from the obturator, profunda femoris, and superficial femoral arteries", "-", "Obturator nerve (posterior division)"],
  [None, "13", "<b>Adductor longus</b>", "Pubic bone - pubic tubercle", "Femur - inferior aspect of linea aspera", "Hip adduction, internal hip rotation", "Branch from profunda femoris (artery to the adductors); branches from MCFA, distal branch from the superficial femoral artery", "-", "Obturator nerve (anterior division)"],
  [None, "14", "<b>Adductor brevis</b>", "Pubic bone - superior and inferior ramus", "Femur - superior aspect of linea aspera", "Hip adduction", "Variable - branch of profunda femoris versus branch from MCFA; obturator artery", "-", "Obturator nerve (anterior division)"],
  [None, "15", "<b>Gracilis</b>", "Pubic bone - ischiopubic ramus", "Medial, proximal tibia (pes anserinus), below the sartorius", "Hip adduction, knee flexion, and internal rotation", "Ascending branch of MCFA (dominant); 1-2 branches from the superficial femoral artery", _T2, "Obturator nerve (anterior division)"],
  [None, "16", "<b>Pectineus</b>", "Pubic bone", "Proximal femur - below the lesser trochanter", "Hip adduction, knee flexion, and internal rotation", "Branches from the MCFA, common femoral, and obturator arteries", "-", "Femoral nerve (anterior division)"],
  ["<b>Extra-compartmental</b>", "17", "<b>Tensor fascia latae</b>", "Iliac crest", "Iliotibial tract-lateral tibia condyle (anterior surface)", "Maintains knee extension (assists gluteus maximus) and hip abduction", "Ascending branch of the LCFA", "One dominant artery (type I)", "Superior gluteal nerve"]],
  foot="LCFA, lateral circumflex femoral artery; MCFA, medial circumflex femoral artery.")
_H13 = ["", "", "Muscle", "Origin", "Insertion", "Function", "Muscle", "Blood supply", "Flap blood supply type", "Innervation"]
_DP = "Dominant pedicle and minor pedicle(s) (II)"
TN13 = _mt("Neligan V4 Table 1.3. Leg musculature.", _H13, [
  [("<b>Anterior compartment</b>", 4), "1", "Tibialis anterior", "Shaft of tibia and interosseous membrane", "Medial cuneiform and base of first metatarsal", "Foot dorsiflexion and inversion", "Tibialis anterior", "Anterior tibial", "Segmental (IV)", "Deep peroneal nerve"],
  [None, "2", "Extensor digitorum longus", "Shaft of fibula and interosseous membrane", "Extensor expansion of lateral four toes", "Foot and II-V toe dorsiflexion and foot eversion", "Extensor digitorum longus", "Anterior tibial", "Segmental (IV)", "Deep peroneal nerve"],
  [None, "3", "Extensor hallucis longus", "Shaft of fibula and interosseous membrane", "Base of distal phalanx of big toe", "First-toe dorsiflexion", "Extensor hallucis longus", "Anterior tibial", "Segmental (IV)", "Deep peroneal nerve"],
  [None, "4", "Peroneus tertius", "Shaft of fibula and interosseous membrane", "Base of fifth metatarsal bone", "Dorsiflexes (extends) foot; everts foot at subtalar and transverse tarsal joints", "Peroneus tertius", "Anterior tibial", "Segmental (IV)", "Deep peroneal nerve"],
  [("<b>Lateral compartment</b>", 2), "5", "Peroneus longus", "Shaft of fibula", "Base of first metatarsal and medial cuneiform", "Plantarflexes foot; everts foot at subtalar and transverse tarsal joints; supports lateral longitudinal and transverse arches of foot", "Peroneus longus", "Peroneal", _DP, "Superficial peroneal nerve"],
  [None, "6", "Peroneus brevis", "Shaft of fibula", "Base of fifth metatarsal bone", "Plantarflexes foot; everts foot at subtalar and transverse tarsal joints; supports lateral longitudinal arch", "Peroneus brevis", "Peroneal", _DP, "Superficial peroneal nerve"],
  [("<b>Superficial posterior compartment</b>", 4), "7", "Medial gastrocnemius", "Medial femoral condyle", "Calcaneum via Achilles tendon", "Plantarflexes foot; flexes leg", "Medial gastrocnemius", "Posterior tibial", "One vascular pedicle (I)", "Tibial nerve"],
  [None, "8", "Lateral gastrocnemius", "Lateral femoral condyle", "Calcaneum via Achilles tendon", "Plantarflexes foot; flexes leg", "Lateral gastrocnemius", "Posterior tibial", "One vascular pedicle (I)", "Tibial nerve"],
  [None, "9", "Plantaris", "Lateral supracondylar ridge of femur", "Calcaneum", "Plantarflexes foot; flexes leg", "Plantaris", "Posterior tibial", "Segmental (IV)", "Tibial nerve"],
  [None, "10", "Soleus", "Shafts of tibia and fibula", "Calcaneum via Achilles tendon", "Foot plantarflexion", "Soleus", "Posterior tibial", "Dominant pedicles and minor pedicle (II)", "Tibial nerve"],
  [("<b>Deep posterior compartment</b>", 4), "11", "Popliteus", "Lateral condyle of femur", "Shaft of medial tibia", "Flexes leg; unlocks full extension of knee by laterally rotating femur on tibia", "Popliteus", "Medial and lateral genicular arteries", "Segmental (IV)", "Tibial nerve"],
  [None, "12", "Flexor digitorum longus", "Shaft of tibia", "Distal phalanges of lateral four toes", "Flexes distal phalanges of lateral four toes; plantarflexes foot; supports medial and lateral longitudinal arches of foot", "Flexor digitorum longus", "Posterior tibial branches", "Segmental (IV)", "Tibial nerve"],
  [None, "13", "Flexor hallucis longus", "Shaft of fibula", "Base of distal phalanx of big toe", "Flexes distal phalanx of big toe; plantarflexes foot; supports medial longitudinal arch", "Flexor hallucis longus", "Peroneal branches", "Segmental (IV)", "Tibial nerve"],
  [None, "14", "Tibialis posterior", "Shafts of tibia and fibula and interosseous membrane", "Tuberosity of navicular bone and the medial cuneiform", "Plantarflexes foot; inverts foot at subtalar and transverse tarsal joints; supports medial longitudinal arch of foot", "Tibialis posterior", "Posterior tibial and peroneal", "Segmental (IV)", "Tibial nerve"]])
TN14 = _tbl("Neligan V4 Table 1.4. Retinacular contents at the ankle.", [], [
  ["<b>Extensor retinaculum</b>"], ["Anterior tibial vessels<br>Deep peroneal nerve<br>Tibialis anterior<br>Extensor hallucis longus<br>Extensor digitorum longus<br>Peroneus tertius"],
  ["<b>Flexor retinaculum</b>"], ["Tibialis posterior<br>Flexor digitorum longus<br>Posterior tibial vessels<br>Tibial nerve<br>Flexor hallucis longus"],
  ["<b>Peroneal retinaculum</b>"], ["Peroneus longus tendon<br>Peroneus brevis tendon"]])
TN15 = _tbl("Neligan V4 Table 1.5. Fascial compartments of the foot.", [], [
  ['<b>Plantar</b>', ""],
  ["Medial compartment", "Contains abductor hallucis and flexor hallucis brevis"],
  ["Central compartment", "Contains flexor digitorum brevis, lumbricals, flexor accessorius, and adductor hallucis"],
  ["Lateral compartment", "Contains abductor digiti minimi and flexor digit minimi brevis"],
  ["Interosseous compartment", "Contains the seven interossei"],
  ["Dorsal compartment", "Although several fascial layers in dorsum, effectively there is one dorsal compartment"]])
TN16 = _tbl("Neligan V4 Table 1.6. Muscles of the foot.", [], [
  ["<b>Plantar musculature</b>", "", ""],
  ["First layer", "Abductor hallucis<br>Flexor digitorum brevis<br>Abductor digiti minimi", "All three extend from calcaneus to toes and create a functional group that assists in maintaining foot concavity"],
  ["Second layer", "Flexor digitorum accessorius<br>Lumbrical muscles", "Injury to the motor supply branch for the tibial nerve to the lumbricals can cause clawing of the toes"],
  ["Third layer", "Flexor hallucis brevis<br>Adductor hallucis<br>Flexor digiti minimi brevis", "Highly interrelated musculature that contributes in the maintenance of the longitudinal plantar arch"],
  ["Fourth layer (interosseous compartment)", "Dorsal interossei<br>Plantar interossei", "The adduction-abduction activity of the interossei is based through the axis of the second toe (dissimilar from the third finger in the hand). Therefore the second toe is the least mobile of the metatarsophalangeal joints. Tendons of the tibialis posterior and the peroneus longus are considered part of the fourth layer"],
  ["Dorsal musculature", "Extensor digitorum brevis", "Additional extensor of toes, if it or the extensor digitorum longus is cut, the toes still extend and do not impede ambulation. Useful muscle flap for small skin defects and as joint interposition to prevent fusion (e.g., calcaneonavicular bar). Major vascular pedicle from dorsalis pedis perforator and minor pedicle from peroneal artery perforator"],
  ["", "Extensor hallucis brevis", "Closely associated with the extensor digitorum brevis and sometimes considered variant slip of the extensor digitorum brevis"]])
TN21 = _tbl("Neligan V4 Table 2.1. Gustilo-Anderson classification of open fractures.", [], [
  ["I", "Clean wound &lt;1 cm in length"],
  ["II", "Clean wound &gt;1 cm in length without extensive soft-tissue damage, flaps, or avulsions"],
  ["IIIA", "Adequate soft-tissue coverage despite extensive soft-tissue damage, flaps, or high energy trauma"],
  ["IIIB", "Inadequate soft-tissue coverage with periosteal stripping, often associated with massive contamination"],
  ["IIIC", "Arterial injury requiring repair"]])
TN22 = _tbl("Neligan V4 Table 2.2. Mangled Extremity Severity Score (MESS) criteria.", ["Variable", "Points"], [
  ["<b>Skeletal/soft-tissue injury</b>", ""],
  ["Low energy (stab, simple fracture, pistol gunshot wound)", "1"], ["Medium energy (open or multiple fractures, dislocation)", "2"],
  ["High energy (close-range shotgun, military gunshot wound, crush)", "3"], ["Very high energy (high energy trauma + gross contamination)", "4"],
  ["<b>Limb ischemia</b>", ""],
  ["Pulse reduced or absent, but perfusion normal", "1"], ["Pulseless, paresthesia, diminished capillary refill", "2"], ["Cool, paralyzed, insensate, numb", "3"],
  ["<b>Shock</b>", ""],
  ["Systolic blood pressure always &gt;90 mmHg", "1"], ["Transient hypotension", "2"], ["Persistent hypotension", "3"],
  ["<b>Age</b>", ""],
  ["&lt;30 years", "1"], ["30-50 years", "2"], ["&gt;50 years", "3"]],
  foot="<b>Note</b>: Score doubled for ischemia &gt;6 h.")
TN911 = _tbl("Neligan V4 Table 9.1.1. Summary of the guidelines of the International Working Group on the Diabetic Foot (IWGDF).", ["Chapter", "Key Points"], [
  ["<b>Prevention</b>", _bl("Guideline on prevention of foot ulceration in diabetic patients", "Maintain a low threshold for annual or more frequent screening of persons at risk for ulceration", "Provide patient education of proper foot monitoring, care, and treatment", "Prescribe appropriate therapeutic footwear", "Consider surgical intervention for recalcitrant ulcers")],
  ["<b>Offloading</b>", _bl("Guideline on offloading interventions to promote healing of diabetic foot ulcers", "Non-removable knee-high offloading devices are first-choice offloading treatment for neuropathic forefoot or midfoot ulcers", "Removable knee-high, removable ankle-high, and footwear with felted foam are second, third, and fourth choices, respectively", "Consider surgical offloading interventions for healing recalcitrant metatarsal head and digital ulcers")],
  ["<b>Peripheral arterial disease</b>", _bl("Guideline on diagnosis, prognosis, and management of peripheral arterial disease in diabetic and foot ulcer patients", "Evaluate diabetic foot ulcers with pedal Doppler arterial waveforms with ankle or toe systolic pressure and brachial index", "Utilize adjunctive tests such as skin perfusion pressure, toe pressure, or transcutaneous oxygen pressure", "Consider vascular imaging and revascularization for diabetic foot ulcers not healing within 4-6 weeks")],
  ["<b>Infection</b>", _bl("Guideline on diagnosis and treatment of foot infection in diabetic patients", "Classification scheme for infection diagnosis and severity", "Review of microbiology of diabetic foot infections, including sample collection and processing", "Review of antimicrobial therapy, surgical treatment, and adjunctive treatments")],
  ["<b>Wound healing</b>", _bl("Guideline on wound healing interventions for diabetic foot ulcers", "Utilize sharp debridement and select dressings based on the need for exudate control, comfort, and cost", "Consider negative pressure wound therapy and hyperbaric oxygen therapy", "Review of other adjunctive treatments, such as growth factors, bioengineered skin products, and specialized dressings")],
  ["<b>Classification</b>", _bl("Guideline on classifications of diabetic foot ulcers", "Communication among health professionals: SINBAD classification", "Prediction of ulcer outcome: None", "Assessment of infection: IDSA/IWGDF classification", "Assessment of perfusion: WIfI system", "Audit of population outcomes: SINBAD classification")]],
  foot="SINBAD: Site, Ischemia, Neuropathy, Bacterial Infection, and Depth; IDSA: Infectious Diseases Society of America; IWGDF: International Working Group on the Diabetic Foot; WIfI: Wound, Ischemia, and foot Infection")
