# Part 8, "Economics - NEC4 Three Models.md": each NEC4 main option read through the Ricardian,
# Specific Factors and Heckscher-Ohlin models. Run: python make_three_models.py <output folder>
# Every number in Part 8, and in Economics - Paper.md Section 15.3, is printed here.
# Inputs are the series' own: fee 10%, share 50%, the £10m reference contract (Parts 1-6),
# hours by function (Part 7, make_scenario.py; Part 5 for Option F), and the Part 7 firms.
import os, sys, math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch
from matplotlib.lines import Line2D

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({
    "font.family": "Arial", "font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
    "axes.titlesize": 11, "axes.titleweight": "bold", "figure.dpi": 150, "savefig.bbox": "tight",
    "savefig.facecolor": "white", "legend.frameon": False, "legend.fontsize": 9,
})
OPT_COL = {"A": "#c0692b", "B": "#e3a66a", "C": "#1f5f8b", "D": "#6f9fc8", "E": "#b03030", "F": "#6a4c93"}
OPTS = ["A", "B", "C", "D", "E", "F"]
GREY = "#8a8a8a"


def save(fig, name):
    fig.savefig(os.path.join(OUT, name)); plt.close(fig)


def say(label, value):
    print(f"  {label}: {value}")


F_, S_ = 0.10, 0.50                 # fee and nominal share (Parts 3-5)
PHI = 0.25 / 9                      # value of full cost-saving effort per £ of cost (Parts 1-6)
WAGE = 55.0                         # £ per contract-management hour (Paper 15.14)
V, C = 10.0, 9.0                    # reference contract: £10m price, £9m cost (£m)
SIG, Q, EQUITY = 0.15, 0.5, 5.0     # cost uncertainty, quantity share of its variance, contractor's equity (£m)

# ======================================================================
# 1. The price system of each form
# eta = share of a £1 change in its own cost that the contractor keeps; 1 - eta is passed to the client.
# ======================================================================
eta_t = S_ * (1 + F_) - F_
ETA = {"A": 1.0, "B": 1.0, "C": eta_t, "D": eta_t, "E": -F_, "F": -F_}
# prices of four functions: reduce cost (own or bought), prove cost, prove quantity, recover change
PRICE = {
    "A": dict(reduce=1.0, prove_cost=0.0, prove_qty=0.0, change=1.0),
    "B": dict(reduce=1.0, prove_cost=0.0, prove_qty=1.0, change=1.0),
    "C": dict(reduce=eta_t, prove_cost=1 - eta_t, prove_qty=0.0, change=S_),
    "D": dict(reduce=eta_t, prove_cost=1 - eta_t, prove_qty=S_, change=S_),
    "E": dict(reduce=-F_, prove_cost=1 + F_, prove_qty=0.0, change=0.0),
    "F": dict(reduce=-F_, prove_cost=1 + F_, prove_qty=0.0, change=0.0),
}
# the client's complement: its price of controlling the contractor's cost, and of controlling quantities
CLIENT = {o: dict(cost=1 - ETA[o] if o not in ("A", "B") else 0.0,
                  qty=1.0 if o in ("B", "D") else (1 - ETA[o] if o in ("C", "E", "F") else 0.0)) for o in OPTS}
CLIENT["B"]["cost"] = 0.0
print("1. The price system")
for o in OPTS:
    p = PRICE[o]
    say(f"Option {o}", f"eta {ETA[o]:+.2f}; reduce {p['reduce']:+.2f}, prove cost {p['prove_cost']:.2f}, prove quantity {p['prove_qty']:.2f}, "
        f"recover change {p['change']:.2f}; eta + passed = {ETA[o] + (p['prove_cost'] if o not in ('A', 'B') else 0):.2f}; client's price of controlling cost {CLIENT[o]['cost']:.2f}")

# ======================================================================
# 2. Ricardo: what the tender tests, and what productivity earns
# ======================================================================
print("\n2. Ricardo")
H = dict(w=70.0, a=6.0); L = dict(w=50.0, a=10.0)
cH, cL = H["w"] * H["a"], L["w"] * L["a"]
say("unit cost w x a", f"H £{cH:.0f} (w £70, a 6 h), L £{cL:.0f} (w £50, a 10 h)")
MARK = {"A": 0.06, "B": 0.05}
ric = {}
for o in ("A", "B"):
    bH, bL = cH * (1 + MARK[o]), cL * (1 + MARK[o])
    ric[o] = dict(winner="H", client=bH, best=bH)
    say(f"Option {o}", f"bids £{bH:.0f} v £{bL:.0f}: H wins, client pays £{bH:.0f}")
