# Figures and numbers for "Economics - NEC4 Option B.md". Run: python make_option_b.py <output folder>
# Same reference contract, firms and chain as make_option_a.py, so Options A and B compare like for like.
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


PRICE, COST, MONTHS = 10.0, 9.0, 12
I_X, I_CLIENT = 0.12, 0.04
monthly_cost = COST / MONTHS
k = 2.0
HOUR = 55   # £ per contract-management hour

# ---------------- Section 3: splitting the cost risk into quantity and unit cost
print("Section 3/6 risk split")
cases = [("Main contractor, well-defined design", 5.0, 0.03, 0.04), ("Main contractor, uncertain quantities", 5.0, 0.12, 0.09),
         ("Small subcontractor, well-defined design", 1.0, 0.03, 0.04), ("Small subcontractor, uncertain quantities", 1.0, 0.12, 0.09)]
labels, premA, premB = [], [], []
for name, equity, sq, su in cases:
    g = 1 / equity
    sig_tot = (sq ** 2 + su ** 2) ** 0.5
    pa = 0.5 * g * (sig_tot * COST) ** 2
    pb = 0.5 * g * (su * COST) ** 2
    s_u = 1 / (1 + g * k * (su * COST) ** 2)
    labels.append(name); premA.append(pa * 1000); premB.append(pb * 1000)
    say(name, f"sigma_q {sq:.0%}, sigma_u {su:.0%}, total {sig_tot:.0%}; premium A £{pa * 1000:.0f}k, B £{pb * 1000:.0f}k, s* on unit cost {s_u:.2f}")
fig, ax = plt.subplots(figsize=(8, 4.6))
x = np.arange(4); w = 0.36
ax.bar(x - w / 2, premA, w, color=C2, label="Option A: contractor bears quantity and unit-cost risk")
ax.bar(x + w / 2, premB, w, color=C1, label="Option B: contractor bears unit-cost risk only")
for xi, a_, b_ in zip(x, premA, premB):
    ax.text(xi - w / 2, a_ + 12, f"£{a_:.0f}k", ha="center", fontsize=8)
    ax.text(xi + w / 2, b_ + 12, f"£{b_:.0f}k", ha="center", fontsize=8)
ax.set_xticks(x); ax.set_xticklabels([l.replace(", ", ",\n") for l in labels], fontsize=8)
ax.set_ylabel("Risk premium the contractor must price (£000)")
ax.set_title("Remeasurement removes the quantity part of the risk premium")
ax.legend(loc="upper left", fontsize=8)
save(fig, "figB1-risk-split.png")

# ---------------- Section 5: rate loading
print("Section 5 rate loading")
items = [("Excavation (m3)", 50000, 60000, 12.0), ("Concrete (m3)", 4000, 3600, 180.0), ("Formwork (m2)", 10000, 10000, 45.0)]
tender = sum(qb * r for _, qb, _, r in items)
outturn_bal = sum(qf * r for _, _, qf, r in items)
up = 1.50
shift = up * items[0][1]
down = shift / items[1][1]
loaded = [items[0][3] + up, items[1][3] - down, items[2][3]]
outturn_load = sum(it[2] * r for it, r in zip(items, loaded))
say("tender at BoQ quantities (balanced = loaded)", f"£{tender / 1000:.0f}k")
say("excavation +£1.50, concrete -", f"£{down:.2f}")
say("outturn balanced, loaded, gain", f"£{outturn_bal / 1000:.1f}k, £{outturn_load / 1000:.1f}k, £{(outturn_load - outturn_bal) / 1000:.1f}k")

# ---------------- Section 7: clause 60.4 and fixed cost inside a rate
print("Section 7 clause 60.4")
F_item, qB, v_item, margin_rate = 200000, 50000, 8.0, 0.0
rate_fixed = F_item / qB
threshold = 0.005 * PRICE * 1e6
say("fixed part of the rate, 0.5% threshold", f"£{rate_fixed:.2f}/m3, £{threshold / 1000:.0f}k")
for qf in (35000, 50000, 60000):
    rec = rate_fixed * qf - F_item
    say(f"final quantity {qf}", f"fixed cost recovered £{rate_fixed * qf / 1000:.0f}k, over(+)/under(-) recovery £{rec / 1000:.0f}k, rate x final £{12 * qf / 1000:.0f}k")
fig, ax = plt.subplots(figsize=(7, 4.6))
q = np.linspace(20000, 80000, 200)
ax.plot(q / 1000, (rate_fixed * q - F_item) / 1000, color=C1, lw=2, label="Fixed cost recovered through the rate, less the fixed cost")
ax.axhline(0, color=GREY, lw=1)
ax.axvline(qB / 1000, color=GREY, ls=":", lw=1)
ax.text(qB / 1000 + 0.6, 95, "BoQ quantity", fontsize=8, color=GREY)
ax.fill_between(q / 1000, (rate_fixed * q - F_item) / 1000, 0, where=q < qB, color=RED, alpha=0.1)
ax.fill_between(q / 1000, (rate_fixed * q - F_item) / 1000, 0, where=q > qB, color=C3, alpha=0.1)
ax.text(24, -55, "Contractor under-recovers:\na 60.4 event can raise the rate", fontsize=8, color=RED)
ax.text(57, 30, "Contractor over-recovers:\na 60.4 event can lower the rate", fontsize=8, color=C3)
ax.scatter([35, 60], [(rate_fixed * 35000 - F_item) / 1000, (rate_fixed * 60000 - F_item) / 1000], color="black", zorder=5)
ax.set_xlabel("Final quantity of excavation (000 m³)"); ax.set_ylabel("£000")
ax.set_title("Fixed cost inside a rate: why clause 60.4 exists")
ax.legend(loc="upper left", fontsize=8)
save(fig, "figB2-quantity-rate.png")

