# Figures and numbers for "Economics - NEC4 Option E.md". Run: python make_option_e.py <output folder>
# Same reference contract, firms and chain as Parts 1 to 3.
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
I_X, I_C = 0.12, 0.04
k, FEE, HOUR = 2.0, 0.10, 55
GAMMA = 0.2                                  # main contractor, equity £5m
monthly_cost = COST / MONTHS


def s_eff(s, f=FEE):
    return s * (1 + f) - f


def loss(se, sig_abs, scale=1.0, g=GAMMA):
    """Joint surplus lost against full effort with no risk, for work of size scale x £9m.
    Effort e saves e at a private cost k e^2 / (2 scale); the contractor picks e = se * scale / k."""
    e = se * scale / k
    surplus = e - k * e ** 2 / (2 * scale) - 0.5 * g * se ** 2 * sig_abs ** 2
    return scale / (2 * k) - surplus


def best_share(sig_abs, scale=1.0, g=GAMMA):
    return 1 / (1 + g * k * sig_abs ** 2 / scale)


# ---------------- Section 4: the share of zero, and what the fee does
print("Section 4 effective share under E")
for name, se in [("percentage fee (NEC4 as published)", s_eff(0)), ("lump-sum fee (by Z clause)", 0.0)]:
    e = se / k
    say(name, f"effective share {se:.3f}, cost change from contractor's choice £{-e * 1000:.0f}k, joint loss £{loss(se, 0) * 1000:.0f}k")

# ---------------- Section 5: incentive and risk loss against uncertainty
print("Section 5 loss against uncertainty")
sig_pct = np.linspace(0.0, 0.6, 121)
LA, LC, LEp, LEl = [], [], [], []
for sp in sig_pct:
    sa = sp * COST
    LA.append(loss(1.0, sa)); sc = best_share(sa); LC.append(loss(sc, sa))
    LEp.append(loss(s_eff(0), sa)); LEl.append(loss(0.0, sa))
for sp in (0.10, 0.20, 0.40, 0.60):
    sa = sp * COST; sc = best_share(sa)
    say(f"sigma {sp:.0%}", f"A £{loss(1, sa) * 1000:.0f}k; C best (effective {sc:.2f}, nominal {(sc + FEE) / (1 + FEE):.2f}) £{loss(sc, sa) * 1000:.0f}k; E % fee £{loss(s_eff(0), sa) * 1000:.0f}k; E lump-sum fee £{loss(0, sa) * 1000:.0f}k")
fig, ax = plt.subplots(figsize=(7.2, 4.6))
ax.plot(sig_pct * 100, np.array(LA) * 1000, color=C2, lw=2, label="Option A (share 1)")
ax.plot(sig_pct * 100, np.array(LC) * 1000, color=C1, lw=2, label="Option C, best share")
ax.plot(sig_pct * 100, np.array(LEp) * 1000, color=RED, lw=2, label="Option E, percentage fee")
ax.plot(sig_pct * 100, np.array(LEl) * 1000, color=RED, lw=2, ls="--", label="Option E, lump-sum fee")
ax.set_ylim(0, 700); ax.set_xlim(0, 60)
ax.set_xlabel("Uncertainty in the contractor's cost, σ (% of cost)")
ax.set_ylabel("Lost effort and risk premium (£000)")
ax.set_title("On incentive and risk alone, Option E never wins")
ax.text(31, 450, "Option E's case must come from\nspeed, flexibility and the cost\nof setting a target", fontsize=8, color=GREY)
ax.legend(loc="upper left", fontsize=8)
save(fig, "figE1-loss-vs-uncertainty.png")

# ---------------- Section 6: when E is efficient -- speed, target-setting and change bargaining
print("Section 6 decision with delay and bargaining")
SIG_UNKNOWN = 0.40 * COST          # scope largely unknown at the start
SIG_KNOWN = 0.12 * COST            # after the first stage defines it
weeks = {"A": 8, "C": 6, "E": 1, "Staged E then C": 1}
hours = {"A": 355, "C": 475, "E": 480}
lag = {"A": 2.25, "C": 0.25, "E": 0.25}
change_share, bargain_rate = 0.60, 0.04      # change as a share of cost, and bargaining cost per £ of change under a priced or target form
def finance(opt):
    return I_X * monthly_cost * lag[opt] + I_C * monthly_cost * (lag["A"] - lag[opt])
def arrangement(opt, delay_cost):
    if opt == "Staged E then C":
        s1, s2 = 0.2, 0.8
        sc2 = best_share(SIG_KNOWN * s2, s2)
        inc = loss(0.0, SIG_UNKNOWN * s1, s1) + loss(sc2, SIG_KNOWN * s2, s2)
        adm = (s1 * hours["E"] + s2 * hours["C"]) * PRICE * HOUR / 1e6
        fin = finance("C")
        barg = s2 * change_share * 0.3 * COST * bargain_rate      # change largely resolved in stage 1
        dl = weeks[opt] * delay_cost
        return inc, adm, fin, barg, dl
    if opt == "A":
        inc = loss(1.0, SIG_UNKNOWN)
    elif opt == "C":
        inc = loss(best_share(SIG_UNKNOWN), SIG_UNKNOWN)
    else:
        inc = loss(0.0, SIG_UNKNOWN)          # E with a lump-sum fee and audit
    adm = hours[opt] * PRICE * HOUR / 1e6
    barg = 0 if opt == "E" else change_share * COST * bargain_rate
    return inc, adm, finance(opt), barg, weeks[opt] * delay_cost
