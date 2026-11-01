# Tables for the ch 19 figure rerun (2026-10-21), typed from the page images and checked cell by cell. En dashes written as hyphens.
_TB = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
def _tbl(cap, head, rows, foot="", sub=None):
    h = ""
    if sub: h += f'<tr><th colspan="{len(head)}">{sub}</th></tr>'
    if head: h += "<tr>" + "".join(f"<th>{c}</th>" for c in head) + "</tr>"
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<b>{cap}</b><br>" + _TB + h + b + "</table>" + (f"<br>{foot}" if foot else "")
def _sec(name, n): return [f'<b>{name}</b>'] + [""] * (n - 1)
B = "&bull; "
def _bl(*items): return "<br>".join(B + i for i in items)

# ---------------- Grabb
T191 = _tbl("Table 19.1. American Burn Association guidelines for burn patient referral.",
  ["", "Immediate Consultation With Consideration for Transfer", "Consultation Recommendation"], [
  ["Thermal Burns", _bl("Full-thickness burns", "Partial thickness &ge;10% TBSA", "Any deep partial- or full-thickness burns involving the face, hands, genitalia, feet, perineum, or over any joints",
                        "Patients with burns and other comorbidities", "Patients with concomitant traumatic injuries", "Poorly controlled pain"),
                    _bl("Partial-thickness burns &lt;10% TBSA", "All potential deep burns of any size")],
  ["Inhalation Injury", _bl("All patients with suspected inhalation injury"), _bl("Patients with signs of potential inhalation such as facial flash burns, singed facial hairs, or smoke exposure")],
  ["Pediatrics (&le;14 y, or &lt; 30 kg)", _bl("All pediatric burns may benefit from burn center referral due to pain, dressing change needs, rehabilitation, patient/caregiver needs, or nonaccidental trauma"), ""],
  ["Chemical Injuries", _bl("All Chemical Injuries"), ""],
  ["Electrical Injuries<br>(Low voltage)", _bl("All high-voltage (&ge;1000 V) electrical injuries", "Lightning injury"),
   _bl("Low-voltage (&lt;1000 V) electrical injuries should receive consultation for follow-up in a burn center to screen for delayed symptom onset and vision problems")]])
T192 = _tbl("Table 19.2. Classification of burns by depth.",
  ["Burn Thickness", "Structures Involved", "Characteristics of the Burn", "Prognosis (Without Surgical Intervention)"], [
  ["Superficial burns (first-degree burns)", "Epidermis", "Dry, red, easily blanching, and painful", "Heals without scarring in 1-2 wk"],
  ["Superficial partial-thickness burns (Second-Degree Burns)", "Epidermis and Superficial part of the dermis", "Moist, red, blanching, blisters, and very painful", "Heals without scarring or with minimal scarring in less than 3 wk"],
  ["Deep dermal burns (second-degree burns)", "Epidermis up to the Deep Dermis", "Dry, pale, less painful, and nonblanching", "Heals with scarring beyond 3 wk"],
  ["Full-thickness burns (third-degree burns)", "Extends up to the subcutaneous tissue", "Dry, leathery texture, variable color (white, brown, or black), loss of pinprick sensation, and nonblanching", "Heals with scarring and contractures beyond 3 wk"]])
T193 = _tbl("Table 19.3. The 2007 American Burn Association consensus conference definition of sepsis.", [], [
  ["Sepsis is a change in the burn patient that triggers the concern for infection. It is a presumptive diagnosis where antibiotics are usually started and a search for a cause of infection should be initiated. While there is a need for clinical interpretation, the diagnosis needs to be tied to the discovery of an infection (defined below). The definition is age-dependent with adjustments necessary for children."],
  ["The trigger includes at least three of the following of sepsis:<br>1. Temperature (&gt;39&deg;C or &lt;36&deg;C)<br>2. Progressive tachycardia<br>&nbsp;&nbsp;A. Adults &gt; 110 beats per minute<br>&nbsp;&nbsp;B. Children &gt; 2 SD above age-specific norms (85% age-adjusted maximum heart rate)"
   "<br>3. Progressive tachypnea<br>&nbsp;&nbsp;A. Adults &gt; 25 breaths per minute not ventilated<br>&nbsp;&nbsp;B. Minute ventilation &gt;12 L/min ventilated<br>&nbsp;&nbsp;C. Children &gt; 2 SD above age-specific norms (85% age-adjusted maximum respiratory rate)"
   "<br>4. Thrombocytopenia (will not apply until 3 d after initial resuscitation)<br>&nbsp;&nbsp;A. Adults &lt; 100,000/&micro;L<br>&nbsp;&nbsp;B. Children &lt; 2 SD below age-specific norms"
   "<br>5. Hyperglycemia (in the absence of preexisting diabetes mellitus)<br>&nbsp;&nbsp;A. Untreated plasma glucose &gt;200 mg/dL or equivalent mM/L<br>&nbsp;&nbsp;B. Insulin resistance&mdash;examples include<br>&nbsp;&nbsp;&nbsp;&nbsp;a. &gt;7 units of insulin/hour intravenous drip (adults)<br>&nbsp;&nbsp;&nbsp;&nbsp;b. Resistance to insulin (&gt;25% increase in insulin requirements over 24 h)"
   "<br>6. Inability to continue enteral feedings &gt;24 h<br>&nbsp;&nbsp;A. Abdominal distention<br>&nbsp;&nbsp;B. Enteral feeding intolerance (residual &gt;150 mL/h in children or residuals two times the feeding rate)<br>&nbsp;&nbsp;C. Uncontrollable diarrhea (&gt;2500 mL/d for adults or &gt;400 mL/d in children)"],
  ["In addition, it is required that a documented infection (defined below) is identified.<br>&nbsp;&nbsp;A. Culture positive infection, or<br>&nbsp;&nbsp;B. Pathologic tissue source identified, or<br>&nbsp;&nbsp;C. Clinical response to antimicrobials"]],
  "Adapted from Greenhalgh DG. Sepsis in the burn patient: a different problem than sepsis in the general population. <i>Burns Trauma</i>. 2017;5:23.")

