"""Draws Figures 1 and 2 (matplotlib). Usage: python3 make_figures.py
Reads ../figures/figure-2-data.csv and ../references/citation-map.csv (to replace [E-xxx] labels with reference numbers).
Writes F1_final.{svg,pdf,png,tiff} and F2_final.{svg,pdf,png,tiff} to ../figures/ (17.5 cm wide, 300 dpi)."""
import csv, re, pathlib, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
here = pathlib.Path(__file__).resolve().parent
figures = here.parent / "figures"
plt.rcParams.update({"font.family": ["Arial", "Helvetica", "DejaVu Sans"], "svg.fonttype": "none", "pdf.fonttype": 42})
W = 17.5 / 2.54
num = {}
mc = here.parent / "references" / "citation-map.csv"
if mc.exists():
    num = {r["label"]: r["number"] for r in csv.DictReader(open(mc, encoding="utf-8"))}
def conv(s):
    def f(m):
        tags = [t.strip() for t in m.group(1).split(";")]
        if not all(t in num for t in tags): return m.group(0)
        ns = sorted(int(num[t]) for t in tags)
        return "[" + ", ".join(map(str, ns)) + "]"
    return re.sub(r"\[((?:E-\d+|C\d+|REV-\w+)(?:; (?:E-\d+|C\d+|REV-\w+))*)\]", f, s)
def save(fig, name):
    for ext, kw in (("svg", {}), ("pdf", {}), ("png", {"dpi": 300}), ("tiff", {"dpi": 300, "pil_kwargs": {"compression": "tiff_lzw"}})):
        fig.savefig(figures / f"{name}.{ext}", bbox_inches="tight", facecolor="white", **kw)
    plt.close(fig)

# ---------------- Figure 1 ----------------
def fig1():
    fig, ax = plt.subplots(figsize=(W, 4.4)); ax.set_xlim(0, 100); ax.set_ylim(0, 60); ax.axis("off")
    ax.text(50, 58, "Chain of inference from a regulatory mechanism to clinical use", ha="center", va="center", fontsize=9, fontweight="bold")
    bw, bh, y0 = 15.6, 14, 40
    xs = [1, 21.2, 41.4, 61.6, 81.8]
    names = ["Epigenetic or\ntranscriptional\nmark or factor", "Checkpoint gene\nexpression", "Immune\nevasion", "Response to\nblockade or\npatient outcome", "Clinical use"]
    subs = ["methylation, histone marks,\nenhancers, transcription\nfactors, non-coding RNA", "CD274, PDCD1, CTLA4,\nLAG3, TIGIT, HAVCR2,\nCD276, VSIR", "co-culture with T cells,\nmouse tumors", "retrospective cohorts\nof patients", "marker; combination\nwith blockade"]
    for x, n, s_ in zip(xs, names, subs):
        ax.add_patch(FancyBboxPatch((x, y0), bw, bh, boxstyle="round,pad=0.2,rounding_size=1.2", fc="#f2f5f9", ec="#2b5a86", lw=1.2))
        ax.text(x + bw / 2, y0 + bh - 3.6, n, ha="center", va="center", fontsize=6.2, fontweight="bold", linespacing=1.15)
        ax.text(x + bw / 2, y0 + 3.6, s_, ha="center", va="center", fontsize=4.6, color="#333", linespacing=1.2)
    styles = {"direct": dict(ls="-", lw=2.2, color="#1f4e79"), "assoc": dict(ls=(0, (2.6, 1.8)), lw=1.8, color="#2b5a86"), "hyp": dict(ls=(0, (0.9, 1.6)), lw=1.8, color="#7a2e2e")}
    links = [
        ("direct", "Direct (levels 2 and 3);\nassociation (level 1)", "[E-022; E-032; E-004; E-028]"),
        ("direct", "Direct in models;\nindirect in humans", ""),
        ("assoc", "Association only;\noptimized cutoffs,\ngroups repeated", "[E-061; E-016]"),
        ("hyp", "Hypothesis;\nno trial in the corpus", ""),
    ]
    for i, (k, head, tags) in enumerate(links):
        xa, xb = xs[i] + bw + 0.4, xs[i + 1] - 0.4
        ym = y0 + bh / 2
        ax.add_patch(FancyArrowPatch((xa, ym), (xb, ym), arrowstyle="-|>", mutation_scale=8, shrinkA=0, shrinkB=0, **styles[k]))
        xc = (xa + xb) / 2
        ax.text(xc, y0 - 2.0, head, ha="center", va="top", fontsize=4.8, fontweight="bold", color=styles[k]["color"], linespacing=1.2)
        if tags:
            ax.text(xc, y0 - 2.0 - 1.7 * (head.count("\n") + 1) - 0.6, conv(tags), ha="center", va="top", fontsize=4.4, color="#222")
    # epigenetic drug
    dx = xs[1]
    ax.add_patch(FancyBboxPatch((dx, 6), bw, 8, boxstyle="round,pad=0.2,rounding_size=1.2", fc="#fbf6ec", ec="#8a6d1f", lw=1.2))
    ax.text(dx + bw / 2, 10, "Epigenetic drug", ha="center", va="center", fontsize=6.2, fontweight="bold")
    xv = dx + bw / 2
    ax.add_patch(FancyArrowPatch((xv, 14.6), (xv, y0 - 0.6), arrowstyle="-|>", mutation_scale=8, **styles["direct"]))
    ax.text(xv + 1.2, 25, conv("Direct in models;\nsign depends on the target\n[E-011; E-021; E-054]"), ha="left", va="center", fontsize=4.6, color="#222", linespacing=1.25)
    xe = xs[4] + bw - 2.5
    ax.plot([dx + bw + 0.4, xe], [10, 10], **styles["hyp"])
    ax.add_patch(FancyArrowPatch((xe, 10), (xe, y0 - 0.6), arrowstyle="-|>", mutation_scale=8, shrinkA=0, shrinkB=0, **styles["hyp"]))
    ax.text(58, 11.6, "Combination with blockade: hypothesis", ha="center", va="bottom", fontsize=4.8, color="#7a2e2e")
    # legend
    ly = 1.6
    ax.text(1, ly + 3.0, "Support for each link", fontsize=5.6, fontweight="bold", va="center")
    for j, (k, t) in enumerate([("direct", "Direct evidence (perturbation in cells or in vivo)"), ("assoc", "Association (tissue or cohorts)"), ("hyp", "Hypothesis (not tested)")]):
        xx = 1 + j * 36
        ax.plot([xx, xx + 5], [ly, ly], **styles[k]); ax.text(xx + 6.3, ly, t, fontsize=4.9, va="center")
    save(fig, "F1_final")