scenarios = [("Ordinary work (delay £5k a week)", 0.005), ("Emergency work (delay £50k a week)", 0.050)]
fig, axs = plt.subplots(1, 2, figsize=(12, 4.6), sharey=True)
for ax, (sname, dc) in zip(axs, scenarios):
    opts = ["A", "C", "E", "Staged E then C"]
    comps = np.array([arrangement(o, dc) for o in opts]) * 1000
    for o, c in zip(opts, comps):
        say(f"{sname} {o}", f"incentive/risk £{c[0]:.0f}k, admin £{c[1]:.0f}k, finance £{c[2]:.0f}k, change bargaining £{c[3]:.0f}k, delay £{c[4]:.0f}k, total £{c.sum():.0f}k")
    bottom = np.zeros(len(opts))
    for j, (lab, col) in enumerate([("Lost effort and risk premium", C2), ("Administration", GREY), ("Finance", C1),
                                    ("Bargaining over change", C3), ("Delay before work can start", RED)]):
        ax.bar(opts, comps[:, j], bottom=bottom, color=col, label=lab); bottom += comps[:, j]
    for xi, t_ in enumerate(bottom):
        ax.text(xi, t_ + 15, f"£{t_:.0f}k", ha="center", fontsize=8)
    ax.set_title(sname, fontsize=10)
    ax.tick_params(axis="x", labelsize=8)
axs[0].set_ylabel("Economic cost of the arrangement (£000)")
axs[1].legend(loc="upper right", fontsize=8)
axs[0].set_ylim(0, 2300)
save(fig, "figE2-when-e-wins.png")

# ---------------- Section 7: reputation as the discipline
print("Section 7 reputation")
x_slack = 0.05 * COST
gain = FEE * x_slack
pipeline, margin_rate, years = 10.0, 0.05, 5
pv_future = sum(pipeline * margin_rate / (1 + I_X) ** t for t in range(1, years + 1))
say("fee earned on 5% slack", f"£{gain * 1000:.0f}k")
say("PV of future margin from the client", f"£{pv_future * 1000:.0f}k")
say("detection probability above which slack does not pay", f"{gain / pv_future:.1%}")

# ---------------- Section 10: the contractor's internal labour market
print("Section 10 allocation of the best people")
hourly_cost, mpl_best, mpl_avg = 60.0, 1.3, 1.0
say("value of a better engineer on fixed-price work vs on E", f"£{hourly_cost * (mpl_best - mpl_avg):.0f} an hour vs £{FEE * 0:.0f} (paid by the hour, not the output)")

# ---------------- Section 11: propagation -- subcontract procurement
print("Section 11 subcontract procurement")
sub_value = 8.0
for slack_pct in (0.0, 0.02):
    fee_on = FEE * sub_value * (1 + slack_pct) * 1000
    say(f"subcontract prices {slack_pct:.0%} above competitive", f"extra cost to client £{sub_value * slack_pct * (1 + FEE) * 1000:.0f}k, main contractor's fee on subcontracts £{fee_on:.0f}k")
tiers = [("Main contractor", 10.0, 0.20, 0.10, 5.0), ("Tier 1", 8.0, 0.60, 0.12, 2.0), ("Tier 2", 3.2, 1.00, 0.15, 1.0)]
SIG_T = 0.25
designs = {"E main, A subcontracts": ["E", "A", "A"], "E main, C subcontracts\n(best share)": ["E", "C", "C"],
           "E main, C subcontracts,\nclient-led procurement": ["E", "C", "C"]}
lags_chain = {"A": [2.25, 2.75, 3.25], "C": [0.25, 0.5, 0.75], "E": [0.25, 0.5, 0.75]}
res = {}
for dname, forms in designs.items():
    tp = tf = 0
    for j, ((name, contract, self_share, i_, equity), form) in enumerate(zip(tiers, forms)):
        perf = contract * self_share; g = 1 / equity; sig = SIG_T * perf; scale = perf / COST
        if form == "A":
            l = loss(1.0, sig, scale, g)
        elif form == "C":
            l = loss(best_share(sig, scale, g), sig, scale, g)
        else:
            l = loss(0.0, sig, scale, g)
        tp += l; tf += i_ * (perf / MONTHS) * lags_chain[form][j]
    slack = 0.0 if "client-led" in dname else 0.02 * 8.0 * (1 + FEE)
    res[dname] = (tp * 1000, tf * 1000, slack * 1000)
    say(dname.replace("\n", " "), f"lost effort and risk £{tp * 1000:.0f}k, finance £{tf * 1000:.0f}k, procurement slack £{slack * 1000:.0f}k, total £{(tp + tf + slack) * 1000:.0f}k")
fig, ax = plt.subplots(figsize=(7.8, 4.6))
dn = list(res.keys()); x = np.arange(len(dn))
a_ = np.array([res[d] for d in dn])
ax.bar(x, a_[:, 0], 0.55, color=C2, label="Lost effort and risk premium")
ax.bar(x, a_[:, 1], 0.55, bottom=a_[:, 0], color=C1, label="Working-capital finance")
ax.bar(x, a_[:, 2], 0.55, bottom=a_[:, 0] + a_[:, 1], color=RED, label="Subcontract prices 2% high (fee on cost)")
for xi, t_ in zip(x, a_.sum(axis=1)):
    ax.text(xi, t_ + 12, f"£{t_:.0f}k", ha="center", fontsize=9)
ax.set_xticks(x); ax.set_xticklabels(dn, fontsize=8)
ax.set_ylabel("Cost across the chain (£000)")
ax.set_title("Option E at the top: the chain below decides the cost")
ax.legend(loc="upper right", fontsize=8)
ax.set_ylim(0, a_.sum(axis=1).max() * 1.25)
save(fig, "figE3-propagation.png")

print("ok", sorted(f for f in os.listdir(OUT) if f.startswith("figE")))
