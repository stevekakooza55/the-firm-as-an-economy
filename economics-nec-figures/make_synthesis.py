# The decision procedure for "Economics - NEC4 Synthesis.md". Run: python make_synthesis.py <output folder>
# One cost model for every main option, built from Parts 1 to 5. Every number in the synthesis paper is printed here.
import os, sys, math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import FancyBboxPatch, Patch

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({
    "font.family": "Arial", "font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
    "axes.titlesize": 11, "axes.titleweight": "bold", "figure.dpi": 150, "savefig.bbox": "tight",
    "savefig.facecolor": "white", "legend.frameon": False, "legend.fontsize": 9,
})
C1, C2, C3, GREY, RED = "#1f5f8b", "#c0692b", "#3a8a5a", "#8a8a8a", "#b03030"
OPT_COL = {"A": "#c0692b", "B": "#e3a66a", "C": "#1f5f8b", "D": "#6f9fc8", "E": "#b03030", "E then C": "#3a8a5a"}
ORDER = ["A", "B", "C", "D", "E", "E then C"]


def save(fig, name):
    fig.savefig(os.path.join(OUT, name)); plt.close(fig)


def say(label, value):
    print(f"  {label}: {value}")


PHI = 0.25 / 9            # value of full cost-saving effort, per £ of cost (Parts 1-5: £250k on £9m)
HOURS = {"A": 355, "B": 420, "C": 475, "D": 535, "E": 480}
LAG = {"A": 1.5, "B": 1.5, "C": 0.25, "D": 0.25, "E": 0.25}     # Option A with finance designed (Part 1 §5)
WEEKS = {"A": 8, "B": 8, "C": 6, "D": 6, "E": 1}
HOUR_COST = 55e-6         # £m per hour
SIG_FLOOR = 0.10          # uncertainty that no first stage can remove
RESIDUAL = 0.25           # share of the scope uncertainty, and of scope-driven change, left after the first stage
HOLDUP = 0.015            # premium on second-stage cost negotiated with the incumbent
PAD = 0.02                # share of cost an open book could carry that does not belong to the work (Part 3 §4)


def evaluate(p):
    V, T = p["V"], p["months"]
    C = 0.9 * V
    g = 1 / p["equity"]
    sig = p["sigma"] * C
    sq, su = math.sqrt(p["q_share"]) * sig, math.sqrt(1 - p["q_share"]) * sig
    Phi = PHI * C

    def loss(s, s_abs, phi=Phi):
        return phi * (1 - s) ** 2 + 0.5 * g * s ** 2 * s_abs ** 2

    def best(s_abs, phi=Phi):
        return 2 * phi / (2 * phi + g * s_abs ** 2)

    def finance(lag):
        return (p["i_x"] * lag + p["i_c"] * (2.25 - lag)) * C / T * (T / 12)

    def common(opt, scale=1.0):
        return dict(admin=HOURS[opt] * V * HOUR_COST, finance=finance(LAG[opt]),
                    bargain=(0 if opt == "E" else p["change"] * C * p["bargain"]), delay=WEEKS[opt] * p["delay_wk"])

    def padding(s_eff_):
        s_nom = (s_eff_ + p["fee"]) / (1 + p["fee"])
        return PAD * C * (1 - s_nom) * (1 + p["fee"]) * (1 - p["audit"])

    res, shares = {}, {}
    res["A"] = dict(incentive=loss(1, sig), padding=0.0, **common("A")); shares["A"] = 1.0
    sC = best(sig); res["C"] = dict(incentive=loss(sC, sig), padding=padding(sC), **common("C")); shares["C"] = sC
    res["E"] = dict(incentive=loss(0, sig), padding=padding(-p["fee"]), **common("E")); shares["E"] = 0.0
    if p["client_designs"] and p["measurable"]:
        res["B"] = dict(incentive=loss(1, su), padding=0.0, **common("B")); shares["B"] = 1.0
        sD = best(su); res["D"] = dict(incentive=loss(sD, su), padding=padding(sD), **common("D")); shares["D"] = sD
    # staged: Option E for the first stage, then Option C on the rest.
    # Only the scope part of the uncertainty (above an irreducible floor) is resolved by the first stage,
    # and only scope-driven change falls. The second-stage target is negotiated with the incumbent, not competed:
    # the fundamental transformation (Paper 13.9), priced as a premium on second-stage cost.
    f1 = p["stage1"]
    base = min(p["sigma"], SIG_FLOOR)
    scope2 = max(p["sigma"] ** 2 - base ** 2, 0)
    sig_after_pct = math.sqrt(base ** 2 + (RESIDUAL * math.sqrt(scope2)) ** 2)
    s_after = sig_after_pct * C * (1 - f1)
    phi2 = Phi * (1 - f1)
    s2 = best(s_after, phi2)
    change_base = min(p["change"], 1.5 * base)
    change_after = change_base + RESIDUAL * (p["change"] - change_base)
    res["E then C"] = dict(incentive=Phi * f1 + loss(s2, s_after, phi2), padding=f1 * padding(-p["fee"]) + (1 - f1) * padding(s2),
                           admin=(f1 * HOURS["E"] + (1 - f1) * HOURS["C"]) * V * HOUR_COST, finance=finance(0.25),
                           bargain=(1 - f1) * change_after * C * p["bargain"] + HOLDUP * (1 - f1) * C,
                           delay=WEEKS["E"] * p["delay_wk"])
    shares["E then C"] = s2
    return res, shares


