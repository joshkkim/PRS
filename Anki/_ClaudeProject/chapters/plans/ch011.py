import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Grabb ch11", "Michigan ch10 Local Anesthetics", "Janis ch12 Anesthesia", "ISE Local anesthetic deck (2010-2024)", "Hoppe in-service review: Anesthesia"]
G = " [Grabb Ch. 11]"; J = " [Janis Ch. 12]"; M = " [Michigan Ch. 10]"; I = " [ASPS in-service rationale]"; H = " [Hoppe in-service review]"
XT = dict(j=upd.tag("janis", 12), m=upd.tag("michigan", 10))
BR = "!!PSU::Board.Recall::Anesthesia"
def fig(n, cap, w=450): return f'Figure {n}. {cap}<br><img src="GrabbSmith9_ch11_fig{n}.png" style="width: {w}px;">'
F1 = fig("11.1", "American Society of Regional Anesthesia and Pain Medicine lipid emulsion protocol for local anesthetic toxicity.", 480)
F2 = fig("11.2", "Location of nerves for minor nerve blocks of the face.", 420)
F3 = fig("11.3", "The ear, its sensory nerves, and cutaneous dermatomes.", 450)
F4 = fig("11.4", "Location of nerves in the hand and wrist and where to perform blocks. A, digital nerves at the A1 pulley. B, median and ulnar nerves at the wrist. C, radial sensory nerve at the radial styloid.", 600)
T1 = ('<b>Table 11.1. Weight-based dosage and duration of local anesthetics.</b><br><table border="1" cellpadding="3" style="border-collapse:collapse;"><tr><th>Anesthetic</th><th>Plain max dose</th><th>Plain duration, min</th><th>With epinephrine max dose</th><th>With epinephrine duration, min</th></tr>'
      '<tr><td>Bupivacaine</td><td>2 mg/kg</td><td>120-240</td><td>3 mg/kg</td><td>180-420</td></tr>'
      '<tr><td>Levobupivacaine</td><td>2 mg/kg</td><td>120-240</td><td>3 mg/kg</td><td>180-420</td></tr>'
      '<tr><td>Lidocaine</td><td>5 mg/kg</td><td>30-60</td><td>7 mg/kg</td><td>120-360</td></tr>'
      '<tr><td>Mepivacaine</td><td>5 mg/kg</td><td>45-90</td><td>7 mg/kg</td><td>120-360</td></tr>'
      '<tr><td>Ropivacaine</td><td>3 mg/kg</td><td>120-240</td><td>3 mg/kg</td><td>180-420</td></tr>'
      '<tr><td>Prilocaine</td><td>8 mg/kg</td><td>30-90</td><td>8 mg/kg</td><td>210-360</td></tr></table>' + G)
TS = ('<b>Table 10-1. Sequence of anesthesia based on nerve fiber physiology.</b><br><table border="1" cellpadding="3" style="border-collapse:collapse;"><tr><th>Order</th><th>Function lost</th><th>Fibers</th></tr>'
      '<tr><td>1st</td><td>Vasodilation</td><td>B</td></tr><tr><td>2nd</td><td>Pain and temperature</td><td>C and A-delta</td></tr>'
      '<tr><td>3rd</td><td>Light touch and pressure</td><td>A-beta</td></tr><tr><td>4th</td><td>Motor and proprioception</td><td>A-alpha and A-gamma</td></tr></table>' + M)
TA = ('<b>Table 12.1. ASA physical status classification.</b><br><table border="1" cellpadding="3" style="border-collapse:collapse;"><tr><th>Class</th><th>Description</th></tr>'
      '<tr><td>1</td><td>Normal, healthy patient</td></tr><tr><td>2</td><td>Mild systemic disease with no functional limitations</td></tr>'
      '<tr><td>3</td><td>Severe systemic disease with functional limitation</td></tr><tr><td>4</td><td>Severe systemic disease that is a constant threat to life</td></tr>'
      '<tr><td>5</td><td>Moribund patient not expected to survive without the operation</td></tr><tr><td>6</td><td>Brain-dead patient for organ retrieval</td></tr>'
      '<tr><td>E</td><td>Any class requiring emergency operation</td></tr></table>' + J)

