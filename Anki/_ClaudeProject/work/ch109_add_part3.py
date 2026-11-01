K["O11T3"] = ("a", _fig(_O + "Tech Fig 3. Dissection is performed back to the origin of the descending branch of the lateral femoral circumflex trunk.", "OpTech_chP5-11_figT3.png", 300), "OpTech_chP5-11_figT3.png", [])

# ---- new cards (update run): each carries its source sentence, then its figures and tables, most relevant first
def _card(t, keys=(), tags=(), **f):
    c = dict(t=t, **f); tg = list(tags)
    for k in keys:
        col, htm, ident, kt = K[k]
        c[col] = (c[col] + "<br>" if c.get(col) else "") + htm; tg += kt
    if c.get("j"): tg.append(TJ)
    if c.get("m"): tg.append(TM)
    if "[PRS Essentials" in c.get("a", ""): tg.append(TPE)
    if "[Review of PRS" in c.get("a", ""): tg.append(TRP)
    c["tags"] = list(dict.fromkeys(tg)); NEW.append(c)
_ISE = " [ASPS in-service rationale]"
# anatomy and vascular zones
_card("Huger {{c1::Zone II}} is supplied by deep inferior epigastric perforators and three superficial branches of the {{c2::common femoral}} artery.", ["J1", "M3", "G2"],
      x="branches: superficial circumflex, superficial inferior epigastric, external pudendal<br>zone II: below the line between the anterior superior iliac spines, above the pubic symphysis and groin creases",
      j="Zone II: Overlaps inferior aspect of zone I, bordered superiorly by a line connecting the right and left anterior superior iliac crests, and inferiorly by the pubic symphysis and paired groin creases. Supplied by deep inferior epigastric artery (DIEA) perforators, as well as three arteries that originate from the common femoral artery and travel in superficial plane: superficial circumflex femoral artery, superficial inferior epigastric artery, external pudendal artery." + JJ,
      a="Zone 2: region between anterior superior iliac spines bilaterally, pubic symphysis, and groin creases. Perfused by superficial circumflex femoral arteries, external pudendal arteries, and superficial inferior epigastric artery." + PE)
_card("Huger Zone III vascularity can supply the {{c1::entire abdominal wall}} when zones I and II are compromised, as in abdominoplasty.", ["J1", "M3"],
      j="Zone III: Area superior to zone II and lateral to the lateral border of the rectus abdominis. Supplied by both thoracic intercostal perforators originating from T7 to T12, as well as the first lumbar neurovascular pedicle. Robust vascularity in this zone can adequately supply the entire abdominal wall if zone I and II blood supply should become compromised (as in abdominoplasty)." + JJ)
_card("ACNES is a compression neuropathy of the {{c1::anterior sensory nerve branches}} as they emerge through the abdominal wall.", ["NT260", "G1"],
      x="ACNES: anterior cutaneous nerve entrapment syndrome",
      a="The sensory component of the thoracoabdominal nerves travel through the rectus muscle and rectus fascia to innervate the anterior skin. “ACNES syndrome” is a compression neuropathy of the anterior sensory nerve branches as they emerge through the abdominal wall." + NL)
_card("The hallmark of abdominal wall denervation on CT is {{c1::loss of rectus abdominis thickness}} compared with the contralateral side.", ["NT260", "G1"],
      a="The hallmark of abdominal wall denervation is a loss of thickness of the rectus abdominis muscle when compared to the contralateral rectus muscle by CT scan." + NL)
_card("Flank hernias are often hernias of the {{c1::internal oblique and transversus abdominis}} with an intact {{c2::external oblique}}.", ["N24", "N25", "N26", "N27"],
      x="especially when the incision parallels the dermatome lines",
      a="While many believe that denervation of the musculature occurs leading to these defects, a close inspection of CT scans demonstrates that flank hernias are often hernias of the internal oblique and transversus abdominis muscles, with an intact external oblique. This is especially true when the incision parallels the dermatome lines." + NL)