# ---------------- Janis 21
_HK = "Data from Herndon DN, ed. Total Burn Care, 3rd ed. London: WB Saunders, 2007; and Kaga RJ, Peck MD, Ahrenholz DH, et al. Surgical management of the burn wound and use of skin substitutes. American Burn Association White Paper. Chicago: American Burn Association, 2009."
TJ211 = _tbl("Table 21.1. Burn tissue histology.", ["Zone", "Clinical Finding", "Treatment"], [
  ["Zone of coagulation (necrosis)", "Nonviable necrotic tissue in center of the burn wound", "Excision and grafting"],
  ["Zone of stasis (edema)", "Surrounds zone of coagulation, initially viable", "Aggressive resuscitation to improve perfusion and prevent transformation to necrosis"],
  ["Zone of hyperemia (inflammation)", "Outermost zone, viable", "Aggressive resuscitation"]], "(" + _HK + ")")
TJ212 = _tbl("Table 21.2. Burn shock requires resuscitation.", ["Formula", "First 24 hours post burn", "Next 24 hours post burn"], [
  ["Evans Formula", "NS: 1 mL/kg/% TBSA burn<br>Colloid: 1 mL/kg/% TBSA burn<br>D5W: 2000 mL", "NS: 0.5 mL/kg/% TBSA burn<br>Colloid: 0.5 mL/kg/% TBSA burn<br>D5W: 2000 mL"],
  ["Brooke Formula", "NS: 1.5 mL/kg/% TBSA burn<br>Colloid: 0.5 mL/kg/% TBSA burn<br>D5W: 2000 mL", "NS: 0.5 mL/kg/% TBSA burn<br>Colloid: 0.25 mL/kg/% TBSA burn<br>D5W: 2000 mL"],
  ["Modified Brooke Formula", "LR: 2 mL/kg/% TBSA burn<br>Colloid: None", "LR: None<br>Colloid: 0.3-0.5 mL/kg/% TBSA burn"],
  ["Parkland Formula", "LR: 4 mL/kg/% TBSA burn<br>Colloid: None", "LR: None<br>Colloid: 5% albumin Given at 0.3-1 mL/kg/% TBSA burn/16 per hour"]],
  "<i>LR</i>, lactated ringer&rsquo;s; <i>NS</i>, normal saline; <i>TBSA</i>, total body surface area.", sub="Common Burn Resuscitation Formulas")
TJ213 = _tbl("Table 21.3. Options for burn wound coverage.", ["Temporary", "Characteristics", "Uses"], [
  ["Allograft (Homograft)", "Cadaveric split-thickness skin graft", "<b>Benchmark for temporary coverage</b><br>Lasts 3-4 weeks, until rejection by host"],
  ["Xenograft (Heterograft)", "Typically porcine skin graft", "Application on equivocal superficial vs. deep dermal burn may obviate the need for excision and autografting"],
  ["Biobrane (Smith &amp; Nephew, Largo, FL)", "Nylon fabric coated with porcine dermal collagen with silicone membrane", "Promotes fibrovascular ingrowth; not widely used"],
  ["TransCyte (Smith &amp; Nephew)", "Biobrane and cultured human neonate fibroblasts", "Not widely used, though used as an adjunct at some burn programs"],
  _sec("Permanent", 3),
  ["Autograft", "Epidermis and partial (STSG) versus entire (FTSG) thickness of dermis", "Adheres by imbibition, inosculation, and capillary ingrowth over 5 days"],
  ["STSG", "Secondary contraction &gt; primary contraction<br>May be meshed to cover larger area", "More reliable graft take versus FTSG<br>Donor site heals in approximately 10 days to 2 weeks depending on thickness of graft"],
  ["FTSG", "Primary contraction (elastic fibers) &gt; secondary contraction<br>Decreased scar formation", "Less reliable graft take versus STSG<br>Donor site closed primarily<br>Typically used for face and hand wound coverage"],
  ["Integra (Integra LifeSciences, Plainsboro, NJ)", "A dermal regenerative template constructed with bovine collagen and shark chondroitin-6-sulfate with a silicone surface layer", "Forms neodermis in 10 days to 3 weeks, then can be covered with thin STSG, which is predominantly epidermis (&lt;0.008 inch), in a second operation<br>Used if insufficient autograft or for the treatment of scar contractures"],
  ["AlloDerm (LifeCell, Branchburg, NJ)", "Acellular human dermal matrix<br>Reduces scarring", "Replaces dermis and can be covered with thin STSG, which is predominantly epidermis (&lt;0.008 inch), in one operation<br>Inspect on day 7, when autograft should look white and yellow"],
  ["Cultured epithelial autograft (CEA; Epicel)", "Sample of patient&rsquo;s skin is cultured in lab to produce epithelial cells, which are then attached to petrolatum gauze", "Fragile wound coverage given absence of dermal layer<br>When applied over AlloDerm, successful take increases by 40%"]],
  "<i>FTSG</i>, Full-thickness skin graft; <i>STSG</i>, split-thickness skin graft.<br>(" + _HK + ")")
TJ214 = _tbl("Table 21.4. Calculation of expected blood loss.", ["Surgical Procedure", "Predicted Blood Loss"], [
  ["&lt;24 hours since burn injury", "0.45 mL/cm<sup>2</sup> burn area"], ["1-3 days since burn injury", "0.65 mL/cm<sup>2</sup> burn area"],
  ["2-16 days since burn injury", "0.75 mL/cm<sup>2</sup> burn area"], ["&gt;16 days since burn injury", "0.5-0.75 mL/cm<sup>2</sup> burn area"],
  ["Infected wounds", "1-1.25 mL/cm<sup>2</sup> burn area"]], sub="Calculation of Expected Blood Loss")
TJ215 = _tbl("Table 21.5. Commonly prescribed topical antimicrobials for burn wounds.", ["Drug", "Target Organism", "Properties and Side Effects"], [
  ["Silver sulfadiazine (Silvadene)", "Broad spectrum with gram-positive and gram-negative coverage", "Transient leucopenia<br>Penetrates eschar poorly"],
  ["Mafenide acetate (Sulfamylon)", "Gram-positive", "Potent carbonic anhydrase inhibitor<br>Hyperchloremic metabolic acidosis<br>Compensatory hyperventilation<br>Penetrates deeply"],
  ["0.5% silver nitrate solution", "Staphylococcus species and gram-negative aerobes (Pseudomonas)", "Hyponatremia<br>Hypokalemia"],
  ["Sodium hypochlorite", "Broad spectrum", "At 0.025% is bactericidal without inhibiting fibroblasts or keratinocytes"],
  ["Nystatin", "Fungus", "Powder easily mixed with other antimicrobials"]])
