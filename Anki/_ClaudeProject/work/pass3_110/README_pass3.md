# Ch 110 figure rerun - PASS 3 resume notes (2026-10-24)

Passes 1 (Grabb 110, Janis 67/68, Michigan 51) and 2 (Neligan V4 1, 2, 4, 5, 7, 8, 9.1-9.3) are BUILT
(chapters/plans/ch110_r2.py + ch110_r2p2.py). Pass 3 was stopped because staging files from the device failed
(every upload returned "upload failed"), so no pass-3 crop or table page could be looked at. Nothing of pass 3 is in the plan yet.

## Crops already made (this folder; move back to Cards/media_updates/ once checked on contact sheets)
- OpTech (autocrop, caption-page aware): P7-05 T1-T3; P7-11 T2-T4; P7-12 1-3; P7-13 1, 3, T1; P7-14 1, 4, 7, 10, T2; P7-15 1, T1;
  P7-16 1, 3, 4, T1; P7-18 1; P7-20 1, T3; P7-24 1, 4, T1-T3; P7-25 1, 7, T2, T4; P7-26 1, 2, T1, T2, 3, 4; P7-32 T1; P7-33 1, 2.
  (Already in the build from pass 1: P7-13 fig 2, P7-17 fig 1, P7-44 fig 1.)
- Flaps 13: 13.1-13.14, 13.16-13.19 (autocrop). Flaps 22 vector algorithms: 22.5, 22.7, 22.8, 22.10, 22.11, 22.12 (manual boxes).
  Flaps 48.11, 48.13 (only raster images in ch 48).
- Review of PRS 14: 14.1 (vector, manual box) and 14.2-14.12.
- Netter 7e plates (whole page): 482, 483, 485, 490, 491, 492, 496, 503, 507-512, 514, 520, 521, 523, 524, 525, 527, 529, 531, 532, 533
  (513 and 522 already in the build).

## Still to check before building
1. Look at every crop above on contact sheets (figrun.py sheet). Re-cut anything with body text or cut labels.
2. Flaps 48, 50, 51: the PDF has NO raster image for nearly every figure (only labels and leader lines; 48.11 and 48.13 excepted).
   View pages 815, 855, 857, 869, 874, 878 (figrun.py pages) to decide whether any vector drawing is complete; otherwise omit as
   "no image in the PDF (caption and labels only)". Flaps 22 photos (22.1-22.4, 22.6, 22.9, 22.13-22.18) likewise have no image in the PDF.
3. Tables to type from the page image: Flaps 22 tbl 22.1 (p383, etiologies), 22.2 (p383, injury severity score), 22.4 (p384, NISSSA);
   Review of PRS 14 tbl 14.1, 14.2 (p155); PRS Essentials 16 tbl 1 (p131, Gustilo).