NEW = [
# ---------------- pharmacology
dict(t="The potency of a local anesthetic is determined by its {{c1::lipid solubility}}.",
     g="The more lipophilic the drug, the more potent it is because it is better able to traverse the cell membrane to reach the intracellular targets."+G,
     m="Potency of an LA is determined by its lipid solubility. The aromatic ring determines the degree of lipid solubility."+M, tags=[BR]),
dict(t="The speed of onset of a local anesthetic is determined by its {{c1::pKa}}.", x="the closer the pKa is to body pH, the faster the onset",
     m="The pKa of LAs determines the rate of onset. The lower the pKa (closer to pH 7.4), the higher the concentration of nonionized LA at a given pH, and therefore, the faster the onset."+M,
     j="pKa determines the ratio of ionized to unionized local anesthetic. The closer the pKa is to the body pH, the faster the onset."+J, tags=[BR]),
dict(t="The duration of action of a local anesthetic increases with greater {{c1::protein binding}}.",
     m="LAs with higher affinity for protein binding remain bound to nerve membranes longer, increasing their duration of action."+M,
     a="Bupivacaine exhibits longer duration because of protein binding."+H, tags=[BR]),
dict(t="Only the {{c1::nonionized}} form of a local anesthetic crosses the nerve cell membrane.",
     g="The metabolically active form of local anesthetics occurs when the molecule is in its nonionic form. Acidic environments with low pH increase ionization, resulting in greater distributions of ionized molecules that are unable to pass the cell membrane and bind intracellular targets."+G,
     m="Only the nonionized form crosses the plasma membrane."+M),
dict(t="Local anesthetics work poorly in infected tissue because the {{c1::acidic}} environment shifts the drug toward its ionized form.",
     g="Acidic tissues such as those suffering from inflammation or infection will shift ionic equilibrium toward ionized forms, deactivating the local anesthetic and reducing effectiveness."+G,
     j="Infected tissues are acidic, have decreased amount of unionized local anesthetic, and are less effective."+J),
dict(t="Sodium bicarbonate speeds the onset of a local anesthetic by increasing the {{c1::nonionized}} fraction.",
     g="Coinjection of basic solutions such as sodium bicarbonate may help increase pH, shifting dissociation curves toward the nonionized form, helping to overcome tissue acidity."+G,
     j="Sodium bicarbonate: speeds onset of blockade. Increases percentage of unionized fraction of local anesthetic by reducing acidity."+J),
dict(t="Amide local anesthetics are metabolized in the {{c1::liver}}.", x="by cytochrome P450, so liver disease increases toxicity",
     g="Amino amides contain an amide linkage within the backbone and undergo metabolism enzymatically by cytochrome P450 within the liver."+G,
     j="Liver disease increases toxicity of amide-linked local anesthetics."+J),
dict(t="Ester local anesthetics are hydrolyzed in the plasma by {{c1::pseudocholinesterase}}.", x="also called plasma cholinesterase",
     g="The amino esters include cocaine, benzocaine, procaine, tetracaine, and chloroprocaine. These agents undergo hydrolysis via plasma cholinesterases, rapidly resulting in water-soluble metabolites that are excreted via the renal system."+G,
     m="Amino-esters: metabolized by circulating pseudocholinesterase, which causes shorter half-lives, except cocaine, which is metabolized by the liver."+M),
dict(t="Amide local anesthetics are recognized by the letter {{c1::i}} before the suffix caine in their names.",
     m="Amide LAs contain an “i” before the “-aine” in their names."+M, j="All amino-amides have the letter “i” in the prefix."+J),
dict(t="Allergy to ester local anesthetics is caused by the metabolite {{c1::para-aminobenzoic acid}}.", x="PABA",
     m="Breakdown product created by the action of serum pseudocholinesterases on the amino ester includes para-aminobenzoic acid (PABA), which is very antigenic."+M,
     j="Amino-esters more likely to cause allergic reaction because of their metabolism to PABA, a known antigen."+J,
     a="True allergic reactions to local anesthetics are rare. The most likely allergen is para-aminobenzoic acid (PABA)."+I, tags=[BR]),
dict(t="The preservative {{c1::methylparaben}} can cause allergic reactions to amide local anesthetics because it resembles PABA.",
     g="Allergies have been reported to preservatives added in the compounding process such as metabisulfite and methylparaben (para-aminobenzoic acid derivatives)."+G,
     j="Methylparaben (preservative in some esters and amides) resembles PABA and may cause allergic reaction."+J),
dict(t="A patient allergic to an ester local anesthetic may receive an {{c1::amide}} because the two classes do not cross-react.",
     j="Cross-sensitivity does not occur. Ester-allergic patients may receive amide local anesthetics."+J, m="There is no cross-reactivity between the amide and ester agents."+M),
dict(t="{{c1::Cocaine}} is the only local anesthetic that causes vasoconstriction.", x="all others vasodilate",
     m="All LAs cause vasodilation, except cocaine, which causes vasoconstriction."+M),
dict(t="Prilocaine causes methemoglobinemia through its metabolite {{c1::o-toluidine}}.",
     m="Prilocaine (Citanest): 40% less toxic acutely but its metabolite, o-toluidine, can cause methemoglobinemia."+M,
     j="Methemoglobinemia: liver metabolism of prilocaine forms orthotoluidine, which oxidates hemoglobin to methemoglobin."+J),
dict(t="Methemoglobinemia caused by a local anesthetic is treated with intravenous {{c1::methylene blue}}.", x="1 to 2 mg/kg of 1% solution over 5 minutes",
     m="Methemoglobinemia: administer 100% supplemental oxygen. Methylene blue 1% solution 1 to 2 mg/kg IV, administered slowly over 5 minutes."+M,
     a="The most appropriate next step in management is the administration of methylene blue as an antidote for methemoglobinemia. Local anesthetics can act as oxidizing agents for the ferrous form of iron."+I, tags=[BR]),
dict(t="{{c1::Bupivacaine}} is the most cardiotoxic of the commonly used local anesthetics.", x="binds sodium channels more strongly and dissociates more slowly",
     j="Bupivacaine (greatest cardiac toxicity): stronger binding affinity to and slower dissociation from sodium channels."+J,
     m="Bupivacaine and etidocaine have the greatest cardiac toxicity and can cause profound cardiovascular depression after accidental intravascular injection."+M, tags=[BR]),
dict(t="{{c1::Ropivacaine}} resembles bupivacaine in onset and duration but is less cardiotoxic.",
     m="Ropivacaine is similar to bupivacaine in onset and duration, but has a better safety profile in terms of cardiovascular toxicity."+M,
     j="Ropivacaine: long acting. Reduced central nervous system (CNS) and cardiac toxicity. Less motor blockade."+J),
# ---------------- nerve fibers
dict(t="Sensitivity of a nerve fiber to local anesthetic is {{c1::inversely}} related to its diameter.",
     j="Sensitivity to local anesthetic blockade is inversely related to nerve fiber diameter."+J, m=TS),
dict(t="The last function lost during onset of a local anesthetic block is {{c1::motor function}}.", x="large A-alpha fibers",  m=TS,
     j="Sequence of local anesthetic blockade, block onset: B (vasodilation), C and A-delta (loss of pain and temperature), A-gamma (loss of proprioception), A-beta (loss of pressure sensation), A-alpha (loss of motor function)."+J),
# ---------------- dosing
dict(t="The maximum dose of plain lidocaine is {{c1::5}} mg/kg.", x="in-service rationales use 4.5 mg/kg", g=T1,
     m="Lidocaine maximum dose 5 mg/kg without epinephrine, 7 mg/kg with epinephrine (Table 10-4)."+M,
     a="The maximum dose of lidocaine without epinephrine is 4.5 mg/kg and with epinephrine is 7 mg/kg."+I, tags=[BR]),
dict(t="The maximum dose of lidocaine with epinephrine is {{c1::7}} mg/kg.", g=T1,
     m="Lidocaine maximum dose 5 mg/kg without epinephrine, 7 mg/kg with epinephrine (Table 10-4)."+M,
     a="The maximum dose of lidocaine with 1:100,000 epinephrine recommended for nontumescent injection is 7 mg/kg."+I, tags=[BR]),
dict(t="The maximum dose of plain bupivacaine is {{c1::2}} mg/kg.", x="[GRABB: 2 mg/kg; MICHIGAN: 2.5 mg/kg]", g=T1,
     m="Bupivacaine maximum dose 2.5 mg/kg without epinephrine, 3 mg/kg with epinephrine (Table 10-4)."+M,
     a="Bupivacaine may cause irreversible heart block at doses over 2.5 mg/kg."+H, tags=[BR]),
dict(t="The maximum dose of bupivacaine with epinephrine is {{c1::3}} mg/kg.", g=T1,
     a="The maximum dose of bupivacaine with epinephrine that can be given is 3 mg/kg; because the concentration of 0.25% bupivacaine is 2.5 mg/mL, only 12 mL of this solution could be administered to a 10-kg child."+I, tags=[BR]),
dict(t="A 1% local anesthetic solution contains {{c1::10}} mg/mL.", x="a 10 kg child may receive 7 mL of 1% lidocaine with epinephrine",
     g="For lidocaine with epinephrine, the maximum dosing is 7 mg/kg. Therefore, a patient weighing 10 kg can receive 70 mg of lidocaine. As a 1% solution is 10 mg/mL, the patient can receive 7 mL of 1% lidocaine with epinephrine as infiltrative anesthesia."+G,
     m="Lidocaine: 1% (10 mg/mL), 2% (20 mg/mL), and 0.5% (5 mg/mL). Bupivacaine: 0.5% (5 mg/mL) and 0.25% (2.5 mg/mL)."+M),
dict(t="Epinephrine 1:200,000 contains {{c1::5}} mcg/mL, and 1:100,000 contains {{c2::10}} mcg/mL.",
     m="Typical epinephrine concentrations in anesthetic solutions = 1:400,000 (2.5 μg/mL), 1:200,000 (5 μg/mL), 1:100,000 (10 μg/mL), and 1:50,000 (20 μg/mL)."+M,
     j="Most common concentrations 1:200,000 (5 μg/mL or 1 mg/200 mL) and 1:100,000 (10 μg/mL or 1 mg/100 mL)."+J),
# ---------------- epinephrine
dict(t="Epinephrine prolongs local anesthetic duration and lowers toxicity by {{c1::slowing systemic absorption}}.",
     g="Vasoconstrictors such as epinephrine cause decreased plasma distribution, leading to decreased clearance and increased durations of action. The addition of epinephrine in local anesthetics is traditionally used to prolong the duration of action while decreasing the toxicity secondary to decreased plasma levels."+G),
dict(t="Maximal vasoconstriction after lidocaine with epinephrine occurs about {{c1::25}} minutes after injection.", x="longer than the 7 to 10 minutes traditionally cited",
     a="This study demonstrated that the lowest cutaneous hemoglobin level in the epinephrine group was obtained 25.9 minutes after injection. This is considerably longer than the 7 to 10 minutes often cited in the literature. The authors recommend waiting 25 minutes after injection if optimal visualization is desired."+I,
     m="Wait 7 minutes after injection to allow epinephrine to take its hemostatic effect."+M, tags=[BR]),
dict(t="Local anesthetic with epinephrine is {{c1::safe}} for use in the fingers.", x="no digital gangrene reported with commercial lidocaine with epinephrine",
     g="Epinephrine is safe to use in the vicinity of end arteries with extremely low rates of complications noted with their use. Overall, the use of epinephrine in distal appendages anesthesia is safe and recommended."+G,
     j="Incidence of finger infarction with elective injection of low-dose epinephrine is remote and unlikely."+J,
     a="There have been no reported cases of digital gangrene after commercially available lidocaine with epinephrine was introduced in 1948, except for reports of inadvertent iatrogenic injection with 1:1000 epinephrine."+I, tags=[BR]),
dict(t="Persistent digital ischemia after epinephrine injection is reversed with the alpha blocker {{c1::phentolamine}}.",
     g="In situations where ischemia persists and is of concern, phentolamine or terbutaline are alpha antagonists that are used to reverse the ischemic effects. However, the need for this is rare."+G,
     j="Phentolamine injection (1 mg/mL) decreases the duration of, and reliably reverses, epinephrine-induced vasoconstriction."+J,
     m="Treat epinephrine-induced digital ischemia with phentolamine."+M,
     a="Local infiltration of phentolamine, an alpha-receptor blocker, is able to reverse the effects of epinephrine and salvage the digits."+I, tags=[BR]),
dict(t="A finger blanched by lidocaine with epinephrine or an autoinjector is first managed with {{c1::observation}}.", x="vasoconstriction resolves in about 90 minutes",
     g="The blanching of the finger in this clinical vignette should be observed as it usually will subside with time. The need to use phentolamine is extremely rare as the epinephrine will usually wear off on its own without the need for intervention."+G,
     a="There have been no documented cases of digital necrosis following injection, and observation is indicated in this case. The effect of epinephrine’s vasoconstriction lasts for approximately 90 minutes and will likely resolve on its own."+I, tags=[BR]),
# ---------------- toxicity
dict(t="Local anesthetic systemic toxicity affects the {{c1::central nervous}} system before the cardiovascular system.",
     m="The cardiovascular system is more resistant to the effects of LAs than the CNS."+M, j="Cardiovascular toxicity requires higher systemic levels than for CNS."+J),
dict(t="Early symptoms of lidocaine toxicity are {{c1::perioral numbness}}, {{c1::metallic taste}}, and {{c1::tinnitus}}.", x="bradycardia rather than tachycardia",
     a="Signs and symptoms of lidocaine toxicity include dizziness, agitation, lethargy, tinnitus, metallic taste, perioral paresthesia, slurred speech, euphoria, hypotension, and bradycardia. Tachycardia is not a sign of lidocaine toxicity."+I,
     g="This results in initial excitatory symptoms including visual changes, agitation, restlessness, confusion, tinnitus, muscle twitches, and paranoia. This may eventually progress to seizure activity."+G, tags=[BR]),
dict(t="Seizures from local anesthetic toxicity are treated first with a {{c1::benzodiazepine}}.",
     g="The first line of treatment in LAST seizures remains benzodiazepines as they are cardiac stable. Diazepam (0.1 mg/kg) is often the first-line agent. Propofol should be limited to small doses to treat seizures as large doses are associated with cardiovascular depression and compromise."+G,
     j="Seizure suppression: benzodiazepines (e.g., midazolam) are preferred."+J),
dict(t="The lipid emulsion bolus for local anesthetic toxicity is {{c1::1.5}} mL/kg of {{c2::20%}} emulsion.", x="100 mL if over 70 kg<br>[GRABB: over 2 to 3 minutes; MICHIGAN: over 1 minute]",
     g="The initial dosing is a 100 mL bolus of 20% lipid emulsion if the patient weighs more than 70 kg. An infusion should then begin at 200 to 250 mL over 15 to 20 minutes."+G+"<br>"+F1,
     m="Consider treatment with lipid emulsion. Bolus 1.5 mL/kg intravenously over 1 minute. Continuous infusion 0.25 mL/kg/min."+M,
     a="Lipid Rescue protocol recommends an initial intralipid 20% bolus of 1.5 mL/kg over 1 minute. This should be followed immediately with a continuous infusion at 0.25 mL/kg/min."+I, tags=[BR]),
dict(t="After the lipid emulsion bolus for local anesthetic toxicity, an infusion runs at {{c1::0.25}} mL/kg/min.", x="doubled to 0.5 mL/kg/min if instability persists",
     g="The lipid emulsion protocol recommended by the American Society of Regional Anesthesia and Pain Medicine is demonstrated in Figure 11.1."+G+"<br>"+F1,
     m="Consider treatment with lipid emulsion. Bolus 1.5 mL/kg intravenously over 1 minute. Continuous infusion 0.25 mL/kg/min."+M,
     a="Lipid Rescue protocol recommends an initial intralipid 20% bolus of 1.5 mL/kg over 1 minute. This should be followed immediately with a continuous infusion at 0.25 mL/kg/min."+I),
dict(t="{{c1::Vasopressin}} is avoided during resuscitation from local anesthetic systemic toxicity.", x="epinephrine is given in small doses under 1 mcg/kg",
     g="Maintenance of end-organ perfusion and blood pressure if needed can occur with positive inotropes and vasopressor agents such as epinephrine and phenylephrine. Vasopressin should be avoided as it has been associated with adverse outcomes in animal models."+G,
     a="In LAST, raising the peripheral vascular resistance with vasopressors like vasopressin, can impair cardiac output and impede resuscitation. Epinephrine should be given in small doses (<1 mcg/kg)."+I),
dict(t="Deaths from tumescent anesthesia occur almost exclusively with concomitant {{c1::general anesthesia}}.",
     g="Mortality from tumescent anesthesia has nearly exclusively been reported in patients who underwent concomitant general anesthesia at the time of their procedures, but symptoms of toxicity can present late secondary to delayed peak concentration times."+G),
# ---------------- liposomal bupivacaine
dict(t="Liposomal bupivacaine releases drug for about {{c1::72}} hours after a single injection.",
     g="Exparel uses proprietary multivesicular liposomal technology to encapsulate bupivacaine and release the agent over 72 hours from a single injection."+G,
     j="Liposome-encapsulated bupivacaine provides postsurgical analgesia for up to 72 hours, reducing opioid consumption and opioid-related side effects."+J),
dict(t="Liposomal bupivacaine is not mixed with {{c1::lidocaine}} because other anesthetics trigger rapid release of bupivacaine.",
     g="The manufacturer recommends that liposomal bupivacaine not be combined with other nonbupivacaine local anesthetics for simultaneous administration. Nonbupivacaine local anesthetics facilitate the release of the encapsulated bupivacaine, thus hastening rises in drug levels."+G,
     j="Coadministration with any other local anesthetic increases the release of bupivacaine from liposomes and should be avoided."+J, tags=[BR]),
dict(t="Liposomal bupivacaine may be injected {{c1::20}} minutes or more after lidocaine infiltration of the same site.",
     a="Administration of liposomal bupivacaine may follow the administration of lidocaine after a delay of 20 minutes or more."+I, tags=[BR]),
dict(t="The maximum single dose of liposomal bupivacaine is {{c1::266}} mg and is not weight based.", x="20 mL",
     a="The administration of liposomal bupivacaine is not weight-dependent, and the maximum dose recommended is a single administration of 266 mg or 20 mL."+I, tags=[BR]),
# ---------------- regional blocks
dict(t="A transversus abdominis plane block is injected between the {{c1::internal oblique}} and {{c2::transversus abdominis}} muscles.",
     g="The block is performed via injection of anesthetic into the plane between the transversus abdominis (TA) and internal oblique muscles, or in the case of subcostal TAP block, between the TA muscle and the posterior sheath of the rectus abdominis muscles."+G,
     a="The segmental innervation to be blocked in the TAP block is located between the internal oblique and transversus abdominis muscles."+I, tags=[BR]),
dict(t="A transversus abdominis plane block anesthetizes the anterior abdominal wall nerves from {{c1::T6 to L1}}.",
     a="The transverse abdominis plane (TAP) block is a peripheral nerve block designed to anesthetize the nerves supplying the anterior abdominal wall (T6 to L1)."+I),
dict(t="The landmark approach to the transversus abdominis plane block passes through the lumbar triangle of {{c1::Petit}}.",
     a="Traditionally, the technique is performed blindly by placing a needle through the triangle of Petit posteriorly until the needle reaches the TAP."+I, tags=[BR]),
dict(t="The triangle of Petit is bounded by the {{c1::latissimus dorsi}}, {{c2::external oblique}}, and {{c3::iliac crest}}.", x="posterior, anterior, and inferior borders",
     a="The lumbar (Petit) triangle, which is located at the lateral extent of the abdomen, is formed by the borders of the latissimus dorsi muscle posteriorly, the external oblique anteriorly, and the iliac crest inferiorly."+I, tags=[BR]),
dict(t="A PECS 1 block is injected between the {{c1::pectoralis major}} and {{c2::pectoralis minor}} muscles.", x="blocks the medial and lateral pectoral nerves",
     a="A PECS 1 block is performed between the pectoralis major and pectoralis minor muscles and anesthetizes the lateral and medial pectoral nerves."+I,
     g="Pectoral anesthesia occurs via infiltration of anesthetic around the medial and lateral pectoral nerves. These nerves are located in the plane between the pectoralis major and minor muscles just medial to the acromion."+G, tags=[BR]),
dict(t="A PECS 2 block adds an injection between the {{c1::pectoralis minor}} and {{c2::serratus anterior}} muscles.", x="blocks the intercostal and intercostobrachial nerves",
     a="A PECS 2 block, in addition to the PECS 1 block, involves an additional injection of anesthetic between the pectoralis minor and serratus anterior muscles and blocks the intercostal and intercostobrachial nerves."+I, tags=[BR]),
dict(t="Within the intercostal neurovascular bundle the order from superior to inferior is {{c1::vein, artery, nerve}}.", x="bundle lies in the subcostal groove",
     m="The neurovascular bundle lies in the subcostal groove. The intercostal vein is most superior (mnemonic: VAN = vein/artery/nerve)."+M),
dict(t="An axillary block may miss the {{c1::musculocutaneous}} nerve, which leaves the plexus above the puncture site.", x="the axillary nerve also exits proximally",
     m="The axillary nerve and musculocutaneous nerve (which contains fibers of the lateral antebrachial cutaneous nerve) emerge from the plexus above the puncture site and may be incompletely anesthetized."+M),
dict(t="A Bier block is {{c1::intravenous regional}} anesthesia given into an exsanguinated limb under a double tourniquet.", x="0.5% lidocaine is most common",
     j="Intravenous regional anesthesia (Bier block): local anesthetic is injected into an exsanguinated limb using double tourniquet. Lidocaine 0.5% is most commonly used."+J,
     m="Bier block: place a double tourniquet on the upper arm and a peripheral IV distally. Slowly inject LA through the peripheral IV."+M),
dict(t="Bier block is limited to short procedures by {{c1::tourniquet pain}}, which begins after 20 to 30 minutes.",
     a="The block is limited to tourniquet pain often occurring after 20 to 30 minutes and limits its use to shorter procedures on the upper extremities."+I+"<br>Bier block anesthesia limited to about 20 to 30 minutes tourniquet time."+H, tags=[BR]),
dict(t="Restlessness, metallic taste, and tinnitus during a Bier block indicate lidocaine toxicity from a {{c1::tourniquet cuff leak}}.", x="maintain the airway and give oxygen, do not deflate the cuff",
     a="The clinical scenario describes tourniquet cuff leak leading to lidocaine toxicity. Critical initial management includes maintenance of the airway, oxygen ventilation, and intravenous fluid administration. Deflating the tourniquet will worsen the patient’s condition by increasing the serum concentration of lidocaine."+I, tags=[BR]),
# ---------------- hand and face blocks
dict(t="At the wrist, the ulnar nerve lies deep to the flexor carpi ulnaris and {{c1::ulnar}} to the ulnar artery.",
     g="The ulnar nerve is located deep to the flexor carpi ulnaris tendon and lies with the ulnar artery with the nerve ulnar to the artery."+G+"<br>"+F4,
     m="The ulnar artery is located just radial to the ulnar nerve. Given its close proximity to the nerve, one should always aspirate prior to injection."+M),
dict(t="The dorsal sensory branch of the ulnar nerve arises {{c1::6 to 8}} cm proximal to the ulnar styloid.",
     g="The dorsal branch of the ulnar nerve leaves the main trunk of the ulnar nerve approximately 6 to 8 cm proximal to the ulnar styloid and supplies sensation to the dorsal-ulnar aspect of the hand."+G+"<br>"+F4),
dict(t="The radial sensory nerve becomes subcutaneous {{c1::6 to 9}} cm proximal to the radial styloid.", x="emerges from under the brachioradialis tendon",
     g="The sensory branch of the radial nerve descends the forearm under the tendon of the brachioradialis and pierces the deep fascia 6 to 9 cm proximal to the radial styloid. It then moves to a subcutaneous location overlying the first dorsal compartment."+G+"<br>"+F4),
dict(t="The supraorbital nerve exits at the superior orbital rim in the {{c1::midpupillary}} line.", x="about 2.5 cm from the midline",
     m="The supraorbital nerve exits the supraorbital foramen at the superior orbital rim at the mid-pupillary line (approximately 2.5 cm from midline)."+M, g=F2),
dict(t="The infraorbital foramen lies {{c1::0.7 to 1}} cm below the infraorbital rim, just medial to the midpupillary line.",
     m="The infraorbital foramen is just medial to the mid-pupillary line approximately 0.7 to 1 cm below the infraorbital rim."+M, g=F2),
dict(t="An infraorbital nerve block numbs the upper teeth from the central incisor through the {{c1::second premolar}}.", x="the molars are spared",
     a="The superior alveolar branch is a branch of the infraorbital nerve that controls sensation to the central and lateral incisor, the canine, and both bicuspid teeth. The first and second molars are not innervated by branches of the infraorbital nerve."+I, tags=[BR]),
dict(t="The intraoral mental nerve block is aimed at the apex of the {{c1::second premolar}} root.",
     m="For the intraoral approach, advance the needle at the lower buccal sulcus between the first and second premolar, aiming at the apex of the second premolar root."+M, g=F2),
dict(t="The {{c1::great auricular}} and {{c1::lesser occipital}} nerves are blocked along the posterior border of the sternocleidomastoid.",
     g="Blockade of the ear may be accomplished via infiltration of the greater auricular and lesser occipital nerves in the neck along the posterior border of the sternocleidomastoid muscle."+G+"<br>"+F3),
dict(t="The concha and external auditory canal are supplied by {{c1::Arnold nerve}}, the auricular branch of the vagus.", x="requires direct infiltration of the canal and conchal bowl",
     g="Blockade of Arnold nerve requires infiltration in the otic canal and conchal bowl if intervention is required in the central ear."+G+"<br>"+F3,
     m="External ear is supplied by auricular branch of the vagus nerve (Arnold’s nerve), auriculotemporal nerve, lesser occipital nerve, great auricular nerve."+M),
# ---------------- topical
dict(t="EMLA cream is a eutectic mixture of 2.5% {{c1::lidocaine}} and 2.5% {{c1::prilocaine}}.", x="methemoglobinemia risk in infants",
     m="EMLA consists of a eutectic mixture of 2.5% lidocaine and 2.5% prilocaine formulated as an oil-in-water emulsion. Methemoglobinemia is a potentially life-threatening adverse effect in infants."+M),
dict(t="EMLA cream needs about {{c1::60}} minutes under an occlusive dressing to produce dermal analgesia.",
     m="Acceptable dermal analgesia is achieved 1 hour after application. Absorption is improved when applied under an occlusive dressing."+M,
     j="EMLA: lidocaine 2.5% and prilocaine 2.5%, eutectic cream, occlusive dressing required, anesthetic effect after 60 min."+J,
     a="EMLA requires 60 min to achieve effect."+H, tags=[BR]),
# ---------------- sedation
dict(t="Before sedation, clear liquids are allowed until {{c1::2}} hours and solids until {{c2::6}} hours before the procedure.",
     j="Compliance with fasting precautions that are consistent with accepted norms for general anesthesia when applicable (e.g., no solids during the preceding 6 hours and only clear liquids up to 2 hours before the procedure)."+J),
dict(t="A body mass index over 40 places a patient in ASA physical status class {{c1::3}}.", x="severe systemic disease with functional limitation", j=TA,
     a="This patient is classified as ASA III, on the basis of a BMI greater than 40 kg/m2. Thus, she may not be a candidate for surgical facilities that are restricted to ASA I or II cases, like many office-based surgical facilities."+I, tags=[BR]),
dict(t="Ketamine produces {{c1::dissociative}} sedation with profound analgesia while preserving airway reflexes.",
     g="Ketamine uniquely causes dissociative sedation characterized by profound analgesia, sedation, amnesia, and immobilization. The safety profile of ketamine is quite high as it preserves protective airway reflexes."+G,
     j="Ketamine: “dissociative anesthesia” (profound analgesia and amnesia). Maintains respiration. Increases in oral secretions."+J),
dict(t="Compared with intramuscular ketamine, intravenous ketamine has {{c1::lower}} rates of vomiting and laryngospasm.",
     a="Intravenous injection is generally safer, and has a lower rate of laryngospasm, shorter duration of clinical onset and effect, and lower rate of vomiting."+I, tags=[BR]),
dict(t="Propofol lowers blood pressure and has {{c1::antiemetic}} properties.", x="safe in malignant hyperthermia",
     g="Propofol has low rates of PONV but additionally causes hypotension from direct negative inotropy, vasodilation, and venodilation."+G,
     j="Propofol: cardiac and respiratory depressant, bronchodilator, antiemetic, antipruritic, prompt recovery."+J, a="Propofol helpful to reduce postoperative nausea and vomiting."+H),
dict(t="Benzodiazepine oversedation is reversed with {{c1::flumazenil}}, and opioid oversedation with {{c2::naloxone}}.", x="rapid flumazenil reversal may provoke seizures",
     g="Flumazenil is a benzodiazepine antagonist that reverses respiratory depression and sedation induced by benzodiazepines. Rapid reversal with this agent may lead to sympathetic storm and seizure activity."+G,
     a="Flumazenil and naloxone, the antagonists of midazolam and fentanyl, respectively, should be readily available in the operating room."+I),
# ---------------- malignant hyperthermia and perioperative
dict(t="Malignant hyperthermia is triggered by {{c1::volatile anesthetics}} and {{c2::succinylcholine}}.",
     j="Malignant hyperthermia is triggered ONLY by succinylcholine and all volatile anesthetic agents."+J,
     a="Anesthetic agents that trigger malignant hyperthermia include halothane, enflurane, isoflurane, desflurane, sevoflurane, and succinylcholine."+I, tags=[BR]),
dict(t="Malignant hyperthermia is inherited in an {{c1::autosomal dominant}} pattern.", x="variable penetrance",
     a="Malignant hyperthermia is an inherited myopathy that is autosomal dominant with variable penetrance."+I, tags=[BR]),
dict(t="Malignant hyperthermia results from unregulated {{c1::calcium}} release from the sarcoplasmic reticulum of skeletal muscle.",
     a="Malignant hyperthermia (MH) is a disturbance of calcium channel homeostasis, causing unregulated calcium release from sarcoplasmic reticulum."+I),
dict(t="The earliest signs of malignant hyperthermia are tachycardia and a rise in {{c1::end-tidal carbon dioxide}}.", x="fever is a late sign",
     a="Hyperthermia, the hallmark of malignant hyperthermia, is most often a late sign. The earliest signs are tachycardia and an increase in the end-expired carbon dioxide concentration."+I, tags=[BR]),
dict(t="The first step in treating malignant hyperthermia is {{c1::stopping the volatile anesthetic}}, followed by dantrolene.",
     a="The first step in the management of malignant hyperthermia is discontinuing the volatile anesthesia. The subsequent steps in management include administering dantrolene, switching to IV anesthesia, and treatment of arrhythmia."+I, tags=[BR]),
dict(t="The only drug that treats a malignant hyperthermia crisis is {{c1::dantrolene}}.",
     a="Dantrolene is not a trigger for malignant hyperthermia. It is the only drug recommended for the treatment of malignant hyperthermia."+I, tags=[BR]),
dict(t="After dantrolene for malignant hyperthermia, {{c1::calcium channel blockers}} are contraindicated because of hyperkalemia.", x="verapamil and diltiazem",
     a="The coadministration of dantrolene used during resuscitation and an intravenous calcium channel blocker is contraindicated, since both verapamil and diltiazem have been associated with life-threatening hyperkalemia in this setting."+I, tags=[BR]),
dict(t="Susceptibility to malignant hyperthermia is tested with the {{c1::caffeine-halothane contracture}} test on a muscle biopsy.",
     a="The preoperative workup for an individual with suspected malignant hyperthermia is the Caffeine-Halothane Contracture Test. In this test, a piece of skeletal muscle is excised, and its contractile properties are determined when exposed to the ryanodine receptor agonist halothane and/or caffeine."+I),
dict(t="In malignant hyperthermia susceptibility, all {{c1::local anesthetics}} and propofol are safe.",
     a="Lidocaine and all other local anesthetics are considered safe to be used in patients who are susceptible to malignant hyperthermia."+I+"<br>Propofol can be safely used in patients with a suspected diagnosis of malignant hyperthermia."+I, tags=[BR]),
dict(t="Succinylcholine is avoided in patients with large burns because it causes life-threatening {{c1::hyperkalemia}}.", x="upregulated acetylcholine receptors",
     a="Succinylcholine-induced hyperkalemia is most frequently observed in patients with large burns who have also had long hospitalizations. Upregulation of acetylcholine receptors is thought to be responsible for the increased efflux of potassium from muscle cells."+I, tags=[BR]),
dict(t="Patient risk factors for postoperative nausea and vomiting are {{c1::female sex}}, {{c1::nonsmoking status}}, and prior PONV or motion sickness.",
     a="Risk factors for postoperative nausea and vomiting include: female gender, nonsmoking status, prior history of postoperative nausea/vomiting/motion sickness, use of volatile anesthetics/general anesthesia, opioid/narcotic use, facial rejuvenation procedures, and long duration of surgery."+I, tags=[BR]),
dict(t="Aprepitant prevents postoperative nausea by blocking the {{c1::neurokinin-1}} receptor.", x="40 mg orally 1 to 3 hours before induction",
     a="Aprepitant is a highly selective, brain-penetrant, neurokinin-1 receptor antagonist with a long half-life and clinical efficacy against opioid-induced vomiting. Aprepitant 40 mg should be administered orally 1 to 3 hours before induction of anesthesia."+I),
dict(t="A unilateral dilated pupil after surgery that does not constrict with pilocarpine suggests {{c1::scopolamine patch}} contamination.",
     a="Mydriasis, usually ipsilateral to the side of patch application, can occur if direct contamination to the eye occurs from rubbing the eyes after manipulating the patch without hand washing. A dilated pupil from pharmacologic mydriasis will not constrict, whereas a dilated pupil from paralytic mydriasis will constrict."+I, tags=[BR]),
dict(t="Ketorolac prolongs bleeding time by inhibiting synthesis of {{c1::thromboxane A2}}.",
     a="The primary mechanism of action for the increased bleeding time associated with the use of ketorolac is the inhibition of thromboxane A2."+I, tags=[BR]),
]