TJ216 = _tbl("Table 21.6. Sequential Organ Failure Assessment (SOFA), quick SOFA (qSOFA) score.", [], [
  ['<td colspan="2">Sepsis-3 Consensus definition for sepsis and septic shock<br>(suspected or documented infection and qSOFA &ge;2 and/or SOFA &ge; 2)</td>'],
  ["qSOFA score", "1) Altered mental status (Glasgow Coma Scale &lt;13)<br>2) Systolic blood pressure &le; 100 mm Hg<br>3) Respiratory rate &ge; 22 breaths/min"],
  ["SOFA variables", "1) PaO<sub>2</sub>/F<sub>I</sub>O<sub>2</sub> ratio<br>2) Glasgow Coma Scale<br>3) Mean arterial pressure<br>4) Vasopressor requirement<br>5) Serum creatinine or urine output<br>6) Bilirubin<br>7) Platelet count"],
  ["Septic shock predictors (sepsis and both predictors)", "1) Vasopressors required to maintain mean arterial pressure (MAP) &gt;65 mm HG<br>2) Lactate &gt;2 mmol/L (after adequate fluid resuscitation)"]])
TJ216 = TJ216.replace('<tr><td><td colspan="2">', '<tr><td colspan="2">').replace("</td></td></tr>", "</td></tr>", 1)

# ---------------- Michigan 55 to 57
TM551 = _tbl("Table 55-1. Chemical burns.", ["Acid Burns", "Mechanism", "Appearance", "Texture"], [
  ["Sulfuric<br>Nitric<br>HCl<br>TCA<br>Phenol", "Exothermic reaction, cellular dehydration, protein precipitation", "Gray, yellow, brown, or black depending on duration of exposure", "Soft to leathery eschar depending on duration of exposure"],
  ["Hydrofluoric", "Same as in other acids plus liquefaction and decalcification", "Erythema with central necrosis", "Painful, leathery eschar"],
  _sec("Alkali Burns", 4),
  ["KOH<br>NaOH<br>Lime", "Exothermic reaction, hygroscopic cellular dehydration with saponification of fat and protein precipitation", "Erythema with bullae", "Painful &ldquo;soapy&rdquo; slick eschar"],
  ["Ammonia", "As with other bases, plus laryngeal and pulmonary edema", "Gray, yellow, brown, or black, often very deep", "Soft to leathery depending on duration of exposure"],
  ["Phosphorous", "Thermal effect, melts at body temperature, ignites at 34&deg;C, acid effect of H<sub>2</sub>PO<sub>4</sub>", "Gray or blue green, glows in the dark", "Depressed, leathery eschar"]])
TM561 = _tbl("Table 56-1. The spectrum of cold injury.", ["Rate of cooling", "No ice crystals in tissue", "Ice crystals in tissue"], [
  ["Fast", "Frostnip", "Flash-freeze injury"], ["Slow", "Pernio/chilblains", "Frostbite"]])
_I2 = "&nbsp;&nbsp;&nbsp;"
TM571 = ("<b>Table 57-1. Classification of elbow burn contracture severity and commonly used reconstructive options.</b><br>" + _TB +
  "<tr><th>Severity of antecubital contracture</th><th>Problem</th><th>Reconstructive options</th></tr>"
  "<tr><td>Mild</td><td>Superficial linear scar bands that span the antecubital fossa<br>Scarring does not involve the deeper layers</td><td rowspan=\"3\">"
  "Local tissue rearrangement (simple or serial Z-plasty or V-Y-plasty)<br>Full-thickness or thick split-thickness skin grafting<br>Small local perforator flaps<br>"
  f"Local fascial or fasciocutaneous flaps:<br>{_I2}Radial artery<br>{_I2}Ulnar artery<br>{_I2}Posterior interosseous artery<br>{_I2}Lateral arm<br>{_I2}Medial arm<br>"
  f"Local muscle:<br>{_I2}Flexor carpi ulnaris<br>{_I2}Brachioradialis<br>Regional pedicled:<br>{_I2}Latissimus dorsi<br>{_I2}Serratus anterior<br>"
  f"Free tissue:<br>{_I2}Anterolateral thigh<br>{_I2}Gracilis<br>{_I2}Rectus abdominis<br>{_I2}Contralateral radial forearm flap<br>{_I2}Free-style perforator flap</td></tr>"
  "<tr><td>Moderate</td><td>Wide areas of scar over the antecubital fossa requiring excision that may result in need for soft-tissue coverage of exposed vital structures<br>Patients may require ulnar nerve decompression</td></tr>"
  "<tr><td>Severe</td><td>Burn scarring that involves deeper structures, such as fascia, muscle, and joint capsule<br>Elbow range of motion is significantly reduced and function is severely limited<br>Requires release of each scarred component<br>Patients routinely require ulnar nerve decompression<br>Heterotopic ossification is common</td></tr>"
  "</table><br>From Kung TA, Jebson PJ, Cederna PS. An individualized approach to severe elbow burn contractures. <i>Plast Reconstr Surg</i>. 2012;129(4):663e-673e. doi:10.1097/PRS.0b013e3182450c0c.")
TM572 = ("<b>Table 57-2. Decision tree for foot burns.</b><br>" + _TB +
  "<tr><td rowspan=\"3\"><b>Extent of burn</b></td><td>Scarring limited to superficial tissues</td><td>Mild contracture</td><td>Scar excision<br>Local tissue rearrangement</td></tr>"
  "<tr><td>Significant soft tissue deficits</td><td>Moderate contracture</td><td>Scar excision<br>Skin grafts<br>Occasional closed capsulotomy</td></tr>"
  "<tr><td>Significant involvement of deeper structures (tendon, joints)</td><td>Severe contracture</td><td>Skin grafts<br>Tendon lengthening<br>Open capsulotomy<br>Pin fixation</td></tr></table>")

