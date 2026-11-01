#!/usr/bin/env python3
"""tagnames.py - the tag naming standard (Kim, 2026-10-31; Card Instructions v16 section 5.2).

Every !!PSU tag segment is Title Case with small words lower ('Lasers_in_Plastic_Surgery' -> 'Lasers'... is a SHORT name;
casing alone gives 'Principles_of_Flap_Design_and_Application'). Book chapter tags use a concise topic name (SHORT below),
never an excessively long one. Chapter numbers are 3 digits; split chapters carry two decimals: (008.04), (021.10).
Imported shared-deck namespaces (Netter plates, AnatoKing) are left exactly as they are.
"""
import re
SMALL = {"a", "an", "the", "and", "or", "nor", "but", "of", "in", "on", "at", "to", "for", "by", "with", "from", "into", "vs", "per", "via", "as"}

def title_word(w, first):
    parts = w.split("-"); out = []
    for i, p in enumerate(parts):
        if not p: out.append(p); continue
        if p.lower() in SMALL and not (first and i == 0): out.append(p.lower())
        elif p[0].islower(): out.append(p[0].upper() + p[1:])
        else: out.append(p)
    return "-".join(out)

def title_case(s):
    """'flap_design_and_application' -> 'Flap_Design_and_Application'; dots separate words too ('Review.of.PRS')."""
    toks = re.split(r"([_.])", s); out = []; first = True
    for t in toks:
        if t in ("_", ".") or not t: out.append(t); continue
        if re.fullmatch(r"\(\d+(\.\d+)?\)", t): out.append(t); continue
        out.append(title_word(t, first)); first = False
    return "".join(out)

def num(ch):
    """'8' -> '008', '8.4' -> '008.04', '21.10' -> '021.10'"""
    a, _, b = str(ch).partition(".")
    return f"{int(a):03d}" + (f".{int(b):02d}" if b else "")

ROMAN = {1: "I", 2: "II", 3: "III", 4: "IV", 5: "V", 6: "VI"}