TH, TL = cH * (1 + F_), cL * (1 + F_)
pay_shaded = S_ * TH + (1 - S_) * (1 + F_) * cL
marg_honest, marg_shaded = F_ * cL, F_ * cL + S_ * (TH - (1 + F_) * cL)
say("Option C, honest targets", f"£{TH:.0f} v £{TL:.0f}: H wins, client pays £{TH:.0f}")
say("Option C, L shades its target to £%.0f" % TH, f"client pays £{pay_shaded:.0f} (+{pay_shaded / TH - 1:.1%}); L's margin £{marg_shaded:.0f} a unit against £{marg_honest:.0f} honest")
pay_E = (1 + F_) * cL
say("Option E, tender on rates and fee", f"L's rate £50 < H's £70: L wins, client pays £{pay_E:.0f} against £{TH:.0f} (+{pay_E / TH - 1:.1%})")
ric["C"] = dict(winner="L (shaded)", client=pay_shaded, best=TH)
ric["E"] = dict(winner="L", client=pay_E, best=TH)

I_inv, SAVE_YR, RATE = 100.0, 42.0, 0.12   # Paper 15.4: £100k templates, £42k a year across the portfolio
def pv(n, x):
    return x * (1 - (1 + RATE) ** -n) / RATE
inv = {}
for o in ("A", "C", "E"):
    e = ETA[o]
    inv[o] = [pv(n, e * SAVE_YR) for n in (1, 3, 5)]
    need = None
    if e > 0 and I_inv / (e * SAVE_YR) < 1 / RATE:
        need = math.log(1 / (1 - RATE * I_inv / (e * SAVE_YR))) / math.log(1 + RATE)
    say(f"investment test, Option {o} (eta {e:+.2f})", f"PV of the supplier's share over 1/3/5 years £{inv[o][0]:.1f}k / £{inv[o][1]:.1f}k / £{inv[o][2]:.1f}k"
        + (f"; pays after {need:.1f} years" if need else "; never pays"))
INV_YEARS_C = math.log(1 / (1 - RATE * I_inv / (ETA['C'] * SAVE_YR))) / math.log(1 + RATE)

HRS = {"A": dict(commercial=170, planning=110, claims=15, measurement=0, cost=0),
       "B": dict(commercial=130, planning=80, claims=20, measurement=80, cost=0),
       "C": dict(commercial=130, planning=110, claims=15, measurement=0, cost=90),
       "D": dict(commercial=130, planning=110, claims=15, measurement=80, cost=90),
       "E": dict(commercial=80, planning=90, claims=10, measurement=0, cost=150),
       "F": dict(commercial=170, planning=100, claims=0, measurement=0, cost=150)}
CLIENT_HRS = {"A": 60, "B": 110, "C": 130, "D": 110, "E": 150, "F": 140}
OB_FIXED = {"A": 0, "B": 0, "C": 30, "D": 30, "E": 30, "F": 30}      # £k, open-book systems (Part 7)
tau = {}
for o in OPTS:
    hc = sum(HRS[o].values())
    tau[o] = (hc + CLIENT_HRS[o]) * WAGE / 1e6
    say(f"transaction mark-up tau, Option {o}", f"contractor {hc} h + client {CLIENT_HRS[o]} h per £1m = {tau[o]:.2%}")

# ======================================================================
# 3. Specific Factors: the residual claimant, magnification, and the equity each form needs
# ======================================================================
print("\n3. Specific Factors")
R = V - C
SIG_EFF = {"A": SIG, "B": SIG * math.sqrt(1 - Q), "C": SIG, "D": SIG * math.sqrt(1 - Q), "E": SIG, "F": SIG}
MARGIN = {"A": 0.06, "B": 0.05, "C": F_, "D": F_, "E": F_, "F": F_}  # Part 7 markups
sf = {}
for o in OPTS:
    e = ETA[o]
    over = 0.05
    kept = over if o not in ("B", "D") else over * (1 - Q)            # B, D: half of a mixed overrun is quantity, remeasured
    dR = -e * kept * C / R
    sd = abs(e) * SIG_EFF[o] * C
    prem = 0.5 * (1 / EQUITY) * sd ** 2
    eq_req = max(0.0, 2 * (2 * sd - MARGIN[o] * V)) / V * 1000          # £k of equity per £1m for a 2.3% chance of failure
    sf[o] = dict(dR=dR, sd=sd, prem=prem, eq=eq_req)
    say(f"Option {o}", f"5% overrun moves the margin by {dR:+.0%}; retained sd £{sd * 1000:.0f}k; premium £{prem * 1000:.0f}k; equity needed £{eq_req:.0f}k per £1m")
