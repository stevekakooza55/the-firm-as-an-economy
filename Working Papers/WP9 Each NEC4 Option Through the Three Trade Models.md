# Each NEC4 Option Through the Three Trade Models

### Part 8 of a series reading the NEC4 options through *Comparative Advantage Inside and Between Firms*

<!-- working-paper front matter: start -->

**The Firm as an Economy Working Papers, No. 9** · Version 1.0 · 30 November 2026

**Steve Kato William Kakooza**, Magnaris Consulting Ltd, United Kingdom · Contact: <stevekakooza55@gmail.com>

| | |
|---|---|
| **Keywords** | Ricardian model; specific factors; Heckscher-Ohlin; Stolper-Samuelson; Rybczynski; contract forms as price systems; NEC4; supply-chain networks |
| **JEL classification** | F11, D86, L14, L74, D24, G32 |
| **Cite as** | Kakooza, S. K. W. (2026). *Each NEC4 Option Through the Three Trade Models*. The Firm as an Economy Working Papers, No. 9, version 1.0. &lt;DOI or SSRN link, once posted&gt;. |
| **Licence** | © 2026 Steve Kato William Kakooza. Released under the Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International licence (CC BY-NC-ND 4.0): https://creativecommons.org/licenses/by-nc-nd/4.0/. You may share it with credit to the author, but not use it commercially or distribute changed versions without permission. |
| **Status** | Working paper, circulated for discussion and comment. Comments are welcome. |
| **Numbers** | Every numerical example is illustrative. None comes from a real project, client or employer. The scripts that reproduce every figure and number in the series are available at &lt;repository link&gt;. |

<!-- source: Economics - NEC4 Three Models.md; sha256 6e93fb4c9d773489dc9122e97ce65a3bb74aeffa97441ab5a61b0fbf0920d607 -->
<!-- working-paper front matter: end -->

---

## Abstract

Parts 1 to 7 read each NEC4 main option through the framework of the Economics paper as a whole: risk, incentives, money and information, the firm's economies, and propagation. This part reads every option separately through each of the paper's three trade models. Each model asks a different question of a contract form:

- **Ricardo** asks what the form *prices*, and so which comparative advantage it selects between firms and rewards over time.
- **Specific Factors** asks what happens in the **short run**, when each firm's equity, systems and people are fixed. Who holds the residual? Whose return is magnified? Where does the firm's mobile labour go?
- **Heckscher-Ohlin** asks what happens in the **long run**, when firms choose their factor mix. Which factors does each form use intensively? Which firms have a comparative advantage in which forms? What happens to factor returns when an industry's mix of forms shifts?

The three answers together explain **why each form forces a particular organisation** on every firm that signs it, and on the client.

**The foundation is one identity.** Every form divides each pound of the contractor's cost into a part the contractor keeps, $\eta$, and a part it passes to the client, $1 - \eta$. Options A and B set $\eta = 1$. Options C and D, at a 50% share and a 10% fee, set $\eta = 0.45$. Options E and F set $\eta = -0.10$. An hour that avoids £1 of cost earns the contractor $\eta$. An hour that *proves* £1 of cost earns it $1 - \eta$. **Below $\eta = 0.5$, the contract pays more for proving cost than for avoiding it.** That one fact shapes most of what follows.

**Findings.**

1. **Ricardo: the form decides which firm wins.** A firm paying £70 an hour that needs 6 hours a unit (£420) beats one paying £50 that needs 10 (£500) under Options A and B. In an Option E tender on rates and fee, the second firm wins, and the client pays 19% more. Under Option C a bidder can shade its target and win; it loses 55p of every pound it understates, and the client still pays 9.5% more. Over time, the supplier keeps $\eta$ of every productivity gain. A £100k investment that pays back in 3.0 years under Option A takes 8.9 years under Option C and never pays under Option E.
2. **Specific Factors: the form decides who is the residual claimant.** On the £10m reference contract, a 5% overrun cuts the contractor's margin by 45% under Option A, 20% under Option C, and *raises* it 5% under Option E. To keep its chance of failure to 2.3%, a contractor needs £420k of equity per £1m of Option A work, £43k under Option C, and none under D, E or F. In the short run a firm's commercial team is the binding resource. A team sized for £2m a month of Option A work can carry only £1.71m of Option C work, £1.40m under F and £1.39m under D, until it is rebuilt.
3. **Heckscher-Ohlin: each form is a product with a factor intensity.** Option A is eleven times as intensive in equity, relative to contract-management hours, as Option C. Firms therefore have a comparative advantage in forms that is set by their endowment: their equity relative to the risk of their work, and their cost of money. Applied to the 15 firms of Part 7, this reproduces every form the Part 7 re-design chose, and only 4 of the 15 were already on theirs. A rise of 10% in the price of Option C work raises the return to contract-management labour by 15% and lowers the return to risk capital by 3% (Stolper-Samuelson). Adding 25% to a firm's equity doubles its capacity for Option A work and slightly shrinks its Option C work (Rybczynski).
4. **In a network, every firm faces two price systems.** One comes from the contract above it, and the others from the contracts below. The incentive to control any firm's cost is shared along the chain by the product of the pass-throughs, and the shares always sum to £1. Stack Option E on Option E, and only the client has a reason to control the cost of the firm at the bottom.

