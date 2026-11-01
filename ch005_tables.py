# Tables for the ch 5 figure rerun (2026-10-28), typed from page images and checked against the page text (work/tblcheck.py).
TB = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
def _t(cap, head, rows, foot=""):
    h = ("<tr>" + "".join(f"<th>{c}</th>" for c in head) + "</tr>") if head else ""
    r = "".join("<tr>" + "".join(c if c.startswith("<td") else f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return f"<b>{cap}</b><br>{TB}{h}{r}</table>" + (f"<br>{foot}" if foot else "")

J8_1 = _t("Table 8.1. Commonly used sutures and needles.", ["Suture", "Needle", "Typical Vessels"], [
 ["8–0", "BV130–5", "Radial, ulnar, anterior tibial, peroneal"],
 ["9–0", "BV100–4", "Dorsalis pedis, posterior tibial"],
 ["10–0", "BV75–3", "Digital vessels"],
 ["11–0", "BV50–3", "Children"],
])

F29_2 = _t("Flaps Table 29.2. AT9 and Caprini risk stratification for VTE and recommended regimen.", ["", "Very low risk", "Low risk", "Moderate risk", "High risk"], [
 ["Caprini score", "0–2", "3–4", "5–6", "7–8"],
 ["Deep vein thrombosis", "N/A", "0.60%", "1.30%", "2.80%"],
 ["Prophylaxis regimen", "Ambulation and mechanical compression", "Mechanical compression and/or chemoprophylaxis", "Mechanical compression + chemoprophylaxis", "Mechanical compression + chemoprophylaxis"],
 ["Caprini stratification", "1 point each", "2 points each", "3 points each", "5 points each"],
 ["Risk factors",
  "Age 41–60 years<br>Minor surgery<br>History of major surgery (&lt;1 month)<br>Varicose veins<br>Inflammatory bowel disease<br>Swollen legs<br>Obesity<br>Acute MI<br>CHF exacerbation (&lt;1 month)<br>Serious lung disease (&lt;1 month)<br>Abnormal pulmonary function<br>Current bed rest<br>Oral contraceptive (women)<br>Hormone replacement (women)<br>Pregnancy/Postpartum (women)<br>History of antiphospholipid antibody syndrome (women)",
  "Age 60–74 years<br>Arthroscopic surgery<br>Malignancy (present or previous)<br>Major surgery (&gt;45 min)<br>Laparoscopic surgery (&gt;45 min)<br>Confined to bed (&gt;72 h)<br>Immobilizing plaster cast (&lt;1 month)<br>Central venous access",
  "Age over 75 years<br>History of DVT/PE<br>Family history of thrombosis<br>Factor V Leiden<br>Positive prothrombin 2021QA<br>Elevated serum homocysteine<br>Positive lupus anticoagulant<br>Elevated anticardiolipin antibodies<br>Heparin-induced thrombocytopenia<br>Acquired thrombophilia",
  "Elective major lower extremity arthroplasty<br>Hip, pelvis, or leg fracture (&lt;1 month)<br>Multiple trauma (&lt;1 month)<br>Acute spinal cord injury (paralysis) (&lt;1 month)"],
])