say("magnification factor C/R", f"{C / R:.0f}")
# reallocating a fixed team: firm X, four staff, 560 hours a month, £2m a month of work organised for Option A
TURN = 2.0
need = {o: {k: v * TURN for k, v in HRS[o].items()} for o in OPTS}
TEAM = sum(need["A"].values())          # the team is exactly the size its Option A work needs
say("team organised for A (hours a month)", {k: round(v) for k, v in need["A"].items()})
realloc = {}
for o in OPTS:
    tot = sum(need[o].values())
    cap = TEAM / sum(HRS[o].values())
    lam = 0.08 * 1e6 / sum(HRS[o].values()) if tot > TEAM else 0
    moves = {k: need[o][k] - need["A"][k] for k in need[o]}
    realloc[o] = dict(tot=tot, cap=cap, moves=moves, lam=lam)
    say(f"same team, all work on {o}", f"needs {tot:.0f} h a month; can carry £{cap:.2f}m a month; moves {', '.join(f'{k} {v:+.0f}' for k, v in moves.items() if v)}"
        + (f"; shadow value of an hour £{lam:.0f}" if lam else ""))

# ======================================================================
# 4. Heckscher-Ohlin: factor intensity, endowments, Rybczynski, Stolper-Samuelson
# ======================================================================
print("\n4. Heckscher-Ohlin")
LAG = {"A": 2.25, "B": 1.5, "C": 0.25, "D": 0.25, "E": 0.25, "F": 0.25}   # months of cost the contractor finances (Part 7)
COST_PER_M = 0.92
INT = {}
for o in OPTS:
    INT[o] = dict(equity=sf[o]["eq"], wc=LAG[o] / 12 * COST_PER_M * 1000, hours=sum(HRS[o].values()))
    say(f"Option {o} per £1m of a year's work", f"equity £{INT[o]['equity']:.0f}k, working capital £{INT[o]['wc']:.0f}k, contract-management hours {INT[o]['hours']}, equity per 1,000 hours £{INT[o]['equity'] / INT[o]['hours'] * 1000:.0f}k")

# the firm-level cost of each form: Part 7's node_cost, written per firm
AUDIT_T = {1: 0.7, 2: 0.5}
PAD = 0.02


def form_cost(own, sigma, q, equity, i, form, tier=1, measurable=True, value=None):
    """£m economic cost of delivering 'own' £m of work on 'form' (Part 7, node_cost)."""
    if form in ("B",) and not measurable:
        return math.inf, None
    oc = own * 0.92
    g = 1 / equity
    sd = sigma * own
    if form == "A":
        se, var = 1.0, sd ** 2
    elif form == "B":
        se, var = 1.0, sd ** 2 * (1 - q)
    elif form == "C":
        Phi = PHI * oc
        se = 2 * Phi / (2 * Phi + g * sd ** 2)
        var = (se * sd) ** 2
    else:
        se, var = -F_, (F_ * sd) ** 2
    effort = PHI * oc * (1 - se) ** 2
    prem = 0.5 * g * var
    lagm = {"A": 2.25, "B": 1.5, "C": 0.25, "E": 0.25}[form]
    fin = i * oc / 12 * (lagm + 0.5 * tier)
    admin = sum(HRS[form].values()) * (value or own) * WAGE / 1e6
    extra = 0.0
    if form in ("C", "E"):
        s_nom = (se + F_) / (1 + F_)
        extra = PAD * oc * (1 - s_nom) * (1 + F_) * (1 - AUDIT_T[tier]) + OB_FIXED[form] / 1000
    return effort + prem + fin + admin + extra, se


def best_form(own, sigma, q, equity, i, tier=1, measurable=True, value=None):
    costs = {f: form_cost(own, sigma, q, equity, i, f, tier, measurable, value)[0] for f in ("A", "B", "C", "E")}
    return min(costs, key=costs.get), costs


FIRMS = [("CIV", "Civils", "B", 28 - 15, 0.15, 0.65, 6.0, 0.10, 1, True),
         ("STL", "Steel frame", "A", 12 - 2.5, 0.08, 0.2, 4.0, 0.10, 1, False),
         ("MEP", "M&E", "C", 26 - 14, 0.18, 0.3, 5.0, 0.11, 1, False),
         ("FAC", "Facade", "A", 10 - 6, 0.10, 0.2, 2.5, 0.12, 1, False),
         ("COM", "Commissioning", "E", 6 - 1, 0.30, 0.2, 1.0, 0.14, 1, False),
         ("EAR", "Earthworks", "A", 7, 0.14, 0.75, 1.5, 0.15, 2, True),
         ("PIL", "Piling", "A", 5, 0.10, 0.5, 1.2, 0.15, 2, True),
         ("DRN", "Drainage", "B", 3, 0.12, 0.6, 0.5, 0.16, 2, True),
         ("ERE", "Erection gang", "E", 2.5, 0.15, 0.2, 0.2, 0.18, 2, False),
         ("ELE", "Electrical", "A", 8, 0.10, 0.3, 1.5, 0.15, 2, False),
         ("DUC", "Ductwork", "B", 4, 0.10, 0.5, 0.6, 0.16, 2, True),
         ("LAB", "Labour-only", "E", 2, 0.20, 0.2, 0.15, 0.18, 2, False),
         ("GLZ", "Glazing", "A", 5, 0.08, 0.2, 0.8, 0.15, 2, False),
         ("SCF", "Scaffold", "E", 1, 0.15, 0.2, 0.3, 0.16, 2, False),
         ("TST", "Test agency", "A", 1, 0.10, 0.2, 0.25, 0.15, 2, False)]
