# Figures and numbers for "Economics - NEC4 Options C and D.md". Run: python make_option_cd.py <output folder>
# Same reference contract, firms and chain as make_option_a.py and make_option_b.py.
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
I_X = 0.12
k, FEE, HOUR = 2.0, 0.10, 55
monthly_cost = COST / MONTHS
FIRST_BEST = 1 / (2 * k)          # surplus with full effort and no risk (£m)

# ---------------- Section 4: the fee erodes the share
print("Section 4 effective share")
def s_eff(s, f=FEE):
    return s * (1 + f) - f
for s in (0.0, 0.25, 0.5, 0.75, 1.0):
    say(f"s = {s}", f"effective share {s_eff(s):.3f}")
say("share at which the contractor stops gaining from extra cost", f"{FEE / (1 + FEE):.3f}")
pi_audit = 0.5
say("padding gain per £ at s=0.5, audit probability 0.5", f"£{(1 - 0.5) * (1 + FEE) * (1 - pi_audit):.3f}")

# ---------------- Section 5: payoff under A, flat 50%, banded share (Monte Carlo)
print("Section 5 share bands")
rng = np.random.default_rng(7)
SIG = 0.15 * COST
C = COST + SIG * rng.standard_normal(400000)
T = COST * (1 + FEE)                  # target (Total of the Prices) set at expected cost plus fee
def share_flat(ratio):
    return np.full_like(ratio, 0.5)
def share_band(ratio):
    return np.where(ratio < 0.9, 0.25, np.where(ratio <= 1.1, 0.5, 0.2))
def gain(pwdd, rule):
    # contractor's share of (T - PWDD), integrated across bands so the schedule is continuous
    grid = np.linspace(0.5, 1.6, 2201)
    s = rule(grid)
    # cumulative share amount from ratio 1 (target) to r: integral of s d(ratio) * T, sign handled
    cum = np.concatenate([[0], np.cumsum(0.5 * (s[1:] + s[:-1]) * np.diff(grid))]) * T
    cum -= np.interp(1.0, grid, cum)
    return -np.interp(pwdd / T, grid, cum)
pwdd = C * (1 + FEE)
gamma = 0.2
profits = {"Option A (s = 1)": PRICE - C}
for name, rule in [("Option C, flat 50%", share_flat), ("Option C, banded 25/50/20%", share_band)]:
    profits[name] = pwdd + gain(pwdd, rule) - C
for name, p in profits.items():
    say(name, f"mean profit £{p.mean() * 1000:.0f}k, sd £{p.std() * 1000:.0f}k, risk premium £{0.5 * gamma * p.var() * 1000:.0f}k")
band_eff = np.mean(s_eff(share_band(pwdd / T)))
say("banded: average effective share", f"{band_eff:.3f}")
fig, (a, b) = plt.subplots(1, 2, figsize=(11.5, 4.5))
cc = np.linspace(6.5, 12.5, 400)
a.plot(cc, (PRICE - cc) * 1000, color=C2, lw=2, label="Option A: the contractor keeps all")
for name, rule, col, ls in [("Option C, flat 50%", share_flat, C1, "--"), ("Option C, banded 25/50/20%", share_band, C1, "-")]:
    pw = cc * (1 + FEE)
    a.plot(cc, (pw + gain(pw, rule) - cc) * 1000, color=col, lw=2, ls=ls, label=name)
a.axhline(0, color=GREY, lw=0.8); a.axvline(COST, color=GREY, lw=0.8, ls=":")
a.set_xlabel("Outturn Defined Cost (£m)"); a.set_ylabel("Contractor's profit (£000)")
a.set_title("(a) A target contract flattens the contractor's exposure")
a.legend(loc="upper right", fontsize=8)
ss = np.linspace(0, 1, 100)
b.plot(ss, s_eff(ss), color=C1, lw=2, label="Effective share, fee 10%")
b.plot(ss, ss, color=GREY, lw=1, ls="--", label="Nominal share")
b.axhline(0, color=GREY, lw=0.8)
b.scatter([FEE / (1 + FEE)], [0], color=RED, zorder=5)
b.annotate("Below 9% the contractor\ngains from extra cost", (FEE / (1 + FEE), 0), xytext=(0.2, -0.08), fontsize=8, color=RED,
           arrowprops=dict(arrowstyle="->", color=RED))
b.set_xlabel("Contractor's share, s"); b.set_ylabel("Share of a true £1 of cost the contractor bears")
b.set_title("(b) The fee erodes the share")
b.legend(loc="upper left", fontsize=8)
save(fig, "figC1-share.png")

# ---------------- Section 7: all four options compared (total economic cost of the arrangement)
print("Section 7 options compared")
hours = {"A": 295 + 60, "B": 310 + 110, "C": 345 + 130, "D": 375 + 160}
lags = {"A": 2.25, "B": 1.5, "C": 0.25, "D": 0.25}
def loss(s, sig, g):
    se = s
    e = se / k
    return FIRST_BEST - (e - k * e ** 2 / 2 - 0.5 * g * se ** 2 * sig ** 2)
scen = [("Main contractor, uncertain work", 0.2, 0.12, 0.09), ("Small contractor, uncertain work", 1.0, 0.12, 0.09),
        ("Main contractor, well-defined work", 0.2, 0.03, 0.04)]