## Placement decisions (guid targets), most relevant first
- OpTech P7-05 T1, T2, T3 (fasciotomy thigh, leg, foot) -> SzrTp/xF/+, N6uPFkmTtZ; T2 also M.t)WR0hBG
- P7-11 T2, T3, T4 (iliac crest, proximal tibia, calcaneal cancellous harvest) -> /LR0t5MvDP
- P7-12 1, 2 (sole; foot vessels and nerves) -> mb9Fr4bUYw, pqN4fI4fnT, S3wd1uyeOY, hVNz0Ou5n2; 3 (subunits, reprint of Grabb 110.5) -> mb9Fr4bUYw, 4IIh95JJRq
- P7-13 1, 3 (medial plantar flap design) -> mb9Fr4bUYw, S3wd1uyeOY; T1 (perforators between AbH and FDB) -> pqN4fI4fnT, mb9Fr4bUYw
- P7-14 1 (AT-DP artery) -> qDfciZHTjl, hVNz0Ou5n2; 4 (PT recipient) -> GR/3xKtPYp; 7, 10, T2 (lateral calcaneal artery) -> 90JqgLQL7R
- P7-15 1, T1 (reverse sural markings, dissection, delayed inset) -> 6XmLOC0RZg, 9gP2UqkiDV, 1J/dN/rFFv, 806jX1bGw2
- P7-16 1 (AT, PT, peroneal across ankle) -> PVRBe7zIaW, qDfciZHTjl, 90JqgLQL7R; 3 (CTA runoff) -> m3G/rHyPsv; 4, T1 (flow-through to PT) -> GR/3xKtPYp, hzJi.(5TaI
- P7-18 1 (Wagner scale) -> LgBpG3zaNt, MMNdyFt5+x
- P7-20 1 (Achilles formation), T3 (FHL augmentation) -> u2VRzffBvR
- P7-24 1 (four compartments midtibia) -> M.t)WR0hBG, SzrTp/xF/+; 4, T1 (fibula landmarks and dissection) -> WwSvuXQxv8, hOWYRncUzG; T2 (pedicled fibula, allograft) -> AqrNcAT2Vg, QjYIqHXPq1; T3 (double-barrel) -> Uf7DQn7/az
- P7-25 1 (lower-leg arteries, recipient incisions) -> xj<.0%Rwln, GR/3xKtPYp, sn2t/p3EOd; 7 (CTA) -> m3G/rHyPsv; T2 (AT exposure between TA and EDL) -> xj<.0%Rwln; T4 (end-to-side artery) -> GR/3xKtPYp
- P7-26 1, 2, T1, T2, 3, 4 (soleus anatomy and hemisoleus flaps) -> zV0s3N6SCw, euZ9/hVKC6
- P7-32 T1 (medial gastrocnemius exposure) -> zUf3Aj43vF, XdjK8Ly0D1
- P7-33 1 (popliteal branches posterior knee) -> eH2K[z(-zr, xj<.0%Rwln; 2 (descending genicular recipient) -> vXa[Pw#!*b, pBzj67TPVG
- Flaps 13: 13.1 thigh cards; 13.2 j{d/]]cx|k, hzJi.(5TaI; 13.3 z%/fICDaGS; 13.4 vXa[Pw#!*b, j{d/]]cx|k; 13.5 t{|X!/7u2w; 13.6 M.t)WR0hBG, SzrTp/xF/+;
  13.7 4FmmpcDOQI, qDfciZHTjl; 13.8 J+i7rPeSio, AjI46T8cZH; 13.9 bhCoHjjFiz, a1g1ihf8Vs; 13.10, 13.12 xj<.0%Rwln; 13.11 M68TNIYclF, S3wd1uyeOY;
  13.13 a1g1ihf8Vs; 13.14 xj<.0%Rwln, qDfciZHTjl; 13.16 PVRBe7zIaW; 13.17 hVNz0Ou5n2; 13.18 qDfciZHTjl; 13.19 9gP2UqkiDV, 806jX1bGw2, 8xgFXyKRFx
- Flaps 22.5 -> sn2t/p3EOd; 22.7 (thigh algorithm) -> ONkkDIcml/; 22.8 (knee and upper-third) -> zUf3Aj43vF; 22.10 (middle third) -> zV0s3N6SCw;
  22.11 (ankle and lower third) -> sn2t/p3EOd, 6XmLOC0RZg; 22.12 (foot) -> mb9Fr4bUYw, 4IIh95JJRq
- Flaps 48.11, 48.13 (EDB flap) -> 4IIh95JJRq
- Review of PRS 14.1 -> xj<.0%Rwln, t{|X!/7u2w; 14.2 -> j{d/]]cx|k, hzJi.(5TaI; 14.3 -> thigh cards; 14.4 -> M.t)WR0hBG and leg cards; 14.5 -> 4IIh95JJRq;
  14.6 -> fqk+W3#U:}, C37#Tci2}I; 14.7 -> 4FmmpcDOQI, qDfciZHTjl; 14.8 -> z%/fICDaGS, J+i7rPeSio; 14.9 -> J+i7rPeSio, bWLB4qDM+8; 14.10 -> M68TNIYclF;
  14.11 -> S3wd1uyeOY, SWva2admqM; 14.12 (tarsal tunnel) -> PVRBe7zIaW, S3wd1uyeOY
- Netter (col n, "Netter Plate N. Title."): 482, 483 -> fqk+W3#U:}, C37#Tci2}I, sW4##KB6p<; 485, 492 -> z%/fICDaGS; 490, 491 -> sW4##KB6p<, t{|X!/7u2w,
  j{d/]]cx|k, vXa[Pw#!*b + adductor canal cards; 496 -> thigh and canal cards; 503 -> xj<.0%Rwln, t{|X!/7u2w, j{d/]]cx|k, D1kRNGVcOE;
  507-509 -> eH2K[z(-zr, zUf3Aj43vF, euZ9/hVKC6, a1g1ihf8Vs, apkm+IQGd4, bhCoHjjFiz; 510 -> AjI46T8cZH; 511, 512 -> 4FmmpcDOQI, qDfciZHTjl;
  514 -> M.t)WR0hBG + compartment cards; 520 -> PVRBe7zIaW, qDfciZHTjl, eY1zBFeZoY; 521 -> qDfciZHTjl, 4IIh95JJRq, SWva2admqM;
  523-525, 527 -> mb9Fr4bUYw, pqN4fI4fnT, S3wd1uyeOY, 4IIh95JJRq; 529 -> sW4##KB6p<, 8xgFXyKRFx; 531 -> z%/fICDaGS, J+i7rPeSio;
  532 -> M68TNIYclF, S3wd1uyeOY; 533 -> J+i7rPeSio, bWLB4qDM+8, UB9aAnhEJw, AjI46T8cZH
- Tables: Review 14.1, 14.2 and PRS Essentials Table 1 -> Gustilo cards; Flaps 22.4 (NISSSA) -> 3ZNnkkkqNs, JZOt9cX3U0; decide 22.1, 22.2 on sight.

## Omit (FIGSKIP), with reasons
- OpTech P7-11 1, 2, 3 (nonunion imaging), 4 (coring reamer set), 5 (prep and drape), T1 (case), T5 (bone marrow aspirate; no card)
- P7-12 T1-T5 (forefoot cases); P7-13 4, 5 (defect photos), T2 (donor graft), 6, 7, 8 (long-term results)
- P7-14 2, 3, 5, 6 (foot recipient-vessel exposures; no card tests recipient choice - gap), 8 (superficial veins), 9, 11, 12, T1, T3, T4, T5 (TDAP case, positioning, design, anastomosis, inset)
- P7-16 2 (exposed malleolus), 5 (result); P7-20 2, 3, T1, T2 (Achilles rupture imaging, positioning, repair; no card); P7-24 2 (MRI), 3 (positioning)
- P7-25 2-6 (recipient exposures; gap), 8 (positioning), T1, T3, T5, 9 (cases); P7-32 1 (result); P7-33 T1-T5, 3 (chimeric TDAP case)
- P7-43 1, 2, T1 (partial foot amputation levels; gap)
- Flaps 22.6, 22.14 (functioning free muscle transfer; no card - gap); Flaps 48.14, 48.15, 48.21 (lateral supramalleolar flap; gap); 48.16-48.20 cases;
  50.7 chimeric; 50.8-50.12 cases; 51.3 soleus-fibula; 51.13-51.15 cases; plus every Flaps figure with no image in the PDF.


## DONE 2026-10-28
Pass 3 was built in chapters/plans/ch110_r2p3.py; the crops used were moved to Cards/media_updates/ and shipped in the ch 110 package. Netter plates 421-468 left here are not part of ch 110.