# ---------------- Section 5: money
print("Section 5 money")
lagB = 0.25 + 0.5 + 0.75
WB = monthly_cost * lagB
lagA = 2.0 / 2 + 0.5 + 0.75
WA = monthly_cost * lagA
say("lag B, WIP B, finance B", f"{lagB} months, £{WB:.2f}m, £{I_X * WB * 1000:.0f}k")
say("Option A with 2-month activities for comparison", f"£{I_X * WA * 1000:.0f}k")
say("Option B finance if client financed at 4%", f"£{I_CLIENT * WB * 1000:.0f}k")

# ---------------- Section 9-10: contract-management hours
print("Section 9-10 hours per £1m")
contractor = {"NEC4 Option A": (170, 110, 15, 0), "NEC4 Option B": (130, 80, 20, 80)}
client = {"NEC4 Option A": 60, "NEC4 Option B": 110}
for kname, v in contractor.items():
    say(kname, f"commercial {v[0]}, planning {v[1]}, claims {v[2]}, measurement {v[3]}, total {sum(v)}; client {client[kname]}")
cap, margin = 560, 80000
totB = sum(contractor["NEC4 Option B"])
say("X capacity under B, shadow price", f"£{cap / totB:.2f}m a month, £{margin / totB:.0f} an hour")
extra_client = (client["NEC4 Option B"] - client["NEC4 Option A"]) * PRICE * HOUR
say("extra client hours cost on £10m", f"£{extra_client / 1000:.1f}k")

# ---------------- Section 11: propagation, A versus B
print("Section 11 propagation")
tiers = [("Main contractor", 10.0, 0.20, 0.10, 5.0, 2.25, 1.5), ("Tier 1", 8.0, 0.60, 0.12, 2.0, 2.75, 2.0), ("Tier 2", 3.2, 1.00, 0.15, 1.0, 3.25, 2.5)]
SIG_A, SIG_U = 0.10, 0.06
res = {"A": [], "B": []}
for name, contract, self_share, i_, equity, lgA, lgB in tiers:
    perf = contract * self_share
    for opt, sig, lg in (("A", SIG_A, lgA), ("B", SIG_U, lgB)):
        prem = 0.5 * (1 / equity) * (sig * perf) ** 2
        fin = i_ * (perf / MONTHS) * lg
        res[opt].append((name, prem * 1000, fin * 1000))
for opt in ("A", "B"):
    tp = sum(r[1] for r in res[opt]); tf = sum(r[2] for r in res[opt])
    for r in res[opt]:
        say(f"{opt} {r[0]}", f"premium £{r[1]:.0f}k, finance £{r[2]:.0f}k")
    say(f"{opt} chain", f"premium £{tp:.0f}k, finance £{tf:.0f}k, total £{tp + tf:.0f}k = {(tp + tf) / (PRICE * 10):.1f}% of price")
meas_extra_chain = (sum(contractor["NEC4 Option B"]) - sum(contractor["NEC4 Option A"])) * 2.12 * PRICE * HOUR
say("extra contractor hours down the chain (chi 2.12) at £55", f"£{meas_extra_chain / 1000:.1f}k")
fig, ax = plt.subplots(figsize=(7.5, 4.6))
names = [r[0] for r in res["A"]]; xx = np.arange(3); w = 0.36
for off, opt, col in ((-w / 2, "A", C2), (w / 2, "B", C1)):
    fins = [r[2] for r in res[opt]]; prems = [r[1] for r in res[opt]]
    ax.bar(xx + off, fins, w, color=col, alpha=0.95, label=f"Option {opt}: finance")
    ax.bar(xx + off, prems, w, bottom=fins, color=col, alpha=0.45, label=f"Option {opt}: risk premium")
    for xi, f_, p_ in zip(xx + off, fins, prems):
        ax.text(xi, f_ + p_ + 4, f"£{f_ + p_:.0f}k", ha="center", fontsize=8)
ax.set_xticks(xx); ax.set_xticklabels(names)
ax.set_ylabel("Cost a year (£000)")
ax.set_title("Passed down the chain, Option B carries less hidden cost than A")
ax.legend(loc="upper left", fontsize=8, ncol=2)
ax.set_ylim(0, 260)
save(fig, "figB3-propagation-a-vs-b.png")

print("ok", sorted(f for f in os.listdir(OUT) if f.startswith("figB")))