VALUE = {"CIV": 28, "STL": 12, "MEP": 26, "FAC": 10, "COM": 6}
VALUE = {f[0]: VALUE.get(f[0], f[3]) for f in FIRMS}
# endowment coordinate: risk-bearing capacity z = equity / (sigma^2 x own work), the only way equity and
# uncertainty enter the cost per £ of work; and the cost of money i.
print("  Part 7 firms: endowment and comparative advantage")
fit = 0
firm_pts = []
for (k, nm, form, own, sg, q, eq, i, tier, meas) in FIRMS:
    b, costs = best_form(own, sg, q, eq, i, tier, meas, VALUE[k])
    z = eq / (sg ** 2 * own)
    firm_pts.append((k, nm, form, b, z, i, meas))
    fit += (b == form)
    say(f"{k:4s} {nm:14s}", f"z {z:6.1f}, i {i:.0%}, as designed {form}, comparative advantage {b}"
        + (f"  ({(costs[form] - costs[b]) / own:.2%} of its work lost)" if b != form else ""))
say("firms already on their comparative-advantage form", f"{fit} of {len(FIRMS)}")

# map: cost per £ of work over (z, i) for a representative £3m package at tier 2
MAP_OWN, MAP_SIG = 3.0, 0.12
zs = np.geomspace(1, 1000, 80)
iis = np.linspace(0.06, 0.20, 57)
FORM_ORDER = ["A", "B", "C", "E"]


def map_grid(q, meas):
    g = np.zeros((len(iis), len(zs)), int)
    for a_, i_ in enumerate(iis):
        for b_, z_ in enumerate(zs):
            eq = z_ * MAP_SIG ** 2 * MAP_OWN
            bf, _ = best_form(MAP_OWN, MAP_SIG, q, eq, i_, 2, meas)
            g[a_, b_] = FORM_ORDER.index(bf)
    return g
grid_n = map_grid(0.2, False)
MAP_OWN_SAVE = MAP_OWN
MAP_OWN = 1.0
grid_n_small = map_grid(0.2, False)      # the same map for a £1m package: scale is an endowment too
MAP_OWN = MAP_OWN_SAVE
say("not-measurable map, £1m package, cells won by A", int((grid_n_small == 0).sum()))
for i_ in (0.06, 0.08):
    for z_ in zs:
        eq = z_ * MAP_SIG ** 2 * MAP_OWN
        if best_form(MAP_OWN, MAP_SIG, 0.2, eq, i_, 2, False)[0] == "A":
            say(f"A becomes cheapest (£3m, not measurable, i {i_:.0%})", f"z = {z_:.0f}, equity {eq / MAP_OWN:.0%} of its work")
            break
for nm, g in (("not measurable", grid_n),):
    say(f"map ({nm}) cells won", {f: int((g == j).sum()) for j, f in enumerate(FORM_ORDER)})
# where A takes over from C on the not-measurable map at i = 10% and 15%
for i_ in (0.10, 0.15):
    for z_ in zs:
        eq = z_ * MAP_SIG ** 2 * MAP_OWN
        if best_form(MAP_OWN, MAP_SIG, 0.2, eq, i_, 2, False)[0] == "A":
            say(f"A becomes cheapest (not measurable, i {i_:.0%})", f"z = {z_:.0f}, equity £{eq:.2f}m on £{MAP_OWN:.0f}m of work ({eq / MAP_OWN:.0%})")
            break
    else:
        say(f"A never cheapest (not measurable, i {i_:.0%})", "within z <= 1000")

# Rybczynski inside a firm: two factors, equity and contract-management hours; two forms, A and C
aK = {o: INT[o]["equity"] / 1000 for o in ("A", "C")}     # £m equity per £1m of work
aL = {o: INT[o]["hours"] for o in ("A", "C")}              # hours per £1m


def ryb(E, Hh):
    M = np.array([[aK["A"], aK["C"]], [aL["A"], aL["C"]]])
    return np.linalg.solve(M, np.array([E, Hh]))