def best_option(p):
    res, _ = evaluate(p)
    tot = {o: sum(v.values()) for o, v in res.items()}
    return min(tot, key=tot.get), tot


def recommend(p, label):
    res, shares = evaluate(p)
    tot = {o: sum(v.values()) for o, v in res.items()}
    ranked = sorted(tot, key=tot.get)
    b = ranked[0]
    f = p["fee"]
    rec = [f"main option {b}"]
    if b in ("C", "D", "E then C"):
        se = shares[b]
        nominal = (se + f) / (1 + f)
        rec.append(f"nominal share {nominal:.2f} (effective {se:.2f})")
        if p["sigma"] >= 0.15:
            rec.append("bands: reduced share above 110% of target")
    if b in ("E", "E then C") or (b in ("C", "D") and shares[b] < 0.2):
        rec.append("fixed or capped fee (Z clause)")
    if b in ("A", "B", "C", "D") and p["months"] > 18:
        rec.append("X1 indexed to the factors used")
    if b in ("A", "B") and p["i_x"] - p["i_c"] >= 0.05:
        rec.append("X14 with bond, or short activities")
    if b in ("C", "D", "E", "E then C"):
        rec.append("X20 KPIs on quality and programme")
    if b == "E then C":
        rec.append("X22 / two-stage")
    if p["delay_wk"] >= 0.02:
        rec.append("X7 delay damages and X6 bonus")
    print(f"\n{label}")
    for o in ranked:
        c = res[o]
        say(o, f"total £{tot[o] * 1000:.0f}k (incentive £{c['incentive'] * 1000:.0f}k, padding £{c['padding'] * 1000:.0f}k, admin £{c['admin'] * 1000:.0f}k, finance £{c['finance'] * 1000:.0f}k, bargaining £{c['bargain'] * 1000:.0f}k, delay £{c['delay'] * 1000:.0f}k)")
    say("recommendation", "; ".join(rec))
    return ranked, tot, rec


BASE = dict(V=10.0, months=12, sigma=0.15, q_share=0.5, equity=5.0, i_x=0.12, i_c=0.04, fee=0.10, change=0.2,
            bargain=0.015, delay_wk=0.005, client_designs=True, measurable=True, sigma_after=0.12, stage1=0.2, audit=0.8)

# ---------------- Worked examples
examples = {
    "1. Well-defined building, large contractor": dict(BASE, V=20, months=18, sigma=0.06, q_share=0.3, equity=30, change=0.08, delay_wk=0.005),
    "2. Uncertain civils, client design, medium contractor": dict(BASE, V=15, months=20, sigma=0.20, q_share=0.65, equity=4, change=0.30, delay_wk=0.01),
    "3. Emergency repair, scope unknown": dict(BASE, V=3, months=4, sigma=0.45, q_share=0.5, equity=2, change=0.7, delay_wk=0.05, measurable=False, sigma_after=0.15),
    "4. Process plant, contractor design": dict(BASE, V=40, months=24, sigma=0.15, q_share=0.4, equity=10, change=0.2, delay_wk=0.02, client_designs=False, measurable=False),
    "5. Small specialist, uncertain fit-out": dict(BASE, V=4, months=9, sigma=0.20, q_share=0.4, equity=0.8, change=0.3, delay_wk=0.004, client_designs=False, measurable=False),
}
for lab, p in examples.items():
    recommend(p, lab)