# ---------------- Neligan V4 ch 18
TN181 = _tbl("Neligan V4 Table 18.1. Electrical shock by frequency.", ["Frequency range", "General applications", "Tissue injury pathway"], [
  ["&ldquo;Low frequency&rdquo; (DC - 10 kilohertz)", "Commercial electric power; battery power", "Joule heating; cell membrane electroporation of nerve and skeletal muscle cells"],
  ["&ldquo;Radiofrequency&rdquo; (10 kilohertz to 10 megahertz)", "Radio-communication; diathermy; electrocautery", "Joule heating; dielectric heating of proteins"],
  ["&ldquo;Microwave&rdquo; (10 megahertz to 10 gigahertz)", "Microwave heating", "Dielectric heating of free water"],
  ["Terahertz", "Industrial and biomedical imaging applications", "Dielectric heating of bound water and proteins"],
  ["&ldquo;Light and ionizing&rdquo; (1015 hertz and higher)", "Photo-optical and ionizing irradiation (ultraviolet, X-ray, gamma, etc.)", "Heating and direct protein damage; oxidative damage"]])
TN182 = _tbl("Neligan V4 Table 18.2. Thresholds for electrical current effects.", ["Physiological consequence of 50-60 Hz current (path: hands to feet)", "Threshold current (milliamps)"], [
  ["Tingling sensation/perception", "1-4"], ["&ldquo;No let go&rdquo; (i.e., hand and forearm skeletal muscle tetany)", "16-20"],
  ["Respiratory muscle paralysis", "20-50"], ["Cardiac arrhythmia (possibly VF)", "50-120"]])
TN183 = _tbl("Neligan V4 Table 18.3. Clinical presentation of thermal burn wounds.",
  ["Depth of burn", "Skin involvement", "Examples", "Signs", "Sensation", "Self-healing capacity", "Skin healing time", "Visible scarring"], [
  ["Epidermal burn", "Epidermis", "Brief flame or flash; sunburn", "Dry and red, blanches with pressure, no blisters", "Tender and painful when exposed to air", "Excellent with use of occlusive dressing", "Within 7 days", "Unusual"],
  ["Superficial partial-thickness burn", "Epidermis and part of the papillary dermis", "Scald (spill or splash), short flash", "Pale pink with fine blistering, blanches with pressure", "Very painful", "Excellent with proper management", "Within 14 days", "Can have color match defect. Low to moderate risk of hypertrophic scarring"],
  ["Deep partial-thickness burn", "Epidermis, the entire papillary dermis down to reticular dermis", "Scald (spill), flame, oil or grease", "Dark pink to blotchy red, capillary refill sluggish to none.<br>In child, may be dark lobster red with mottling", "May be painful or reduced/absent sensation", "Should not be left to heal by itself, but instead should probably be submitted to surgery", "14 to over 21 days", "Moderate to high risk of hypertrophic scarring"],
  ["Full-thickness burn", "Entire thickness of the skin and possibly deeper", "Scald (immersion), flame, steam, oil, grease, chemical, high-voltage electricity", "White, waxy or charred, no blisters, no capillary refill. May be dark lobster red with mottling in child", "Insensate", "No healing capacity and as such should always be submitted to surgery", "Never. Replaced by scar and contracture", "Yes"]])
TN184 = _tbl("Neligan V4 Table 18.4. Clinical signs of carboxyhemoglobinemia.", ["Carboxyhemoglobin levels", "Symptoms"], [
  ["0-10%", "Minimal (normal level in heavy smokers)"], ["10%-20%", "Nausea, headache"], ["20%-30%", "Drowsiness, lethargy"],
  ["30%-40%", "Confusion, agitation"], ["40%-50%", "Coma, respiratory depression"], ["&gt;50%", "Death"]])
TN185 = _tbl("Neligan V4 Table 18.5. Fluid resuscitation formulae.", ["Formula", "Electrolyte", "Colloid", "Glucose"], [
  ['<b>Colloid formulae</b>'] + [""] * 3,
  ["Brooke", "Lactated Ringer&rsquo;s at 1.5 mL/kg/% TBSA burn", "0.5 mL/kg/% TBSA burn", "2 L 5% dextrose"],
  ["Evans", "0.9% NaCl at 1 mL/kg/% TBSA burn", "1 mL/kg/% TBSA burn", "2 L 5% dextrose"],
  ["Slater", "Lactated Ringer&rsquo;s 2 L/24 h", "Fresh frozen plasma at 75 mL/kg/24 h", "2 L 5% dextrose"],
  ['<b>Crystalloid formulae</b>'] + [""] * 3,
  ["Parkland", "Lactated Ringer&rsquo;s at 4 mL/kg/% TBSA burn", "20%-60% estimated plasma volume", "Titrated to urinary output of 30 mL/h"],
  ['<b>Hypertonic saline formulae</b>'] + [""] * 3,
  ["Hypertonic saline solution (Monafo)", "Maintain urine output at 30 mL/h<br>Fluid contains sodium 250 mmol/L", "", ""],
  ["Modified hypertonic (Warden)", "Lactated Ringer&rsquo;s + 50 mmol/L NaHCO<sub>3</sub> for 8 h to maintain UO at 30-50 mL/h<br>Lactated Ringer&rsquo;s to maintain UO at 30-50 mL/h beginning 8 h post-burn", "", ""],
  ["Dextran formula (Demling)", "Dextran 40 in saline at 2 mL/kg/h for 8 h<br>Lactated Ringer&rsquo;s titrated to maintain urine output at 30 mL/h", "Fresh frozen plasma at 0.5 mL/kg/h for 18 h beginning 8 h post-burn", ""]])
