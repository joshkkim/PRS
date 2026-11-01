# toxicity
_N("In local anesthetic toxicity, {{c1::hypercarbia}} lowers the seizure threshold, so 100% oxygen is given.", ["J123", "G111"],
   g="Oxygenation should begin with 100% O2 as hypercarbia can worsen CNS toxicity. Hypercarbia lowers seizure threshold and therefore increased ventilation may terminate seizures via reversal of the lowered threshold." + G,
   j="Airway management: Hyperventilate with 100% oxygen to prevent detrimental effects of hypoxia, hypercarbia, and acidosis that may potentiate toxicity" + J)
_N("Overventilation during treatment of local anesthetic toxicity risks a {{c1::respiratory alkalosis}}, which increases morbidity.", ["G111", "J123"],
   g="However, it is important to avoid over hyperventilation as this may cause a respiratory alkalosis, which has also been demonstrated to increase morbidity." + G)
_N("The first-line agent for seizures from local anesthetic toxicity is diazepam at {{c1::0.1}} mg/kg.", ["G111", "J123"], x="benzodiazepines: cardiac stable",
   g="The first line of treatment in LAST seizures remains benzodiazepines as they are cardiac stable. Diazepam (0.1 mg/kg) is often the first-line agent." + G,
   m="Seizure control: Administer diazepam 0.1 mg/kg IV, thiopental 2 mg/kg IV, propofol 1 mg/kg IV, or succinylcholine 0.1 to 0.2 mg/kg IVP followed by intubation." + M)
_N("Propofol for seizures from local anesthetic toxicity is limited to {{c1::small}} doses, because large doses depress the cardiovascular system.", ["G111", "J123"],
   x="propofol is not a substitute for lipid emulsion in cardiac arrest",
   g="Propofol should be limited to small doses to treat seizures as large doses are associated with cardiovascular depression and compromise." + G,
   a="Isolated neurologic events (seizures) can be treated with benzodiazepines (midazolam, valium, or ativan) or propofol. Propofol should NOT be used as a lipid substitute for cardiac arrest." + NL1)
_N("Arrhythmias from local anesthetic toxicity are managed by ACLS, except that {{c1::lidocaine}} is not given.", ["G111", "J123"], x="epinephrine dose reduced to 1 mcg/kg",
   m="Manage arrhythmias according to ACLS protocols, except that additional lidocaine should not be administered." + M,
   a="Manage cardiac arrhythmias as per ACLS (Advanced Cardiac Life Support) protocol but do not use lidocaine. Epinephrine dose is reduced to 1 mcg/kg." + NL1)
_N("Cardiovascular collapse from local anesthetic toxicity that does not respond to treatment may need {{c1::cardiopulmonary bypass}}.", ["G111", "J123"],
   g="In severe cardiovascular collapse that is unresponsive, cardiopulmonary bypass may be initiated." + G,
   m="Alert the nearest facility having cardiopulmonary bypass capabilities." + M)
_N("Lipid emulsion treats local anesthetic toxicity by {{c1::sequestering}} the drug away from the heart and brain and by a positive inotropic effect.", ["G111", "J123"],
   g="First, lipid emulsion sequesters local anesthetic agents from organs such as the heart and brain and shuttles it to end organs such as skeletal muscle and the liver where it is metabolized. This functions to lower the CNS and CVS toxicities and promote clearance of the anesthetic agents. Additionally, lipid emulsion therapy directly stimulates cardiac output with positive ionotropic and pressor effects, helping to counteract the CVS toxicities while providing postconditioning myocardial protection." + G,
   a="Intravenous (IV) infusion of Intralipid, an emulsified fat, may be successful in ameliorating cardiotoxicity associated with local anesthetics by acting as a &ldquo;sink&rdquo;." + NL6)
_N("Cocaine causes vasoconstriction by blocking the reuptake of {{c1::norepinephrine}}.", ["J122", "TM103"], x="also hypertension and cardiac arrhythmias",
   m="Cocaine differs from other LAs in that it blocks the reuptake of norepinephrine, resulting in vasoconstriction, hypertension, and cardiac arrhythmias." + M)
_N("The maximum dose of topical cocaine is {{c1::1.5}} mg/kg.", ["O259", "J122"], x="[REVIEW OF PRS: 1.5 mg/kg; MICHIGAN: 2 to 3 mg/kg]<br>over 4% concentration not recommended",
   m="The safe maximum dosage is reported to be 2 to 3 mg/kg. Concentrations greater than 4% are generally not recommended due to difficulty in controlling dosage and increased risk of toxicity." + M,
   a="4% topical cocaine: commonly used earlier for nasal surgery (e.g., rhinoplasty, septoplasty) because of rapid mucosal absorption and subsequent onset of action. Maximum dosage: 1.5 mg/kg." + RV + "<br>Max cocaine dose 1.5 mg/kg" + H)
_N("Methemoglobinemia gives arterial blood a {{c1::chocolate-brown}} color.", ["GMET"], m=S_MET)
# epinephrine
_N("Epinephrine-containing local anesthetic is avoided in skin flaps with {{c1::limited perfusion}}, such as delayed flaps.", ["GEPI"],
   j="Do not use in any skin flap with limited perfusion" + J, m="Do not use on any skin flap with limited perfusion (e.g., delayed flaps).<br>" + S_EPI)
_N("With epinephrine, {{c1::monoamine oxidase inhibitors}} may cause a hypertensive crisis and {{c2::beta blockers}} a hypertension-bradycardia crisis.", ["GEPI"],
   j="Monoamine oxidase (MAO) inhibitors may cause a hypertensive crisis when epinephrine is used because a pool of available endogenous catecholamines is created. Beta-adrenergic blocking agents have been reported to cause a serious hypertension-bradycardia crisis in rare instances because of interaction with epinephrine" + J,
   m=S_EPI)
