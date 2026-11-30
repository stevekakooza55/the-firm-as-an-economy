# The capital-project scenario for "Economics - NEC4 Capital Project Scenario.md". Run: python make_scenario.py <output folder>
# A principal contractor on Option C, five tier-1 contractors on A, B, C and E, nine tier-2 subcontractors on mixed forms.
# Every number in the scenario paper is printed here.
import os, sys, math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Patch

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({
    "font.family": "Arial", "font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
    "axes.titlesize": 11, "axes.titleweight": "bold", "figure.dpi": 150, "savefig.bbox": "tight",
    "savefig.facecolor": "white", "legend.frameon": False, "legend.fontsize": 9,
})
FORM_COL = {"A": "#c0692b", "B": "#e3a66a", "C": "#1f5f8b", "E": "#b03030", "Client": "#333333"}
GREY, C3 = "#8a8a8a", "#3a8a5a"


def save(fig, name):
    fig.savefig(os.path.join(OUT, name)); plt.close(fig)


def say(label, value):
    print(f"  {label}: {value}")


FEE, MONTHS, PHI, HOUR = 0.10, 30, 0.25 / 9, 55e-6
I_CLIENT = 0.04
LAG = {"A": 2.25, "B": 1.5, "C": 0.25, "E": 0.25}
HRS = {"A": dict(commercial=170, planning=110, claims=15, measurement=0, cost=0),
       "B": dict(commercial=130, planning=80, claims=20, measurement=80, cost=0),
       "C": dict(commercial=130, planning=110, claims=15, measurement=0, cost=90),
       "E": dict(commercial=80, planning=90, claims=10, measurement=0, cost=150)}
MARKUP = {"A": 0.06, "B": 0.05, "C": FEE, "E": FEE}

# id, name, parent, form with parent, value with parent (£m), sigma on own work, quantity share of variance, equity £m, cost of money, share (C), measurable
NODES = [
    ("PC", "Principal contractor", None, "C", 120.0, 0.10, 0.3, 60.0, 0.08, 0.50, True),
    ("CIV", "Civils and groundworks", "PC", "B", 28.0, 0.15, 0.65, 6.0, 0.10, None, True),
    ("STL", "Steel frame", "PC", "A", 12.0, 0.08, 0.2, 4.0, 0.10, None, False),
    ("MEP", "Mechanical and electrical", "PC", "C", 26.0, 0.18, 0.3, 5.0, 0.11, 0.60, False),
    ("FAC", "Facade", "PC", "A", 10.0, 0.10, 0.2, 2.5, 0.12, None, False),
    ("COM", "Controls and commissioning", "PC", "E", 6.0, 0.30, 0.2, 1.0, 0.14, None, False),
    ("EAR", "Earthworks", "CIV", "A", 7.0, 0.14, 0.75, 1.5, 0.15, None, True),
    ("PIL", "Piling", "CIV", "A", 5.0, 0.10, 0.5, 1.2, 0.15, None, True),
    ("DRN", "Drainage", "CIV", "B", 3.0, 0.12, 0.6, 0.5, 0.16, None, True),
    ("ERE", "Steel erection gang", "STL", "E", 2.5, 0.15, 0.2, 0.2, 0.18, None, False),
    ("ELE", "Electrical", "MEP", "A", 8.0, 0.10, 0.3, 1.5, 0.15, None, False),
    ("DUC", "Ductwork", "MEP", "B", 4.0, 0.10, 0.5, 0.6, 0.16, None, True),
    ("LAB", "Labour-only gangs", "MEP", "E", 2.0, 0.20, 0.2, 0.15, 0.18, None, False),
    ("GLZ", "Glazing", "FAC", "A", 5.0, 0.08, 0.2, 0.8, 0.15, None, False),
    ("SCF", "Access and scaffold hire", "FAC", "E", 1.0, 0.15, 0.2, 0.3, 0.16, None, False),
    ("TST", "Test agency", "COM", "A", 1.0, 0.10, 0.2, 0.25, 0.15, None, False),
]
KEYS = ["id", "name", "parent", "form", "value", "sigma", "q", "equity", "i", "s", "measurable"]