UPD = {
 "i1I.]D`I1#": dict(add=dict(g="Early administration of intravenous lipid (Intralipid) is essential in the management of a severe LAST episode. Lipid emulsion therapy should be initiated immediately after securing an airway."+G+"<br>"+F1)),
 "H}e9l;1CCK": dict(add=dict(a="Because lidocaine absorbs slowly from fat, infiltrate solutions that contain up to 35 mg/kg of lidocaine are generally considered safe."+I), tags_add=[BR]),
 "kf+q/;<fF&": dict(add=dict(a="In tumescent solution with epinephrine, peak plasma lidocaine levels occur approximately 10 to 14 hours after infiltration."+I), tags_add=[BR]),
 "OyCBI$AqKW": dict(add=dict(m="LAs prevent depolarization. Anesthetic molecules reversibly bind to Na+ channels and inhibit Na+ influx, thus preventing the depolarization threshold from being reached."+M)),
}
DUP_OK = ["A transversus abdominis plane block is injected between the internal oblique and transversus abdominis muscles."]
NOTES = [
 "Discrepancy recorded: plain lidocaine maximum 5 mg/kg (Grabb, Michigan) versus 4.5 mg/kg (in-service rationale); plain bupivacaine 2 mg/kg (Grabb) versus 2.5 mg/kg (Michigan).",
 "Discrepancy recorded: lipid emulsion bolus over 2 to 3 minutes (Grabb Fig 11.1, current ASRA) versus over 1 minute (Michigan, older in-service rationale).",
 "Grabb question 4 answer key letter (d, 200 mL) disagrees with its own explanation (100 mL bolus over 70 kg); cards follow the explanation and Figure 11.1.",
 "Median nerve block landmark differs by source (Grabb: just ulnar to palmaris longus; Michigan: between palmaris longus and FCR); not carded as a single answer.",
 "Epinephrine in the penis and in flaps with limited perfusion: Janis and Michigan list as contraindicated, Grabb states end-artery use is safe; not carded.",
 "Tumescent lidocaine: 55 mg/kg (Grabb, ASDS) on existing card; in-service rationale of 35 mg/kg added to that note's Additional Resources.",
 "Maximum cocaine dose not carded: Michigan 2 to 3 mg/kg versus Hoppe review 1.5 mg/kg.",
 "Janis ch13 (pain management) not mined in this run.",
 "Volume: 83 new cards, above the usual 30 to 70, because the chapter had 6 notes and the in-service Anesthesia category (toxicity, liposomal bupivacaine, fascial plane blocks, malignant hyperthermia, PONV) was otherwise uncarded.",
]

# =====================================================================================================
# FIGURE RERUN (Card Instructions v15, section U.9), 2026-10-21: figures and tables only. No new cards, no Text or Extra change.
# Kim's decisions 2026-10-21: figure rerun of ch 11; figures and tables on topics that have no card yet (pain management and
# multimodal analgesia/ERAS, paravertebral/spinal/epidural, interscalene/supraclavicular/infraclavicular, elbow blocks,
# lower-extremity blocks) stay open for a later ch 11 gap-fill update run.
# =====================================================================================================
import sqlite3 as _sq, json as _json, re as _re, figrun
SOURCES += ["2026-10-21 figure rerun: Grabb ch11 Tables 11.1 to 11.4, Janis ch12 Tables 12.1 to 12.5, Michigan ch10 Tables 10-1 to 10-4 checked or typed from the page images",
            "Neligan V1 ch10, V2 ch4, V2 ch5, V2 ch6, V6 ch4; Green's ch1; Review of PRS ch1; Operative Techniques P3-01 and P6-01: figures and tables read from the pages",
            "Netter plates 9, 59, 61, 140, 180, 197, 260, 261, 420, 452, 456, 459, 462, 465"]
TJ12 = upd.tag("janis", 12); TM10 = upd.tag("michigan", 10); TGR1 = upd.tag("greens", 1); TRV1 = upd.tag("review", 1)
_OTV = "!!PSU::Resources::Operative.Technique::"
OT301 = _OTV + "Volume.I::Part.03::(001)_Local_Anesthesia_of_the_Face"
OT601 = _OTV + "Volume.III::Part.06::(001)_Anesthesia_and_Emergency_Procedures"
OT626 = _OTV + "Volume.III::Part.06::(026)_Carpal_Tunnel_Release"
GENT = "!!PSU::Generated.Figure::Anesthesia"
RV = " [Review of PRS Ch. 1]"

# ---- the Oct 4 cards are rebuilt from the user's current copy of each note, so this rebuild changes only what this block changes
_gmo = _json.load(open(os.path.expanduser("~/mnt/Anki/_ClaudeProject/chapters/plans/ch011_guids.json")))
_bc = _sq.connect(f"file:{upd.BASE}?mode=ro&immutable=1", uri=True)
_BASE = {g: (f.split("\x1f"), t.split()) for g, f, t in _bc.execute("select guid, flds, tags from notes where mid=?", (upd.MID,))}; _bc.close()
for _c in NEW:
    _gg = _gmo.get(upd.norm(_c["t"]))
    if _gg in _BASE:
        _F, _T = _BASE[_gg]
        assert upd.norm(_F[0]) == upd.norm(_c["t"]), ("text differs in the user's copy", _gg)
        for _kk, _ix in upd.FIDX.items():
            if _kk != "t": _c[_kk] = _F[_ix]
        _c["tags"] = list(dict.fromkeys(_c.get("tags", []) + _T))

# ---------------- tables, typed from the page images and checked cell by cell (en dashes written as hyphens)
_TB = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
def _tbl(cap, head, rows, foot=""):
    h = ("<tr>" + "".join(f"<th>{c}</th>" for c in head) + "</tr>") if head else ""
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<b>{cap}</b><br>" + _TB + h + b + "</table>" + (f"<br>{foot}" if foot else "")
def _sec(name, n): return [f"<b>{name}</b>"] + [""] * (n - 1)
_REPR = "Reprinted with permission from Strichartz GR, Covino BG. Local anesthetics. In: Miller RD, ed. Anesthesia. 4th ed. New York, NY: Churchill Livingstone; 1994."
_SAB = "Reprinted from Townsend CM, Beauchamp RD, Evers BM, et al. <i>Sabiston Textbook of Surgery</i>. 19th ed. Philadelphia: Elsevier Saunders; 2012."
_MUS = "Reprinted from Mustoe TA, Buck DW, Lalonde DH. The safe management of anesthesia, sedation, and pain in plastic surgery. <i>Plast Reconstr Surg</i>. 2010;126(4):165-176. Adapted from multiple sources."

# Grabb 11.1 (re-typed: the Oct 4 version reworded the column heads and dropped the source line)
T111 = ("<b>Table 11.1. Weight-based dosage and duration of local anesthetics.</b><br>" + _TB +
  "<tr><th></th><th colspan=\"2\">Plain</th><th colspan=\"2\">With Epinephrine</th></tr>"
  "<tr><th>Anesthetic</th><th>Maximum Dose (mg)</th><th>Duration of Action (minutes)</th><th>Maximum Dose (mg)</th><th>Duration of Action (minutes)</th></tr>"
  + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td></tr>" for a, b, c, d, e in [
    ("Bupivacaine", "2 mg/kg", "120-240", "3 mg/kg", "180-420"), ("Levobupivacaine", "2 mg/kg", "120-240", "3 mg/kg", "180-420"),
    ("Lidocaine", "5 mg/kg", "30-60", "7 mg/kg", "120-360"), ("Mepivacaine", "5 mg/kg", "45-90", "7 mg/kg", "120-360"),
    ("Ropivacaine", "3 mg/kg", "120-240", "3 mg/kg", "180-420"), ("Prilocaine", "8 mg/kg", "30-90", "8 mg/kg", "210-360")])
  + "</table><br>Data Compiled from El-Boghdadly K, Pawa A, Chin KJ. Local anesthetic systemic toxicity: current perspectives. Local Reg Anesth. 2018; 11:35-44; Strichartz GR, Covino BG. Local anesthetics. In: Miller RD, ed. Anesthesia. 4th ed. New York, NY: Churchill Livingstone; 1994.")