_N("When epinephrine is used in a digit, a {{c1::circumferential}} block is avoided.", ["M104", "M105", "G114"], x="block at the metacarpal heads rather than the digit<br>dilute solutions, 1:200,000 or less",
   j="Recommendations for epinephrine use in digits: Use dilute solutions such as 1:200,000 or less. Do not perform a circumferential block of the digits. Block preferentially at the level of the metacarpal heads rather than the digit" + J)
_N("Besides phentolamine, topical {{c1::nitroglycerin}} ointment reverses epinephrine-induced digital vasoconstriction.", ["M104", "G114"],
   j="Phentolamine injection (1 mg/mL) decreases the duration of, and reliably reverses, epinephrine-induced vasoconstriction. Nitroglycerin ointment is also useful" + J)
# face and ear blocks
_N("The auriculotemporal and superficial temporal nerves are blocked just {{c1::anterior to the tragus}}.", ["G113", "G112"],
   g="Blockade of the auriculotemporal and superficial temporal nerves may be accomplished just anterior to the tragus." + G)
_N("A nerve block avoids the tissue {{c1::distortion}} of infiltration, which helps align the vermilion border in a lip laceration.", ["G112", "M107"],
   g="Infiltrative anesthesia typically results in deformation of the tissues secondary to volume effects from the infiltrated solution. For example, in lip laceration repairs, correct alignment of essential anatomic structure such as the vermillion border may be more difficult if the tissues are expanded with local anesthetic." + G,
   a="Regional nerve block advantages: avoids tissue distortion from anesthetic infiltration; reduces the amount of anesthetic required for effect" + RV)
_N("The infraorbital nerve supplies the lower eyelid, nasal sidewall and ala, {{c1::upper lip}}, and medial cheek.", ["M107", "G112"],
   m="The infraorbital nerve innervates the ipsilateral lower eyelid, nasal sidewall and ala, upper lip, and medial cheek." + M)
_N("The mental foramen lies about {{c1::2.5}} cm from the midline, midway along the height of the mandible.", ["M107", "G112"], x="just medial to the midpupillary line<br>mental nerve: lower lip and chin",
   m="The mental foramen is located approximately 2.5 cm lateral to the midline just medial to the mid-pupillary line and midway along the height of the mandible." + M)
# hand and wrist blocks
_N("A single subcutaneous injection at the {{c1::A1 pulley}} can block both digital nerves of a finger.", ["G114", "M105", "T113"], x="dorsal infiltration is sometimes also needed",
   g="A single injection may be used at the level of the A1 pulley of the hand to simultaneously anesthetize both nerves and possibly the common digital nerves of multiple fingers. Occasionally, a dorsal infiltration will also be required to provide dorsal coverage." + G)
_N("In the digits, the digital nerve lies {{c1::volar::volar/dorsal}} to the digital artery.", ["M105", "M104"],
   m="The digital arteries and nerves change orientation when entering the digits, with the nerve coming to lie volar to the artery in the digits." + M)
_N("A flexor sheath digital block works with one injection but fails when the {{c1::sheath is violated}}.", ["M106"], x="example: distal amputation",
   m="This technique reliably results in digital anesthesia with one injection, but is not very effective in cases of sheath violation, such as distal amputation." + M)
_N("At the wrist, the median nerve lies just {{c1::radial::radial/ulnar}} to or beneath the palmaris longus tendon.", ["M101", "G114", "T113"],
   x="[GRABB: puncture just ulnar to the palmaris longus; MICHIGAN: inject between the palmaris longus and FCR]<br>no palmaris longus: inject on the ulnar side of the FCR",
   g="The puncture is traditionally made just ulnar to the palmaris longus tendon as the median nerve normally rests radial or just beneath this tendon." + G,
   m="The median nerve lies between the palmaris longus (PL) and flexor carpi radialis (FCR). If there is no PL (in 15% of hands), inject on the ulnar side of the FCR." + M)
_N("Paresthesia on needle puncture before a median nerve block signals {{c1::intraneural}} placement, so the needle is withdrawn and redirected.", ["M101", "G114"],
   g="If the patient reports paresthesia upon puncture but prior to injection, the needle should be removed and reinserted more ulnarly as the paresthesia likely indicates intraneural positioning." + G)
_N("The dorsal cutaneous branch of the ulnar nerve is blocked by {{c1::subcutaneous}} infiltration from the ulnar wrist to the mid-dorsum.", ["M102", "G114", "T113"],
   m="Injection is performed by introducing the needle ulnar and dorsal to the FCU. The dorsal cutaneous nerve is blocked by subcutaneous infiltration extending from the injection site to the mid-dorsum of the wrist." + M)
_N("Aspiration before a radial sensory nerve block at the radial styloid avoids injection into the {{c1::cephalic vein}}.", ["M103", "G114"],
   g="The sensory branch of the radial nerve may be anesthetized via injection of local anesthetic around the radial styloid. Again, it is important to aspirate prior to injection as the cephalic vein may be located in close proximity." + G)
_N("An intercostal block injects 3 to 5 mL {{c1::inferior::superior/inferior}} to each rib at the midaxillary line.", ["M108"], x="complications: intravascular injection, pneumothorax",
   m="After negative aspiration of blood, injection of 3 to 5 mL of the LA is performed inferior to each rib in the mid-axillary line. Complications include intravascular injection and pneumothorax." + M)
