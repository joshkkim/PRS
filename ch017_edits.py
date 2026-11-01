# Remediation plan — Grabb ch017 Benign and Malignant Dermatologic Conditions (513 AI notes).
# Notes absent from E pass review unchanged (mechanical normalization only).
F172={'col':5,'caption':'Figure 17.2. Glabrous versus nonglabrous (hair-bearing) skin layers.','file':'GrabbSmith9_ch17_fig17.2.png','width':500,'tag':'!!PSU::Resources::Grabbs.Smith::Part.II::(017)_Benign_and_Malignant_Dermatologic_Conditions'}
F173={'col':5,'caption':'Figure 17.3. Seborrheic keratosis.','file':'GrabbSmith9_ch17_fig17.3.png','width':450,'tag':'!!PSU::Resources::Grabbs.Smith::Part.II::(017)_Benign_and_Malignant_Dermatologic_Conditions'}
F174={'col':5,'caption':'Figure 17.4. Keratoacanthoma.','file':'GrabbSmith9_ch17_fig17.4.png','width':450,'tag':'!!PSU::Resources::Grabbs.Smith::Part.II::(017)_Benign_and_Malignant_Dermatologic_Conditions'}
F175={'col':5,'caption':'Figure 17.5. Dermatofibrosarcoma protuberans on the abdomen.','file':'GrabbSmith9_ch17_fig17.5.png','width':450,'tag':'!!PSU::Resources::Grabbs.Smith::Part.II::(017)_Benign_and_Malignant_Dermatologic_Conditions'}
NF='!!PSU::Needs.Figure::Skin'
BR='!!PSU::Board.Recall::Skin'
S=lambda r: dict(action='suspend',reason=r)
E={
# ---- embryology / histology trivia
'/CB6+2wmVw':S('B6 trivia: skin as 16% of body weight; Extra is etymology'),
'ZUhOgQB/hW':S('B6 trivia: embryologic week of periderm'),
'7Z7ZBC7T52':S('B6 trivia: embryologic week of intermediate layer'),
'vgtJTzOHoB':S('B6 trivia: embryologic week'),
'UTkhrkvR+U':S('B6 trivia: embryologic week of epidermal ridges'),
'UVNHJMjss0':S('B6 trivia: embryology narrative, no board fact'),
'yznUgVXZZ2':S('B6 trivia: embryology of hair papillae'),
'NMU1O7QkmF':S('B6 trivia: embryology of sebaceous buds'),
'0dGL6f/jMn':S('B6 trivia: embryology of sweat gland buds'),
'9u8g7ID8eP':S('B6 trivia: dermis 30x thicker'),
'/aLg7d7F6+':dict(action='edit',reason='A1 attribution; Needs.Review stays',text='{{c1::Langerhans cells}}, macrophages, mast cells, and fibroblasts derive from {{c2::mesoderm}}.'),
'z7+qrlXm73':dict(action='edit',reason='Extra mnemonic kept as fragment',extra='mnemonic (deep to superficial): British Spies Go Looking for Clues'),
'7ZjjWdswuR':dict(action='edit',reason='D1 skin-layer figure propagated',fig=[F172]),
'edxVMnKjPA':dict(action='edit',reason='D1 figure',fig=[F172]),
'P/Gf3Bp//i':dict(action='edit',reason='D1 figure',fig=[F172]),
'iJeywTpuXx':dict(action='edit',reason='D1 figure',fig=[F172]),
'j4GT2d/28d':dict(action='edit',reason='D1 figure',fig=[F172]),
'isx0w+d5M8':dict(action='edit',reason='C2 Extra narration; D1 figure',extra='stratum granulosum: keratohyalin granules',fig=[F172]),
'FwPO2ZFpna':dict(action='edit',reason='C2 Extra narration; D1 figure',extra='stratum corneum: compact cells in a lipid layer (barrier function)',fig=[F172]),
'cqBsqvw6M5':dict(action='edit',reason='C1 Extra to fragments',extra='I-VI (Roman)<br>type I: always burns, never tans<br>type VI: never burns'),
'7u3SZv4Ojh':dict(action='edit',reason='C2 "High-yield:" narration',extra='melanocyte number: constant across skin types'),
'D5SPzQXf+Y':dict(action='keep',reason='Needs.Review stays (pyridine vs pyrimidine)'),
'8NzXomCuWR':dict(action='edit',reason='D1 figure 17.3',fig=[F173]),
's1cU4uCrWG':dict(action='edit',reason='D1 figure 17.3',fig=[F173]),
'/Sp7DPdnRl':dict(action='edit',reason='C2 Extra narration',extra='paraneoplastic'),
'hAjxXPZj/N':dict(action='edit',reason='C1 Extra to fragment',extra='vs basal cell carcinoma: grows, red or pink, central ulceration, disorganized vessels'),
'03VpA+xhOd':dict(action='edit',reason='D1 figure 17.4',fig=[F174]),
'vxOc+ovTyc':dict(action='edit',reason='D1 figure 17.4',fig=[F174]),
'pZvZVU6J9B':dict(action='edit',reason='D1 figure 17.4',fig=[F174]),
'vpjtLZRO1y':dict(action='edit',reason='A1 attribution',text='Keratoacanthoma grows rapidly over {{c1::1 to 6 weeks}}, then regresses spontaneously over {{c2::2 to 12 months}}, healing with a scar.'),
'ltjY1ewdT+':dict(action='edit',reason='A1 attribution',text='Keratoacanthoma progresses to squamous cell carcinoma in {{c1::5-10%}} of cases.'),
'q9mPFnmXRk':dict(action='edit',reason='A4 em-dash parenthetical',text='A positive {{c1::tent sign}} (stretching the overlying skin yields multiple peaks) suggests pilomatrixoma.'),
'ei3T/8QvCW':S('B6 trivia: literature-review percentage; adulthood fact lives in GRf0IU/15z'),
'MDuoA9RjWh':dict(action='edit',reason='A1 attribution; A4 em dash; Needs.Review stays',text='Nevus sebaceous of Jadassohn has a {{c1::2.5%}} rate of malignant transformation, {{c2::1.1%}} to basal cell carcinoma and 0.57% to squamous cell carcinoma.'),
'GRf0IU/15z':dict(action='edit',reason='A5 "In a series of 706 patients"',text='Malignant degeneration of nevus sebaceous occurs in {{c1::adulthood}}, so prophylactic excision can be {{c2::delayed}} to puberty or later.'),
'3rtlm3LIPx':dict(action='edit',reason='A1 attribution',text='Nevus sebaceous is a hairless, {{c1::yellowish}} plaque present at birth that becomes {{c2::verrucous and nodular}} at puberty.'),
'5IKw6QtEEC':dict(action='edit',reason='A1 attribution',text='Nevus sebaceous results from mutations in the {{c1::RAS}} pathway.'),
'4dexZkIMNs':dict(action='edit',reason='absorbs YpChi7KAH7 (Board.Recall, PRS Essentials tag)',tags_add=[BR,'!!PSU::Resources::PRS.Essentials::(007)_Skin_and_Subcutaneous_Lesions']),
'YpChi7KAH7':S('B7 duplicate of 4dexZkIMNs (4 mm low-risk BCC margin); tags moved there'),
# ---- BCC
'Z0RGyGlkhz':dict(action='edit',reason='A1 attribution',text='Basal cell carcinoma is {{c1::four to five}} times more common than squamous cell carcinoma.'),
'tWDid+rygw':dict(action='edit',reason='A1 attribution',text='The ratio of basal cell carcinoma to squamous cell carcinoma to melanoma is about {{c1::40:10:1}}.'),
'QaLkxYBpJ2':dict(action='edit',reason='A1 attribution',text='{{c1::95%}} of basal cell carcinomas occur between {{c2::40 and 79}} years of age.'),
'SNWjSHsByC':dict(action='edit',reason='A1 attribution',text='More than {{c1::20%}} of the US population develops a skin cancer in their lifetime.'),
'uRIthbUVbn':dict(action='edit',reason='A1 attribution',text='Basal cell carcinoma metastasis is rare, with an incidence under {{c1::0.1%}}.'),
'LP7L6tAh/r':dict(action='edit',reason='C2 Extra narration',extra='not p53, BRAF, or NRAS'),
'eoJu0/AcHC':dict(action='edit',reason='A1 attribution; B1',text='More than {{c1::90%}} of basal cell carcinomas arise on the head and neck, where {{c2::pilosebaceous follicles}} are densest.'),
'AXzdAGT8Ca':dict(action='edit',reason='A1 attribution',text='Transplant patients have a {{c1::13-fold}} higher 10-year incidence of nonmetastatic skin cancer than the general population.'),
'+FMeMqPEhh':S('B6 trivia: "more than 26 subtypes"'),
'qHt0RKSj01':dict(action='edit',reason='A1 "in Grabb"; E1',text='{{c1::Nodular}} basal cell carcinoma is the classic and most common form, {{c2::50-79%}} of cases.'),
'PKVB2cygyZ':dict(action='edit',reason='A1 "in Grabb"',text='{{c1::Superficial}} basal cell carcinoma is the second most common type ({{c2::15%}}) and favors the trunk and extremities.'),
'/YChDWrGn5':dict(action='edit',reason='A1 attribution',text='{{c1::Micronodular}} basal cell carcinoma (15%) shows small rounded tumor nodules the size of {{c2::hair bulbs}}.'),
'S4Aw70t+t/':dict(action='edit',reason='A1 attribution',text='{{c1::Infiltrative}} basal cell carcinoma (7%) is opaque yellow-white and blends with surrounding skin.'),
'nHJ+ziGrUw':dict(action='edit',reason='A1 "in Janis"',text='{{c1::Pigmented}} basal cell carcinoma (6%) is often confused with {{c2::melanoma}}.'),
'R0XIzNltiv':S('B6 trivia: 38.5% mixed histologic patterns'),
's2kRuHZYC5':dict(action='edit',reason='C1 Extra to fragment',extra='moderate-risk: cheek, forehead, scalp, neck, jawline'),
'6iKLF0XitD':dict(action='edit',reason='A1 attribution; Needs.Review stays',text='High-risk, larger basal cell carcinomas of the trunk or extremities get {{c1::10 mm}} margins.'),
'sGq7sNfnh+':dict(action='edit',reason='A1 attribution; Landmark tag removed (no paper cited)',text='Mohs cure rate for primary basal cell carcinoma is {{c1::99%}}, with significant tissue conservation.',tags_rm=['!!PSU::Landmark.Studies::Skin']),
'1gr9On5Nn7':dict(action='edit',reason='B1 (168); C2 Extra narration',text='{{c1::Melanoma}} is not an indication for Mohs, because frozen-section detection of atypical melanocytes is unreliable.',extra='in-service: which is NOT a Mohs indication'),
'1eOM+uQrBi':dict(action='edit',reason='A1 attribution',text='Radiotherapy for basal cell carcinoma is reserved for patients over {{c1::60}} years, with a {{c2::92%}} primary-lesion cure rate.',extra='avoid: verrucous cancer, genetic skin-cancer syndromes<br>risks: osteitis, skin necrosis'),
'3KJRTsZi2o':dict(action='edit',reason='A1 attribution',text='Imiquimod 5% cream for superficial basal cell carcinoma is applied {{c1::5 times per week for 6 weeks}} or longer, curing {{c2::80-90%}}.'),
'llqGULsbs6':dict(action='edit',reason='A1 attribution',text='5-Fluorouracil 5% for superficial basal cell carcinoma is applied {{c1::twice daily for 3 to 6 weeks}}.'),
'CaOdxxV1CS':dict(action='edit',reason='C1 Extra to fragments',extra='avoid: hair-bearing areas, tumors into subcutaneous layer<br>heals by secondary intention'),
'RxmdCeF/rg':dict(action='edit',reason='C1 Extra to fragments',extra='contraindications: cold intolerance, morpheaform, recurrent BCC, cosmetically sensitive areas<br>prolonged edema (4 to 6 weeks), permanent pigment loss'),
'/1+2M3fE7Y':dict(action='edit',reason='A1 attribution',text='{{c1::30-50%}} of basal cell carcinomas recur within {{c2::5 years}}.',extra='new lesions: same histopathologic type as the first'),
# ---- SCC
'q4biigVKpu':dict(action='edit',reason='A1 attribution',text='Squamous cell carcinoma is {{c1::20%}} of nonmelanoma skin cancer, about {{c2::700,000}} US cases annually.'),
'6EST3HGTfN':dict(action='edit',reason='number spelled out as cloze',text='{{c1::55%}} of cutaneous squamous cell carcinomas present on the sun-exposed head and neck.'),
'gGInjCLwuk':dict(action='edit',reason='A1 attribution; Needs.Review stays',text='Actinic keratosis transforms to squamous cell carcinoma in {{c1::0.60%}} at 1 year and {{c2::2.57%}} at 4 years.'),
'qj4u7E4Sgp':dict(action='edit',reason='A1 attribution',text='Squamous cell carcinoma in situ has a {{c1::3-11%}} chance of invasive transformation.'),
'2ze/HJWzez':S('B6 landmark card tests a year/author; Queyrat eponym lives in 2SRxz1jwzH'),
'7ibSpLUokJ':dict(action='edit',reason='8b: year was clozed',text='{{c1::Marjolin}} (1828) first described squamous cell carcinoma arising in a burn wound.'),
'w9Pnvx20D+':dict(action='edit',reason='A1 attribution; Needs.Review stays',text='Average latency from wound to diagnosis of Marjolin ulcer is {{c1::29 years}}.'),
'Qmg35xZkm/':dict(action='edit',reason='A1 attribution',text='Burn scars carry a {{c1::2%}} lifetime malignant degeneration potential.'),
'HWAwCV8LGa':dict(action='edit',reason='A1 attribution',text='Human papillomavirus subtypes {{c1::18, 6, and 11}} are risk factors for squamous cell carcinoma.'),
'33vYIe7qiO':dict(action='edit',reason='A1 attribution',text='{{c1::Renal transplant}} patients have a {{c2::253-fold}} increased risk of squamous cell carcinoma.'),
'6/n4t1d67s':dict(action='edit',reason='B1 (172)',text='Squamous cell carcinoma {{c1::grade}} is the ratio of atypical pleomorphic and anaplastic cells to normal epithelium.'),
'erEC1SI1VU':S('B6 trivia: guideline year; categories live in Ys5zq4mxPK'),
'6WOYUX2lRt':dict(action='edit',reason='A1 attribution',text='Squamous cell carcinoma metastasizes from the primary in {{c1::2-5%}} on the trunk and {{c2::10-20%}} on the face or extremity.'),
'VZe6c3fJXZ':S('B6 trivia: which AJCC edition first staged cSCC'),
'AxPNfp7Qe2':dict(action='edit',reason='Landmark tag removed (no paper cited)',tags_rm=['!!PSU::Landmark.Studies::Skin']),
'67OJzTvpB9':dict(action='edit',reason='A1 attribution',text='Risk of a second squamous cell carcinoma is about {{c1::18%}} at 3 years and {{c2::30%}} at 5 years.'),
'/NXanGQpy5':dict(action='edit',reason='Landmark tag removed (no paper cited)',tags_rm=['!!PSU::Landmark.Studies::Skin']),
'0mUl53XZ0W':dict(action='edit',reason='A1 attribution',text='Squamous cell carcinoma under 2 cm, grade 1, low-risk site, depth to dermis: margins {{c1::over 4 mm}}.'),
'fup7xNZgz6':dict(action='edit',reason='A1 attribution',text='Squamous cell carcinoma over 2 cm, grade 2 to 4, high-risk site, or into fat: {{c1::6 mm}} margins.'),
'/59nR7EbW5':dict(action='edit',reason='Landmark tag removed (no paper cited)',tags_rm=['!!PSU::Landmark.Studies::Skin']),
'LzQx4LpSCr':dict(action='edit',reason='A1 attribution',text='Mohs micrographic surgery cures {{c1::95%}} of primary squamous cell carcinomas.'),
'uoYodedZD2':dict(action='edit',reason='A1 attribution',text='Primary radiotherapy cures {{c1::90%}} of squamous cell carcinomas.',extra='reserved for: poor surgical candidates, adjuvant in late-stage large tumors, recurrent tumors'),
'3VjBNQt+8/':dict(action='edit',reason='E1 ranges',text='Imiquimod clears squamous cell carcinoma in situ initially in {{c1::70-100%}}, versus {{c2::27-93%}} for 5-fluorouracil.'),
'XVCqowvwO/':dict(action='edit',reason='A5 study framing; Landmark tag removed',text='{{c1::Cetuximab}} produces tumor regression with low toxicity in unresectable cutaneous squamous cell carcinoma.',tags_rm=['!!PSU::Landmark.Studies::Skin']),
'JtsYGAEjj1':dict(action='edit',reason='B1 (162)',text='Squamous cell carcinoma surveillance: every {{c1::3 to 12 months}} for 2 years, every 6 to 12 months for 3 years, then annually.'),
# ---- melanoma
'uQH94SXTQQ':dict(action='edit',reason='C2 Extra narration',extra=''),
'fgx16gh1Ze':dict(action='keep',reason='Needs.Review stays'),
'7ey4WcdzF0':S('B6 trivia: annual incidence growth'),
'CLD5zNX8LA':S('B6 trivia: 2016 case count'),
'PiEYmUCHZP':S('B6 trivia: rank of melanoma among cancers in women'),
'hkZoFO7mxE':dict(action='edit',reason='A1 attribution',text='Melanoma lifetime risk is {{c1::2.6%}} for whites, {{c2::0.1%}} for blacks, and {{c3::0.6%}} for Hispanics.'),
'wXEfVCAZDV':S('B6 trivia: lifetime odds by sex'),
'E9AuIufp9m':S('B6 trivia: incidence crossover by age and sex'),
'1NC5qrr2LM':dict(action='edit',reason='A1 attribution',text='Melanoma presents localized in {{c1::82-85%}}, regional in {{c2::10-13%}}, and distant in {{c3::2-5%}}.'),
'KbCMRVokTE':dict(action='edit',reason='A1 attribution',text='Melanoma 5-year survival is {{c1::15-20%}} for distant disease and {{c2::20-78%}} for regional stage III disease.'),
'9bJckyk9et':dict(action='edit',reason='A2 tail is the tested reason; kept, E1',text='Melanoma risk is {{c1::10 to 20}} times higher for whites than blacks, but prognosis in darker skin is {{c2::worse}} because of delayed diagnosis.'),
'J2btSffpv2':dict(action='edit',reason='A1 attribution',text='A positive family history is present in {{c1::10%}} of melanoma patients, raising risk up to {{c2::eight}} times.'),
'teHuI07kPK':S('B6 trivia: hair-color risk multipliers'),
'Kv/qc3JEq2':dict(action='edit',reason='A1 attribution',text='The lower extremity is the most common melanoma site in {{c1::females}}, whereas {{c2::males}} more often have head and trunk lesions.'),
'II4zDmJLFh':dict(action='edit',reason='A1 attribution',text='A previous melanoma confers a {{c1::3-5%}} chance of a second melanoma.'),
'MBUzaFmEXa':dict(action='edit',reason='A1 author attribution; Extra fragments',text='Annual melanoma screening is recommended for high-risk asymptomatic patients aged {{c1::35 to 75}} years.',extra='high-risk: personal history of melanoma, BCC, SCC, AK, or immunocompromise<br>family history in first-degree relative or hereditary predisposition<br>high-risk physical features<br>UV overexposure (sunburn, indoor tanning)'),
'48qGBTSfg1':dict(action='edit',reason='A1 attribution',text='Physical examination alone is only {{c1::60-80%}} sensitive for melanoma.'),
'CxVX3mhhy9':dict(action='edit',reason='A1 attribution',text='Malignant potential of a congenital nevus depends more on {{c1::histology}} than on size.'),
'6FKJJgLAAB':dict(action='edit',reason='A1 attribution; Needs.Review stays',text='A congenital nevus carries a {{c1::6%}} lifetime melanoma risk, depending on size.'),
'JqroRumZrf':dict(action='edit',reason='A1 attribution; C2 Extra',text='Lentigo maligna gets {{c1::5-mm}} margins, though re-excision is often needed.',extra='5-mm margins: 8-20% recurrence<br>staged excision: 10-mm or greater margins usually needed, 1.7% recurrence at 2 years'),
'XogSDUpvEA':dict(action='edit',reason='B4 guessable ("but …")',text='Spitz nevus is {{c1::not::is/is not}} a melanoma precursor, despite resembling melanoma even histologically.'),
'aQTlEhQJiz':dict(action='edit',reason='A1 attribution',text='Lentigo maligna melanoma is the {{c1::least aggressive}} subtype and the one most clearly tied to {{c2::sunlight}} exposure.'),
'ngxNTr62vJ':dict(action='edit',reason='A1 attribution; B1',text='Lentigo maligna melanoma is {{c1::10-15%}} of cutaneous melanomas, favors {{c2::women}}, median age {{c3::70}} years.'),
'vMLrpLFOmT':dict(action='edit',reason='A1 attribution',text='Nodular melanoma is the {{c1::most aggressive}} type and affects men {{c2::twice}} as often as women.'),
'K1NGdbo69r':dict(action='edit',reason='A1 "in Grabb"',text='{{c1::Acral lentiginous}} melanoma accounts for more than {{c2::30%}} of melanomas in dark-skinned individuals.'),
'i7RqJCKNvM':dict(action='edit',reason='C1 Extra to fragments',extra='also concerning: age 50 to 70, Hutchinson sign, personal or family history of melanoma'),
'Wv586jDe2x':dict(action='keep',reason='Needs.Review stays'),
'ZG8myCnplh':S('B6 no testable fact ("diagnosed through histopathology")'),
'IU7JUg8XCP':S('B6 trivia: AJCC edition year'),
'BxuEK07SdO':dict(action='edit',reason='C2 Extra narration',extra='ulceration still stages; Clark level and diameter are not independent predictors'),
'uaSpLqX3St':dict(action='edit',reason='A1 "in Michigan"; needs Clark diagram',text='Clark level {{c1::II}} is invasion of the papillary dermis, with {{c2::88%}} 5-year survival.',tags_add=[NF]),
'eFbtA7gJBi':dict(action='edit',reason='needs Clark diagram',tags_add=[NF]),
'cCEasQ4WH0':dict(action='edit',reason='A1 attribution',text='Melanoma 5-year survival is {{c1::89%}} for Breslow depth under 0.76 mm and {{c2::25%}} for depth over 3.99 mm.'),
'05Q1pkmHc0':dict(action='edit',reason='C1 Extra',extra='a: without ulceration; b: with ulceration'),
'kbGv17c67I':dict(action='edit',reason='C1 Extra to fragments',extra='a: micrometastasis (after SLNB)<br>b: macrometastasis (clinically positive)<br>c: in-transit satellites without nodes (N2 only)'),
'I7HQXVcAdc':dict(action='edit',reason='B1 (176); Extra duplicated stem',text='Melanoma distant-metastasis prognosis: skin and soft tissue ({{c1::best}}), lung ({{c2::intermediate}}), other viscera such as liver ({{c3::worst}}).',extra='elevated LDH upstages skin or lung metastases to the worst group'),
'3OjOP0zETf':S('B7 duplicate of I7HQXVcAdc (liver metastasis worst prognosis)'),
'AZai9uZ7g9':dict(action='edit',reason='A1 attribution',text='{{c1::Lymph node involvement}} or in-transit metastases outweigh every other melanoma prognostic factor.'),
'd9yOBQls7l':dict(action='edit',reason='A1 attribution',text='{{c1::Trunk}} melanomas generally carry a worse prognosis than extremity lesions.'),
'evnevoSvn7':dict(action='edit',reason='A4 semicolon',text='Melanoma is biopsied {{c1::incisionally}} or {{c1::excisionally}}, never by {{c2::shave}}, which may obscure thickness.'),
'jmDw1s13MP':dict(action='edit',reason='A1 attribution',text='Excisional biopsy is preferred for melanoma lesions under {{c1::1.5 cm}}, with {{c2::1- to 2-mm}} margins.'),
'1DKSwFMIvX':dict(action='edit',reason='A1 attribution',text='A {{c1::5 to 7 mm}} punch biopsy is adequate for melanoma but may miss the thickest portion.'),
'lPMpynWl8A':dict(action='edit',reason='A1 "per Janis"; Needs.Review stays',text='Full-thickness biopsy is {{c1::not::is/is not}} required in subungual melanoma, as it offers no prognostic information.'),
'nHrJbIEFyv':dict(action='edit',reason='A1 attribution',text='Melanoma in situ gets {{c1::0.5-cm}} margins.'),
'oSiOKMV51W':dict(action='edit',reason='A1 attribution',text='Melanoma up to 2 mm thick gets {{c1::1- to 2-cm}} margins.'),
'wxYeVaoP8C':dict(action='edit',reason='A1 attribution',text='Melanoma thicker than 2 mm gets a {{c1::2-cm}} margin.'),
'F/DEjeb61S':dict(action='edit',reason='A1 attribution; Needs.Review stays',text='Melanoma wide local excision margins are {{c1::1 cm}} for lesions up to 1 mm and {{c2::2 cm}} for lesions 2 to 4 mm.'),
'C+91+3n+06':dict(action='edit',reason='A5 "little evidence"',text='Wider melanoma margins may reduce local recurrence but do not improve {{c1::overall survival}}.'),
'UCfdmSI6VZ':dict(action='edit',reason='C1 Extra',extra='imiquimod: toll-like receptor 7; clearance 50-93%, recurrence 24.5% (lentigo maligna)'),
'bZDVnvBq/N':dict(action='edit',reason='A1 attribution',text='Skip metastasis in sentinel lymph node biopsy for melanoma occurs in {{c1::0-2%}}.'),
'tLnMCx5+mq':dict(action='edit',reason='A1 attribution',text='Sentinel nodes are detected in {{c1::over 90-95%}} of melanoma patients.'),
'gNwg2P4X0w':dict(action='edit',reason='C1 Extra fragments (duplicate of kd4IC6MpiV removed)',extra='mark lesion edges before injection (dye obscures them)'),
'RB+cFZ0eqq':dict(action='edit',reason='B3 cloze on "no"',text='Elective lymph node dissection has {{c1::no::a/no}} role in melanoma when sentinel biopsy is negative or nodes are nonpalpable.'),
'XsIkNWV7PC':S('B6 trivia: failed vaccine names'),
'v76slzFtYU':dict(action='edit',reason='C1 Extra',extra='meta-analysis: under 4% improvement in event-free and overall survival'),
'ZlMj6bMSHh':dict(action='edit',reason='C1 Extra',extra='benefit: cervical over axillary over inguinal'),
# ---- MCC / DFSP / sarcoma
'41SN/pQfKI':S('B6 no testable fact (origin unknown)'),
'xZfiy0p/h0':S('B6 weak: "may be construed as a cyst"'),
'gRPIm8iRJH':dict(action='edit',reason='A1 attribution',text='Merkel cell carcinoma distribution is {{c1::50%}} head and neck, {{c2::40%}} extremities, and {{c3::10%}} trunk.'),
'OGMFr1ruZO':dict(action='edit',reason='B1 (165)',text='Suspect Merkel cell carcinoma in a rapidly expanding asymptomatic nodule in an immunocompromised patient or one over {{c1::50}} with UV exposure.'),
'N29olQNaWm':dict(action='keep',reason='Needs.Review stays'),
'Bz0whJ1sXb':dict(action='edit',reason='D1 figure 17.5',fig=[F175]),
'dKjtfpg7bS':dict(action='edit',reason='D1 figure 17.5',fig=[F175]),
'76PLvm1bdt':dict(action='edit',reason='D1 figure 17.5',fig=[F175]),
'AtbCy08zpG':dict(action='edit',reason='A1 "in Grabb"; Needs.Review stays',text='Dermatofibrosarcoma protuberans gets a {{c1::2- to 4-cm}} lateral margin with excision of the investing fascia.'),
'SJh7kbqt8/':dict(action='edit',reason='A5 "Many studies cite"; B1',text='Mohs excision of dermatofibrosarcoma protuberans has {{c1::lower}} recurrence but higher cost and delayed closure.'),
'vKKSTU5iPb':dict(action='edit',reason='C2 Extra duplicated stem',extra='fusion explains imatinib response'),
'RzkkWwOD+O':dict(action='edit',reason='A1 attribution',text='Ulcerative squamous cell carcinoma with head and neck nodal spread has {{c1::under 50%}} 5-year survival.'),
'MtQMEjvhsI':dict(action='edit',reason='A5 "most constantly defined"; C2 Extra',text='A giant congenital nevus is one {{c1::20 cm}} or larger in an adult, or expected to reach that size at full growth.',extra='infant equivalent: ~9 cm head and neck, ~6 cm body<br>other definitions: 1% BSA head and neck, 2% trunk, over 100 cm2'),
'Z4tfH1299F':dict(action='edit',reason='C2 Extra narration',extra='surgery does not reduce the risk; highest risk in trunk lesions; melanoma may arise outside the nevus'),
'B7A6hNyJfU':dict(action='edit',reason='C2 Extra narration',extra='risk is a generic biologic risk, highest in trunk lesions'),
'Mo8k00je0R':dict(action='edit',reason='C2 Extra narration',extra='basal cell carcinoma associates with nevus sebaceous, not congenital nevus'),
'leRvYJEt99':dict(action='edit',reason='C2 Extra narration',extra='giant nevi overall: ~4% lifetime transformation; severe dysplasia rules out observation; serial excision slower'),
'SLL6fTTeD2':dict(action='edit',reason='C2 Extra narration',extra='chronically sun-exposed face and neck'),
'v0umgvuoBr':dict(action='edit',reason='C2 Extra narration',extra='excision with 5- to 10-mm margins allows margin assessment'),
'vZCglCqZ1e':dict(action='edit',reason='C2 Extra narration',extra='imiquimod: toll-like receptor 7; clearance 50-93%, recurrence 24.5%<br>5-FU, cryotherapy, ED&C, laser: no high-quality evidence'),
'bjhptqoCMC':dict(action='edit',reason='C2 Extra narration',extra='also: warts, actinic keratosis, basal cell carcinoma'),
'xjnRmsE1mn':dict(action='edit',reason='C2 Extra narration',extra='rush permanent sections of Mohs margins: "slow Mohs"<br>Wood lamp inadequate for margins; confocal microscopy rarely available'),
'FRjtmDnbKf':dict(action='edit',reason='C2 Extra narration',extra='reason: melanocyte proliferation is hard to read on frozen section'),
'jCJeBrTP9I':dict(action='edit',reason='C2 Extra narration',extra='5-year survival 80% vs 91% for all melanomas (delayed diagnosis); location itself does not change prognosis'),
'MR7j7KDDbg':dict(action='edit',reason='C2 Extra narration',extra='least common subtype overall; most common in dark-skinned patients'),
'6spha8tJJy':dict(action='edit',reason='C2 Extra narration',extra='differential: subungual hematoma, onychomycosis, Addison disease<br>benign melanonychia common in dark-skinned patients'),
'4Dx/EEMfNO':dict(action='edit',reason='C2 Extra narration',extra='concerning: single digit, age 50 to 70, band over 3 mm or irregular, change in size or color, Hutchinson sign'),
'8/mOwi+k+/':dict(action='edit',reason='C2 Extra narration',extra='no randomized data; far less morbidity than amputation'),
'lxKeIfaOud':dict(action='edit',reason='C2 Extra narration',extra='prognosis: depth at diagnosis, regardless of margin status'),
'fvfsEegcP/':dict(action='edit',reason='C2 Extra narration',extra='ACOG: nonurgent surgery in the second trimester (preterm contractions, spontaneous abortion)<br>alternative: WLE under local, delayed SLNB'),
'LOqamhrslE':dict(action='edit',reason='C2 Extra narration',extra='NCCN: Breslow over 1 mm gets WLE plus SLNB; elective node dissection shows no survival advantage'),
'Nl7O0063G/':dict(action='edit',reason='C2 Extra narration',extra='mitotic rate irrelevant above 1 mm; positive deep margin may prompt SLNB only in thinner lesions'),
'pwb5P+FR/n':dict(action='edit',reason='C2 Extra narration',extra='head and neck sentinel node identification is as accurate as other sites'),
'JHj7JYKBFk':dict(action='edit',reason='C2 Extra narration',extra='no lateral intraepidermal extension (vs superficial spreading)'),
'nm4P5vVT58':dict(action='edit',reason='C2 Extra narration; Needs.Review stays',text='Sunscreen SPF values were developed to block {{c1::UVB}}, wavelength {{c2::290 to 320 nm}}.',extra='UVA: 320 to 400 nm<br>UVC: 1 to 290 nm, absorbed by the stratosphere<br>[VERIFY: the ASPS guide writes these wavelengths as "mm"; nanometers is correct]'),
'9QWaJ7dWsr':dict(action='edit',reason='C2 Extra narration',extra='MED: minimal erythema dose'),
'u4OkkPrlRl':dict(action='edit',reason='C2 Extra provenance line',extra='',addres='ASPS in-service study guide'),
'BqKfo6cf5Y':dict(action='edit',reason='C2 Extra narration; A6 parenthetical',text='The sunscreen agent historically responsible for sunblock allergy is {{c1::PABA}}.',extra='PABA: para-aminobenzoic acid; absent from most sunscreens since 2012'),
'c99ZF8ekBq':dict(action='edit',reason='C2 Extra provenance line',extra='',addres='ASPS in-service study guide'),
'Ul8mM+U2I9':dict(action='edit',reason='C2 Extra narration',extra='classic true/false trap<br>[MICHIGAN: 36% of BCCs arise in areas of prior AK, but from distinct cells of origin]'),
'py2khjJiLX':dict(action='edit',reason='C2 Extra narration',extra='arsenic source: historically medicinal solutions, otherwise industrial'),
'R2XfAz53I1':dict(action='keep',reason='passes'),
# ---- landmark cards
'yCmfQjHCU2':dict(action='edit',reason='8b: eponym card kept, restated as finding',text='{{c1::Gorlin}} and Goltz (1960) described the syndrome of multiple nevoid basal cell epitheliomas, jaw cysts, and bifid ribs.'),
'g7JjKtLNcQ':S('B6 landmark card tests authorship only'),
'TW8aZ3k7MN':S('B6 landmark card tests authorship only'),
'Dr4oyueMAP':S('B6 landmark card tests authorship only'),
'M+PMBQoFUj':S('B6 landmark card tests authorship only'),
'SSnuRo8ovz':S('B6 landmark card tests authorship only'),
'sdr6jRRaRl':S('B6 landmark card tests authorship only'),
'r/Pfawvfwb':S('B6 landmark card tests authorship only'),
'g0EaZEhWP8':S('B6 landmark card tests authorship only'),
'pDmXDcF8ij':S('B6 landmark card tests authorship only'),
'J69gmSwK0Z':S('B6 landmark card tests authorship only'),
'xagqCgSQS6':dict(action='edit',reason='C1 Extra',extra='intermediate thickness: 1 to 4 mm; interim report 2006, final 2014'),
'MKWAL7osyg':S('B7 duplicate of pKU78z4rZz (BCC arises in stratum basale)'),
}
# --- length fixes after first build (B1 >160) ---
def T(g,t,r='B1 trim'):
    E.setdefault(g,dict(action='edit',reason=r)).update(action='edit',text=t)
    if 'B1' not in E[g]['reason']: E[g]['reason']+= '; B1 trim'