def build(nodes):
    N = {n[0]: dict(zip(KEYS, n)) for n in nodes}
    for k, n in N.items():
        n["children"] = [c for c, m in N.items() if m["parent"] == k]
        n["tier"] = 0 if n["parent"] is None else N[n["parent"]]["tier"] + 1 if n["parent"] in N and "tier" in N[n["parent"]] else None
    for _ in range(3):
        for k, n in N.items():
            n["tier"] = 0 if n["parent"] is None else N[n["parent"]]["tier"] + 1 if N[n["parent"]]["tier"] is not None else None
    for k, n in N.items():
        n["own"] = n["value"] - sum(N[c]["value"] for c in n["children"])
    return N


def s_eff(n):
    f = n["form"]
    return {"A": 1.0, "B": 1.0, "C": (n["s"] or 0.5) * (1 + FEE) - FEE, "E": -FEE}[f]


ORDER_BOTTOM_UP = None


def simulate(N, runs=200000, contagion=True, seed=11, fail_frac=0.5, repl=0.20, shock=None):
    rng = np.random.default_rng(seed)
    order = sorted(N, key=lambda k: -N[k]["tier"])
    X, P, R, fail, Q = {}, {}, {}, {}, {}
    deadweight = np.zeros(runs)
    for k in order:
        n = N[k]
        sd = n["sigma"] * n["own"]
        epsq = rng.standard_normal(runs) * sd * math.sqrt(n["q"])
        epsu = rng.standard_normal(runs) * sd * math.sqrt(1 - n["q"])
        if shock and k in shock:
            epsq = epsq + shock[k]
        Q[k] = epsq + sum(Q[c] for c in n["children"])     # physical quantity change in this firm's bill, including sublet items
        x = epsq + epsu + sum(P[c] for c in n["children"])
        if contagion:
            for c in n["children"]:
                rc = repl * N[c]["value"] * fail[c]
                x = x + rc
                deadweight += rc
        f = n["form"]
        if f == "A":
            p = np.zeros(runs)
        elif f == "B":
            p = Q[k].copy()                                # the parent remeasures every quantity in this firm's bill
        elif f == "C":
            p = (1 - (n["s"] or 0.5)) * (1 + FEE) * x
        else:
            p = (1 + FEE) * x
        X[k], P[k] = x, p
        R[k] = x - p
        fail[k] = (R[k] > fail_frac * n["equity"] + MARKUP[f] * n["value"]).astype(float)   # losses beyond margin and half of equity
    return X, P, R, fail, deadweight


def metrics(N, label, runs=200000, shock=None):
    X0, P0, R0, F0, _ = simulate(N, runs, contagion=False, shock=shock)
    X1, P1, R1, F1, dw = simulate(N, runs, contagion=True, shock=shock)
    rows = {}
    for k, n in N.items():
        g = 1 / n["equity"]
        rows[k] = dict(sd=R0[k].std(), prem=0.5 * g * R0[k].var(), pfail0=F0[k].mean(), pfail1=F1[k].mean(),
                       mean1=R1[k].mean(), ratio=R0[k].std() / n["equity"])
    client_sd = P0["PC"].std()
    client_mean_c = P1["PC"].mean()
    print(f"\n{label}")
    for k, r in rows.items():
        n = N[k]
        say(f"{k:4s} {n['form']} tier {n['tier']}", f"own £{n['own']:.1f}m, retained sd £{r['sd'] * 1000:.0f}k ({r['ratio']:.0%} of equity), premium £{r['prem'] * 1000:.0f}k, P(fail) {r['pfail0']:.2%} -> {r['pfail1']:.2%} with contagion")
    say("client: sd of cost passed to it", f"£{client_sd * 1000:.0f}k; extra mean cost from contagion £{client_mean_c * 1000:.0f}k")
    say("expected deadweight from failures (replacement)", f"£{dw.mean() * 1000:.0f}k")
    return rows, client_sd, dw.mean(), (R0, P0)


