# S4 — Duplicate and redundant cards in `!Plastic Surgery` (2026-10-31)

**29 groups, 59 notes:** 4 delete, 22 merge, 2 keep, 1 fix. If all are approved, 27 notes go.
**Approved by Kim 2026-10-31 ("remove the duplicative cards").** All delete and merge groups go through `scripts/anki_console_2026-10-31.py`; the two KEEP groups stay as they are; the FIX group (Bvg-byvVz9) is corrected to 'Cortical bone grafts are lamellar' (Michigan Table 3-2).

**How they were found.** All 6,550 `!Plastic Surgery` notes. (1) Identical text after rendering the cloze. (2) Near-identical wording (token-sort ratio ≥ 85). (3) Same fact in other words: a shared specific cloze answer plus a similar stem (TF-IDF cosine). That gave 228 candidate pairs plus 869 shared-answer pairs; every one was read. Most were sibling cards of a series that test different facts (Z-plasty angles, Sunderland degrees, Veau types, Mathes-Nahai types, ABI ranges, recurrence risks), which are not duplicates and are not listed.

**What the recommendations mean.** *Delete*: the other copy adds nothing. *Merge*: keep the card marked **keep** (most review history, then most figures and sources), copy any figure, table or source sentence that only the other card has onto it, then delete the other. *Keep*: overlap that is worth keeping. *Fix*: not a duplicate, but a content problem found on the way. Reviews = total reviews of the note's cards in your copy.


## Ch 1 — Fundamental Principles of Plastic Surgery

**1. MERGE** (same fact) — extremity biopsy incisions are longitudinal (melanoma card and general card)
- `pzOrGODOF9` ch 17 · 0 reviews · 3 img · 3 src **← keep**  
  Melanoma biopsy incisions on the extremity should be oriented longitudinally.
- `c3TYCsgYnv` ch 1 · 0 reviews · 0 img · 1 src ← delete  
  Excisional and incisional biopsies on an extremity are oriented longitudinally.


## Ch 2 — Basic Science of Wound Healing and Management of Chronic Wounds

**2. MERGE** (same fact) — three copies of the widened-scar card (two hand-written in ch 2, one in ch 3)
- `H?jR%I-{}.` ch 2 · 0 reviews · 1 img · 0 src · hand-written ← delete  
  Widened scars are due to tension perpendicular to the wound and mobility during the maturation phase.
- `h3jd3?wqD;` ch 2 · 0 reviews · 1 img · 1 src · hand-written ← delete  
  Widened scars result from tension perpendicular to the wound and mobility during the maturation phase.
- `3GCizHjkSS` ch 3 · 0 reviews · 2 img · 2 src **← keep**  
  Widened scars result from wound tension perpendicular to the wound and mobility during the maturation phase.

**3. MERGE** (same fact) — smoking cessation 4 weeks before elective surgery; EGek4fzGD7 adds 4 weeks after
- `x*V3>Z71Ef` ch 2 · 0 reviews · 1 img · 2 src ← delete  
  Smoking cessation should occur 4 weeks prior to any elective operation.
- `EGek4fzGD7` ch 109 · 0 reviews · 1 img · 2 src **← keep**  
  Tobacco and nicotine cessation runs from 4 weeks before surgery to 4 weeks after to reduce surgical site occurrences.


## Ch 4 — Principles of Flap Design and Application

**4. MERGE** (same fact) — 'type II is the most common Mathes-Nahai muscle type' carded in ch 4 and ch 7
- `pWmUshZf+o` ch 4 · 0 reviews · 6 img · 4 src **← keep**  
  Mathes and Nahai type II is the most common type of muscle in the body.
- `UmVVJX0ZH5` ch 7 · 0 reviews · 1 img · 2 src ← delete  
  The most common Mathes and Nahai vascular pattern is type II.

**5. DELETE** (identical) — identical flap-delay card; PsdWUucl*X has the typo 'nonspecifc'
- `m4Da=3vVhY` ch 4 · 0 reviews · 1 img · 0 src · hand-written **← keep**  
  One mechanism of flap delay is a nonspecific inflammatory reaction to initial procedure.
- `PsdWUucl*X` ch 4 · 0 reviews · 1 img · 0 src · hand-written ← delete  
  One mechanism of flap delay is a nonspecifc inflammatory reaction to initial procedure.