T112 = ("<b>Table 11.2. Dosage and duration characteristics of the local anesthetics when used for infiltration anesthesia (eg, infiltration around the periphery of a skin lesion before excision).</b><br>" + _TB +
  "<tr><th></th><th></th><th colspan=\"2\">Plain Solution</th><th colspan=\"2\">Epinephrine-Containing Solution</th></tr>"
  "<tr><th>Drug</th><th>Concentration (%)</th><th>Maximal Dose (mg)</th><th>Duration (min)</th><th>Maximal Dose (mg)</th><th>Duration (min)</th></tr>"
  "<tr><td colspan=\"6\"><b>Duration</b></td></tr><tr><td>Procaine</td><td></td><td></td><td></td><td></td><td></td></tr>"
  "<tr><td>Chloroprocaine</td><td>1.0-2.0</td><td>800</td><td>15-30</td><td>1000</td><td>30-90</td></tr>"
  "<tr><td colspan=\"6\"><b>Moderate Duration</b></td></tr>"
  "<tr><td>Lidocaine</td><td>0.5-1.0</td><td>300</td><td>30-60</td><td>500</td><td>120-360</td></tr>"
  "<tr><td>Mepivacaine</td><td>0.5-1.0</td><td>300</td><td>45-90</td><td>500</td><td>120-360</td></tr>"
  "<tr><td>Prilocaine</td><td>0.5-1.0</td><td>500</td><td>30-90</td><td>600</td><td>120-360</td></tr>"
  "<tr><td colspan=\"6\"><b>Long Duration</b></td></tr>"
  "<tr><td>Bupivacaine</td><td>0.25-0.5</td><td>175</td><td>120-240</td><td>225</td><td>180-420</td></tr>"
  "<tr><td>Etidocaine</td><td>0.5-1.0</td><td>300</td><td>120-180</td><td>400</td><td>180-420</td></tr></table><br>" + _REPR)
T113 = ("<b>Table 11.3. Dosage and duration characteristics of the local anesthetics when used for minor nerve blocks (eg, median nerve block at the wrist).</b><br>" + _TB +
  "<tr><th></th><th colspan=\"4\">Plain Solutions</th><th>Epinephrine-Containing Solutions</th></tr>"
  "<tr><th>Drug</th><th>Usual Concentration (%)</th><th>Usual Volume (mL)</th><th>Dosage (mg)</th><th>Average Duration (min)</th><th>Average Duration (min)</th></tr>"
  "<tr><td>Procaine</td><td>2</td><td>5-20</td><td>100-400</td><td>15-30</td><td>30-60</td></tr>"
  "<tr><td>Chloroprocaine</td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Lidocaine</td><td></td><td></td><td></td><td></td><td></td></tr>"
  "<tr><td>Mepivacaine</td><td>1</td><td>5-20</td><td>50-200</td><td>60-120</td><td>120-180</td></tr>"
  "<tr><td>Prilocaine</td><td></td><td></td><td></td><td></td><td></td></tr>"
  "<tr><td>Bupivacaine</td><td>0.25</td><td>5-20</td><td>12.5-50</td><td>180-360</td><td>240-480</td></tr>"
  "<tr><td>Etidocaine</td><td>0.5</td><td>5-20</td><td>25-100</td><td>120-240</td><td>180-420</td></tr></table>")
T114 = _tbl("Table 11.4. Dosage and duration characteristics of the local anesthetics when used for major nerve blocks (eg, axillary block of the brachial plexus).",
  ["Drug With Epinephrine 1:200,000", "Usual Concentration (%)", "Usual Volume (mL)", "Maximal Dose (mg)", "Usual Onset (min)", "Usual Duration (min)"],
  [["Lidocaine", "1-1.5", "30-50", "500", "10-20", "120-240"], ["Mepivacaine", "1-1.5", "30-50", "500", "10-20", "180-300"], ["Prilocaine", "1-2", "30-50", "600", "10-20", "180-300"],
   ["Bupivacaine", "0.25-0.5", "30-50", "225", "15-30", "360-720"], ["Etidocaine", "0.5-1.0", "30-50", "400", "10-20", "360-720"], ["Tetracaine", "0.25-0.5", "30-50", "200", "20-30", "300-600"]], _REPR)

# Janis 12.1 (re-typed: the Oct 4 version dropped every example and 'for donor purposes')
TJ121 = _tbl("Table 12.1. American Society of Anesthesiologists (ASA) physical status classification.", ["Physical Status", "Description"], [
  ["<b>Class 1</b>", "Normal, healthy patient"],
  ["<b>Class 2</b>", "Mild systemic disease with no functional limitations (e.g., diabetes mellitus, hypertension)"],
  ["<b>Class 3</b>", "Severe systemic disease with functional limitation (e.g., angina pectoris, previous myocardial infarction)"],
  ["<b>Class 4</b>", "Severe systemic disease that is a constant threat to life (e.g., congestive heart failure, unstable angina, advanced system disease)"],
  ["<b>Class 5</b>", "Moribund patient not expected to survive without the operation (e.g., head injury with raised intracranial pressure, ruptured aortic aneurysm)"],
  ["<b>Class 6</b>", "Brain-dead patient for organ retrieval for donor purposes"],
  ["<b>Emergency surgery (E)</b>", "Any of the above patient classes requiring emergency operation (e.g., normal, healthy patient for surgery is Class 1E)"]])
TJ122 = _tbl("Table 12.2. Intravenous sedatives, opioids, and anesthetics.", ["Drug", "Dose", "Comments"], [
  _sec("Benzodiazepines", 3),
  ["Midazolam", "0.04-0.08 mg/kg IV or IM", "No analgesic properties"], ["", "0.4-0.8 mg/kg PO", "Risk of significant respiratory depression when combined with opioid"],
  ["", "<b>Induction: 0.2-0.6 mg/kg IV</b>", "Reliable anxiolytic and amnestic<br>Anticonvulsant<br>Decrease dose in elderly"],
  ["Diazepam", "0.03-0.1 mg/kg IV or IM", "PO absorption more reliable than IM"], ["", "0.07-0.15 mg/kg PO", "No analgesic properties"], ["", "<b>Induction: 0.3-0.6 mg/kg</b>", "Pain on injection"],
  _sec("Opioids", 3),
  ["Alfentanil", "5-20 &micro;g/kg bolus", "May cause skeletal muscle rigidity with large bolus&mdash; administer slowly<br>Cardiac and respiratory depressant"],
  ["Fentanyl", "0.5-2 &micro;g/kg bolus", "Skeletal muscle rigidity &lt;alfentanil<br>Cardiac and respiratory depressant"],
  ["Remifentanil", "0.05-0.1 &micro;g/kg/min infusion", "Rapid onset and offset by ester hydrolysis in plasma<br>Adjustable IV infusion best for sedation"],
  ["Sufentanil", "0.15-0.3 &micro;g/kg", "10&times; more potent than fentanyl<br>Respiratory depression and bradycardia common<br>Skeletal muscle rigidity"],
  ["Morphine", "0.05-0.1 mg/kg", "Dilute and administer slowly<br>Histamine release&mdash;pruritus<br>Biliary spasm &lt;1%"],
  ["Meperidine", "0.5-1.5 mg/kg", "Dilute and administer slowly<br>Atropine-like side effects<br>Normeperidine (active metabolite): CNS stimulant, can cause seizures<br>MAO inhibitor therapy: contraindication"],
  _sec("Anesthetics", 3),
  ["Propofol", "250-500 &micro;g/kg boluses", "Pain on injection (less pain on injection in larger veins)"], ["", "25-100 &micro;g/kg/min infusion", "Motor activity (nonepileptic myoclonia)"],
  ["", "<b>Induction: 2-3 mg/kg IV</b>", "Anticonvulsant<br>Cardiac and respiratory depressant<br>Bronchodilator<br>Antiemetic<br>Antipruritic<br>Prompt recovery"],
  ["Ketamine", "4-6 mg/kg PO; 2-4 mg/kg IM", "&ldquo;Dissociative anesthesia&rdquo; (profound analgesia and amnesia)"], ["", "0.25-1 mg/kg IV", "Maintains respiration"],
  ["", "<b>Induction: 1-2 mg/kg IV</b>", "Psychomimetic reactions at recovery"],
  ["", "<b>5-15 mg/kg IM</b>", "Significant bronchodilation<br>Increases in oral secretions<br>Cardiovascular (sympathetic) stimulation: Hypertension"],
  ["Etomidate", "<b>Induction: 0.2-0.5 mg/kg</b>", "Induction of hemodynamically unstable patients (minimal cardiovascular depression)<br>Myoclonic movements<br>Anticonvulsant<br>High incidence of nausea and vomiting"],
  ["<b>Barbiturates</b>", "<b>Induction:</b>", "Very alkaline pH (arterial injection causes severe tissue injury): Spasm and thrombosis"],
  ["Thiopental", "<b>3-5 mg/kg</b>", ""], ["Methohexital", "<b>1-2 mg/kg</b>", "Methohexital: Shorter elimination half-life<br>Potent anticonvulsant"]],
  "CBF, Cerebral blood flow; CMRO<sub>2</sub>, cerebral metabolic rate for oxygen; CNS, central nervous system; EEG, electroencephalogram; ICP, intracranial pressure; IM, intramuscular; IV, intravenous; MAO, monoamine oxidase; &micro;g, microgram; mg, milligram; PO, per os.")
TJ123 = _tbl("Table 12.3. Classification and function of nerve fibers.", ["Fiber Type/Subtype", "Diameter (&micro;m)", "Conduction Velocity (m/sec)", "Function"], [
  _sec("A: Myelinated", 4), ["&alpha;-alpha", "12-20", "80-120", "Proprioception, large motor"], ["&beta;-beta", "5-15", "60-80", "Small motor, touch, pressure"],
  ["&gamma;-gamma", "3-8", "30-80", "Muscle tone"], ["&delta;-delta", "2-5", "10-30", "Pain, temperature, touch"], ["<b>B: Myelinated</b>", "3", "5-15", "Preganglionic autonomic"],
  ["<b>C: Unmyelinated</b>", "0.3-1.5", "0.5-2.5", "Dull pain, temperature, touch"]], "&micro;m, Micrometer; m/sec, meters per second.")
TJ124 = _tbl("Table 12.4. Classes of local anesthetics.", ["Local Anesthetic", "Available Concentrations (%)", "Max. Dose for Infiltration (mg)", "Onset (min)", "Duration After Infiltration (min)",
  "Infiltration", "Topical Application", "Intravenous Regional", "Peripheral Block", "Epidural", "Intrathecal (spinal)"], [
  _sec("Esters", 11),
  ["Procaine", "1, 2, 10", "500", "2-5", "40-60", "Yes", "No", "No", "Yes", "No", "Yes"], ["Chloroprocaine*", "1, 2, 3", "600", "6-12", "30-60", "Yes", "No", "No", "Yes", "Yes", "&plusmn;Yes"],
  ["Tetracaine", "1", "20", "&gt;10", "120-360", "No", "Yes", "No", "No", "No", "Yes"],
  _sec("Amides", 11),
  ["Lidocaine", "0.5, 1, 1.5, 2", "300", "0.5-1.5", "60-120", "Yes", "Yes", "Yes", "Yes", "Yes", "Yes"], ["Mepivacaine*", "1, 1.5, 2, 3", "300", "3-5", "90-180", "Yes", "No", "No", "Yes", "Yes", "&plusmn;Yes"],
  ["Bupivacaine", "0.25, 0.5, 0.75", "150", "5", "240-480", "Yes", "No", "No", "Yes", "Yes", "Yes"], ["Levobupivacaine", "0.25, 0.5, 0.75", "150", "5", "240-480", "Yes", "No", "No", "Yes", "Yes", "Yes"],
  ["Ropivacaine", "0.2, 0.5, 0.75, 1", "200", "1-15", "240-480", "Yes", "No", "No", "Yes", "Yes", "Yes"], ["Prilocaine*", "0.5, 1, 2", "400", "&lt;2", "60-120", "Yes", "No", "Yes", "Yes", "Yes", "&plusmn;Yes"]],
  "*Rarely used for spinal (intrathecal) anesthesia.")
TJ125 = _tbl("Table 12.5. Topical anesthetic agents.", ["Product", "Active Ingredient", "Vehicle", "Occlusive Dressing", "Comments"], [
  ["<b>EMLA</b>", "Lidocaine 2.5% and prilocaine 2.5%", "Eutectic cream", "Required", "Anesthetic effect after 60 min"], ["<b>LMX-4; LMX-5</b>", "Lidocaine 4%, 5%", "Liposome", "Not required", "Anesthetic effect after 20-30 min"],
  ["<b>Betacaine</b>", "Lidocaine 5%", "Ointment", "Not required", "Anesthetic effect after 20-30 min"], ["<b>Betacaine-LA</b>", "Lidocaine, prilocaine, Dibucaine, phenylephrine", "Petrolatum", "Not required", "Phenylephrine reduces systemic absorption"],
  ["<b>Topicaine</b>", "Lidocaine 4%, 5%", "Water based", "May or may not be used", "Anesthetic effect after 30 min<br>5% formulation has shea butter"], ["<b>Tetracaine gel</b>", "Tetracaine 4%", "Lecithin gel", "Yes", "Onset: 30-45 min<br>Long-lasting: 4-6 hr"],
  ["<b>Lidocaine laser ointment</b>", "Lidocaine 30% (compounded)", "Ointment", "Not required", "Onset: 60 min"], ["<b>Viscous lidocaine</b>", "Lidocaine 2%, 5%", "Cellulose-based", "Not applicable", "Onset within 5 min"],
  ["<b>Cryoanalgesia</b>", "Ice", "&plusmn; Needlelike probe", "Not applicable", "Nonpharmacologic<br>Ice itself may cause discomfort"]])

# Michigan 10-1 (re-typed: the Oct 4 version split the rows into invented columns), 10-2 to 10-4
TM101 = _tbl("Table 10-1. Sequence of anesthesia based on nerve fiber physiology.", [], [
  ["<b>1st</b>", "Vasodilation (B fibers)"], ["<b>2nd</b>", "Pain and temperature sensation (C and A&delta; fibers)"],
  ["<b>3rd</b>", "Light touch and pressure sensation (A&beta; fibers)"], ["<b>4th</b>", "Motor and proprioception (A&alpha; and A&gamma; fibers, respectively)"]])
TM102 = _tbl("Table 10-2. Nerve fiber classification and characteristics.", ["Fiber type", "Diameter (&micro;m)", "Conduction velocity (m/s)", "Myelin", "Function"], [
  ["A&alpha;", "13-20", "80-120", "Heavy", "Somatic motor"], ["A&beta;", "6-12", "33-75", "Heavy", "Light touch and pressure"], ["A&gamma;", "5-8", "4-24", "Moderate", "Proprioception and muscle tone"],
  ["A&delta;", "1-5", "3-30", "Moderate", "Pain (fast localizing), temperature"], ["B", "1-3", "3-15", "Light", "Preganglionic autonomic"], ["C", "0.3-1.3", "0.5-2.0", "None", "Pain (non-localizing ache), temperature"]])
TM103 = _tbl("Table 10-3. Comparison of esters and amides.", ["Properties", "Esters", "Amides"], [
  ["<b>Metabolism</b>", "Rapid, by plasma cholinesterase", "Slow, hepatic"], ["<b>Systemic toxicity</b>", "Less likely", "More likely"],
  ["<b>Allergic reaction</b>", "Possible via PABA derivative formation", "Very rare"], ["<b>Stability in solution</b>", "Breaks down in ampules (heat, sunlight)", "Very stable chemically"],
  ["<b>Onset of action</b>", "Generally slow", "Moderate to fast"], ["<b>pK<sub>a</sub></b>", "Higher than pH = 7.4 (8.5-8.9)", "Close to pH = 7.4 (7.6-8.1)"]])