---

## Contents

1. [Why three models](#1-why-three-models)
2. [The form as a price system](#2-the-form-as-a-price-system)
3. [Ricardo: what the form selects and rewards](#3-ricardo-what-the-form-selects-and-rewards)
4. [Specific Factors: the short run inside each firm](#4-specific-factors-the-short-run-inside-each-firm)
5. [Heckscher-Ohlin: the long run, and the industry](#5-heckscher-ohlin-the-long-run-and-the-industry)
6. [Option by option](#6-option-by-option)
7. [In a network: two price systems for every firm](#7-in-a-network-two-price-systems-for-every-firm)
8. [The organisation each form forces](#8-the-organisation-each-form-forces)
9. [Limits](#9-limits)

**Figures.** M1. The price system of each form (Section 2) · M2. Ricardo: selection and the investment test (Section 3) · M3. Specific Factors: the residual claimant and the organisation each form demands (Section 4) · M4. Factor intensity (Section 5) · M5. Comparative advantage in forms (Section 5) · M6. Rybczynski and Stolper-Samuelson (Section 5). The figures and every number in this part come from `make_three_models.py` in the `economics-nec-figures` folder. Its inputs are the series' own: the 10% fee and 50% share of Parts 3 to 5, the £10m reference contract of Parts 1 to 6, the hours by function of Parts 5 and 7, and the 15 firms of Part 7. All inputs are illustrative.

---

## 1. Why three models

The Economics paper treats the three trade models as **nested layers, not rivals** (Paper §1.3, §5.8):

| Model | What is fixed | What moves | What it explains | Horizon |
|---|---|---|---|---|
| Ricardo | Productivity $a$ and the wage $w$ | Output, between firms | Who should do the work: the firm with the lower $w \times a$ relative to the price (Paper §2–3, §7.5) | Selection and specialisation |
| Specific Factors | Each firm's capital, systems and specialist people | Mobile labour, within the firm | Who gains and loses inside a firm when a price changes, and where labour goes (Paper §4, §4.7) | Short run: months to a year |
| Heckscher-Ohlin | Nothing: firms choose their factor mix | All factors | Which firms specialise in what, by endowment and intensity; what happens to factor returns (Paper §8–12) | Long run: years |

A contract form is a **price system**. It fixes what the contractor is paid for each thing it does. So each model can be applied to it directly:

- Ricardo reads the form as a **relative price** between firms, and asks whom it favours.
- Specific Factors reads it as a **price shock to a fixed organisation**, and asks who absorbs it.
- Heckscher-Ohlin reads it as a **product with a factor intensity**, and asks which endowments it suits and what it does to factor markets.

---

## 2. The form as a price system

**Option C, derived.** The contractor is paid the Price for Work Done to Date, which is its Defined Cost $D$ plus the Fee, $(1 + f)D$. At the end it receives its share $s$ of the difference between the total of the Prices $T$ (the target) and the Price for Work Done to Date. Its payment and margin are

$$
P = (1 + f)D + s\big(T - (1 + f)D\big) \qquad M = P - D = fD + s\big(T - (1 + f)D\big)
$$

Differentiating with respect to $D$ gives the share of a £1 change in cost the contractor keeps,

$$
\boxed{\eta \equiv -\frac{\partial M}{\partial D} = s(1 + f) - f}
$$

and the share it passes to the client, $\partial P/\partial D = (1 - s)(1 + f) = 1 - \eta$. With $s = 0.5$ and $f = 0.10$, $\eta = 0.45$. This is the effective share of Part 3. A compensation event that moves the target by £1 earns the contractor $\partial M/\partial T = s$.

**The other options.** The same steps give:

- **Option A.** $P$ is the Prices for completed activities, changed only by compensation events. So $\partial P/\partial D = 0$ and $\eta = 1$, and a compensation event worth £1 earns £1.
- **Option B.** $P$ is rates times quantities. The unit-cost deviation is kept ($\eta = 1$), proving £1 of extra quantity earns £1, and compensation events earn £1.
- **Option D.** As C, but the target is remeasured: proving £1 of quantity moves $T$ by £1 and earns $s$.
- **Option E.** $P = (1 + f)D$, so $\eta = -f$. Every pound of cost proved earns $1 + f$, and compensation events change nothing the contractor is paid.
- **Option F.** The management contractor is paid the Defined Cost of the packages plus its Fee, so on every pound it buys, $\eta = -f$.

| Option | $\eta$: kept of £1 of cost | Reduce cost (own or bought) | Prove cost (Defined Cost) | Prove quantity (remeasurement) | Recover change (compensation events) | Client: control the cost |
|---|---:|---:|---:|---:|---:|---:|
| A | 1.00 | 1.00 | 0 | 0 | 1.00 | 0 |
| B | 1.00 | 1.00 | 0 | 1.00 | 1.00 | 0 (but 1 on quantity) |
| C | 0.45 | 0.45 | 0.55 | 0 | 0.50 | 0.55 |
| D | 0.45 | 0.45 | 0.55 | 0.50 | 0.50 | 0.55 |
| E | −0.10 | −0.10 | 1.10 | 0 | 0 | 1.10 |
| F | −0.10 | −0.10 | 1.10 | 0 | 0 | 1.10 |

![Figure M1: the price system](../economics-nec-figures/figM1-price-system.png)

*Figure M1. What £1 of each activity earns the contractor under each option, and the client's price of controlling the contractor's cost. Blue is positive, red negative.*

**The identity.** For every form,

$$
\boxed{\underbrace{\eta}_{\text{contractor keeps}} + \underbrace{(1 - \eta)}_{\text{client bears}} = 1}
$$

Every form pays someone in full for every pound of cost. It only chooses **who**. Under A the contractor is the residual claimant. Under E and F the client is, and holds more than all of it, because the fee rises with cost.

**The consequence.** An hour that avoids £1 of cost earns the contractor $\eta$. Under the cost-based forms, an hour that proves £1 of cost earns it $1 - \eta$. The two are equal at $\eta = 0.5$, a nominal share of $(0.5 + f)/(1 + f) = 0.545$. So:

> **Below $\eta = 0.5$, the contract pays the contractor more for proving cost than for avoiding it.** A "50/50" share with a 10% fee is already below that line. Disallowed Cost and audit (Part 3 §4) exist to stop the second activity paying.

These prices are the inputs to all three models.

---

## 3. Ricardo: what the form selects and rewards

### 3.1 What the tender tests

The Ricardian rule (Paper §3.1) is that the firm with the lower **unit labour cost**, $w \times a$, should do the work. Wages matter only relative to productivity. Take two bidders:

- **Firm H:** pays £70 an hour and needs 6 hours a unit, so $w \times a = £420$.
- **Firm L:** pays £50 an hour and needs 10, so $w \times a = £500$.

H is the Ricardian low-cost producer. Whether the tender finds it depends on the form.

| Form | What the bid contains | Who wins | Client's cost per unit |
|---|---|---|---:|
| A (6% margin) | A price, so $w \times a$ | H, at £445 against £530 | £445 |
| B (5% on rates) | Rates, each one $w \times a$ per unit | H, at £441 against £525 | £441 |
| C, honest targets | A target, $w \times a \times (1 + f)$ | H, at £462 against £550 | £462 |
| C, L shades its target to £462 | A claim about $a$ that L does not keep in full | L, if the tie goes its way | £506 (+9.5%) |
| E, tender on rates and fee | $w$ and $f$ only: nothing about $a$ | L, because £50 < £70 | £550 (+19.0%) |

**Why.** Under Options A and B the bid *is* $w \times a$, and the bidder keeps all of any error. Under Option C the target is a **claim** about $a$. A bidder that understates its cost by £1 loses $s(1 + f) = 55$p of it: L's margin falls from £50 a unit to £6. So shading is costly but possible. Under Option E the tender contains no claim about $a$ at all. It compares wages and fees, which is the mistake Paper §3 warns against: **comparing wages instead of unit costs**.

> **A form selects on productivity only to the extent that the bid contains a claim about productivity, and the bidder keeps the consequences of it.**

That is why Option E tenders in practice add quality scores, productivity records and key performance indicators. They are trying to put $a$ back into a selection the form has taken it out of.

### 3.2 What productivity earns: comparative advantage is made

Comparative advantage is made, not given (Paper §13.7). A supplier invests to lower $a$ only if its share of the saving pays for the investment. Paper §15.4 used a £100k investment in templates and test automation that saves £42k a year across a portfolio. The supplier keeps $\eta$ of that saving:

| Option | Supplier's share of £42k a year | Present value at 12%, 3 years | 5 years | Pays back after |
|---|---:|---:|---:|---|
| A ($\eta = 1$) | £42.0k | £100.9k | £151.4k | **3.0 years** |
| C ($\eta = 0.45$) | £18.9k | £45.4k | £68.1k | **8.9 years** |
| E ($\eta = -0.10$) | −£4.2k | −£10.1k | −£15.1k | **Never**: the saving cuts its fee |

![Figure M2: Ricardo](../economics-nec-figures/figM2-ricardo.png)

*Figure M2. (a) The client's cost per unit when each form's tender chooses between H and L. (b) The present value of the supplier's share of a productivity saving, against the £100k it costs.*

> **The form decides who builds the next round of comparative advantage.** Under A and B the contractor does, and keeps it. Under C it does so slowly. Under E it does not do so at all: if the client wants the productivity, it must fund the investment itself, or share the gain on it separately.

### 3.3 What the form adds to every boundary

The chain of comparative advantage (Paper §7.5) says an activity crosses a firm's boundary only if the cost advantage of the firm across it exceeds the transaction mark-up $\tau$. Contract administration is part of $\tau$. Valuing both parties' hours at £55 (Parts 5 and 7):

| Option | Contractor's hours per £1m | Client's hours per £1m | $\tau$ |
|---|---:|---:|---:|
| A | 295 | 60 | 1.95% |
| B | 310 | 110 | 2.31% |
| C | 345 | 130 | 2.61% |
| D | 425 | 110 | 2.94% |
| E | 330 | 150 | 2.64% |
| F | 420 | 140 | 3.08% |

Moving a package from Option A to Option C raises $\tau$ by 0.66 points. A subcontractor whose cost advantage lies between 1.95% and 2.61% is worth using under A and not under C. **Heavier forms push work towards fewer, larger packages, and towards doing it in-house**: they move every firm's vertical boundary inwards.

### 3.4 What each form rewards a firm for being good at

Putting 3.1 to 3.3 together, each form rewards a different comparative advantage. Over time, firms that win under it are the firms that are good at that:

| Option | The comparative advantage it rewards | The firm it selects |
|---|---|---|
| A | Producing a defined scope cheaply, and pricing it accurately in advance | The low-$w \times a$ producer with a strong estimating function |
| B | Producing each unit cheaply, and measuring | The low-cost producer of each item |
| C, D | Reducing cost jointly with the client, and recording it | A producer that can also run an open book |
| E | Supplying resource quickly | The firm with available people at low rates, whatever their productivity |
| F | Coordinating and buying | A manager, not a producer, if coordination is rewarded at all (Section 6) |

---

## 4. Specific Factors: the short run inside each firm

In the short run each firm's equity, systems and specialist people are fixed. Mobile labour, chiefly commercial, planning and supervisory staff, can move between functions. The Specific Factors model (Paper §4) then says two things. A price change moves the return to the **fixed** factor by more than the price itself. And mobile labour moves until the value of its marginal product is equal everywhere.

### 4.1 The residual claimant, and magnification

The contractor's fixed factors (its equity, plant and know-how) earn the residual: the margin $R = P - D$. From Section 2, $\Delta R = -\eta\,\Delta D$, so

$$
\boxed{\frac{\Delta R}{R} = -\eta \cdot \frac{D}{R} \cdot \frac{\Delta D}{D}}
$$

On the reference contract, $D/R = 9$. That is the Specific Factors magnification of Paper §4.7: **a small change in cost is a large change in the return to the fixed factor**, scaled by $\eta$.

| Option | A 5% overrun moves the margin by | Retained standard deviation | Risk premium (equity £5m) | Equity needed per £1m for a 2.3% chance of failure |
|---|---:|---:|---:|---:|
| A | −45% | £1,350k | £182k | £420k |
| B (half the overrun is quantity) | −22% | £955k | £91k | £282k |
| C | −20% | £608k | £37k | £43k |
| D | −10% | £430k | £18k | 0 |
| E, F | **+5%** | £135k | £2k | 0 |

The equity column uses Part 7's rule: a firm fails when its loss exceeds its margin plus half its equity. Holding the chance of a 2-standard-deviation loss to 2.3% then needs equity of $2(2\,\text{sd} - mV)$.

**Who absorbs the shock is who must organise for it.** Under Option A, the contractor's equity is the shock absorber. It must hold capital against it, price it, and control the cost that drives it. Under Options E and F, the **client's budget** is the shock absorber. The client must hold the contingency and do the controlling, and the contractor's return actually *rises* with overruns.

### 4.2 Where mobile labour goes

The prices of Section 2 are the value of an hour's output in each function. Paper §4.4 says the internal labour market moves staff until the value of the marginal hour is equal across functions. So the form decides **which functions the firm's commercial team is moved into**:

- **Option A:** change recovery and cost reduction both pay £1, and proving cost pays nothing. The team goes to compensation-event quotations, estimating and value engineering.
- **Option B:** the same, plus measurement, which now pays £1 per pound proved.
- **Option C:** proving cost (55p) pays more than reducing it (45p) or recovering change (50p). Cost recording takes a large share of the team.
- **Option E:** only proving cost pays. The team becomes a timesheet and cost-records function. Commercial argument over change is worth nothing.

Paper §15.14 showed this in hours. Take Firm X, whose team is sized exactly for £2m a month of Option A work: 590 hours a month. Using the hours per £1m of Parts 5 and 7:

| All its work moves to | Hours needed a month | Functions that move | Work the same team can carry | Value of one more hour |
|---|---:|---|---:|---:|
| A | 590 | (none) | £2.00m | |
| B | 620 | commercial −80, planning −60, claims +10, measurement +160 | £1.90m | £258 |
| C | 690 | commercial −80, cost records +180 | £1.71m | £232 |
| D | 850 | commercial −80, measurement +160, cost records +180 | £1.39m | £188 |
| E | 660 | commercial −180, planning −40, claims −10, cost records +300 | £1.79m | £242 |
| F | 840 | planning −20, claims −30, cost records +300 | £1.40m | £190 |

The value of one more hour is the 8% contribution on £1m divided by the hours £1m needs, the binding-resource shadow price of Paper §11.8. It is between £188 and £258 against a cost of £55. **The team that was right for Option A becomes the binding resource under every other form**, and it binds in a different function each time.

![Figure M3: Specific Factors](../economics-nec-figures/figM3-specific-factors.png)

*Figure M3. (a) The contractor's margin against a cost overrun. The slope is $-\eta D/R$: Option A magnifies cost into margin nine times; Options E and F reverse the sign. (b) The organisation each form demands: contract-management hours per £1m by function for the contractor, and the client's own hours above them.*

### 4.3 Which factors each form makes specific

A form also creates **new** specific factors: people and systems whose value depends on that form.

| Option | Factors that become specific to the form |
|---|---|
| A | Estimators and planners who price activities (the Activity Schedule tied to the programme, clause 31.4); risk capital; production methods tuned to a fixed scope |
| B | Measurement surveyors and the method of measurement (clauses 60.4 to 60.7); quantity records |
| C, D | Cost coding to the Schedule of Cost Components; open-book accountants; people named in the contract; joint teams with the client |
| E | Timesheet and cost-record systems; a reputation for availability |
| F | Procurement and package managers; interface coordinators; the packaging plan |
| All | Planners for the Accepted Programme (clauses 31 and 32); early-warning practice (clause 15); compensation-event quotation within the time limits (clauses 60 to 66) |

### 4.4 Who gains and loses when a firm changes form

Paper §4.7: when a price changes, the factor specific to the activity whose price rises gains by **more** than the price change, and the factor specific to the other loses. Moving a firm's work from Option A to Option E raises the price of cost recording from 0 to 1.10 and cuts the price of change recovery from 1 to 0. Its cost accountants and timesheet systems gain. Its estimators, compensation-event specialists and risk capital lose, and their loss is magnified. The equity the firm held against Option A risk is now idle, so its value inside the firm falls towards zero until the firm uses it elsewhere.

These are short-run effects. Section 5 shows what lasts.

---

## 5. Heckscher-Ohlin: the long run, and the industry

In the long run firms choose their factor mix. They raise or return equity, borrow, hire and train. A contract form is then a **product with a factor intensity**, and Heckscher-Ohlin asks which firms have a comparative advantage in producing it.

### 5.1 The factor intensity of each form

Three factors, per £1m of a year's work on the reference contract ($\sigma = 15\%$):

| Option | Equity at risk | Working capital, from the payment lag | Contract-management hours (contractor) | Equity per 1,000 hours |
|---|---:|---:|---:|---:|
| A | £420k | £173k | 295 | £1,424k |
| B | £282k | £115k | 310 | £909k |
| C | £43k | £19k | 345 | £125k |
| D | 0 | £19k | 425 | 0 |
| E | 0 | £19k | 330 | 0 |
| F | 0 | £19k | 420 | 0 |

Working capital is the months of cost the contractor carries before it is paid (Part 7): 2.25 under Option A, whose activities are paid only on completion, 1.5 under Option B and a quarter of a month under the cost-based forms.

![Figure M4: factor intensity](../economics-nec-figures/figM4-factor-intensity.png)

*Figure M4. What each form uses per £1m of work: equity at risk, working capital and contract-management hours.*

> **Options A and B are intensive in capital: equity and working capital. Options C, D, E and F are intensive in contract-management labour.** Option A uses eleven times as much equity per contract-management hour as Option C.

### 5.2 Comparative advantage in forms

Heckscher-Ohlin (Paper §9.6–9.7): a firm has a comparative advantage in the product that uses intensively the factor it has in abundance. A contractor's relevant endowments are:

- **Its risk-bearing capacity.** In the series' cost model, equity and uncertainty enter the cost per pound of work only through $z = \text{equity}/(\sigma^2 \times \text{own work})$. A firm with a high $z$ is abundant in risk capital *relative to the risk of its work*.
- **Its cost of money**, $i$, which prices working capital.
- **Its scale**, because open-book systems carry a fixed cost (£30k a contract in Part 7).

Contract-management labour is bought in one market at about £55 an hour, so it is the factor whose price is the same for all.

Applying Part 7's cost model firm by firm gives each firm's **comparative advantage in forms**:

![Figure M5: comparative advantage in forms](../economics-nec-figures/figM5-comparative-advantage-map.png)

*Figure M5. The cheapest form for a firm, given its endowment. (a) Measurable work, where Option B is available, at a 15% cost of money: the choice turns on the quantity share $q$ and on $z$. (b) Work that cannot be measured: the choice turns on $z$ and the cost of money. Each Part 7 firm is plotted at its own endowment, coloured by its form as designed, with an arrow to its cheapest form. Hatched areas are near-ties. Piling and drainage sit just across a boundary from their own cheapest form, at near-ties of 0.13% and 0.11% of their work, because their size and cost of money differ from the map's.*

**What the maps say.**

- **Option A is the comparative advantage of firms with cheap money and deep equity, or of very small packages.** On a £3m package of unmeasurable work at $\sigma = 12\%$, A is cheapest only where money costs 8% or less *and* equity is at least 67% of the work (44% at 6%). For a £1m package, the fixed cost of an open book moves the boundary far to the left (the dashed line): that is why the test agency stays on A.
- **Option B is the comparative advantage of measurable work whose risk is mostly quantity**: it hands the quantity risk to the client and keeps the unit-cost risk, which a firm with moderate $z$ can carry.
- **Option C, with the share set from the firm's own $z$, is the comparative advantage of everyone else**, from M&E ($z = 13$) to the steel frame ($z = 66$). Its share falls with $z$: towards 0.2 for labour-only gangs ($z = 1.9$), where in practice Option E with key performance indicators delivers the same economics (Part 7 §12).
- **Option E is not the cheapest anywhere on these maps.** Its case is speed and an unknown scope (Parts 4 and 6), which these maps hold fixed.

**Applied to Part 7's 15 firms**, the model reproduces every form the Part 7 re-design chose, firm by firm. Only 4 of the 15 were on their comparative-advantage form as designed. The worst mismatch was earthworks: an equity-poor firm ($z = 11$, money at 15%) on the most equity-intensive form, with quantity risk it could not control. It lost 4.21% of its work in economic cost, and in Part 7 it had an 11.6% chance of failing.

> **In Heckscher-Ohlin terms, a mismatched form is trade against comparative advantage.** Giving Option A to a firm with little equity and dear money asks the firm scarcest in risk capital to supply it.

### 5.3 Factor content: risk allocation is trade in factors

Paper §10.10 reads trade as trade in the factors embodied in goods. A contract form trades factor services between client and contractor alongside the work:

- **Under Option A** the client *buys* the contractor's risk capital and working capital with the work. Both are priced into the bid.
- **Under Options C, D and E** the client *supplies* its own: its budget absorbs the risk, and it pays as cost is incurred.

So the principle of Paper §14.3, risk to the party that bears it at least cost, **is Heckscher-Ohlin's prediction**: each party should export the factor in which it is abundant. A public client with a large balance sheet and money at 4% is abundant in risk capital and money. A tier-2 firm with money at 15% to 18% is not. Part 7's finding that risk and finance settled in the smallest firms is the network trading against comparative advantage.

### 5.4 Rybczynski: a firm's equity decides which forms it can sign

Paper §9.8: at given prices, adding a factor expands the product that uses it intensively by **more** than the factor added, and shrinks the other. Take a firm with £2m of equity and 12,000 commercial hours a year, working on Options A and C, with the intensities of 5.1. With both factors fully used, it carries £1.32m of Option A work and £33.7m of Option C work a year.

| Change | Option A work | Option C work |
|---|---:|---:|
| +25% equity | £2.62m (**+99%**) | £32.5m (−3%) |
| +25% commercial hours | £0.34m (−74%) | £43.2m (**+28%**) |

![Figure M6: Rybczynski and Stolper-Samuelson](../economics-nec-figures/figM6-rybczynski-stolper.png)

*Figure M6. (a) A firm's equity and commercial hours as two constraints: adding equity moves the firm towards fixed-price work by far more than the equity added. (b) Across the industry, a rise in the price of Option C work raises the return to contract-management labour by more than the price, and lowers the return to risk capital.*

> **A firm's capital structure is a decision about which forms it can sign.** A firm that retains profit as equity is buying the capacity to take on fixed-price work. A firm that grows its commercial team instead is buying capacity in target and cost-reimbursable work.

### 5.5 Stolper-Samuelson: what a shift in the industry's mix of forms does to factor returns

Treat each form's contract services as produced by contract-management labour, at £55 an hour, and capital (equity at risk plus working capital) at 12% a year. Contract-management labour is then 19% of the factor cost of Option A services and 72% of Option C's. If clients' demand moves towards target contracts and raises the price of Option C work by 10%, with Option A's unchanged, the zero-profit conditions $\hat p_j = \theta_{Lj}\hat w + \theta_{Kj}\hat r$ give:

- the return to contract-management labour rises by **15%**, more than the 10% price rise;
- the return to risk capital falls by **3%**.

That is the magnification of Paper §12.2 at industry scale. It is the premium NEC-experienced commercial managers and cost engineers earn when clients move to target forms (Paper §15.14), and the falling reward for holding equity against fixed-price risk. **An industry that moves to cost-based forms decapitalises**: its firms need, and are paid for, less equity. That is efficient while the forms stay cost-based. It leaves the industry unable to take fixed-price risk if clients swing back, and that is a long-run consequence of the choice of form.

---

## 6. Option by option

Each option below is read through the three models, followed by the organisation it forces on the contractor and on the client.

### 6.1 Option A: priced contract with activity schedule

- **Ricardo.** The bid is $w \times a$, and the contractor keeps all of every error ($\eta = 1$). Selection is on unit cost and estimating skill. Every productivity gain is the contractor's, so it builds comparative advantage fastest (3.0-year payback).
- **Specific Factors.** The contractor's equity is the residual claimant, magnified nine times. Mobile staff go to compensation events, estimating and value engineering. Proving cost earns nothing.
- **Heckscher-Ohlin.** The most capital-intensive form: £420k of equity and £173k of working capital per £1m. It is the comparative advantage of firms with deep equity and cheap money, or very small packages.
- **The organisation it forces.**
  - On the **contractor**: a strong estimating function; productivity investment (standardisation, reuse, tooling); tight cost control; a commercial team built around change and compensation events; a balance sheet that can carry the risk.
  - On the **client**: a light team (60 hours per £1m), focused on the scope, the Accepted Programme and assessing compensation events. It does not need to see the contractor's costs.

### 6.2 Option B: priced contract with bill of quantities

- **Ricardo.** Each rate is $w \times a$ per unit, so selection is on unit cost. The relative prices between items (the rates) invite unbalanced bidding (Part 2): the Ricardian comparison is made item by item.
- **Specific Factors.** The contractor keeps unit-cost risk but passes quantity risk up. A mixed overrun moves its margin about half as much as under A. Measurement now earns £1 per pound proved, so measurement surveyors join the commercial team.
- **Heckscher-Ohlin.** Capital-intensive, but less so than A (£282k of equity, £115k of working capital). It is the comparative advantage of firms doing measurable work whose risk is mostly quantity.
- **The organisation it forces.**
  - On the **contractor**: a production organisation like A's, plus measurement and quantity records. It is rewarded for productivity per unit, not for controlling quantity.
  - On the **client**: it holds quantity risk, so it needs design control and its own measurement (110 hours per £1m). Where the client is remeasured above but the contractor sublets on A below, the contractor is paid for quantities it does not pay for (Section 7).

### 6.3 Option C: target contract with activity schedule

- **Ricardo.** The target is a claim about $a$, kept at 55p in the pound. Selection is on unit cost, weakened by the share. Productivity investment pays slowly (8.9 years at $\eta = 0.45$).
- **Specific Factors.** The residual is shared: the margin moves 20% for a 5% overrun. Proving cost earns more than avoiding it, so cost recording takes the largest single move of staff (+180 hours a month in Firm X). Audit and Disallowed Cost are needed to keep that from becoming padding.
- **Heckscher-Ohlin.** Labour-intensive: £43k of equity but 345 contractor hours per £1m. It is the comparative advantage of firms with moderate equity relative to risk, which is most of the industry. The best share rises with the firm's $z$.
- **The organisation it forces.**
  - On the **contractor**: open-book cost systems coded to the Schedule of Cost Components; joint planning and value engineering with the client; teams organised around shared outcomes; productivity investment that is moderate and often joint.
  - On the **client**: the client now holds 55p of every pound, so it needs cost engineers and auditors (130 hours per £1m) and a role in value engineering. Its intelligent client function (Paper §15.11) grows.

### 6.4 Option D: target contract with bill of quantities

- **Ricardo.** As C, item by item. The target follows the quantities, so selection is on unit rates, weakened by the share.
- **Specific Factors.** The residual is shared on unit cost only. The margin moves 10% for a 5% mixed overrun, the least of the priced and target forms. Staff move into both measurement and cost recording.
- **Heckscher-Ohlin.** The most labour-intensive form for the contractor (425 hours per £1m) and the least equity-intensive of the target forms. It is the comparative advantage of small and medium firms on measurable, uncertain work.
- **The organisation it forces.**
  - On the **contractor**: measurement *and* open book: the largest commercial organisation per pound of work.
  - On the **client**: quantity control and cost audit together.

### 6.5 Option E: cost reimbursable contract

- **Ricardo.** The tender contains no claim about $a$, so it selects on wages and fee. The lower-productivity firm can win (the client pays 19% more in the example). Productivity investment never pays the contractor.
- **Specific Factors.** The client is the residual claimant, and the contractor's margin *rises* with cost. The contractor's mobile staff go to timesheets and cost records (+300 hours a month in Firm X). Commercial argument over change is worth nothing to it.
- **Heckscher-Ohlin.** No equity at risk and minimal working capital: the least capital-intensive form. It is the comparative advantage of firms with almost no equity, or of any firm where the scope is unknown.
- **The organisation it forces.**
  - On the **contractor**: an organisation built for **availability and utilisation**: resource pools, rates, timesheet control and keeping people chargeable. Production management can thin out, because productivity is not priced.
  - On the **client**: the client must do the managing the contractor is no longer paid to do. That means cost control, productivity monitoring, audit and its own planners (150 hours per £1m). Key performance indicators and a fixed fee put back some of the incentive the form removes.

### 6.6 Option F: management contract

- **Ricardo.** The manager's product is coordination and buying. With a percentage fee on package cost, buying well earns it −10p in the pound, and so does coordinating well, because disruption raises package cost (Part 5). The comparative advantage the client wants is not priced unless it adds client-led buying and key performance indicators.
- **Specific Factors.** The client is the residual claimant on every package. The manager's mobile staff go to package administration and cost records (+300 hours a month). Its production capability is not used, and decays.
- **Heckscher-Ohlin.** Labour-intensive and capital-light (420 manager hours per £1m, no equity at risk). It is the comparative advantage of firms abundant in management labour and short of production capacity.
- **The organisation it forces.**
  - On the **manager**: procurement, package management and interface coordination. It is hollowed out as a producer.
  - On the **client**: the heaviest intelligent client function (140 hours per £1m of senior judgement, Part 5). It chooses the packaging and each package's form, and bears interface cost.
  - On the **trade contractors**: each signs its own form, and Sections 4 and 5 apply to each one.

---

## 7. In a network: two price systems for every firm

In a supply chain, each firm faces **two price systems**: the form above it sets its revenue, and the forms below it set its costs. Its organisation is forced by both.

**The control incentive composes along the chain.** A £1 change in a subcontractor's cost is split three ways:

- the subcontractor keeps $\eta_{sub}$;
- the firm above keeps $(1 - \eta_{sub})\,\eta_{up}$;
- the client bears $(1 - \eta_{sub})(1 - \eta_{up})$.

The three always sum to £1. Each party's share is its price for controlling that cost. Under Options A and B nothing is passed up from below, so $1 - \eta = 0$ for the subcontract:

| Form above / form below | Subcontractor keeps | Firm in the middle keeps | Client bears |
|---|---:|---:|---:|
| C above, A below | 1.00 | 0 | 0 |
| C above, C below | 0.45 | 0.25 | 0.30 |
| C above, E below | −0.10 | 0.50 | 0.60 |
| A above, C below | 0.45 | 0.55 | 0 |
| A above, E below | −0.10 | **1.10** | 0 |
| E above, E below | −0.10 | −0.11 | **1.21** |

Three patterns follow.

1. **A fixed price anywhere in the chain is where the incentive concentrates.** Under "A above, E below", the firm in the middle bears more than the whole of its subcontractor's cost, so it must build audit and supervision of that firm. Under "C above, A below", nobody above the subcontractor has any reason to see its costs. That is Part 7's finding that open books do not compose.
2. **Stacked cost-based forms leave only the client with a reason to control cost.** Under "E above, E below", the firm in the middle *gains* 11p from every pound its subcontractor overspends.
3. **Quantity follows the same arithmetic.** A firm remeasured above (B) that lets work on a fixed price below (A) earns £1 for every pound of extra quantity it proves upward and pays nothing more downward. It is forced to organise measurement upward but not downward, and it gains from the overrun. That is Part 7's £0.9m windfall, and the reason it called the mismatch deadweight.

**Each firm's organisation is therefore an emergent property of the network** (Paper §13.8, §15.15). A tier-1 firm on Option C above and Option E below must run an open book upward *and* audit its subcontractors downward. A tier-1 firm on Option A above and Option A below needs neither.

---

## 8. The organisation each form forces

| | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| **Residual claimant** ($\eta$) | Contractor (1) | Contractor on unit cost (1) | Shared (0.45) | Shared on unit cost (0.45) | Client (−0.10) | Client, on every package (−0.10) |
| **Ricardo: selected for** | Unit cost and estimating | Unit rates | Unit cost, weakened | Unit rates, weakened | Wage and fee | Coordination, if priced |
| **Ricardo: productivity investment** | Fast (3.0 years) | Fast | Slow (8.9 years) | Slow | Never | Never |
| **SF: margin moves on a 5% overrun** | −45% | −22% | −20% | −10% | +5% | +5% |
| **SF: commercial team moves into** | Change, estimating | Change, measurement | Cost records | Cost records, measurement | Cost records, timesheets | Package administration |
| **H-O: intensive in** | Equity, working capital | Equity, working capital | Contract-management labour | Contract-management labour | Contract-management labour | Management labour |
| **H-O: comparative advantage of** | Deep equity, cheap money, small packages | Measurable, quantity-driven work | Most firms, share set by $z$ | Small firms on measurable, uncertain work | Thin equity, or unknown scope | Firms abundant in management |
| **Contractor builds** | Estimating, productivity, cost control, equity | As A, plus measurement | Open book, joint teams | Open book plus measurement | Resource pools, utilisation | Procurement, interfaces |
| **Client builds** | Scope and change control (60 h) | Design and quantity control (110 h) | Cost engineering, audit (130 h) | Quantity control and audit (110 h) | Cost and productivity control (150 h) | Senior coordination (140 h) |

The table is the answer to the question this part began with. **A firm signing a form is not choosing only a risk allocation. It is accepting a price system.** In the short run, that price system tells the firm where to move its people and who absorbs its shocks. In the long run, it tells the firm what factor mix to build and what kind of firm to become. Across an industry, it tells the factor markets which skills and how much capital to reward. And because the client holds whatever the contractor does not, the client is reorganised by the same price system, as its mirror image.

---

## 9. Limits

- **Every input is illustrative**, as in Parts 1 to 7. The hours by function, equity, costs of money and the two bidders are chosen to show mechanisms.
- **The share is fixed at 0.5 in Sections 2 to 4.** With the share chosen from each firm's own economics, $\eta$ varies by firm (Part 6), and so does everything that depends on it. The map of Section 5.2 uses the chosen share.
- **The Heckscher-Ohlin results treat contract services as produced at constant returns from two factors.** In reality open-book systems carry fixed costs (included in the maps) and risk can be pooled across a portfolio (Paper §13.5), which makes equity go further for large firms.
- **Secondary options change the prices.** X1 (price adjustment for inflation) removes factor-price risk under A and B. X20 (key performance indicators) and X6 (bonus for early completion) put prices on outcomes that the main option leaves unpriced. Each moves a cell of Figure M1, and so moves the organisation.
- **Culture, reputation and repeated dealing** temper all of this (Paper §14.15, §15.17). The models describe a strong tendency, not a mechanical rule.

---

## References

- *Comparative Advantage Inside and Between Firms* (Working Paper No. 1), especially Sections 2–4, 4.7, 7.5, 9.6–9.8, 10.10, 11.8, 12.2, 13.7, 14.3 and 15.3–15.15.
- Parts 1 to 7 of this series: Working Paper No. 2, Working Paper No. 3, Working Paper No. 4, Working Paper No. 5, Working Paper No. 6, Working Paper No. 7, Working Paper No. 8.
- Jones, R. W. (1965). "The Structure of Simple General Equilibrium Models." *Journal of Political Economy* 73(6), 557–572.
- Krugman, P. R., Obstfeld, M. and Melitz, M. J. *International Economics: Theory and Policy*, Chapters 3–5. Pearson.
- Rybczynski, T. M. (1955). "Factor Endowment and Relative Commodity Prices." *Economica* 22(88), 336–341.
- Stolper, W. F. and Samuelson, P. A. (1941). "Protection and Real Wages." *Review of Economic Studies* 9(1), 58–73.
- NEC4 Engineering and Construction Contract and Engineering and Construction Subcontract (2017, with amendments). London: Thomas Telford.
