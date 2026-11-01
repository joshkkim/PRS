# Generated diagrams for the ch 75 figure rerun (2026-10-21). Every label is copied from the source sentence on the same card.
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import os; OUT = os.path.expanduser("~/mnt/Anki/Cards/media_updates/")
def box(ax, x, y, w, h, txt, fc, fs=11, bold=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.03", fc=fc, ec="#555555", lw=1.2))
    ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=fs, wrap=True, fontweight="bold" if bold else "normal")
def arrow(ax, x0, y0, x1, y1): ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", color="#444444", lw=1.5))

# nV6ZJwzgRg: lipoplasty mortality
fig, ax = plt.subplots(figsize=(8, 3.4), dpi=200)
rows = [("Isolated lipoplasty", 47415, "one per 47,415 (0.0021%)"),
        ("Combined with non-abdominoplasty procedures", 7314, "one per 7314"),
        ("Combined with abdominoplasty,\nwith or without other procedures", 3281, "one per 3281")]
for i, (lab, n, txt) in enumerate(rows):
    y = 2 - i; ax.barh(y, 1 / n, color=["#9ec5e8", "#f2b680", "#e07a6f"][i], height=0.6)
    ax.text(1 / n + 0.000006, y, txt, va="center", fontsize=10)
ax.set_yticks([2, 1, 0]); ax.set_yticklabels([r[0] for r in rows], fontsize=10); ax.set_xticks([])
ax.set_xlim(0, 1 / 3281 * 1.55); [ax.spines[s].set_visible(False) for s in ("top", "right", "bottom")]
ax.set_title("Mortality associated with lipoplasty", fontsize=12, fontweight="bold")
plt.tight_layout(); plt.savefig(OUT + "Gen_ch075_lipoplasty_mortality.png"); plt.close()

# kVD9i7ftjS: normothermia
fig, ax = plt.subplots(figsize=(7, 3), dpi=200); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
box(ax, 0.0, 0.36, 0.40, 0.30, "Normal body\ntemperature\nduring surgery", "#d9ead3", 11, True)
box(ax, 0.55, 0.62, 0.42, 0.26, "Reduces the likelihood of\nsurgical site infections", "#fce5cd", 11)
box(ax, 0.55, 0.12, 0.42, 0.26, "Reduces the risk\nof bleeding", "#fce5cd", 11)
arrow(ax, 0.41, 0.56, 0.54, 0.74); arrow(ax, 0.41, 0.46, 0.54, 0.25)
plt.savefig(OUT + "Gen_ch075_normothermia.png", bbox_inches="tight"); plt.close()

# 6Yn6KjfbrA: fat embolism syndrome after liposuction
fig, ax = plt.subplots(figsize=(7, 3.2), dpi=200); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
box(ax, 0.2, 0.7, 0.6, 0.22, "Fat embolism syndrome (FES):\na known risk of liposuction", "#f4cccc", 11, True)
box(ax, 0.02, 0.1, 0.45, 0.32, "Diagnosis:\nclinical examination remains\nthe gold standard", "#d9e7f5", 10.5)
box(ax, 0.53, 0.1, 0.45, 0.32, "Overall mortality after liposuction:\napproximately 10 to 15%", "#d9e7f5", 10.5)
arrow(ax, 0.42, 0.69, 0.25, 0.43); arrow(ax, 0.58, 0.69, 0.75, 0.43)
plt.savefig(OUT + "Gen_ch075_fat_embolism.png", bbox_inches="tight"); plt.close()
print("ok")