_TA = "Temporary dressing of partial-thickness and excised burns before autografting or when there is a lack of autograft"
_TC = "Temporary coverage of superficial partial-thickness burns, although it has been used for coverage of autograft and for donor"
TN186 = _tbl("Neligan V4 Table 18.6. Temporary skin substitutes.", ["Product", "Source", "Layers", "Category", "Uses", "Advantages", "Disadvantages"], [
  ["Human allograft", "Human cadaver", "Epidermis and dermis", "Cryostored split-thickness skin", _TA,
   "A bilayer skin providing epidermal and dermal properties<br>Revascularizes maintaining viability for weeks<br>Dermis incorporates<br>Antimicrobial activity", "Epidermis will reject<br>Risk of disease transfer<br>Expensive<br>Need to cryopreserve"],
  ["Gammagraft", "Human cadaver", "Epidermis and dermis", "Split-thickness skin", _TA,
   "A bilayer skin providing epidermal and dermal properties<br>Revascularizes maintaining viability for weeks<br>Dermis incorporates", "Epidermis will reject<br>Risk of disease transfer<br>Expensive<br>Store at room temperature"],
  ["Human amnion", "Placenta", "Amniotic membrane", "Epidermis<br>Dermis", _TA,
   "Acts like biologic barrier of skin<br>Decreases pain<br>Easy to apply, remove<br>Transparent", "Difficult to obtain, prepare, and store<br>Must change every 2 days<br>Disintegrates easily<br>Risk of disease transfer<br>Expensive"],
  ["Pig skin xenograft", "Pig dermis", "Dermis", "Dermis", _TA,
   "Good adherence<br>Decreases pain<br>More readily available compared to allograft<br>Bioactive (collagen) inner surface with fresh product<br>Less expensive than allograft", "Does not revascularize and will slough<br>Short-term use<br>Need to keep the fresh product frozen"],
  ["Oasis", "Xenograft", "Extracellular wound matrix from small intestine submucosa", "Bioactive dermal-like matrix", _TC,
   "Excellent adherence<br>Decreased pain<br>Provides bioactive dermal-like properties<br>Long shelf-life, store at room temperature<br>Relatively inexpensive", "Mainly a dermal analogue<br>Incorporates and may need to be reapplied"],
  ["Transcyte", "Allogenic dermis", "Bilayer product<br>Outer: silicone<br>Inner: nylon seeded with neonatal fibroblasts", "Bioactive dermal matrix components on synthetic dermis and epidermis", _TC,
   "Bilayer analogue<br>Excellent adherence to a superficial partial-thickness burn<br>Decreases pain<br>Provides bioactive dermal components<br>Maintains flexibility<br>Good outer barrier function", "Need to store frozen until use<br>Relatively expensive"],
  ["Suprathel", "Synthetic copolymer of polylactide, and &epsilon;-caprolactone", "Monolayer", "Synthetic epidermis and dermis", _TC,
   "Long shelf-life, store at room temperature", "Relatively expensive<br>Not absorbent, requires fairly frequent replacement to obviate pooling of exudate and related problems"]])
_D4 = "Expensive<br>Vascularizes slowly<br>No epithelial barrier<br>No antimicrobial activity"
TN187 = _tbl("Neligan V4 Table 18.7. Engineered skin substitutes or scaffolds.", ["Product", "Tissue of origin", "Layers", "Category", "Uses", "Advantages", "Disadvantages"], [
  ["Apligraf", "Allogenic composite", "Collagen matrix seeded with human neonatal keratinocytes and fibroblasts", "Composite: epidermis and dermis", "Excised deep partial-thickness burn", "Readily available", _D4],
  ["Epicel", "Autogenous keratinocytes", "Cultured autologous keratinocytes", "Epidermis only", "Deep partial- and full-thickness burns &gt;30% TBSA", "Readily available<br>Live cells", _D4],
  ["Alloderm", "Allogenic dermis", "Acellular dermis (processed allograft)", "Dermis only", "Deep partial- and full-thickness burns", "Readily available<br>Live cells", _D4],
  ["Integra", "Synthetic", "Silicone outer layer on bovine collagen GAG and shark chondroitin sulfate dermal matrix", "Biosynthetic dermis", "Full-thickness burns; definitive &ldquo;closure&rdquo; requires skin graft", "Readily available<br>Live cells", _D4]])
TN188 = _tbl("Neligan V4 Table 18.8. Percentage increase in metabolic rate vs. burn size.", ["% Burn (TBSA)", "Metabolic rate (% increase)"], [
  ["20", "30"], ["30", "50"], ["40", "75"], ["50", "100"], ["60", "100"]])
_x = "&times;"; _m = "&minus;"; _s2 = "<sup>2</sup>"
def _r(*c): return "<tr>" + "".join(c) + "</tr>"
def _d(t, rs=1): return f'<td rowspan="{rs}">{t}</td>' if rs > 1 else f"<td>{t}</td>"
TN189 = ("<b>Neligan V4 Table 18.9. Formulae for estimating calorie and protein needs.</b><br>" + _TB +
  "<tr><th>Formula</th><th>Age (years)</th><th>% TBSA burn</th><th>Calories (kcal) per day</th><th>Protein</th></tr>"
  + _r('<td colspan="5"><b>Adults</b></td>')
  + _r(_d("Curreri", 2), _d("16-59"), _d("Any"), _d(f"(25 {_x} body weight in kg) + (40 {_x} % TBSA burn)"), _d("Not calculated", 2))
  + _r(_d("&gt;60"), _d("Any"), _d(f"(20 {_x} body weight in kg) + (65 {_x} % TBSA burn)"))
  + _r(_d("Galveston I"), _d("&gt;18"), _d(""), _d(f"(2100 kcal/m{_s2} {_x} TBSA) + (1000 kcal/m{_s2} {_x} % TBSA burn)"), _d("Not calculated"))
  + _r(_d("Ireton-Jones"), _d("&gt;18"), _d("Any but must be ventilator-dependent"), _d(f"1784 {_m} (11 {_x} age in years) + (5 {_x} weight in kg) + 244 (sex: male = 1; female = 0) + 239 (trauma: yes = 1; no = 0) + 804"), _d("Not calculated"))
  + _r(_d("Modified Harris-Benedict", 4), _d("&gt;18", 4), _d("&lt;40", 2), _d(f"Male = 1.5 {_x} (66 + (13.7 {_x} weight in kg) + (5 {_x} height in cm) {_m} (6.8 {_x} age))"), _d(f"1.5 g {_x} weight in kg", 2))
  + _r(_d(f"Female = 1.5 {_x} (655 + (9.6 {_x} weight in kg) + (1.7 {_x} height in cm) {_m} (4.7 {_x} age))"))
  + _r(_d("&ge;40", 2), _d(f"Male = 2 {_x} (66 + (13.7 {_x} weight in kg) + (5 {_x} height in cm) {_m} (6.8 {_x} age))"), _d(f"2 g {_x} weight in kg", 2))
  + _r(_d(f"Female = 2 {_x} (655 + (9.6 {_x} weight in kg) + (1.7 {_x} height in cm) {_m} (4.7 {_x} age))"))
  + _r('<td colspan="5"><b>Children</b></td>')
  + _r(_d("Curreri Junior", 3), _d("0-1"), _d("Any"), _d(f"BMR + (15 kcal {_x} % TBSA burn)"), _d("Not calculated"))
  + _r(_d("1-3"), _d("Any"), _d(f"BMR + (25 kcal {_x} % TBSA burn)"), _d("Not calculated"))
  + _r(_d("4-15"), _d("Any"), _d(f"BMR + (40 kcal {_x} % TBSA burn)"), _d("Not calculated"))
  + _r(_d("Davies Child", 2), _d("1-12", 2), _d("Any", 2), _d(f"(60 kcal {_x} body weight in kg) + (35 kcal {_x} % TBSA burn)"), _d(f"(3 g {_x} body weight in kg) + (1 g {_x} % burn)", 2))
  + _r(_d("[&gt;50% surface injuries are calculated as a 50% injury]"))
  + _r(_d("Galveston Infant"), _d("0-1"), _d("Any"), _d(f"(2100 kcal/m{_s2} {_x} TBSA) + (1000 kcal/m{_s2} {_x} % TBSA burn)"), _d("Not calculated"))
  + _r(_d("Galveston II"), _d("1-11"), _d("Any"), _d(f"(1800 kcal/m{_s2} {_x} TBSA) + (1300 kcal/m{_s2} {_x} % TBSA burn)"), _d("Not calculated"))
  + _r(_d("Galveston Adolescent"), _d("12-18"), _d("Any"), _d(f"(1500 kcal/m{_s2} {_x} TBSA) + (1300 kcal/m{_s2} {_x} % TBSA burn)"), _d(""))
  + "</table><br>1 g nitrogen = 6.25 g protein; BMR, basal metabolic rate.")

