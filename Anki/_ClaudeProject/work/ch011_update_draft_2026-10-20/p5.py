# truncal and brachial plexus blocks
_N("A subcostal TAP block injects between the transversus abdominis and the {{c1::posterior rectus sheath}}.", ["N103", "N104"], x="subcostal approach: supraumbilical abdomen, T7 to T9",
   g="The block is performed via injection of anesthetic into the plane between the transversus abdominis (TA) and internal oblique muscles, or in the case of subcostal TAP block, between the TA muscle and the posterior sheath of the rectus abdominis muscles as the neurovascular bundles of the abdominal wall run within these planes." + G,
   a="A subcostal approach to the TAP block is also possible and provides analgesia to the supraumbilical abdomen (T7-9)." + NL1)
_N("Plasma local anesthetic usually peaks {{c1::30}} minutes after a TAP block, but may take up to 90 minutes.", ["N104", "J123"],
   g="As TAP blocks are performed within close proximity of the abdominal musculature, which is well vascularized, there is significant risk of LAST with these blocks. The time to peak plasma concentration following a TAP block is usually 30 minutes, but may be as long as 90 minutes." + G)
_N("For TAP blocks, local anesthetic is dosed on {{c1::lean body weight}} rather than measured weight.", ["N104", "N103"], x="vascular infusion plane, low adipose content",
   g="Because of the high vascularity of the infusion plane and the low adipose tissue content, the American Society of Regional Anesthesia and Pain Medicine recommends that dosing be based on lean body weight as opposed to measured body weight." + G)
_N("A paravertebral block anesthetizes the dermatomes {{c1::above and below}} the injection site.", ["N105"],
   g="Paravertebral blocks involve injection of a local anesthetic into the space just lateral to the emergence of spinal nerves from the intervertebral foramina. Nerve blockade is achieved in dermatomes above and below the injection site." + G)
_N("The main risk of a paravertebral block is {{c1::pneumothorax}}.", ["N105"], x="under 1%, reduced with ultrasound guidance",
   a="This technique poses a risk for pneumothorax due to the proximity of the lung to the paravertebral space. Although this risk is less than 1% this potential complication is likely a major reason for the limited use of PVBs in outpatient plastic surgery procedures. Use of ultrasound guidance helps avoid this complication." + NL1)
_N("Shoulder surgery needs an {{c1::interscalene}} brachial plexus block, whereas hand surgery can use axillary, supraclavicular, or infraclavicular blocks.", ["N64", "G115", "T114"],
   x="distal blocks maintain shoulder function",
   g="For example, surgery of the shoulder often requires and interscalene level block, whereas procedures of the hand, forearm, and wrist may use axillary, supraclavicular, or infraclavicular level blocks to maintain shoulder function." + G)
_N("An interscalene block often spares the {{c1::ulnar}} nerve because the lower trunk is incompletely covered.", ["N64", "T114"],
   a="Disadvantages of this block traditionally include incomplete coverage of the lower trunk of the plexus (C8 and T1 nerve roots) resulting in insufficient ulnar nerve anesthesia." + GR1 + "<br>Ulnar nerve distribution is usually spared with this technique." + NL6)
_N("An interscalene block commonly causes ipsilateral {{c1::phrenic nerve}} palsy and Horner syndrome.", ["N64", "N65"], x="hoarseness from recurrent laryngeal nerve block",
   a="The interscalene block commonly causes transient ipsilateral diaphragmatic paralysis and ipsilateral Horner&rsquo;s syndrome because of the proximity of the phrenic nerve and the cervical sympathetic ganglion, respectively." + GR1 +
     "<br>Complications and side effects specific to this block are ipsilateral phrenic nerve palsy, Horner&rsquo;s syndrome, hoarseness from blockade of the recurrent laryngeal nerve, and vascular puncture or injection." + NL6)
_N("Bilateral {{c1::interscalene}} blocks are absolutely contraindicated because of the risk of respiratory failure.", ["N64"], x="supraclavicular block: transient diaphragmatic paralysis in about 50%",
   a="Interscalene nerve block commonly results in phrenic nerve paralysis, so bilateral interscalene nerve block is absolutely contraindicated due to the risk of respiratory failure. Even supraclavicular blockade has an estimated associated risk of transient diaphragmatic paralysis of around 50%." + GR1)
_N("The {{c1::infraclavicular}} brachial plexus block preserves pulmonary function by avoiding block of the diaphragm.", ["N66", "T114"],
   a="Indications for an infraclavicular block are the same as for the supraclavicular approach. The main difference is that the infraclavicular approach generally preserves pulmonary function by avoiding a block of the diaphragm, which is possible with the supraclavicular approach." + NL6)
_N("An axillary block does not anesthetize the medial upper arm, which is supplied by the {{c1::intercostobrachial}} nerve.", ["N67", "T114"],
   a="The distribution of anesthesia includes the entire arm, except for the medial strip of skin in the upper arm, which is supplied by the intercostobrachial nerve from T2." + NL6)
_N("Compared with general anesthesia, upper extremity regional anesthesia does not change opioid use at {{c1::24, 48, and 72}} hours.", ["G115"], x="benefits limited to the immediate postoperative period",
   g="However, it is important to note that overall narcotic consumption remains unchanged when compared to general anesthetic patients at 24, 48, and 72 hours. Therefore, the benefits of such anesthesia are largely present only in the immediate postoperative period." + G)