def economics(N, label):
    tot = dict(effort=0, premium=0, finance=0, admin=0)
    hours = dict(commercial=0, planning=0, claims=0, measurement=0, cost=0)
    fin_by = {}
    for k, n in N.items():
        own_cost = n["own"] * 0.92
        se = s_eff(n)
        tot["effort"] += PHI * own_cost * (1 - se) ** 2
        lag = LAG[n["form"]] + 0.5 * n["tier"]
        fin = n["i"] * own_cost / MONTHS * lag * MONTHS / 12
        fin_by[k] = fin
        tot["finance"] += fin
        for kk, h in HRS[n["form"]].items():
            hours[kk] += h * n["value"]
        tot["admin"] += sum(HRS[n["form"]].values()) * n["value"] * HOUR
    # the client pays the principal contractor as cost is incurred (Option C): it finances the rest at 4%
    client_fin = I_CLIENT * N["PC"]["value"] * 0.92 / MONTHS * (2.25 - LAG["C"]) * MONTHS / 12
    hours["client audit and PM"] = 130 * N["PC"]["value"]
    tot["admin"] += 130 * N["PC"]["value"] * HOUR
    return tot, hours, fin_by, client_fin


N0 = build(NODES)
rows0, csd0, dw0, (R0, P0) = metrics(N0, "AS DESIGNED")
tot0, hrs0, fin0, cfin0 = economics(N0, "as designed")
prem0 = sum(r["prem"] for r in rows0.values())
say("as designed: effort loss, premiums, finance (firms), client finance, admin", f"£{tot0['effort'] * 1000:.0f}k, £{prem0 * 1000:.0f}k, £{tot0['finance'] * 1000:.0f}k, £{cfin0 * 1000:.0f}k, £{tot0['admin'] * 1000:.0f}k")
say("hours by skill (as designed)", {k: f"{v:,.0f}" for k, v in hrs0.items()})

# ---------------- variance and finance by group
groups = {"Client": [], "Principal contractor": ["PC"], "Tier 1": [k for k in N0 if N0[k]["tier"] == 1], "Tier 2": [k for k in N0 if N0[k]["tier"] == 2]}
var_by = {"Client": P0["PC"].var()}
for gname in ("Principal contractor", "Tier 1", "Tier 2"):
    var_by[gname] = sum(R0[k].var() for k in groups[gname])
tv = sum(var_by.values())
eq_by = {"Client": None, "Principal contractor": 60.0, "Tier 1": sum(N0[k]["equity"] for k in groups["Tier 1"]), "Tier 2": sum(N0[k]["equity"] for k in groups["Tier 2"])}
fin_group = {"Client": cfin0, "Principal contractor": fin0["PC"], "Tier 1": sum(fin0[k] for k in groups["Tier 1"]), "Tier 2": sum(fin0[k] for k in groups["Tier 2"])}
print("\nWho bears and who finances")
for gname in var_by:
    say(gname, f"share of retained variance {var_by[gname] / tv:.0%}, equity £{eq_by[gname] if eq_by[gname] else '-'}m, finance £{fin_group[gname] * 1000:.0f}k")

# ---------------- margins stacked up the chain
def price_up(N):
    price, layers = {}, {"own cost": 0, "markup": {0: 0, 1: 0, 2: 0}}
    for k in sorted(N, key=lambda k: -N[k]["tier"]):
        n = N[k]
        base = n["own"] * 0.92 + sum(price[c] for c in n["children"])
        mk = MARKUP[n["form"]] * base
        price[k] = base + mk
        layers["own cost"] += n["own"] * 0.92
        layers["markup"][n["tier"]] += mk
    return price, layers
pr0, lay0 = price_up(N0)
print("\nMargins stacked")
say("direct cost of all work", f"£{lay0['own cost']:.1f}m")
for t_, v in lay0["markup"].items():
    say(f"markups and fees added at tier {t_}", f"£{v:.2f}m")
say("price to the client", f"£{pr0['PC']:.1f}m")
say("markup on markup: share of tier-0 fee charged on lower tiers' margins", f"£{FEE * (lay0['markup'][1] + lay0['markup'][2]):.2f}m")

# ---------------- the shock: earthworks quantities +25%
print("\nShock: earthworks quantities up 25%")
shock_val = 0.25 * N0["EAR"]["own"]
def shock_case(nodes, label):
    N = build(nodes)
    X, P, R, F, dw = simulate(N, runs=20000, contagion=True, shock={"EAR": shock_val}, seed=5)
    Xb, Pb, Rb, Fb, dwb = simulate(N, runs=20000, contagion=True, shock=None, seed=5)
    out = {k: (R[k] - Rb[k]).mean() for k in N}
    out["Client"] = (P["PC"] - Pb["PC"]).mean()
    out["deadweight"] = (dw - dwb).mean()
    out["P(EAR fails)"] = F["EAR"].mean()
    say(label, ", ".join(f"{k} £{v * 1000:.0f}k" for k, v in out.items() if k not in ("P(EAR fails)",) and abs(v) > 0.0005) + f"; P(earthworks fails) {out['P(EAR fails)']:.0%}")
    return out
