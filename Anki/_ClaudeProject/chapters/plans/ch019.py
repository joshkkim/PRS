import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Grabb ch19", "Michigan ch57 Burn Reconstruction", "ISE Burn and burn reconstruction deck (2010-2024)", "Hoppe in-service review: Burns"]
G = " [Grabb Ch. 19]"; M = " [Michigan Ch. 57]"; I = " [ASPS in-service rationale]"; H = " [Hoppe in-service review]"
XT = dict(m=upd.tag("michigan", 57))
BR = "!!PSU::Board.Recall::Burns"
def fig(n, cap, w=480): return f'Figure {n}. {cap}<br><img src="GrabbSmith9_ch19_fig{n}.png" style="width: {w}px;">'
F1 = fig("19.1", "Jackson zones denoting the response of local tissues toward heat.")
F2 = fig("19.2", "A, dotted lines indicate escharotomy incisions and red lines the structures to protect. B, midlateral incisions over the fingers. C, incisions over the second and fourth metacarpals to release the deep muscles of the hand.", 600)
TD = ('<b>Table 19.2. Classification of burns by depth.</b><br><table border="1" cellpadding="3" style="border-collapse:collapse;"><tr><th>Thickness</th><th>Structures involved</th><th>Characteristics</th><th>Prognosis without surgery</th></tr>'
      '<tr><td>Superficial, first degree</td><td>Epidermis</td><td>Dry, red, easily blanching, painful</td><td>Heals without scarring in 1 to 2 weeks</td></tr>'
      '<tr><td>Superficial partial thickness, second degree</td><td>Epidermis and superficial dermis</td><td>Moist, red, blanching, blisters, very painful</td><td>Heals with no or minimal scarring in under 3 weeks</td></tr>'
      '<tr><td>Deep dermal, second degree</td><td>Epidermis to the deep dermis</td><td>Dry, pale, less painful, nonblanching</td><td>Heals with scarring beyond 3 weeks</td></tr>'
      '<tr><td>Full thickness, third degree</td><td>Down to the subcutaneous tissue</td><td>Dry, leathery, white, brown, or black, no pinprick sensation, nonblanching</td><td>Heals with scarring and contractures beyond 3 weeks</td></tr></table>' + G)