E0, H0 = 2.0, 12000.0
vA0, vC0 = ryb(E0, H0)
vA1, vC1 = ryb(E0 * 1.25, H0)
vA2, vC2 = ryb(E0, H0 * 1.25)
say("Rybczynski: firm with £2m equity and 12,000 hours a year", f"A £{vA0:.2f}m, C £{vC0:.1f}m a year")
say("  +25% equity", f"A £{vA1:.2f}m ({vA1 / vA0 - 1:+.0%}), C £{vC1:.1f}m ({vC1 / vC0 - 1:+.0%})")
say("  +25% commercial hours", f"A £{vA2:.2f}m ({vA2 / vA0 - 1:+.0%}), C £{vC2:.1f}m ({vC2 / vC0 - 1:+.0%})")
say("  factor intensity (equity per 1,000 hours)", f"A £{aK['A'] / aL['A'] * 1000 * 1000:.0f}k, C £{aK['C'] / aL['C'] * 1000 * 1000:.0f}k, ratio {(aK['A'] / aL['A']) / (aK['C'] / aL['C']):.1f}")
say("tau rises from A to C by", f"{(tau['C'] - tau['A']) * 100:.2f} points")

# Stolper-Samuelson across the industry: contract services priced at factor cost
R_EQ = 0.12      # annual return required on equity at risk (reference contractor's cost of money)
costA_L = aL["A"] * WAGE / 1e6; costA_K = (aK["A"] + INT["A"]["wc"] / 1000) * R_EQ
costC_L = aL["C"] * WAGE / 1e6; costC_K = (aK["C"] + INT["C"]["wc"] / 1000) * R_EQ
thLA = costA_L / (costA_L + costA_K); thLC = costC_L / (costC_L + costC_K)
say("cost shares of contract-management labour", f"A {thLA:.0%}, C {thLC:.0%}")
pC = 0.10
det = thLC * (1 - thLA) - thLA * (1 - thLC)
w_hat = (pC * (1 - thLA)) / det
r_hat = (-thLA * pC) / det
say("C work's price +10%, A's unchanged", f"return to contract-management labour {w_hat:+.0%}, return to risk capital {r_hat:+.0%}")

# ======================================================================
# 5. Through a network: the incentive to control a cost is the product of the pass-throughs above it
# ======================================================================
print("\n5. Network")
def keep_up(form):
    return 1 - ETA[form]          # share of a pound passed to the firm above (A, B on unit cost: 0)
pairs = [("C", "A"), ("C", "C"), ("C", "E"), ("A", "E"), ("A", "C"), ("E", "E"), ("B", "A")]
net = {}
for up, down in pairs:
    pass_down = keep_up(down) if down not in ("A", "B") else 0.0
    mid_keep = pass_down * ETA[up] if up not in ("A", "B") else pass_down * 1.0
    client = pass_down * (keep_up(up) if up not in ("A", "B") else 0.0)
    net[(up, down)] = (mid_keep, client)
    say(f"{up} above, {down} below", f"mid-tier firm's price of controlling its subcontractor's cost {mid_keep:+.2f}; client's {client:+.2f}")

# ======================================================================
# FIGURES
# ======================================================================
# M1: the price system
fig, ax = plt.subplots(figsize=(10.5, 4.2))
cols = ["Reduce cost\n(own or bought)", "Prove cost\n(Defined Cost)", "Prove quantity\n(remeasurement)", "Recover change\n(compensation events)", "Client: control\nthe cost"]
mat = np.array([[PRICE[o]["reduce"], PRICE[o]["prove_cost"], PRICE[o]["prove_qty"], PRICE[o]["change"], CLIENT[o]["cost"]] for o in OPTS])
im = ax.imshow(mat, cmap="RdBu", vmin=-1.2, vmax=1.2, aspect="auto")
for i in range(len(OPTS)):
    for j in range(mat.shape[1]):
        v = mat[i, j]
        ax.text(j, i, f"{v:+.2f}" if v < 0 else f"{v:.2f}", ha="center", va="center", fontsize=10,
                color="white" if abs(v) > 0.75 else "#222")
ax.set_xticks(range(len(cols))); ax.set_xticklabels(cols, fontsize=9)
ax.set_yticks(range(len(OPTS))); ax.set_yticklabels([f"Option {o}" for o in OPTS])
ax.axvline(3.5, color="white", lw=4)
ax.spines[:].set_visible(False); ax.tick_params(length=0)
ax.set_title("The price system each form sets: what £1 of each activity earns the contractor (and the client)", fontsize=10.5)
save(fig, "figM1-price-system.png")