**6. MERGE** (same fact) — septocutaneous perforators run in the intermuscular septa (osR1lxZ?pY, origin from a segmental artery, stays)
- `L%e1J$)*=!` ch 4 · 0 reviews · 3 img · 2 src · hand-written **← keep**  
  Septocutaneous perforators are found in the fascial septa between muscles and are most abundant in thin long muscles of the extremities.
- `OjPff_K[Q~` ch 7 · 3 reviews · 0 img · 0 src · hand-written ← delete  
  Septocutaneous perforators traverses the septa between muscles en route to the skin.

**7. MERGE** (same fact) — pedicled TRAM delay by ligating the inferior epigastric vessels
- `xP6a9i6eSs` ch 4 · 0 reviews · 4 img · 3 src **← keep**  
  Delay of a pedicled TRAM flap ligates the superficial and deep inferior epigastric arteries at a first stage.
- `orwt+Ky3iM` ch 68 · 0 reviews · 0 img · 1 src ← delete  
  A pedicled TRAM flap is surgically delayed by ligating the deep inferior epigastric vessels.


## Ch 6 — Concepts of Skin Grafts and Skin Substitutes

**8. FIX** (conflict) — your Oct 26 cards say cancellous bone grafts are 'lamellar' and 'trabecular'; cancellous graft is trabecular, so Bvg-byvVz9 most likely meant cortical. Not a duplicate: fix the stem or delete
- `Bvg-byvVz9` ch 6 · 0 reviews · 2 img · 2 src  
  Cancellous bone grafts are lamellar.
- `r&:wHVByy?` ch 6 · 0 reviews · 2 img · 2 src  
  Cancellous bone grafts are trabecular.


## Ch 7 — Principles of Flap Reconstruction: Muscle Flaps, Myocutaneous Flaps, and Fasciocutaneous Flaps

**9. DELETE** (identical) — identical Holm's-zones card
- `Mfd|tZR0y!` ch 7,68 · 4 reviews · 4 img · 0 src · hand-written **← keep**  
  The Holm's modification system is most applicable to deep inferior epigastric perforator (DIEP) flap perfusion zones.
- `hMeR}],+@n` ch 7,68 · 3 reviews · 3 img · 0 src · hand-written ← delete  
  The Holm's modification system is most applicable to deep inferior epigastric perforator (DIEP) flap perfusion zones.

**10. MERGE** (same fact) — SIEA vs DIEP arterial thrombosis; the ch 68 card adds total flap loss
- `dX44J+U0/F` ch 7 · 0 reviews · 0 img · 1 src ← delete  
  The SIEA flap is less reliable than the DIEP flap because of a higher risk of arterial thrombosis.
- `Ticxo14YDJ` ch 68 · 0 reviews · 0 img · 1 src **← keep**  
  Compared with the DIEP flap, the SIEA flap has a higher rate of arterial thrombosis and total flap loss.

**11. MERGE** (same fact) — SIEA has the least donor-site morbidity / lowest bulge and hernia because the fascia is not violated
- `PlTosUOzTH` ch 68 · 0 reviews · 0 img · 2 src **← keep**  
  The abdominal flap with the least donor site morbidity is the SIEA flap, because the fascia is not violated.
- `pxMJydxu+K` ch 7 · 0 reviews · 0 img · 1 src ← delete  
  Among abdominal flaps, the SIEA flap has the lowest risk of bulge and hernia because the rectus muscle and fascia are not incised.


## Ch 10 — Principles of Tissue Expansion

**12. DELETE** (identical) — identical tissue-expansion card (L];@/|%&q% was untagged, no source field)
- `Gg@*TseGPP` ch 10 · 2 reviews · 2 img · 2 src · hand-written **← keep**  
  In response to tissue expansion, muscle thickness decreases.
- `L];@/|%&q%` ch 10 · 0 reviews · 1 img · 0 src · hand-written ← delete  
  In response to tissue expansion, muscle thickness decreases.

**13. MERGE** (same fact) — papillary and reticular layers of the dermis; the second adds thin vs thick
- `yd:OeBdk7h` ch 10 · 2 reviews · 3 img · 3 src · hand-written ← delete  
  The dermis is comprised of the papillary and reticular layers.
- `7ZjjWdswuR` ch 17 · 0 reviews · 3 img · 4 src **← keep**  
  The dermis has two zones: the thinner upper papillary layer and the thicker lower reticular dermis.


## Ch 17 — Benign and Malignant Dermatologic Conditions