# ---------------- Neligan V4 ch 19 and 20
TN191 = _tbl("Neligan V4 Table 19.1. Classification of burn contractures of the hand.", [], [
  ["<b>Grade I</b>", "Symptomatic tightness but no limitations in range of motion, normal architecture"],
  ["<b>Grade II</b>", "Mild decrease in range of motion without significant impact on activities of daily living, no distortion of normal architecture"],
  ["<b>Grade III</b>", "Functional deficit noted, with early changes in normal architecture of the hand"],
  ["<b>Grade IV</b>", "Loss of hand function with significant distortion of normal architecture of the hand"]],
  "Subset classification for grade III and grade IV contractures: A, flexion contractures; B, extension contractures; C, combination of flexion and extension contractures")
TN192 = _tbl("Neligan V4 Table 19.2. Kurtzmann classification of axillary contractures.", ["Classification", "Contractures involving"], [
  ["Type 1a", "Anterior axillary fold"], ["Type 1b", "Posterior axillary fold"],
  ["Type 2", "Both anterior and posterior axillary folds (sparing axillary dome)"], ["Type 3", "Type 2 contracture plus axillary dome"]])
TN201 = _tbl("Neligan V4 Table 20.1. Factors affecting post-burn scarring.", ["Criteria", "Factors that contribute to scarring", "Less scarring"], [
  ["Sex", "Males", "Females"], ["Race", "Non-White", "White"], ["Healing time", "&gt;21 days", "&lt;10 days"],
  ["Method of management in acute phase in full-thickness burn", "Conservative or no treatment", "Early excision and use of dermal substitute"],
  ["Management after healing", "No use of ancillary scar management methods", "Early use and continuation of ancillary scar management methods"]])
TN202 = ("<b>Neligan V4 Table 20.2. Patient presentation for post-burn problems.</b><br>" + _TB +
  '<tr><th rowspan="2">Functional reasons</th><th colspan="2">Non-functional reasons</th></tr><tr><th>Aesthetic</th><th>Infection</th></tr><tr><td>'
  + _bl("Neck contractures", "Ectropion of eyelids with or without corneal problems", "Difficulty in breathing due to blocked or deformed nostrils or scar blocking nostril", "Microstomia", "Drooling due to absence of oral competence", "Pain", "Itching")
  + "</td><td>" + _bl("Skin thickness issues - paper-thin scars or hypertrophic scars", "Skin pigmentation issues - hypo- or hyper- or mixed pigmentation", "Loss of expressions: tight scarring causing adynamic face",
                       "Deformity of parts (e.g., nose or ear or lower lid or upper lip) without functional problems", "Loss of parts without functional problems", "Loss or deformity/displacement of eyebrows", "Scalp - alopecia")
  + "</td><td>" + _bl("Embedded hair and other dermal elements causing infected sinuses in thick scars on cheek, chin, and also neck contractures", "Chondritis of ear cartilage", "Osteomyelitis of bones due to 4th degree burns")
  + "</td></tr></table>")

# ---------------- Neligan V4 ch 21
def _grp(name, items): return "".join((f'<tr><td rowspan="{len(items)}"><b>{name}</b></td>' if i == 0 else "<tr>") + f"<td>{x}</td></tr>" for i, x in enumerate(items))
_ABLS = "Adapted from <i>Advanced Burn Life Support Manual</i> (2023), Chapter 2 Initial Assessment and Management."
TN211 = ("<b>Neligan V4 Table 21.1. Primary survey for major burn.</b><br>" + _TB
  + _grp("Airway maintenance", ["Maneuvers - chin lift or jaw thrust", "Oropharyngeal airway", "Advanced airway", "Protect cervical spine - altered mental status or traumatic mechanism"])
  + _grp("Breathing and ventilation", ["Auscultate for bilateral breath sounds", "Respiratory rate", "Oxygen saturation", "Supplemental oxygen (100%) if suspicion for carbon monoxide poisoning", "Monitor for circumferential chest/neck burns for impaired ventilation"])
  + _grp("Circulation and cardiac status", ["Heart rate, blood pressure, skin color", "Cardiac monitoring", "Intravenous catheters (large bore, minimum of two)", "Initial fluid rates for visibly large burns (&ge;20% TBSA)",
         B + "14 years or older = 500 mL lactated Ringers per hour", B + "6 to 13 years = 250 mL lactated Ringers per hour", B + "&le;5 years = 125 mL lactated Ringers per hour", "Monitor circumferential extremity burns for impaired circulation"])
  + _grp("Disability and neurologic deficit", ["Level of consciousness", "Pupillary exam"])
  + _grp("Exposure and environmental control", ["Stop the burning process", "Completely undress the patient, including diapers, shoes, jewelry", "Examine for signs of other major injuries", "Cover with warm, clean and dry sheet"])
  + "</table><br>" + _ABLS)