NEW = [
# ---------------- pathophysiology
dict(t="The three Jackson burn zones, from center outward, are {{c1::coagulation}}, {{c2::stasis}}, and {{c3::hyperemia}}.",
     g="The heat denatures the region surrounding the point of contact with the heat source (zone of coagulation), resulting in rapid cell death. The part adjacent to this zone of coagulation is characterized by diminished tissue perfusion (zone of stasis). In the zone of hyperemia, which surrounds the zone of stasis, there is extensive dilatation of blood vessels caused by inflammatory mediators."+G+"<br>"+F1, tags=[BR]),
dict(t="The Jackson zone that is salvageable with adequate resuscitation is the zone of {{c1::stasis}}.", x="inadequate resuscitation converts it to coagulation",
     g="The part adjacent to this zone of coagulation is characterized by diminished tissue perfusion (zone of stasis). This zone is salvageable if adequately resuscitated."+G+"<br>"+F1,
     a="Inadequate resuscitation will result in zone of stasis becoming zone of coagulation."+H, tags=[BR]),
dict(t="Severe burns raise energy expenditure to {{c1::2.5 to 3.5}} times normal, a hypermetabolic state that can last up to 3 years.",
     g="Severe burns are characterized by a hypermetabolic state in which energy expenditure is 2.5 to 3.5 times that of nonburn controls. These changes do not stop after the wounds have healed and may persist up to 3 years after the burns."+G),
dict(t="Burn shock is characterized by decreased cardiac output, decreased plasma volume, and {{c1::increased}} systemic vascular resistance.",
     a="Extensive burn injuries are characterized by the hemodynamic changes seen in hypovolemia, including decreased cardiac output, decreased peripheral blood flow, and decreased urine output. Decreased plasma volume is seen secondary to extravasation of plasma into the burn wound and surrounding tissues. Increased systemic vascular resistance is found in hypovolemia."+I, tags=[BR]),
# ---------------- size, depth, triage
dict(t="By the rule of nines, each adult upper limb is {{c1::9%}} and each lower limb {{c2::18%}} of total body surface area.", x="head and neck 9%, anterior trunk 18%, back 18%, genitalia 1%",
     g="The most prevalent method for estimating burn extent is the “Rule of Nine” in which each upper limb and the head and neck constitute 9% TBSA each. Each lower limb, anterior trunk, and back accounts for 18% of the TBSA. The genital area constitutes the remaining 1% of the TBSA."+G),
dict(t="In an infant under 1 year, the head and neck account for {{c1::18%}} and each leg {{c2::14%}} of total body surface area.",
     g="In infants younger than 1 year, the head and neck constitute 18% TBSA and each leg 14% TBSA. For every year of life beyond the first year, the head decreases by 1%, and each lower limb gains 0.5% in comparison."+G),
dict(t="The patient's own hand represents about {{c1::1%}} of total body surface area.", g="The size of the patient’s hand is said to be about 1%."+G),
dict(t="{{c1::First}}-degree burns are not counted when calculating the percentage of burn.",
     g="Burns of the first degree mimic sunburn, are excruciatingly painful, and blanch under pressure. It recovers rapidly without scarring. This is not considered while calculating the percentage of burns."+G),
dict(t="Burn wounds that have not healed within {{c1::3 weeks}} should be excised and grafted.", g=TD,
     m="", a="", tags=[BR]),
dict(t="A deep dermal burn is dry, pale, less painful, and does not {{c1::blanch}} with pressure.", x="burns that blanch may heal conservatively", g=TD),
dict(t="The modified Baux score is age plus percent burn plus {{c1::17}} if there is inhalation injury.",
     g="The modified Baux score (TBSA burnt + age of the patient +17 [if there is inhalation injury]) provides us with a rough estimate of the patient’s mortality."+G),
dict(t="Partial-thickness burns of {{c1::10%}} total body surface area or more meet criteria for burn center referral.", x="also full-thickness, face, hands, feet, genitalia, perineum, joints, inhalation, chemical, high-voltage electrical",
     g="American Burn Association guidelines for burn patient referral: full-thickness burns, partial thickness 10% TBSA or more, any deep partial- or full-thickness burns involving the face, hands, genitalia, feet, perineum, or over any joints (Table 19.1)."+G,
     a="The patient described with a partial-thickness burn greater than 10% of the total body surface area (TBSA) and a burn to the perineum meets the criteria for referral to the burn center."+I, tags=[BR]),
dict(t="Prophylactic systemic antibiotics have {{c1::no}} role in acute burn care.",
     g="Prophylactic systemic antibiotics have no role and have been found to increase opportunistic infections when used."+G),
# ---------------- resuscitation
dict(t="The Parkland formula gives {{c1::4}} mL/kg per percent burn of lactated Ringer solution over the first 24 hours.",
     g="In accordance with this formula, Ringer lactate solution is administered at 4 mL/kg body weight/TBSA burn in the first 24 hours following the burn. Half of this solution is delivered in the first 8 hours, and the remaining half is given over the next 16 hours."+G,
     a="The amount of Ringer’s lactate (mL) needed for initial resuscitation is formulated by the Parkland formula of 4 mL/kg/% the total body surface area (TBSA) burned, with half this volume infused over the first 8 hours from the time of injury."+I, tags=[BR]),
dict(t="Half of the Parkland volume is given in the first {{c1::8}} hours, timed from the {{c2::time of injury}}.",
     g="Half of this solution is delivered in the first 8 hours, and the remaining half is given over the next 16 hours."+G,
     a="The fluid is then given initially as determined from time of injury, and divided into half given in the first 8 hours of injury and then half in the next 16 hours."+I, tags=[BR]),
dict(t="The best guide to adequacy of burn resuscitation is {{c1::urine output}}.", x="0.5 mL/kg/h in adults and 1 mL/kg/h in children",
     a="The most important parameter to assess the adequacy of resuscitation is urine output. A goal for adequate resuscitation efforts should be above 0.5 mL/kg/hr for adults and closer to 1 mL/kg/hr for children."+I,
     g="We should aim for a urinary output of 0.5 to 1 mL/kg body weight/hour."+G, tags=[BR]),
dict(t="Fluid resuscitation is started for burns over {{c1::15%}} in adults and over {{c2::10%}} in children.",
     g="Hence, adults with burns over 15% TBSA and children with burns exceeding 10% TBSA should be resuscitated with fluids."+G),
dict(t="Colloids are withheld for the first {{c1::12 to 24}} hours after a burn because capillary permeability is increased.",
     g="As there is increased vascular permeability for the first 12 to 24 hours, colloids should not be administered initially because they can increase the oncotic pressure in the interstitial compartment. Colloids can be given after 12 to 24 hours to reduce the fluid requirements."+G,
     a="Albumin may be added 24 hours after injury to maintain intravascular volume."+H),
dict(t="Resuscitation volumes over {{c1::250}} mL/kg predispose a burn patient to abdominal compartment syndrome.", x="bladder pressure should stay under 25 mm Hg",
     g="Ivy et al found that when the patient is resuscitated with more than 250 mL/kg of body weight, the patient is predisposed to develop intra-abdominal hypertension and abdominal compartment syndrome."+G),
dict(t="In electrical burns with pigmented urine, fluids are titrated to a urine output of {{c1::1 to 2}} mL/kg/h.",
     g="A urinary catheter should be inserted to find early urine discoloration and to monitor the urinary output. Higher fluid requirements are titrated to give a urinary output of 1 to 2 mL/kg/h."+G),
dict(t="Pediatric burn maintenance fluid contains {{c1::glucose}} because hepatic glycogen stores are small.",
     g="As the glycogen stores in the liver is less, hypoglycemia can occur in children. Hence, the maintenance fluid should contain 5% glucose in half-normal saline and the glucose levels should be checked frequently."+G),
# ---------------- topical agents
dict(t="The topical burn agent that penetrates eschar and cartilage is {{c1::mafenide acetate}}.", x="agent of choice for ear burns to prevent suppurative chondritis",
     g="Mafenide can be used to treat burn wound infections as it penetrates burn eschar. Mafenide is additionally applied over the ears and nose to protect against suppurative chondritis."+G,
     a="Mafenide acetate effectively penetrates burn eschar as well as cartilage and decreases the risk of suppurative chondritis in the setting of burns of the auricle."+I, tags=[BR]),
dict(t="Mafenide acetate causes {{c1::metabolic acidosis}} because it inhibits carbonic anhydrase.", x="application is also painful",
     g="As an inhibitor of carbonic anhydrase, mafenide can induce metabolic acidosis and complicate ventilator management."+G,
     a="The topical use of mafenide acetate, a carbonic anhydrase inhibitor, can prevent the conversion of hydrogen ions in the body to carbonic acid, leading to metabolic acidosis."+I, tags=[BR]),
dict(t="Silver sulfadiazine can cause a self-limiting {{c1::leukopenia}}.", x="also forms a yellowish-grey pseudoeschar and penetrates eschar poorly",
     g="Silver sulfadiazine cannot be used for deep eschars and infected wounds because of poor wound penetration. During wound treatment, it develops a yellowish-grey pseudoeschar that must be removed. It can also result in self-limiting leukopenia."+G,
     a="Silver sulfadiazine may cause neutropenia."+H, tags=[BR]),
dict(t="Silver nitrate solution causes {{c1::hyponatremia}} and hypochloremia because it is hypotonic.", x="also stains tissue black and rarely causes methemoglobinemia",
     g="Silver nitrate turns the surrounding tissues black when it comes in contact with the tissues. The hypotonic nature of silver nitrate results in osmolar dilution, hyponatremia, and hypochloremia. Rarely, it might produce methemoglobinemia."+G,
     a="Silver nitrate may cause hyponatremia."+H, tags=[BR]),
dict(t="Dakin solution at {{c1::0.025%}} is bactericidal without inhibiting wound healing.", x="sodium hypochlorite",
     g="Sodium hypochlorite solution (Dakin’s solution) is bactericidal and helps dissolute biofilms. When used at a concentration of 0.025%, or one-twentieth Dakin’s solution, it is less toxic to fibroblasts and does not inhibit wound healing."+G),
dict(t="Acetic acid is used topically against gram-negative bacteria, especially {{c1::Pseudomonas}}.",
     g="Acetic acid (vinegar) is an effective disinfectant against gram-negative bacteria, especially pseudomonas, for skin and soft-tissue infections. Acetic acid shows antibacterial efficiency at a minimum concentration of 0.5%."+G),
dict(t="The most common organisms in burn wound infection are {{c1::MRSA}}, {{c1::Pseudomonas}}, and {{c1::Klebsiella}}.",
     a="The most common bacteria causing burn wound infections include methicillin-resistant Staphylococcus aureus (MRSA), Pseudomonas, and Klebsiella. Empiric antibiotic therapy for the patient described would need to cover these gram-positive cocci and gram-negative rods."+I, tags=[BR]),
# ---------------- escharotomy
dict(t="Extremity escharotomy incisions are placed in the {{c1::midaxial}} lines and carried down to fat.",
     g="Incisions are to be made down to the fat, as shown in Figure 19.2, in the midaxial lines in the extremities."+G+"<br>"+F2),
dict(t="Chest escharotomy incisions run longitudinally along the {{c1::anterior axillary}} lines.", x="joined by transverse incisions below the clavicles and across the upper abdomen",
     g="In the trunk, the incisions should run longitudinally along the anterior axillary lines to the costal margin or upper abdomen. Transverse incisions are also made across the upper chest below the clavicles and the upper part of the abdomen."+G+"<br>"+F2),
dict(t="If escharotomy fails to restore perfusion to a burned extremity, the next step is {{c1::fasciotomy}}.",
     a="After the escharotomy, any continued increase in capillary refill time, decrease in Doppler signal, or change in sensation should lead to immediate further decompression via fasciotomy. A carpal tunnel release is vital during the fasciotomy."+I+"<br>If escharotomies fail to restore flow to extremity, fasciotomies."+H, tags=[BR]),
dict(t="When assessing a burned upper extremity for escharotomy, Doppler signals are checked at the {{c1::palmar arch}}, not the wrist.",
     a="Progressive flow reduction by Doppler ultrasound is the primary indication for escharotomy. When evaluating upper extremities, it is advised to Doppler ultrasound the palmar arch, not the wrist, so as to evaluate distal blood flow."+I),
# ---------------- inhalation
dict(t="The diagnostic standard for inhalation injury is {{c1::fiberoptic bronchoscopy}}.",
     g="Flexible fiberoptic bronchoscopy has been regarded as the diagnostic standard for inhalation damage."+G, a="Gold standard for diagnosing inhalation injury is bronchoscopy."+H, tags=[BR]),
dict(t="Carbon monoxide binds hemoglobin {{c1::240}} times more strongly than oxygen.",
     g="CO binds to hemoglobin 240 times more strongly than oxygen. Additionally, it dissociates more slowly than oxygen."+G),
dict(t="In carbon monoxide poisoning, pulse oximetry is falsely {{c1::normal}} because carboxyhemoglobin is read as oxyhemoglobin.", x="PaO2 is also normal",
     g="In CO poisoning, PaO2 remains normal because dissolved oxygen in plasma is unaffected. In CO poisoning, standard pulse oximeters are of little use. Instead, blood gas analyzers utilizing CO-oximetry or pulse CO-oximeters are used."+G,
     a="The patient's normal-appearing oxygen saturation is a result of CO poisoning leading to carboxyhemoglobin being mistaken for oxyhemoglobin."+I, tags=[BR]),
dict(t="The half-life of carboxyhemoglobin falls from 250 minutes on room air to {{c1::40}} minutes on 100% oxygen.",
     g="Carboxyhemoglobin dissociates more rapidly (40 min half-life) in a patient breathing 100% oxygen compared to normal air (250 min half-life). Therefore, 100% oxygen is administered until carboxyhemoglobin levels return to normal."+G),
dict(t="Cyanide toxicity after smoke inhalation is treated with {{c1::hydroxocobalamin}} and sodium thiosulfate.", x="suspect with lactic acidosis unresponsive to oxygen",
     g="Cyanide toxicity is treated by hydroxocobalamin and sodium thiosulphate. We must consider cyanide toxicity when there is lactic acidosis nonresponsive to oxygen therapy, metabolic acidosis with a high anion gap, elevated venous saturation, and ST segment elevation that mimics an acute myocardial infarction."+G),
# ---------------- nutrition and metabolism
dict(t="The preferred route of nutrition in burn patients is {{c1::enteral}}.", x="prevents bacterial translocation",
     g="Enteral nutrition is recommended over parenteral nourishment because it avoids bacterial translocation, promotes enteric blood flow, nourishes the normal gut bacterial flora, and prevents Clostridium difficile colonization."+G,
     a="Enteral nutrition through NGT is best."+H, tags=[BR]),
dict(t="The Curreri formula estimates adult burn calories as {{c1::25}} kcal/kg plus {{c2::40}} kcal per percent burn per day.", x="tends to overestimate",
     a="The Curreri formula is used to calculate caloric needs: 25 kCal/kg/day + 40 kCal/%TBSA/day."+I,
     g="Although the Curreri formula is simple and widely used, this tends to overestimate the calorie need. The Harris-Benedict formula tends to underestimate the caloric need."+G, tags=[BR]),
dict(t="Protein intake in major burns is increased to about {{c1::2}} g/kg/day.", x="fat limited to about 15% of calories",
     g="Therefore, the protein intake should be increased to around 2 g/kg body weight/day. Hence, fats should be limited to around 15% of total calories."+G),
dict(t="The most important intervention against the burn hypermetabolic response is {{c1::early excision and closure}}.",
     g="Early excision and closure is the most important method used to treat hypermetabolic response. There is a 40% decrease in the metabolic rate for patients who have total excision and cover within 3 days of burn compared to patients who are treated similarly 1 week later."+G),
dict(t="The nonselective beta blocker {{c1::propranolol}} blunts burn hypermetabolism, reducing cardiac work, lipolysis, and muscle wasting.",
     g="Propranolol is a nonselective β-antagonist that decreases the heart rate, cardiac work, resting energy expenditure, and thermogenesis. Propranolol helps prevent peripheral lipolysis by blocking the β2-receptors and significantly decreases the fatty infiltration of the liver."+G),
dict(t="The anabolic steroid {{c1::oxandrolone}} preserves lean body mass and shortens hospital stay after major burns.", x="0.1 mg/kg every 12 hours",
     g="Oxandrolone given at the dose of 0.1 mg/kg every 12 hours maintained LBM, improved hepatic protein synthesis, and shortened the length of acute hospital stay."+G,
     a="A randomized clinical trial of safety and efficacy of 1-year oxandrolone administration to severely burned children (over 30% total body surface area burns) demonstrated significant benefits of this medication. Improvements were noted in height, bone mineral content (BMC), cardiac work, and muscle strength."+I, tags=[BR]),
# ---------------- surgery
dict(t="{{c1::Tangential}} excision removes thin slices of burn until viable tissue is reached.", x="described by Janzekovic",
     g="In tangential excision, as described by Janzekovic, thin slices of necrotic tissue are repeatedly removed to viable tissue and covered with autografts."+G),
dict(t="Compared with tangential excision, fascial excision of a burn has {{c1::less}} blood loss and is faster.", x="favored in critically ill patients, deep burns, and invasive infection",
     g="In fascial excision, en bloc excision of skin and subcutaneous tissue is done up to the deep fascia. This is commonly done in deep burns, electrical burns, and infections. The benefit of this approach is a reduction in blood loss, and good graft take on deep fascia."+G,
     a="The best method for initial excision in this critically ill patient is excision down to fascia (fascial excision). Fascial excision is also much faster than tangential excision, which is an important consideration in this critically ill patient."+I, tags=[BR]),
dict(t="In sandwich grafting, widely meshed {{c1::autograft}} is covered with less expanded {{c2::allograft}}.",
     g="In sandwich grafting, the autografts are meshed widely in the ratio 4:1 or greater and covered with nonexpanded or less expanded allografts to improve graft take and survival."+G),
dict(t="Cultured epithelial autografts take about {{c1::3 weeks}} to grow and are fragile because they lack {{c2::dermis}}.",
     g="Over the course of 3 weeks, the culture is expanded until thin sheets of keratinocytes 2 to 8 cell thickness are available for grafting. Blistering and shearing are common side effects that can lead to graft loss."+G,
     a="Within 3 weeks, keratinocytes can be expanded 10,000-fold and are ready for grafting. Furthermore, CEAs lack a dermal component and are extremely fragile, susceptible even to mild sheer forces."+I),
dict(t="Skin grafts on the burned neck are placed as sheets oriented {{c1::horizontally}} with the neck in hyperextension.",
     g="Tangential excision of the neck burn is done and preferably grafted with sheet grafts placed horizontally while the neck is in hyperextension. The neck is immobilized in a splint or a hard collar to keep the neck in extension."+G),
dict(t="The burned hand is splinted with the wrist slightly extended, MCP joints flexed {{c1::70 to 90}} degrees, and IP joints {{c2::extended}}.", x="intrinsic plus",
     g="To prevent this, the hand should be kept elevated and splinted with the wrist mildly extended, metacarpophalangeal joints in 70° to 90° flexion, and interphalangeal joints in extension."+G,
     a="The most appropriate position to splint the different burned areas is neck in slight extension, shoulder fully abducted to about 90 degrees, elbow fully extended at 180 degrees, wrist in neutral or slightly extended, and hands in intrinsic plus position or position of function."+I, tags=[BR]),
dict(t="To prevent burn contracture, the shoulder is splinted in {{c1::abduction}} and the elbow in full {{c2::extension}}.", x="neck in slight extension",
     a="The most appropriate position to splint the different burned areas is neck in slight extension, shoulder fully abducted to about 90 degrees, elbow fully extended at 180 degrees, wrist in neutral or slightly extended, and hands in intrinsic plus position or position of function."+I,
     m="Shoulder should be kept 90 to 120 degrees abduction, 15 to 20 degrees flexion."+M, tags=[BR]),
# ---------------- chemical, electrical, cold
dict(t="Alkali burns cause {{c1::liquefactive}} necrosis and acid burns cause {{c2::coagulative}} necrosis.", x="alkali burns are usually deeper",
     g="Alkali burns result in liquefactive necrosis and are typically more severe than acid burns, which produce coagulative necrosis."+G, tags=[BR]),
dict(t="Chemical burns are treated with copious water irrigation and never with a {{c1::neutralizing agent}}, which causes an exothermic reaction.",
     g="Neutralizing agent should not be used as it can result in exothermic injury and further harm."+G,
     a="Application of a dilute alkali is not recommended for the treatment of acidic burns because the resulting reaction can be exothermic, resulting in additional injury as the acid is being neutralized."+I),
dict(t="Hydrofluoric acid burns are treated with {{c1::calcium gluconate}} and cause systemic hypocalcemia.", x="topical gel, with intravenous calcium as needed",
     g="For hydrofluoric acid poisoning, in addition to prompt water irrigation, topical calcium gluconate gel and 10% calcium gluconate are given intravenously to maintain calcium homeostasis."+G,
     a="Calcium gluconate gel is used in the management of hydrofluoric acid burns."+I, tags=[BR]),
dict(t="White phosphorus burns are kept {{c1::wet}} with saline-soaked gauze because the particles ignite on exposure to air.", x="hypocalcemia and hyperphosphatemia can cause sudden death",
     a="White phosphorus is extremely volatile and can ignite spontaneously upon exposure to air. Treatment mainstays include: immediate debridement of visible debris, copious irrigation, keep the area wet and covered with saline-soaked gauze, cardiac monitoring and electrolyte evaluation. Profound hypocalcemia, hyperphosphatemia, and sudden death have been associated with this injury."+I),
dict(t="Phenol burns are decontaminated with {{c1::polyethylene glycol}}.", a="Polyethylene glycol is used in the management of phenol and cresol burns."+I),
dict(t="High-voltage electrical injury is defined as more than {{c1::1000}} volts.", g="High-voltage burns (more than 1000 V) produce deep and extensive tissue destruction and organ damage. Low-voltage burns (less than 1000 V) result in lesser injury."+G),
dict(t="The tissue with the highest electrical resistance is {{c1::bone}}.", x="nerve and blood vessels have the lowest",
     g="In the order of decreasing resistance, the various tissues may be listed as bone, skin, fat, muscles, nerves, and blood vessels."+G,
     a="Tissue resistance from lowest to highest is nerve, blood vessels, muscle, skin, tendon, fat, and bone."+I, tags=[BR]),
dict(t="In electrical burns, the most damaged muscle lies {{c1::deep, next to bone}}, while superficial muscle may look normal.",
     g="The deep muscles near the bone are often more affected than the superficial muscles, which can apparently look normal in electric burns."+G,
     a="Deep tissue seems to retain heat so that periosseous tissues, especially between two bones, often sustain a more severe injury than more superficial tissue."+I, tags=[BR]),
dict(t="The most severe electrical injuries occur at the {{c1::wrists}} and {{c1::ankles}}, where cross-sectional area is smallest.",
     a="Severity of injury is proportional to the cross-sectional area of tissue able to carry current. Thus, the most severe injuries are seen at the wrists and ankles, with decreasing severity proximally."+I, tags=[BR]),
dict(t="Compartment syndrome after electrical injury requires {{c1::fasciotomy}}, because escharotomy does not release the deep muscle.", x="include carpal tunnel release",
     g="The muscle damage produces severe limb swelling, which can be tense on palpation and result in compartment syndrome. Fasciotomy is to be done as an emergency in the operation theater under anesthesia."+G,
     a="Escharotomy is not an adequate release in electrical injuries, which often involve deeper structures, such as the pronator quadratus. Therefore, fasciotomy is required."+I, tags=[BR]),
dict(t="The most specific early sign of compartment syndrome is {{c1::pain on passive stretch}}, and absent pulses are a late sign.",
     g="Excruciating pain on passive movement of the fingers is more specific for compartment syndrome. Paresthesia and pain are early signs of compartment syndrome. Absent pulses are a very late sign of compartment syndrome."+G),
dict(t="Frostbite is treated by rapid rewarming in a water bath at {{c1::40 to 42}} degrees Celsius.", x="[GRABB: 37 to 39 degrees for 30 minutes]",
     a="The mainstay of treatment for frostbite injuries is rapid rewarming by submersion of the affected body part in a water bath maintained at a constant temperature of 104 to 108 °F (40 to 42 °C)."+I,
     g="The State of Alaska has suggested rapid rewarming of the affected part with water bath at 37°C to 39°C for 30 minutes."+G, tags=[BR]),
dict(t="Thrombolytics improve tissue salvage in frostbite when given within {{c1::24 hours}} of injury.", x="tPA reverses microvascular thrombosis",
     g="Thrombolytics have been shown to improve salvage if used within the first 24 hours after injury. If there is gangrene of a part of the body, delayed amputation should be done."+G,
     a="Thrombolytic therapy may be helpful in early frostbite injury by reversing local microvascular thrombosis."+H, tags=[BR]),
dict(t="After rewarming frostbite, {{c1::ibuprofen}} is given to block prostaglandin-mediated injury, and amputation is delayed.",
     a="Ibuprofen provides antiprostaglandin activity to limit the potential for secondary mediator damage. Traditionally, early and aggressive debridement and amputation are avoided."+I,
     g="After rewarming, systemic nonsteroidal anti-inflammatory drugs and local aloe vera are given to reduce inflammation."+G),
# ---------------- reconstruction
dict(t="The most common site of heterotopic ossification after a major burn is the {{c1::elbow}}.",
     a="An important complication of massive burn injury (greater than 20 % BSA) is heterotopic ossification, with the elbow region being the most common site of occurrence."+I,
     m="Heterotopic ossification: common in elbow with unknown etiology. More common in blast injuries and burns over 50% TBSA."+M, tags=[BR]),
dict(t="Elective burn scar reconstruction is delayed at least {{c1::1 year}} to allow scar maturation.", x="urgent exceptions are exposed cornea, severe microstomia, neurovascular entrapment, and exposed ear cartilage",
     m="Elective procedures should be done after 1 year to allow scars to mature. Urgent reconstructive surgeries: release of vital structures such as eyelids and exposed cornea, release of entrapment of neurovascular bundle, severe microstomia, exposed ear cartilage."+M),
dict(t="The most common complication of burn injury requiring reconstruction is contracture of the {{c1::neck}}.",
     m="Neck contractures are the most common complication of burn injury."+M, tags=[BR]),
dict(t="Burn contractures are more common on {{c1::flexor}} surfaces because flexors are stronger and flexion is the position of comfort.",
     m="More common on flexor surface because flexors are stronger and flexed position is position of comfort."+M),
dict(t="Burn ectropion is treated by release and resurfacing with a {{c1::full-thickness skin graft}}.", x="lids are released in stages and overcorrected",
     a="The patient described requires definitive treatment of the burn ectropions, which involves release of the ectropion and resurfacing of the orbicularis muscle with high-quality skin that will resist contraction. Simultaneous correction of all four eyelids does not permit adequate release of the ectropions, which must be overcorrected before grafting."+I,
     m="Ectropion: caused by inadequate tissue; therefore, in addition to release, the surgeon will need to replace tissue, often with a graft."+M, tags=[BR]),
dict(t="A severe burn scar contracture with no normal adjacent skin is best reconstructed with {{c1::free tissue transfer}}.",
     a="In severe burn scar contractures, adjacent tissue transfer (Z-plasty, VY-plasty) and skin grafts are not indicated. Perforator-based local flaps have low recurrence rates but one limitation of this technique is the availability of local normal skin. In this specific case, no normal skin is available. Free tissue transfer is the best option."+I),
dict(t="The preferred reconstruction for burn alopecia is {{c1::tissue expansion}}.",
     m="Tissue expansion produces additional tissue with similar appearance to recipient site. Especially helpful for burn alopecia."+M),
dict(t="After an electrical burn of the oral commissure, a splint is worn for {{c1::6 months}} to prevent microstomia.",
     a="Oral commissure should be splinted for 6 months following electrical injury."+H,
     m="Successful splinting may counteract, or prevent, the natural tendency for a mild-to-moderate perioral burn to lead to microstomia and reduce the need for subsequent reconstructive operations."+M),
dict(t="Use of a dermal regeneration template in burn reconstruction {{c1::decreases}} hypertrophic scarring but requires a second operation.",
     a="The literature states that there is a decrease in hypertrophic scarring associated with the use of bilaminate neodermis (Integra) with burn reconstruction. Use of the product requires a second surgery for the skin graft."+I),
]
for c in NEW:
    for k in ("m", "a"):
        if k in c and not c[k]: del c[k]