_N("Regional block is undesirable for {{c1::nerve transfers}} and tenolysis, which need intraoperative nerve stimulation or active movement.", ["G115"],
   g="Examples of procedures where regional blockade is undesirable would include nerve surgery such as nerve transfers where motor fascicle identification requires accurate stimulation of the nerve to identify the correct regions to be transferred and procedures where the patient is asked intraoperatively to move the extremity (eg, tenolysis procedures)." + G)
_N("To prevent toxicity, the Bier block tourniquet is not deflated before {{c1::40}} minutes.", ["O262"], x="[JANIS: 40 minutes; NELIGAN: 30 minutes]<br>under 20 minutes: deflate in stages",
   j="Do not deflate the tourniquet before 40 minutes to prevent local anesthetic toxicity." + J,
   m="If a procedure lasts under 20 minutes, tourniquet deflation should be done in stages to avoid LA toxicity via IV bolus of anesthetic." + M,
   a="To prevent local anesthetic toxicity, the tourniquet should not be deflated before 30 min have elapsed after drug infusion." + NL6, tags=[OT626])
_N("In a Bier block, the {{c1::proximal}} tourniquet is inflated first and released after the distal cuff is inflated over anesthetized skin.", ["O262"],
   j="Local anesthetic is injected into an exsanguinated limb using double tourniquet. The proximal tourniquet is inflated first and is deflated after inflation of the distal tourniquet over an anesthetized area" + J, tags=[OT626])
# sedation
_N("Moderate sedation keeps purposeful responses to {{c1::verbal or painful}} stimuli, with an unaffected airway.", ["GSED", "TJ122"], g=S_SED)
_N("Waveform capnography is recommended when sedation is {{c1::deep}}, ventilation cannot be seen, multiple drugs are used, or the patient is high risk.", ["GSED"],
   g="Current guidance notes the need for pulse oximetry, ECG, and automated noninvasive blood pressure monitoring. Supplemental oxygen should be provided from induction to discharge. Ventilation monitoring is recommended with waveform capnography if deep sedation is performed; ventilation cannot be directly visualized; multiple drugs are used; or preoperative assessment identifies high-risk individuals.<br>" + S_SED)
_N("ASA class {{c1::1 or 2}} patients are good candidates for conscious sedation in an office or emergency room.", ["GASA", "TJ121"], x="ASA 3 and 4: operating room with anesthesia personnel", j=S_ASA)
_N("Ketamine dissociation appears abruptly above {{c1::1 to 1.5}} mg/kg IV or {{c2::3 to 4}} mg/kg IM.", ["GSED", "TJ122"], x="below these doses: analgesia and sedation only<br>effect within 45 seconds, lasts 25 to 30 minutes",
   g="At doses below 1 to 1.5 mg/kg intravenously and 3 to 4 mg/kg intramuscularly, ketamine is limited to analgesia and sedation. However, above these critical doses, the dissociative state is reached and appears abruptly. From the time of injection, ketamine begins to have effects within 45 seconds of administration with the dissociative sate appearing as early as 1 minute after injection if the critical dosing threshold is met. The effect lasts for 25 to 30 minutes, allowing procedures to be performed consistently especially in pediatric patients in the emergency room.<br>" + S_SED)
_N("Ketamine causes salivation, so an {{c1::anticholinergic}} may be given with it.", ["TJ122", "GSED"],
   g="Ketamine can induce parasympathetic behaviors such as salivation, and therefore, anticholinergics may be given simultaneously.<br>" + S_SED)
_N("{{c1::Ketamine}} is the only induction agent that increases blood pressure and heart rate.", ["TJ122", "GSED"], x="dissociative state, used for conscious sedation in children",
   a="Ketamine causes a dissociative state and is the only induction agent that increases blood pressure and heart rate." + RV, g=S_SED)
_N("{{c1::Etomidate}} is used to induce hemodynamically unstable patients because it causes minimal cardiovascular depression.", ["TJ122", "GSED"],
   x="myoclonus and vomiting<br>adrenal suppression with continuous infusion",
   j="Etomidate: Induction of hemodynamically unstable patients (minimal cardiovascular depression); myoclonic movements; anticonvulsant; high incidence of nausea and vomiting (Table 12.2)" + J,
   g="Etomidate also may cause myoclonus and vomiting, so fasting prior to anesthesia is important if this agent is to be used.<br>" + S_SED)
_N("{{c1::Nalmefene}} is a long-acting opioid antagonist whose 4 to 8 hour half-life exceeds that of fentanyl.", ["GSED", "TJ122"], x="naloxone: complete reversal, multiple doses may be needed",
   g="Nalmefene is a long-acting opioid antagonist with a half-life of 4 to 8 hours. This extended half-life makes it a good candidate for patients who suffer from fentanyl overmedication as its half-life is longer than that of fentanyl.<br>" + S_SED)
_N("Mild hypotension during midazolam and fentanyl conscious sedation is treated first with {{c1::intravenous fluid}}.", ["GSED", "TJ122"], x="vasopressors only if a fluid challenge fails",
   a="Increasing the amount of intravenous fluids is the correct answer because in the Marcus et al paper, 20% of the patients who underwent a similar conscious sedation procedure experienced this scenario. One hundred percent of these patients responded appropriately to increased intravenous fluid. Vasopressors would only be indicated if a fluid challenge was unsuccessful." + I,
   g=S_SED)