TN212 = ("<b>Neligan V4 Table 21.2. Secondary survey for major burn.</b><br>" + _TB
  + _grp("History of presenting illness", ["Circumstance of injury including timeline", "Mechanism of injury (flame, scald, electrical, etc.)", "First aid provided", "Collateral from parents, emergency medical services, etc."])
  + _grp("Medical history (AMPLET)", ["Allergies", "Medications", "Previous illness", "Last meal or drink", "Events/environment related to the injury", "Tetanus and childhood immunizations"])
  + _grp("Accurate weight", ["Will determine amount of fluid required"])
  + _grp("Physical exam", ["Head and neck", "Chest", "Abdomen", "Genitourinary", "Musculoskeletal", "Neurologic", "Vascular"])
  + _grp("Wound assessment", ["Burn location(s)", "Burn size (%TBSA)", "Burn depth"])
  + "</table><br>" + _ABLS)
_fr = "= mL/24 hrs &divide; 16 = mL/hr starting rate"
TN213 = ("<b>Neligan V4 Table 21.3. Advanced burn life support recommended fluid rates for burn resuscitation.</b><br>" + _TB +
  "<tr><th>Category</th><th>Age and weight</th><th>Adjusted fluid rate</th></tr>"
  f'<tr><td rowspan="2">Flame or scald</td><td>Adults and teenagers (&ge;13 years old)</td><td><b>2</b> mL LR &times; kg &times; %TBSA<br>{_fr}</td></tr>'
  f"<tr><td>Children (&le;12 years old)</td><td><b>3</b> mL LR &times; kg &times; %TBSA<br>{_fr}<br>Plus D<sub>5</sub>LR at maintenance rate</td></tr>"
  f"<tr><td>Electrical injury</td><td>All ages</td><td><b>4</b> mL LR &times; kg &times; %TBSA<br>{_fr}<br>Plus D<sub>5</sub>LR at maintenance rate for children &le;12 years old</td></tr>"
  "</table><br><i>D<sub>5</sub>LR</i>, lactated Ringer&rsquo;s and 5% dextrose injection; <i>LR</i>, lactated Ringer&rsquo;s solution; <i>%TBSA</i>, percent total body surface area.<br>" + _ABLS)
TN214 = _tbl("Neligan V4 Table 21.4. Abbreviated Injury score for bronchoscopic grading of inhalation injury.", ["", "Severity", "Features"], [
  ["Grade 0", "No injury", "Absence of carbonaceous deposits, erythema, edema, bronchorrhea, or obstruction"],
  ["Grade 1", "Mild injury", "Minor or patchy areas of erythema, carbonaceous deposits in proximal or distal bronchi (any or combination)"],
  ["Grade 2", "Moderate injury", "Moderate degree of erythema, carbonaceous deposits, bronchorrhea, with or without compromise of the bronchi (any or combination)"],
  ["Grade 3", "Severe injury", "Severe inflammation with friability, copious carbonaceous deposits, bronchorrhea, bronchial obstruction (any or combination)"],
  ["Grade 4", "Massive injury", "Evidence of mucosal sloughing, necrosis, endoluminal obliteration (any or combination)"]],
  "Adapted from Endorf FW, Gamelli RL. Inhalation injury, pulmonary perturbations, and fluid resuscitation. <i>J Burn Care Res</i>. 2007;28(1):80-83.")
TN215 = _tbl("Neligan V4 Table 21.5. American Burn Association Guidelines for Burn Patient Referral (Advice on Transfer and Consultation).",
  ["", "Immediate Consultation with Consideration for Transfer", "Consultation Recommendation"], [
  ["<b>Thermal Burns</b>", _bl("Full thickness burns", "Partial thickness &ge;10% TBSA", "Any deep partial or full thickness burns involving the face, hands, genitalia, feet, perineum, or over any joints", "Patients with burns and other comorbidities", "Patients with concomitant traumatic injuries", "Poorly controlled pain"),
   _bl("Partial thickness burns &lt;10% TBSA", "All potentially deep burns of any size")],
  ["<b>Inhalation Injury</b>", _bl("All patients with suspected inhalation injury"), _bl("Patients with signs of potential inhalation such as facial flash burns, signed facial hairs, or smoke exposure")],
  ["<b>Pediatrics (&le;14 years, or &lt;30 kg)</b>", _bl("All pediatric burns may benefit from burn center referral due to pain, dressing change needs, rehabilitation, patient/caregiver needs, or non-accidental trauma"), ""],
  ["<b>Chemical Injuries</b>", _bl("All chemical injuries"), ""],
  ["<b>Electrical Injuries</b>", _bl("All high voltage (&ge;1000 V) electrical injuries Lightning injury"), _bl("Low voltage (&lt;1000 V) electrical injuries should receive consultation and consideration for follow-up in a burn center to screen for delayed symptom onset and vision problems")]])
_sp = "<td></td>"
TN216 = ("<b>Neligan V4 Table 21.6. Consensus guidelines for sepsis following burn injury.</b><br>" + _TB +
  '<tr><td colspan="3"><b>Triggers for septic work-up (at least three):</b></td></tr>'
  + "".join(f'<tr>{_sp}' + (f'<td rowspan="{n}">{lab}</td>' if lab else "") + f"<td>{v}</td></tr>" for lab, n, v in [
    ("Temperature", 2, "&gt;39.0&deg;C"), ("", 0, "&lt;36.5&deg;C"),
    ("Progressive tachycardia", 2, "Adults &gt;110 HR"), ("", 0, "Children &gt;2 SD above age-specific norm"),
    ("Progressive tachypnea", 2, "Adults &gt;25 RR, or minute ventilation &gt;12 L/min if ventilated"), ("", 0, "Children &gt;2 SD above age-specific norm"),
    ("Thrombocytopenia<sup>&dagger;</sup>", 2, "Adults &lt;100"), ("", 0, "Children &lt;2 SD above age-specific norm"),
    ("Hyperglycemia<sup>&Dagger;</sup>", 2, "Untreated plasma glucose &gt;200 mg/dL"), ("", 0, "Insulin resistance"),
    ("Inability to enteral feeding &gt;24 hours", 3, "Abdominal distension"), ("", 0, "Enteral feeding intolerance"), ("", 0, "Uncontrollable diarrhea")])
  + '<tr><td colspan="3"><b>Confirmation of diagnosis (at least one):</b></td></tr>'
  + "".join(f'<tr>{_sp}<td colspan="2">{v}</td></tr>' for v in ["Culture positive infection", "Pathologic tissue source identified", "Clinical response to antimicrobials"])
  + "</table><br><sup>&dagger;</sup>Not-applicable until three days after fluid resuscitation.<br><sup>&Dagger;</sup>Not-applicable in diabetics.<br>"
  "Adapted from Greenhalgh DG, et al; American Burn Association Consensus Conference on Burn Sepsis and Infection Group. American Burn Association consensus conference to define sepsis and infection in burns. <i>J Burn Care Res</i>. 2007;28(6):776-790.")