TM104 = ("<b>Table 10-4. Pharmacokinetics and maximum dosages of common local anesthetics.</b><br>" + _TB +
  "<tr><th rowspan=\"2\">Class</th><th rowspan=\"2\">Drug</th><th rowspan=\"2\">pK<sub>a</sub></th><th rowspan=\"2\">Onset</th><th colspan=\"2\">Duration (hr)</th><th colspan=\"2\">Maximum dose (mg/kg)</th></tr>"
  "<tr><th>w/o epi</th><th>w/epi</th><th>w/o epi</th><th>w/epi</th></tr>"
  "<tr><td rowspan=\"6\"><b>Amide</b></td><td>Lidocaine 1-5%</td><td>7.9</td><td>Rapid</td><td>2</td><td>4</td><td>5</td><td>7</td></tr>"
  "<tr><td>Etidocaine 0.5-1.5%</td><td>7.7</td><td>Rapid</td><td>4</td><td>8</td><td>2.5</td><td>4</td></tr>"
  "<tr><td>Mepivacaine 1.5%</td><td>7.6</td><td>Medium</td><td>3</td><td>6</td><td>5</td><td>7</td></tr>"
  "<tr><td>Ropivacaine 0.5%</td><td>8.1</td><td>Medium</td><td>3</td><td>6</td><td>2</td><td>3</td></tr>"
  "<tr><td>Prilocaine 4%</td><td>7.9</td><td>Medium</td><td>1.5</td><td>6</td><td>5</td><td>7.5</td></tr>"
  "<tr><td>Bupivacaine 0.25-0.75%</td><td>8.1</td><td>Slow</td><td>4</td><td>8</td><td>2.5</td><td>3</td></tr>"
  "<tr><td rowspan=\"3\"><b>Ester</b></td><td>Procaine 0.5-1%</td><td>8.9</td><td>Rapid</td><td>0.75</td><td>1.5</td><td>8</td><td>10</td></tr>"
  "<tr><td>Chloroprocaine 2-3%</td><td>8.7</td><td>Rapid</td><td>0.5</td><td>1.5</td><td>10</td><td>15</td></tr>"
  "<tr><td>Tetracaine 0.1-0.5%</td><td>8.5</td><td>Slow</td><td>3</td><td>10</td><td>1.5</td><td>2.5</td></tr></table>")

# Neligan
TN102 = _tbl("Neligan V1 Table 10.2. Nonsteroidal anti-inflammatory drugs (NSAIDs) dosing.", ["Generic name", "Brand name (&reg;)", "Dose (mg/kg)/Frequency", "Maximum ADULT daily dose (mg)", "Comments"], [
  ["Acetaminophen (paracetamol)", "Tylenol, Panadol, Ofirmev", "15 PO<br>q 6h (1000 mg, max)<br>15 IV<br>q 6h (1000 mg, max)", "4000", "Reduces opioid requirements<br>Safe<br>Lacks anti-inflammatory activity<br>No platelet effects<br>Hepatic failure with overdose"],
  ["Acetylsalicylic acid (aspirin)", "Bayer, Bufferin, Anacin", "10-15 PO<br>q 4h", "4000", "Inhibits platelet aggregation<br>GI irritability"],
  ["Ibuprofen", "Motrin, Advil", "5-10 PO, IV<br>q 6-8h (400-800 mg)", "3200", "Available as an oral suspension<br>Renal dysfunction<br>GI irritability<br>Inhibits platelet aggregation"],
  ["Naproxen", "Naprosyn", "5-10 PO<br>q 12h", "1500", "See ibuprofen"],
  ["Ketorolac", "Toradol", "IV or IM<br>Load<br>0.5-1 (max dose 30 mg)<br>Maintenance<br>0.5 (max dose 15 mg)<br>q 6h &times; 5 days", "60", "May be given orally<br>Maximum single dose 30 mg<br>Can cause GI upset and ulcers<br>Discontinue after 5 days"],
  ["Celecoxib", "Celebrex", "&gt;25 kg: 100-200 mg <b>(total dose, not mg/kg)</b> PO BID", "400", "Selective COX-2 inhibitor<br>Less GI distress, less anti-platelet effect<br>Risk of MI in adults with chronic administration"]],
  "BID, Twice a day; COX-2, cyclooxygenase-2; GI, gastrointestinal; IM, intramuscular; IV, intravenous; MI, myocardial infaction; PO, by mouth; q, every.")
TN103 = _tbl("Neligan V1 Table 10.3. Pharmacology of acetaminophen, nonsteroidal anti-inflammatory drugs, and cyclooxygenase-2 selective inhibitors.", ["", "Bioavailability", "Peak plasma concentration", "Plasma half-life", "Duration of action"], [
  ["Acetaminophen oral (1 g)", "85-95%", "10-90 min", "2-3 h", "4-6 h"], ["Acetaminophen IV (1 g)", "100%", "5-10 min", "2.7 h", "4-6 h"], _sec("NSAIDs", 5),
  ["Indomethacin (50 mg)", "90%", "1 h", "4.5 h", "4-6 h"], ["Ibuprofen (400 mg)", "?", "1-2 h", "2 h", "4-6 h"], ["Diclofenac (50 mg)", "60-70%", "15-80 min", "1.2-2 h", "4-8 h"],
  ["Ketorolac IV (30 mg)", "100%", "10-15 min", "4-9 h", "11"], _sec("COX-2 inhibitors", 5),
  ["Etoricoxib (120 mg)", "100%", "1 h", "22 h", "20 h"], ["Parecoxib<sup>a</sup> IV (40 mg)", "100%", "10-15 min", "8 h", "15 h"]],
  "<sup>a</sup>Parecoxib is a prodrug and is convened to the active form valdecoxib rapidly in the liver.<br>COX-2, cyclooxygenase-2; IV, intravenous; NSAIDs, nonsteroidal anti-inflammatory drugs.<br>From Gupta A, Jakobsson J. Acetaminophen, nonsteroidal anti-inflammatory drugs, and cyclooxygenase-2 selective inhibitors: an update. <i>Plast Reconstr Surg</i>. 2014; 134(4 Suppl 2):24S-31S.")
TN106 = _tbl("Neligan V1 Table 10.6. Maximum local anesthetic dosing guidelines.", ["Amide drug (concentration range)<sup>a</sup> and technique concentration range", "Spinal (mg/kg)", "Caudal/lumbar epidural (mg/kg)", "Peripheral (mg/kg)", "Subcutaneous (mg/kg)"], [
  ["Lidocaine (0.5-2.0%)<br>(0.5-1.0% infiltration)<br>(1-2% peripheral, epidural, subcutaneous)(5% spinal)", "1-2.5", "5-7<sup>b</sup>", "5-7<sup>b</sup>", "5-7<sup>b</sup>"],
  ["Bupivacaine (0.0625-0.5%)<br>(0.125-0.5% infiltration)<br>(0.25-0.5% peripheral, epidural, subcutaneous)", "0.3-0.5", "2-3<sup>b</sup>", "2-3<sup>b</sup>", "2-3<sup>b</sup>"],
  ["Ropivacaine (0.0625-0.5%)<br>(0.125-0.5% infiltration)<br>(0.2-0.5% peripheral, epidural, subcutaneous)", "0.3-0.5", "2-3<sup>b</sup>", "2-3<sup>b</sup>", "2-3<sup>b</sup>"],
  ["Prilocaine<br>(0.5-1% infiltration)<br>(1-1.5% peripheral)<br>(2-3% epidural)", "NR", "5-7<sup>b,c</sup>", "5-7<sup>b,c</sup>", "5-7<sup>b,c</sup>"]],
  "NB: Intra-arterial or intravenous injection of these doses may result in systemic toxicity or death.<br><sup>a</sup>Concentrations are displayed in mg percent. Example, a 1% solution contains 10 mg/mL, a 2% solution contains 20 mg/mL.<br><sup>b</sup>The higher dose is recommended only with the coadministration of epinephrine 1:200,000. Max. epinephrine dose for adults under general anesthesia with volatile agents is 2-3 mcg/kg. Max. epinephrine dose for infants and children under general anesthesia with volatile agents is 10 mcg/kg.<br><sup>c</sup>Total adult dose should not exceed 600 mg.")
TN241 = _tbl("Neligan V2 Table 4.1. Local anesthetic dosing recommendations.", ["Anesthetic", "Onset", "Duration of analgesia", "Maximum dose without epinephrine", "Maximum dose with epinephrine"], [
  ["Lidocaine", "10-20 min", "3-8 h", "4.5 mg/kg", "7 mg/kg"], ["Mepivacaine", "10-20 min", "3-10 h", "5 mg/kg", "7 mg/kg"],
  ["Ropivacaine", "15-30 min", "5-24 h", "3 mg/kg", "3.5 mg/kg"], ["Bupivacaine", "15-30 min", "5-30 h", "2.5 mg/kg", "3 mg/kg"]])
TN261 = _tbl("Neligan V2 Table 6.1. Dosages of local anesthetics.", ["Drug", "Onset", "Maximum dose (with epinephrine)", "Duration (with epinephrine)"], [
  ["Lidocaine", "Rapid", "4.5 mg/kg (7 mg/kg)", "120 min (240 min)"], ["Mepivacaine", "Rapid", "5 mg/kg (7 mg/kg)", "180 min (360 min)"],
  ["Bupivacaine<br>Ropivacaine<br>Levobupivacaine", "Slow<br>Medium<br>Medium", "2.5 mg/kg (3 mg/kg)<br>2-3 mg/kg<br>2.0 mg/kg or 400 mg in 24 h", "4 h (8 h)<br>3 h (6 h)<br>4-6 h (8-12 h)"],
  ["Procaine", "Slow", "8 mg/kg (10 mg/kg)", "45 min (90 min)"], ["Chloroprocaine", "Rapid", "10 mg/kg (15 mg/kg)", "30 min (90 min)"], ["Etidocaine", "Rapid", "2.5 mg/kg (4 mg/kg)", "4 h (8 h)"],
  ["Prilocaine", "Medium", "5 mg/kg (7.5 mg/kg)", "90 min (360 min)"], ["Tetracaine", "Slow", "1.5 mg/kg (2.5 mg/kg)", "3 h (10 h)"]])
def _grp(name, items): return "".join((f"<tr><td rowspan=\"{len(items)}\"><b>{name}</b></td>" if i == 0 else "<tr>") + f"<td>{x}</td></tr>" for i, x in enumerate(items))
TN641 = ("<b>Neligan V6 Table 4.1. Commonly used agents in upper extremity regional anesthesia.</b><br>" + _TB +
  _grp("Lidocaine", ["Most widely used local anesthetic", "Prototype amide", "Can be used in almost any peripheral block", "1.5% or 2% with or without epinephrine is most commonly used for surgical anesthesia"]) +
  _grp("Mepivacaine", ["Intermediate duration", "Similar to lidocaine", "Less vasodilatation", "Ineffective as topical agent", "1.5% mepivacaine is the most commonly used agent in regional anesthesia"]) +
  _grp("Bupivacaine", ["One of the most commonly used local anesthetics in regional and infiltration anesthesia", "Long-acting", "High quality sensory anesthesia relative to motor blockade",
       "Most commonly used for epidural and spinal", "Refractory cardiac arrest with 0.75% concentration. Interaction with cardiac Na<sup>+</sup> channels &ldquo;fast in, slow out&rdquo;",
       "Disruption of atrioventricular nodal conduction", "Depression of myocardial contractility", "Indirect effects mediated by CNS", "Limitations on total dose of bupivacaine given"]) +
  _grp("Ropivacaine", ["Developed due to cardiotoxicity related to bupivacaine", "Long-acting", "Slightly less potent than bupivacaine", "Higher concentrations fastens its onset and density of block", "Reduced CNS/CV toxicity compared to bupivacaine"]) + "</table>")
TN642 = _tbl("Neligan V6 Table 4.2. Comparative pharmacology and current use of local anesthetics.", ["Classification and compounds", "pKa", "Non-ionized (%) at pH 7.4", "Potency<sup>a</sup>", "Max. dose (mg) for infiltration<sup>b</sup>",
  "Duration after infiltration (min)", "Topical", "Infiltration", "Intravenous regional", "Peripheral block", "Epidural", "Spinal<sup>c</sup>"], [
  _sec("Esters", 12),
  ["Procaine", "8.9", "3", "1", "500", "45-60", "No", "Yes", "No", "Yes", "No", "Yes"], ["Chloroprocaine", "8.7", "5", "2", "600", "30-60", "No", "Yes", "No", "Yes", "Yes", "Yes (?)"],
  ["Tetracaine", "8.5", "7", "8", "-", "-", "Yes", "No", "No", "No", "No", "Yes"],
  _sec("Amides", 12),
  ["Lidocaine", "7.9", "24", "2", "300", "60-120", "Yes", "Yes", "Yes", "Yes", "Yes", "Yes (?)"], ["Mepivacaine", "7.6", "39", "2", "300", "90-180", "No", "Yes", "No", "Yes", "Yes", "Yes (?)"],
  ["Prilocaine", "7.9", "24", "2", "400", "60-120", "No", "Yes", "Yes", "Yes", "Yes", "Yes (?)"], ["Bupivacaine, levobupivacaine", "8.1", "17", "8", "150", "240-480", "No", "Yes", "No", "Yes", "Yes", "Yes"],
  ["Ropivacaine", "8.1", "17", "6", "200", "240-480", "No", "Yes", "No", "Yes", "Yes", "Yes"]],
  "<sup>a</sup>Relative potencies vary based on experimental model or route of administration.<br><sup>b</sup>Dosage should take into account the site of injection, use of a vasoconstrictor, and patient-related factors.<br><sup>c</sup>Use of lidocaine, mepivacaine, prilocaine, and chloroprocaine for spinal anesthesia is controversial and evolving (see text).")

# Green's
TGR11 = ("<b>Green's Table 1.1. Characteristics of commonly used drugs.</b><br>" + _TB +
  "<tr><th rowspan=\"2\">Generic Name (Trade Name)</th><th colspan=\"2\">Concentration (g/dL)</th><th rowspan=\"2\">Maximum Dose (mg/kg)<sup>a</sup></th><th rowspan=\"2\">Approximate Duration</th></tr>"
  "<tr><th>Infiltration</th><th>Nerve Block</th></tr>"
  + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td></tr>" for a, b, c, d, e in [
    ("Procaine (Novocain)", "0.75", "1.5-3", "10-14", "45-90 min, short-acting"), ("Chloroprocaine (Nesacaine)", "0.75", "1.5-3", "12-15", ""),
    ("Lidocaine (Xylocaine)", "0.5", "1-2", "8-11", "1.5-3 h, medium-duration"), ("Mepivacaine (Carbocaine)", "0.5", "1-2", "8-11", ""),
    ("Tetracaine (Pontocaine)", "0.05", "0.15-0.2", "2", ""), ("Bupivacaine (Marcaine)", "0.25", "0.25-0.5", "2.5-3.5", "3-10 h, long-acting"), ("Ropivacaine (Naropin)", "0.25", "0.25-0.5", "2.5-3.5", "")])
  + "</table><br><sup>a</sup>Higher doses with the use of 1:200,000 epinephrine.")