# ---------------- Figure 2 ----------------
def fig2():
    rows = list(csv.DictReader(open(figures / "figure-2-data.csv", encoding="utf-8")))
    mech = ["DNA methylation", "Histone marks and chromatin remodelers", "Cis-regulatory elements", "Transcription factors and signaling", "Non-coding RNAs", "Translation"]
    genes = ["CD274", "PDCD1LG2", "PDCD1", "CTLA4", "LAG3", "TIGIT", "HAVCR2", "CD276", "VSIR"]
    cell = {}
    for r in rows:
        for g in r["gene"].split(";"):
            k = (r["mechanism"], g)
            if k in cell: raise SystemExit(f"celda duplicada {k}")
            cell[k] = (int(r["highest_level"]), r["independent_groups_our_count"])
    colors = {1: "#d6e4f0", 2: "#8fb8d9", 3: "#2b5a86", 4: "#0c2a47"}
    fig, ax = plt.subplots(figsize=(W, 3.9))
    cw, ch = 1.0, 0.8
    for i, m in enumerate(mech):
        for j, g in enumerate(genes):
            x, y = j * cw, (len(mech) - 1 - i) * ch
            if (m, g) in cell:
                lv, n = cell[(m, g)]
                ax.add_patch(Rectangle((x, y), cw - 0.04, ch - 0.04, fc=colors[lv], ec="white"))
                ax.text(x + cw / 2 - 0.02, y + ch / 2 - 0.02, f"L{lv}\n{n} g", ha="center", va="center", fontsize=6.2, color="white" if lv >= 3 else "#111", linespacing=1.15)
            else:
                ax.add_patch(Rectangle((x, y), cw - 0.04, ch - 0.04, fc="white", ec="#bbbbbb", hatch="////", lw=0.4))
    ax.set_xlim(0, len(genes) * cw); ax.set_ylim(-1.45, len(mech) * ch)
    ax.set_xticks([j * cw + cw / 2 for j in range(len(genes))]); ax.set_xticklabels(genes, fontsize=6.4, style="italic")
    ax.xaxis.tick_top()
    ax.set_yticks([(len(mech) - 1 - i) * ch + ch / 2 for i in range(len(mech))]); ax.set_yticklabels([m.replace(" and ", " and\n", 1) if len(m) > 28 else m for m in mech], fontsize=6.4)
    for s in ax.spines.values(): s.set_visible(False)
    ax.tick_params(length=0)
    lx = 0
    for lv, t in ((1, "Level 1: association"), (2, "Level 2: cell perturbation"), (3, "Level 3: in vivo")):
        ax.add_patch(Rectangle((lx, -0.85), 0.35, 0.3, fc=colors[lv], ec="#888", lw=0.4)); ax.text(lx + 0.45, -0.7, t, fontsize=5.6, va="center"); lx += 2.45
    ax.add_patch(Rectangle((lx, -0.85), 0.35, 0.3, fc="white", ec="#bbb", hatch="////", lw=0.4)); ax.text(lx + 0.45, -0.7, "No study in the corpus", fontsize=5.6, va="center")
    ax.text(0, -1.2, "L, highest level reached; g, independent groups (our count; same group, same public cohort or same cell line counted once). No cell reaches level 4\n(confirmation in an independent cohort of patients).", fontsize=5.2, va="center", color="#333")
    fig.suptitle("Highest level of evidence by mechanism and checkpoint gene", fontsize=8.5, fontweight="bold", y=0.995)
    save(fig, "F2_final")

fig1(); fig2(); print("ok", "with reference numbers" if num else "with study labels")