sh_as = shock_case(NODES, "as designed (earthworks on Option A under a B civils contract)")
aligned = [tuple(("B" if n[0] == "EAR" else n[3]) if i == 3 else v for i, v in enumerate(n)) for n in NODES]
sh_al = shock_case(aligned, "aligned (earthworks on Option B, back-to-back)")

# ---------------- re-optimised chain: each subcontract on its best form (synthesis rule, firm by firm)
AUDIT = {0: 0.7, 1: 0.5}        # how well each parent can audit an open book: the principal contractor, and a tier-1 firm
PAD, OPEN_BOOK_FIXED = 0.02, 0.03


def node_cost(n, form, s_override=None):
    own_cost = n["own"] * 0.92
    g = 1 / n["equity"]
    sd = n["sigma"] * n["own"]
    if form == "A":
        se, var = 1.0, sd ** 2
    elif form == "B":
        se, var = 1.0, sd ** 2 * (1 - n["q"])
    elif form == "C":
        Phi = PHI * own_cost
        se = 2 * Phi / (2 * Phi + g * sd ** 2)
        var = (se * sd) ** 2
    else:
        se, var = -FEE, (FEE * sd) ** 2
    effort = PHI * own_cost * (1 - se) ** 2
    prem = 0.5 * g * var
    fin = n["i"] * own_cost / 12 * (LAG[form] + 0.5 * n["tier"])
    admin = sum(HRS[form].values()) * n["value"] * HOUR
    extra = 0.0
    if form in ("C", "E"):      # padding the parent cannot audit away, and the fixed cost of open-book systems
        s_nom = (se + FEE) / (1 + FEE)
        extra = PAD * own_cost * (1 - s_nom) * (1 + FEE) * (1 - AUDIT[n["tier"] - 1]) + OPEN_BOOK_FIXED
    return effort + prem + fin + admin + extra, se
print("\nRe-optimising each subcontract")
new_nodes = []
for n in NODES:
    d = dict(zip(KEYS, n)); d["tier"] = N0[d["id"]]["tier"]; d["own"] = N0[d["id"]]["own"]
    if d["id"] == "PC":
        new_nodes.append(n); continue
    cands = ["A", "C", "E"] + (["B"] if d["measurable"] else [])
    costs = {f: node_cost(d, f) for f in cands}
    bestf = min(costs, key=lambda f: costs[f][0])
    s_new = None
    if bestf == "C":
        se = costs["C"][1]; s_new = (se + FEE) / (1 + FEE)
    say(f"{d['id']} {d['name']}", f"{d['form']} -> {bestf}" + (f" (share {s_new:.2f})" if s_new else "") + "; " + ", ".join(f"{f} £{c[0] * 1000:.0f}k" for f, c in costs.items()))
    lst = list(n); lst[3] = bestf; lst[9] = s_new
    new_nodes.append(tuple(lst))
N1 = build(new_nodes)
rows1, csd1, dw1, (R1_, P1_) = metrics(N1, "RE-OPTIMISED")
tot1, hrs1, fin1, cfin1 = economics(N1, "re-optimised")
prem1 = sum(r["prem"] for r in rows1.values())
say("re-optimised: effort loss, premiums, finance, client finance, admin", f"£{tot1['effort'] * 1000:.0f}k, £{prem1 * 1000:.0f}k, £{tot1['finance'] * 1000:.0f}k, £{cfin1 * 1000:.0f}k, £{tot1['admin'] * 1000:.0f}k")
sum0 = tot0["effort"] + prem0 + tot0["finance"] + cfin0 + tot0["admin"] + dw0
sum1 = tot1["effort"] + prem1 + tot1["finance"] + cfin1 + tot1["admin"] + dw1
say("total economic cost of the chain: as designed, re-optimised", f"£{sum0 * 1000:.0f}k, £{sum1 * 1000:.0f}k")