NEW[8]["g"] = "Burn wounds that do not heal within 3 weeks should be excised and grafted." + G + "<br>" + TD

UPD = {
 "v5DotcviAj": dict(add=dict(g="The neck skin is thin and susceptible to neck contractures if not treated well. If the facial wounds do not heal within 3 weeks, they probably need excision and grafting."+G)),
 "Ysi/xbeLNF": dict(add=dict(a="Free flaps in burn patients should be performed after 6 weeks."+H)),
}
DUP_OK = ["The most common complication of burn injury requiring reconstruction is contracture of the neck."]
NOTES = [
 "Chapter 19 had only 4 cross-tagged fat-grafting notes; acute burn care and burn reconstruction were otherwise uncarded, so this run is mostly new cards.",
 "Discrepancy recorded: frostbite rewarming bath 40 to 42 degrees Celsius (in-service rationale) versus 37 to 39 degrees (Grabb).",
 "Discrepancy recorded: order of tissue electrical resistance differs between Grabb and two in-service rationales; all agree bone is highest and nerve or vessel lowest.",
 "In-service rationale on hydrofluoric acid states local hyperkalemia; Grabb states hypocalcemia from fluoride binding calcium. Card follows Grabb and the calcium gluconate treatment.",
 "Janis ch21 (Burns) and Michigan ch54 to 56 were not mined in this run.",
]