**14. MERGE** (same fact) — verruca vulgaris is caused by HPV (ch 80 and ch 17); each adds one detail
- `52FbbcALJG` ch 80 · 0 reviews · 1 img · 2 src **← keep**  
  Verruca vulgaris, the common wart, is most frequently caused by human papillomavirus, a nonenveloped double-stranded DNA virus.
- `4jY5JkIHPy` ch 17 · 0 reviews · 1 img · 2 src ← delete  
  Verruca vulgaris, the common wart, is caused by human papillomavirus and arises from the stratum granulosum.

**15. MERGE** (same fact) — cumulative UV exposure is the key SCC risk factor
- `zzkPBVKEu4` ch 17 · 0 reviews · 2 img · 2 src ← delete  
  For squamous cell carcinoma cumulative sun exposure matters most, whereas basal cell carcinoma also depends on UV timing, pattern, and amount.
- `TkEbveYBRn` ch 17 · 0 reviews · 2 img · 4 src **← keep**  
  For squamous cell carcinoma, cumulative UV radiation exposure is the key risk factor, along with fair skin (Fitzpatrick 1 and 2).


## Ch 35 — Skeletal and Soft Tissue Injuries of the Face

**16. MERGE** (same fact) — after ZMC reduction, check / expect an orbital floor defect
- `s=t4gKe3Wc` ch 35 · 0 reviews · 10 img · 2 src **← keep**  
  After reduction of a zygomaticomaxillary complex fracture, evaluation of the orbital floor should be conducted.
- `B2cuZTs$Ai` ch 35 · 0 reviews · 10 img · 2 src ← delete  
  Oftentimes, reduction of a zygomaticomaxillary complex fracture will reveal a significant orbital floor defect.