# ================= FIGURES =================
POS = {"PC": (8, 6.2), "CIV": (1.6, 4.0), "STL": (4.8, 4.0), "MEP": (8.0, 4.0), "FAC": (11.2, 4.0), "COM": (14.4, 4.0),
       "EAR": (0.4, 1.6), "PIL": (1.6, 1.6), "DRN": (2.8, 1.6), "ERE": (4.8, 1.6), "ELE": (6.8, 1.6), "DUC": (8.0, 1.6),
       "LAB": (9.2, 1.6), "GLZ": (10.6, 1.6), "SCF": (11.8, 1.6), "TST": (14.4, 1.6)}


SHORT = {"PC": "Principal contractor", "CIV": "Civils", "STL": "Steel frame", "MEP": "M&E", "FAC": "Facade", "COM": "Commissioning",
         "EAR": "Earthworks", "PIL": "Piling", "DRN": "Drainage", "ERE": "Erection gang", "ELE": "Electrical", "DUC": "Ductwork",
         "LAB": "Labour gangs", "GLZ": "Glazing", "SCF": "Scaffold hire", "TST": "Test agency"}


def network(ax, N, title, show_risk=None):
    ax.axis("off"); ax.set_xlim(-0.8, 16.0); ax.set_ylim(0.4, 8.2)
    cx, cy = 8, 7.65
    ax.add_patch(FancyBboxPatch((cx - 1.0, cy - 0.3), 2.0, 0.6, boxstyle="round,pad=0.03", fc=FORM_COL["Client"], ec="none"))
    ax.text(cx, cy, "CLIENT\npublic body, money at 4%", ha="center", va="center", color="white", fontsize=7.5)
    for k, n in N.items():
        x, y = POS[k]
        px, py = (cx, cy) if n["parent"] is None else POS[n["parent"]]
        ax.annotate("", xy=(x, y + 0.42), xytext=(px, py - 0.35), arrowprops=dict(arrowstyle="-", color="#999", lw=1))
        ax.text((x + px) / 2 + 0.08, (y + py) / 2 + 0.02, n["form"] + (f" {n['s']:.2f}" if n["form"] == "C" and n["s"] else ""),
                fontsize=7, color=FORM_COL[n["form"]], fontweight="bold")
    for k, n in N.items():
        x, y = POS[k]
        w = 1.9 if n["tier"] < 2 else 1.15
        ax.add_patch(FancyBboxPatch((x - w / 2, y - 0.38), w, 0.76, boxstyle="round,pad=0.03", fc=FORM_COL[n["form"]], ec="white"))
        label = f"{SHORT[k]}\n£{n['value']:.0f}m · eq £{n['equity']:g}m"
        if show_risk is not None:
            label += f"\nP(fail) {show_risk[k]['pfail1']:.0%}" if show_risk[k]["pfail1"] >= 0.005 else ""
        ax.text(x, y, label, ha="center", va="center", color="white", fontsize=6.2 if n["tier"] == 2 else 7)
    ax.set_title(title, fontsize=11)


fig, ax = plt.subplots(figsize=(14, 6.4))
network(ax, N0, "The project as a network of firms: each line is a contract, coloured by its NEC4 option")
for a, b in [("CIV", "STL"), ("STL", "FAC"), ("STL", "MEP"), ("MEP", "FAC"), ("MEP", "COM")]:
    (x1, y1), (x2, y2) = POS[a], POS[b]
    ax.annotate("", xy=(x2 - 0.9, y2 + 0.2), xytext=(x1 + 0.9, y1 + 0.2), arrowprops=dict(arrowstyle="<->", color=C3, lw=1.2, ls="--", connectionstyle="arc3,rad=-0.25"))
ax.annotate("", xy=(4.8, 1.2), xytext=(9.2, 1.2), arrowprops=dict(arrowstyle="<->", color="#6a4c93", lw=1.2, ls=":", connectionstyle="arc3,rad=0.25"))
ax.text(7.0, 0.55, "labour-only gangs serve steel and M&E: a horizontal link across packages", fontsize=7.5, color="#6a4c93", ha="center")
ax.legend(handles=[Patch(color=FORM_COL[f], label=f"Option {f}") for f in "ABCE"] + [Patch(color=C3, label="Interfaces between packages (horizontal)")],
          loc="upper left", fontsize=8)
save(fig, "figP1-network.png")