# ---------------- Decision maps
def decision_map(ax, xvals, yvals, setter, xlabel, ylabel, title, logy=False):
    grid = np.zeros((len(yvals), len(xvals)), int)
    close = np.zeros((len(yvals), len(xvals)))
    for i, yv in enumerate(yvals):
        for j, xv in enumerate(xvals):
            b, tot = best_option(setter(xv, yv))
            grid[i, j] = ORDER.index(b)
            vals = sorted(tot.values())
            close[i, j] = 1.0 if (vals[1] - vals[0]) / vals[0] < 0.03 else 0.0
    cmap = ListedColormap([OPT_COL[o] for o in ORDER])
    ax.pcolormesh(xvals, yvals, grid, cmap=cmap, vmin=-0.5, vmax=len(ORDER) - 0.5, shading="auto")
    ax.contourf(xvals, yvals, close, levels=[0.5, 1.5], colors="none", hatches=["///"])
    CLOSE_SHARE.append(close.mean())
    if logy:
        ax.set_yscale("log")
    ax.set_xlabel(xlabel); ax.set_ylabel(ylabel); ax.set_title(title, fontsize=10)
    return grid

CLOSE_SHARE = []
sig_x = np.linspace(0.02, 0.60, 59)
eq_y = np.geomspace(0.5, 30, 50)
dl_y = np.linspace(0.0, 0.08, 41)
def change_of(s):
    return min(0.8, 1.5 * s)
fig, axs = plt.subplots(2, 2, figsize=(13, 10)); axs = axs.ravel()
g1 = decision_map(axs[0], sig_x * 100, eq_y, lambda s, e: dict(BASE, sigma=s / 100, equity=e, change=change_of(s / 100)),
                  "Cost uncertainty σ (% of cost)", "Contractor's equity (£m, log scale)", "(a) Client designs, measurable design", logy=True)
g2 = decision_map(axs[1], sig_x * 100, eq_y, lambda s, e: dict(BASE, sigma=s / 100, equity=e, change=change_of(s / 100), client_designs=False, measurable=False),
                  "Cost uncertainty σ (% of cost)", "Contractor's equity (£m, log scale)", "(b) Contractor designs", logy=True)
g3 = decision_map(axs[2], sig_x * 100, eq_y, lambda s, e: dict(BASE, sigma=s / 100, equity=e, change=change_of(s / 100), audit=0.2),
                  "Cost uncertainty σ (% of cost)", "Contractor's equity (£m, log scale)", "(c) Client designs, but cannot audit an open book", logy=True)
g4 = decision_map(axs[3], sig_x * 100, dl_y * 1000, lambda s, d: dict(BASE, sigma=s / 100, delay_wk=d / 1000, change=change_of(s / 100)),
                  "Cost uncertainty σ (% of cost)", "Cost of delay before starting (£k a week)", "(d) Equity £5m, client designs")
handles = [Patch(color=OPT_COL[o], label=("Option " + o) if o != "E then C" else "Option E, then C (staged)") for o in ORDER] + [Patch(facecolor="white", edgecolor="black", hatch="///", label="Best within 3% of runner-up")]
fig.legend(handles=handles, loc="lower center", ncol=4, bbox_to_anchor=(0.5, -0.04))
fig.suptitle("Which main option costs least: decision maps from one cost model", fontweight="bold", y=0.995)
save(fig, "figS1-decision-maps.png")
for name, g in (("(a)", g1), ("(b)", g2), ("(c)", g3), ("(d)", g4)):
    counts = {o: int((g == i).sum()) for i, o in enumerate(ORDER)}
    say(f"map {name} cells won", counts)
say("share of each map where the best is within 3%", [f"{c:.0%}" for c in CLOSE_SHARE])

# ---------------- Decision procedure diagram
fig, ax = plt.subplots(figsize=(12, 8.2)); ax.axis("off"); ax.set_xlim(0, 12); ax.set_ylim(0, 8.4)
def box(x, y, w, h, text, col, fs=8.5, tc="white"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04,rounding_size=0.12", fc=col, ec="none"))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=tc, wrap=True)
def arrow(x1, y1, x2, y2, lab=None):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="->", color="#444", lw=1.2))
    if lab:
        ax.text((x1 + x2) / 2 + 0.08, (y1 + y2) / 2, lab, fontsize=7.5, color="#444")
