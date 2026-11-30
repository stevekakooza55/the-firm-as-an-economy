# Figures and numbers added on 29 Nov 2026: Sections 4.7, 7.4-7.5, 9.8, 11.5, 11.8, 12.2, 13.5, 13.7, 13.8, 14.9, 14.11, 15.4.
# Run through make_figures.py (it executes this file). Every number quoted in those sections is printed below.
import math


def say(label, value):
    print(f"  {label}: {value}")


# ---------------- Section 4.7: who gains when a price changes (Specific Factors, Figure 1 functions)
print("4.7 Specific Factors distribution")
def sf(PA, PB=1.0, L=10.0):
    # PA (11 - LA) = PB (9.5 - 0.5 (L - LA))  ->  LA = (11 PA - 9.5 PB + 0.5 PB L) / (PA + 0.5 PB)
    LA = (11 * PA - 9.5 * PB + 0.5 * PB * L) / (PA + 0.5 * PB)
    LB = L - LA
    w = PA * (11 - LA)
    QA = 11 * LA - LA ** 2 / 2
    QB = 9.5 * LB - 0.25 * LB ** 2
    return dict(LA=LA, LB=LB, w=w, QA=QA, QB=QB, RA=PA * QA - w * LA, RB=PB * QB - w * LB, wA=w / PA, wB=w / PB)
s0, s1 = sf(1.5), sf(1.8)
for k in ["LA", "w", "wA", "wB", "RA", "RB", "QA", "QB"]:
    say(k, f"{s0[k]:.3f} -> {s1[k]:.3f} ({100 * (s1[k] / s0[k] - 1):+.1f}%)")

# ---------------- Section 7.4: gains from specialising (Ricardo, two firms, 120 hours each)
print("7.4 gains from specialising")
aX, aY, H = (10, 5), (6, 2), 120
half = [(H / 2 / a[0], H / 2 / a[1]) for a in (aX, aY)]
say("half/half X, Y, total", f"{half[0]}, {half[1]}, A={half[0][0] + half[1][0]}, B={half[0][1] + half[1][1]}")
XA = H / aX[0]; YA = (half[0][0] + half[1][0]) - XA; YB = (H - YA * aY[0]) / aY[1]
say("specialised: X A, Y A, Y B", f"{XA}, {YA}, {YB}; extra B = {YB - (half[0][1] + half[1][1])}")
say("OC_A X, Y", f"{aX[0] / aX[1]}, {aY[0] / aY[1]}")

# ---------------- Section 7.5: the chain of comparative advantage (Figure 2)
print("7.5 chain")
wX, wY, tau = 40, 70, 0.25
chain = [("Controls design", 0.95), ("Commissioning", 0.85), ("O&M documentation", 0.80), ("Site installation", 0.70),
         ("Panel assembly", 0.62), ("Rig testing", 0.50), ("Fabrication", 0.42), ("CNC machining", 0.30)]
say("wage ratio", f"{wX / wY:.3f}; with tau: {wX * (1 + tau) / wY:.3f}")
say("unit labour cost A: X, Y", f"{wX * aX[0]}, {wY * aY[0]};  B: {wX * aX[1]}, {wY * aY[1]}")
fig, ax = plt.subplots(figsize=(7.6, 4.6))
names = [c[0] for c in chain]; vals = [c[1] for c in chain]
cols = [C3 if v > wX * (1 + tau) / wY else (C2 if v > wX / wY else GREY) for v in vals]
ax.bar(range(len(vals)), vals, color=cols, width=0.62)
ax.axhline(wX / wY, color=GREY, ls="--", lw=1.4, label=rf"Wage ratio $w_X/w_Y = {wX / wY:.2f}$")
ax.axhline(wX * (1 + tau) / wY, color=RED, lw=1.6, label=rf"With 25% transaction mark-up: $w_X(1+\tau)/w_Y = {wX * (1 + tau) / wY:.2f}$")
ax.set_xticks(range(len(vals))); ax.set_xticklabels(names, rotation=30, ha="right")
ax.set_ylim(0, 1.1); ax.set_ylabel(r"Relative productivity of X, $a_i^Y / a_i^X$")
ax.set_title("The chain of comparative advantage between X and Y")
ax.text(4.6, 1.0, "green: X sells even after transaction costs\norange: X competitive only without them\ngrey: X buys", fontsize=8)
ax.legend(loc="upper left", fontsize=8)
save(fig, "fig02-chain.png")

