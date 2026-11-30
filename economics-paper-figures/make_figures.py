import os, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

plt.rcParams.update({
    "font.family": "Arial", "font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
    "axes.titlesize": 11, "axes.titleweight": "bold", "figure.dpi": 150, "savefig.bbox": "tight",
    "savefig.facecolor": "white", "axes.labelsize": 10, "legend.frameon": False, "legend.fontsize": 9,
})
C1, C2, C3, GREY, RED = "#1f5f8b", "#c0692b", "#3a8a5a", "#8a8a8a", "#b03030"


def save(fig, name):
    fig.savefig(os.path.join(OUT, name))
    plt.close(fig)


# ---------------- Figure 1: specialisation threshold (Sections 5.6-5.7)
LA = np.linspace(0.5, 9.5, 200)
mplA = 11 - LA                     # MPL_A = 10 at L_A = 1, 6 at L_A = 5
mplB = 9.5 - 0.5 * (10 - LA)       # MPL_B = 5 at L_B = 9, 7 at L_B = 5
fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.3))
a.plot(LA, 1.5 * mplA, color=C1, lw=2, label=r"$P_A\,MPL_A$ with $P_A/P_B = 1.5$")
a.plot(LA, 1.0 * mplA, color=C1, lw=1.5, ls="--", label=r"$P_A\,MPL_A$ with $P_A/P_B = 1$")
a.plot(LA, mplB, color=C2, lw=2, label=r"$P_B\,MPL_B$ ($P_B = 1$)")
for x, lab, c in [(6, r"$L_A^*=6$", C1), (13 / 3, r"$L_A^*\approx4.3$", GREY)]:
    y = 9.5 - 0.5 * (10 - x)
    a.plot([x, x], [0, y], color=c, ls=":", lw=1)
    a.scatter([x], [y], color=c, zorder=5)
    a.annotate(lab, (x, 0.3), ha="center", fontsize=9, color=c)
a.set_xlim(0, 10); a.set_ylim(0, 16)
a.set_xlabel(r"Labour in A, $L_A$  (labour in B $= 10 - L_A$)")
a.set_ylabel("Value of the marginal product of an hour")
a.set_title("(a) Where the two values of marginal product meet")
a.legend(loc="upper right")

oc = mplB / mplA
b.plot(LA, oc, color=C3, lw=2, label=r"$OC_A = MPL_B / MPL_A$")
b.axhline(1.5, color=C1, lw=1.5, label=r"Price ratio $P_A/P_B = 1.5$")
b.axhline(1.0, color=GREY, lw=1.5, ls="--", label=r"Price ratio $P_A/P_B = 1$")
for x in (1, 5):
    y = (9.5 - 0.5 * (10 - x)) / (11 - x)
    b.scatter([x], [y], color=C3, zorder=5)
    b.annotate(f"$L_A={x}$: $OC_A={y:.3g}$", (x, y), xytext=(x - 2.6 if x == 5 else x + 0.3, y + 0.15 if x == 5 else y - 0.35), fontsize=9)
b.scatter([6], [1.5], color=C1, zorder=5)
b.annotate("Threshold: stop here\nif A is worth 1.5 B", (6, 1.5), xytext=(7.0, 0.45), fontsize=9,
           arrowprops=dict(arrowstyle="->", color=C1))
b.fill_between(LA, 0, 1.5, where=LA <= 6, color=C1, alpha=0.06)
b.text(2.0, 1.75, "Moving hours into A adds value\n(when A is worth 1.5 B)", fontsize=9, color=C1)
b.set_xlim(0, 10); b.set_ylim(0, 3)
b.set_xlabel(r"Labour in A, $L_A$")
b.set_ylabel(r"Units of B given up per extra unit of A")
b.set_title("(b) Rising opportunity cost meets the price ratio")
b.legend(loc="upper left")
save(fig, "fig01-specialisation-threshold.png")

# ---------------- Figure 3: kinked PPF and price band (Sections 8.4-8.5)
fig, ax = plt.subplots(figsize=(6.4, 5))
qa = np.linspace(0, 1500, 10)
ax.plot(qa, (3000 - 2 * qa) / 3, color=C2, lw=1, ls="--", label=r"Capital: $2Q_A + 3Q_B \leq 3{,}000$")
ax.plot(qa, 2000 - 2 * qa, color=C1, lw=1, ls="--", label=r"Labour: $2Q_A + Q_B \leq 2{,}000$")
ax.fill([0, 0, 750, 1000], [0, 1000, 500, 0], color=C3, alpha=0.12, label="Feasible output")
ax.plot([0, 750, 1000], [1000, 500, 0], color=C3, lw=2.5, label="PPF (kinked)")
for (x, y, t, dx, dy) in [(0, 1000, "Point 1\n(0, 1,000)", 30, 20), (750, 500, "Point 3\n(750, 500)", 30, 20),
                          (1000, 0, "Point 2\n(1,000, 0)", 20, 40)]:
    ax.scatter([x], [y], color="black", zorder=5)
    ax.annotate(t, (x, y), xytext=(x + dx, y + dy), fontsize=9)
