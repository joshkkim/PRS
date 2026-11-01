# pain management (Janis ch13)
_N("New persistent opioid use is continued use by an opioid-naive patient {{c1::90}} days after surgery.", ["J131", "TJ131"], x="considered a postoperative complication",
   j="New Persistent Use: Previously opioid-na&iuml;ve patients who continue to use opioids 90 days after surgery" + J13)
_N("New persistent opioid use follows about {{c1::13%}} of hand operations in opioid-naive patients.", ["J131"], x="5-13% after major and minor surgery",
   j="5 to 13% of previously opioid-na&iuml;ve patients continue to use opioids 90 days after both major and minor surgery, including 13% for hand surgery patients" + J13)
_N("Risk factors for prolonged opioid use after upper extremity surgery include {{c1::younger}} age, bone procedures, and mental health, substance, or pain disorders.", ["J131"],
   x="sex is not a consistent risk factor",
   a="In the realm of upper extremity surgery, younger age, bone procedures, mental health disorders, history of substance abuse, and pain disorders have consistently been found to be risk factors for prolonged opioid use. A specific gender has not been consistently shown to be a risk factor of opioid abuse following upper extremity surgery." + I,
   j="New persistent use risk factors: history of substance abuse disorder, male sex, low socioeconomic status, psychiatric comorbidities, worker&rsquo;s compensation" + J13)
_N("Multimodal analgesia uses two or more drugs with {{c1::different mechanisms of action}} to reduce reliance on opioids.", ["J132", "J133", "J131"],
   j="Multimodal Analgesia (MMA) is a strategy to reduce reliance on opioids by using two or more drugs with different mechanisms of action to address pain." + J13)
_N("The ideal multimodal regimen makes {{c1::wound infiltration or a peripheral nerve block}} its principal component, with acetaminophen and NSAIDs.", ["J133", "J132", "J131"],
   a="The ideal multimodal analgesic technique would include a local/regional analgesic (wound infiltration or peripheral nerve block) as the principal component because they provide excellent dynamic pain relief. Local/regional analgesia (wound infiltration) should be used as the first-line analgesic therapy, which should be combined with acetaminophen, NSAIDs or COX2 inhibitors." + I +
     "<br>The ideal multimodal dynamic pain relief technique for ERAS protocols typically includes wound infiltration or a peripheral nerve block with a long-acting local anesthetic, such as liposomal bupivacaine, combined with NSAIDs or COX2 inhibitors." + RV)
_N("Ketamine reduces opioid requirements as an {{c1::NMDA receptor}} antagonist.", ["J131", "TJ122"], x="side effects: dysphoria, hallucinations, vivid dreams",
   j="N-methyl-D-aspartate (NMDA) receptor antagonists. Example: Ketamine. Often used as an anesthetic adjunct in a multimodal pain management approach because it reduces opioid requirements and enhances analgesia" + J13,
   a="Ketamine is a noncompetitive antagonist to the N-methyl-d-aspartate (NMDA) receptors. The NMDA receptor is involved in the amplification of pain signals, central sensitization, and opioid tolerance." + I)
_N("The maximum daily dose of acetaminophen is {{c1::4000}} mg.", ["J131"], x="contraindications: liver disease, excessive alcohol intake",
   j="Acetaminophen. Contraindications: Liver disease, patients with excessive alcohol intake" + J13,
   a="The maximum recommended daily dose in adults without hepatic or renal disease is 4 grams with dose reduction recommended in patients with liver insufficiency." + NL1)
_N("{{c1::Celecoxib}} is not given to patients with a sulfa drug allergy.", ["J131"],
   a="Celecoxib has a similar structure to sulfonamides and should not be given to patients with a known sulfa drug allergy." + NL1)