# Review of PRS
TR11 = _tbl("Review of PRS Table 1.1. Clinical characteristics of intravenous induction agents.", ["Intravenous Induction Agent", "Dose (mg/kg)", "Comments", "Side Effects", "Situations Requiring Caution", "Relative Indications"], [
  ["Thiopental", "2-5", "Inexpensive; slow emergence after high doses", "Hypotension", "Hypovolemia; compromised cardiac function", "Suitable for induction in many patients"],
  ["Ketamine", "1-2", "Psychotropic side effects controllable with benzodiazepines; good bronchodilator; potent analgesic at subinduction doses", "Hypertension; tachycardia", "Coronary disease; severe hypovolemia", "Rapid sequence induction of asthmatics, patients in shock (reduced doses)"],
  ["Propofol", "1-2", "Burns on injection; good bronchodilator; associated with low incidence of postoperative nausea and vomiting", "Hypotension", "Coronary artery disease; hypovolemia", "Induction of outpatients; induction of asthmatics"],
  ["Etomidate", "0.1-0.3", "Cardiovascularly stable; burns on injection; spontaneous movement during induction", "Adrenal suppression (with continuous infusion)", "Hypovolemia", "Induction of patients with cardiac contractile dysfunction; induction of patients in shock (reduced doses)"],
  ["Midazolam", "0.15-0.3", "Relatively stable hemodynamics; potent amnesia", "Synergistic ventilatory depression with opioids", "Hypovolemia", "Induction of patients with cardiac contractile dysfunction (usually in combination with opioids)"]], _SAB)
TR12 = _tbl("Review of PRS Table 1.2. Important characteristics of inhalational agents.", ["Anesthetic", "Potency", "Speed of Induction and Emerging", "Suitability for Inhalational Inductions", "Sensitization to Catecholamines", "Metabolized (%)"], [
  ["Nitrous oxide", "Weak", "Fast", "Insufficient alone", "None", "Minimal"], ["Diethyl ether", "Potent", "Very slow", "Suitable", "None", "10"], ["Halothane", "Potent", "Medium", "Suitable", "High", "20+"],
  ["Enflurane", "Potent", "Medium", "Not suitable", "Medium", "&lt;10"], ["Isoflurane", "Potent", "Medium", "Not suitable", "Minimal", "&lt;2"], ["Sevoflurane", "Potent", "Rapid", "Suitable", "Minimal", "&lt;5"],
  ["Desflurane", "Potent", "Rapid", "Not suitable", "Minimal", "0.02"]], _SAB)
TR13 = _tbl("Review of PRS Table 1.3. Commonly used local anesthetic agents.", ["Agent", "Class", "Duration of Action (min)", "Recommended Dosage Guidelines (mg/kg)", "Maximum Total Damage (mg)"], [
  ["Procaine (Novocain)", "Ester", "15-60", "7", "35-600"], ["Chloroprocaine (Novocain)", "Ester", "15-30", "Without epinephrine: 11", "800"], ["", "", "", "With epinephrine: 14", "1000"],
  ["Lidocaine (Xylocaine)", "Amide", "30-60", "Without epinephrine: 4.5", "300"], ["", "", "120-360", "With epinephrine: 7", ""], ["Mepivacaine (Carbocaine)", "Amide", "45-90", "7", "400"],
  ["Bupivacaine (Marcaine)", "Amide", "120-240", "Without epinephrine: 2.5", "175"], ["", "", "180-420", "With epinephrine: 2.5-4", "225-400"], ["Prilocaine (Citanest)", "Amide", "30-90", "8", "500-600"]], _MUS)
TR14 = _tbl("Review of PRS Table 1.4. Commonly used agents for conscious sedation.", ["Agent", "Class", "Common Dosage Guidelines", "Side Effects"], [
  ["Midazolam", "Benzodiazepine", "0.5-1 mg every 5-10 min per patient alertness", "Respiratory depression, somnolence, amnesia"], ["Diazepam", "Benzodiazepine", "10-50 mg preoperatively", "Respiratory depression, somnolence"],
  ["Lorazepam", "Benzodiazepine", "0.5-2 mg per os 0.25-1 mg intravenously", "Respiratory depression, somnolence"],
  ["Ketamine", "Dissociative anesthetic", "200-750 mcg/kg bolus, followed by 5- to 20-mcg/kg/min infusion", "Hallucinogens, delirium, intracranial hypertension, increased respiratory secretions, cardiac simulation"],
  ["Clonidine", "Alpha-2 agonist", "0.1-0.2 mg preoperatively", "Hypotension, rebound tachycardia, flushing"], ["Fentanyl", "Opioid receptor agonist", "25-50 mcg every 5-10 min per patient alertness", "Respiratory depression, somnolence, nausea, vomiting"],
  _sec("Reversal Agents", 4),
  ["Flumazenil", "Benzodiazepine receptor antagonist", "0.2-mg incremental doses to maximum of 1 mg", "Dizziness, blurred vision, headache, nausea, flushing, injection-site pain, agitation"],
  ["Naloxone", "Opioid antagonist", "0.1- to 0.2-mg incremental doses every 2-3 min to desired degree of reversal", "Hypotension, hypertension, arrhythmias, dyspnea, pulmonary edema, agitation, flushing, nausea"]], _MUS)
_I = "&nbsp;&nbsp;&nbsp;"
TR15 = _tbl("Review of PRS Table 1.5. Commonly used antiemetic agents.", ["Drug Class", "Common Side Effects"], [
  _sec("Dopamine Receptor Antagonists (DA-2)", 2), ["Phenothiazines", "Sedation"], [_I + "Fluphenazine", "Dissociation"], [_I + "Chlorpromazine", "Extrapyramidal effects"], [_I + "Prochlorperazine", ""],
  ["Butyrophenones", ""], [_I + "Droperidol", ""], [_I + "Haloperidol", ""], ["Substituted benzamide", ""], ["Metoclopramide", ""],
  _sec("Antihistamines (H)", 2), ["Diphenhydramine", "Sedation"], ["Promethazine", "Dry mouth"],
  _sec("Anticholinergics", 2), [_I + "Scopolamine", "Sedation"], [_I + "Atropine", "Dry mouth"], ["", "Tachycardia"],
  _sec("Serotonin Receptor Antagonists", 2), [_I + "Ondansetron", "Headache"], [_I + "Dolasetron", ""],
  _sec("Corticosteroids", 2), [_I + "Dexamethasone", "Glucose intolerance"], [_I + "Methylprednisolone", "Altered wound healing"], [_I + "Hydrocortisone", "Immunosuppression"]], _SAB)
TR16 = _tbl("Review of PRS Table 1.6. Commonly used analgesics.", ["Agent", "Class", "Route", "Dosage Guidelines", "Maximum Daily Dosage", "Side Effects/Adverse Reactions"], [
  ["Acetaminophen", "NSAID", "PO, PR", "325-650 mg every 6-8 hr", "4000 mg", "Hepatic dysfunction in overdose; reduce dose in alcoholics"],
  ["Ibuprofen", "NSAID", "PO", "200-800 mg", "2400 mg", "Bleeding, gastrointestinal discomfort, renal failure"], ["Ketorolac", "NSAID", "IV", "30 mg every 8 hr", "90 mg", "Bleeding, gastrointestinal discomfort, renal failure"],
  ["Diclofenac", "COX-2 inhibitor", "PO", "75 mg BID", "150 mg", "Bleeding, gastrointestinal discomfort, renal failure"], ["Celecoxib", "COX-2 inhibitor", "PO", "100-200 mg BID", "200-400 mg", "Gastrointestinal discomfort, CV risk"],
  ["Rofecoxib", "GABA analog", "PO", "12.5 mg daily", "25 mg", "Gastrointestinal discomfort, CV risk"], ["Gabapentin", "GABA analog", "PO", "300-600 mg TID", "3600 mg (limit dose in renal failure patients)", "Dizziness, somnolence, peripheral edema"],
  ["Pregabalin", "Weak opioid", "PO", "75-150 mg BID", "300-450 mg", "Dizziness, somnolence, confusion, dry mouth, blurred vision"], ["Tramadol", "Weak opioid", "PO, IV, IM", "50-100 mg QID", "", "Sedation"],
  ["Codeine", "Weak opioid", "PO", "15-60 mg every 4 hr", "3 mg/kg/day", "Sedation"], ["Morphine", "Strong opioid", "IV", "1-2 mg every 2-4 hr", "", "Respiratory depression, nausea, vomiting"],
  ["Hydromorphone", "Strong opioid", "PO", "2-10 mg every 6 hr", "", "Respiratory depression, constipation, nausea, hypotension"], ["", "", "IV", "0.25-1 mg every 2-4 hr", "", ""],
  ["Acetaminophen/ hydrocodone", "Mixed", "PO", "500 mg/5 mg every 4-6 hr", "4000 mg acetaminophen", "Lightheadedness, dizziness, nausea, vomiting"]],
  _MUS + "<br>BID, twice daily; COX-2, cyclooxygenase-2; CV, cardiovascular; GABA, gamma-amniobutyric acid; IM, intramuscularly; IV, intravenously; NSAID, nonsteroidal antiinflammatory drug; PO, per os (by mouth); PR, per rectum; QID, four times daily; TID, three times daily.")
TR17 = _tbl("Review of PRS Table 1.7. American Society of Anesthesiologists (ASA) classification.", [], [
  ["ASA I", "Normal healthy patient without active disease"], ["ASA II", "Patient with mild systemic disease (e.g., hypertension under medical control)"], ["ASA III", "Patient with severe systemic disease"],
  ["ASA IV", "Patient with severe systemic disease that is a constant threat to life"], ["ASA V", "Patient who is moribund and not expected to survive without surgery"], ["ASA VI", "Patient who has been declared brain dead for organ donation"]],
  "Reprinted from Halperin B. Chapter 8: Patient safety in plastic surgery. In: Neligan PC, ed. <i>Plastic Surgery</i>. 3rd ed. China: Elsevier; 2013:124-136.")

# Operative Techniques P3-01
TOT1 = ("<b>Operative Techniques Table 1. Anesthetics used for local infiltration.</b><br>" + _TB +
  "<tr><th rowspan=\"2\">Anesthetic</th><th rowspan=\"2\">Onset (min)</th><th colspan=\"2\">Duration (min)</th><th colspan=\"2\">Max Recommended Dose (Adults)</th></tr>"
  "<tr><th>Without Epinephrine</th><th>With Epinephrine</th><th>Without Epinephrine</th><th>With Epinephrine</th></tr>"
  "<tr><td colspan=\"6\">Amides</td></tr>"
  + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td><td>{f}</td></tr>" for a, b, c, d, e, f in [
    ("Articaine", "2-4", "30-120", "60-240", "5.0 mg/kg or 350 mg", "7.0 mg/kg or 500 mg"), ("Bupivacaine", "2-10", "120-240", "240-480", "2.5 mg/kg or 175 mg", "3.0 mg/kg or 225 mg"),
    ("Etidocaine", "3-5", "200", "240-360", "4.5 mg/kg or 300 mg", "6.5 mg/kg or 400 mg"), ("Lidocaine", "&lt;1", "30-120", "60-400", "4.5 mg/kg or 300 mg", "7.0 mg/kg or 500 mg"),
    ("Mepivacaine", "3-20", "30-120", "60-400", "6.0 mg/kg or 400 mg", "7.0 mg/kg or 550 mg"), ("Prilocaine", "5-6", "30-120", "60-400", "7.0 mg/kg or 400 mg", "10.0 mg/kg or 600 mg")])
  + "<tr><td colspan=\"6\">Esters</td></tr>"
  + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td><td>{f}</td></tr>" for a, b, c, d, e, f in [
    ("Chloroprocaine", "5-6", "30-60", "N/A", "11.0 mg/kg or 800 mg", "14.0 mg/kg or 1000 mg"), ("Procaine", "5", "15-90", "30-180", "10.0 mg/kg", "14.0 mg/kg"),
    ("Tetracaine", "7", "120-240", "240-480", "2.0 mg/kg", "2.0 mg/kg")])
  + "</table><br>Reprinted from Kouba DJ, LoPiccolo MC, Alam M, et al. Guidelines for the use of local anesthesia in office-based dermatologic surgery. <i>J Am Acad Dermatol</i>. 2016;74:1201-1219; copyright &copy; 2016, with permission from Elsevier.")
TOT2 = _tbl("Operative Techniques Table 2. Common tumescent analgesia fluid formula.", ["Medication", "Dose Range", "Commonly Used Dose (per 1000 mL 0.9% Normal Saline or Lactated Ringer Solution)"], [
  ["Lidocaine", "10 mL of 1% to 60 mL of 2%", "50 mL of 1% (500 mg)"], ["Epinephrine (1:100 000)", "0.5-2 mL of 1:100 000", "1 mL of 1:100 000 (1 mg)"], ["Sodium bicarbonate (8.4%)", "10-12.5 mL", "10 mL of 8.4% (840 mg)"]],
  "From Gutowski KA. Tumescent analgesia in plastic surgery. <i>Plast Reconstr Surg</i>. 2014;134:50S-57S.")

# ---- correct the three tables the Oct 4 run recreated, on the Oct 4 cards that carry them (logged below in NOTES)
_OLD = {"g": T1[:-len(G)], "m": TS[:-len(M)], "j": TA[:-len(J)]}
_NEWT = {"g": T111, "m": TM101, "j": TJ121}
_fixed = []
for _c in NEW:
    for _k2 in "gmj":
        if _OLD[_k2] in _c.get(_k2, ""):
            _c[_k2] = _c[_k2].replace(_OLD[_k2], _NEWT[_k2]); _fixed.append((_gmo.get(upd.norm(_c["t"])), _k2))
assert len(_fixed) == 7, _fixed   # Table 11.1 on 4 dose cards, Table 10-1 on 2 fiber cards, Table 12.1 on the ASA card