ax.annotate(r"slope $-2/3$: capital binds, $OC_A = \frac{2}{3}B$", (380, 747), xytext=(60, 560), fontsize=9,
            arrowprops=dict(arrowstyle="->", color="black"))
ax.annotate(r"slope $-2$: labour binds, $OC_A = 2B$", (875, 250), xytext=(330, 160), fontsize=9,
            arrowprops=dict(arrowstyle="->", color="black"))
v = 750 * 1 + 500 * 1
ax.plot(qa, v - qa, color=GREY, lw=1, ls=":", label=r"Isovalue line, $P_A/P_B = 1$ (inside the band)")
ax.set_xlim(0, 1500); ax.set_ylim(0, 2100)
ax.set_xlabel(r"Output of A, $Q_A$ (cloth)"); ax.set_ylabel(r"Output of B, $Q_B$ (food)")
ax.set_title("Two constraints give a kinked frontier")
ax.legend(loc="upper right")
save(fig, "fig03-kinked-ppf.png")

# ---------------- Figure 4: bowed PPF and tangency (Section 8.6)
fig, ax = plt.subplots(figsize=(6.4, 5))
qa = np.linspace(0, 1000, 300)
qb = np.sqrt(1000 ** 2 - qa ** 2)
ax.plot(qa, qb, color=C3, lw=2.5, label="PPF with factor substitution")
ax.plot([0, 750, 1000], [1000, 500, 0], color=GREY, lw=1, ls="--", label="Fixed-recipe PPF (Figure 3) for comparison")
for pr, col in [(0.6, C2), (1.6, C1)]:
    x = 1000 * pr / np.sqrt(1 + pr ** 2); y = 1000 / np.sqrt(1 + pr ** 2)
    xs = np.linspace(x - 380, x + 380, 10)
    ax.plot(xs, y - pr * (xs - x), color=col, lw=1.2,
            label=rf"Isovalue line, $P_A/P_B = {pr}$")
    ax.scatter([x], [y], color=col, zorder=5)
    ax.annotate(rf"$MRT_{{AB}} = {pr}$", (x, y), xytext=(x + 25, y + 30), fontsize=9, color=col)
ax.annotate("", xy=(830, 520), xytext=(560, 830), arrowprops=dict(arrowstyle="->", color="black"))
ax.text(720, 720, r"$P_A/P_B\uparrow$: move along" + "\n" + r"towards A, $OC_A\uparrow$", fontsize=9)
ax.set_xlim(0, 1250); ax.set_ylim(0, 1250)
ax.set_xlabel(r"Output of A, $Q_A$"); ax.set_ylabel(r"Output of B, $Q_B$")
ax.set_title("Substitution smooths the kink; opportunity cost still rises")
ax.legend(loc="upper right", fontsize=8)
save(fig, "fig04-bowed-ppf.png")

# ---------------- Figure 5: unit isoquant and technique choice (Sections 9.1-9.2)
pts = np.array([(8, 2), (5, 4), (3, 7)], float)
# fit K = c + a / (L - b) through the three points
def brentq(f, lo, hi):
    for _ in range(200):
        mid = (lo + hi) / 2
        if np.sign(f(mid)) == np.sign(f(lo)):
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2
def resid(bb):
    a1 = (pts[0, 1] - pts[1, 1]) / (1 / (pts[0, 0] - bb) - 1 / (pts[1, 0] - bb))
    c1 = pts[0, 1] - a1 / (pts[0, 0] - bb)
    return c1 + a1 / (pts[2, 0] - bb) - pts[2, 1]
bb = brentq(resid, -20, 2.9)
aa = (pts[0, 1] - pts[1, 1]) / (1 / (pts[0, 0] - bb) - 1 / (pts[1, 0] - bb))
cc = pts[0, 1] - aa / (pts[0, 0] - bb)
L = np.linspace(2.4, 11, 300); K = cc + aa / (L - bb)
fig, ax = plt.subplots(figsize=(6.4, 5))
ax.plot(L, K, color=C3, lw=2.5, label=r"Unit isoquant, $Q_A = 1$")
for (l, k), col, lab in [((8, 2), C2, "low"), ((3, 7), C1, "high")]:
    slope = -aa / (l - bb) ** 2          # dK/dL = -(w/r)
    xs = np.linspace(0, 12, 10)
    ax.plot(xs, k + slope * (xs - l), color=col, lw=1.2,
            label=rf"Isocost line, {lab} $w/r$ $= {-slope:.2f}$")
for (l, k) in pts:
    ax.scatter([l], [k], color="black", zorder=5)
    ax.annotate(f"{l:.0f}L + {k:.0f}K", (l, k), xytext=(l + 0.25, k + 0.25), fontsize=9)
ax.set_xlim(0, 12); ax.set_ylim(0, 12)
ax.set_xlabel(r"Labour per unit of A, $a_{LA}$"); ax.set_ylabel(r"Capital per unit of A, $a_{KA}$")
ax.set_title("One output, several techniques: $w/r$ picks the technique")
ax.text(3.4, 9.2, "Expensive labour (high $w/r$)\n→ capital-heavy technique", fontsize=9, color=C1)
ax.text(8.2, 4.6, "Cheap labour (low $w/r$)\n→ labour-heavy technique", fontsize=9, color=C2)
ax.legend(loc="upper right", fontsize=8)
save(fig, "fig05-unit-isoquant.png")