# M2: Ricardo
fig, axs = plt.subplots(1, 2, figsize=(12, 4.4))
ax = axs[0]
labels = ["A", "B", "C\n(L shades\nits target)", "E\n(tender on\nrates and fee)"]
vals = [ric["A"]["client"], ric["B"]["client"], ric["C"]["client"], ric["E"]["client"]]
best = [ric["A"]["best"], ric["B"]["best"], ric["C"]["best"], ric["E"]["best"]]
cl = [OPT_COL["A"], OPT_COL["B"], OPT_COL["C"], OPT_COL["E"]]
x = np.arange(4)
ax.bar(x, vals, color=cl, width=0.6)
for xi, v, b in zip(x, vals, best):
    ax.text(xi, v + 6, f"£{v:.0f}", ha="center", fontsize=9)
    if v > b + 1:
        ax.plot([xi - 0.3, xi + 0.3], [b, b], color="#222", lw=1.5, ls="--")
        ax.text(xi + 0.33, b, f"£{b:.0f} if H\nhad won", fontsize=7.5, va="center")
ax.set_xticks(x); ax.set_xticklabels(labels)
ax.set_ylim(0, 620); ax.set_ylabel("Client's cost per unit (£)")
ax.set_title("(a) Which firm the tender selects\nH: £70 × 6 h = £420   L: £50 × 10 h = £500", fontsize=10)
ax = axs[1]
yrs = np.arange(0, 11)
for o, lab in (("A", "Option A (η = 1)"), ("C", f"Option C (η = {ETA['C']:.2f})"), ("E", "Option E (η = −0.10)")):
    ax.plot(yrs, [pv(n, ETA[o] * SAVE_YR) for n in yrs], color=OPT_COL[o], lw=2, label=lab)
ax.axhline(I_inv, color="#222", lw=1, ls="--"); ax.text(0.2, I_inv + 4, "£100k investment (Paper §15.4)", fontsize=8)
ax.axhline(0, color=GREY, lw=0.8)
ax.set_xlabel("Term (years)"); ax.set_ylabel("Present value of the supplier's share of the saving (£k)")
ax.set_title("(b) What productivity earns: the investment test", fontsize=10)
ax.legend(loc="upper left")
save(fig, "figM2-ricardo.png")

# M3: Specific Factors
fig, axs = plt.subplots(1, 2, figsize=(12.5, 4.6))
ax = axs[0]
ov = np.linspace(-0.10, 0.10, 41)
for o in OPTS:
    if o == "F":
        continue
    frac = (1 - Q) if o in ("B", "D") else 1.0
    ax.plot(ov * 100, (R - ETA[o] * frac * ov * C) / R * 100, color=OPT_COL[o], lw=2,
            label=f"Option {o}" + (" (half the overrun is quantity)" if o in ("B", "D") else "") + (" and Option F" if o == "E" else ""))
ax.axhline(0, color=GREY, lw=0.8); ax.axvline(0, color=GREY, lw=0.8)
ax.set_xlabel("Cost overrun (% of cost)"); ax.set_ylabel("Contractor's margin (% of planned)")
ax.set_title("(a) The residual claimant: the margin magnifies cost by up to 9×", fontsize=10)
ax.legend(fontsize=8, loc="lower left")
ax = axs[1]
funcs = ["commercial", "planning", "claims", "measurement", "cost"]
fl = {"commercial": "Commercial and change", "planning": "Planning", "claims": "Claims", "measurement": "Measurement", "cost": "Open-book cost records"}
fc = {"commercial": "#1f5f8b", "planning": "#8fb3d1", "claims": "#b03030", "measurement": "#e3a66a", "cost": "#3a8a5a"}
bottom = np.zeros(len(OPTS))
for k in funcs:
    vv = np.array([HRS[o][k] for o in OPTS])
    ax.bar(OPTS, vv, bottom=bottom, color=fc[k], label=fl[k], width=0.62, edgecolor="white", lw=1)
    bottom += vv
cl_h = np.array([CLIENT_HRS[o] for o in OPTS])
ax.bar(OPTS, cl_h, bottom=bottom, color="white", edgecolor="#555", hatch="///", width=0.62, label="Client's own hours")
for i, o in enumerate(OPTS):
    ax.text(i, bottom[i] + cl_h[i] + 8, f"{int(bottom[i])}+{cl_h[i]}", ha="center", fontsize=8)
ax.set_ylabel("Contract-management hours per £1m of work")
ax.set_xticks(range(len(OPTS))); ax.set_xticklabels([f"Option {o}" for o in OPTS])
ax.set_title("(b) The organisation each form demands, by function", fontsize=10)
ax.legend(fontsize=7.5, loc="upper left", ncol=2)
ax.set_ylim(0, 720)
save(fig, "figM3-specific-factors.png")

# M4: H-O factor intensity
fig, axs = plt.subplots(1, 3, figsize=(12.5, 3.8))
for ax, key, lab in zip(axs, ("equity", "wc", "hours"),
                        ("Equity at risk (£k per £1m)\nfor a 2.3% chance of failure", "Working capital (£k per £1m)\nfrom the payment lag", "Contract-management hours\nper £1m (contractor)")):
    vv = [INT[o][key] for o in OPTS]
    ax.bar(OPTS, vv, color=[OPT_COL[o] for o in OPTS], width=0.62)
    for i, v in enumerate(vv):
        ax.text(i, v + max(vv) * 0.02, f"{v:.0f}", ha="center", fontsize=8.5)
    ax.set_title(lab, fontsize=9.5)