# ---------------- Section 9.8: Rybczynski (Figure 7), numbers of Section 8.4
print("9.8 Rybczynski")
def kink(K, L):
    # 2QA + 3QB = K ; 2QA + QB = L
    QB = (K - L) / 2; QA = (L - QB) / 2
    return QA, QB
k0, k1 = kink(3000, 2000), kink(3300, 2000)
say("before, after", f"{k0}, {k1}; dQA {100 * (k1[0] / k0[0] - 1):+.1f}%, dQB {100 * (k1[1] / k0[1] - 1):+.1f}%")
fig, ax = plt.subplots(figsize=(6.4, 5))
ax.plot([0, 750, 1000], [1000, 500, 0], color=C3, lw=2.5, label=r"Frontier before: $K = 3{,}000$")
ax.plot([0, 675, 1000], [1100, 650, 0], color=C1, lw=2.5, ls="--", label=r"Frontier after: $K = 3{,}300$ (+10%)")
qa = np.linspace(0, 1300, 10)
ax.plot(qa, 1250 - qa, color=GREY, lw=1, ls=":", label=r"Isovalue lines, $P_A/P_B = 1$")
ax.plot(qa, 1325 - qa, color=GREY, lw=1, ls=":")
ax.scatter([750], [500], color=C3, zorder=5); ax.annotate("(750, 500)", (750, 500), xytext=(770, 520), fontsize=9)
ax.scatter([675], [650], color=C1, zorder=5); ax.annotate("(675, 650)", (675, 650), xytext=(690, 680), fontsize=9)
ax.annotate("", xy=(675, 650), xytext=(750, 500), arrowprops=dict(arrowstyle="->", color="black"))
ax.text(60, 300, "B (capital-intensive) +30%\nA (labour-intensive) −10%\nat unchanged prices", fontsize=9)
ax.set_xlim(0, 1300); ax.set_ylim(0, 1300)
ax.set_xlabel(r"Output of A, $Q_A$"); ax.set_ylabel(r"Output of B, $Q_B$")
ax.set_title("Adding capital expands the capital-intensive product")
ax.legend(loc="upper right", fontsize=8)
save(fig, "fig07-rybczynski.png")

# ---------------- Section 11.5: own the base, rent the peak (Figure 8)
print("11.5 utilisation threshold")
F_eng, v_eng, p_rent, U = 6000, 0, 75, 140
ustar = F_eng / (p_rent - v_eng)
D = [520, 480, 450, 400, 380, 350, 300, 320, 380, 420, 460, 500]
say("u*", ustar); say("12 u*", 12 * ustar)
hk = []
for k in range(1, 5):
    h = sum(min(max(d - U * (k - 1), 0), U) for d in D)
    hk.append(h)
    say(f"k={k} h_k, saving", f"{h}, {h * (p_rent - v_eng) - 12 * F_eng}")
say("demand total, owned 3 cover, rented", f"{sum(D)}, {sum(hk[:3])}, {sum(D) - sum(hk[:3])}")
fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.3))
u = np.linspace(20, 140, 200)
a.plot(u, F_eng / u + v_eng, color=C1, lw=2, label=r"Employed: $F/u + v$")
a.axhline(p_rent, color=C2, lw=2, label=rf"Contracted: $p = £{p_rent}$ an hour")
a.scatter([ustar], [p_rent], color="black", zorder=5)
a.annotate(rf"$u^* = {ustar:.0f}$ hours a month", (ustar, p_rent), xytext=(ustar + 10, p_rent + 60), fontsize=9,
           arrowprops=dict(arrowstyle="->"))
a.set_ylim(0, 300); a.set_xlabel("Hours used per month, $u$"); a.set_ylabel("Cost per hour used (£)")
a.set_title("(a) Employing beats contracting above $u^*$"); a.legend(loc="upper right")
months = np.arange(12); bottom = np.zeros(12)
for k, col in zip(range(3), [C1, C1, C1]):
    layer = np.array([min(max(d - U * k, 0), U) for d in D])
    b.bar(months, layer, bottom=bottom, color=col, alpha=0.9 - 0.2 * k, width=0.7,
          label="Employed engineers (3)" if k == 0 else None)
    bottom += layer
b.bar(months, np.array(D) - bottom, bottom=bottom, color=C2, width=0.7, label="Contracted peak")
b.set_xticks(months); b.set_xticklabels(list("JFMAMJJASOND"))
b.set_ylabel("Engineering hours needed"); b.set_title("(b) Employ the base, contract the peak")
b.legend(loc="upper right")
save(fig, "fig08-own-or-rent.png")