# ---------------- Figure 6: factor intensity (Section 9.3)
fig, ax = plt.subplots(figsize=(6.4, 5))
wr = np.linspace(0.25, 4, 200)
ax.plot(6 / wr, wr, color=C1, lw=2.5, label="Product A (labour-intensive)")
ax.plot(1.5 / wr, wr, color=C2, lw=2.5, label="Product B (capital-intensive)")
w0 = 1.5
ax.axhline(w0, color=GREY, ls=":", lw=1)
for k, col in [(6, C1), (1.5, C2)]:
    ax.scatter([k / w0], [w0], color=col, zorder=5)
    ax.plot([k / w0, k / w0], [0, w0], color=col, ls=":", lw=1)
ax.annotate(r"$L_A/K_A$", (4, 0.08), ha="center", color=C1)
ax.annotate(r"$L_B/K_B$", (1, 0.08), ha="center", color=C2)
ax.text(6.2, w0 + 0.08, r"same $w/r$", fontsize=9, color=GREY)
ax.set_xlim(0, 10); ax.set_ylim(0, 4)
ax.set_xlabel(r"Labour–capital ratio chosen, $L/K$"); ax.set_ylabel(r"Relative factor price, $w/r$")
ax.set_title("A's curve lies to the right at every $w/r$")
ax.legend(loc="upper right")
save(fig, "fig06-factor-intensity.png")

# ---------------- Figure 9: zero-profit lines, Stolper-Samuelson (Sections 12.2, 12.8)
fig, ax = plt.subplots(figsize=(6.4, 5))
r = np.linspace(0, 60, 100)
ax.plot(r, 30 - r / 4, color=C1, lw=2, label=r"A: $4w + r = 120$")
ax.plot(r, 35 - r / 4, color=C1, lw=2, ls="--", label=r"A after $P_A$ rises: $4w + r = 140$")
ax.plot(r, 100 - 2 * r, color=C2, lw=2, label=r"B: $w + 2r = 100$")
ax.scatter([40], [20], color="black", zorder=5)
ax.annotate("Before: $w = 20$, $r = 40$", (40, 20), xytext=(42, 13), fontsize=9)
ax.scatter([260 / 7], [100 - 520 / 7], color=RED, zorder=5)
ax.annotate(r"After: $w \approx 25.71$, $r \approx 37.14$", (260 / 7, 100 - 520 / 7), xytext=(5, 34), fontsize=9,
            color=RED, arrowprops=dict(arrowstyle="->", color=RED))
ax.set_xlim(0, 60); ax.set_ylim(0, 45)
ax.set_xlabel(r"Return to capital, $r$"); ax.set_ylabel(r"Wage, $w$")
ax.set_title("Goods prices pin down factor prices")
ax.legend(loc="upper right")
save(fig, "fig09-zero-profit-lines.png")

# ---------------- Figure 10: trade vs skill-biased technical change (Section 12.4)
fig, axs = plt.subplots(1, 2, figsize=(11, 4.3), sharey=True)
w = np.linspace(0.4, 3, 200)
w0, w1 = 1.0, 1.6
for ax, shift, title in [(axs[0], 1.0, "(a) Trade-driven: curves fixed"),
                         (axs[1], 2.0, "(b) Skill-biased technical change: curves shift right")]:
    for k, col, lab in [(2.0, C1, "Skill-intensive activity"), (0.7, C2, "Less skill-intensive activity")]:
        ax.plot(k / w, w, color=col, lw=2, ls="--" if shift > 1 else "-",
                label=lab + (" (before)" if shift > 1 else ""))
        if shift > 1:
            ax.plot(k * shift / w, w, color=col, lw=2, label=lab + " (after)")
        x0, x1 = k / w0, k * shift / w1
        ax.scatter([x0], [w0], color=col, zorder=5); ax.scatter([x1], [w1], color=col, zorder=5, marker="s")
        ax.annotate("", xy=(x1, w1), xytext=(x0, w0), arrowprops=dict(arrowstyle="->", color=col))
    ax.axhline(w0, color=GREY, ls=":", lw=1); ax.axhline(w1, color=GREY, ls=":", lw=1)
    ax.set_xlim(0, 4.5); ax.set_ylim(0, 3)
    ax.set_xlabel(r"Skilled / unskilled employment, $S/U$")
    ax.set_title(title)
    ax.legend(loc="upper right", fontsize=8)
axs[0].set_ylabel(r"Relative skilled wage, $w_S/w_U$")
axs[0].text(2.3, 1.15, "$S/U$ falls in\nboth activities", fontsize=9)
axs[1].text(2.6, 0.12,"$S/U$ rises in\nboth activities", fontsize=9)
save(fig, "fig10-trade-vs-technology.png")

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "make_figures_additions.py"), encoding="utf-8").read())
print("ok", sorted(os.listdir(OUT)))