fig, axs = plt.subplots(1, 2, figsize=(14, 4.8))
ids = list(N0.keys())
ratios = [rows0[k]["ratio"] * 100 for k in ids]
axs[0].bar(ids, ratios, color=[FORM_COL[N0[k]["form"]] for k in ids])
axs[0].axhline(25, color="#b03030", ls="--", lw=1); axs[0].text(len(ids) - 0.5, 27, "risk of a quarter of equity", ha="right", fontsize=8, color="#b03030")
axs[0].set_ylabel("Retained cost risk (1 sd) as % of equity"); axs[0].set_title("(a) Where the risk sits, against capacity to bear it")
axs[0].tick_params(axis="x", labelsize=8, rotation=60)
pf0 = [rows0[k]["pfail0"] * 100 for k in ids]; pf1 = [rows0[k]["pfail1"] * 100 for k in ids]
xx = np.arange(len(ids))
axs[1].bar(xx - 0.2, pf0, 0.4, color=GREY, label="Own losses only")
axs[1].bar(xx + 0.2, pf1, 0.4, color="#b03030", label="With failures passed up the chain")
axs[1].set_xticks(xx); axs[1].set_xticklabels(ids, rotation=60, fontsize=8)
axs[1].set_ylabel("Probability of losing half of equity (%)"); axs[1].set_title("(b) Failure, and contagion from below")
axs[1].legend(loc="upper left")
save(fig, "figP2-risk-and-failure.png")

fig, axs = plt.subplots(1, 3, figsize=(15, 4.6))
gn = list(var_by.keys()); colsg = ["#333333", "#1f5f8b", "#6f9fc8", "#c0692b"]
axs[0].bar(gn, [var_by[g] / tv * 100 for g in gn], color=colsg); axs[0].set_title("(a) Share of cost risk borne"); axs[0].set_ylabel("% of retained variance")
eqs = [0 if eq_by[g] is None else eq_by[g] for g in gn]
axs[1].bar(gn[1:], [var_by[g] ** 0.5 / eq_by[g] * 100 for g in gn[1:]], color=colsg[1:]); axs[1].set_title("(b) Risk relative to the group's equity"); axs[1].set_ylabel("Combined risk (sd) as % of equity")
axs[2].bar(gn, [fin_group[g] * 1000 for g in gn], color=colsg); axs[2].set_title("(c) Who finances the work in progress"); axs[2].set_ylabel("Finance cost over the project (£000)")
for ax in axs:
    ax.tick_params(axis="x", labelsize=8, rotation=15)
save(fig, "figP3-who-bears-who-finances.png")

fig, ax = plt.subplots(figsize=(10, 5.2))
ks = sorted(N0, key=lambda k: (N0[k]["tier"], k))
for j, k in enumerate(ks):
    n = N0[k]; lag = LAG[n["form"]] + 0.5 * n["tier"]
    ax.barh(j, lag, color=FORM_COL[n["form"]])
    ax.text(lag + 0.05, j, f"{lag:.2f} months at {n['i']:.0%}", va="center", fontsize=7.5)
ax.set_yticks(range(len(ks))); ax.set_yticklabels([f"T{N0[k]['tier']} {N0[k]['name']}" for k in ks], fontsize=8)
ax.invert_yaxis(); ax.set_xlabel("Average wait between spending and being paid (months)")
ax.set_title("The cash cascade: the longest waits fall on the firms with the dearest money")
ax.legend(handles=[Patch(color=FORM_COL[f], label=f"Option {f}") for f in "ABCE"], loc="lower right")
ax.set_xlim(0, 4.2)
save(fig, "figP4-cash-cascade.png")

fig, ax = plt.subplots(figsize=(10, 4.8))
parties = ["Client", "PC", "CIV", "EAR"]
w = 0.36; x = np.arange(len(parties) + 1)
v_as = [sh_as.get(p, 0) * 1000 for p in parties] + [sh_as["deadweight"] * 1000]
v_al = [sh_al.get(p, 0) * 1000 for p in parties] + [sh_al["deadweight"] * 1000]
ax.bar(x - w / 2, v_as, w, color="#b03030", label="As designed: earthworks on Option A under an Option B civils contract")
ax.bar(x + w / 2, v_al, w, color=C3, label="Aligned: earthworks on Option B, back-to-back")
ax.axhline(0, color="#444", lw=0.8)
ax.set_xticks(x); ax.set_xticklabels(["Client", "Principal\ncontractor", "Civils\n(tier 1)", "Earthworks\n(tier 2)", "Deadweight from\nfailure"])
ax.set_ylabel("Expected effect of the shock (£000; negative = gain)")
ax.set_title(f"A £{shock_val * 1000:.0f}k quantity shock in earthworks: who ends up paying")
ax.legend(loc="lower left", fontsize=8)
save(fig, "figP5-shock.png")