_card("By Laplace's law, tension on the abdominal wall is {{c1::lower::lower/higher}} near the pubic symphysis than near the xiphoid.", ["GLA"],
      x="the radius of the abdominal cylinder decreases from epigastrium to hypogastrium<br>near 0% hernia risk for Pfannenstiel incisions",
      a="Continuing with the concept that the abdomen is a pressurized cylinder, the radius of the cylinder decreases from the epigastrium to the hypogastrium. By Laplace’s law, there is less tension on the abdominal wall near the symphysis pubis than adjacent to the xyphoid. This may in part explain the near 0% hernia risk for Pfannenstiel incisions after Cesarean section." + NL)
_card("Unlike a ventral hernia, rectus diastasis has no palpable {{c1::fascial edge}}.", ["N1", "NV2"],
      m="Diastasis recti: Spreading of the linea alba. Do not confuse with a ventral hernia. There is no palpable fascial edge with rectus diastasis. May be amenable to physical therapy, fascial plication." + MM)
# risk stratification and optimization
_card("Ventral Hernia Working Group grade {{c1::II}} is {{c2::comorbid}}, with risk factors such as smoking, obesity, or diabetes but no contamination.", ["G3", "JB", "G8"],
      j="Grade 2 (comorbid): Includes patients with comorbidities for increased risk of SSOs (smoking, obesity, diabetes, immunosuppression, COPD) but without infection/contamination" + JJ,
      a="VHWG grade 2 hernias were in patients with comorbidities such as smoking." + NL)
_card("Ventral Hernia Working Group grade {{c1::III}} is {{c2::potentially contaminated}}, with prior wound infection, a stoma, or violation of the gastrointestinal tract.", ["G3", "JB", "G8"],
      j="Grade 3 (potentially contaminated): Includes patients with evidence of wound contamination (previous wound infection, presence of a stoma, violation of the gastrointestinal tract)" + JJ,
      a="VHWG grade 3 hernias were in CDC 2 and 3 situations with bacteria present." + NL)
_card("Kanters grades I, II, and III carry surgical site occurrence rates of {{c1::14%}}, {{c2::27%}}, and {{c3::46%}}.", ["G4", "JB"],
      g="Another classification scheme, the Kanters classification, is validated and has predictive value for the risk of SOSs (Figure 109.4)." + G,
      j="Kanters et al published the first validated and predictive grading system, which is a modification of the VHWG grading system (Box 62.1)." + JJ)
_card("The Kanters system moves patients with a prior wound infection from grade {{c1::III}} to grade {{c2::II}}.", ["JB", "G4", "G3"],
      x="number of grades becomes 3<br>clean-contaminated, contaminated and dirty wounds combined into grade III",
      j="Number of grades becomes 3. Patients with prior wound infection move from grade 3 to grade 2. All patients with a clean-contaminated, contaminated, or dirty wound are combined into grade 3." + JJ)
_card("Infection increases the rate of hernia recurrence {{c1::4.3-fold}}.", ["G4", "JB"],
      j="Infection increases rates of hernia recurrence by 4.3-fold" + JJ)
_card("In ventral hernia repair, COPD carries an {{c1::11.5-fold}} increased risk of infection.", ["JB", "G3"],
      j="Comorbidities associated with increased SSO rates: chronic obstructive pulmonary disease (COPD) (11.5-fold increased risk of infection)" + JJ)
_card("Surgical site occurrences rise significantly when the BMI is over {{c1::32}}.", ["JB", "G3"],
      j="Obesity: Significant SSO increase when body mass index (BMI) over 32" + JJ)
_card("After tobacco cessation, tissue perfusion is restored after {{c1::1 hour}}, platelet aggregation falls after {{c2::2 weeks}}, and endothelial dysfunction after {{c3::4 weeks}}.", ["JB", "G3"],
      j="Tobacco cessation restores normal tissue perfusion after 1 hour, reduces platelet aggregation after 2 weeks, and reduces endothelial dysfunction after 4 weeks" + JJ)