# =====================================================================================================
# FIGURE RERUN (Card Instructions v15, section U.9), 2026-10-21: figures and tables only. No new cards, no Text or Extra change.
# Kim's decisions 2026-10-21: figure rerun of ch 19 with the full proposed scope; the user's collection copy (Oct 20) is current.
# Grabb ch 18 (Thermal, Chemical, and Electrical Injuries) has no cards of its own and covers the acute-burn half of these cards,
# so its four figures and two tables are taken into this scope.
# =====================================================================================================
import figrun
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))) if "__file__" in globals() else None
sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/chapters/plans"))
import importlib, ch019_tables as TT; importlib.reload(TT)
SOURCES += ["2026-10-21 figure rerun: figures and tables read from the pages of Grabb ch18 and ch19, Janis ch21, Michigan ch54 to 57, Neligan V4 ch18 to 21, Green's ch57, Review of PRS ch23, PRS Essentials ch24, Operative Techniques P7-49, P7-50, P8-22, P8-24 to P8-27, P8-31, P8-32"]
TJ21 = upd.tag("janis", 21); TM54 = upd.tag("michigan", 54); TM55 = upd.tag("michigan", 55); TM56 = upd.tag("michigan", 56); TM57 = upd.tag("michigan", 57)
TGR57 = upd.tag("greens", 57); TRV23 = upd.tag("review", 23); TPE24 = "!!PSU::Resources::PRS.Essentials::(024)_Burn_Injuries"
_OT = "!!PSU::Resources::Operative.Technique::Volume.III::"
OT749 = _OT + "Part.07::(049)_Acute_Management_Tangential_Excision_and_Skin_Grafting"
OT750 = _OT + "Part.07::(050)_Reconstruction_of_Contractures_Z-Plasty_Skin_Grafting_and_Flaps"
OT822 = _OT + "Part.08::(022)_Functional_Burn_Reconstruction"; OT824 = _OT + "Part.08::(024)_Burned_Hand_Reconstruction"
OT825 = _OT + "Part.08::(025)_Reconstruction_of_Burned_Eyelids"; OT826 = _OT + "Part.08::(026)_Burn_Neck_Contracture_Release"
OT827 = _OT + "Part.08::(027)_Adolescent_Burned_Breast_Reconstruction"; OT832 = _OT + "Part.08::(032)_Fat_Grafting_for_Nerve_Entrapment_Within_Burn_Scars"
GENT = "!!PSU::Generated.Figure::Burns"

# ---- Grabb Table 19.2 as the Oct run typed it reworded the head row and every cell; replaced with the table as printed (logged in NOTES)
_TD0 = TD[:-len(G)]
_fixed = []
for _c in NEW:
    for _k2 in ("g",):
        if _TD0 in _c.get(_k2, ""):
            _c[_k2] = _c[_k2].replace(_TD0, TT.T192); _fixed.append(upd.norm(_c["t"])[:40])
assert len(_fixed) == 2, _fixed

# ---- Grabb ch 18 tables
T181 = ("<b>Table 18.1. Criteria for transfer to a burn center.</b><br>" + TT._TB
  + TT._grp("Thermal injury", ["&gt;10% total body surface area burns", "Full-thickness burns of any kind", "Deep partial burns to the face, hands, genitalia, joints, or perineum"])
  + TT._grp("Inhalation", ["Airway management", "Carbon monoxide poisoning", "Fluid resuscitation for airway burn (up to 40%)"])
  + TT._grp("Electrical burns", ["Any, including lightning strikes"]) + TT._grp("Chemical burns", ["All chemical burns"]) + "</table>")
T182 = TT._tbl("Table 18.2. Chemical burns and their treatment.", ["Chemical", "Treatment", "Additional Consideration", "Examples"], [
  ["Acid", "Flush copiously with water", "Coagulative necrosis", "Sulfuric acid, acetic acid, phosphoric acid"],
  ["Hydrofluoric Acid", "Calcium gluconate", "Liquefactive necrosis", "Car detailing solutions"],
  ["Alkali", "Flush copiously with water", "Liquefactive necrosis", "Lye, Drano, concrete"],
  ["Phenol", "Polyethylene glycol", "Coagulative necrosis", "Oil refineries, coke plants (steel plants)"],
  ["White phosphorous", "Surgical excision", "Stains with copper sulfate or can see with ultraviolet light", "Fireworks, industrial accidents, military munitions"]])

