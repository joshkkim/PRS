
# ======================= v15 update run, pass 2 (2026-10-13): Green's ch3 chronic infections =======================
SOURCES += ["Pass 2: Green's ch3 Chronic Infections read (body text, Tables 3.1 to 3.14, Figures 3.1 to 3.51)"]
GR3 = " [Green's Ch. 3]"; TG3 = upd.tag("greens", 3)
_GQC = {3: "A, Typical wart in the hand of a woman who frequently immerses her hands in water. B, A piece of medicated adhesive tape (Mediplast) slightly larger than the diameter of the wart is applied over the lesion. C, The tape is secured in place with waterproof tape (Coban).",
 4: "Orf can infect one or two fingers simultaneously. A, The lesion has an umbilicated red center, a white middle, and a peripheral violaceous halo. B, The lesion may be bulbous and affect multiple fingers.",
 5: "The initial lesion of cutaneous anthrax is a vesicle or vesicles surrounded by erythema. The vesicle contains clear or bluish fluid.",
 6: "An anthrax skin ulcer has a black central necrosis. The local lesion is painless but the regional lymph nodes may be enlarged and tender.",
 8: "A, Acute syphilitic chancre is red and oozes infected serous fluid. B, As the chancre heals spontaneously or with treatment, peripheral skin peels and the chancre shrinks.",
 11: "Pyoderma gangrenosum can occur in the upper arm and posterior chest wall.",
 12: "Neutrophilic dermatoses of the dorsal hands is characterized by pyogenic granuloma-like lesions on the dorsal side of both hands.",
 13: "Neutrophilic dermatoses of dorsal hands.",
 14: "Ringworm infection on the dorsum of the hand.",
 16: "Sporotrichosis of fifth finger in a gardener simulates a paronychial lesion. Note marching lesions in hand and forearm.",
 17: "Lymphocutaneous sporotrichosis. Subcutaneous erythematous nodules extended in a linear and ascending distribution on the right hand and forearm.",
 18: "Bilateral sporotrichosis of the hands may be due to simultaneous infection or contralateral inoculation.",
 19: "Sporotrichosis. A, Skin loss due to cutaneous sporotrichosis can be devastating when it is not diagnosed and treated early. B, Skin loss was treated by skin grafting.",
 20: "Sporotrichoid erythematous nodular and pustular marching lymphangitis in a Chinese woman during a 2014 M. marinum outbreak in New York City. The women cleaned fish without gloves.",
 24: "Cutaneous histoplasmosis in an immunocompromised renal transplant patient. A, Initial presentation with thumb soft tissue necrosis. B, Postdebridement photograph of the thumb. C, Granulomas containing H. capsulatum affecting the soft tissue of the dorsal hand, fingers, and thumb. D, H. capsulatum grew from anterior forearm musculature.",
 25: "Cutaneous mucormycosis in an immunocompetent host. A, Central necrosis with surrounding erythema after arterial puncture. B, The wound following debridement. C, Two-month follow-up after grafting.",
 26: "Mycobacterium marinum flexor tenosynovitis caused a sausage finger in a Chinese housewife during an outbreak in New York City. This finger was completely stiff in extension. A, Dorsal view. B, Volar view.",
 28: "Mycobacterium marinum tenosynovitis of extensor tendons in the hand. A, Recurrence after previous tenosynovectomy. B, Extensor tendon tenosynovitis. C, Extensor tendon rupture due to tenosynovitis.",
 30: "A, Mycobacterium scrofulaceum tenosynovitis of flexor tendons in the palm extended into carpal tunnel and forearm. B, Rice bodies extruded from the flexor tendons of the palm.",
 31: "Mycobacterium tuberculosis digital flexor tenosynovitis. A, Exploration reveals swelling along the whole synovial sheath extending into the carpal tunnel in a single finger. B, Rice bodies and exuberant synovium causing attrition of the flexor tendons. D to F, Granulomata with Langhans giant cells in the excised synovium.",
 32: "Dorsal hand Mycobacterium tuberculosis tenosynovitis. A, Extensor tenosynovitis of the hand. B, Opening the sheath reveals fibrinous and caseous material and rice bodies. C, Excision of the tenosynovium reveals fraying of the tendons.",
 33: "Mycobacterium tuberculosis flexor tenosynovitis of tendons of distal forearm and palm across transverse carpal ligament (compound palmar ganglion) with severe carpal tunnel syndrome. A, Swelling proximal and distal to the carpal tunnel. C, Opening the swelling reveals rice bodies typical of tuberculous infection.",
 34: "Wrist arthritis with dorsal cold abscess. A, Ganglion-like swelling of the wrist on exploration reveals cold abscess arising out of wrist joint. B and C, Radiographs showing diffuse rarefaction with cystic lesion in the lunate.",
 35: "Tuberculosis of the wrist joint. D and E, Radiographs showing advanced arthritis and bone destruction. F, Treated with wrist synovectomy and debridement followed by antituberculous treatment.",
 36: "Tubercular osteomyelitis of proximal phalanx with pathologic fracture and multiple discharging sinuses. A, Enlarged and painful proximal finger (sausage finger). B, Pathologic fracture with diffuse periosteal reaction and bone sclerosis.",
 37: "Phemister triad. A, Tuberculosis of the wrist joint can start in the synovium and cause subchondral erosions in the carpal bones. B, Gradually the hyaline cartilage is destroyed, the joint space is reduced, and the bones become osteopenic. C and D, Finally, there is destruction of supporting ligaments and volar subluxation of the radiocarpal joint.",
 38: "Tuberculous dactylitis can be single-digital or multidigital in the same hand, bilateral, or associated with tuberculosis of other joints.",
 40: "Hansen disease. The common sites of nerve involvement in the upper extremity are the ulnar nerve at the elbow, the median nerve just proximal to the carpal tunnel, and the sensory branch of the radial nerve. These nerves are closer to the skin and thus reside in colder temperatures.",
 41: "The clinical course of leprosy after infection with Mycobacterium leprae. Clinical disease manifests in under 5% of the infected individuals. Clinical spectrum of the disease depends on the immunity of the patient.",
 42: "The lesions of multibacillary Hansen disease are multiple and symmetric and those of paucibacillary Hansen disease are few and asymmetric.",
 44: "Surgical exposure of the ulnar nerve at the elbow in a case of Hansen disease. A, Extraperineurial pressure over the fibroosseous tunnel is decompressed. B, Intraepineurial pressure is released by longitudinal epineurotomy along the enlarged nerve.",
 45: "Ulnar nerve neuropathy. A, A 13-year-old boy presenting with recent onset of clawing of the little finger. C, After in situ decompression of the ulnar nerve. Simple external decompression is advised. Internal neurolysis or transposition is not advised and may lead to worsening of the clinical symptoms.",
 46: "Clinical features of a nerve abscess caused by Hansen disease are highly variable. A single swelling is the most common finding. Of abscesses, 58% are seen in the ulnar nerve."}
