_TB = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
def _tbl(cap, head, rows, foot=""):
    h = "<tr>" + "".join(f"<th>{c}</th>" for c in head) + "</tr>"
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<b>{cap}</b><br>" + _TB + h + b + "</table>" + (f"<br>{foot}" if foot else "")
def _fig(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
TJ161 = _tbl("Table 16.1. Contents of skin layers.", ["", "Cells", "Appendages", "Function/Responses"], [
 ["Epidermis", "Keratinocyte (predominant)", "", "Protective barrier"],
 ["", "Melanocyte", "", "Pigmentation UV protection"],
 ["", "Langerhans cell", "", "Immunity (antigen presentation)"],
 ["", "Merkel cell", "", "Constant touch and pressure Static two-point discrimination"],
 ["Dermis", "Fibroblast", "", "Collagen/elastic fiber<br>Ground substance"],
 ["", "Macrophage", "", "Scavenger"],
 ["", "Mast cell", "Hair follicle", "Allergic response"],
 ["", "", "Sebaceous gland", "Sebum"],
 ["", "", "Eccrine sweat gland", "Thermoregulation"],
 ["", "", "Apocrine sweat gland", "Sweat"],
 ["", "", "Naked nerve fiber", "Pain<br>Temperature<br>Chemoreceptor"],
 ["", "", "Meissner's corpuscle", "Light touch<br>Dynamic two-point discrimination"],
 ["", "", "Pacinian corpuscle", "Vibration<br>Deep pressure"],
 ["", "", "Bulb of Krause", "Temperature (cold)"],
 ["", "", "Ruffini ending", "Sustained pressure Temperature (hot)"],
 ["Hypodermis", "Adipocyte", "", "Insulation<br>Energy"],
 ["Muscle", "Striated muscle cell", "", "Movement"]])
TJ162 = _tbl("Table 16.2. Five layers of epidermis.", ["Layer", "Cell Types", "Clinical Significance"], [
 ["Stratum corneum", "Nonviable keratinocytes", "Responsible for thickness of glabrous skin<br>Exfoliates with use of topical tretinoin"],
 ["Stratum lucidum", "Nonviable keratinocytes", ""],
 ["Stratum granulosum", "Marginally viable keratinocytes", "Thickens the most with tissue expansion"],
 ["Stratum spinosum", "Viable keratinocytes", ""],
 ["Stratum basale", "Mitotically active keratinocytes, mwelanocytes, tactile cells, nonpigmented granular dendrocytes", "Origin of various skin cancers"]])
TJ163 = _tbl("Table 16.3. Five types of collagen.", ["Type", "Structure", "Distribution"], [
 ["Type I", "Hybrid of two chains<br>Low in hydroxyzine and glycosylated hydroxyzine", "Bone<br>Tendon<br>Skin<br>Dentin<br>Ligament<br>Fascia<br>Arteries<br>Uterus"],
 ["Type II", "Relatively high in hydroxyzine and glycosylated hydroxyzine", "Hyaline cartilage<br>Eye tissues"],
 ["Type III", "High in hydroxyzine<br>Contains interchain disulfide bonds", "Skin<br>Arteries<br>Uterus<br>Bowel wall"],
 ["Type IV", "High in hydroxyzine and glycosylated hydroxyzine<br>May contain large globular regions", "Basement membrane"],
 ["Type V", "Similar to type IV", "Basement membrane"]])
TJ164 = _tbl("Table 16.4. Histologic findings in aging skin.", ["Epidermis", "Dermis"], [
 ["Compact laminated stratum corneum", "Dermal atrophy"],
 ["Flattened dermal–epidermal junction", "Fibroblasts enlarge and decrease mitotic activity"],
 ["Fewer layers of keratinocytes", ""],
 ["Melanocyte density decreases", "Pacini's and Meissner's corpuscles decrease in density by a third"],
 ["Langerhans cells decrease", "Decreased elastic fibers"],
 ["", "Increased ground substance"],
 ["", "Increased type III collagen"]])
TJ165 = _tbl("Table 16.5. Histologic findings in photoaging.", ["Epidermis", "Dermis"], [
 ["Atrophic and flat", "Dermoelastosis"],
 ["Loss of vertical polarity", "<i>Grenzzone</i> is characteristic"],
 ["Thick, ragged basement membrane", "Increased ground substance"],
 ["Pigmentary mottling", "Increased elastic fibers"]])
