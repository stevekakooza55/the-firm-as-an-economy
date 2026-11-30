# Figures and numbers for "Economics - NEC4 Option A.md". Run: python make_option_a.py <output folder>
# Every number quoted in that paper is printed here. All inputs are illustrative and labelled as such in the paper.
import os, sys, math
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


# ---------------- The reference contract
PRICE, COST, MONTHS = 10.0, 9.0, 12          # £m, £m, months
I_X, I_CLIENT = 0.12, 0.04                   # contractor's and client's cost of money
monthly_cost = COST / MONTHS
print("Reference contract")
say("price, cost, monthly cost", f"£{PRICE}m, £{COST}m, £{monthly_cost:.2f}m")

# ---------------- Section 6: payment on completed activities -> working capital
# cash arrives d/2 (average wait for the activity to finish) + 0.5 month (wait for the assessment date)
# + 0.75 month (payment within three weeks of the assessment date) after the cost is spent
print("Section 6 working capital")
WAIT_ASSESS, PAY_LAG = 0.5, 0.75
def lag(d):
    return d / 2 + WAIT_ASSESS + PAY_LAG
wip = {}
for d in (0.5, 1.0, 2.0, 3.0):
    W = monthly_cost * lag(d)
    wip[d] = W
    say(f"activity length {d} months: lag, WIP, finance a year at 12%, % of price",
        f"{lag(d):.2f} months, £{W:.2f}m, £{I_X * W * 1000:.0f}k, {100 * I_X * W / PRICE:.2f}%")
say("saving per year if client (4%) financed the 2-month WIP instead", f"£{(I_X - I_CLIENT) * wip[2.0] * 1000:.0f}k")
# retention X16 at 5%: retention held rises linearly to 5% of price over the contract
ret_avg = 0.05 * PRICE / 2
say("average retention held over the contract, finance cost", f"£{ret_avg:.2f}m, £{I_X * ret_avg * 1000:.0f}k")

# ---------------- Section 6: front-loading
print("Section 6 front-loading")
# months 1-4 activities priced 15% above cost share, months 5-12 reduced to keep the total
base = np.full(MONTHS, PRICE / MONTHS)
fl = base.copy(); fl[:4] *= 1.15
fl[4:] -= (fl.sum() - PRICE) / 8
def pv(stream, i):
    return sum(v / (1 + i) ** ((t + 1) / 12) for t, v in enumerate(stream))
gainX = pv(fl, I_X) - pv(base, I_X)
costC = pv(fl, I_CLIENT) - pv(base, I_CLIENT)
say("extra paid in months 1-4", f"£{(fl[:4] - base[:4]).sum():.2f}m")
say("PV gain to contractor at 12%, PV cost to client at 4%", f"£{gainX * 1000:.0f}k, £{costC * 1000:.0f}k, net to the pair £{(gainX - costC) * 1000:.0f}k")
say("client's peak overpayment (exposure if contractor fails)", f"£{(np.cumsum(fl) - np.cumsum(base)).max():.2f}m")

# ---------------- Section 7: risk premium and the best share (Holmstrom-Milgrom)
print("Section 7 risk and the best share")
k = 2.0                                       # effort cost curvature: saving e (£m) costs k e^2 / 2
cases = [("Main contractor, well-defined scope", 5.0, 0.05), ("Main contractor, uncertain scope", 5.0, 0.15),
         ("Small subcontractor, well-defined scope", 1.0, 0.05), ("Small subcontractor, uncertain scope", 1.0, 0.15)]
rows = []
for name, equity, sig_pct in cases:
    gamma = 1 / equity
    sig = sig_pct * COST
    s_star = 1 / (1 + gamma * k * sig ** 2)
    prem_A = 0.5 * gamma * sig ** 2
    def surplus(s):
        e = s / k
        return e - k * e ** 2 / 2 - 0.5 * gamma * s ** 2 * sig ** 2
    loss_A = surplus(s_star) - surplus(1.0)
    rows.append((name, gamma, sig, s_star, prem_A, loss_A))
    say(name, f"gamma {gamma:.2f}, sigma £{sig:.2f}m, s* {s_star:.2f}, premium under A £{prem_A * 1000:.0f}k, surplus lost by A vs s* £{loss_A * 1000:.0f}k")
fig, ax = plt.subplots(figsize=(7, 4.6))
sp = np.linspace(0, 0.25, 200)
for equity, col, lab in [(5.0, C1, "Main contractor (equity £5m)"), (1.0, C2, "Small subcontractor (equity £1m)")]:
    ax.plot(sp * 100, 1 / (1 + (1 / equity) * k * (sp * COST) ** 2), color=col, lw=2, label=lab)