for _i, _c in _GQC.items(): _k(f"Q{_i}", "a", f"Green's Figure 3.{_i}. {_c}", f"Greens_ch003_fig3.{_i}.png", tags=[TG3])
_k("Q10", "a", "Green's Figure 3.10. Pyoderma gangrenosum is a mimicker of hand infections, but it is important to identify this condition because its treatment is nonsurgical.", "Greens_ch003_fig3.10.png", tags=[TG3])
TG32 = _tbl("Green's Table 3.2. Risk Factors of Commonly Associated Fungi.", ["Predisposing Host Risk Factors", "Fungi/Infection"], [
 ["Neutropenia (hematogenous malignancies)", "<i>Aspergillus</i>, mucormycosis"], ["Cell-mediated immune defects, including AIDS", "<i>Cryptococcus</i>"],
 ["Malnutrition", "<i>Aspergillus</i>, mucormycosis"], ["Diabetes", "Mucormycosis"],
 ["Corticosteroids", "<i>Cryptococcus, Pseudallescheria boydii (Allescheria boydii, Petriellidium boydii)</i>, mucormycosis"],
 ["Cytotoxic chemotherapy", "<i>Aspergillus</i>"], ["Exposure to pigeons", "<i>Cryptococcus</i>"]])
TG36 = _tbl("Green's Table 3.6. Differential Diagnosis and Treatment for Major Causes of Multiple, Marching, Linear Nodular Lymphangitis.",
 ["Organism", "Exposure History", "Diagnosis", "Preferred Therapy", "Alternative Therapy", "Duration of Treatment"], [
 ["<i>Sporothrix schenckii</i>", "Gardening, soil contamination, splinters, animal scratches or bites", "Biopsy and culture", "Itraconazole (Sporanox), 200 mg daily",
  "SSKI, five drops in water three times daily, slowly increased to 40–50 drops three times daily as tolerated.<br>Terbinafine (Lamisil), 250 mg twice daily", "Two months after resolution of lesions"],
 ["<i>Nocardia brasiliensis</i>", "Gardening, soil contamination, splinters", "Biopsy and culture", "TMP-SMX (Bactrim, Septra), two double-strength tablets three times daily",
  "Minocycline (Minocin), 200 mg once daily<br>See text for additional alternatives", "Three months"],
 ["<i>Mycobacterium marinum</i>", "Aquariums; fish handling; swimming in oceans, lakes, or pools", "Biopsy and culture", "Minocycline, doxycycline",
  "TMP-SMX<br>Rifampin, 10–15 mg/kg daily, with clarithromycin 15 mg/kg/day in two doses", "2 to 3 months after resolution of symptoms"],
 ["<i>Leishmania brasiliensis</i>", "Residence in or travel to endemic areas", "Biopsy and culture", "Stibogluconate sodium, 20 mg/kg daily, or meglumine antimonate, 20 mg/kg daily",
  "AmB (Fungizone IV), 0.25–1.00 mg/kg daily<br>See text for additional alternatives", "20 days"]],
 foot="<i>SSKI</i>, Supersaturated potassium iodide; <i>TMP-SMX</i>, trimethoprim-sulfamethoxazole.")
