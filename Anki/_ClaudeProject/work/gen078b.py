import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
OUT = "/Users/joshkikm/Documents/Anki/Cards/media_updates/".replace("/Users/joshkikm/Documents", __import__("os").path.expanduser("~/mnt"))
# 1. sensory tests and receptors (Neligan V6 Table 2.2 and text)
fig, ax = plt.subplots(figsize=(10, 5.6), dpi=150); ax.set_xlim(0, 100); ax.set_ylim(0, 60); ax.axis("off")
ax.text(50, 57, "Sensory tests and their main receptors", ha="center", fontsize=16, weight="bold")
def box(x, y, w, h, fc, txt, fs=11.5, bold=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4,rounding_size=1.2", fc=fc, ec="#333", lw=1.2))
    ax.text(x + w/2, y + h/2, txt, ha="center", va="center", fontsize=fs, weight="bold" if bold else "normal", wrap=True)
box(2, 44, 46, 7, "#dbe9f6", "Measures INNERVATION DENSITY", 12.5, True)
box(52, 44, 46, 7, "#fde2c8", "Measures receptor THRESHOLD", 12.5, True)
rows_l = [("Static 2PD\n(normal 6 mm)", "Merkel cell", "slowly adapting"), ("Moving 2PD\n(normal 3 mm)", "Meissner corpuscle", "quickly adapting")]
rows_r = [("Tuning fork 250 cps", "Pacinian corpuscle", "quickly adapting"), ("Tuning fork 30 cps", "Meissner corpuscle", "quickly adapting"), ("Semmes-Weinstein", "Merkel cell", "slowly adapting")]
for i, (t, r, a) in enumerate(rows_l):
    y = 33 - i * 11; box(2, y, 21, 8, "#ffffff", t, 10.5); ax.annotate("", xy=(26.5, y + 4), xytext=(23.6, y + 4), arrowprops=dict(arrowstyle="-|>", lw=1.4))
    box(27, y, 21, 8, "#dbe9f6", f"{r}\n({a})", 10.5)
for i, (t, r, a) in enumerate(rows_r):
    y = 33 - i * 11; box(52, y, 21, 8, "#ffffff", t, 10.5); ax.annotate("", xy=(76.5, y + 4), xytext=(73.6, y + 4), arrowprops=dict(arrowstyle="-|>", lw=1.4))
    box(77, y, 21, 8, "#fde2c8", f"{r}\n({a})", 10.5)
ax.text(50, 3, "Generated from Neligan V6 Table 2.2 and chapter 2 text; 2PD, two-point discrimination; cps, cycles per second", ha="center", fontsize=8.5, color="#555")
fig.savefig(OUT + "Gen_ch078_sensory_receptors.png", bbox_inches="tight", facecolor="white"); plt.close(fig)
# 2. Semmes-Weinstein scale (Neligan V6 Table 2.3)
rows = [("1.65-2.83", "0.008-0.07 g", "#3a9a3a", "Normal"), ("3.32-3.61", "0.16-0.4 g", "#2f6fd0", "Normal"),
        ("3.84-4.31", "0.6-2 g", "#8a3fb3", "Diminished light touch"), ("4.56-4.93", "4-8 g", "#d23a3a", "Diminished protective sensation"),
        ("5.07-6.45", "10-180 g", "#d23a3a", "LOSS of protective sensation"), ("6.65", "300 g", "#d23a3a", "Deep pressure sensation only")]
fig, ax = plt.subplots(figsize=(10, 5.4), dpi=150); ax.set_xlim(0, 100); ax.set_ylim(0, 64); ax.axis("off")
ax.text(50, 61, "Semmes-Weinstein monofilament scale", ha="center", fontsize=16, weight="bold")
ax.text(14, 55, "Filament size", ha="center", fontsize=11, weight="bold"); ax.text(36, 55, "Force", ha="center", fontsize=11, weight="bold"); ax.text(72, 55, "Interpretation", ha="center", fontsize=11, weight="bold")
for i, (s, f, c, t) in enumerate(rows):
    y = 46 - i * 8.2
    ax.add_patch(FancyBboxPatch((3, y), 22, 6.4, boxstyle="round,pad=0.2,rounding_size=1", fc=c, ec="#222"))
    ax.text(14, y + 3.2, s, ha="center", va="center", fontsize=12, color="white", weight="bold")
    ax.text(36, y + 3.2, f, ha="center", va="center", fontsize=11.5)
    ax.text(72, y + 3.2, t, ha="center", va="center", fontsize=12, weight="bold" if "LOSS" in t else "normal")
ax.plot([1, 99], [13.0 + 7.4, 13.0 + 7.4], ls="--", color="#d23a3a", lw=1.5)
ax.text(99, 21.2, "5.07 and above", ha="right", va="bottom", fontsize=9.5, color="#d23a3a")
ax.text(50, 0.5, "Generated from Neligan V6 Table 2.3 (after Bell-Krotoski and Tomancik); colors are the filament color codes", ha="center", fontsize=8.5, color="#555")
fig.savefig(OUT + "Gen_ch078_semmes_weinstein.png", bbox_inches="tight", facecolor="white"); plt.close(fig)
print("ok")