fig.suptitle("Factor intensity of each form: what it uses per £1m of work (reference contract, σ = 15%)", fontweight="bold", y=1.04)
save(fig, "figM4-factor-intensity.png")

# M5: comparative-advantage map with the Part 7 firms
# (a) measurable work: the B/C choice turns on the quantity share q and on z; drawn at i = 15%, £4m package
qs = np.linspace(0.3, 0.9, 61)
zq = np.geomspace(2, 300, 70)
MQ_OWN, MQ_I = 4.0, 0.15
TIE = 0.0025      # near-tie: the two cheapest forms within 0.25% of the work
grid_q = np.zeros((len(zq), len(qs)), int)
close_q = np.zeros((len(zq), len(qs)))
for a_, z_ in enumerate(zq):
    for b_, q_ in enumerate(qs):
        eq = z_ * MAP_SIG ** 2 * MQ_OWN
        bf_, cs_ = best_form(MQ_OWN, MAP_SIG, q_, eq, MQ_I, 2, True)
        grid_q[a_, b_] = FORM_ORDER.index(bf_)
        vv_ = sorted(cs_.values()); close_q[a_, b_] = 1.0 if (vv_[1] - vv_[0]) / MQ_OWN < TIE else 0.0
close_n = np.zeros((len(iis), len(zs)))
for a_, i_ in enumerate(iis):
    for b_, z_ in enumerate(zs):
        vv_ = sorted(best_form(MAP_OWN, MAP_SIG, 0.2, z_ * MAP_SIG ** 2 * MAP_OWN, i_, 2, False)[1].values())
        close_n[a_, b_] = 1.0 if (vv_[1] - vv_[0]) / MAP_OWN < TIE else 0.0
say("measurable map (q, z) cells won", {f: int((grid_q == j).sum()) for j, f in enumerate(FORM_ORDER)})


def region(grid, xs, ys, x, y):
    return FORM_ORDER[grid[np.abs(ys - y).argmin(), np.abs(xs - x).argmin()]]
QOF = {f[0]: f[5] for f in FIRMS}
SIZE = {f[0]: f[3] for f in FIRMS}
agree = 0
for (k, nm, form, bf, z, i, m) in firm_pts:
    if m:
        reg = region(grid_q, qs, zq, QOF[k], z)
    else:
        reg = region(grid_n_small if SIZE[k] <= 1.5 else grid_n, zs, iis, z, i)
    cs_ = sorted(best_form(SIZE[k], [f for f in FIRMS if f[0] == k][0][4], QOF[k], [f for f in FIRMS if f[0] == k][0][6], i, [f for f in FIRMS if f[0] == k][0][8], m, VALUE[k])[1].values())
    gap = (cs_[1] - cs_[0]) / SIZE[k]
    agree += (reg == bf)
    if reg != bf:
        say("firm off its map region", f"{nm}: region {reg}, cheapest {bf}, gap to the runner-up {gap:.2%} of its work" + (" (near-tie)" if gap < TIE else ""))
say("firms whose map region is their cheapest form", f"{agree} of {len(firm_pts)}")

fig, axs = plt.subplots(1, 2, figsize=(13.5, 5.6))
cmap = ListedColormap([OPT_COL[f] for f in FORM_ORDER])
OFFS = {"CIV": (8, 4), "EAR": (8, 4), "PIL": (8, 4), "DRN": (-60, 3), "DUC": (10, -4),
        "STL": (8, 4), "FAC": (8, 4), "MEP": (8, -12), "COM": (8, 4), "ERE": (8, 4), "LAB": (-20, -16),
        "ELE": (-70, 8), "GLZ": (8, 6), "SCF": (8, 4), "TST": (8, -13)}
ax = axs[0]
ax.pcolormesh(qs, zq, grid_q, cmap=cmap, vmin=-0.5, vmax=3.5, shading="auto", alpha=0.55)
ax.contourf(qs, zq, close_q, levels=[0.5, 1.5], colors="none", hatches=["///"])
ax.set_yscale("log")
for (k, nm, form, bf, z, i, m) in firm_pts:
    if not m:
        continue
    ax.scatter(QOF[k], z, s=140, color=OPT_COL[form], edgecolor="#111", lw=1.2, zorder=3)
    ax.annotate(nm + ("" if bf == form else f" → {bf}"), (QOF[k], z), xytext=OFFS[k], textcoords="offset points", fontsize=8,
                fontweight="bold" if bf != form else "normal")