_t("TG32", "a", TG32, "Green's Table 3.2.", [TG3]); _t("TG36", "a", TG36, "Green's Table 3.6.", [TG3])

NEW += [
 _card("Mycobacterium marinum grows best at about {{c1::30°C}}, below the 37°C used for most mycobacteria.", ["Q26", "Q20"],
       dict(j="Culture in Lowenstein-Jensen medium at 31°C for up to 8 weeks" + JJ, m="Culture at 31°C and 37°C for extended period of time (sometimes months)" + M48,
            a="M. marinum, M. haemophilum, M. ulcerans, and S. schenckii grow best at 30°C. The rest of the mycobacteria grow best at 37°C; only one, M. xenopi, grows best at 42°C." + GR3),
       x="also at 30°C: Sporothrix schenckii, M. haemophilum, M. ulcerans<br>M. xenopi: 42°C<br>[CONFLICT: Janis and Michigan 31°C; Green's 30°C]", tags=[TM48, TG3]),
 _card("Sporotrichoid nodular lymphangitis after cleaning fish without gloves suggests {{c1::Mycobacterium marinum}}.", ["Q20", "TG36"],
       dict(a="Sporotrichoid erythematous nodular and pustular marching lymphangitis in a Chinese woman during a 2014 M. marinum outbreak in New York City. The women cleaned fish without gloves." + GR3),
       x="other causes of marching nodular lymphangitis: Sporothrix schenckii, Nocardia brasiliensis, Leishmania brasiliensis", tags=[TG3]),
 _card("Tuberculosis of the finger bones with endosteal resorption and subperiosteal hyperplasia is called {{c1::spina ventosa}}.", ["Q38", "Q36"],
       dict(a="Endosteal resorption of bone is followed by progressive subperiosteal hyperplasia and has been termed as spina ventosa (Latin spina, “spine”; ventosa, “distended with air”). Spina ventosa is a common presentation of TB of finger bones. Spina ventosa may present as a sausage finger." + GR3),
       x="presents as a sausage finger<br>painless, nonsuppurative swelling", tags=[TG3]),
 _card("In Hansen disease, the {{c1::ulnar}} nerve is always the first nerve trunk involved in the upper extremity.", ["Q40", "Q46", "Q45"],
       dict(a="The ulnar nerve is always the first nerve trunk to be involved in the upper extremity and is the most commonly affected with or without skin lesions." + GR3 + B + "Of abscesses, 58% are seen in the ulnar nerve." + GR3),
       x="sites of predilection: ulnar nerve at the elbow, median nerve proximal to the carpal tunnel, radial sensory branch<br>cooler nerves closer to the skin", tags=[TG3]),
 _card("For Hansen ulnar neuropathy, simple {{c1::external decompression}} is advised, not internal neurolysis or transposition.", ["Q45", "Q44"],
       dict(a="Simple external decompression is advised. Internal neurolysis or transposition is not advised and may lead to worsening of the clinical symptoms." + GR3), tags=[TG3]),
 _card("The WHO cardinal signs of Hansen disease are an anesthetic skin patch, {{c1::nerve thickening}}, and a hypopigmented skin lesion.", ["Q42", "Q40"],
       dict(a="The WHO has emphasized three cardinal signs for clinical diagnosis of HD: an anesthetic skin patch, nerve thickening, and a hypopigmented skin lesion. The diagnosis must be confirmed by bacteriologic examination. A skin smear positive for HD bacilli confirms the diagnosis. At least two of the first three cardinal signs, or the fourth (positive bacteriologic examination), should be present for the diagnosis of HD to be made." + GR3),
       x="diagnosis: two of the three, or a positive skin smear<br>enlarged nerves are pathognomonic", tags=[TG3]),
 _card("Multibacillary Hansen disease is treated with rifampicin, dapsone, and {{c1::clofazimine}}.", ["Q42"],
       dict(a="Rifampicin is combined with dapsone to treat PB leprosy. Rifampicin, dapsone, and clofazimine are combined to treat MB leprosy." + GR3 + B + "MDT regimen for PB leprosy is 6 months. MDP regimen for MB leprosy is 12 months." + GR3),
       x="paucibacillary: rifampicin and dapsone, 6 months<br>multibacillary: 12 months", tags=[TG3]),
 _card("Clinically, Hansen disease with more than {{c1::six}} skin lesions is classified as multibacillary.", ["Q42", "Q41"],
       dict(a="When a slit smear is not possible, a patient can be classified clinically by the number of skin lesions, but this is not ideal. A patient with more than six lesions is classified as MB, and one with less than six lesions as PB." + GR3 + B + "Any patient with a positive skin smear must be treated with the MDT regimen for MB leprosy." + GR3),
       x="any positive skin smear: treat as multibacillary", tags=[TG3]),
]
_u("7bz38xJF2m", None, add=dict(x="[CONFLICT: Green's; rice bodies are not diagnostic, also seen in rheumatoid arthritis, brucellosis, coccidioidomycosis, sporotrichosis, histoplasmosis]",
   a="Rice bodies are not diagnostic, as they may be found in rheumatoid arthritis, TB, and fungal infections such as coccidioidomycosis, sporotrichosis, and histoplasmosis." + GR3), tags_add=[TG3])
