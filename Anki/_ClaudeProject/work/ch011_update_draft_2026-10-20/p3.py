
# ---------------- source passages that carry a generated diagram (every label of the diagram is in the passage on the card)
S_TUM = "Injection to sites above the clavicle (highly vascular areas) typically demonstrates peak plasma concentrations 6 hours after administration but can peak as late as 10 to 14 hours. Peak concentrations in areas injected below the clavicles (less vascular areas) typically occur at 12 hours but may peak as late as 12 to 24 hours after infiltration." + G
S_LIP = "Exparel uses proprietary multivesicular liposomal technology to encapsulate bupivacaine and release the agent over 72 hours from a single injection. Nonbupivacaine local anesthetics facilitate the release of the encapsulated bupivacaine, thus hastening rises in drug levels." + G
S_EPI = "Typical epinephrine concentrations in anesthetic solutions = 1:400,000 (2.5 &micro;g/mL), 1:200,000 (5 &micro;g/mL), 1:100,000 (10 &micro;g/mL), and 1:50,000 (20 &micro;g/mL). Plain epinephrine comes in either 1:1,000 (1 mg/mL) or 1:10,000 (0.1 mg/mL) concentration vials." + M
S_MET = "Methemoglobinemia can be caused by prilocaine&rsquo;s metabolite, o-toluidine. It manifests as shortness of breath, cyanosis, mental status changes, headache, fatigue, dizziness, and loss of consciousness. Arterial blood with elevated methemoglobin levels has a characteristic chocolate-brown color. Methemoglobinemia: administer 100% supplemental oxygen. Methylene blue 1% solution 1 to 2 mg/kg IV, administered slowly over 5 minutes." + M
S_SED = "Minimal sedation is described as a drug-induced state of cognitive impairment, but one in which patients retain airway reflexes, ventilation, and cardiovascular function. Moderate sedation produces a state of depression of the CNS but with maintenance of purposeful responses to verbal or painful stimuli. The drugs used with this level of sedation should carry a therapeutic index large enough so that the rendering of loss of consciousness is unlikely. The airway is typically unaffected and spontaneous ventilation remains intact. Deep sedation describes a state where the patient does not respond to verbal or painful cues. The patient may require interventions to maintain an airway and ventilation. As the level of sedation increases, the risk of adverse events including mortality increases as well." + G
S_ASA = "Patients who are ASA 1 or 2 are good candidates for conscious sedation in an office or emergency room setting. ASA 3 and 4 patients may have conscious sedation, but it should be performed in a well-controlled environment (e.g., operating room) with constant monitoring by anesthesia personnel." + J
S_MH = "Malignant hyperthermia: life-threatening hypermetabolic event that occurs after exposure to inhalational anesthetics (e.g., halothane, enflurane, isoflurane, sevoflurane) and depolarizing muscle relaxants (e.g., succinylcholine). Autosomal dominant inheritance with variable penetrance. Clinical manifestations: fever, tachycardia, arrhythmia, acidosis, muscle rigidity, tachypnea, skin flushing, hypotension, rhabdomyolysis, increased end-tidal CO2. Characterized by increased end-tidal CO2, hyperkalemia, hyperphosphatemia, and metabolic acidosis. Treatment: hyperventilation with 100% oxygen, dantrolene administration, termination of surgery, and supportive care." + RV
S_PONV = "PONV affects approximately one-third of all surgical patients. Multifactorial etiology and includes the chemoreceptor trigger zone within the brain stem. The chemoreceptor trigger zone has receptors for dopamine, acetylcholine, histamine, and serotonin. Risk factors: female sex, nonsmoking status, history of PONV, history of opioid-induced nausea and vomiting, inhalational anesthetics, long operative duration, and young age. Treatment is pharmacologic, with a focus on prophylaxis in high-risk patients." + RV
S_ANA = ("Epinephrine is the first line of treatment for patients with anaphylaxis and should be administered intramuscularly (anterolateral thigh) as soon as the diagnosis is made. In a setting where an exact dose can be drawn up, the recommended dosage is 0.01 mg/kg (maximum dose of 0.5 mg), administered intramuscularly every 5 to 15 minutes as necessary to control symptoms." + I +
         "<br>Besides intramuscular epinephrine, recommended immediate interventions for anaphylaxis include an assessment of airway, breathing, and circulation; intravenous access; supplemental oxygen; monitoring; and placing the patient in supine position. Diphenhydramine (Benadryl) and other antihistamine drugs are recommended as a second line of therapy for anaphylaxis. The same applies to systemic corticosteroids." + I +
         "<br>Intramuscular injection of epinephrine, 0.3 to 0.5 mg, preferably in the mid-outer thigh, is the initial treatment in adults. Absorption of epinephrine after subcutaneous injection may be too slow to reverse anaphylaxis." + I)