box(4.2, 7.55, 3.6, 0.65, "1. Measure the project\nσ and its split · equity · cost of money · change · delay cost\ndesign responsibility · packages · client capability", "#333", 7.5)
arrow(6, 7.55, 6, 7.05)
box(4.2, 6.35, 3.6, 0.65, "2. Can a meaningful target be set now?", GREY)
arrow(4.2, 6.67, 2.3, 6.0, "no: scope unknown")
box(0.4, 5.3, 3.3, 0.7, "Option E for the first stage\nfixed fee · audit · KPIs · X22\nthen go to step 3 for the rest", OPT_COL["E then C"])
arrow(7.8, 6.67, 9.0, 6.0, "yes")
box(7.6, 5.3, 3.6, 0.7, "3. Does the client design,\nwith a measurable design?", GREY)
arrow(8.4, 5.3, 7.1, 4.55, "yes: B or D available")
arrow(10.4, 5.3, 10.6, 4.55, "no: A, C or E")
box(5.3, 3.85, 3.0, 0.7, "4. Is γkσ² small?\n(large contractor, low uncertainty)", GREY)
box(9.2, 3.85, 2.6, 0.7, "4. Is γkσ² small?", GREY)
arrow(5.9, 3.85, 5.1, 3.15, "yes"); arrow(7.4, 3.85, 7.5, 3.15, "no")
box(3.9, 2.45, 2.2, 0.7, "Option B, or D\nwith a share near 1", OPT_COL["B"], 8)
box(6.6, 2.45, 1.8, 0.7, "Option D\nshare from s*", OPT_COL["D"], 8)
arrow(9.8, 3.85, 9.5, 3.15, "yes"); arrow(11.2, 3.85, 11.25, 3.15, "no")
box(8.65, 2.45, 1.75, 0.7, "Option A, or C\nwith a share near 1", OPT_COL["A"], 7.5)
box(10.55, 2.45, 1.4, 0.7, "Option C\nshare from s*", OPT_COL["C"], 8)
box(0.2, 7.35, 3.2, 0.95, "Many trades, closely coupled,\nand a capable client?\n→ compare Option F (Part 5):\nclient-led buying · KPIs · form per package", "#6a4c93", 7.5)
box(2.2, 0.55, 8.4, 1.3, "5. Set the details:  nominal share s = (s* + f)/(1 + f) · bands where σ is large · fixed fee where the share is small\n"
    "X1 on long contracts · X14 where the contractor's money is dear · X20 on what payment ignores · X7/X6 where delay is costly\n"
    "6. Choose each subcontract's form by the same steps, with the subcontractor's own equity and uncertainty\n"
    "7. Check coherence: one set of prices · fixed-proportion links · the factor trade balance (Paper §13.12)", "#1d3b53", 8)
for x in (5.0, 7.5, 9.5, 11.25):
    arrow(x, 2.45, x if x < 6 else 6.4, 1.85)
arrow(4.2, 7.85, 3.45, 7.85)
ax.text(3.5, 8.05, "packaging", fontsize=7.5, color="#444")
ax.text(6.0, 0.15, "Where two branches are within a few per cent (hatched on the decision maps), choose the simpler form: "
        "A or B rather than a target with a share near 1, unless the client finances much more cheaply.", ha="center", fontsize=7.5, color="#444")
ax.set_title("The decision procedure", fontsize=12)
save(fig, "figS2-procedure.png")

# ---------------- Sensitivity: the reference contract, what moves the answer
print("\nSensitivity on the reference contract")
ref = dict(BASE)
b0, t0 = best_option(ref)
say("reference best", f"{b0}, £{t0[b0] * 1000:.0f}k")
for key, vals in [("sigma", [0.05, 0.10, 0.20, 0.30]), ("equity", [1, 2, 10, 20]), ("delay_wk", [0.0, 0.02, 0.05]),
                  ("q_share", [0.1, 0.8]), ("i_x", [0.06, 0.20])]:
    for v in vals:
        b, t = best_option(dict(ref, **{key: v}, change=change_of(v) if key == "sigma" else ref["change"]))
        say(f"{key} = {v}", f"best {b}, £{t[b] * 1000:.0f}k")

print("ok", sorted(f for f in os.listdir(OUT) if f.startswith("figS")))
