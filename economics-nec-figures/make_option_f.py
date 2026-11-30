# Figures and numbers for "Economics - NEC4 Option F.md". Run: python make_option_f.py <output folder>
# Same reference project as Parts 1 to 4: £10m, £9m of cost, 12 months.
import os, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({
    "font.family": "Arial", "font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
    "axes.titlesize": 11, "axes.titleweight": "bold", "figure.dpi": 150, "savefig.bbox": "tight",
    "savefig.facecolor": "white", "legend.frameon": False, "legend.fontsize": 9,
})
C1, C2, C3, GREY, RED = "#1f5f8b", "#c0692b", "#3a8a5a", "#8a8a8a", "#b03030"


def save(fig, name):
    fig.savefig(os.path.join(OUT, name)); plt.close(fig)


def say(label, value):
    print(f"  {label}: {value}")


COST, PRICE, MONTHS, HOUR, FEE, k = 9.0, 10.0, 12, 55, 0.10, 2.0

# ---------------- The packages
MGMT = 0.6                                   # £m: management, site services and the work the manager does itself
N_PACK = 8
PACK = (COST - MGMT) / N_PACK                # £1.05m each
pack_sig = [0.05] * 4 + [0.20] * 4           # four well-defined packages, four uncertain
GAMMA_TRADE = 1.0                            # trade contractors: equity £1m
print("Packages")
say("package value, number", f"£{PACK:.2f}m, {N_PACK}")


def loss(se, sig_abs, scale, g):
    e = se * scale / k
    return scale / (2 * k) - (e - k * e ** 2 / (2 * scale) - 0.5 * g * se ** 2 * sig_abs ** 2)


def best(sig_abs, scale, g):
    return 1 / (1 + g * k * sig_abs ** 2 / scale)


# ---------------- Section 4: risk in the packages, and choosing each package's form
print("Section 4 package risk")
scale = PACK / COST
risk_A = risk_best = 0
for sp in pack_sig:
    sa = sp * PACK
    lA = loss(1.0, sa, scale, GAMMA_TRADE)
    sb = best(sa, scale, GAMMA_TRADE)
    lB = loss(sb, sa, scale, GAMMA_TRADE)
    risk_A += lA; risk_best += min(lA, lB)
    say(f"package sigma {sp:.0%}", f"Option A loss £{lA * 1000:.1f}k; best share {sb:.2f}, loss £{lB * 1000:.1f}k")
say("all packages on Option A", f"£{risk_A * 1000:.0f}k")
say("each package on its best form", f"£{risk_best * 1000:.0f}k")

# ---------------- Section 5: interfaces between packages
print("Section 5 interfaces")
I0 = 0.48                     # £m expected disruption cost across the active interfaces with no coordination effort
kI = 1 / 0.24                 # full effort halves it
def interface(s_coord):
    e = max(s_coord, 0) / kI
    return I0 - e + kI * e ** 2 / 2, e
GAMMA_MAIN = 0.2
for name, s_c in [("General contractor bears interface cost (share 1)", 1.0), ("Manager with KPI worth a share of 0.5", 0.5),
                  ("Manager, percentage fee, no KPI", -FEE)]:
    tot, e = interface(s_c)
    prem = 0.5 * GAMMA_MAIN * (max(s_c, 0) * 0.5 * I0) ** 2
    say(name, f"effort saves £{e * 1000:.0f}k; interface cost + effort cost £{tot * 1000:.0f}k; risk premium £{prem * 1000:.1f}k")

# ---------------- Section 6: procurement of the packages
print("Section 6 procurement")
pack_total = COST - MGMT
buy_margin, slack = 0.03, 0.02
say("general contractor keeps its buying margin", f"£{buy_margin * pack_total * 1000:.0f}k")
say("manager with a % fee and no procurement control: prices 2% high, with fee", f"£{slack * pack_total * (1 + FEE) * 1000:.0f}k")

# ---------------- Section 7: the arrangements compared
print("Section 7 arrangements")
def fin(i_, value, lag):
    return i_ * (value / MONTHS) * lag
arr = {}
# general contract: Option A main, A packages
iA, eA = interface(1.0)
arr["General contract:\nOption A main, A packages"] = dict(
    risk=risk_A + 0.5 * GAMMA_MAIN * (0.5 * I0) ** 2, interface=iA, procure=buy_margin * pack_total,
    finance=fin(0.12, MGMT, 2.25) + fin(0.15, pack_total, 2.75), admin=(295 + 60) * PRICE * HOUR / 1e6)