S_EMLA = "Consists of a eutectic mixture of 2.5% lidocaine and 2.5% prilocaine formulated as an oil-in-water emulsion. Acceptable dermal analgesia is achieved 1 hour after application. Anesthesia reaches a maximum at 2 to 3 hours and persists for 1 to 2 hours after removal. Absorption is improved when applied under an occlusive dressing." + M

# ---------------- NEW cards (2026-10-20); each carries its source sentence, figures appended after it, most relevant first
def _N(t, figs=(), x="", m="", g="", j="", a="", tags=()):
    c = dict(t=t, x=x, m=m, g=g, j=j, a=a, n="", tags=list(tags))
    if J in j: c["tags"].append(TJ12)
    if J13 in j: c["tags"].append(TJ13)
    if M in m: c["tags"].append(TM10)
    if RV in a: c["tags"].append(TRV1)
    if GR1 in a: c["tags"].append(TGR1)
    if I in a or H in a: c["tags"].append(BR)
    for key in figs:
        col, htm, ident, ft = K[key]
        c[col] = (c[col] + "<br>" if c[col] else "") + htm
        c["tags"] += [tg for tg in ft if tg not in c["tags"]]
    c["tags"] = list(dict.fromkeys(c["tags"]))
    NEW.append(c)

# pharmacology
_N("The {{c1::intermediate ester or amide}} chain of a local anesthetic determines its metabolism, allergic potential, and stability in solution.", ["J122", "TM103"],
   m="Local anesthetic molecules consist of three components: aromatic ring (determines lipid solubility and hence potency), amine end (determines the time of onset), and intermediate ester/amide (determines pattern of biotransformation, allergic potential, and stability in solution)." + M)
_N("Ester local anesthetics are metabolized by pseudocholinesterase, except {{c1::cocaine}}, which is metabolized by the liver.", ["J122", "TM103", "TJ124"],
   m="Amino-esters are metabolized by circulating pseudocholinesterase, which causes shorter half-lives, except cocaine, which is metabolized by the liver." + M)
_N("{{c1::2-Chloroprocaine}} is the most rapidly metabolized local anesthetic, which gives it low toxicity potential.", ["J122", "TJ124", "TM104"],
   j="2-Chloroprocaine: Most rapidly metabolized local anesthetic (low toxicity potential). Not recommended for intrathecal or IV anesthesia." + J)
_N("Pseudocholinesterase deficiency increases the toxicity of {{c1::ester}} local anesthetics.", ["J123", "J122", "TM103"], x="liver disease increases toxicity of amides",
   j="Liver disease increases toxicity of amide-linked local anesthetics. Pseudocholinesterase deficiency increases toxicity of ester-linked local anesthetics." + J,
   m="The toxicity of ester anesthetics is increased in patients with pseudocholinesterase deficiency." + M)
_N("Fewer than {{c1::1%}} of reactions to local anesthetics are true allergies.", ["J122", "TM103"], x="most reactions: anxiety, vasovagal response, accidental intravascular injection",
   m="Majority of reactions are instead caused by anxiety, vasovagal responses, or accidental intravascular injection. Less than 1% of reactions are true allergies." + M,
   g="Allergic reactions to anesthetic agents themselves are extremely rare. Reactions to local anesthetics traditionally are attributed to adverse responses to epinephrine, toxicity from the local anesthetics, or vasovagal syncope." + G)
_N("{{c1::Bupivacaine}} preferentially blocks sensory over motor fibers, and {{c2::etidocaine}} motor over sensory fibers.", ["J121", "TM104", "TJ124"],
   m="Bupivacaine (Marcaine, Sensorcaine): Slow onset, long duration; high potency and toxicity; mixed with lidocaine for rapid onset and long duration block. Preferentially blocks sensory versus motor fibers. Etidocaine (Duranest): Used for regional blocks; preference for motor over sensory fibers." + M,
   j="Etidocaine: Long acting. Preferential motor blockade often outlasts sensory blockade (a major disadvantage)" + J)
_N("Bupivacaine cardiotoxicity is enhanced by {{c1::acidosis, hypercarbia, and hypoxemia}}.", ["J123", "G111", "TM104"],
   j="Bupivacaine: Slower onset, longer acting, more cardiotoxic (severe ventricular arrhythmias) than lidocaine. Cardiotoxicity enhanced by acidosis, hypercarbia, and hypoxemia" + J)
_N("{{c1::Bupivacaine}} and {{c1::ropivacaine}} may precipitate when sodium bicarbonate is added.", ["J122", "TJ124"],
   j="Ropivacaine and bupivacaine may precipitate with the addition of sodium bicarbonate." + J,
   a="Bupivacaine and ropivacaine, two long-acting agents used commonly in regional anesthesia, have a longer latency period, and are not able to mix with bicarbonate due to precipitation concerns." + NL6)