TN216 = TN216.replace('<tr><td></td><td rowspan="0"></td>', "<tr><td></td>")

# ---------------- Green's 57
TGR571 = _tbl("Green's Table 57.1. Common chemical agents and their characteristics in causing tissue damage.", ["Agent", "Commercial Use", "Characteristics of Damage", "Treatment"], [
  ["Phenol", "Cleaning agents, cosmetics, plastics", "Protein denaturation, rapid absorption", "Water irrigation, cover with oil, no alcohol"],
  ["Phosphorus (white)", "&mdash;", "Highly fat soluble", "Water irrigation, excision"],
  ["Lyes", "Cement, oven cleaners", "Liquefaction necrosis, fulminant initial response, saponification of fats, dehydration of other cells", "Water irrigation"],
  ["Hydrofluoric acid", "Rust removers", "Painful, deep ulcerations below a tough coagulum", "Local infiltration of calcium gluconates"],
  ["Hydrochloric acid", "Pool cleaners", "Shallow ulcers form with a coagulated eschar and base", "Water irrigation, magnesium oxide, soaps"],
  ["Muriatic acid", "Toilet bowl cleaners", "Hard eschar with an indolent ulcer", "Water irrigation"],
  ["Sodium hypochloride", "Bleach", "Coagulation of proteins", "Water irrigation"]],
  "Adapted from Bentivegna PE, Deane LM: Chemical burns of the upper extremity, Hand Clin 6:253-259, 1990; Reilly DA, Garner WL: Management of chemical injuries to the upper extremity, Hand Clin 16:215-224, 2000.")

# ---------------- PRS Essentials 24
TPE1 = ("<b>PRS Essentials Table 1. Description and features of burns based on depth.</b><br>" + _TB +
  "<tr><th>Degree</th><th>Depth</th><th>Layers Involved</th><th>Features</th><th>Healing Time</th><th>Management</th></tr>"
  "<tr><td>First</td><td>Superficial</td><td>Epidermis only</td><td>Pink, red, brisk capillary refill, painful</td><td>&lt;7 days</td><td>Symptomatic</td></tr>"
  '<tr><td rowspan="2">Second</td><td>Superficial partial-thickness</td><td>Epidermis, papillary (upper) dermis</td><td>Pink, red, moist, edematous, brisk capillary refill, very painful</td><td rowspan="2">Variable 10-28 days</td><td>Daily wound care, debride sloughed skin</td></tr>'
  "<tr><td>Deep partial-thickness</td><td>Epidermis, reticular (lower) dermis</td><td>White, pink, red, dry, no blanching, reduced sensation</td><td>Daily wound care, surgical excision and resurfacing</td></tr>"
  "<tr><td>Third</td><td>Full thickness</td><td>Epidermis, entire dermis</td><td>White, brown, dry, leathery, no blanching, insensate</td><td>&gt;21 days</td><td>Surgical excision and resurfacing</td></tr>"
  "<tr><td>Fourth</td><td>Full thickness</td><td>Epidermis, entire dermis, fat, fascia, muscle, bone</td><td>Exposed deep tissue</td><td>N/A</td><td>Amputation, complex reconstruction</td></tr></table>")
TPE2 = _tbl("PRS Essentials Table 2. Burn Center referral guidelines.", ["Burn Center Referral Criteria (ABA Guidelines)"], [[
  "1. Partial thickness burns greater than 10% total body surface area (TBSA) in patients &lt;10 yr or &gt;50 yr<br>2. Partial-thickness burns greater than 20% total body surface area in all patients.<br>"
  "3. Burns that involve the face, hands, feet, genitalia, perineum, or major joints.<br>4. Third degree burns in any age group.<br>5. Electrical burns, including lightning injury.<br>6. Chemical burns.<br>7. Inhalation injury.<br>"
  "8. Burn injury in patients with preexisting medical disorders that could complicate management, prolong recovery, or affect mortality.<br>"
  "9. Any patient with burns and concomitant trauma (such as fractures) in which the burn injury poses the greatest risk of morbidity or mortality.<br>"
  "10. Burned children in hospitals without qualified personnel or equipment for the care of children.<br>11. Burn injury in patients who will require special social, emotional, or rehabilitative intervention."]])
TPE3 = _tbl("PRS Essentials Table 3. Burn shock.", ["Burn or Associated Condition Dictating Extra Fluid Administration"], [[
  _bl("Underestimation of the %TBSA burn", "Burn greater than 80% TBSA", "Associated traumatic injury", "Electrical burn", "Associated inhalation injury", "Delayed start of resuscitation", "4&deg; burn", "Administration of osmotic diuretics", "Pediatric burns")]])
TPE5 = _tbl("PRS Essentials Table 5. Burn wound infection risk factors.", ["Risk Factors in Burn Wound Infection"], [[
  "I. PATIENT FACTORS<br>&nbsp;&nbsp;A. Extent of burn &gt; 30% of body surface<br>&nbsp;&nbsp;B. Depth of burn: full-thickness vs. partial-thickness<br>&nbsp;&nbsp;C. Age of patient (very young or very old at higher risk)<br>&nbsp;&nbsp;D. Pre-existing disease<br>&nbsp;&nbsp;E. Wound dryness<br>&nbsp;&nbsp;F. Wound temperature<br>&nbsp;&nbsp;G. Secondary impairment of blood flow to wound<br>&nbsp;&nbsp;H. Acidosis<br>"
  "II. MICROBIAL FACTORS<br>&nbsp;&nbsp;A. Density &gt;10<sup>5</sup> organisms per gram of tissue<br>&nbsp;&nbsp;B. Motility<br>&nbsp;&nbsp;C. Metabolic products<br>&nbsp;&nbsp;&nbsp;&nbsp;1. Endotoxin<br>&nbsp;&nbsp;&nbsp;&nbsp;2. Exotoxins<br>&nbsp;&nbsp;&nbsp;&nbsp;3. Permeability factors<br>&nbsp;&nbsp;&nbsp;&nbsp;4. Other factors<br>&nbsp;&nbsp;D. Antimicrobial resistance"]])