NELIGAN = {  # Neligan 5e chapter key -> concise topic name
 "V1-1":"Innovation_in_Plastic_Surgery","V1-2":"History_of_Plastic_Surgery","V1-3":"Psychology_in_Practice","V1-4":"Ethics_and_Medicolegal_Issues",
 "V1-5":"Business_Principles","V1-6":"Value-Based_Healthcare","V1-7":"Digital_Photography","V1-8":"Perioperative_Imaging","V1-9":"Patient_Safety",
 "V1-10":"Anesthesia_and_Pain_Management","V1-11":"Evidence-Based_Medicine","V1-12":"Patient-Reported_Outcomes","V1-13":"Health_Services_Research",
 "V1-14":"Cancer_Management_Principles","V1-15":"Wound_Healing","V1-16":"Scar_Prevention_and_Revision","V1-17":"Skin_Grafting","V1-18":"Tissue_Engineering",
 "V1-19":"Cartilage_Repair_and_Grafting","V1-20":"Bone_Repair_and_Grafting","V1-21":"Peripheral_Nerve_Repair_and_Grafting","V1-22":"Fat_and_Adipose_Grafting",
 "V1-23":"Vascular_Territories","V1-24":"Flap_Physiology_and_Classification","V1-25":"Microvascular_Surgery","V1-26":"Tissue_Expansion_and_Implants",
 "V1-27":"Radiation_Therapy","V1-28":"Lymphedema_Pathophysiology","V1-29":"Nonmelanocytic_Skin_and_Soft-Tissue_Tumors","V1-30":"Melanoma",
 "V1-31":"Implants_and_Biomaterials","V1-32":"Transplantation","V1-33":"Technology_Innovation","V1-34":"Robotics","V1-35":"Digital_Technology",
 "V1-36":"Noninvasive_Aesthetic_Technologies","V1-37":"Education_and_Teaching","V1-38":"Global_Plastic_Surgery","V1-39":"Gender-Affirming_Surgery",
 "V2-1":"Managing_the_Aesthetic_Patient","V2-2":"Practice_Management_and_Social_Media","V2-3":"Aesthetic_Patient_Safety","V2-4":"Pain_Management",
 "V2-5":"Face_and_Neck_Blocks","V2-6":"Local_Anesthesia","V2-7":"Nonsurgical_Skin_Care","V2-8.1":"Injectables_Overview","V2-8.2":"Soft-Tissue_Fillers",
 "V2-8.3":"Botulinum_Toxin","V2-8.4":"Lasers","V2-8.5":"Chemical_Peels","V2-8.6":"Multimodal_Facial_Rejuvenation","V2-9.1":"Facial_Rejuvenation_Overview",
 "V2-9.2":"Facial_Anatomy_and_Aging","V2-9.3":"Facelift_Principles_and_Approaches","V2-9.4":"MACS_Lift","V2-9.5":"Platysma-SMAS_Plication",
 "V2-9.6":"Lateral_SMASectomy","V2-9.7":"Extended_SMAS","V2-9.8":"High_SMAS_Facelift","V2-9.9":"Lift-and-Fill_Facelift","V2-9.10":"Neck_Rejuvenation",
 "V2-9.11":"Male_Facelift","V2-9.12":"Secondary_Facelift","V2-9.13":"Perioral_Rejuvenation_and_Genioplasty","V2-9.14":"Facial_Feminization",
 "V2-10":"Brow_and_Eye_Overview","V2-11":"Forehead_Rejuvenation","V2-12":"Endoscopic_Brow_Lift","V2-13":"Blepharoplasty","V2-14":"Secondary_Blepharoplasty",
 "V2-15":"Asian_Facial_Cosmetic_Surgery","V2-16":"Facial_Fat_Grafting","V2-17":"Nose_Overview","V2-18":"Nasal_Analysis_and_Anatomy","V2-19":"Open_Rhinoplasty",
 "V2-20":"Closed_Rhinoplasty","V2-21":"Airway_and_the_Deviated_Nose","V2-22":"Secondary_Rhinoplasty","V2-23":"Otoplasty_and_Ear_Reduction","V2-24":"Hair_Restoration",
 "V2-25.1":"Liposuction_Overview","V2-25.2":"Liposuction_Techniques_and_Safety","V2-25.3":"SAFE_Liposuction_for_Deformities","V2-26":"Abdominal_Contouring_Overview",
 "V2-27":"Abdominoplasty","V2-28":"Lipoabdominoplasty","V2-29":"Truncal_Contouring_Overview","V2-30":"Bra-Line_Back_Lift","V2-31":"Belt_Lipectomy",
 "V2-32":"Lower_Lipo-Bodylift","V2-33":"Purse-String_Gluteoplasty","V2-34":"Lower_Bodylift_with_Gluteal_Flaps","V2-35.1":"Buttock_Augmentation_Overview",
 "V2-35.2":"Buttock_Implants","V2-35.3":"Buttock_Fat_Grafting","V2-36":"Upper_Limb_Contouring","V2-37":"Medial_Thigh_Lift","V2-38":"Post-Bariatric_Reconstruction",
 "V2-39":"Energy_Devices","V2-40":"Aesthetic_Genital_Surgery",
 "V3-1":"Craniomaxillofacial_Fractures","V3-2":"Scalp_and_Forehead_Reconstruction","V3-3":"Nasal_Reconstruction","V3-4":"Auricular_Construction",
 "V3-5":"Secondary_Cranio-Orbital_Deformities","V3-6.1":"Computerized_Planning_Introduction","V3-6.2":"Virtual_Orthognathic_Planning",
 "V3-6.3":"Computerized_Head_and_Neck_Planning","V3-7":"Post-Oncologic_Reconstruction","V3-8":"Head_and_Neck_Tumors","V3-9":"Midface_Reconstruction",
 "V3-10":"Local_Facial_Flaps","V3-11":"Lip_Reconstruction","V3-12":"Oral_Tongue_and_Mandible_Reconstruction","V3-13":"Pharyngoesophageal_and_Neck_Reconstruction",
 "V3-14":"Secondary_Facial_Reconstruction","V3-15":"Facial_Paralysis","V3-16":"Facial_Pain_and_Migraine_Surgery","V3-17":"Facial_Feminization",
 "V3-18":"Craniofacial_Embryology","V3-19.1":"Unilateral_Cleft_Lip_Introduction","V3-19.2":"Rotation_Advancement_Cheiloplasty","V3-19.3":"Extended_Mohler_Repair",
 "V3-19.4":"Anatomic_Subunit_Cleft_Lip_Repair","V3-20":"Bilateral_Cleft_Lip","V3-21.1":"Cleft_Palate_Introduction","V3-21.2":"Intravelar_Veloplasty",
 "V3-21.3":"Double_Opposing_Z-Palatoplasty","V3-21.4":"Buccal_Myomucosal_Flap","V3-21.5":"Buccal_Fat_Pad_Flap","V3-21.6":"Oral_Fistula_Closure",
 "V3-21.7":"Alveolar_Clefts","V3-21.8":"Cleft_Orthodontics","V3-21.9":"Velopharyngeal_Dysfunction","V3-21.10":"Secondary_Cleft_Deformities",
 "V3-21.11":"Cleft_Orthognathic_Surgery","V3-22":"Pediatric_Facial_Fractures","V3-23":"Orbital_Hypertelorism","V3-24":"Craniofacial_Clefts",
 "V3-25.1":"Craniosynostosis_Introduction","V3-25.2":"Nonsyndromic_Craniosynostosis","V3-25.3":"Syndromic_Craniosynostosis",
 "V3-25.4":"Craniosynostosis_Neurodevelopment","V3-26":"Craniofacial_Microsomia","V3-27":"Hemifacial_Atrophy","V3-28":"Robin_Sequence",
 "V3-29":"Treacher_Collins_Syndrome","V3-30":"Congenital_Melanocytic_Nevi","V3-31":"Vascular_Anomalies","V3-32":"Pediatric_Chest_and_Trunk_Deformities",
 "V3-33":"Pediatric_Tumors","V3-34":"Conjoined_Twins",
 "V4-1":"Lower_Extremity_Anatomy","V4-2":"Lower_Extremity_Trauma","V4-3.1":"Lymphedema_Introduction","V4-3.2":"Lymphedema_Imaging",
 "V4-3.3":"Lymphaticovenular_Bypass","V4-3.4":"Vascularized_Lymph_Node_Transplant","V4-3.5":"Lymphedema_Liposuction","V4-3.6":"Lymphedema_Excision",
 "V4-4":"Lower_Extremity_Sarcoma","V4-5":"Lower_Extremity_Coverage","V4-6.1":"Lower_Extremity_Pain","V4-6.2":"Lower_Extremity_TMR","V4-6.3":"Lower_Extremity_RPNI",
 "V4-7":"Skeletal_Reconstruction","V4-8":"Foot_Reconstruction","V4-9.1":"Diabetic_Foot_Introduction","V4-9.2":"Diabetic_Foot_Wounds_and_Amputation",
 "V4-9.3":"Diabetic_Foot_Vascularity_and_Coverage","V4-10":"Trunk_Anatomy","V4-11":"Chest_Reconstruction","V4-12":"Posterior_Trunk_Reconstruction",
 "V4-13":"Abdominal_Wall_Reconstruction","V4-14.1":"Gender_Confirmation_Diagnosis","V4-14.2":"Vaginoplasty","V4-14.3":"Phalloplasty",
 "V4-14.4":"Gender_Affirmation_Breast_Chest_and_Face","V4-15":"Vaginal_Reconstruction","V4-16":"Pressure_Sores","V4-17":"Perineal_Reconstruction",
 "V4-18":"Burn_Chemical_and_Electrical_Injuries","V4-19":"Extremity_Burn_Reconstruction","V4-20":"Burned_Face_and_Neck","V4-21":"Pediatric_Burns",
 "V5-1":"Aesthetic_Breast_Assessment","V5-2":"Breast_Implants","V5-3":"Primary_Breast_Augmentation","V5-4":"Fat_Transfer_to_the_Breast",
 "V5-5":"Augmentation_Mastopexy","V5-6":"Mastopexy_after_Massive_Weight_Loss","V5-7":"Augmentation_and_Mastopexy_Complications","V5-8":"Short_Scar_Breast_Reduction",
 "V5-9":"Inverted-T_Breast_Reduction","V5-10":"Breast_Implant_Illness","V5-11":"BIA-ALCL","V5-12":"Breast_Irrigation_Solutions","V5-13":"Breast_Implant_Imaging",
 "V5-14":"Breast_Implant_Explantation","V5-15":"Gynecomastia","V5-16":"Gender-Affirming_Breast_Surgery","V5-17":"Breast_Reconstruction_Planning",
 "V5-18":"Mastectomy_Perfusion_Assessment","V5-19":"Prosthetic_Reconstruction_Introduction","V5-20":"Prepectoral_Reconstruction",
 "V5-21":"One-Stage_Dual-Plane_Reconstruction","V5-22":"Two-Stage_Dual-Plane_Reconstruction","V5-23":"Total_Muscle_Coverage_Reconstruction",
 "V5-24":"Smile_Mastopexy","V5-25":"Prosthetic_Reconstruction_Complications","V5-26":"Prosthetic_Reconstruction_Revisions",
 "V5-27":"Abdominal_Free_Flaps_Introduction","V5-28":"Pedicled_TRAM_Flap","V5-29":"Latissimus_Dorsi_Flap","V5-30":"DIEP_Flap","V5-31":"Free_TRAM_Flap",
 "V5-32":"SIEA_Flap","V5-33":"Alternative_Free_Flaps","V5-34":"Gluteal_Free_Flaps","V5-35":"Medial_Thigh_Flaps","V5-36":"PAP_Flap","V5-37":"LAP_Flap",
 "V5-38":"Hybrid_Breast_Reconstruction","V5-39":"Flap_Innervation","V5-40":"Stacked_and_Conjoined_Flaps","V5-41":"Autologous_Reconstruction_Complications",
 "V5-42":"ERAS_in_Breast_Surgery","V5-43":"Autologous_Reconstruction_Revisions","V5-44":"Oncoplastic_Surgery_Introduction",
 "V5-45":"Oncoplastic_Reduction_and_Mastopexy","V5-46":"Oncoplastic_Local_Flaps","V5-47":"Breast_Cancer-Related_Lymphedema",
 "V5-48":"Reconstruction_and_Radiotherapy","V5-49":"Robotic_Breast_Reconstruction","V5-50":"External_Vacuum_Expansion_and_Fat","V5-51":"Nipple_Reconstruction",
 "V6-1":"Hand_Anatomy_and_Biomechanics","V6-2":"Upper_Extremity_Examination","V6-3":"Hand_and_Wrist_Imaging","V6-4":"Upper_Extremity_Anesthesia",
 "V6-5":"Internal_Fixation","V6-6":"Nail_and_Fingertip_Reconstruction","V6-7":"Hand_Fractures_and_Joint_Injuries","V6-8":"Wrist_and_Distal_Radius_Fractures",
 "V6-9":"Flexor_Tendon_Injuries","V6-10":"Extensor_Tendon_Injuries","V6-11":"Replantation","V6-12":"Mutilated_Hand","V6-13":"Non-Microsurgical_Thumb_Reconstruction",
 "V6-14":"Microsurgical_Thumb_Reconstruction","V6-15":"Hand_Infections","V6-16":"Hand_Tumors","V6-17":"Dupuytren_Disease","V6-18":"Hand_and_Wrist_Osteoarthritis",
 "V6-19":"Rheumatologic_Hand_and_Wrist","V6-20":"Occupational_Hand_Disorders","V6-21":"Nerve_Entrapment_Syndromes","V6-22":"Peripheral_Nerve_Repair",
 "V6-23":"Brachial_Plexus_Injuries","V6-24":"Tetraplegia","V6-25":"Tendon_Transfers","V6-26":"Nerve_Transfers","V6-27":"Free_Functioning_Muscle_Transfer",
 "V6-28":"Ischemic_Hand","V6-29":"Spastic_Hand","V6-30":"Stiff_Hand","V6-31":"Painful_Hand","V6-32":"Congenital_Hand_Embryology_and_Classification",
 "V6-33":"Congenital_Hand_Whole_Limb","V6-34":"Congenital_Hand_Proximodistal_and_Radioulnar_Axis","V6-35":"Congenital_Hand_Unspecified_Axis",
 "V6-36":"Congenital_Hand_Variant_Growth","V6-37":"Congenital_Hand_Tumorous_Conditions","V6-38":"Congenital_Hand_Contractures",
 "V6-39":"Pediatric_Upper_Extremity_Growth","V6-40":"Upper_Extremity_Amputee","V6-41":"Upper_Extremity_Allotransplantation","V6-42":"Aesthetic_Hand_Surgery",
 "V6-43":"Hand_Therapy",
}