E['7ibSpLUokJ'].update(text='{{c1::Marjolin}} (1828) first described squamous cell carcinoma arising in a {{c2::burn}} wound.')
T('AxPNfp7Qe2','Squamous cell carcinoma recurrence by differentiation: {{c1::7%}} well, {{c2::23%}} moderate, {{c3::28%}} poor.')
T('i7RqJCKNvM','Subungual melanoma is suggested by a nail band {{c1::over 3 mm}} or irregular, changing in size or color, on a {{c2::single}} finger.')
T('ZlMj6bMSHh','Adjuvant nodal-bed radiation in melanoma: {{c1::three or more}} positive nodes, a node {{c2::3 cm}} or larger, or extranodal extension.')
T('N29olQNaWm','Merkel cell carcinoma gets a wide {{c1::1- to 2-cm}} excision to fascia or pericranium, {{c2::regardless of tumor size}}.')
T('leRvYJEt99','Giant congenital scalp nevus with biopsy-proven severe dysplasia: {{c1::tissue expansion}}, excision, and closure.')
T('SLL6fTTeD2','{{c1::Lentigo maligna}} is the most common melanoma in situ, with about {{c2::5%}} lifetime risk of invasive progression.')
T('pwb5P+FR/n','Head and neck melanoma mapping to the {{c1::parotid}} calls for parotidectomy with {{c2::facial nerve}} preservation.')
T('/6BSq8JI8J','Moderate-risk head and neck sites for basal cell carcinoma recurrence: {{c1::cheek}}, {{c1::forehead}}, {{c1::scalp}}, {{c1::neck}}, {{c1::jawline}}.')
T('4C4bm+fEU4','Primary cutaneous squamous cell carcinoma 5-year recurrence is {{c1::3.1%}} after Mohs, {{c2::8.1%}} after excision, and {{c3::10%}} after radiotherapy.')
T('6SmAh/Gfrw','Radiation for basal cell carcinoma: persistent margins after high-risk excision, extensive {{c1::perineural}} involvement, or {{c2::nonsurgical candidates}}.')
T('6i89y3nxxF','AJCC melanoma T stage uses tumor {{c1::thickness}} and {{c1::ulceration}}, N stage lymph nodes, and M stage metastasis.')
T('8kfm0YS1hu','{{c1::Intradermal}} nevi are raised pale papules entirely within the dermis, appearing in the second or third decade on the face and neck.')
T('9jq2hS0FKj','{{c1::Nevus of Ito}} occurs on the posterior shoulder in the posterior supraclavicular and lateral cutaneous brachial nerve territories.')
T('AOpCMUO3hH','Mohs indications in primary lesions include high-failure areas: {{c1::periorbital}}, {{c1::periauricular}}, {{c1::nose}}, and {{c1::paranasal}}.')
T('B8ogzoLSG+','Atypical mole syndrome: more than {{c1::100}} nevi of 6 to 15 mm, at least one {{c2::over 8 mm}}, and at least one atypical.')
T('BeKzB5XDfo','Seborrheic keratosis requires {{c1::no::any/no}} treatment, though shave excision, cryosurgery, curettage, electrodesiccation, or laser may be used.','B1 trim; A4 semicolon')
T('FLP7R1duZJ','Skin tumors classify by embryonic origin as {{c1::epithelial}}, {{c1::neural crest}}, {{c1::cutaneous appendage}}, or {{c1::mesenchymal}}.')
T('FvZDqCDFKt','{{c1::Retinoids}} reverse sun damage by raising dermal collagen, inducing epidermal hyperplasia, and reducing keratinocyte and melanocyte atypia.')
T('Huy1/37BaU','Merkel cell carcinoma presents as a rapidly growing, {{c1::red or violet}}, solitary nodule in sun-exposed skin such as the head and neck.')
T('IV0rtqq/sK','Besides burns, Marjolin ulcer arises in {{c1::venous stasis ulcers}}, arterial ulcers, {{c1::osteomyelitis}}, {{c1::pressure ulcers}}, and fistulas.')
T('J/eh/4VAWh','Adjuvant {{c1::dabrafenib/trametinib}} is recommended for resected stage III or recurrent melanoma with a {{c2::BRAF V600}} mutation.')
T('SN6EzvG0yV','Sentinel lymph node biopsy precedes excision in {{c1::very high-risk}} cutaneous squamous cell carcinoma that is recurrent or has multiple risk factors.')
T('Tq2zetmvlt','{{c1::Extramammary Paget disease}} is intraepithelial carcinoma of the vulva, perianal, scrotal, or penile skin, with {{c2::7-40%}} associated malignancy.')
T('UEO0e9BU5z','Narrower melanoma margins suit the {{c1::face}} and other cosmetically sensitive sites, or where wide margins would impair {{c2::function}}.')
T('UxAjNF73Gb','Basal cell carcinoma risk factors: Fitzpatrick {{c1::I-II}}, family history of skin cancer, {{c2::male}} sex, HPV, and immunodeficiency.')
T('d9tjskDJw3','Melanoma excision depth should {{c1::not::should/should not}} include fascia, which raises metastatic risk without improving survival.','B1 trim; B3 hint on not')
T('dVV0zjYHPJ','Squamous cell carcinoma favors the {{c1::lower lip}} and {{c2::upper eyelid}}, whereas basal cell carcinoma favors the upper lip and lower eyelid.')
T('eEWybybOma','Superficial basal cell carcinoma is a sharply circumscribed, scaly, erythematous, {{c1::multicentric}} patch mistaken for {{c2::fungal infection or eczema}}.')
T('faxys5Hr8H','{{c1::Nevus of Ota}} is a blue-gray patch in the first and second {{c2::trigeminal}} divisions, seen in patients of Asian ancestry.')
T('fhgiIpKela','After basal cell carcinoma, complete skin examination is every {{c1::6 to 12 months}} for {{c2::5 years}}, then annually for life.')
T('i6BhhoPqhk','Albinism is defective melanin synthesis from {{c1::tyrosine}}, with impaired {{c2::tyrosinase}} in type 1 and normal tyrosinase in type 2.','B1 trim; A4 semicolon')
T('om08+62ULK','{{c1::Breslow thickness}} measures tumor depth in millimeters, whereas {{c2::Clark level}} grades histologic invasion through skin layers.')
T('uXN8kHf7BK','Pelvic node dissection for inguinal melanoma nodes: {{c1::more than 3}} superficial nodes involved or a positive {{c2::Cloquet}} node.')
T('vQtsTAMQl8','Nodular basal cell carcinoma favors the face: {{c1::cheeks}}, {{c1::nasolabial folds}}, {{c1::forehead}}, and {{c1::eyelids}}.')
T('vToj1vI/Kp','Morpheaform basal cell carcinoma sends {{c1::thin extensions into the deep dermis}}, causing inadequate resection and recurrence.')
T('wI61Sl0FG4','Mean survival with disseminated melanoma is {{c1::6 months}}, with {{c2::respiratory failure}} and CNS complications the usual causes of death.')