# ---------------- Section 11.8: the binding resource
print("11.8 binding resource")
caps = {"engineers": (1200, 8), "technicians": (680, 4), "test rig": (320, 2)}
for k, (x, a_) in caps.items():
    say(k, f"{x}/{a_} = {x / a_:.0f} modules")
kappa = 800
say("lambda_E while engineers bind", kappa / 8)
say("10 more modules: value, contractor cost of 80 h at 75", f"{10 * kappa}, {80 * 75}")

# ---------------- Section 12.2: magnification
print("12.2 magnification")
w0_, r0_, w1_, r1_ = 20, 40, 180 / 7, 260 / 7
say("%dw, %dPA, %dr", f"{100 * (w1_ / w0_ - 1):.1f}, {100 * (140 / 120 - 1):.1f}, {100 * (r1_ / r0_ - 1):.1f}")
say("check: thetaLA dw + thetaKA dr", f"{(80 / 120) * 100 * (w1_ / w0_ - 1) + (40 / 120) * 100 * (r1_ / r0_ - 1):.2f}")
say("check B: ", f"{0.2 * 100 * (w1_ / w0_ - 1) + 0.8 * 100 * (r1_ / r0_ - 1):.2f}")

# ---------------- Section 13.5: scale and pooling
print("13.5 scale and pooling")
F_mod, v_mod = 60000, 700
for q in (200, 600, 1200):
    say(f"AC at {q}", F_mod / q + v_mod)
z, sig = 1.65, 40
say("buffer alone, pooled 4 total, share", f"{z * sig:.0f}, {z * sig * 2:.0f}, {z * sig * 2 / 4:.0f}")
say("share 1/sqrt(3)", f"{1 / math.sqrt(3):.3f}")

# ---------------- Section 13.7: learning (Figure 11)
print("13.7 learning")
rho = 0.9; bexp = math.log2(rho)
ncross = (6 / 8) ** (1 / bexp)
say("log2 rho", f"{bexp:.3f}"); say("n where 8 n^b = 6", f"{ncross:.2f}")
for n in (1, 2, 4, 8, 16):
    say(f"a({n})", f"{8 * n ** bexp:.2f}")
fig, ax = plt.subplots(figsize=(6.4, 4.6))
n = np.arange(1, 31)
ax.plot(n, 8 * n ** bexp, color=C1, lw=2, marker="o", ms=3, label=r"X: $a(n) = 8\,n^{\log_2 0.9}$")
ax.axhline(6, color=C2, lw=2, label="Y: 6 hours (hundreds already made)")
ax.scatter([ncross], [6], color="black", zorder=5)
ax.annotate(rf"X matches Y after about {ncross:.1f} modules", (ncross, 6), xytext=(10, 7.2), fontsize=9,
            arrowprops=dict(arrowstyle="->"))
ax.set_ylim(0, 9); ax.set_xlim(0, 30)
ax.set_xlabel("Cumulative modules made by X, $n$"); ax.set_ylabel("Engineering hours per module")
ax.set_title("Learning: comparative advantage is made, not given")
ax.legend(loc="lower left")
save(fig, "fig11-learning.png")

# ---------------- Section 13.8: negative emergence, the buffer (Figure 12)
print("13.8 buffer")
mu, cb, cd = 4.0, 1500.0, 9000.0
bstar = mu * math.log(cd / cb)
say("b*", f"{bstar:.2f} days"); say("expected cost passed on at b*", f"{cb * mu:.0f}")
say("total at b*", f"{cb * bstar + cb * mu:.0f}"); say("no buffer cost", f"{cd * mu:.0f}")
fig, ax = plt.subplots(figsize=(6.4, 4.6))
bb_ = np.linspace(0, 20, 300)
ax.plot(bb_, cb * bb_, color=C1, lw=1.5, label=r"Cost of the float, $c_b\,b$")
ax.plot(bb_, cd * mu * np.exp(-bb_ / mu), color=C2, lw=1.5, label=r"Delay passed on, $c_d\,\mu\,e^{-b/\mu}$")
ax.plot(bb_, cb * bb_ + cd * mu * np.exp(-bb_ / mu), color=C3, lw=2.5, label="Total expected cost")
ax.scatter([bstar], [cb * bstar + cb * mu], color="black", zorder=5)
ax.annotate(rf"$b^* = {bstar:.1f}$ days", (bstar, cb * bstar + cb * mu), xytext=(bstar + 2, 24000), fontsize=9,
            arrowprops=dict(arrowstyle="->"))