iK, _ = interface(0.5)
arr["Option F, A packages,\nclient-led buying, KPI"] = dict(
    risk=risk_A, interface=iK, procure=0.0, finance=fin(0.12, MGMT, 0.25) + fin(0.15, pack_total, 2.25),
    admin=(420 + 140) * PRICE * HOUR / 1e6)
fin_best = fin(0.12, MGMT, 0.25) + fin(0.15, pack_total / 2, 2.25) + fin(0.15, pack_total / 2, 0.25)
arr["Option F, best form per package,\nclient-led buying, KPI"] = dict(
    risk=risk_best, interface=iK, procure=0.0, finance=fin_best, admin=(420 + 140 + 20) * PRICE * HOUR / 1e6)
i0, _ = interface(-FEE)
arr["Option F, percentage fee,\nno buying control, no KPI"] = dict(
    risk=risk_A, interface=i0, procure=slack * pack_total * (1 + FEE), finance=fin(0.12, MGMT, 0.25) + fin(0.15, pack_total, 2.25),
    admin=(420 + 140) * PRICE * HOUR / 1e6)
keys = ["risk", "interface", "procure", "finance", "admin"]
labels = {"risk": "Package risk premiums and lost effort", "interface": "Interface disruption and coordination effort",
          "procure": "Buying: margin kept or slack", "finance": "Working-capital finance", "admin": "Administration"}
cols = {"risk": C2, "interface": RED, "procure": C3, "finance": C1, "admin": GREY}
for n_, d in arr.items():
    say(n_.replace("\n", " "), ", ".join(f"{kk} £{d[kk] * 1000:.0f}k" for kk in keys) + f", total £{sum(d.values()) * 1000:.0f}k")
fig, ax = plt.subplots(figsize=(10, 5))
x = np.arange(len(arr)); bottom = np.zeros(len(arr))
for kk in keys:
    vals = np.array([d[kk] for d in arr.values()]) * 1000
    ax.bar(x, vals, 0.6, bottom=bottom, color=cols[kk], label=labels[kk]); bottom += vals
for xi, t_ in zip(x, bottom):
    ax.text(xi, t_ + 12, f"£{t_:.0f}k", ha="center", fontsize=9)
ax.set_xticks(x); ax.set_xticklabels(list(arr.keys()), fontsize=8)
ax.set_ylabel("Economic cost of the arrangement (£000)")
ax.set_title("A management contract wins only if the client controls buying and prices coordination")
ax.legend(loc="upper left", fontsize=8, ncol=2)
ax.set_ylim(0, bottom.max() * 1.3)
save(fig, "figF1-arrangements.png")

# ---------------- Section 8: how many packages?
print("Section 8 number of packages")
V = pack_total
def net(n, coord_eff):
    specialisation = V * 0.06 * (1 - 1 / n)               # specialist competition and fit, rising with n
    interfaces = n * (n - 1) / 2 * 0.5                      # half of all pairs interact
    disruption = 0.012 * interfaces * (1 - coord_eff)      # £12k expected disruption per active interface before coordination
    return specialisation - disruption
ns = np.arange(1, 21)
fig, ax = plt.subplots(figsize=(7, 4.6))
for eff, col, lab in [(0.5, C1, "Coordinator bears interface cost (general contractor)"), (0.25, C3, "Manager with interface KPIs"),
                      (0.0, RED, "Manager with no reason to coordinate")]:
    vals = np.array([net(n, eff) for n in ns]) * 1000
    nstar = ns[vals.argmax()]
    ax.plot(ns, vals, color=col, lw=2, marker="o", ms=3, label=f"{lab}: best n = {nstar}")
    say(lab, f"best number of packages {nstar}, net value £{vals.max():.0f}k")
    say("  at 8 packages, and first n where net value < 0", f"£{vals[7]:.0f}k, n = {ns[np.argmax(vals < 0)] if (vals < 0).any() else None}")
ax.axhline(0, color=GREY, lw=0.8)
ax.set_xlabel("Number of trade packages, n"); ax.set_ylabel("Specialisation gain less interface disruption (£000)")
ax.set_title("Splitting the work pays only as far as coordination can hold it")
ax.legend(loc="lower left", fontsize=8)
save(fig, "figF2-number-of-packages.png")

print("ok", sorted(f for f in os.listdir(OUT) if f.startswith("figF")))
