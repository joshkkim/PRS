# Generated diagrams for ch109 (Card Instructions section 7, tier 3). Every label is copied from a source sentence on the card.
import os, textwrap
from PIL import Image, ImageDraw, ImageFont
OUT = os.path.expanduser("~/mnt/Anki/Cards/media_updates")
F = lambda s: ImageFont.truetype("DejaVuSans.ttf", s); FB = lambda s: ImageFont.truetype("DejaVuSans-Bold.ttf", s)
def box(d, x, y, w, text, font, fill, wrap=30, pad=14):
    lines = []
    for part in text.split("\n"): lines += textwrap.wrap(part, wrap) or [""]
    lh = font.size + 6; h = len(lines) * lh + 2 * pad
    d.rounded_rectangle([x, y, x + w, y + h], 12, fill=fill, outline=(60, 60, 60), width=2)
    for i, l in enumerate(lines):
        tw = d.textlength(l, font=font); d.text((x + (w - tw) / 2, y + pad + i * lh), l, fill="black", font=font)
    return h
def diagram(name, title, groups):
    """groups: list of (heading or None, [items]) rendered as rows of boxes under the title, connected by arrows."""
    W = 1100; im = Image.new("RGB", (W, 2000), "white"); d = ImageDraw.Draw(im)
    y = 30; h = box(d, 150, y, W - 300, title, FB(30), (214, 230, 245), wrap=40); y += h
    for head, items in groups:
        d.line([(W / 2, y), (W / 2, y + 40)], fill=(60, 60, 60), width=3); d.polygon([(W/2-9, y+30), (W/2+9, y+30), (W/2, y+42)], fill=(60, 60, 60)); y += 44
        if head: h = box(d, 250, y, W - 500, head, FB(24), (235, 235, 235), wrap=44); y += h + 14
        n = len(items); cols = min(n, 3); bw = (W - 60 - (cols - 1) * 20) // cols; rowh = 0
        for k, it in enumerate(items):
            c = k % cols
            if c == 0 and k: y += rowh + 16; rowh = 0
            rowh = max(rowh, box(d, 30 + c * (bw + 20), y, bw, it, F(23), (250, 244, 225), wrap=max(14, bw // 14)))
        y += rowh
    im = im.crop((0, 0, W, y + 30)); im.save(f"{OUT}/{name}.png", optimize=True); print("saved", name, im.size)

diagram("Gen_ch109_desmoid_features", "Desmoid tumor (aggressive fibromatosis)",
        [(None, ["Benign", "Locally aggressive", "Does not metastasize"]), (None, ["Usually found in younger patients between 10 and 40 years of age"])])
diagram("Gen_ch109_desmoid_associations", "Abdominal wall desmoid tumor",
        [("Often associated with", ["Pregnancy", "Previous surgery"]), (None, ["Can frequently recur"])])
diagram("Gen_ch109_desmoid_management", "Abdominal wall desmoid tumor: management",
        [(None, ["Small or slowly changing tumors: observation", "Rapidly growing tumors: radical excision"]),
         ("Excision", ["En bloc, full-thickness, wide local excision", "Frozen section confirmation of negative margins"]),
         (None, ["No role for neoadjuvant chemotherapy or radiation therapy"])])
diagram("Gen_ch109_desmoid_genetics", "Desmoid tumor",
        [("Associated with random mutations of", ["Beta-catenin (CTNNB1)", "Adenomatous polyposis coli (APC)"]), (None, ["Does not appear to have a genetically inherited component"])])
diagram("Gen_ch109_prerenal_failure", "Prerenal failure",
        [(None, ["Urinalysis normal", "BUN to serum creatinine ratio above 20:1", "Urinary sodium less than 20 mEq/L"]),
         (None, ["Urine osmolality higher than 500 mOsmol/kg H2O", "Fractional excretion of sodium (FENa) less than 1%"])])
diagram("Gen_ch109_aki_risk", "Acute kidney injury after abdominal wall reconstruction: risk exceeds 20%",
        [("Risk factors", ["Higher baseline serum creatinine", "Diabetes mellitus", "Hypertension", "ASA score greater than 2", "Longer operative time"])])
diagram("Gen_ch109_vte", "Venous thromboembolism after abdominal wall reconstruction: estimated risk 2.3%",
        [("Risk factors", ["Immobility", "Increased intra-abdominal pressure", "Venous stasis"]),
         ("Prevention", ["Sequential compression devices", "Early ambulation (evening of operation)"])])
diagram("Gen_ch109_chronic_pain", "Chronic pain after abdominal wall reconstruction: persistent pain 1 year after surgery",
        [("Risk factors", ["Preoperative pain", "Pain at 1 month postoperatively", "Younger age", "Female sex", "Recurrent hernia repair"])])
diagram("Gen_ch109_drains", "Closed suction drain management",
        [(None, ["Empty whenever 25% full"]), (None, ["Remove when output is less than 20 mL/d for two consecutive days"])])
diagram("Gen_ch109_incisional_npwt", "High-risk patients",
        [(None, ["Incisional negative pressure wound therapy"]), (None, ["Decreased risk of seroma and other surgical site occurrences"])])
diagram("Gen_ch109_binder", "Abdominal binder after abdominal wall reconstruction",
        [(None, ["Provides comfort", "Reduces postoperative pain"]), (None, ["Not shown to lower seroma or recurrence rates"])])
diagram("Gen_ch109_laplace", "Abdomen as a pressurized cylinder (Laplace's law)",
        [(None, ["Epigastrium: larger radius", "Hypogastrium: smaller radius"]),
         (None, ["Less tension on the abdominal wall near the symphysis pubis than adjacent to the xyphoid"])])