obs = ["Client", "PC", "CIV", "STL", "MEP", "FAC", "COM"]
firms = ids
vis = np.zeros((len(obs), len(firms)))
for i, o in enumerate(obs):
    for j, f in enumerate(firms):
        n = N0[f]
        if o == f:
            vis[i, j] = 2
        elif o == "Client" and f == "PC":
            vis[i, j] = 2
        elif o == "Client" and n["parent"] == "PC":
            vis[i, j] = 1
        elif n["parent"] == o:
            vis[i, j] = 2 if n["form"] in ("C", "E") else 1
fig, ax = plt.subplots(figsize=(12, 4.2))
from matplotlib.colors import ListedColormap
ax.imshow(vis, cmap=ListedColormap(["#f2f2f2", "#9fc0dd", "#1f5f8b"]), aspect="auto", vmin=0, vmax=2)
ax.set_xticks(range(len(firms))); ax.set_xticklabels(firms, fontsize=8); ax.set_yticks(range(len(obs))); ax.set_yticklabels(obs)
ax.set_xlabel("Firm whose costs are observed"); ax.set_ylabel("Observer")
ax.set_title("Who can see whose costs: open books (dark) reach only one tier down, and only through Options C and E")
ax.legend(handles=[Patch(color="#1f5f8b", label="Sees costs"), Patch(color="#9fc0dd", label="Sees prices only"), Patch(color="#f2f2f2", label="Sees nothing")],
          loc="upper center", bbox_to_anchor=(0.5, -0.18), ncol=3)
for s in ("top", "right", "left", "bottom"):
    ax.spines[s].set_visible(False)
save(fig, "figP6-information.png")

fig, ax = plt.subplots(figsize=(9, 4.6))
cats = ["commercial", "planning", "claims", "measurement", "cost", "client audit and PM"]
labs = ["Commercial and change", "Planning", "Claims and disputes", "Measurement", "Open-book cost recording", "Client audit and PM"]
cc = ["#1f5f8b", "#6f9fc8", GREY, "#e3a66a", "#3a8a5a", "#333333"]
bottom = 0
for cat, lab, c in zip(cats, labs, cc):
    ax.bar(["As designed"], [hrs0[cat] / 1000], bottom=bottom, color=c, label=lab, width=0.45); bottom += hrs0[cat] / 1000
bottom = 0
for cat, c in zip(cats, cc):
    ax.bar(["Re-optimised"], [hrs1[cat] / 1000], bottom=bottom, color=c, width=0.45); bottom += hrs1[cat] / 1000
ax.set_ylabel("Contract-management hours demanded (thousands)")
ax.set_title("The project's demand for commercial skills, by kind")
ax.legend(loc="center left", bbox_to_anchor=(1.0, 0.5), fontsize=8)
save(fig, "figP7-skills.png")

fig, ax = plt.subplots(figsize=(9, 4.6))
steps = [("Direct cost of all work", lay0["own cost"]), ("Tier 2 markups and fees", lay0["markup"][2]),
         ("Tier 1 markups and fees", lay0["markup"][1]), ("Principal contractor's fee", lay0["markup"][0])]
cum = 0
for j, (lab, v) in enumerate(steps):
    ax.bar(j, v, bottom=cum if j else 0, color=[GREY, "#c0692b", "#6f9fc8", "#1f5f8b"][j])
    ax.text(j, (cum if j else 0) + v + 0.6, f"£{v:.1f}m", ha="center", fontsize=9)
    cum = cum + v if j else v
ax.bar(len(steps), cum, color="#333333"); ax.text(len(steps), cum + 0.6, f"£{cum:.1f}m", ha="center", fontsize=9)
ax.set_xticks(range(len(steps) + 1)); ax.set_xticklabels([s[0] for s in steps] + ["Price to the client"], fontsize=8, rotation=10)
ax.set_ylabel("£m"); ax.set_ylim(0, cum * 1.12)
ax.set_title("Margins stack: every tier adds its markup on the tiers below")
save(fig, "figP8-margin-stack.png")