_N("Local anesthetic doses are reduced by {{c1::15%}} in infants younger than {{c2::4 months}}.", ["J123", "T111", "T112"], x="infants: decreased alpha-1-acid glycoprotein and hepatic enzyme activity",
   g="Infants have decreased &alpha;1-acid glycoprotein and hepatic enzyme activity. This results in greater free plasma concentrations of agents at given weight-based dosing. Therefore, a 15% reduction in dose is recommended for patients less than 4 months of age." + G)
_N("Local anesthetic doses are reduced by {{c1::10-20%}} in elderly patients.", ["J123", "T111", "T112"], x="reduced muscle mass and adiposity, decreased metabolism",
   g="Elderly patients often present with multiple comorbidities and reduced skeletal muscle mass and adiposity. This results in decreased metabolism and higher free plasma levels at given doses. A 10% to 20% dose reduction is therefore recommended in these patients." + G)
_N("The toxicity of a mixture of local anesthetics is {{c1::additive}}.", ["J123", "TM104", "TJ124"],
   j="Mixing local anesthetics: Toxicity is additive with unintentional IV administration" + J,
   m="The toxicity of a mixture of LAs does not exceed that of its individual components." + M,
   a="The toxicity of mixtures is additive and the mixture does not lower the overall toxicity." + NL6)
_N("A 1:200,000 solution is made by adding {{c1::0.1}} mL of 1:1,000 epinephrine to 20 mL of local anesthetic.", ["GEPI"],
   m="To prepare a 1:200,000 LA solution from plain epinephrine, 1:1,000 epinephrine must be diluted 200 times (a 1:10,000 solution must be diluted 20 times). Example: Add 0.1 mL of 1:1,000 epinephrine to 20 mL of LA solution.<br>" + S_EPI)
_N("Plain epinephrine 1:1,000 contains {{c1::1}} mg/mL.", ["GEPI"], x="1:10,000: 0.1 mg/mL", m=S_EPI)
# tumescent and liposomal bupivacaine
_N("Tumescent solution typically contains {{c1::300 to 1000}} mg of lidocaine per liter.", ["GTUM"], x="epinephrine 1:500,000 to 1:100,000<br>normal saline or lactated Ringer solution",
   g="Typical compositions of tumescent solution are formulated with 300 to 1000 mg of lidocaine per 1 L of solution (normal saline or lactated Ringer solution) mixed with epinephrine (1:500,000-1:100,000).<br>" + S_TUM,
   a="The classic formula of tumescent anesthesia described by Klein (Klein&rsquo;s Solution) was 500 mg lidocaine with 1 mg epinephrine and 12.5 mEq of bicarbonate in 1000 mL of normal saline." + NL1)
_N("Tumescent lidocaine below the clavicles typically peaks at {{c1::12}} hours but may peak as late as {{c2::12 to 24}} hours.", ["GTUM"],
   x="[REVIEW OF PRS: peak 12 to 14 hours below the clavicles]", g=S_TUM,
   a="Systemic levels of lidocaine peak at 12 to 14 hours below the clavicles and 6 to 12 hours above the clavicles." + RV + "<br>Absorption of local anesthetics above clavicles is 2x rate below" + H)
_N("Liposomal bupivacaine is FDA approved for local infiltration and {{c1::interscalene}} brachial plexus blocks.", ["GLIP", "N64"],
   g="It is currently approved by the US Food and Drug Administration (FDA) for local infiltration and interscalene blocks performed at the brachial plexus for patients older than 6 years of age.<br>" + S_LIP,
   a="In 2011, the FDA approved liposomal bupivacaine for wound infiltration for postsurgical analgesia, and in 2018, it approved liposomal bupivacaine for peripheral nerve interscalene nerve block administration." + NL1)
_N("Systematic reviews have not shown liposomal bupivacaine to be more effective than {{c1::standard bupivacaine}}.", ["GLIP"],
   g="Unfortunately, large systematic reviews of articles examining the effectiveness of liposomal bupivacaine demonstrate that while it does decrease postoperative pain as compared to placebo, the limited evidence available at this time does not demonstrate greater effectiveness than standard bupivacaine.<br>" + S_LIP)
_N("Liposomal bupivacaine is released uncontrollably by {{c1::chlorhexidine and povidone-iodine}}, which disrupt lipid layers.", ["GLIP"],
   j="Antiseptics such as chlorhexidine and povidone-iodine disrupt lipid layers, leading to uncontrolled release of bupivacaine." + J, g=S_LIP)