ax.set_xlabel("Float held between delivery and integration, $b$ (days)"); ax.set_ylabel("Expected cost per interface (£)")
ax.set_title("A buffer against delay passed across an interface")
ax.legend(loc="upper right")
save(fig, "fig12-delay-buffer.png")

# ---------------- Sections 13.11-13.12: the labour economy and the capital economy (Figure 13)
print("13.11 factor economies")
TAU = 0.25
def crf(i, N):
    return i / (1 - (1 + i) ** -N)
def decide(ratio):
    return "Sell" if ratio > 1 + TAU else ("Buy" if ratio < 1 / (1 + TAU) else "Make")
say("bands", f"sell above {1 + TAU:.2f}, buy below {1 / (1 + TAU):.2f}")
labour = [("Rig and panel technicians", 40, 60), ("Graduate engineers", 45, 62), ("Controls design engineers", 60, 70),
          ("Commissioning engineers", 62, 58), ("Chartered design-authority leads", 125, 92), ("Functional-safety assessors", 150, 95)]
lab_rows = []
for name, cx, cv in labour:
    r_ = cv / cx
    lo, hi = (cx * (1 + TAU), cv) if r_ > 1 + TAU else ((cv * (1 + TAU), cx) if r_ < 1 / (1 + TAU) else (None, None))
    lab_rows.append((name, r_))
    say(name, f"X {cx}, V {cv}, ratio {r_:.2f}, {decide(r_)}, interval {lo if lo is None else round(lo)}-{hi}")
iX, iV = 0.12, 0.07
capital = [("Commissioning kit and vans", 150000, 8, 5, 1600, 400), ("Controls test rig", 200000, 10, 10, 3600, 1000),
           ("EMC test chamber", 1200000, 15, 40, 150, 3000), ("CNC fabrication shop", 800000, 12, 25, 500, 4000)]
cap_rows = []
for name, K, N, o, hX, hV in capital:
    cX = K * crf(iX, N) / hX + o; cV = K * crf(iV, N) / hV + o
    cap_rows.append((name, cV / cX))
    say(name, f"CRF X {crf(iX, N):.4f}, V {crf(iV, N):.4f}; cX {cX:.1f}, cV {cV:.1f}, ratio {cV / cX:.2f}, {decide(cV / cX)}")
    cX7 = K * crf(iV, N) / hX + o
    say(f"  {name} if X borrowed at 7%", f"cX {cX7:.1f}, ratio {cV / cX7:.2f}, {decide(cV / cX7)}")
cap_rows.append(("Money (finance vs X's own)", iV / iX))
say("money ratio", f"{iV / iX:.2f}, {decide(iV / iX)}")
fig, (a, b) = plt.subplots(1, 2, figsize=(12, 4.8), sharey=True)
for ax, rows, title in [(a, lab_rows, "(a) The labour economy"), (b, cap_rows, "(b) The capital economy")]:
    names = [r_[0] for r_ in rows]; vals = [r_[1] for r_ in rows]
    cols = [C3 if v > 1 + TAU else (RED if v < 1 / (1 + TAU) else GREY) for v in vals]
    ax.bar(range(len(vals)), vals, color=cols, width=0.62)
    ax.axhline(1 + TAU, color=C3, ls="--", lw=1.2); ax.axhline(1 / (1 + TAU), color=RED, ls="--", lw=1.2)
    ax.set_yscale("log"); ax.set_ylim(0.05, 4)
    ax.set_xticks(range(len(vals))); ax.set_xticklabels(names, rotation=32, ha="right", fontsize=8)
    ax.set_title(title)
    for k, v in enumerate(vals):
        ax.text(k, v * 1.08, f"{v:.2f}", ha="center", fontsize=8)
a.set_ylabel("Partner's unit cost ÷ X's unit cost (log scale)")
b.text(2.5, 1.36, "sell above 1.25", fontsize=8, color=C3, ha="center")
b.text(2.5, 0.68, "buy below 0.80", fontsize=8, color=RED, ha="center")
b.text(2.5, 0.95, "make in between", fontsize=8, color=GREY, ha="center")
save(fig, "fig13-factor-economies.png")
# fixed-proportion link: engineers <-> rig (Section 11.8 numbers)
say("rig spare hours, modules, engineer hours it allows", f"{320 - 150 * 2}, {(320 - 150 * 2) / 2:.0f}, {(320 - 150 * 2) / 2 * 8:.0f}")