**17. MERGE** (same fact) — Keen approach is transoral, so it avoids a skin incision (nw3K-@`fzw, the incision detail, stays)
- `B/a`t*:15L` ch 35 · 0 reviews · 8 img · 3 src **← keep**  
  The transoral approach to the zygomatic arch is known as the Keen approach.
- `yK$GK$1J>^` ch 35 · 0 reviews · 10 img · 3 src ← delete  
  The Keen approach to a zygomatic arch fracture avoids a skin incision.

**18. DELETE** (garbled copy) — rMG&bd[Drp is an ungrammatical copy of the zygomatic-arch coronal-incision card and wrongly implies routine coronal access after ZMC reduction
- `L{lNh+fQ4e` ch 35 · 0 reviews · 20 img · 2 src **← keep**  
  Plating of a zygomatic arch will usually require a coronal incision for appropriate exposure.
- `rMG&bd[Drp` ch 35 · 0 reviews · 20 img · 2 src ← delete  
  After reduction of a zygomaticomaxillary complex fracture will usually require a coronal incision for appropriate exposure.


## Ch 49 — Fat Grafting in Plastic Surgery

**19. MERGE** (same fact) — list of liposuction zones of adherence (ch 75 and ch 49/75)
- `m(Gw4utV}E` ch 75 · 0 reviews · 8 img · 3 src **← keep**  
  Zones of adherence with liposuction are the lateral gluteal depression, gluteal crease, distal-posterior thigh, mid-medial thigh, and inferolateral iliotibial tract.
- `xXRkar5fCT` ch 49,75 · 0 reviews · 7 img · 3 src ← delete  
  Liposuction zones of adherence: distal iliotibial tract, gluteal crease, lateral gluteal depression, mid medial thigh, distal posterior thigh.

**20. KEEP** (check) — two randomized fat-processing trials with 'no difference'; keep both unless they are the same trial (check the citations on the cards)
- `RjK8tSkYtS` ch 49 · 0 reviews · 3 img · 2 src  
  Hanson (2022) randomized passive washing, active washing, and centrifugation and found no difference in complications or fat necrosis.
- `kL7dD4+8mW` ch 71 · 0 reviews · 0 img · 1 src  
  A randomized trial of two closed wash and filtration devices against Coleman centrifugation found no difference in fat necrosis.


## Ch 62 — Augmentation Mammoplasty, Mastopexy, and Augmentation Mastopexy

**21. KEEP** (overlap) — both say a subglandular or subfascial pocket avoids animation deformity, but lhfmmC8sL2 also tests lower-pole correction and less pain
- `lhfmmC8sL2` ch 62 · 0 reviews · 12 img · 5 src  
  The subglandular or subfascial pocket avoids animation deformity, better corrects constricted or ptotic lower poles, and hurts less.
- `UA5wwUaqwJ` ch 62 · 4 reviews · 7 img · 4 src  
  Animation deformity is unique to submuscular implants, and a subglandular or subfascial pocket prevents it.


## Ch 78 — Functional Anatomy and Principles of Upper Extremity Surgery

**22. MERGE** (same fact) — scapholunate is the most commonly injured wrist / intercarpal ligament (ch 87 and ch 78)
- `WhI0ltlfrC` ch 87 · 0 reviews · 8 img · 4 src **← keep**  
  The most frequently injured intercarpal ligament is the scapholunate ligament.
- `K8gH7BZkHY` ch 78 · 0 reviews · 4 img · 3 src ← delete  
  The scapholunate ligament is the most commonly injured wrist ligament.

**23. MERGE** (same fact) — Froment sign: FPL substitutes for a weak adductor pollicis
- `9ZKxlSFsqJ` ch 92 · 0 reviews · 4 img · 3 src ← delete  
  A Froment sign is greater thumb IP flexion during key pinch, as the FPL compensates for adductor pollicis weakness.
- `qH4w8BN7Vh` ch 78 · 0 reviews · 4 img · 4 src **← keep**  
  A positive Froment sign, thumb IP flexion by the FPL when pinching paper, indicates weakness of the ulnar-innervated adductor pollicis.


## Ch 109 — Abdominal Wall Reconstruction

**24. MERGE** (same fact) — below the arcuate line the posterior sheath is transversalis fascia only (BXAFq/h0wR, 'no distinct posterior sheath', stays)
- `IO%ofi0;Tk` ch 109 · 0 reviews · 8 img · 3 src · hand-written **← keep**  
  Below the arcuate line, the posterior sheath of the rectus muscle is the transversalis fascia.
- `kDEMes6A/x` ch 109 · 0 reviews · 5 img · 4 src ← delete  
  Below the arcuate line, the posterior rectus sheath gets contributions from the transversalis fascia only.

**25. MERGE** (same fact) — composition of the posterior rectus sheath above the arcuate line
- `nI)SnIFQ{E` ch 109 · 0 reviews · 8 img · 3 src **← keep**  
  Above the arcuate line, the posterior sheath of the rectus muscle is the internal oblique, transverse abdominis, and transversalis fascia.
- `hUGGV1nMHz` ch 109 · 0 reviews · 5 img · 4 src ← delete  
  Above the arcuate line, the posterior rectus sheath is the internal oblique aponeurosis and transversalis fascia, plus some transversus.


## Ch 113 — Pressure Injury Management and Reconstruction

**26. MERGE** (same fact) — ischial pressure ulcers recur: use flaps that can be re-elevated
- `eA^Ow::P)c` ch 113 · 11 reviews · 5 img · 2 src · hand-written **← keep**  
  Patients with spinal cord injuries or ischial pressure ulcers are most prone to recurrence; use flaps that enable elevation and readvanacement.
- `P{?9|[a[S6` ch 113 · 7 reviews · 6 img · 2 src · hand-written ← delete  
  Ischial pressure ulcers have a high rate of recurrence and should be reconstructed with flaps that allow for repeated elevation and advancement.


## No Grabb chapter (surgical instruments)

**27. MERGE** (same instrument) — two Ruskin rongeur cards
- `t9dY/NQaNp` ch — · 0 reviews · 1 img · 0 src · hand-written **← keep**  
  Ruskin Rongeur, Cutting / Dissecting, Cutting or "biting" bone
- `s/s)+@&+sI` ch — · 0 reviews · 1 img · 0 src · hand-written ← delete  
  Ruskin Rongeur, Cutting and Dissecting, Nibbling bone pieces

**28. MERGE** (same instrument) — two Sims uterine sound cards
- `KEh+MDlOdc` ch — · 0 reviews · 1 img · 0 src · hand-written **← keep**  
  Sims Uterine Sound, Accessory, Depth measurement of intrauterine cavity
- `y3iC/[V>L&` ch — · 0 reviews · 1 img · 0 src · hand-written ← delete  
  Sims Uterine Sound, Probing and Dilating, Measuring the Depth of the intrauterine cavity

**29. MERGE** (same instrument) — two Senn retractor cards
- `BZT]=R>B^|` ch — · 0 reviews · 1 img · 0 src · hand-written **← keep**  
  Senn Retractor, Exposing / Retracing, Retracting skin, common in hand surgery
- `cwfLL^E;-z` ch — · 0 reviews · 1 img · 0 src · hand-written ← delete  
  Senn Retractor

