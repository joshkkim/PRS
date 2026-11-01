# Tables for the ch 21 figure rerun (2026-10-28), typed from page images and checked against the page text (work/tblcheck.py).
TB = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
def _t(cap, head, rows, foot=""):
    h = ("<tr>" + "".join(f"<th>{c}</th>" for c in head) + "</tr>") if head else ""
    r = "".join("<tr>" + "".join(c if c.startswith("<td") else f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return f"<b>{cap}</b><br>{TB}{h}{r}</table>" + (f"<br>{foot}" if foot else "")

J11_1 = _t("Table 11.1. Common lasers in plastic surgery.", ["Name", "Wavelength (nm)", "Target Chromophore", "Clinical Application", "Key Points"], [
 ["Green dye", "510", "Melanin", "Café-au-lait macules", ""],
 ["KTP", "532", "Oxyhemoglobin<br>Melanin<br>Tattoo pigment", "Venous and venolymphatic malformations, facial telangiectasias, spider veins, pigmented lesions, tattoo removal, hypertrophic scars and keloids",
  "Nd:YAG sent through frequency-doubling KTP crystal<br>Wider selection of pulse widths<br>Less post-treatment purpura<br>Higher melanin absorption (used in Fitzpatrick I–III)<br>High rate of hyperpigmentation<br>Best for red tattoo inks"],
 ["Yellow dye", "585, 595", "Oxyhemoglobin", "Hemangiomas, port-wine stains, facial telangiectasias, spider veins, hypertrophic scars and keloids", "Better for superficial lesions<br>High rate of post-treatment purpura"],
 ["Ruby", "694", "Melanin<br>Tattoo pigment", "Pigmented lesions, tattoo removal", ""],
 ["Alexandrite", "755", "Oxyhemoglobin<br>Melanin<br>Tattoo pigment", "Spider veins, pigmented lesions, hair removal, tattoo removal", "Best for green tattoo ink"],
 ["Diode", "800, 810, 940, 980", "Oxyhemoglobin<br>Melanin", "Facial telangiectasias, spider veins, pigmented lesion, hair removal, liposuction", ""],
 ["Nd:YAG", "1064 1320<br>Near-infrared", "Oxyhemoglobin<br>Melanin<br>Tattoo pigment", "Hemangiomas, venous and venolymphatic malformations, facial telangiectasias, spider veins, pigmented lesions, hair removal, tattoo removal, hypertrophic scars and keloids, liposuction",
  "Deeper penetration (4–8 mm)<br>Near-infrared more poorly absorbed by melanin (safer in Fitzpatrick IV–VI)"],
 ["Fraxel", "1550<br>Infrared", "Water", "fractionated skin resurfacing", "Non-Ablative"],
 ["Er:YAG", "2940", "Water", "Skin resurfacing", "Ablative"],
 ["CO<sub>2</sub>", "10,600", "Water", "Skin resurfacing", "Ablative"]],
 "<i>KTP,</i> Potassium titanyl phosphate.")

J11_2 = _t("Table 11.2. Devices used to treat vascular lesions.", ["Device", "Wavelength (nm)", "Skin Types", "Tan"], [
 ["Pulsed dye", "585–595", "I–IV", "No"], ["KTP", "532", "I–III", "No"], ["Nd:YAG", "1064", "I–VI", "Yes"], ["IPL/BBL", "560–1400", "I–IV", "No"]],
 "<i>IPL/BBL,</i> Intense pulsed light/broadband light; <i>KTP,</i> potassium titanyl phosphate.")

J11_3 = _t("Table 11.3. Devices used for hair removal.", ["Device", "Wavelength (nm)", "Hair Color", "Skin Type", "Tan", "Currently Used"], [
 ["Alexandrite", "755", "Dark", "I–IV", "<b>No</b>", "Yes"], ["Diode", "810", "Dark", "I–VI", "Yes", "Yes"], ["Nd:YAG", "1064", "Dark", "I–VI", "Yes", "Yes"], ["IPL/BBL", "690 +", "Dark", "I–IV", "<b>No</b>", "Yes"]],
 "<i>IPL/BBL,</i> Intense pulsed light/broadband light.")

J11_4 = _t("Table 11.4. Full-field and fractional resurfacing devices.", ["Name", "Wavelength (nm)", "Ablative", "Nonablative", "Full Field", "Fractional"], [
 ["CO<sub>2</sub>", "10,600", "Yes", "No", "Yes", "Yes"], ["Erbium", "2,940", "Yes", "No", "Yes", "Yes"], ["YSGG", "2,790", "Yes", "No", "Yes", "Yes"],
 ["Thulium", "1,927", "No", "Yes", "No", "Yes"], ["Er:Glass", "1,540", "No", "Yes", "No", "Yes"], ["Nd:YAG", "1,440", "No", "Yes", "No", "Yes"],
 ["Nd:YAG", "1,319", "No", "Yes", "Yes", "Yes"], ["Nd:YAG", "1,064", "No", "Yes", "Yes", "No"]],
 "<i>Nd:YAG,</i> Neodymium:yttrium-aluminum-garnet; <i>YSGG,</i> yttrium-scandium-gallium-garnet.")

M11_1 = _t("Table 11-1. Common applications of lasers in plastic surgery.", ["Indication", "Laser", "Wavelength (nm)", "Applications"], [
 ["<b>Skin resurfacing</b>", "CO<sub>2</sub>", "10,600", "Rhytides, photodamage, acne scars, epidermal nevi, sebaceous hyperplasia, seborrheic keratoses, skin laxity"],
 ["", "Er:YAG", "2,940", "Rhytides, acne scars, skin laxity, photodamage"],
 ["<b>Vascular lesions</b>", "Pulsed dye", "585–595", "Capillary vascular malformations, hemangiomas, telangiectasias in rosacea, port-wine stains"],
 ["", "KTP", "532", "Pigmented lesions, vascular lesions including resistant port-wine stains"],
 ["<b>Pigmented skin lesions</b>", "Q-switched Ruby", "694", "Pigmented lesions, blue/black/green tattoos"],
 ["", "Q-switched alexandrite", "755", "Pigmented lesions, blue/black/green tattoos"],
 ["", "Nd:YAG", "1064", "Pigmented lesions, blue/solar lentigines, macules, black tattoos"],
 ["", "Frequency-doubled Nd:YAG", "532", "Pigmented lesions, red/orange/yellow"],
 ["<b>Hair removal</b>", "Normal mode Ruby", "694", "Hair removal"],
 ["", "Normal mode alexandrite", "755", "Hair removal"],
 ["", "Normal Nd:YAG", "1,064", "Hair removal"],
 ["", "Diode", "800–810", "Hair removal"]])

O830_1 = _t("Operative Techniques Table 1. General settings used with pulsed-dye laser.", ["Vascular lesion", "Wavelength (nm)", "Fluence (J/cm<sup>2</sup>)", "Pulse Duration (ms)", "Spot Size (mm)"], [
 ["Hemangioma", "585–595", "4–8.5", "0.45–3", "5–10"], ["Port-wine stain", "585–595", "5.5–11", "0.45–3", "7–12"]])

R31_2 = _t("Review of PRS Table 31.2. Classification of ablative procedures by depth.", ["Classification", "Resurfacing Procedures", "Depth of Ablation"], [
 ["Superficial", "α- or β-hydroxy acid chemical peels (salicylic acid, 10% to 70% glycolic acid, 10% to 25% trichloracetic acid [10% to 35%]), microdermabrasion", "&lt;60 µm (stratum granulosum to immediately above superficial papillary dermis)"],
 ['<td colspan="3">Jessner’s solution (lactic acid, 14 mL; salicylic acid, 14 g; resorcinol, 14 g)</td>'],
 ["Medium", "Jessner’s solution + 35% TCA or 70% glycolic acid", "60–450 µm (papillary dermis to upper reticular dermis)"],
 ['<td colspan="3">Phenol 88% (full strength)</td>'], ['<td colspan="3">Dermabrasion</td>'], ['<td colspan="3">Laser and plasma resurfacing, depending on fluence and number of passes</td>'],
 ["Deep", "Baker-Gordon phenol peel", "450–800 µm (up to midreticular dermis)"],
 ['<td colspan="3">Dermabrasion</td>'], ['<td colspan="3">CO<sub>2</sub> laser resurfacing, depending on fluence and number of passes</td>']],
 "<i>TCA,</i> tricyclic acid.")

R31_3 = _t("Review of PRS Table 31.3. Lasers in plastic surgery.", ["Laser", "Wavelength (NM)", "Target/Mechanism", "Uses/Benefits", "Drawbacks"], [
 ["Pulsed dye", "595", "Oxyhemoglobin<br>Red, yellow, orange pigments/selective fragmentation and phagocytosis", "Port-wine stains, vascular lesions, scars", "Can be painful, posttreatment bruising, multiple treatments necessary for effect"],
 ["Q-switched ruby", "694", "Melanin: rupture of cells<br>Black, blue, violet pigments/selective fragmentation and phagocytosis", "Very effective on dark pigments, nevus of Ota, road rash, hair reduction<br>Minimal collateral thermal injury", "Not effective on red or yellow pigments, may cause breaks in the skin"],
 ["Q-switched Nd:YAG (neodymium: yttrium-aluminum-garnet)", "532+1064", "Red, brown, orange pigments/selective fragmentation and phagocytosis", "Wider spectrum of uses, pigmented lesions, hair reduction<br>Superior red pigment removal (532)", "Ineffective on darker pigments"],
 ["Alexandrite", "755", "Melanin<br>Green and black pigments", "Tattoos, hair reduction", "Ineffective on red pigments"],
 ["Intense pulsed light (IPL)", "510–1200", "", "Sun damage (pigmented lesions), telangiectasia, rosacea, hair reduction<br>Simple and easy to use, no sedation necessary, nonablative, minimal complications", "Nonselective, multiple treatments necessary for effect"],
 ["Erbium", "2940", "Water", "Skin resurfacing<br>One pass yields 10–30 µm of ablation, affinity for H<sub>2</sub>O is 10× that of CO<sub>2</sub> laser, minimal collateral damage", "No visual endpoint to ablation, no limit to ablative depth, less collagen remodeling, ablative"],
 ["Carbon dioxide (CO<sub>2</sub>)", "10,600", "Water", "Skin resurfacing<br>One pass yields 150–200 µm of ablation, immediate collagen tightening, increased neocollagen formation, visual color change highlights endpoint<br>Dermis devoid of H<sub>2</sub>O prevents further ablation", "Increased collateral tissue damage, pigmentary alterations, postoperative erythema; ablative, sedation required"]])

G46_1 = _t("Table 46.1. Fitzpatrick skin types.", [], [
 ["<b>Type I</b>", "Always burns, never tans, extremely fair complexion"], ["<b>Type II</b>", "Always burns, sometimes tans, fair complexion"],
 ["<b>Type III</b>", "Sometimes burns, always tans, medium complexion"], ["<b>Type IV</b>", "Rarely burns, always tans, olive complexion"],
 ["<b>Type V</b>", "Never, burns, always tans, medium brown complexion"], ["<b>Type VI</b>", "Never burns, always tans, markedly dark brown/black complexion"]])