_card("Risk factors for chronic pain after abdominal wall reconstruction include preoperative pain, pain at {{c1::1 month}}, younger age, and {{c2::female}} sex.", ["GCP"],
      x="also recurrent hernia repair",
      g="The development of chronic pain (persistent pain 1 year after surgery) is a feared complication after abdominal wall reconstruction. Risk factors for chronic pain development include presence of preoperative pain, presence of pain at 1 month postoperatively, younger age, female sex, and recurrent hernia repair." + G)
# laparotomy closure and suture
_card("A fascial gap over {{c1::12 mm}} at {{c2::30 days}} after laparotomy predicts later incisional hernia.", ["O9F3"],
      a="Over time, as there is some healing that occurs, suture pull-through within the first 30 days after laparotomy leads to “gap formation” between the medial borders of the rectus muscle. In a classic study, 17 of 18 patients with gapping more than 12 mm at day 30 after laparotomy developed an incisional hernia, while only 5% of patients with less than 12 mm of gapping did so." + NL)
_card("Small-bite laparotomy closure pairs 5 to 8 mm bites and travels with a suture length to wound length ratio of {{c1::4:1}}.", ["O9F3"],
      a="A classic level one study demonstrated improved outcomes including decreased SSI and incisional hernia incidence when laparotomies were closed using a suture with 5 to 8 mm bites and 5 to 8 mm travels, as compared to the standard teaching of 1 cm bites and 1 cm travels. The study using “small bites” and a high 4:1 suture length to wound length ratio has been replicated many times and shown to decrease incisional hernia rates by 50%." + NL)
_card("A sutured midline laparotomy regains about {{c1::70%}} of its initial strength {{c2::6 to 9 months}} after repair.", ["O9F3"],
      a="Late incisional hernia formation occurs because even with optimal conditions and an optimal host, a midline laparotomy incision closed only with sutures regains 70% of its initial strength approximately 6 to 9 months after repair." + NL)
_card("Slowly absorbing monofilament is preferred for laparotomy closure because it causes fewer {{c1::chronic draining sinuses}} than permanent suture.", ["N29"],
      x="such as polydioxanone<br>SSI and incisional hernia rates do not differ",
      a="The suture material chosen is typically a slowly absorbing monofilament such as polydioxanone. The reason for this choice is not from an SSI or incisional hernia rate, but rather because there are statistically fewer chronic draining sinuses with slowly absorbing as opposed to permanent sutures." + NL)
_card("For a stiff abdominal wall, onabotulinumtoxin A can be injected preoperatively at {{c1::150 units}} per side.", ["N14"],
      x="stiff wall: rectus separation over 6 to 8 cm",
      a="Preoperative and intraoperative maneuvers must be employed for stiff abdominal walls where the transverse separation of the medial border of the rectus muscle is over 6 to 8 cm. Preoperatively, patients are encouraged to lose weight. Onabotulinumtoxin A (Botox, AbbVie, Lake Bluff, IL) 150 units a side can be injected by interventional radiology." + NL)
_card("Direct hernia repair without mesh is reserved for defects under {{c1::3 cm}} or with easily opposed edges.", ["J4", "G10"],
      x="[MICHIGAN: direct repair under 3 cm; OPERATIVE TECHNIQUES: mesh in defects over 4 cm]",
      m="Direct repair: Reserved for defects under 3 cm or with easily opposable edges. Hernias over 3 cm may be amenable to laparoscopic versus open repair with mesh." + MM,
      a="Primary closure without prosthetic material: Use for defects that are under 3 cm." + PE + "<br>Mesh decreases recurrence rates in all cases and should be used in defects larger than 4 cm." + OT("P5-07"))