def neligan_tag(key):
    v, c = key[1:].split("-", 1)
    return f"!!PSU::Resources::Neligan::Volume.{ROMAN[int(v)]}::({num(c)})_{title_case(NELIGAN[key])}"

SHORT = {  # (book namespace, chapter number) -> concise topic name; chapters not listed keep their title, title-cased
 ("Grabbs.Smith",2):"Wound_Healing_and_Chronic_Wounds",("Grabbs.Smith",4):"Flap_Design_and_Application",("Grabbs.Smith",5):"Microsurgery",
 ("Grabbs.Smith",7):"Muscle_and_Fasciocutaneous_Flaps",("Grabbs.Smith",8):"Nerve_Repair_and_Reconstruction",("Grabbs.Smith",9):"Neuroma_Pain",
 ("Grabbs.Smith",10):"Tissue_Expansion",("Grabbs.Smith",11):"Local_and_Regional_Anesthesia",("Grabbs.Smith",17):"Benign_and_Malignant_Skin_Conditions",
 ("Grabbs.Smith",19):"Burn_Reconstruction",("Grabbs.Smith",21):"Lasers",("Grabbs.Smith",22):"Cleft_Lip_and_Palate_Treatment",
 ("Grabbs.Smith",23):"Cleft_Embryology_and_Genetics",("Grabbs.Smith",26):"Craniosynostosis_and_Plagiocephaly",("Grabbs.Smith",35):"Facial_Trauma",
 ("Grabbs.Smith",40):"Lip_and_Cheek_Reconstruction",("Grabbs.Smith",49):"Fat_Grafting",("Grabbs.Smith",62):"Augmentation_and_Mastopexy",
 ("Grabbs.Smith",66):"Prosthetic_Breast_Reconstruction",("Grabbs.Smith",67):"Optimizing_Autologous_Breast_Reconstruction",
 ("Grabbs.Smith",68):"Autologous_Breast_Flap_Options",("Grabbs.Smith",70):"Breast_Cancer-Related_Lymphedema",("Grabbs.Smith",71):"Secondary_Breast_Reconstruction",
 ("Grabbs.Smith",72):"Nipple-Areolar_Reconstruction",("Grabbs.Smith",75):"Liposuction_Abdominoplasty_Belt_Lipectomy",
 ("Grabbs.Smith",87):"Wrist_Fractures_and_Dislocations",("Grabbs.Smith",92):"Tendon_Transfers",("Grabbs.Smith",105):"Rheumatoid_and_Inflammatory_Arthritis",
 ("Grabbs.Smith",108):"Chest_and_Trunk_Reconstruction",("Grabbs.Smith",110):"Lower_Extremity_Reconstruction",("Grabbs.Smith",112):"Lymphedema",
 ("Greens",2):"Acute_Hand_Infections",("Greens",7):"Metacarpal_and_Phalangeal_Fractures",("Greens",8):"Digital_Dislocations_and_Ligaments",
 ("Greens",14):"Distal_Radioulnar_Joint",("Greens",16):"Carpal_Fractures",("Greens",20):"Proximal_Ulna_Fractures",("Greens",31):"Tendon_Transfers_for_Nerve_Palsy",
 ("Greens",41):"Pediatric_Hand_and_Forearm_Fractures",("Greens",44):"Nonmicrosurgical_Upper_Extremity_Coverage",("Greens",45):"Free_Flaps_to_the_Upper_Extremity",
 ("Greens",50):"Major_Amputations_and_Prosthetics",("Greens",51):"Compartment_Syndrome_and_Volkmann_Contracture",("Greens",52):"Venomous_Injuries",
 ("Greens",53):"Complex_Regional_Pain_Syndrome",("Greens",55):"Rheumatoid_and_Inflammatory_Arthritis",("Greens",57):"Burned_Hand",
 ("Greens",58):"Skin_Tumors_of_the_Upper_Extremity",
 ("Janis",2):"Complex_Wound_Management",("Janis",3):"Sutures_and_Needles",("Janis",11):"Lasers",("Janis",13):"Pain_Management",("Janis",16):"Basics_of_Skin",
 ("Janis",18):"Scar_Management",("Janis",20):"Skin_Cancer_and_Melanoma",("Janis",90):"Upper_Extremity_Soft-Tissue_Coverage",
 ("Janis",96):"Benign_and_Malignant_Hand_Masses",("Janis",97):"Dupuytren_Disease",("Janis",122):"Massive_Weight_Loss_Body_Contouring",
 ("Michigan.Manuel",2):"Surgical_Technique_and_Wound_Care",("Michigan.Manuel",6):"Microsurgery_Endoscopy_and_Robotics",("Michigan.Manuel",9):"Fat_Grafting_and_Stem_Cells",
 ("Michigan.Manuel",13):"Malignant_Skin_and_Soft-Tissue_Lesions",("Michigan.Manuel",27):"Craniosynostosis_and_Syndromes",
 ("Michigan.Manuel",36):"Breast_Reduction_Augmentation_Mastopexy",("Michigan.Manuel",38):"Hand_and_Wrist_Anatomy_and_Exam",
 ("Michigan.Manuel",39):"Hand_and_Wrist_Fractures_and_Dislocations",("Michigan.Manuel",41):"Replantation_and_Fingertip_Injuries",
 ("Michigan.Manuel",42):"Nerve_Injuries_and_Tendon_Transfers",("Michigan.Manuel",43):"Arthritis_and_Dupuytren_Contracture",
 ("Michigan.Manuel",48):"Hand_Infections_and_Compartment_Syndrome",("Michigan.Manuel",54):"Acute_Burn_Care_and_Grafting",
 ("Michigan.Manuel",56):"Frostbite_SJS_and_TEN",
 ("Operative.Technique","P01-016"):"Facial_Laser_Resurfacing",("Operative.Technique","P03-001"):"Facial_Local_Anesthesia",
 ("Operative.Technique","P03-005"):"Scalp_Tissue_Expansion",("Operative.Technique","P03-026"):"Cheek_Tissue_Expansion",
 ("Operative.Technique","P03-015"):"Estlander_Flap",("Operative.Technique","P03-016"):"Karapandzic_Flap",("Operative.Technique","P03-017"):"Abbe_Flap",("Operative.Technique","P03-018"):"Nasolabial_Flap_for_Lower_Lip",
 ("Operative.Technique","P03-019"):"Radial_Forearm_Lip_Reconstruction",("Operative.Technique","P03-025"):"Cervicofacial_Cheek_Flaps",("Operative.Technique","P03-027"):"Radial_Forearm_Cheek_Reconstruction",("Operative.Technique","P03-028"):"Cheek_Skin_Grafts",
 ("Operative.Technique","P04-002"):"Augmentation_Pocket_Planes",("Operative.Technique","P04-003"):"Dual_Plane_Augmentation",
 ("Operative.Technique","P04-004"):"Round_and_Anatomic_Implants",("Operative.Technique","P04-006"):"Mastopexy_Techniques",
 ("Operative.Technique","P05-002"):"Sternal_Debridement_and_Flaps",("Operative.Technique","P05-003"):"Rectus_Flap_for_Chest_Reconstruction",
 ("Operative.Technique","P05-004"):"Omental_Flap_for_Chest_Reconstruction",("Operative.Technique","P05-005"):"Latissimus_Flap_for_Chest_Wall",
 ("Operative.Technique","P05-006"):"Serratus_Flap_for_Chest_Wall",("Operative.Technique","P05-032"):"Flank_and_Lumbar_Defects",
 ("Operative.Technique","P05-014"):"Panniculectomy_in_Super-Obesity",("Operative.Technique","P05-029"):"Gluteal_Flaps_for_Sacral_Ulcers",
 ("Operative.Technique","P05-030"):"Thigh_Flaps_for_Ischial_Ulcers",("Operative.Technique","P05-031"):"TFL_Flaps_for_Trochanteric_Ulcers",
 ("Operative.Technique","P06-001"):"Hand_Anesthesia_and_Emergencies",("Operative.Technique","P06-008"):"Carpometacarpal_Dislocation",
 ("Operative.Technique","P06-009"):"Thumb_UCL_Injuries",("Operative.Technique","P06-024"):"Rheumatoid_Hand_and_Wrist",
 ("Operative.Technique","P06-031"):"Median_Nerve_Tendon_Transfers",("Operative.Technique","P06-032"):"Ulnar_Nerve_Tendon_Transfers",
 ("Operative.Technique","P06-033"):"Radial_Nerve_Tendon_Transfers",("Operative.Technique","P06-034"):"Median-Ulnar_Tendon_Transfers",
 ("Operative.Technique","P07-005"):"Lower_Extremity_Fasciotomy",("Operative.Technique","P07-011"):"Foot_and_Ankle_Bone_Grafts",
 ("Operative.Technique","P07-012"):"Forefoot_Reconstruction",("Operative.Technique","P07-013"):"Medial_Plantar_Flap",
 ("Operative.Technique","P07-014"):"Heel_and_Plantar_Free_Flaps",("Operative.Technique","P07-015"):"Reverse_Sural_Artery_Flap",
 ("Operative.Technique","P07-016"):"Ankle_Free_Flap_Reconstruction",("Operative.Technique","P07-017"):"Lower_Extremity_Vascular_Reconstruction",
 ("Operative.Technique","P07-018"):"Diabetic_Foot_Ulcers",("Operative.Technique","P07-025"):"Lower_Leg_Free_Flap_Coverage",
 ("Operative.Technique","P07-026"):"Soleus_Flap_Coverage",("Operative.Technique","P07-032"):"Gastrocnemius_Flap_for_the_Knee",
 ("Operative.Technique","P07-033"):"Free_Flaps_for_the_Knee",("Operative.Technique","P07-044"):"Lower_Extremity_Amputation",
 ("Operative.Technique","P07-049"):"Burn_Excision_and_Grafting",("Operative.Technique","P07-050"):"Contracture_Reconstruction",
 ("Operative.Technique","P08-025"):"Burned_Eyelid_Reconstruction",("Operative.Technique","P08-027"):"Burned_Breast_Reconstruction",
 ("Operative.Technique","P08-028"):"Sacral_and_Pelvic_Pressure_Injuries",("Operative.Technique","P08-032"):"Fat_Grafting_for_Burn_Scar_Nerve_Entrapment",
 ("Operative.Technique","P08-055"):"Secondary_Neonatal_Brachial_Plexus_Palsy",
 ("PRS.Essentials",18):"Aesthetic_Breast_Surgery",
 ("Review.of.PRS",1):"Anesthesia_Safety_and_Practice",("Review.of.PRS",2):"Surgery_Trauma_and_Critical_Care",("Review.of.PRS",6):"Craniosynostosis_and_Syndromes",
 ("Review.of.PRS",9):"Breast_Anatomy_and_Congenital_Defects",("Review.of.PRS",13):"Peripheral_Nerve_and_Brachial_Plexus",
 ("Review.of.PRS",14):"Lower_Extremity_and_Lymphedema",("Review.of.PRS",16):"Hand_Masses_Vascular_and_Dupuytren",("Review.of.PRS",24):"Benign_Skin_Conditions",
 ("Review.of.PRS",30):"Body_Contouring_and_Liposuction",("Review.of.PRS",31):"Injectables_Lasers_and_Hair",
}
STRUCT = {"!!PSU::Resources::Michigan.Manuel::Part.V::(048)_Hand_Infections": "!!PSU::Resources::Michigan.Manuel::(048)_"}   # second spelling of one chapter: folded in

