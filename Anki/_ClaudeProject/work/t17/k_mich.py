TM131 = _tbl("Table 13-1. Fitzpatrick classification of skin type.", ["", "Skin phototype", "Unexposed areas", "Tanning history"], [
 ["I", "Never tan, always burn", "Pale/milky white", "Red sunburn, painful swelling, skin peels"],
 ["II", "Sometimes tan, usually burn", "Very light brown, sometimes freckles", "Usually burn, pinkish or red coloring, light brown tan gradually develops"],
 ["III", "Usually tan, sometimes burn", "Light tan, brown, and olive", "Rarely burn with moderately rapid tanning response"],
 ["IV", "Always tan, rarely burn", "Brown, dark brown, or black", "Rarely burn with rapid tanning response"]])
TM132 = _tbl("Table 13-2. Anatomic sites of cutaneous melanoma according to sex.", ["Anatomic Site", "Men: Percent", "Men: Median age, y", "Women: Percent", "Women: Median age, y"], [
 ["Face", "8.2", "66", "10.1", "70"], ["Scalp", "5.1", "64", "2.0", "61"], ["Neck", "2.2", "57", "1.6", "56"],
 ["Anterior trunk", "16.3", "55", "7.7", "45"], ["Posterior trunk", "39.3", "55", "17.1", "48"], ["Genital region", "0.2", "59", "0.8", "65"],
 ["Upper extremity", "12.2", "58", "18.4", "59"], ["Lower extremity", "16.5", "52", "42.3", "56"]])
TM133 = _tbl("Table 13-3. Melanoma thickness grading.", ["Clark level", "Skin layer/depth", "5-y survival (%)"], [
 ["I", "In situ", "100"], ["II", "Papillary dermis", "88"], ["III", "Papillar-reticular dermis", "66"], ["IV", "Reticular dermis", "55"], ["V", "Subcutaneous", "22"],
 ["<b>Breslow depth (mm)</b>", "", "<b>5-y survival (%)</b>"],
 ["&lt;0.76", "", "89"], ["0.76–1.49", "", "75"], ["1.5–2.49", "", "58"], ["2.5–3.99", "", "46"], ["&gt;3.99", "", "25"]])
TM135 = _tbl("Table 13-5. Recommended surgical margins for melanoma excision.", ["Melanoma thickness (mm)", "Margin (cm)"], [
 ["In situ", "0.5"], ["&lt;1", "1"], ["1–4", "2"], ["&gt;4", "2–3 (controversial)"]])
TM136 = _tbl("Table 13-6. Tissue classification of soft tissue sarcomas.", ["Tissue of origin", "Benign soft tissue tumor", "Malignant soft tissue tumor"], [
 ["Fat", "Lipoma", "Liposarcoma"], ["Fibrous tissue", "Fibroma", "Fibrosarcoma"], ["Smooth muscle", "Leiomyoma", "Leiomyosarcoma"],
 ["Skeletal muscle", "Rhabdomyoma", "Rhabdomyosarcoma"], ["Cartilage", "Chondroma", "Chondrosarcoma"], ["Bone", "Osteoma", "Osteosarcoma"], ["Blood vessel", "Hemangioma", "Angiosarcoma"]])
TM137 = _tbl("Table 13-7. AJCC \"GTNM\" classification and stage groupings of soft tissue sarcomas.", ["Stage", "Description"], [
 ["<i>Histologic grade</i>", ""], ["G1", "Well-differentiated"], ["G2", "Moderately well-differentiated"], ["G3", "Poorly differentiated"], ["G4", "Undifferentiated"],
 ["<i>Primary tumor size</i>", ""], ["T1", "Tumor ≤5 cm in greatest diameter"], ["T2", "Tumor &gt;5 cm in greatest diameter"],
 ["<i>Regional lymphatic involvement</i>", ""], ["N0", "No known metastases to lymph nodes"], ["N1", "Verified metastases to lymph nodes"],
 ["<i>Distant metastasis</i>", ""], ["M0", "No known distant metastases"], ["M1", "Known distant metastases"]]) + \
 "<br>" + _TB + "<tr><th>Stage</th><th>Groupings</th><th>5-y survival (%)</th></tr>" + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in [
 ("IA", "G1, T1, N0, M0", "80"), ("IB", "G1, T2, N0, M0", ""), ("IIA", "G2, T1, N0, M0", "60"), ("IIB", "G2, T2, N0, M0", ""),
 ("IIIA", "G3-4, T1, N0, M0", "35"), ("IIIB", "G3-4, T2, N0, M0", ""), ("IVA", "Any G, any T, N1, M0", "&lt;10"), ("IVB", "Any G, any T, N1, M1", "")]) + "</table>"