_N("COX-2 inhibitors are avoided in {{c1::ischemic heart disease}} because of the risk of myocardial infarction.", ["J131"], x="negligible platelet effect, low bleeding risk",
   j="COX-2-specific inhibitors. Example: Celecoxib. Better tolerated gastrointestinal side effects than nonselective NSAIDs; avoid in those with history of CAD or renal failure" + J13,
   a="Due to the risk of perioperative myocardial infarction, Coxibs should be avoided in patients with ischemic heart disease. Overall, Coxibs have a lower risk for bleeding complications due to a negligible effect on platelet function." + NL1)
_N("Meta-analysis shows that ketorolac {{c1::does not::does/does not}} increase hematoma rates in aesthetic surgery.", ["J131"],
   a="A 2015 meta-analysis found that Toradol does not increase hematoma rates among patients undergoing aesthetic surgery (2.5% in patients receiving Toradol vs 2.4% in patients not receiving Toradol; P = 0.79)." + NL24)
_N("Gabapentinoids combined with opioids or benzodiazepines can cause {{c1::respiratory depression}}, the basis of an FDA black box warning.", ["J131"],
   x="highest risk: elderly, COPD, chronic opioid use",
   a="When gabapentinoids (neurontin and pregabalin) are combined with other central nervous system depressants (benzodiazepines and opioids), respiratory depression can occur in the elderly and in patients with pre-existing respiratory diseases like chronic obstructive pulmonary disease (COPD). The FDA placed a &ldquo;Black Box&rdquo; warning on gabapentin in December 2019 for these reasons." + NL1)
_N("Intravenous morphine 10 mg is equianalgesic to {{c1::1.5}} mg of IV hydromorphone and {{c2::100}} mcg of IV fentanyl.", ["J131", "TJ131"], x="oral morphine 30 mg",
   j=K["TJ131"][1] + J13)
# ERAS (Janis Table 13.2)
_N("ERAS recommendations for breast reconstruction favor {{c1::total intravenous}} general anesthesia.", ["J133", "TJ132"], j=K["TJ132"][1] + J13)
_N("In ERAS for breast reconstruction, vasopressors {{c1::do not::do/do not}} negatively affect free flaps.", ["J133", "TJ132"], x="balanced crystalloids rather than saline, goal-directed therapy",
   j=K["TJ132"][1] + J13)
_N("ERAS recommendations for breast reconstruction call for frequent flap monitoring for {{c1::72}} hours.", ["J133", "TJ132"], j=K["TJ132"][1] + J13)
# PONV and anaphylaxis
_N("Local anesthetic added during general anesthesia {{c1::decreases::increases/decreases}} PONV by lowering sedative and opioid requirements.", ["GPONV"],
   a="Addition of local anesthetics during general anesthesia, whether by subcutaneous, tumescent, or regional block infiltration, can result in decreased dosage requirements of the common sedatives and analgesics that can result in nausea and emesis." + I + "<br>Bupivacaine use associated with decreased PONV" + H + "<br>" + S_PONV)
_N("Anesthesia-related predictors of PONV are postoperative opioids, {{c1::inhalational anesthetics}}, and nitrous oxide.", ["GPONV"], x="patient factors include age 50 or younger and obesity",
   a="Risk factors for postoperative nausea and vomiting fall into four categories: patient-related, anesthesia-related, surgery-related, and other factors. Patient-related predictors are: female sex, non-smoking status, history of postoperative nausea and vomiting/motion sickness, genetics, age of 50 years or younger, and obesity (BMI greater than 30 kg/m2). Anesthesia-related predictors are: postoperative opioids, inhalational anesthetics, and nitrous oxide." + I + "<br>" + S_PONV)
_N("Anaphylaxis is treated first with intramuscular epinephrine, {{c1::0.3 to 0.5}} mg in adults, in the anterolateral thigh.", ["GANA"],
   x="[MICHIGAN: 0.3 mL of 1:1,000 subcutaneously]<br>second line: antihistamines, corticosteroids",
   a=S_ANA, m="Anaphylaxis: Airway management, IV fluids, supplemental oxygen. Treat with 0.3 mL of epinephrine SC (1:1,000). Corticosteroids (125 mg methylprednisolone IVP or 60 mg prednisone PO)." + M)