IMPORTED = ("Netter", "Anatoking", "AnatoKing")   # imported shared-deck namespaces keep their own scheme

def strip_title(t):
    t = re.sub(r"^(The|A)_", "", t)
    return t

def rename(tag):
    """old tag -> standard tag (unchanged when already standard). Netter and non-!!PSU tags are left alone."""
    if not tag.startswith("!!PSU::") or any(f"::Resources::{b}" in tag for b in IMPORTED): return tag
    if tag in STRUCT: tag = STRUCT[tag] + "X"
    tag = re.sub(r"::Part\.(\d)-::", lambda m: f"::Part.{int(m.group(1)):02d}::", tag)   # malformed 'Part.7-'
    tag = re.sub(r"(Operative\.Technique::Volume\.[IVX]+::)Part\.(\d)::", lambda m: f"{m.group(1)}Part.{int(m.group(2)):02d}::", tag)
    p = tag.split("::")
    if len(p) >= 4 and p[1] == "Resources":
        book = p[2]; leaf = p[-1]
        m = re.match(r"\((\d+(?:\.\d+)?)\)_?(.*)$", leaf)
        if m:
            if book == "Neligan": return tag   # Neligan tags are rebuilt from the chapter key (neligan_tag)
            n = int(m.group(1).split(".")[0])
            key = (book, n)
            if book == "Operative.Technique":
                part = next((x for x in p if x.startswith("Part.")), None)
                key = (book, f"P{part[5:]}-{n:03d}") if part else (book, n)
            name = SHORT.get(key) or strip_title(m.group(2))
            if tag.startswith("!!PSU::Resources::Michigan.Manuel::") and n == 48: p = ["!!PSU", "Resources", "Michigan.Manuel", leaf]
            p[-1] = f"({num(m.group(1))})" + (f"_{title_case(name)}" if name else "")
            return "::".join([p[0], p[1], p[2]] + [title_case(x) for x in p[3:-1]] + [p[-1]])
    return "::".join([p[0]] + [title_case(x) for x in p[1:]])