# ---------------- figure and table library: key -> (column, html, identity, tags)
K = {}
def _fig(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
def _k(key, col, cap, file, w=450, tags=()): K[key] = (col, _fig(cap, file, w), file, list(tags))
def _t(key, col, html, ident, tags=()): K[key] = (col, html, ident, list(tags))
def _s(key, col, text, ident, tags=()): K[key] = (col, text, ident, list(tags))

for _key, _col, _h, _id, _tg in [
    ("T181", "g", T181, "<b>Table 18.1.", []), ("T182", "g", T182, "<b>Table 18.2.", []), ("T191", "g", TT.T191, "<b>Table 19.1.", []), ("T192", "g", TT.T192, "<b>Table 19.2.", []), ("T193", "g", TT.T193, "<b>Table 19.3.", []),
    ("TJ211", "j", TT.TJ211, "<b>Table 21.1.", [TJ21]), ("TJ212", "j", TT.TJ212, "<b>Table 21.2.", [TJ21]), ("TJ213", "j", TT.TJ213, "<b>Table 21.3.", [TJ21]),
    ("TJ214", "j", TT.TJ214, "<b>Table 21.4.", [TJ21]), ("TJ215", "j", TT.TJ215, "<b>Table 21.5.", [TJ21]), ("TJ216", "j", TT.TJ216, "<b>Table 21.6.", [TJ21]),
    ("TM551", "m", TT.TM551, "<b>Table 55-1.", [TM55]), ("TM561", "m", TT.TM561, "<b>Table 56-1.", [TM56]), ("TM571", "m", TT.TM571, "<b>Table 57-1.", [TM57]), ("TM572", "m", TT.TM572, "<b>Table 57-2.", [TM57]),
    ("TN181", "a", TT.TN181, "Neligan V4 Table 18.1.", []), ("TN182", "a", TT.TN182, "Neligan V4 Table 18.2.", []), ("TN183", "a", TT.TN183, "Neligan V4 Table 18.3.", []),
    ("TN184", "a", TT.TN184, "Neligan V4 Table 18.4.", []), ("TN185", "a", TT.TN185, "Neligan V4 Table 18.5.", []), ("TN186", "a", TT.TN186, "Neligan V4 Table 18.6.", []),
    ("TN187", "a", TT.TN187, "Neligan V4 Table 18.7.", []), ("TN188", "a", TT.TN188, "Neligan V4 Table 18.8.", []), ("TN189", "a", TT.TN189, "Neligan V4 Table 18.9.", []),
    ("TN191", "a", TT.TN191, "Neligan V4 Table 19.1.", []), ("TN192", "a", TT.TN192, "Neligan V4 Table 19.2.", []), ("TN201", "a", TT.TN201, "Neligan V4 Table 20.1.", []),
    ("TN202", "a", TT.TN202, "Neligan V4 Table 20.2.", []), ("TN211", "a", TT.TN211, "Neligan V4 Table 21.1.", []), ("TN212", "a", TT.TN212, "Neligan V4 Table 21.2.", []),
    ("TN213", "a", TT.TN213, "Neligan V4 Table 21.3.", []), ("TN214", "a", TT.TN214, "Neligan V4 Table 21.4.", []), ("TN215", "a", TT.TN215, "Neligan V4 Table 21.5.", []),
    ("TN216", "a", TT.TN216, "Neligan V4 Table 21.6.", []), ("TGR571", "a", TT.TGR571, "Green's Table 57.1.", [TGR57]),
    ("TPE1", "a", TT.TPE1, "PRS Essentials Table 1.", [TPE24]), ("TPE2", "a", TT.TPE2, "PRS Essentials Table 2.", [TPE24]), ("TPE3", "a", TT.TPE3, "PRS Essentials Table 3.", [TPE24]), ("TPE5", "a", TT.TPE5, "PRS Essentials Table 5.", [TPE24])]:
    _t(_key, _col, _h, _id, _tg)

# Grabb 19 and 18
_k("G191", "g", "Figure 19.1. Jackson zones denoting the response of local tissues toward heat.", "GrabbSmith9_ch19_fig19.1.png", 480)
_k("G192", "g", "Figure 19.2. A, dotted lines indicate escharotomy incisions and red lines the structures to protect. B, midlateral incisions over the fingers. C, incisions over the second and fourth metacarpals to release the deep muscles of the hand.", "GrabbSmith9_ch19_fig19.2.png", 600)
_k("G181", "g", "Figure 18.1. Clinical example of burn depth. Superficial, partial-thickness (superficial and deep), and full-thickness burns.", "GrabbSmith9_ch018_fig18.1.png", 500)
_k("G182", "g", "Figure 18.2. Burn size estimation. A. &ldquo;Rule of nines&rdquo;. B. Lund and Browder chart.", "GrabbSmith9_ch018_fig18.2.png", 500)
_k("G183", "g", "Figure 18.3. Full-thickness flame burns of the left arm and hand. A. Before escharotomy. B. After escharotomy.", "GrabbSmith9_ch018_fig18.3.png", 450)
_k("G184", "g", "Figure 18.4. High-voltage electrical burns of the left arm and hand. A and B. Day of the burn injury, before debridement. C. After multiple staged debridements of nonviable tissues. This patient ultimately required a forearm amputation.", "GrabbSmith9_ch018_fig18.4.png", 550)
# Janis 21, Michigan 54 and 57
_k("J211", "j", "Figure 21.1. Nomogram for the revised Baux score for mortality following burns.", "Janis_ch021_fig21.1.png", 450, [TJ21])
_k("J212", "j", "Figure 21.2. &ldquo;Rule of 9&rdquo; for adults.", "Janis_ch021_fig21.2.png", 500, [TJ21])
_k("M541", "m", "Figure 54-1. Percent total body surface area burn as estimated by location in adults and children (&ldquo;Rule of Nines&rdquo;).", "Michigan_ch054_fig54.1.png", 450, [TM54])
_k("M542", "m", "Figure 54-2. Jackson burn model.", "Michigan_ch054_fig54.2.png", 400, [TM54])
_k("M543", "m", "Figure 54-3. Recommended escharotomy incisions are marked with dotted lines.", "Michigan_ch054_fig54.3.png", 350, [TM54])
_k("M571", "m", "Figure 57-1. Z-plasty.", "Michigan_ch057_fig57.1.png", 400, [TM57])
_k("M572", "m", "Figure 57-2. Algorithm for tissue expansion reconstruction of the burned breast.", "Michigan_ch057_fig57.2.png", 550, [TM57])
# Neligan V4
for _f, _cap, _w in [
 ("18.1", "The importance of both temperature and time in determining the depth and extent of injury is illustrated by this curve. The threshold for feeling pain precedes injury, and sensation is lost once all cutaneous pain receptors are burned.", 450),
 ("18.2", "Photograph of a gasoline flame burn to the neck and face illustrating the non-uniform heat exposure corresponding to depth of injury from deep partial to epidermal.", 400),
 ("18.3", "Typical appearance of superficial skin burns from (A) low energy electrical arc flash and (B) sunburn.", 450),
 ("18.4", "Appearance of a full-thickness electrical contact burns resulting from contact with AC electrical power. All contacts are entrance points, and all are exit points because the current is alternating direction of flow during the shock.", 450),
 ("18.5", "MR imaging of an electrical injury to the scalp to visualize the extent of tissue damage and secondary edema formation.", 450),
 ("18.6", "Schematic illustration of the different molecular manifestations of thermal, electrical, and radiation burn trauma.", 450),
 ("18.7", "The anatomic pattern of injury often provides clues to the cause of injury. The burn tideline is associated with sitting in a bath of hot water. The non-burned area in the center of the ring results from contact with the ceramic in the tub, which is a poor conductor of heat.", 400),
 ("18.8", "(A) Flame burn on abdomen showing zones of injury. Dry full-thickness thermal burn coagulation is in the upper aspect of the wound. Away from the coagulation zone, the injury severity becomes progressively less. (B) Schematic showing zones of injury in deep and superficial dermal burns.", 400),
 ("18.9", "(A) Escharotomy lines and relevant anatomy. (B) Hand escharotomy incisions.", 450),
 ("18.10", "Volar escharotomy and extensive fasciotomies of the volar forearm and hand with necrotic muscle debridement following electrical injury. The fasciotomy extended into normal skin above and below the skin contracture. The fasciotomies included the investing compartment fascia and epimysial layers.", 400),
 ("18.11", "Estimation of burn size with the Lund and Browder method. Body surface area calculations in children must account for unique pediatric body proportions, shown here with the Lund and Browder method.", 500),
 ("18.13", "Application of a topical antimicrobial silver dressing (ACTICOAT) is helpful to control bacterial proliferation in partial- to full-thickness burn injuries, large surface area burns, heavily contaminated, or immunocompromised patients.", 400),
 ("18.14", "(A) Burn wound is marked prior to debridement. (B) Hand scald burn post-debridement. (C) Using a Weck guarded knife for debridement of a hand scald burn.", 400),
 ("18.15", "(A) Healed split-thickness graft. (B) Donor site.", 450),
 ("18.17", "(A) Integra acellular dermal matrix in place over a full-thickness wound. (B) Well-vascularized Integra graft. (C) Coverage of Integra.", 450),
 ("18.18", "Appearance of an infected burn wound resulting in systemic sepsis and loss of skin autografts and allografts.", 400),
 ("18.19", "(A) Hypertrophic burn scar 6 months after flame burn to chest and neck. (B) Application of hydrogel or polymer sheeting to scar to increase moisture content and comfort. (C) Scar appearance several months later.", 400),
 ("19.1", "Escharotomy. (A,B) Illustrative line diagram showing the markings of escharatomy. The numbers 1 to 5 indicate dangerous incision sites. (C,D) Planning of the incisions for circumferential full-thickness burns of the upper limb.", 500),
 ("19.2", "(A) The anterior capsule allows the base of the proximal phalanx to glide over the head of the metacarpal. (B) During contracture release, the adhesions over the head of the metacarpal have to be released, otherwise the base will dislocate on attempting to correct the deformity (C).", 350),
 ("19.3", "(A-C) Pictures showing dorsal contracture of the hand, with contracted first web space and flexor contracture of the index finger. (D) First web release. Note the recommended position of full abduction, pronation of thumb, and stabilization in line with the radial aspect of index finger. (E) Position of the MCP joints after release.", 450),
 ("19.4", "(A) Severe thumb-in-palm contracture with cupping of the palm. (B) Full release obtained with good first web space. Release maintained by K-wires in the thumb and MCP joints. (C) Raw area covered with moderate thick split skin graft and quilted to ensure better take. (D,E) Long-term functional result. (F) Compression garment worn for one year.", 450),
 ("19.5", "(A,B) Sixty-day-old low voltage electrical burns causing contracture of the little finger and exposure of the dorsum of the PIP joint with loss of central slip. (C) Little finger contracture release exposing the flexors and neurovascular bundle. (D) Central slip reconstructed by turn-over extensor flap in the middle finger.", 400),
 ("19.6", "(A) Hypertrophic scar on the dorsum of fingers with partial syndactyly. (B) Excision of the scar and release of the web. (C-E) Long-term result with split skin graft and scar therapy.", 450),
 ("19.7", "(A,B) Post-electrical burn raw area in the wrist, raw areas in the amputation stumps of the thumb and index, and in the middle, ring, and little fingers. (C) Multiple random pattern flaps from lower abdomen for all the raw areas. (D) Flaps inset. (E,F) Well-settled flaps in the hand.", 450),
 ("19.9", "(A) Preoperative clinical picture of 6-year-old thermal burns to right upper limb with limited elbow movements and fixed flexion deformity at 90&deg; at the elbow. (B) Radiograph of the elbow showing the abnormal bony mass in the elbow region. (C,D) Postoperative results showing the range of elbow movements. (E) Postoperative radiograph after excision of the bony mass around the elbow region.", 450),
 ("19.10", "(A) Fasciotomy incisions for the upper limb on the volar and dorsal aspect. The dorsal incision releases the extensor compartment and the mobile wad compartment. (B) Fasciotomy incisions for the lower limb.", 500),
 ("19.11", "(A) Two-week-old electrical burns to palm and wrist with gangrene of the thumb, and loss of flexors and median and ulnar nerves. (B) Post debridement, pedicled abdominal flap planned for cover. (C) Well-settled abdominal flap. (D,E) Flap edges incised, nerve and tendon ends identified, and defect bridged by sural nerve and tensor fasciae latae strip grafts. (F,G) Active range of movement obtained at one year. (H,I) Since patient did not consent to toe transfer, first web deepening and dorsal transposition flap cover was given.", 400),
 ("20.2", "(A) Deep partial-thickness and full-thickness burns in a patient with high TBSA burns on day 10. (B) Managed by conservative treatment and no surgical intervention, healing at 4 weeks. (C) Hypertrophic scarring at 4 months.", 500),
 ("20.3", "(A) 35% mixed flame burns in a 4-month-old child, at 5 days on presentation to us from another facility. He was managed with conservative management and later grafting. (B) At 3 months post-burn. (C) At 6 months post-burn.", 500),
 ("20.5", "(A) Full-thickness electric injury with eschar on scalp. (B) One year postoperative after resurfacing with anterolateral thigh (ALT) flap.", 450),
 ("20.6", "Positioning of neck and shoulders in high percentage acute burn.", 400),
 ("20.7", "Child with pressure garments.", 250),
 ("20.8", "Patient with multiple contractures.", 400),
 ("20.9", "(A) Severe neck contracture, anterior view. (B) Severe neck contracture, left oblique view. (C) Severe neck contracture, right oblique view.", 450),
 ("20.10", "Serial photographs after every surgical session (same patient as Fig. 20.9). (A) Eight months after release and split skin graft, right lateral view. (B) One year after full-thickness grafts to resurface the cheek and chin scars and 13 years since first presentation, right lateral view. (C) Six months after junctional scar revision, right lateral view.", 500),
 ("20.15", "(A) Eyelid ectropion. (B) Intra-op, after release, with full-thickness graft sutured. (C) Dressing with foam and stainless steel mesh. (D) 2 years postoperative.", 450),
 ("20.16", "Severe contractures involving all component parts of the face in an 11-year-old child, anterior (A) and lateral (B) views. (C) Expander in forehead. (D) Reconstruction of nose using expanded forehead flap. (E) Lateral view also showing reconstructed ear with expanded postauricular skin and costal cartilage graft.", 450),
 ("20.17", "The nose has been reconstructed with a radial artery forearm flap, and an expander in situ for alopecia.", 300),
 ("20.19", "Nose, lips, and chin deformity. Ectropion of both lips, teeth show, chin scarring, macrostomia, and nostril block.", 350),
 ("20.20", "(A) Microstomia due to accidentally drinking a chemical. (B) Full mouth opening after microstomia release with Z-plasty.", 450),
 ("20.21", "Custom-made splint of thermoplastic material for microstomia.", 300),
 ("21.1", "Jackson zones of burn injury.", 400),
 ("21.2", "Cleansing and exposing the burn wound. Prior to assessment (A) the extent of skin injury can be underestimated, particularly in burns that extend into the hairline (B).", 450),
 ("21.3", "(A) Lund and Browder diagram, adult. (B) Lund and Browder diagram, pediatric.", 450),
 ("21.4", "(A) Rule of Nines diagram. (B) Palmar method diagram.", 400),
 ("21.5", "Classifying burn depth. (A) Superficial (first degree) burn injury. (B) Partial-thickness (second degree) burn injury. (C) Full-thickness (third degree) burn injury.", 500),
 ("21.6", "(A) Lower extremity escharotomy. (B) Upper extremity escharotomy.", 400),
 ("21.7", "Chest escharotomy.", 400),
 ("21.8", "Use of a temporary skin substitute. (A) 11-year-old male with 9% TBSA flame burns with mixed superficial, intermediate, and deep partial-thickness burns. (B) Small autograft applied to left shoulder, with temporary skin substitute (PermeaDerm B) to remainder of burns after non-excisional debridement. (C) Postoperative day six, skin substitute adherent with no additional dressing changes required; product will lift off as re-epithelialization occurs below. (D) Appearance of chest at one month with early repigmentation.", 450),
 ("21.9", "Use a small-bore nasogastric feeding tube in a patient with burns of the lower face.", 350)]:
    _ch = _f.split(".")[0]
    _k("N" + _f.replace(".", "_"), "a", f"Neligan V4 Figure {_f}. {_cap}", f"Neligan_V4_chV4-{_ch}_fig{_f}.png", _w)
_k("NV117_5", "a", "Neligan V1 Figure 17.5. Meshed split-thickness skin graft (STSG) and re-epithelialization. (A) The meshed skin graft can be fixed with staples or sutures. (B) Open surfaces will be gradually re-epithelialized from the skin stripes.", "Neligan_V1_chV1-17_fig17.5.png", 450)
_k("NV117_9", "a", "Neligan V1 Figure 17.9. Keratinocyte cultures. Epidermal cells can be harvested from a small biopsy from the patient and expanded manifold in vitro.", "Neligan_V1_chV1-17_fig17.9.png", 450)
# Green's 57
for _n, _cap, _w in [
 ("57.1", "Model of burn wound pathophysiology. The zone of stasis may convert to a zone of necrosis if insufficient fluid resuscitation is administered.", 400),
 ("57.2", "Decision algorithm for the treatment of cutaneous burns. STSG, Split-thickness skin graft.", 500),
 ("57.3", "Superficial-thickness second-degree burn with blister formation.", 350),
 ("57.4", "Deep partial-thickness second-degree burn of the palm. The burn will heal spontaneously because of the healing capacity of the palmar skin.", 350),
 ("57.5", "Deep partial-thickness and full-thickness third-degree burns of the forearm. These burns will require excision and grafting.", 400),
 ("57.6", "A, Schematic illustration of escharotomy incisions in the upper extremity. B, Escharotomy incisions in the dorsum of the hand. C, Clinical situation after escharotomy of the dorsum of the hand. D, Escharotomy incisions in the digits, midlateral view.", 400),
 ("57.7", "A and B, Partial/deep partial hand burn. C, Status post enzymatic debridement with Nexobrid. D and E, Complete epithelialization. F to H, Functional and esthetic result.", 400),
 ("57.8", "Ideal splinting position for the hand.", 400),
 ("57.9", "Custom-made thermoplastic splint in the intrinsic-plus position.", 400),
 ("57.10", "Gore-Tex glove filled with silver sulfadiazine for conservative treatment of a superficial partial-thickness second-degree burn.", 400),
 ("57.11", "A, Biobrane glove fitted to a superficially burned hand. B to D, Excellent cosmetic and functional result after spontaneous healing.", 450),
 ("57.12", "A, Tangential excision of a deep partial-thickness burn on the dorsum of the hand. B, Sheet graft transplantation to the excised areas. C, Short-term postoperative result after sheet graft transplantation.", 300),
 ("57.13", "Cosmetic result of a meshed skin graft transplant on the hand.", 400),
 ("57.14", "A, Deep full-thickness burn on the left upper extremity. B, Epifascial excision of a severe full-thickness burn on the left upper extremity. C, Application of Integra to the extremity.", 350),
 ("57.15", "A, Deep contact burn on both hands with exposed PIP joints after failed skin grafts. B, Result after the application of free serratus fascia flaps to both hands with skin grafts.", 450),
 ("57.16", "A, Typical exposure of the PIP joint after a deep partial-thickness second-degree burn and graft loss. B, Design of a reversed dorsal metacarpal artery (DMCA) flap based on the second DMCA. C, Flap raised on its pedicle. The pivot point is in the web space. D, Flap after 5 days.", 450),
 ("57.17", "Decision-making algorithm for skin contractures.", 500),
 ("57.18", "Decision-making algorithm for joint contractures.", 500),
 ("57.20", "Bilateral claw deformity.", 400),
 ("57.21", "A to D, Web space contracture.", 450),
 ("57.22", "A, Severe contracture of the first web space. B, After release of the contracture, a posterior interosseous flap is rotated into the resulting defect. C, Long-term result.", 300),
 ("57.23", "A, Severe adduction contracture of the palm of a 10-year-old child. B, Resulting defect after release of the contracture. C, Reconstruction with a free parascapular free flap.", 300),
 ("57.24", "A, Severe bilateral contractions of the dorsum of the hand. B, Long-term result after release and reconstruction of the right hand with full-thickness skin grafts and use of a conventional groin flap on the left hand.", 350),
 ("57.25", "A, Significant volume deficiency in the intertendinous spaces. B, Marked improvement after one session of lipofilling.", 300),
 ("57.26", "A and B, Elbow release.", 400),
 ("57.27", "A and B, Type II axillary contracture, anteroposterior view. C, Contracture release with an anterolateral thigh free flap.", 300),
 ("57.28", "Clinical situation after a high-voltage injury with flow of current through the upper extremity.", 300),
 ("57.29", "A to E, Severe electrical injury treated by fasciotomy and a free flap.", 400),
 ("57.30", "Decision-making algorithm for chemical burns. DMSO, Dimethyl sulfoxide; HF, hydrofluoric acid.", 500),
 ("57.31", "A, Hydrofluoric acid burn of the tip of the thumb with loss of the nail. The area is debrided and a &ldquo;kite flap&rdquo; (first dorsal metacarpal artery flap) has been raised. B, The flap has securely healed in place. A full-thickness skin graft was applied to the donor site. C, Very appealing esthetic result.", 300),
 ("57.32", "Adjustable splint after release of an axillary contracture.", 350),
 ("57.33", "A to C, Active dynamic extension splint after release of the extensor tendons.", 300),
 ("57.34", "Custom-fitted pressure gloves after a skin graft.", 400)]:
    _k("GR" + _n.split(".")[1], "a", f"Green's Figure {_n}. {_cap}", f"Greens_ch057_fig{_n}.png", _w, [TGR57])
# Review of PRS 23, PRS Essentials 24
_k("R1", "a", "Review of PRS Figure 23.1. Estimation of burn size using the &ldquo;rule of nines.&rdquo; BSA, body surface area.", "ReviewPRS_ch023_fig23.1.png", 500, [TRV23])
_k("R2", "a", "Review of PRS Figure 23.2. Estimation of burn size using the Lund and Browder method.", "ReviewPRS_ch023_fig23.2.png", 450, [TRV23])
_k("R3", "a", "Review of PRS Figure 23.3. Jackson&rsquo;s three zones of injury on an ankle burn: zone of coagulation (a), zone of stasis (b), and zone of hyperemia (c).", "ReviewPRS_ch023_fig23.3.png", 450, [TRV23])
_k("P1", "a", "PRS Essentials Figure 1. Tissue destruction based on temperature.", "PRSEssentials_ch024_fig1.png", 450, [TPE24])
_k("P2", "a", "PRS Essentials Figure 2. TBSA burn based on rule of 9&rsquo;s.", "PRSEssentials_ch024_fig2.png", 400, [TPE24])
_k("P5", "a", "PRS Essentials Figure 5. Classification of burns by depth.", "PRSEssentials_ch024_fig5.png", 450, [TPE24])
_k("P6", "a", "PRS Essentials Figure 6. Survival Without Inhalation Injury; Survival With An Inhalation Injury.", "PRSEssentials_ch024_fig6.png", 500, [TPE24])
# Operative Techniques
_OTS = [
 ("O49_2", "P7-49", "2", "Figure 2. A. Contact ankle burn with second-degree and third-degree components in a paraplegic patient. B. Flame burn to the thigh with mainly third-degree burns and small patches of second-degree burns.", 450, OT749),
 ("O49_T1", "P7-49", "T1", "Tech Fig 1. Contact ankle burn after tangential excision and hemostasis.", 350, OT749),
 ("O49_T2", "P7-49", "T2", "Tech Fig 2. Meshed skin graft secured in place with staples.", 350, OT749),
 ("O50_1", "P7-50", "1", "Figure 1. A. Arising from the produnda femoral trunk, the lateral circumflex femoral artery (LCFA) gives three branches: ascending, transverse, and descending branch. B. The distal communicating artery between the descending branch of LFCA and the lateral superior geniculate artery is the anatomic basis for the reversed ALT flap. C. Through its course in the leg, the posterior tibial artery usually gives two to four major septocutaneous perforators.", 450, OT750),
 ("O50_2", "P7-50", "2", "Figure 2. A. For a superficial nonhypertrophic scar on right arm with minimal contracture, the simple technique of Z-plasty will release the contracture scar and break the tension line. B. For this patient, skin grafting is needed to replace the unwanted hypertrophic scar on the dorsum of the right foot and to release the dorsal contracture of the second, third, and fourth toes. C. Both the Z-plasty and skin grafting are needed to fully release the contracture bands of the left ankle and foot.", 500, OT750),
 ("O50_3", "P7-50", "3", "Figure 3. A. Cauliflowerlike tumor on the right heel. B. MRI shows the tumor has a close relationship with the calcaneus bone and the Achilles tendon.", 500, OT750),
 ("O50_T1", "P7-50", "T1", "Tech Fig 1. A. Multiple Z-plasties marked on a contracture band. B. The flap is elevated superficial to the deep fascia. C. The paired Z-plasty flaps are transposed initially.", 450, OT750),
 ("O50_T2", "P7-50", "T2", "Tech Fig 2. A. The contracture band is completely released. B,C. Zigzag incisions (arrows) are made along the cutting edge of the wound to minimize the scar contracture later on.", 450, OT750),
 ("O50_T4", "P7-50", "T4", "Tech Fig 4. A. A stitch is placed in the tip of the graft. B. Placing the graft on the dorsal of index finger and holding with thumb and middle finger helps with trimming. C. Graft in place and secured with staples. D. Petroleum jelly gauze is placed on the graft. E. Wrapped before splinting.", 500, OT750),
 ("O50_T5", "P7-50", "T5", "Tech Fig 5. A. Premeshed acellular allodermal matrix. B. Placement of the matrix. C. Placement of split-thickness skin graft.", 500, OT750),
 ("O50_T6", "P7-50", "T6", "Tech Fig 6. A. Scar contracture of the popliteal fossa with tissue expander placed on the lateral aspect of the thigh. B. Inferior-based flap design. C,D. Contracture scar excised and flap transposed.", 500, OT750),
 ("O50_T7", "P7-50", "T7", "Tech Fig 7. A. Chronic ulcerative scar on the anterior aspect of the right knee with limited knee extension function. B. Excise the lesion completely. C. Design of the ALT flap and the marking of pivotal point. D. Flap monitor is used during the surgery. E. The ALT flap is incised and elevated. F. The perforator. G. The flap is rotated into place to repair the defect. H. Skin graft is used to cover the donor site, and both sites are closed.", 500, OT750),
 ("O50_T8", "P7-50", "T8", "Tech Fig 8. A. Cauliflowerlike tumor on the right heel. B. The defect after the excision surgery.", 450, OT750),
 ("O50_T9", "P7-50", "T9", "Tech Fig 9. A. One week after the initial excision surgery, a flap based on the perforator of peroneal artery is elevated. The blue dot shows the location of the perforator. B. The perforator is seen arising between the soleus and peroneus brevis muscle. C. Flap rotation to cover the area of the Archilles tendon and calcaneus bone exposure. D. Donor site is covered by split-thickness skin graft.", 450, OT750),
 ("O50_4", "P7-50", "4", "Figure 4. A. The angle of a Z-plasty should be about 60 degrees, as shown on this congenital constriction ring of right lower leg. Black = center line; blue = limb lines. B,C. Immediately after Z-plasty, the constriction ring had been excised.", 450, OT750),
 ("O50_5", "P7-50", "5", "Figure 5. A. Dorsal contracture of the second, third, and fourth toe of the right foot. B. Placement of K-wire fixation before the placement of acellular dermal matrix and split-thickness skin graft.", 300, OT750),
 ("O50_7", "P7-50", "7", "Figure 7. A. Epidermolysis of skin graft. B. Partial necrosis of skin graft caused by hematoma underneath. C. The distal part of an expanded flap became necrotic.", 500, OT750),
 ("O22_T1", "P8-22", "T1", "Tech Fig 1. A. Planned release dart into adjacent unit. B. Appearance following release prior to excision of scar. C. Creating a template pattern for skin graft; the mouth is packed to expand the site. D. Full-thickness harvest site based upon template. E. Graft sewn in place. F. Stented with bolster tie over dressing.", 450, OT822),
 ("O22_T2", "P8-22", "T2", "Tech Fig 2. A. Planned incision for tight axillary region release. B. Appearance of axilla following release and skin grafting.", 450, OT822),
 ("O24_T1", "P8-24", "T1", "Tech Fig 1. A. Scar band across axilla. B. Z-plasty in series. C. Final appearance of Z-plasty in series following closure.", 450, OT824),
 ("O24_T2", "P8-24", "T2", "Tech Fig 2. A. Flaps elevated. B,C. Transposition of flaps. D. Closure.", 450, OT824),
 ("O24_T3", "P8-24", "T3", "Tech Fig 3. A,B. Dorsal hand burn. C. Following release. D. Following release and pinning of MCPs.", 450, OT824),
 ("O24_T4", "P8-24", "T4", "Tech Fig 4. A. Resurfaced with thick split graft. B. Dressed with dorsal block splint.", 450, OT824),
 ("O25_T1", "P8-25", "T1", "Tech Fig 1. A. Planned incision. B. Lid released with medial and lateral extensions. C. Post auricular donor site. D. Graft placed and stented.", 450, OT825),
 ("O26_T1", "P8-26", "T1", "Tech Fig 1. Incision for neck flexion contracture release, anterior view (A) and lateral view (B). C. Appearance of neck following release and grafting.", 450, OT826),
 ("O27_1", "P8-27", "1", "Figure 1. Incision design for breast release along inframammary fold.", 350, OT827),
 ("O27_T1", "P8-27", "T1", "Tech Fig 1. Appearance of breasts following release and grafting&mdash;inframammary and intermammary definition apparent, anterior view (A) and lateral view (B).", 450, OT827),
 ("O32_T1", "P8-32", "T1", "Tech Fig 1. A subcision cannula is tunneled anterograde, from proximal to distal, to decrease risk of avulsing nerve branches.", 400, OT832)]
for _key, _chp, _n, _cap, _w, _tg in _OTS:
    _k(_key, "a", f"Operative Techniques {_cap}", f"OpTech_ch{_chp}_fig{_n}.png", _w, [_tg])

# ---------------- generated diagrams (tier 3: no textbook figure shows these facts), each with the source passage whose words it draws
S_PK = ("Hence, adults with burns over 15% TBSA and children with burns exceeding 10% TBSA should be resuscitated with fluids. As there is increased vascular permeability for the first 12 to 24 hours, colloids should not be administered initially because they can increase the oncotic pressure in the interstitial compartment. "
        "In accordance with this formula, Ringer lactate solution is administered at 4 mL/kg body weight/TBSA burn in the first 24 hours following the burn. Half of this solution is delivered in the first 8 hours, and the remaining half is given over the next 16 hours. We should aim for a urinary output of 0.5 to 1 mL/kg body weight/hour." + G)
S_CO = ("CO binds to hemoglobin 240 times more strongly than oxygen. In CO poisoning, PaO2 remains normal because dissolved oxygen in plasma is unaffected. In CO poisoning, standard pulse oximeters are of little use. Instead, blood gas analyzers utilizing CO-oximetry or pulse CO-oximeters are used. "
        "Carboxyhemoglobin dissociates more rapidly (40 min half-life) in a patient breathing 100% oxygen compared to normal air (250 min half-life). Cyanide toxicity is treated by hydroxocobalamin and sodium thiosulphate. We must consider cyanide toxicity when there is lactic acidosis nonresponsive to oxygen therapy." + G)
S_HM = ("Severe burns are characterized by a hypermetabolic state in which energy expenditure is 2.5 to 3.5 times that of nonburn controls. These changes do not stop after the wounds have healed and may persist up to 3 years after the burns. Early excision and closure is the most important method used to treat hypermetabolic response. "
        "There is a 40% decrease in the metabolic rate for patients who have total excision and cover within 3 days of burn compared to patients who are treated similarly 1 week later. Propranolol is a nonselective &beta;-antagonist that decreases the heart rate, cardiac work, resting energy expenditure, and thermogenesis. "
        "Oxandrolone given at the dose of 0.1 mg/kg every 12 hours maintained LBM, improved hepatic protein synthesis, and shortened the length of acute hospital stay. Enteral nutrition is recommended over parenteral nourishment because it avoids bacterial translocation, promotes enteric blood flow, nourishes the normal gut bacterial flora, and prevents Clostridium difficile colonization. "
        "Therefore, the protein intake should be increased to around 2 g/kg body weight/day." + G)
S_CUR = "The Curreri formula is used to calculate caloric needs: 25 kCal/kg/day + 40 kCal/%TBSA/day." + I
S_FBa = ("The mainstay of treatment for frostbite injuries is rapid rewarming by submersion of the affected body part in a water bath maintained at a constant temperature of 104 to 108 &deg;F (40 to 42 &deg;C). "
         "Ibuprofen provides antiprostaglandin activity to limit the potential for secondary mediator damage. Traditionally, early and aggressive debridement and amputation are avoided." + I)
S_FBg = ("The State of Alaska has suggested rapid rewarming of the affected part with water bath at 37&deg;C to 39&deg;C for 30 minutes. Thrombolytics have been shown to improve salvage if used within the first 24 hours after injury. If there is gangrene of a part of the body, delayed amputation should be done." + G)
_s("S_PK", "g", S_PK, "should be resuscitated with fluids. As there is increased"); _s("S_CO", "g", S_CO, "more strongly than oxygen. In CO poisoning")
_s("S_HM", "g", S_HM, "after the burns. Early excision and closure"); _s("S_CUR", "a", S_CUR, "The Curreri formula is used to calculate caloric needs")
_s("S_FBa", "a", S_FBa, "(40 to 42 &deg;C). Ibuprofen provides"); _s("S_FBg", "g", S_FBg, "for 30 minutes. Thrombolytics have been shown")
for _key, _file, _src, _cap, _w in [
    ("GPK", "Gen_ch019_parkland.png", "Grabb Ch. 19", "Burn resuscitation with the Parkland formula.", 500),
    ("GCO", "Gen_ch019_co_cyanide.png", "Grabb Ch. 19", "Carbon monoxide and cyanide after smoke inhalation.", 500),
    ("GHM", "Gen_ch019_hypermetabolism.png", "Grabb Ch. 19 and the ASPS in-service rationale", "Burn hypermetabolism and nutrition.", 500),
    ("GFB", "Gen_ch019_frostbite.png", "the ASPS in-service rationale and Grabb Ch. 19", "Frostbite treatment.", 500)]:
    _k(_key, "a", f"Diagram (generated from {_src}). {_cap}", _file, _w, [GENT])

# ---------------- assignments: every chapter note, most relevant first
_ZONE = ["G191", "M542", "N21_1", "R3", "N18_8", "GR1", "TJ211", "P1", "N18_1", "N18_6"]
_DEPTH = ["T192", "G181", "N21_5", "P5", "N18_8", "TN183", "TPE1", "N18_1", "P1"]
_ESCH = ["G192", "N18_9", "N19_1", "N21_6", "GR6", "M543", "G183", "N21_7"]
_RES = ["GPK", "S_PK", "TJ212", "TN185", "TN213", "TPE3"]
_TOP = ["N18_13", "TJ215"]
_CO = ["GCO", "S_CO", "TN184"]
_HM = ["GHM", "S_HM", "S_CUR", "TN188", "TN189"]
_CHEM = ["GR30", "T182", "TM551", "TGR571"]
_ELEC = ["G184", "N18_4", "GR28", "N18_5", "TN181", "TN182"]
_COLD = ["GFB", "S_FBa", "S_FBg", "TM561"]
_FAT = ["O32_T1", "GR25"]
_MARJ = ["O50_3", "O50_T8", "O50_T9"]
ASSIGN = {
 # fat grafting of burn scars
 "c8gAsV1M7K": _FAT, "2KhHgXNsdO": _FAT, "SCxTpTklgB": _FAT, "PidqoMyW6o": _FAT,
 # Jackson zones, hypermetabolism, burn shock
 "x7LNtJYykl": _ZONE, "EE3wVuqKiE": ["G191", "TJ211", "GR1", "M542", "N21_1", "R3", "N18_8"],
 "sXTu8DojBH": ["GHM", "S_HM", "TN188"], "UNXeDryi8j": ["GPK", "S_PK", "TPE3", "TJ212", "GR1"],
 # size
 "fyw7HkVF8D": ["J212", "M541", "N21_4", "P2", "R1", "G182", "N21_2"], "fT1CuEvRka": ["N18_11", "R2", "G182", "N21_3", "M541", "R1", "N21_2"],
 "a2RlJ3IJi1": ["N21_4", "M541", "J212"], "T4d0qcF0bn": ["N18_3", "N21_5", "T192", "G181", "P5", "TN183", "TPE1", "M541"],
 # depth
 "7LLBwSdG57": ["T192", "GR2", "N20_2", "N20_3", "GR5", "O49_2", "G181", "TN183", "TPE1", "N21_5", "P5", "GR11"],
 "F8DZYmBtQ0": ["T192", "GR4", "G181", "N18_8", "N21_5", "P5", "GR3", "GR5", "N18_2", "TN183", "TPE1", "N18_1", "P1"],
 # mortality, referral, antibiotics
 "UW6mH3UxC3": ["J211", "P6"], "IMf4VnMxvG": ["N18_7", "N21_2", "T191", "T181", "TN215", "TPE2"], "bAdWr4NhlZ": ["N18_18", "TPE5"],
 # resuscitation
 "zDECMLaJVh": _RES + ["TN212"], "p0jjNIczzx": _RES, "OAsKb5UaM0": _RES, "AqIMnmk6QJ": _RES + ["TN211"], "qciNAe8ihG": _RES,
 "r/z9gBAaXY": _RES, "JtO26auddt": ["GPK", "S_PK", "N18_4", "TN213", "TPE3"], "2G3ESUpztA": ["N18_11", "GPK", "S_PK", "TN213"],
 # topical agents and infection
 "mtmSWTDKDj": _TOP, "n2+AXWPe3q": _TOP, "/fLWrwmE56": ["GR10", "N18_13", "TJ215"], "CAVGoMBfWp": _TOP, "5/AW7th+c7": _TOP, "a7L4TzVQiT": _TOP,
 "vH3WPv4Rg2": ["N18_18", "TPE5", "T193", "TN216", "TJ216"],
 # escharotomy and fasciotomy
 "Qid7h8ioTw": _ESCH, "iU1AqjWNEC": ["N21_7", "G192", "N18_9", "N19_1", "M543"], "R4rjyPYr/q": ["N19_10", "N18_10", "G183", "GR29", "N18_9", "N19_1"],
 "0/pk2krB57": ["GR6", "N19_1", "N18_9", "G192", "N21_6"],
 # inhalation, CO, cyanide
 "oy4E0o4tXk": ["P6", "TN214", "TN211"], "CwSENnjQxS": _CO, "wDUBvoJ+sf": _CO, "gDMl1L2j3b": _CO, "d2CjALXsdX": ["GCO", "S_CO"],
 # nutrition and hypermetabolism
 "+XYzUI3A6p": ["N21_9", "GHM", "S_HM"], "5418SOZPjJ": ["GHM", "S_HM", "S_CUR", "TN189"], "kL1Dz/RQds": ["GHM", "S_HM", "TN189"],
 "DKVcVIICxA": ["GHM", "S_HM", "TN188"], "2tF08Z3qsB": ["GHM", "S_HM"], "hvn+AAy5Et": ["GHM", "S_HM"],
 # excision and grafting
 "a0mfBqzDBC": ["N18_14", "O49_T1", "GR12", "GR7", "N18_15", "TJ214"], "y2l6UK03+v": ["GR14", "TJ214", "O49_T1"],
 "kIWV9K7yCC": ["NV117_5", "O49_T2", "GR13", "N21_8", "N18_15", "TJ213", "TN186"], "nJiRX0Affb": ["NV117_9", "O50_7", "TJ213", "TN187"],
 "jQxeuGnkZs": ["O26_T1", "N20_6", "N20_10", "GR12"],
 "jkK2qqJfyG": ["GR8", "GR9", "N19_2", "GR20", "O24_T3", "O24_T4", "N19_3", "N19_4", "GR33", "TN191"],
 "uYNbFDxiky": ["N20_6", "GR32", "GR26", "O22_T2", "O24_T1", "O24_T2", "GR27", "TN192", "TM571"],
 # chemical
 "k24VyMJFPW": _CHEM, "8W69+CO6I4": _CHEM, "n1eFDo3+eN": ["GR31"] + _CHEM, "qccoO1k7jQ": _CHEM, "hJTBwOdk/+": _CHEM,
 # electrical and compartment syndrome
 "KOg7iFbiyk": _ELEC + ["T191", "N18_6"], "duC3Sadas+": _ELEC, "Npu6/SaZLp": ["N18_5", "G184", "N18_10", "GR28"], "h6F5ESlHUe": _ELEC,
 "SWEOn5jd1t": ["N18_10", "N19_10", "GR29", "G184"], "LaNRHqpuG7": ["N19_10", "N18_10"],
 # cold injury
 "i8rwF9CdUF": _COLD, "vcnVISZJq/": _COLD, "RBm+s2hx+3": _COLD,
 # reconstruction
 "vdyssfpvQ9": ["N19_9", "TM571", "GR18"],
 "REXFbdvGm9": ["N18_19", "N20_7", "GR34", "TN202", "TN201"],
 "/4yPY4VMw2": ["N20_9", "N20_8", "N20_10", "O26_T1", "M571", "TN202"],
 "QQ9N+FC0H3": ["GR17", "GR18", "M571", "N19_3", "N19_4", "N19_5", "N19_6", "GR21", "GR22", "GR24", "O50_2", "O50_T1", "O50_T2", "O50_4", "O50_T4", "O24_T1",
                "N20_8", "O27_1", "O27_T1", "M572", "TN191", "TM571", "TM572"],
 "XY6YBSY7ra": ["N20_15", "O25_T1", "TN202"],
 "V0j3UeRpaO": ["GR23", "GR27", "N20_5", "GR15", "GR16", "GR29", "O50_T7", "N19_7", "N19_11", "GR22", "GR24", "O50_1", "GR17", "TM571", "TM572"],
 "rOp7zQ/RTH": ["N20_17", "N20_16", "O50_T6", "M572"],
 "mif1DZAOQO": ["N20_21", "N20_20", "N20_19", "O22_T1", "TN202"],
 "ghCuwDlpsP": ["N18_17", "GR14", "O50_T5", "O50_5", "N18_19", "TJ213", "TN187", "TN201"],
 # notes of other chapters that the scope's figures show best (additive)
 "0FxoLifkOL": _MARJ, "7ibSpLUokJ": _MARJ, "Qmg35xZkm/": _MARJ, "JSzad>DTw5": ["O50_4"],
}
figrun.apply(19, NEW, UPD, K, ASSIGN)

FIGSCOPE = ["grabb 19", "grabb 18", "janis 21", "michigan 54", "michigan 55", "michigan 56", "michigan 57", "neligan V4-18", "neligan V4-19", "neligan V4-20", "neligan V4-21",
            "greens 57", "review_prs 23", "prs_essentials 24", "optech P7-49", "optech P7-50", "optech P8-22", "optech P8-24", "optech P8-25", "optech P8-26", "optech P8-27", "optech P8-31", "optech P8-32"]
TBLSCOPE = list(FIGSCOPE)
FIGSKIP = {
 "neligan5_4:V4-18:18.12": "digital burn-charting software screenshots (3D body mesh with painted burn areas); a charting tool, no sign, threshold or classification",
 "neligan5_4:V4-18:18.16": "powered dermatome and a harvested thin autograft; an instrument photograph",
 "neligan5_4:V4-19:19.8": "single case of index pollicization for a scarred burned hand, before and after with fixation radiograph; no card tests post-burn thumb reconstruction",
 "neligan5_4:V4-20:20.1": "child's facial scald healed under collagen sheets, series of result photographs; no sign or step a card tests",
 "neligan5_4:V4-20:20.12": "large ear keloids before and after excision; a result, no burn card topic",
 "neligan5_4:V4-20:20.14": "upper third ear deformity reconstructed with postauricular skin and costal cartilage; a single result, no card tests burned-ear reconstruction",
 "neligan5_4:V4-20:20.18": "blocked nostril before and after release; a single result, no card tests nostril stenosis",
 "neligan5_4:V4-21:21.10": "Itch Man pictogram scale for children; a rating aid, no threshold or treatment",
 "greens8:57:57.19": "nail-fold deformity reconstructed with local flaps; no card tests the burned nail fold",
 "optech3:P7-49:1": "lower-extremity full-thickness necrosis from soft tissue infection, not a burn; no card topic",
 "optech3:P7-49:3": "Watson and Weck knives, dermatome guards and mesher; instrument photographs",
 "optech3:P7-49:4": "VAC dressing in place over a graft; a dressing photograph",
 "optech3:P7-49:5": "graft pink and adherent six days after grafting; a result photograph",
 "optech3:P7-50:T3": "Aesculap dermatome and its width and thickness settings; an instrument photograph",
 "optech3:P7-50:6": "case outcomes at follow-up of the chapter's patients; results only",
 "optech3:P8-31:T1": "pulsed dye laser console and handpiece with the authors' first-session settings; equipment photograph",
 "optech3:P8-31:T2": "fractional CO2 laser console and handpiece with the authors' settings; equipment photograph",
 "optech3:P8-32:T2": "tubing attached to the LipiVage harvester; equipment photograph",
 "optech3:P8-32:T3": "lipoaspirate injected into a Puregraft bag; equipment photograph",
}
TBLSKIP = {"neligan5_4:V4-21:tbl21.7": "Toronto pediatric itch scale: behavioural descriptions of itch scores 0 to 3; no threshold or treatment, and no card tests pruritus"}
NOTES += [
 "2026-10-21 figure rerun (Card Instructions v15, U.9) with the full proposed scope plus Grabb ch18: every one of the 77 chapter notes now carries at least one image; no Text or Extra was changed and no card was added.",
 "Table corrected on two Oct cards (resource field only, re-typed from the page): Grabb Table 19.2 on 7LLBwSdG57 and F8DZYmBtQ0. The Oct version had reworded the head row (Thickness / Structures involved / Characteristics / Prognosis without surgery) and every cell (e.g. 'Superficial, first degree', 'Heals without scarring in 1 to 2 weeks'); the book's head row and cells are restored. No value changed.",
 "Grabb ch18 (Thermal, Chemical, and Electrical Injuries) has no cards of its own; its Figures 18.1 to 18.4 and Tables 18.1, 18.2 were added to this scope and placed on these cards.",
 "Generated diagrams (tag Generated.Figure::Burns), each drawn only from the source passage now on the same note: Parkland resuscitation (Grabb), CO and cyanide (Grabb), hypermetabolism and nutrition (Grabb plus the in-service Curreri rationale), frostbite (in-service rationale plus Grabb, both rewarming temperatures shown). The passage was appended to the note's resource field where the note did not already hold it.",
 "Figures of the scope placed on notes of other chapters because they show those notes' facts: Operative Techniques P7-50 Figure 3 and Tech Figs 8 and 9 (Marjolin ulcer of the heel) on 0FxoLifkOL, 7ibSpLUokJ, Qmg35xZkm/; Operative Techniques P7-50 Figure 4 (Z-plasty angle 60 degrees) on JSzad>DTw5.",
 "Figures reused from the collection by file name (not in this package): Neligan V1 Figures 17.5 and 17.9, Grabb Figures 19.1 and 19.2.",
 "Not in the figure index, so outside the gate, and not placed: Neligan V4 Figure 20.4 (facial firecracker burns under collagen sheets) and Algorithms 20.2 to 20.4 (burn wound dressings, enzymatic debriding agents); Operative Techniques P8-22 unnumbered photographs on p6558 were taken into Tech Fig 1 (panels A, B).",
 "Neligan V4 Table 18.2 (thresholds for electrical current effects) is missing from the table index; it was typed and placed on the electrical cards all the same.",
 "Marjolin ulcer has no card in this chapter; the scope's Marjolin figures sit on the chapter 17 Marjolin cards. A gap-fill update run could add burn-scar malignancy, axillary contracture types, laser treatment of burn scars and pruritus cards for this chapter.",
 "Discrepancies seen in the tables, recorded and not changed: sepsis temperature trigger under 36 degrees C (Grabb Table 19.3) versus under 36.5 degrees C (Neligan Table 21.6); phenol decontamination with polyethylene glycol (Grabb Table 18.2, Michigan text, card hJTBwOdk/+) versus 'cover with oil, no alcohol' (Green's Table 57.1); hydrofluoric acid 'liquefactive necrosis' (Grabb Table 18.2) versus 'liquefaction and decalcification' (Michigan Table 55-1); Janis Table 21.5 lists mafenide's target as gram-positive; Grabb Table 18.1 refers for any burn over 10% TBSA while Grabb Table 19.1 refers partial thickness 10% TBSA or more.",
 "Book misprints copied as printed: Grabb Table 19.1 label 'Electrical Injuries (Low voltage)' (the parenthesis spills from the next page); Neligan V4 Table 21.5 'signed facial hairs'; Neligan V4 Table 18.1 '1015 hertz' (10 to the 15th, superscript lost); Operative Techniques P7-50 Figure 1 'produnda'; Neligan V4 Figure 19.1 'escharatomy'; Michigan Table 55-1 'Phosphorous'; Green's Table 57.1 'Sodium hypochloride'.",
 "Netter: no plates added; burns have no single anatomic region, and the escharotomy and fasciotomy cards carry the books' own incision drawings.",
]