ax.set_xlabel("Share of the cost uncertainty that is quantity, q")
ax.set_ylabel("Risk-bearing capacity z = equity / (σ² × own work), log scale")
ax.set_title(f"(a) Measurable work (B available): cost of money {MQ_I:.0%}, £{MQ_OWN:.0f}m package", fontsize=10)
ax = axs[1]
ax.pcolormesh(zs, iis * 100, grid_n, cmap=cmap, vmin=-0.5, vmax=3.5, shading="auto", alpha=0.55)
ax.contourf(zs, iis * 100, close_n, levels=[0.5, 1.5], colors="none", hatches=["///"])
ax.set_xscale("log")
ax.contour(zs, iis * 100, (grid_n_small == 0).astype(float), levels=[0.5], colors="#111", linestyles="--", linewidths=1.3)
ax.text(1.15, 6.4, "dashed line: for a £1m package,\nA is cheapest to its right", fontsize=7.5)
for (k, nm, form, bf, z, i, m) in firm_pts:
    if m:
        continue
    ax.scatter(z, i * 100, s=140, color=OPT_COL[form], edgecolor="#111", lw=1.2, zorder=3)
    ax.annotate(nm + (" (£1m)" if SIZE[k] <= 1.5 else "") + ("" if bf == form else f" → {bf}"), (z, i * 100), xytext=OFFS[k],
                textcoords="offset points", fontsize=8, fontweight="bold" if bf != form else "normal")
ax.set_xlabel("Risk-bearing capacity z = equity / (σ² × own work), log scale")
ax.set_ylabel("Firm's cost of money (%)")
ax.set_title(f"(b) Work that cannot be measured: £{MAP_OWN:.0f}m package", fontsize=10)
handles = [Patch(color=OPT_COL[f], alpha=0.55, label=f"Cheapest form: {f}") for f in FORM_ORDER] + \
          [Line2D([], [], marker="o", ls="", markerfacecolor="white", markeredgecolor="#111", markersize=9, label="Part 7 firm, coloured by its form as designed (→ its cheapest form)"),
           Patch(facecolor="white", edgecolor="black", hatch="///", label="Two cheapest within 0.25% of the work")]
fig.legend(handles=handles, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.1), fontsize=8.5)
fig.suptitle(f"Heckscher-Ohlin: each firm's comparative advantage in forms, set by its endowment (σ = {MAP_SIG:.0%})", fontweight="bold", y=1.0)
save(fig, "figM5-comparative-advantage-map.png")

# M6: Rybczynski and Stolper-Samuelson
fig, axs = plt.subplots(1, 2, figsize=(12, 4.6))
ax = axs[0]
xa = np.linspace(0, 7, 100)
for E_, H_, ls, lab in ((E0, H0, "-", "before"), (E0 * 1.25, H0, "--", "+25% equity")):
    ax.plot(xa, (E_ - aK["A"] * xa) / aK["C"], color="#c0692b", ls=ls, lw=1.8, label=f"Equity constraint ({lab})")
ax.plot(xa, (H0 - aL["A"] * xa) / aL["C"], color="#1f5f8b", lw=1.8, label="Commercial-hours constraint")
ax.scatter([vA0, vA1], [vC0, vC1], color="#222", zorder=3)
ax.annotate(f"£{vA0:.2f}m A, £{vC0:.1f}m C", (vA0, vC0), xytext=(-40, -30), textcoords="offset points", fontsize=8)
ax.annotate(f"£{vA1:.2f}m A, £{vC1:.1f}m C", (vA1, vC1), xytext=(8, 4), textcoords="offset points", fontsize=8)
ax.set_xlim(0, 7); ax.set_ylim(0, 45)
ax.set_xlabel("Option A work (£m a year)"); ax.set_ylabel("Option C work (£m a year)")
ax.set_title("(a) Rybczynski: equity decides which forms a firm can sign", fontsize=10)
ax.legend(fontsize=8)
ax = axs[1]
pcs = np.linspace(0, 0.2, 21)
ax.plot(pcs * 100, [(p * (1 - thLA)) / det * 100 for p in pcs], color="#1f5f8b", lw=2, label="Return to contract-management labour")
ax.plot(pcs * 100, [(-thLA * p) / det * 100 for p in pcs], color="#c0692b", lw=2, label="Return to risk capital")
ax.plot(pcs * 100, pcs * 100, color=GREY, lw=1, ls="--", label="Price of Option C work")
ax.axhline(0, color=GREY, lw=0.8)
ax.set_xlabel("Rise in the price of Option C work, Option A unchanged (%)"); ax.set_ylabel("Change in factor return (%)")
ax.set_title("(b) Stolper-Samuelson across the industry", fontsize=10)
ax.legend(fontsize=8)
save(fig, "figM6-rybczynski-stolper.png")

print("ok", sorted(f for f in os.listdir(OUT) if f.startswith("figM")))