# ---------------- Section 14.9: the price of exclusivity (Figure 14)
print("14.9 exclusivity")
qA, Q, Qo = 200, 600, 400
P0, T, make = 820, 70, 1020
def Cex(phi):
    return qA * F_mod * (1 / (Q - phi * Qo) - 1 / Q)
say("AC non-exclusive, exclusive", f"{F_mod / Q + v_mod}, {F_mod / qA + v_mod}")
say("dP full exclusivity, C_excl", f"{Cex(1) / qA:.0f}, {Cex(1):.0f}  (= F Qr/Q = {F_mod * Qo / Q:.0f})")
say("buy base, make", f"{qA * (P0 + T)}, {qA * make}; make - buy = {qA * make - qA * (P0 + T)}")
say("exclusive price + T vs make", f"{F_mod / qA + v_mod + (P0 - (F_mod / Q + v_mod)) + T}, {make}")
Om0, Csep, cut = 30000, 6000, 0.8
def tot(phi, om0, extra=0):
    return Cex(phi) + om0 * (1 - phi) ** 2 + extra
phis = np.linspace(0, 1, 10001)
t_plain = tot(phis, Om0); i0 = t_plain.argmin()
t_sep = tot(phis, Om0 * (1 - cut), Csep); i1 = t_sep.argmin()
say("no separation: phi*, C, Omega, total", f"{phis[i0]:.3f}, {Cex(phis[i0]):.0f}, {Om0 * (1 - phis[i0]) ** 2:.0f}, {t_plain[i0]:.0f}")
say("separation: phi*, C, Omega, total", f"{phis[i1]:.3f}, {Cex(phis[i1]):.0f}, {Om0 * (1 - cut) * (1 - phis[i1]) ** 2:.0f}, {t_sep[i1]:.0f}")
say("price rise at phi*=0.5 per module", f"{Cex(0.5) / qA:.0f}; separation per module {Csep / qA:.0f}")
for lab, val in [("none", Om0), ("full excl", Cex(1)), ("half", tot(0.5, Om0)), ("separation", t_sep[i1])]:
    say(f"total buy cost {lab}", f"{qA * (P0 + T) + val:.0f} vs make {qA * make}")
say("pooled buffer share alone vs with 3", f"1 vs {1 / math.sqrt(3):.3f} (+{100 * (math.sqrt(3) - 1):.0f}%)")
fig, ax = plt.subplots(figsize=(7.2, 5))
ax.plot(phis, Cex(phis) / 1000, color=C1, lw=2, label=r"Scale given up, $C_{excl}(\phi)$")
ax.plot(phis, Om0 * (1 - phis) ** 2 / 1000, color=C2, lw=2, label=r"Expected leakage, $\Omega(\phi)$")
ax.plot(phis, t_plain / 1000, color=C3, lw=2.5, label="Total, restriction only")
ax.plot(phis, t_sep / 1000, color=C3, lw=2.5, ls="--", label="Total with a clean team (separation)")
ax.axhline((qA * make - qA * (P0 + T)) / 1000, color=RED, lw=1, ls=":")
ax.text(0.02, 41.5, "Dotted red line: above it, making A in-house\nis cheaper than buying it", fontsize=8, color=RED)
ax.scatter([phis[i0]], [t_plain[i0] / 1000], color=C3, zorder=5)
ax.annotate(rf"Best restriction: bar {phis[i0]:.0%} of other volume, £{t_plain[i0] / 1000:.1f}k", (phis[i0], t_plain[i0] / 1000),
            xytext=(0.35, 33), fontsize=8, arrowprops=dict(arrowstyle="->"))
ax.scatter([phis[i1]], [t_sep[i1] / 1000], color=C3, zorder=5, marker="s")
ax.annotate(rf"Clean team, no exclusivity: £{t_sep[i1] / 1000:.1f}k", (phis[i1], t_sep[i1] / 1000), xytext=(0.12, 4), fontsize=8,
            arrowprops=dict(arrowstyle="->"))
ax.set_xlim(0, 1); ax.set_ylim(0, 45)
ax.set_xlabel(r"Share of the supplier's other volume the buyer bars, $\phi$")
ax.set_ylabel("Cost to the buyer a year (£000)")
ax.set_title("Protecting information: scale given up against leakage avoided")
ax.legend(loc="upper center", fontsize=8)
save(fig, "fig14-exclusivity.png")