fig, ax0 = plt.subplots(figsize=(14, 6.4))
network(ax0, N1, "The re-optimised chain: each subcontract on its own best form (P(fail) shown where 0.5% or more)", show_risk=rows1)
ax0.legend(handles=[Patch(color=FORM_COL[f], label=f"Option {f}") for f in "ABCE"], loc="upper left", fontsize=8)
save(fig, "figP9-reoptimised-network.png")
fig, ax1 = plt.subplots(figsize=(7.5, 5))
axs = [None, ax1]
comp = ["Lost effort", "Risk premiums", "Finance (firms)", "Finance (client)", "Administration", "Failure deadweight"]
v0 = [tot0["effort"], prem0, tot0["finance"], cfin0, tot0["admin"], dw0]
v1 = [tot1["effort"], prem1, tot1["finance"], cfin1, tot1["admin"], dw1]
cc2 = ["#c0692b", "#e3a66a", "#1f5f8b", "#6f9fc8", GREY, "#b03030"]
for col, vals, lab in ((0, v0, "As designed"), (1, v1, "Re-optimised")):
    b = 0
    for c, v in zip(cc2, vals):
        axs[1].bar(col, v * 1000, bottom=b, color=c, width=0.55); b += v * 1000
    axs[1].text(col, b + 40, f"£{b:,.0f}k", ha="center", fontsize=9)
axs[1].set_xticks([0, 1]); axs[1].set_xticklabels(["As designed", "Re-optimised"])
axs[1].set_ylabel("Economic cost of the chain (£000)")
axs[1].legend(handles=[Patch(color=c, label=l) for c, l in zip(cc2, comp)], loc="center left", bbox_to_anchor=(1.0, 0.5), fontsize=8)
axs[1].set_title("The economic cost of the chain, as designed and re-optimised", fontsize=10)
axs[1].set_ylim(0, 11800)
save(fig, "figP10-chain-cost.png")

fig, ax = plt.subplots(figsize=(12, 6.4)); ax.axis("off"); ax.set_xlim(0, 12); ax.set_ylim(0, 7)
levels = [
    (6.0, "LEVEL 0  THE INDUSTRY AND THE ECONOMY", "factor markets for commercial skills, measurement, cost engineering · cost of money by firm size\nindustry structure: concentration at the top, fragmentation below · shared standards (NEC, methods of measurement)", "#333333"),
    (4.6, "LEVEL 1  THE PROJECT ECONOMY", "one client, one principal contractor, five tier-1 and nine tier-2 firms · the contracts are its price system\nrisk, cash and information flow along the contract lines; interfaces run across them", "#1f5f8b"),
    (3.2, "LEVEL 2  EACH FIRM'S ECONOMY", "its own binding resource, margin, finance and risk capacity · its vertical boundary (what it makes, what it lets)\nits horizontal boundary (which packages and customers it serves)", "#6f9fc8"),
    (1.8, "LEVEL 3  EACH FIRM'S FACTOR ECONOMIES", "labour (mobile and specific skills; who goes where) · capital (plant, systems) · money (the cost of the cash cascade)\nset by the form of each contract the firm signs, above and below it", "#c0692b"),
]
for y, head, body, col in levels:
    ax.add_patch(FancyBboxPatch((0.4, y - 0.5), 11.2, 1.05, boxstyle="round,pad=0.03", fc=col, ec="none"))
    ax.text(0.7, y + 0.28, head, color="white", fontsize=10, fontweight="bold", va="center")
    ax.text(0.7, y - 0.15, body, color="white", fontsize=8, va="center")
for y in (5.45, 4.05, 2.65):
    ax.annotate("", xy=(11.0, y - 0.25), xytext=(11.0, y + 0.1), arrowprops=dict(arrowstyle="<->", color="#444", lw=1.2))
ax.text(6, 0.7, "Each level's prices are set by the level above (contract terms) and its costs by the level below.\nCoherence needs one set of prices and checked links between levels (Paper §13.12).", ha="center", fontsize=8.5, color="#333")
ax.set_title("The economic atmosphere of a capital project: economies within economies", fontsize=12)
save(fig, "figP0-levels.png")

print("ok", sorted(f for f in os.listdir(OUT) if f.startswith("figP")))