ax.axhline(1.0, color=GREY, ls="--", lw=1.2)
ax.text(0.5, 1.02, "Option A: the contractor keeps every £1 saved or lost (s = 1)", fontsize=8, color=GREY)
ax.axhspan(0.3, 0.7, color=C3, alpha=0.08)
ax.text(17, 0.52, "typical Option C/D\nshare range", fontsize=8, color=C3)
ax.set_ylim(0, 1.12); ax.set_xlim(0, 25)
ax.set_xlabel("Uncertainty in the contractor's cost, σ (% of cost)")
ax.set_ylabel("Best share of cost over- and under-run, s*")
ax.set_title("Option A is the corner s = 1: right only when risk is small")
ax.legend(loc="lower left")
save(fig, "figA1-best-share.png")

# ---------------- Section 8: compensation events and bidding
print("Section 8 compensation events and bids")
ce_share, fee = 0.20, 0.10
ce_dc = ce_share * COST
say("expected CE Defined Cost, fee on it", f"£{ce_dc:.2f}m, £{fee * ce_dc * 1000:.0f}k")
say("tender if competition passes the CE fee into the bid", f"£{PRICE - fee * ce_dc:.2f}m; outturn £{PRICE - fee * ce_dc + ce_dc * (1 + fee):.2f}m")

# ---------------- Section 10: the labour economy under Option A
print("Section 10 contract-management hours per £1m")
hrs = {"Traditional lump sum": (120, 40, 60), "NEC4 Option A": (170, 110, 15), "NEC4 Option C": (220, 110, 15)}
for kname, v in hrs.items():
    say(kname, f"{v} total {sum(v)}")
cap, turnover, margin = 560, 2.0, 80000
say("X's NEC Option A capacity cap and shadow price", f"£{cap / sum(hrs['NEC4 Option A']):.2f}m a month, £{margin / sum(hrs['NEC4 Option A']):.0f} an hour")

# ---------------- Section 12: propagation down the chain
print("Section 12 propagation")
tiers = [("Main contractor", 10.0, 0.20, 0.10, 5.0, 2.25), ("Tier 1", 8.0, 0.60, 0.12, 2.0, 2.75), ("Tier 2", 3.2, 1.00, 0.15, 1.0, 3.25)]
SIG = 0.10
tot_prem = tot_fin = 0
names, prems, fins = [], [], []
for name, contract, self_share, i_, equity, lg in tiers:
    performed = contract * self_share
    prem = 0.5 * (1 / equity) * (SIG * performed) ** 2
    fin = i_ * (performed / MONTHS) * lg
    tot_prem += prem; tot_fin += fin
    names.append(name); prems.append(prem * 1000); fins.append(fin * 1000)
    say(name, f"contract £{contract}m, performs £{performed:.1f}m, risk premium £{prem * 1000:.0f}k, WIP finance £{fin * 1000:.0f}k (i {i_:.0%}, lag {lg} months)")
say("chain totals", f"premium £{tot_prem * 1000:.0f}k, finance £{tot_fin * 1000:.0f}k, together {100 * (tot_prem + tot_fin) / PRICE:.1f}% of the client's price")
all_perf = 10.0
prem_main_all = 0.5 * (1 / 5.0) * (SIG * all_perf) ** 2
fin_client = I_CLIENT * (all_perf / MONTHS) * 2.25
say("if the main contractor held all the risk, premium", f"£{prem_main_all * 1000:.0f}k")
say("if the client financed all WIP at 4% with the main contractor's lag", f"£{fin_client * 1000:.0f}k")
fig, ax = plt.subplots(figsize=(7, 4.6))
x = np.arange(3)
ax.bar(x, fins, 0.55, color=C1, label="Working-capital finance (paid on completed activities)")
ax.bar(x, prems, 0.55, bottom=fins, color=C2, label="Risk premium for bearing cost risk (s = 1)")
for xi, f_, p_ in zip(x, fins, prems):
    ax.text(xi, f_ + p_ + 4, f"£{f_ + p_:.0f}k", ha="center", fontsize=9)
ax.set_xticks(x); ax.set_xticklabels(names)
ax.set_ylabel("Cost a year (£000)")
ax.set_title("Option A passed back-to-back: costs gather where money is dearest")
ax.legend(loc="upper left", fontsize=8)
ax.set_ylim(0, 260)
save(fig, "figA2-propagation.png")

# ---------------- Figure: working capital by activity length
fig, ax = plt.subplots(figsize=(7, 4.2))
ds = list(wip.keys())
ax.bar([str(d) for d in ds], [I_X * wip[d] * 1000 for d in ds], color=C1, width=0.55, label="Contractor finances it at 12%")
ax.bar([str(d) for d in ds], [I_CLIENT * wip[d] * 1000 for d in ds], color=C3, width=0.3, label="If the client financed it at 4%")
ax.set_xlabel("Average length of an activity on the Activity Schedule (months)")
ax.set_ylabel("Cost of financing work in progress a year (£000)")
ax.set_title("Longer activities make the contractor a lender to the client")
ax.legend(loc="upper left")
save(fig, "figA3-working-capital.png")

print("ok", sorted(f for f in os.listdir(OUT) if f.endswith(".png")))