# ---------------- Section 14.11: incentive share
print("14.11 incentive share")
for s_ in (0.5, 1.0):
    e = (20 * s_) ** 2
    say(f"s={s_}: effort, saving, net", f"{e:.0f}, {40 * math.sqrt(e):.0f}, {40 * math.sqrt(e) - e:.0f}")

# ---------------- Section 15.4: duration and investment
print("15.4 duration")
i_ = 0.12
def annuity(N):
    return sum(1 / (1 + i_) ** t for t in range(1, N + 1))
for N in (1, 3, 5):
    say(f"N={N} annuity, PV portfolio 42k, PV X alone 14k", f"{annuity(N):.3f}, {42 * annuity(N):.1f}, {14 * annuity(N):.1f}")

# ---------------- Section 15.14: contract form propagates down the chain (Figure 17)
print("15.14 propagation")
hours = {"traditional": {"commercial": 120, "planning": 40, "claims": 60},
         "nec_c": {"commercial": 220, "planning": 110, "claims": 15}}
tot = {k: sum(v.values()) for k, v in hours.items()}
say("hours per 1m: traditional, NEC C, change", f"{tot['traditional']}, {tot['nec_c']}, {tot['nec_c'] - tot['traditional']}")
shares = [0.8, 0.4]                      # main contractor subcontracts 80%; tier 1 subcontracts 40%
vol = [1.0, shares[0], shares[0] * shares[1]]
mult = sum(vol)
say("contract volume per 1m of client spend by tier, multiplier", f"{vol}, {mult:.2f}")
say("extra hours per 1m client spend, all back-to-back", f"{(tot['nec_c'] - tot['traditional']) * mult:.0f}")
say("extra hours if tier 2 stays traditional", f"{(tot['nec_c'] - tot['traditional']) * (vol[0] + vol[1]):.0f}")
cap, turnover, margin = 4 * 140, 2.0, 80000
say("X needs: traditional, NEC C (h/month)", f"{tot['traditional'] * turnover:.0f}, {tot['nec_c'] * turnover:.0f}; capacity {cap}")
say("max NEC turnover, shadow price per hour", f"{cap / tot['nec_c']:.2f}m, {margin / tot['nec_c']:.0f}")
say("contribution lost a month at 2m", f"{(turnover - cap / tot['nec_c']) * margin:.0f}")
say("hire: 1 person 140h at 55/h costs, unlocks", f"{140 * 55}, {140 / tot['nec_c'] * margin:.0f}")
fig, (a, b) = plt.subplots(1, 2, figsize=(11.5, 4.5))
tiers = ["Main contractor", "Tier 1 (X)", "Tier 2 (Y)"]
x_ = np.arange(3); wdt = 0.36
a.bar(x_ - wdt / 2, [tot["traditional"] * v for v in vol], wdt, color=GREY, label="Traditional lump sum")
a.bar(x_ + wdt / 2, [tot["nec_c"] * v for v in vol], wdt, color=C1, label="NEC4 Option C, back-to-back")
a.set_xticks(x_); a.set_xticklabels(tiers)
a.set_ylabel("Contract-management hours per £1m of client spend")
a.set_title(f"(a) One client decision, repeated down the chain (×{mult:.2f})")
a.legend(loc="upper right")
t = np.linspace(0, 3, 100)
b.plot(t, tot["traditional"] * t, color=GREY, lw=2, label="Hours needed, traditional")
b.plot(t, tot["nec_c"] * t, color=C1, lw=2, label="Hours needed, NEC4 Option C")
b.axhline(cap, color=RED, lw=1.5, ls="--", label="X's commercial and planning hours (4 people)")
b.scatter([cap / tot["nec_c"]], [cap], color="black", zorder=5)
b.annotate(f"NEC work capped at £{cap / tot['nec_c']:.2f}m a month", (cap / tot["nec_c"], cap), xytext=(0.2, 820), fontsize=9,
           arrowprops=dict(arrowstyle="->"))
b.axvline(turnover, color=GREY, lw=1, ls=":")
b.set_xlabel("X's monthly turnover (£m)"); b.set_ylabel("Hours a month")
b.set_title("(b) Short run: the commercial team becomes the binding resource")
b.legend(loc="upper left", fontsize=8); b.set_ylim(0, 1100)
save(fig, "fig17-contract-propagation.png")