for _g in ["V/ts+sJdCc", "wIxv/sdI2U", "XWV7c0ZzRY", "qGLzIB7B1T"]:
    _u(_g, None, add=dict(a="The most common organisms causing these infections are Edwardsiella tarda, Vibrio species, and Aeromonas hydrophila." + GR52), tags_add=[TG52])

ASSIGN.clear(); ASSIGN.update({
 "52FbbcALJG": ["Q3"], "TVSylzPkZG": ["Q3"], "5p7cuELBS1": ["Q4"], "Hx0OnIsRt1": ["Q8"], "iVIcHN87Z3": ["Q12", "Q13"], "PBaXUxZBoS": ["Q10", "Q11"],
 "tLB6bs0Hkk": ["Q17", "Q16", "TG36"], "s8LrBtiy3s": ["Q16", "Q19", "Q18", "TG36"], "cdjvTnlFNE": ["Q24"], "//9avvblbg": ["Q25", "TG32"], "ezdu45GaZF": ["Q25", "TG32"],
 "5rAR6nW1xK": ["Q26", "Q28", "Q20"], "Dc8fyXNc75": ["Q26"], "K4jWytcoBv": ["Q26", "Q28", "TG36"], "i4s5RN0XMA": ["Q31", "Q32", "Q34", "Q35", "Q37", "Q36"],
 "7bz38xJF2m": ["Q30", "Q31", "Q32"], "l3M6bVf3e1": ["Q33"], "+zVEElgVq0": ["Q41", "Q42"], "8JJ/lgDZVC": ["Q14"], "+mzsqM0Amu": ["Q14"],
 "V/ts+sJdCc": ["V11"], "wIxv/sdI2U": ["V11"], "XWV7c0ZzRY": ["V11"], "qGLzIB7B1T": ["V11"], "sycROs+eOE": ["V11"],
})
# the anthrax card of pass 1 also gets the Green's ch3 anthrax figures
for _c in NEW:
    if _c["t"].startswith("Cutaneous anthrax skin lesions are"):
        for _kk in ("Q6", "Q5"):
            _c["a"] += B + K[_kk][1]
        _c["tags"] = list(dict.fromkeys(_c["tags"] + [TG3]))