fig, axs = plt.subplots(1, 3, figsize=(13.5, 4.5), sharey=True)
for ax, (sname, g, sq, su) in zip(axs, scen):
    sig_t = ((sq ** 2 + su ** 2) ** 0.5) * COST; sig_u = su * COST
    sC = 1 / (1 + g * k * sig_t ** 2); sD = 1 / (1 + g * k * sig_u ** 2)
    rows = {"A": (1.0, sig_t), "B": (1.0, sig_u), "C 50%": (s_eff(0.5), sig_t), f"C best": (sC, sig_t),
            "D 50%": (s_eff(0.5), sig_u), "D best": (sD, sig_u)}
    print(f" {sname}: best nominal shares C {((sC + FEE) / (1 + FEE)):.2f}, D {((sD + FEE) / (1 + FEE)):.2f}")
    names, inc, adm, fin = [], [], [], []
    for opt, (se, sg) in rows.items():
        base = opt[0]
        l = loss(se, sg, g) * 1000
        h = hours[base] * PRICE * HOUR / 1000
        f_ = (I_X * monthly_cost * lags[base] + 0.04 * monthly_cost * (lags["A"] - lags[base])) * 1000   # contractor at 12% plus the client at 4% on what it now pays earlier
        names.append(opt); inc.append(l); adm.append(h); fin.append(f_)
        say(f"{sname} {opt}", f"effective share {se:.2f}, incentive and risk loss £{l:.0f}k, administration £{h:.0f}k, finance £{f_:.0f}k, total £{l + h + f_:.0f}k")
    x = np.arange(len(names))
    ax.bar(x, inc, color=C2, label="Lost effort and risk premium")
    ax.bar(x, adm, bottom=inc, color=GREY, label="Contract administration (both parties)")
    ax.bar(x, fin, bottom=np.array(inc) + np.array(adm), color=C1, label="Working-capital finance (both parties)")
    for xi, t_ in zip(x, np.array(inc) + np.array(adm) + np.array(fin)):
        ax.text(xi, t_ + 8, f"£{t_:.0f}k", ha="center", fontsize=8)
    ax.set_xticks(x); ax.set_xticklabels(names, fontsize=8)
    ax.set_title(sname, fontsize=10)
axs[0].set_ylabel("Economic cost of the arrangement (£000)")
axs[0].legend(loc="upper left", fontsize=8)
for ax in axs:
    ax.set_ylim(0, 1420)
save(fig, "figC2-options-compared.png")

# ---------------- Section 6: Option D and rate loading
print("Section 6 Option D loading")
say("loading gain under B, under D at s = 0.5 (effective)", f"£22.5k, £{22.5 * s_eff(0.5):.1f}k")

# ---------------- Section 11: propagation
print("Section 11 propagation")
tiers = [("Main contractor", 10.0, 0.20, 0.10, 5.0), ("Tier 1", 8.0, 0.60, 0.12, 2.0), ("Tier 2", 3.2, 1.00, 0.15, 1.0)]
SIG_T = 0.10
designs = {"All Option A": [("A", 1.0, 2.25), ("A", 1.0, 2.75), ("A", 1.0, 3.25)],
           "All Option C, 50% back-to-back": [("C", s_eff(0.5), 0.25), ("C", s_eff(0.5), 0.5), ("C", s_eff(0.5), 0.75)],
           "Best share tier by tier (C)": None}
results = {}
for dname, spec in designs.items():
    tot_p = tot_f = tot_h = 0
    for j, (name, contract, self_share, i_, equity) in enumerate(tiers):
        perf = contract * self_share
        g = 1 / equity; sig = SIG_T * perf
        if spec is None:
            se = 1 / (1 + g * k * sig ** 2); base = "C"; lg = [0.25, 0.5, 0.75][j]
        else:
            base, se, lg = spec[j]
        prem = 0.5 * g * (se * sig) ** 2
        lost_effort = (1 - se) ** 2 / (2 * k) * (perf / COST)   # effort shortfall scaled to the work performed
        fin = i_ * (perf / MONTHS) * lg
        hrs = (345 if base == "C" else 295) * contract * HOUR / 1e6
        tot_p += prem + lost_effort; tot_f += fin; tot_h += hrs
        say(f"{dname} {name}", f"share {se:.2f}, premium+lost effort £{(prem + lost_effort) * 1000:.0f}k, finance £{fin * 1000:.0f}k, contractor admin £{hrs * 1000:.0f}k")
    results[dname] = (tot_p * 1000, tot_f * 1000, tot_h * 1000)
    say(f"{dname} totals", f"risk+effort £{tot_p * 1000:.0f}k, finance £{tot_f * 1000:.0f}k, admin £{tot_h * 1000:.0f}k, sum £{(tot_p + tot_f + tot_h) * 1000:.0f}k")
fig, ax = plt.subplots(figsize=(7.5, 4.6))
dn = list(results.keys()); x = np.arange(len(dn))
rp = [results[d][0] for d in dn]; fi = [results[d][1] for d in dn]; ad = [results[d][2] for d in dn]
ax.bar(x, rp, 0.55, color=C2, label="Risk premium and lost effort")
ax.bar(x, fi, 0.55, bottom=rp, color=C1, label="Working-capital finance")
ax.bar(x, ad, 0.55, bottom=np.array(rp) + np.array(fi), color=GREY, label="Contractors' administration")
for xi, t_ in zip(x, np.array(rp) + np.array(fi) + np.array(ad)):
    ax.text(xi, t_ + 15, f"£{t_:.0f}k", ha="center", fontsize=9)
ax.set_xticks(x); ax.set_xticklabels(["All Option A", "All Option C,\n50% back-to-back", "Option C, best\nshare tier by tier"])
ax.set_ylabel("Cost across the chain (£000)")
ax.set_title("Down the chain: cheaper finance, dearer administration")
ax.legend(loc="upper right", fontsize=8)
ax.set_ylim(0, 900)
save(fig, "figC3-propagation.png")

print("ok", sorted(f for f in os.listdir(OUT) if f.startswith("figC")))