# ---------------- figure and table library: key -> (column, html, identity, tags)
K = {}
def _fig(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
def _k(key, col, cap, file, w=450, tags=()): K[key] = (col, _fig(cap, file, w), file, list(tags))
def _t(key, col, html, ident, tags=()): K[key] = (col, html, ident, list(tags))
def _s(key, col, text, ident, tags=()): K[key] = (col, text, ident, list(tags))

# tables
for _key, _col, _h, _id, _tg in [("T111", "g", T111, "Table 11.1.", []), ("T112", "g", T112, "Table 11.2.", []), ("T113", "g", T113, "Table 11.3.", []), ("T114", "g", T114, "Table 11.4.", []),
    ("TJ121", "j", TJ121, "Table 12.1.", [TJ12]), ("TJ122", "j", TJ122, "Table 12.2.", [TJ12]), ("TJ123", "j", TJ123, "Table 12.3.", [TJ12]), ("TJ124", "j", TJ124, "Table 12.4.", [TJ12]), ("TJ125", "j", TJ125, "Table 12.5.", [TJ12]),
    ("TM101", "m", TM101, "Table 10-1.", [TM10]), ("TM102", "m", TM102, "Table 10-2.", [TM10]), ("TM103", "m", TM103, "Table 10-3.", [TM10]), ("TM104", "m", TM104, "Table 10-4.", [TM10]),
    ("TN102", "a", TN102, "Neligan V1 Table 10.2.", []), ("TN103", "a", TN103, "Neligan V1 Table 10.3.", []), ("TN106", "a", TN106, "Neligan V1 Table 10.6.", []),
    ("TN241", "a", TN241, "Neligan V2 Table 4.1.", []), ("TN261", "a", TN261, "Neligan V2 Table 6.1.", []), ("TN641", "a", TN641, "Neligan V6 Table 4.1.", []), ("TN642", "a", TN642, "Neligan V6 Table 4.2.", []),
    ("TGR11", "a", TGR11, "Green's Table 1.1.", [TGR1]),
    ("TR11", "a", TR11, "Review of PRS Table 1.1.", [TRV1]), ("TR12", "a", TR12, "Review of PRS Table 1.2.", [TRV1]), ("TR13", "a", TR13, "Review of PRS Table 1.3.", [TRV1]), ("TR14", "a", TR14, "Review of PRS Table 1.4.", [TRV1]),
    ("TR15", "a", TR15, "Review of PRS Table 1.5.", [TRV1]), ("TR16", "a", TR16, "Review of PRS Table 1.6.", [TRV1]), ("TR17", "a", TR17, "Review of PRS Table 1.7.", [TRV1]),
    ("TOT1", "a", TOT1, "Operative Techniques Table 1. Anesthetics used for local infiltration.", [OT301]), ("TOT2", "a", TOT2, "Operative Techniques Table 2. Common tumescent", [OT301])]:
    _t(_key, _col, _h, _id, _tg)

# Grabb (11.1 to 11.4 are in the collection from the Oct 4 run; 11.5 is new)
_k("G111", "g", "Figure 11.1. American Society of Regional Anesthesia and Pain Medicine lipid emulsion protocol for local anesthetic toxicity.", "GrabbSmith9_ch11_fig11.1.png", 480)
_k("G112", "g", "Figure 11.2. Location of nerves for minor nerve blocks of the face.", "GrabbSmith9_ch11_fig11.2.png", 420)
_k("G113", "g", "Figure 11.3. The ear, its sensory nerves, and cutaneous dermatomes.", "GrabbSmith9_ch11_fig11.3.png", 450)
_k("G114", "g", "Figure 11.4. Location of nerves in the hand and wrist and where to perform blocks. A, digital nerves at the A1 pulley. B, median and ulnar nerves at the wrist. C, radial sensory nerve at the radial styloid.", "GrabbSmith9_ch11_fig11.4.png", 600)
_k("G115", "g", "Figure 11.5. Supraclavicular regional block. A. Ultrasound-guided placement of the catheter above the clavicle. B. Ultrasound image of the block demonstrating needle placement, the location of the nerves of the supraclavicular plexus, and the subclavian artery.", "GrabbSmith9_ch011_fig11.5.png", 500)
# Janis 12
_k("J121", "j", "Figure 12.1. Sequence of local anesthetic blockade.", "Janis_ch012_fig12.1.png", 450, [TJ12])
_k("J122", "j", "Figure 12.2. Ester and amide bonds.", "Janis_ch012_fig12.2.png", 380, [TJ12])
_k("J123", "j", "Figure 12.3. Features of local anesthetic toxicity with increasing plasma concentration.", "Janis_ch012_fig12.3.png", 380, [TJ12])
# Michigan 10
for _n, _cap in [("1", "Median nerve block."), ("2", "Ulnar nerve block."), ("3", "Radial sensory nerve block."), ("4", "Digital block&mdash;Dorsal approach."),
                 ("5", "Digital block&mdash;Volar approach."), ("6", "Digital block&mdash;Sheath approach."), ("7", "Supraorbital, infraorbital, and mental nerve block."),
                 ("8", "Intercostal nerve block. The star indicates site of injection.")]:
    _k("M10" + _n, "m", f"Figure 10-{_n}. {_cap}", f"Michigan_ch010_fig10.{_n}.png", 450, [TM10])
# Neligan
_k("N101", "a", "Neligan V1 Figure 10.1. Images of ultrasound-guided pectoral nerves block (PEC). (A) PEC 1 block. (B) PEC 2 block. This block is typically performed first. The needle tip initially touches the fourth rib prior to injection of local anesthetic. PMM, Pectoralis major muscle; PMm, pectoralis minor muscle; SAM, serratus anterior muscle; LA, local anesthetic.", "Neligan_V1_chV1-10_fig10.1.png", 380)
_k("N102", "a", "Neligan V1 Figure 10.2. To perform pectoral plane nerve block (PEC I) a linear high-frequency ultrasound transducer is placed in the transverse plane just below the midpoint of the clavicle ... to identify the pectoralis major and pectoralis minor muscles as well as the thoracoacromial vessels that lie in the plane between the two muscles. The fourth rib will be the needle target for the PEC 2 block.", "Neligan_V1_chV1-10_fig10.2.png", 420)
_k("N103", "a", "Neligan V1 Figure 10.3. Transversus abdominis plane block anatomy. EO, external oblique; IO, internal oblique; LD, latissimus dorsi; PM, psoas major; QL, quadratus lumborum; TA, transversus abdominis muscle.", "Neligan_V1_chV1-10_fig10.3.png", 500)
_k("N104", "a", "Neligan V1 Figure 10.4. (A) Ultrasound-guided transversus abdominis plane (TAP) block performed intraoperatively. (B) Ultrasound image of TAP anatomy. (C) The external anatomy and probe position for TAP block.", "Neligan_V1_chV1-10_fig10.4.png", 600)
_k("N51", "a", "Neligan V2 Figure 5.1. General regions for commonly performed nerve blocks of the face.", "Neligan_V2_chV2-5_fig5.1.png", 500)
_k("N52", "a", "Neligan V2 Figure 5.2. The infraorbital nerve block and optimal access. (A) The entry point of the isthmus to best enter the skin. (B) The general direction of the foramen, which has a caudal/medial trajectory from deep to superficial. (C) Infraorbital nerve, which lies in a line drawn down directly below the medial limbus. (D) Needle entering at the isthmus and in close proximity to the foramen.", "Neligan_V2_chV2-5_fig5.2.png", 450)
_k("N53", "a", "Neligan V2 Figure 5.3. The author&rsquo;s access for both the infraorbital and supraorbital, supratrochlear, and infratrochlear nerve blocks. (A) The needle entering at the isthmus and positioned toward the infraorbital foramen. (B) The author&rsquo;s finger protecting the globe and entering the medial third of the brow to block the supraorbital, supratrochlear, and infratrochlear nerves.", "Neligan_V2_chV2-5_fig5.3.png", 500)
_k("N54", "a", "Neligan V2 Figure 5.4. The pertinent anatomy and mental nerve and mental nerve plus block (nerve to the mylohyoid). (A) The generally palpable and sometimes visible mental nerve. (B) Mental nerve exiting the foramen and the nerve to the mylohyoid entering from the neck to innervate a portion of the chin pad. (C) The preferred method for the mental and mental plus nerve blocks.", "Neligan_V2_chV2-5_fig5.4.png", 450)
_k("N55", "a", "Neligan V2 Figure 5.5. Location and distribution of the zygomaticotemporal nerve and zygomaticofacial nerves. (A) Injection point of the zygomaticotemporal block. The entry point to this block is 15-20 mm lateral and 6-12 mm cephalad to the lateral canthus. To block the zygomaticofacial nerve, local anesthetic should be placed on the outer surface of the lateral orbital rim, just above the periosteum. (B) Relative distribution of the zygomaticofacial nerve (ZF) and infraorbital nerve (IO).", "Neligan_V2_chV2-5_fig5.5.png", 300)
_k("N56", "a", "Neligan V2 Figure 5.6. Location of the great auricular nerve and transverse cervical nerves. (A) Reproducible location of great auricular nerve at Erb&rsquo;s point, which is 6.5 cm below the external ear at the midpoint of the sternocleidomastoid (SCM) muscle. (B) The branches of the transverse cervical nerves. It is important to note that this injection should be placed at the anterior border of the SCM, deep to the platysma.", "Neligan_V2_chV2-5_fig5.6.png", 500)
_k("N61", "a", "Neligan V2 Figure 6.1. Chemical structure of local anesthetics.", "Neligan_V2_chV2-6_fig6.1.png", 380)
_k("N641", "a", "Neligan V6 Figure 4.1. Brachial plexus anatomy.", "Neligan_V6_chV6-4_fig4.1.png", 550)
_k("N642", "a", "Neligan V6 Figure 4.2. Upper extremity nerve innervation (arm pronated).", "Neligan_V6_chV6-4_fig4.2.png", 450)
_k("N643", "a", "Neligan V6 Figure 4.3. Upper extremity nerve innervation (arm supinated).", "Neligan_V6_chV6-4_fig4.3.png", 450)
_k("N647", "a", "Neligan V6 Figure 4.7. (A,B) Functional anatomy and (C) technique of axillary block.", "Neligan_V6_chV6-4_fig4.7.png", 500)
# Green's 1
for _n, _cap, _w in [("1.1", "Brachial plexus, showing the relationship of the roots, trunks, divisions, and cords to bony landmarks. Inf., Inferior; Mid., middle; Sup., superior.", 400),
                     ("1.6", "Cross-sectional view of the axillary nerve block.", 450), ("1.10", "Surface anatomy for median nerve block at the wrist.", 400),
                     ("1.11", "Surface anatomy for ulnar nerve block at the wrist.", 400), ("1.12", "Surface anatomy for radial nerve block at the wrist.", 400),
                     ("1.13", "Relationship and distribution of the digital nerves. Note that in the small finger, the dorsal digital nerve extends to the top of the digit; in the median nerve distribution, the volar nerve supplies the dorsum of the digit distal to the proximal interphalangeal joint.", 500),
                     ("1.14", "Transthecal digital nerve block. Needle is advanced into the flexor tendon sheath (A) until it contacts the bony surface (B).", 500),
                     ("1.15", "Transmetacarpal digital nerve block.", 350),
                     ("1.16", "Subcutaneous digital nerve block. A, The needle is inserted along one side of the flexor tendon sheath to block the volar nerve (B). C, The dorsal digital nerve is anesthetized with a superficial skin wheal. D, The opposite volar nerve is blocked using the same technique. Care is taken to ensure that local anesthetic is not injected fully circumferentially around the finger.", 350)]:
    _k("GR" + _n.replace(".", ""), "a", f"Green's Figure {_n}. {_cap}", f"Greens_ch001_fig{_n}.png", _w, [TGR1])
# Operative Techniques
_k("OT31", "a", "Operative Techniques Figure 1. Trigeminal and cervical plexus nerve distribution.", "OpTech_chP3-01_fig1.png", 550, [OT301])
_k("OT3T2", "a", "Operative Techniques Tech Fig 2. Supraorbital nerve block.", "OpTech_chP3-01_figT2.png", 300, [OT301])
_k("OT3T3", "a", "Operative Techniques Tech Fig 3. Intraoral approach to infraorbital nerve block.", "OpTech_chP3-01_figT3.png", 300, [OT301])
_k("OT3T4", "a", "Operative Techniques Tech Fig 4. Intraoral approach to mental nerve block.", "OpTech_chP3-01_figT4.png", 300, [OT301])
for _f, _cap, _w in [("1", "Median nerve anatomy at volar wrist.", 400), ("2", "Ulnar neurovascular bundle anatomy at volar wrist.", 400), ("3", "Superficial branch of the radial nerve anatomy at the radial wrist.", 300),
                     ("4", "Dorsal hand sensory innervation.", 400), ("5", "Palmar (A) and dorsal (B) hand injection volumes.", 500),
                     ("T1", "Middle finger volar subcutaneous block. Note tumescence radial and ulnar to the flexor tendon sheath in A. Note the needle is in the subcutaneous tissue superficial to the flexor tendon sheath in B.", 500),
                     ("T2", "Dorsal transmetacarpal block.", 500), ("T3", "A. Transthecal digital block. B. Cross-section view.", 500), ("T4", "Median nerve block at wrist.", 450),
                     ("T5", "Ulnar nerve block at wrist.", 450), ("T6", "WALANT injection for trigger finger.", 450), ("T7", "Trigger finger release demonstrates hemostasis without tourniquet.", 450)]:
    _lab = f"Tech Fig {_f[1:]}" if _f.startswith("T") else f"Figure {_f}"
    _k("OT6" + _f, "a", f"Operative Techniques {_lab}. {_cap}", f"OpTech_chP6-01_fig{_f}.png", _w, [OT601])
_k("O262", "a", "Operative Techniques Figure 2. Typical setup for Bier block anesthesia. Note the intravenous line in the dorsum of the hand and the double tourniquet.", "OpTech_chP6-26_fig2.png", 450, [OT626])
# Netter
for _p, _tt in [(9, "Cutaneous nerves of head and neck."), (59, "Mandibular nerve (CN V3)."), (61, "Ophthalmic (CN V1) and maxillary (CN V2) nerves."), (140, "Cervical plexus: schema."),
                (180, "Muscles of back: superficial layer."), (197, "Intercostal nerves and arteries."), (260, "Nerves of anterior abdominal wall."), (261, "Thoracoabdominal nerves."),
                (420, "Brachial plexus: schema."), (452, "Flexor tendons, arteries, and nerves at wrist."), (456, "Arteries and nerves of hand: palmar views."),
                (459, "Nerves and arteries of dorsal hand and wrist."), (462, "Cutaneous innervation of wrist and hand."), (465, "Musculocutaneous nerve: anterior view.")]:
    _k(f"NP{_p}", "n", f"Netter Plate {_p}. {_tt}", f"Netter_plate{_p}.png", 500)

# generated diagrams (tier 3: no textbook figure shows these facts), each with the source passage whose words it draws
S_TUM = "Injection to sites above the clavicle (highly vascular areas) typically demonstrates peak plasma concentrations 6 hours after administration but can peak as late as 10 to 14 hours. Peak concentrations in areas injected below the clavicles (less vascular areas) typically occur at 12 hours but may peak as late as 12 to 24 hours after infiltration." + G
S_LIP = "Exparel uses proprietary multivesicular liposomal technology to encapsulate bupivacaine and release the agent over 72 hours from a single injection. Nonbupivacaine local anesthetics facilitate the release of the encapsulated bupivacaine, thus hastening rises in drug levels." + G
S_EPI = "Typical epinephrine concentrations in anesthetic solutions = 1:400,000 (2.5 &micro;g/mL), 1:200,000 (5 &micro;g/mL), 1:100,000 (10 &micro;g/mL), and 1:50,000 (20 &micro;g/mL). Plain epinephrine comes in either 1:1,000 (1 mg/mL) or 1:10,000 (0.1 mg/mL) concentration vials." + M
S_MET = "Methemoglobinemia can be caused by prilocaine&rsquo;s metabolite, o-toluidine. It manifests as shortness of breath, cyanosis, mental status changes, headache, fatigue, dizziness, and loss of consciousness. Arterial blood with elevated methemoglobin levels has a characteristic chocolate-brown color. Methemoglobinemia: administer 100% supplemental oxygen. Methylene blue 1% solution 1 to 2 mg/kg IV, administered slowly over 5 minutes." + M
S_SED = "Minimal sedation is described as a drug-induced state of cognitive impairment, but one in which patients retain airway reflexes, ventilation, and cardiovascular function. Moderate sedation produces a state of depression of the CNS but with maintenance of purposeful responses to verbal or painful stimuli. The airway is typically unaffected and spontaneous ventilation remains intact. Deep sedation describes a state where the patient does not respond to verbal or painful cues. The patient may require interventions to maintain an airway and ventilation. As the level of sedation increases, the risk of adverse events including mortality increases as well." + G
S_ASA = "Patients who are ASA 1 or 2 are good candidates for conscious sedation in an office or emergency room setting. ASA 3 and 4 patients may have conscious sedation, but it should be performed in a well-controlled environment (e.g., operating room) with constant monitoring by anesthesia personnel." + J
S_MH = "Malignant hyperthermia: life-threatening hypermetabolic event that occurs after exposure to inhalational anesthetics (e.g., halothane, enflurane, isoflurane, sevoflurane) and depolarizing muscle relaxants (e.g., succinylcholine). Autosomal dominant inheritance with variable penetrance. Clinical manifestations: fever, tachycardia, arrhythmia, acidosis, muscle rigidity, tachypnea, skin flushing, hypotension, rhabdomyolysis, increased end-tidal CO2. Characterized by increased end-tidal CO2, hyperkalemia, hyperphosphatemia, and metabolic acidosis. Treatment: hyperventilation with 100% oxygen, dantrolene administration, termination of surgery, and supportive care." + RV
S_PONV = "PONV affects approximately one-third of all surgical patients. Multifactorial etiology and includes the chemoreceptor trigger zone within the brain stem. The chemoreceptor trigger zone has receptors for dopamine, acetylcholine, histamine, and serotonin. Risk factors: female sex, nonsmoking status, history of PONV, history of opioid-induced nausea and vomiting, inhalational anesthetics, long operative duration, and young age. Treatment is pharmacologic, with a focus on prophylaxis in high-risk patients." + RV
S_EMLA = "Consists of a eutectic mixture of 2.5% lidocaine and 2.5% prilocaine formulated as an oil-in-water emulsion. Acceptable dermal analgesia is achieved 1 hour after application. Anesthesia reaches a maximum at 2 to 3 hours and persists for 1 to 2 hours after removal. Absorption is improved when applied under an occlusive dressing." + M
_s("S_TUM", "g", S_TUM, "can peak as late as 10 to 14 hours"); _s("S_LIP", "g", S_LIP, "release the agent over 72 hours from a single injection. Nonbupivacaine")
_s("S_EPI", "m", S_EPI, "Plain epinephrine comes in either"); _s("S_MET", "m", S_MET, "chocolate-brown color"); _s("S_SED", "g", S_SED, "Deep sedation describes a state")
_s("S_ASA", "j", S_ASA, "good candidates for conscious sedation in an office", [TJ12]); _s("S_MH", "a", S_MH, "life-threatening hypermetabolic event", [TRV1])
_s("S_PONV", "a", S_PONV, "chemoreceptor trigger zone has receptors", [TRV1]); _s("S_EMLA", "m", S_EMLA, "Anesthesia reaches a maximum at 2 to 3 hours", [TM10])
for _key, _file, _src, _cap, _w in [
    ("GTUM", "Gen_ch011_tumescent_peaks.png", "Grabb Ch. 11", "Timing of peak plasma lidocaine after tumescent infiltration above and below the clavicles.", 500),
    ("GLIP", "Gen_ch011_liposomal_bupivacaine.png", "Grabb Ch. 11", "Liposomal bupivacaine release and the effect of non-bupivacaine local anesthetics.", 480),
    ("GEPI", "Gen_ch011_epinephrine_concentrations.png", "Michigan Ch. 10", "Epinephrine concentrations in anesthetic solutions and in plain vials.", 450),
    ("GMET", "Gen_ch011_methemoglobinemia.png", "Michigan Ch. 10", "Methemoglobinemia from prilocaine: cause, signs, and treatment.", 500),
    ("GSED", "Gen_ch011_sedation_continuum.png", "Grabb Ch. 11", "Minimal, moderate, and deep sedation.", 500),
    ("GASA", "Gen_ch011_asa_sedation.png", "Janis Ch. 12", "ASA physical status and the setting for conscious sedation.", 500),
    ("GMH", "Gen_ch011_malignant_hyperthermia.png", "Review of PRS Ch. 1", "Malignant hyperthermia: triggers, clinical manifestations, findings, and treatment.", 550),
    ("GPONV", "Gen_ch011_ponv.png", "Review of PRS Ch. 1", "Postoperative nausea and vomiting: risk factors, the chemoreceptor trigger zone, and treatment.", 500),
    ("GEMLA", "Gen_ch011_emla_timeline.png", "Michigan Ch. 10", "EMLA onset and duration.", 450),
    ("GKET", "Gen_ch011_ketorolac_bleeding.png", "the ASPS in-service rationale", "Ketorolac and bleeding time.", 400)]:
    _k(_key, "a", f"Diagram (generated from {_src}). {_cap}", _file, _w, [GENT])

# ---------------- assignments: every chapter note, most relevant first
_PH = ["N61", "J122"]                                     # structure figures for the pharmacology cards
_DOSE = ["J123", "T111", "T112", "T113", "T114", "TM104", "TJ124", "TN106", "TN241", "TN261", "TN642", "TGR11", "TR13", "TOT1"]
_FING = ["OT6T6", "OT65", "OT6T1", "OT6T2", "OT6T3", "GR113", "GR114", "GR115", "GR116", "M104", "M105", "M106", "G114", "NP456"]
_MH = ["GMH", "S_MH", "TR12"]
_PONV = ["GPONV", "S_PONV", "TR15"]
_SED = ["GSED", "S_SED"]
ASSIGN = {
 # tumescent
 "wQb;dlINYx": ["TOT2", "GTUM", "S_TUM"], "I}6FX<W#zS": ["GTUM", "S_TUM", "TOT2"], "H}e9l;1CCK": ["TOT2", "GTUM", "S_TUM", "TOT1"],
 "qM!X=$OGHB": ["GTUM", "S_TUM", "TOT2"], "kf+q/;<fF&": ["GTUM", "S_TUM", "TOT2"], "EwNYE5jpyT": ["GTUM", "S_TUM", "J123", "TOT2"],
 # pharmacology
 "OyCBI$AqKW": _PH + ["TN642"],
 "4vk3yi0lcK": _PH + ["TN642", "TM104"], "Mx/gt2K1Rh": _PH + ["TM104", "TM103", "TN642"], "zslJSTAZSi": _PH + ["TM104", "TJ124", "TN642"],
 "//4kI9TU7X": _PH + ["TN642", "TM104"], "IHGlxMnu+J": _PH + ["TN642"], "mt2Jkisy2T": _PH + ["TN642"],
 "jZ1zpXPtW4": ["J122", "N61", "TM103", "TJ124", "TN642"], "hwbboRIhxY": ["J122", "N61", "TM103", "TJ124", "TN642"],
 "usn2g4hOAX": ["J122", "N61", "TJ124", "TM104", "TN642"], "uD8v68Xn07": ["J122", "N61", "TM103", "TJ124"], "Y21pA/IZY3": ["J122", "N61", "TM103"],
 "Vo7C9the50": ["J122", "N61", "TM103", "TJ124"], "MvVd8K4z6H": ["J122", "N61"],
 "ApIdqgG7b6": ["GMET", "S_MET", "TM104", "TJ124"], "e89psvIvfN": ["GMET", "S_MET"],
 "DwagMh8zvq": ["J123", "TN641", "TN642", "TM104"], "vKw8nf6A/l": ["J123", "TN641", "TN642", "TM104"],
 # nerve fibers
 "ITtlLRJpJ+": ["J121", "TM101", "TM102", "TJ123"], "gwB4GpdkpV": ["J121", "TM101", "TM102", "TJ123"],
 # doses
 "P5zBgSKivy": _DOSE, "huKRkpfITn": _DOSE, "MN/SZa+XPV": _DOSE, "+YoQaXTkQ+": _DOSE, "Nl/A60ob2Z": ["J123", "TN106", "T111", "TM104", "TJ124"],
 # epinephrine
 "NEimlPdBqv": ["GEPI", "S_EPI", "TOT2"], "nafz+78u5d": ["GEPI", "S_EPI", "T111", "TN106", "TM104"], "M/IMXvNHL6": ["OT6T7", "OT6T6", "GEPI", "S_EPI"],
 "Yt1HYDpJdi": _FING, "NxrTkH1BnI": ["OT6T6", "OT65", "GR113", "M104", "M105", "NP456"], "u84fVpAbq6": ["OT6T6", "OT65", "GR113", "M104", "NP456"],
 # toxicity
 "8KkQEGSQ43": ["J123", "G111"], "yXIUHU0Cpg": ["J123", "G111"], "peZWyl6344": ["G111", "J123"], "Wk4v0w1Nor": ["G111", "J123"], "l8K5M8Ei4F": ["G111", "J123"],
 "GN/4XoXPUq": ["G111", "J123"],
 # liposomal bupivacaine
 "EVCsDBVyRa": ["GLIP", "S_LIP"], "g9T/Pdtqj4": ["GLIP", "S_LIP"], "s3foArSnLh": ["GLIP", "S_LIP"], "AhQe+kN/z+": ["GLIP", "S_LIP"],
 # truncal blocks
 "pcFPsmif7q": ["N103", "N104", "NP261", "NP260"], "LhcC6N02v9": ["NP261", "NP260", "N103", "N104"], "2p27EHwTup": ["NP180", "N103", "N104"],
 "Wcm+vG/iBT": ["NP180", "N103"], "9ZxUwIafMF": ["N101", "N102"], "zuby6p2hI9": ["N101", "N102"], "7QcziuTzAG": ["M108", "NP197"],
 # brachial plexus and Bier block
 "EvYAuSZ8a7": ["N647", "GR16", "N641", "GR11", "NP465", "NP420", "G115", "T114", "TN641"],
 "QXHPPOUE2v": ["O262", "TJ124", "TN642"], "BXXpX6UcSf": ["O262"], "D+qly8uEB9": ["O262", "J123"],
 # wrist blocks
 "3a6HqcwTaz": ["M102", "GR111", "OT62", "OT6T5", "NP452", "M101", "GR110", "OT61", "OT6T4", "N643", "T113"],
 "ACw4GCWpwZ": ["OT64", "NP462", "NP459", "M102", "N642", "N643"], "2sGF6Nou5a": ["M103", "GR112", "OT63", "OT64", "NP462", "NP459", "N642"],
 # face and ear blocks
 "EPj76F4J9f": ["M107", "OT3T2", "N53", "N51", "OT31", "NP61", "NP9", "N55"], "G4bMFtMgPP": ["M107", "N52", "OT3T3", "N53", "N51", "OT31", "NP61"],
 "JSWjeBQbwK": ["N52", "OT3T3", "M107", "G112", "OT31", "NP61"], "60chiaqWZ5": ["OT3T4", "N54", "M107", "N51", "NP59"],
 "1aYiSVmCv0": ["N56", "NP140", "OT31", "NP9"], "6GZOEpvHw2": ["OT31", "NP9"],
 # topical
 "0lnvh8X6ae": ["GEMLA", "S_EMLA", "TJ125"], "joZM6sgXiV": ["GEMLA", "S_EMLA", "TJ125"],
 # sedation
 "AJc2eT6OTN": _SED, "b79rgPYB/V": ["GASA", "S_ASA", "TJ121", "TR17"], "tK3cGRiHx+": _SED + ["TJ122", "TR11", "TR14"], "S0J/3oQjow": _SED + ["TJ122", "TR14", "TR11"],
 "l8X9GYy7PS": _SED + ["TJ122", "TR11"], "1xNjPrVv3h": _SED + ["TR14", "TJ122"],
 # malignant hyperthermia and succinylcholine
 "oMju7707/0": _MH, "LDpP9AT15v": _MH, "CZl6If3CL+": _MH, "pmO2paEU2G": _MH, "JXcs+hGgUm": _MH, "SPoQHwV9AU": _MH, "nU3CoT37Ep": _MH, "idl4B0VcLZ": _MH, "KZJnACMcFu": _MH,
 "dI16gP3pyd": ["GMH", "S_MH"],
 # PONV and analgesics
 "h7CTiH4pc6": _PONV, "BVD7UTDmmn": _PONV, "/1PsurUBmf": _PONV,
 "YflJzhW4SE": ["GKET", "TN102", "TN103", "TR16"],
}
figrun.apply(11, NEW, UPD, K, ASSIGN)

# Oct 4 hand-written and earlier notes that carried the old tables are not NEW cards: none (checked: all 7 are Oct 4 NEW cards, corrected above)
FIGSCOPE = ["grabb 11", "janis 12", "michigan 10", "neligan V2-5", "neligan V2-6", "optech P6-01",
            "netter 9", "netter 59", "netter 61", "netter 140", "netter 180", "netter 197", "netter 260", "netter 261", "netter 420", "netter 452", "netter 456", "netter 459", "netter 462", "netter 465"]
TBLSCOPE = ["grabb 11", "janis 12", "michigan 10", "neligan V2-5", "neligan V2-6", "neligan V6-4", "greens 1", "optech P3-01"]
FIGSKIP = {}
TBLSKIP = {
 "neligan5_2:V2-5:tbl5.1": "index of the facial nerve blocks the chapter describes with their section numbers in the chapter; no landmark, dose or anatomy beyond the nerve names",
}
NOTES += [
 "2026-10-21 figure rerun (Card Instructions v15, U.9): every one of the 89 chapter notes now carries at least one image; no Text or Extra was changed and no card was added.",
 "Tables corrected on the Oct 4 cards (resource fields only, each re-typed from the page): Grabb Table 11.1 on P5zBgSKivy, huKRkpfITn, MN/SZa+XPV, +YoQaXTkQ+ (column heads had been reworded to 'Plain max dose' etc.; book heads and the source line restored, no value changed); Michigan Table 10-1 on ITtlLRJpJ+ and gwB4GpdkpV (rows had been split into invented 'Function lost / Fibers' columns; now the book's four rows); Janis Table 12.1 on b79rgPYB/V (every example and 'for donor purposes' had been dropped; restored).",
 "Left open for a later ch 11 gap-fill update run (Kim, 2026-10-21; no card covers these topics yet): Janis ch13 Figures 13.1 to 13.3 and Tables 13.1, 13.2 (pain management, MMA, ERAS); Neligan V1-10 Figures 10.5 to 10.7 (paravertebral, spinal, epidural) and Tables 10.1, 10.4, 10.5, 10.7; Neligan V2-4 Tables 4.2, 4.3 (multimodal analgesia); Neligan V6-4 Figures 4.4 to 4.6 (interscalene, supraclavicular, infraclavicular); Green's Figures 1.2 to 1.5 (interscalene, supraclavicular, infraclavicular), 1.8, 1.9 (elbow blocks), 1.17 (neurologic deficit after a block); Operative Techniques P3-01 Tech Fig 1 (injection angle) and P7-01 to P7-04 (femoral, adductor canal, popliteal, ankle and epidural blocks, with Tables 1 and 2 of P7-04); Review of PRS Table 1.8 (levels of evidence, practice management half of that chapter). These chapters are therefore not in this run's FIGSCOPE/TBLSCOPE; their figures and tables that do have a card (Neligan V1 10.1 to 10.4 and Tables 10.2, 10.3, 10.6; Neligan V2 Table 4.1; Neligan V6 4.1 to 4.3, 4.7; Green's 1.1, 1.6, 1.10 to 1.16; Operative Techniques P3-01 Figure 1 and Tech Figs 2 to 4; Review of PRS Tables 1.1 to 1.7) are placed all the same.",
 "Grabb Figure 11.5 (supraclavicular block) is placed on the axillary block card EvYAuSZ8a7 as the brachial plexus block figure, because the build requires every Grabb figure to be placed; the supraclavicular block itself has no card yet.",
 "Generated diagrams (tag Generated.Figure::Anesthesia), each drawn only from the source passage now on the same note: tumescent peaks (Grabb), liposomal bupivacaine (Grabb), epinephrine concentrations (Michigan), methemoglobinemia (Michigan), sedation continuum (Grabb), ASA and sedation setting (Janis), malignant hyperthermia (Review of PRS), PONV (Review of PRS), EMLA timing (Michigan), ketorolac and bleeding time (ASPS in-service rationale). No textbook in the library has a figure for these facts; web figures cannot be downloaded from this shell.",
 "The source passage for each generated diagram was appended to the note's resource field where the note did not already hold it (additive).",
 "Book misprints copied as printed: Review of PRS Table 1.3 column head 'Maximum Total Damage (mg)' and 'Chloroprocaine (Novocain)'; Review of PRS Table 1.6 lists acetaminophen and diclofenac under NSAID/COX-2 and gives rofecoxib as a GABA analog and pregabalin as a weak opioid (the class column looks shifted by one row); Operative Techniques Table 2 gives '1 mL of 1:100 000 (1 mg)' for epinephrine (1 mg corresponds to 1 mL of 1:1000); Neligan V1 Table 10.2 'infaction', Table 10.3 'convened'. Use these tables with that in mind.",
 "Dose tables disagree with each other and with the cards in places (plain lidocaine 4.5 vs 5 mg/kg, plain bupivacaine 2 vs 2.5 mg/kg, ropivacaine 3 vs 3.5 mg/kg with epinephrine); the cards' existing discrepancy lines were left as they are.",
]