figrun.apply(80, NEW, UPD, K, ASSIGN, strict=False)
for _g in ["BFZKnxy0dV", "h1dOvOsi8q", "QDn4LYohpb", "rSXz8MUvKw", "Qsery3t4Ha", "61aEXRtVbI", "4aFvaEtaW1", "vDDN8hIc7C", "Jy7Znqmju5"]:
    _u(_g, tags_add=[NFIG])

FIGSCOPE += ["greens 3"]
TBLSCOPE += ["greens 3"]
FIGUSED["greens8:3:3.10"] = "Greens_ch003_fig3.10.png"
FIGSKIP.update({
 "greens8:3:3.1": "early bacillary angiomatosis lesions in an AIDS patient; bacillary angiomatosis is not carded and not board-tested",
 "greens8:3:3.2": "bacillary angiomatosis ulcer; not carded, not board-tested",
 "greens8:3:3.7": "mycetoma case from Madura, India; mycetoma is not carded",
 "greens8:3:3.9": "yaws dactylitis photograph; yaws is not carded and not board-tested",
 "greens8:3:3.15": "second ringworm photograph showing concentric rings; tinea of the skin is not carded, Figure 3.14 carries the dermatophyte topic",
 "greens8:3:3.21": "cutaneous aspergillosis case photographs; aspergillosis of the hand is not carded",
 "greens8:3:3.22": "primary invasive aspergillosis case and hyphae micrograph; not carded",
 "greens8:3:3.23": "disseminated cryptococcal osteomyelitis case; cryptococcosis is not carded",
 "greens8:3:3.27": "Buruli osteomyelitis of the radius and ulna, a rare tropical case; not carded",
 "greens8:3:3.29": "Mycobacterium longobardum case photographs and ultrasound, a rare species; rice bodies are carried by Figures 3.30 to 3.32",
 "greens8:3:3.39": "tuberculous osteomyelitis of the radial shaft resembling a tumor, a long-bone case; hand tuberculosis is carried by Figures 3.31 to 3.38",
 "greens8:3:3.43": "rare initial presentations of Hansen disease (tenosynovitis, other unusual forms), case photographs",
 "greens8:3:3.47": "a second nerve-abscess photograph; nerve abscess is carried by Figure 3.46",
 "greens8:3:3.48": "cutaneous nerve abscesses photograph; carried by Figure 3.46",
 "greens8:3:3.49": "calcified nerve abscess photograph and radiograph, a late rarity",
 "greens8:3:3.50": "reconstruction of a first dorsal interosseous gutter after Hansen palsy, a cosmetic procedure not carded",
 "greens8:3:3.51": "primary hydatid cyst of the scaphoid, a parasitic rarity not carded",
})
TBLSKIP.update({
 "greens8:3:tbl3.1": "two-page catalog of about 60 organisms down to parasites and insects with abbreviation-coded regimens; its board-tested organisms (M. marinum, sporotrichosis, Hansen disease, anthrax, Erysipelothrix, Histoplasma) are carded with Green's text and Neligan Table 15.1",
 "greens8:3:tbl3.3": "approximate incidences of fungal osteomyelitis and joint involvement in fungemia; percentages not board-tested",
 "greens8:3:tbl3.4": "list of fungal organisms with older regimens (ketoconazole, miconazole); current preferred agents are on Green's Table 3.6 and Neligan Table 15.1",
 "greens8:3:tbl3.5": "plus-minus grid of antifungal spectra by drug; pharmacology detail not board-tested",
 "greens8:3:tbl3.7": "catalog of 21 nontuberculous mycobacterial species with year identified and growth notes; its M. marinum row (grows at 30°C; clarithromycin, minocycline, TMP-SMX, ethambutol, rifampin) is carded on the marinum notes",
 "greens8:3:tbl3.8": "growth rates of mycobacterial species in the laboratory; not board-tested",
 "greens8:3:tbl3.9": "antituberculous drug list with doses and side effects; drug dosing not board-tested",
 "greens8:3:tbl3.10": "national tuberculosis treatment guidelines of India; not applicable to the US board",
 "greens8:3:tbl3.11": "immunologic and histologic spectrum of Hansen disease (TT to LL); the clinical classification that is tested is carded from the text and Figure 3.41",
 "greens8:3:tbl3.12": "bacteriologic index grading of slit-skin smears; laboratory grading not board-tested",
 "greens8:3:tbl3.13": "classification of lepra reactions; not board-tested",
 "greens8:3:tbl3.14": "treatment of lepra reactions with corticosteroid and thalidomide doses; not board-tested",
})
NOTES += [
 "Pass 2 (Green's ch3) done in the same build: 8 new cards (M. marinum culture temperature, sporotrichoid lymphangitis, spina ventosa, four Hansen disease cards, multibacillary threshold).",
 "Green's Table 3.6 gives minocycline or doxycycline as preferred therapy for M. marinum; Grabb (K4jWytcoBv) gives clarithromycin plus ethambutol. Table placed on that note; card text follows Grabb.",
 "Phemister triad: Green's ch3 prints 'The Phemister triad of radiographic findings—juxtaarticular osteoporosis,' and the sentence is cut off at the page break in the PDF, so no card was written; Figure 3.37 is placed on i4s5RN0XMA.",
 "Needs.Figure after pass 2 (no figure of the subject in any scope book): onychomycosis treatment and organism cards (BFZKnxy0dV, h1dOvOsi8q, QDn4LYohpb, rSXz8MUvKw, Qsery3t4Ha, 61aEXRtVbI), molluscum contagiosum (4aFvaEtaW1), blastomycosis (vDDN8hIc7C), coccidioidomycosis (Jy7Znqmju5).",
]
