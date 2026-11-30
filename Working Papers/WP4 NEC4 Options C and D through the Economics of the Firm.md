# NEC4 Options C and D through the Economics of the Firm

### Part 3 of a series reading each NEC4 main option clause by clause through *Comparative Advantage Inside and Between Firms*

<!-- working-paper front matter: start -->

**The Firm as an Economy Working Papers, No. 4** · Version 1.0 · 30 November 2026

**Steve Kato William Kakooza**, Magnaris Consulting Ltd, United Kingdom · Contact: <stevekakooza55@gmail.com>

| | |
|---|---|
| **Keywords** | NEC4; construction contracts; contract choice; risk allocation; incentive contracts; working capital; supply chains; theory of the firm; Options C and D; target cost; pain/gain share |
| **JEL classification** | D86, D81, L14, L74, H57, G32 |
| **Cite as** | Kakooza, S. K. W. (2026). *NEC4 Options C and D through the Economics of the Firm*. The Firm as an Economy Working Papers, No. 4, version 1.0. &lt;DOI or SSRN link, once posted&gt;. |
| **Licence** | © 2026 Steve Kato William Kakooza. Released under the Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International licence (CC BY-NC-ND 4.0): https://creativecommons.org/licenses/by-nc-nd/4.0/. You may share it with credit to the author, but not use it commercially or distribute changed versions without permission. |
| **Status** | Working paper, circulated for discussion and comment. Comments are welcome. |
| **Numbers** | Every numerical example is illustrative. None comes from a real project, client or employer. The scripts that reproduce every figure and number in the series are available at &lt;repository link&gt;. |

<!-- source: Economics - NEC4 Options C and D.md; sha256 571a9b70e696dc3aea12b64bc7fbece30cbdb13fe8c7074715cba47236227a33 -->
<!-- working-paper front matter: end -->

---

## Abstract

Parts 1 and 2 showed that Options A and B fix the contractor's share of every pound saved or lost at 1. That is efficient when the contractor is large relative to its risk, and costly when it is not: Part 1 found the best share for uncertain work lies between about 0.2 and 0.6. **Options C and D, the target contracts, make the share a choice.** The contractor is paid its Defined Cost plus the Fee as the work proceeds, on an open book. At the end it shares the difference between that total and the target (the Total of the Prices) at percentages written into the contract. Option C sets the target with an Activity Schedule. Option D sets it with a bill of quantities and remeasures it, so quantity risk leaves the target exactly as in Option B.

Choosing the share has five economic consequences:

1. **The fee erodes the share.** Because the Fee is a percentage of Defined Cost, a contractor with nominal share $s$ actually bears $s(1 + f) - f$ of each true pound of cost: 45% at a "50/50" share with a 10% fee. Below a share of about 9%, it *gains* from extra cost.
2. **Share bands trade risk for incentive.** A banded share (25% below 90% of target, 50% between 90% and 110%, 20% above) cuts the contractor's risk premium from £182k under Option A, and £37k under a flat 50%, to £17k. But the average effective share falls to 0.30.
3. **The open book moves finance to the client and information to the client.** Working capital falls from £202k to £22k at the contractor's 12%, but the client now finances at 4%. The client learns the contractor's costs, its factor content and its productivity. The contractor loses the information protection that Option A gave it.
4. **Monitoring becomes a factor of production.** Defined Cost must be recorded to the Schedule of Cost Components, and audited against Disallowed Cost. Contract administration rises to about 475 hours per £1m for both parties together under Option C, against 355 under Option A.
5. **The contractor's know-how can reach the design.** Clause 20.3 asks it to advise on the practical implications of the design, so the interactions between design and construction that Option B left across a firm boundary can be captured.

**Comparing all four options on the same reference contract:**

- **On uncertain work, Option D with the best share is the cheapest arrangement:** £429k for a main contractor, against £580k under Option A.
- **For a small contractor on uncertain work, Option A costs £1,309k**, against £519k to £540k for the target options.
- **On well-defined work the options are close.** Option C's apparent lead there comes from finance, which Option A can match with X14 or shorter activities.

Passed down the chain, Option C replaces dear finance with dearer administration. The chain's cost falls from £756k to about £644k–£666k once the client's own extra audit and finance are included.

---

## Contents

1. [Purpose and method](#1-purpose-and-method)
2. [What Options C and D are: the clauses that make them](#2-what-options-c-and-d-are-the-clauses-that-make-them)
3. [Risk: a shared exposure](#3-risk-a-shared-exposure)
4. [Incentives: the effective share, padding and Disallowed Cost](#4-incentives-the-effective-share-padding-and-disallowed-cost)
5. [Share bands: designing the payoff](#5-share-bands-designing-the-payoff)
6. [Option D: a target that is remeasured](#6-option-d-a-target-that-is-remeasured)
7. [All four options compared](#7-all-four-options-compared)
8. [Money, information and the design boundary](#8-money-information-and-the-design-boundary)
9. [The contractor's economies](#9-the-contractors-economies)
10. [The client's economies](#10-the-clients-economies)
11. [Propagation: down the chain and across the industry](#11-propagation-down-the-chain-and-across-the-industry)
12. [Clause register](#12-clause-register)
13. [Design rules, tests and what comes next](#13-design-rules-tests-and-what-comes-next)

[Notation](#notation) · [References](#references)

**Figures.** C1. The share and the fee (Sections 4 and 5) · C2. All four options compared (Section 7) · C3. Propagation down the chain (Section 11). The figures and every number in this paper come from `make_option_cd.py` in the `economics-nec-figures` folder. All inputs are illustrative.

---

## 1. Purpose and method

The same five questions as Parts 1 and 2:

1. **Risk.** Which parts of the unit cost does the option put on the contractor, and is that the party that bears each at lower cost?
2. **Incentives.** What share of each pound saved or lost does the contractor keep, and what effort does that buy?
3. **Money and information.** When is the contractor paid, who therefore finances the work, and what does each party learn about the other's costs?
4. **The firms' economies.** What does the option do to each firm's labour, capital, money and arrangement economies?
5. **Propagation.** What happens when the option is passed down the chain, in the short and the long run?

The same reference contract (£10m price, £9m of cost, 12 months; a contractor at 12% and a public client at 4%), the same firm X, and the same three-tier chain. "The Paper" is Working Paper No. 1; Parts 1 and 2 are Working Paper No. 2 and Working Paper No. 3.

What is new is that **the share is a design variable**. Part 1 §6 derived the best share, $s^* = 1/(1 + \gamma k\sigma^2)$, and showed that Options A and B fix it at the corner $s = 1$. Options C and D let the parties choose it. This part asks what that choice costs and what it buys.

---

## 2. What Options C and D are: the clauses that make them

| Clause or definition | What it does | C | D |
|---|---|:-:|:-:|
| **The Prices; the Total of the Prices** | The target. In Option C, the lump sums on the Activity Schedule; in Option D, the bill rates times quantities, plus lump sums. | ✓ | ✓ |
| **The Price for Work Done to Date** | The Defined Cost the Project Manager forecasts the contractor will have paid before the next assessment date, plus the Fee. The contractor is paid as cost is incurred. | ✓ | ✓ |
| **Defined Cost and the Schedule of Cost Components** | What counts as cost: people, equipment, plant and materials, subcontractors, charges, manufacture and fabrication, design, insurance. Recorded and paid on an open book. | ✓ | ✓ |
| **Disallowed Cost** | Cost the contractor is not paid. It includes cost not justified by its accounts and records, cost that should not have been paid, the cost of correcting Defects after Completion, the cost of correcting Defects caused by not complying with a constraint in the Scope, and other listed items. | ✓ | ✓ |
| **The Fee** | The fee percentage applied to Defined Cost. | ✓ | ✓ |
| **The Contractor's share** | The difference between the Total of the Prices and the Price for Work Done to Date is shared at the share percentages, across the share ranges in the Contract Data. It is assessed provisionally at Completion and finally after the Defects Certificate. | ✓ | ✓ |
| **Clause 20.3** | The contractor advises the Project Manager on the practical implications of the design of the works and on subcontracting arrangements. | ✓ | ✓ |
| **Clause 20.4** | The contractor prepares forecasts of the total Defined Cost for the whole of the works, at the intervals in the Contract Data. | ✓ | ✓ |
| **Clause 26** | The contractor submits the proposed subcontract documents for each subcontract for acceptance, unless the Project Manager agrees otherwise. | ✓ | ✓ |
| **Clause 31.4** | Activities on the Activity Schedule are related to operations on the programme. | ✓ | |
| **Clause 52** | The contractor keeps accounts and records of Defined Cost, and allows the Project Manager to inspect them. | ✓ | ✓ |
| **Clauses 55.1 and 60.4 to 60.7** | The bill is not Scope; quantity changes that change the unit cost, bill mistakes and inconsistencies are compensation events (Part 2 §2). | | ✓ |
| **Clauses 60 to 66** | Compensation events change the *target*, assessed on forecast Defined Cost plus the Fee. Forecasts are not revised (clause 66.3). | ✓ | ✓ |

**Secondary options that matter most here.** X20 (key performance indicators), X12 (multiparty collaboration), X22 (early contractor involvement, used with Options C and E), and X1 (price adjustment for inflation), which adjusts the target.

---

## 3. Risk: a shared exposure

**The payoff.** Let $T$ be the target (the Total of the Prices) and $PWDD = D\,(1 + f)$ the Price for Work Done to Date, where $D$ is Defined Cost and $f$ the fee percentage. With a flat share $s$, the contractor receives its PWDD plus its share of the difference:

$$
R = PWDD + s\,(T - PWDD)
$$

So a pound of overrun against the target costs the contractor $s$, and the client $1 - s$.

**The allocation.**

| Risk | Option A | Option B | Option C | Option D |
|---|---|---|---|---|
| Quantities | Contractor | Client | Shared at $s$ | Client (target remeasured) |
| Unit cost (productivity, factor prices) | Contractor | Contractor | Shared at $s$ | Shared at $s$ |
| Change, physical conditions, weather, the client's delays | Client | Client | Client (the target moves) | Client (the target moves) |
| Finance of work in progress | Contractor | Contractor | **Client** | **Client** |
| Information about costs | Kept by the contractor | Kept by the contractor | **Shared** | **Shared** |

**Against the Paper's principle** (Paper §14.3: each risk to the party that controls it, or bears it, at the lower cost). The contractor controls productivity, so it should keep *some* of the cost risk, enough to buy effort. A large client bears risk almost for free. The target options let the risk be split in proportion to these two facts, which neither A nor B can do. Paying as cost is incurred also moves finance to the party with the cheaper money.

---

## 4. Incentives: the effective share, padding and Disallowed Cost

**The effective share.** The contractor's profit is its revenue minus its true cost:

$$
\pi = (1 - s)(1 + f)\,D + s\,T - D
$$

One more true pound of Defined Cost changes that profit by $(1 - s)(1 + f) - 1$. So the share of each true pound the contractor actually bears is

$$
\boxed{s_{\text{eff}} = 1 - (1 - s)(1 + f) = s\,(1 + f) - f}
$$

**Derivation.** A pound of extra cost raises PWDD by $(1 + f)$. The contractor gets $(1 - s)$ of PWDD back through payment net of the share, so it recovers $(1 - s)(1 + f)$ and bears the rest.

| Nominal share $s$ | 0 | 0.25 | 0.50 | 0.75 | 1 |
|---|---:|---:|---:|---:|---:|
| Effective share at a 10% fee | **−0.10** | 0.175 | **0.45** | 0.725 | 1.00 |

**Two results follow.**

- **"50/50" is really 45/55.** The fee pays the contractor 10p on every pound it spends, which offsets part of its share of the overrun.
- **Below a share of $f/(1 + f) \approx 9\%$, the contractor gains from extra cost.** That is the cost-plus-percentage problem, and it is why Option E (where $s = 0$) needs other controls (Part 4).

The effort condition of Paper §14.11 now uses the effective share: $s_{\text{eff}}\,\partial\Delta C/\partial e = g'(e)$, so effort is $e = s_{\text{eff}}/k$.

![Figure C1: the share and the fee](../economics-nec-figures/figC1-share.png)

*Figure C1. (a) The contractor's profit against outturn cost under Option A, a flat 50% share, and a banded share. A target contract flattens the contractor's exposure, and the bands flatten it further at the extremes. (b) The fee erodes the share: the effective share is $s(1 + f) - f$, which falls below zero for shares under about 9%.*

**Padding.** Under an open book, the contractor gains from booking to the contract costs that belong elsewhere: other projects, head office, or more resource than the work needed. If a padded pound is caught and disallowed with probability $\pi$, the contractor's expected gain per padded pound is

$$
\boxed{(1 - s)(1 + f)(1 - \pi)}
$$

At a 50% share, a 10% fee and a one-in-two chance of being caught, that is **27.5p per pound**. The incentive to pad is never zero unless the audit is certain. That is why Options C and D need **Disallowed Cost** and **inspection of accounts and records (clause 52)**. They are not bureaucracy; they are the enforcement that the open book requires. The client's audit capability is a factor of production these options create (Section 10).

**Disallowed Cost also restores part of the quality incentive.** Under cost reimbursement, correcting defective work would simply be paid. Disallowed Cost excludes the cost of correcting Defects after Completion, and Defects caused by not following constraints in the Scope. So poor quality comes back out of the contractor's pocket. That is the multitask problem of Paper §15.7, partly answered inside the payment mechanism.

**Target creep.** The target moves with every compensation event. A compensation event assessed generously raises the target, and the contractor gains $s$ times the inflation through its share without any effort. Under Options C and D, the accuracy of compensation-event assessment is therefore an incentive matter, not only a price matter.

---

## 5. Share bands: designing the payoff

The share need not be flat. NEC4 lets the parties set different share percentages in different share ranges, defined by the ratio of PWDD to the target. That shapes the contractor's payoff (Figure C1a). Taking the reference contract with uncertain work ($\sigma$ = 15% of cost) and a main contractor ($\gamma = 0.2$), simulated over 400,000 outturns:

| Arrangement | Spread of the contractor's profit | Risk premium | Average effective share |
|---|---:|---:|---:|
| Option A (share 1) | £1,348k | £182k | 1.00 |
| Option C, flat 50% | £606k | £37k | 0.45 |
| Option C, banded: 25% below 90%, 50% between 90% and 110%, 20% above 110% | £411k | **£17k** | **0.30** |

**What the bands do.**

- **The reduced share above 110% caps the contractor's downside.** That is where most of the risk premium comes from, because the premium rises with the square of the exposure.
- **The reduced share below 90% limits windfalls** where the target was set too high.
- **The price is a weaker incentive** across the whole range: an average effective share of 0.30 instead of 0.45.

**The design rule.** Set the core band's share near the best effective share, $s^* = 1/(1 + \gamma k\sigma^2)$, converted to a nominal share by $s = (s^* + f)/(1 + f)$. Set the outer bands to cap the contractor's exposure where its risk premium would otherwise explode. For the main contractor on uncertain work, the best nominal share is **0.62**; for a small contractor, **0.29**.

---

## 6. Option D: a target that is remeasured

Option D is Option C with a bill of quantities. The target is the bill rates times the *final* quantities, so quantity risk leaves the target. The contractor's share then applies only to unit-cost variation, $\sigma_u$, exactly as the risk split of Part 2 §3. Three consequences follow.

1. **A higher best share.** With less risk in the target, the best effective share is $s_u^* = 1/(1 + \gamma k\sigma_u^2)$. For the main contractor on uncertain work that is a nominal share of **0.81** under D, against 0.62 under C. For a small contractor, **0.48** against 0.29.
2. **Less to gain from loading rates.** A loaded rate raises the target only through the remeasured quantities, and the contractor gains only its effective share of that rise. The £22.5k from loading under Option B (Part 2 §5) becomes **£10.1k** under Option D with a 50% share.
3. **The design must be measurable.** As in Option B, the client designs and measures (Part 2 §8, §10), but clause 20.3 still brings the contractor's advice on the design back in.

**Option D is Option B's risk split with Option C's chosen share.** It suits a client-designed job with uncertain quantities *and* uncertain unit costs.

---

## 7. All four options compared

**The measure.** For each option, the economic cost of the arrangement is the sum of three parts:

- **lost effort and risk premium**: the joint surplus lost against full effort with no risk, $\tfrac{1}{2k} - \big(e - \tfrac{k e^2}{2} - \tfrac{1}{2}\gamma s_{\text{eff}}^2\sigma^2\big)$ with $e = s_{\text{eff}}/k$;
- **contract administration** by both parties, at £55 an hour: 355 hours per £1m under A, 420 under B, 475 under C, 535 under D;
- **finance of work in progress** by both parties: the contractor at 12% on its lag, and the client at 4% on what it pays earlier than under Option A.

| Option | Main contractor, uncertain work | Small contractor, uncertain work | Main contractor, well-defined work |
|---|---:|---:|---:|
| A | £580k | **£1,309k** | £418k |
| B | £454k | £717k | £401k |
| C, 50% | £456k | £604k | £423k |
| C, best share | £449k | £540k | **£362k** |
| D, 50% | £466k | £519k | £455k |
| D, best share | **£429k** | **£519k** | £389k |

![Figure C2: all four options compared](../economics-nec-figures/figC2-options-compared.png)

*Figure C2. The economic cost of each arrangement, split into lost effort and risk premium, administration, and finance. On uncertain work, risk dominates and the target options win, by a wide margin for small contractors. On well-defined work, risk is small and the options are separated mainly by administration and finance.*

**What the comparison says.**

- **On uncertain work, Option D with the best share is cheapest,** because it removes quantity risk *and* chooses the share on what remains. For a small contractor, Option A costs more than twice as much as any target option.
- **A 50/50 share is not automatically right.** For the main contractor on uncertain work, the best share saves little against 50% (£449k against £456k). On well-defined work, a 50% share is clearly worse than a share near 1 (£423k against £362k).
- **On well-defined work, Option C's lead is mostly finance.** If Option A is let with half-month activities, or with an X14 advance payment, its finance falls to £158k and its total to about **£372k**, against Option C's £362k. The two are then within £10k, and Option A needs no open book. **Option A remains a sound choice for well-defined work, provided the finance is designed properly** (Part 1 §5).
- **Administration is the price of choosing the share.** The target options' extra administration (£66k to £99k on this contract) must be bought back by lower risk premiums, which happens only where the work is uncertain or the contractor small.

---

## 8. Money, information and the design boundary

**Money.** Under Options C and D the contractor is paid the Defined Cost it is forecast to have paid before the next assessment date. Its lag falls to about a week. Its work in progress falls to £0.19m, financed for **£22k** a year, against £202k under Option A. The finance moves to the client, at 4%. That is the efficient allocation by Paper §14.3. It also lowers the **money barrier to entry**: a firm with dear money and a thin balance sheet can take on target work that it could not finance under Option A. The contractor's share is settled late, provisionally at Completion and finally after the Defects Certificate, so its gain (or pain) is itself deferred money.

**Information.** The open book reverses Option A's information position (Part 1 §8):

- **The client learns** the contractor's Defined Cost by component of the Schedule of Cost Components. That is the factor content of the work (Paper §10.10): how much is people, equipment, materials and subcontract. The client can benchmark, estimate future work, and see the contractor's productivity.
- **The contractor loses its information protection** (Paper §14.9). Its cost structure, which is the source of its comparative advantage (Paper §7.2), becomes visible to the client, and through the client's future estimates and targets, indirectly to the market.
- **The selection effect.** Contractors whose advantage is *secret low cost* prefer Option A, where they keep it. Contractors whose advantage is *capability*, such as solving uncertain problems, managing risk or collaborating, are not hurt by the open book. So the choice of option partly selects which kind of contractor bids.
- **Convergence of rates.** Across many open-book contracts, clients see many contractors' costs, and targets are set from them. Defined Cost rates are driven towards each other, in the way factor-price equalisation predicts (Paper §12.8). Advantages that rest on productivity and learning survive this; advantages that rest on opaque pricing do not.

**The design boundary.** Clause 20.3 asks the contractor to advise on the practical implications of the design. With a share in any saving, it has a reason to. So the interactions between design and construction, the $I_{ij}$ of Paper §13.8 that Option B left across a firm boundary (Part 2 §8), can be captured. X22 (early contractor involvement) extends this to the design stage itself. **The target options are the NEC's main route to emergence between design and construction.**

---

## 9. The contractor's economies

**Level 1: the firm economy.** The contractor optimises against its target, its Fee and its share. The binding resources change:

- **At tender, the target and the Fee are priced.** Estimating still matters, but a target set too low now costs only $s$ of each pound of overrun, not all of it.
- **During the work, cost recording and forecasting bind:** Defined Cost to the Schedule of Cost Components, and forecasts under clause 20.4.
- **Throughout, commercial capacity binds:** compensation events now move the target, so their accuracy is part of the share.

Illustrative contract-management hours per £1m:

| Hours per £1m | Option A | Option B | Option C | Option D |
|---|---:|---:|---:|---:|
| Contractor | 295 | 310 | 345 | 375 |
| Client | 60 | 110 | 130 | 160 |

Firm X's four commercial and planning staff can administer **£1.62m** a month of Option C work. While they bind, each hour is worth **£232** at the margin (Paper §15.14).

**The labour economy.**

| Labour | Mobile or specific under C and D | What the option asks of it |
|---|---|---|
| Cost engineers and cost accountants | **Specific to the open-book method**: they know the Schedule of Cost Components and the Disallowed Cost rules | Record Defined Cost; defend it against disallowance; reconcile it with payments |
| Commercial managers | Mobile | Compensation events, which now move the target |
| Planners | Mobile | The programme; under C, its link to the Activity Schedule |
| Design-facing engineers | Mobile | Advice on the design (clause 20.3), and in early contractor involvement, part of the design |
| Site teams | As before | Productivity, now rewarded at $s_{\text{eff}}$ rather than 1 |

**The capital economy.**

- **Open-book cost systems are specific capital.** Cost coding to the Schedule of Cost Components, timesheet and plant-recording systems, and audit trails. Once built, they make the next target contract cheaper to run, which is learning in the Paper's sense (§13.7).
- **Productivity investment now returns only $s_{\text{eff}}$ of its saving** to the contractor. The rest goes to the client. The duration test of Paper §15.4 becomes $\sum_t s_{\text{eff}}\,m_t/(1 + i)^t > I$. So the contractor underinvests unless the investment is **shared**, which is why Paper §15.3 found investment under target contracts "moderate and often joint". A client that wants such investment should offer to co-fund it.
- **Money binds much less** than under Option A (Section 8).

**The arrangement level.** The open book and the shared share make joint working rational. Typical arrangements are co-located teams, joint risk registers (with early warnings, clause 15), shared forecasts (clause 20.4) and, under X12, multiparty collaboration. The organisation comes to mirror the **shared targets**, not the activities (Option A) or the bill (Option B).

**Coherence checks** (Paper §13.12):

| Link | The check |
|---|---|
| Cost records ↔ Disallowed Cost | Every Defined Cost is recorded so that it can be justified; the risk of disallowance is managed, not discovered at audit |
| Share ↔ fee ↔ effort | The effective share, $s(1 + f) - f$, is high enough to buy the effort the target assumes |
| Productivity investment ↔ share | Investments are tested at $s_{\text{eff}}$, or co-funded by the client |
| Compensation events ↔ target | Assessments are accurate, because the target, and so the share, rides on them |
| Advice on design ↔ design authority | Clause 20.3 advice has a route into the design, and someone with authority to act on it |

---

## 10. The client's economies

**What the target options make the client do:**

- **Audit.** It must inspect accounts and records, and apply Disallowed Cost. This is the enforcement that keeps padding in check (Section 4), and a capability the client must keep.
- **Assess compensation events accurately**, because they move the target.
- **Engage with the contractor's forecasts** (clause 20.4) and its advice on the design (clause 20.3).
- **Accept subcontracts** (clause 26). The client gains a say over the form and terms of the contracts below, which matters for propagation (Section 11).
- **Bear $1 - s$ of the cost risk.** For a large client that is cheap, but it must be budgeted.
- **Finance work in progress** at its own cost of money.

**What the client gains:**

- the cost knowledge of the open book. For a client that procures repeatedly, it is the strongest learning of any option (Paper §13.7).
- the contractor's know-how in the design (Section 8).
- lower risk premiums on uncertain work.

**Its binding resource** is no longer the Scope or the bill alone. It is the **commercial and audit capability** to run an open book well: about 130 hours per £1m under C and 160 under D, against 60 under Option A.

---

## 11. Propagation: down the chain and across the industry

**Down the chain.** Under a main contract on Option C, the contractor's payments to its subcontractors are part of its Defined Cost. So the client's open book does not by itself open the subcontractors' books. Each subcontract can be let on any option, and clause 26 gives the client a say in which. Three designs for the same chain (with cost uncertainty of 10% of the work each tier performs):

| Design of the chain | Risk premium and lost effort | Contractors' working-capital finance | Contractors' administration | Total |
|---|---:|---:|---:|---:|
| All Option A | £113k | £300k | £344k | **£756k** |
| All Option C, 50% back-to-back | £107k | £58k | £402k | **£567k** |
| Option C, with the best share at each tier (0.98, 0.81, 0.83) | £84k | £58k | £402k | **£545k** |

These totals cover the contractors only. Under Option C the client adds about **£38.5k** of extra audit and administration and about **£60k** of finance at 4%. Including those, the chain costs about **£666k** with 50% shares and **£644k** with the best shares, against £756k under Option A. The figure for Option A is the £413k of Part 1 §11 plus the contractors' administration, so that all options are compared like for like.

![Figure C3: propagation down the chain](../economics-nec-figures/figC3-propagation.png)

*Figure C3. Down the chain, target contracts replace dear finance with dearer administration. The saving comes mainly from finance moving to the party with cheaper money, and from shares that let each tier bear only the risk it can.*

**Lost effort at each tier.** The share each tier faces is its own effective share. Lost effort is measured as $(1 - s_{\text{eff}})^2/2k$ per £9m of work, scaled to the work the tier performs. With the best share at each tier, every tier carries close to the right amount of risk, and the chain gains about £22k over 50% shares.

**The short run.** Open-book capability binds: cost engineers who know the Schedule of Cost Components, and client auditors. Where clients move quickly to target contracts, those people's shadow prices jump (Paper §11.8, §15.14).

**The long run, across the industry.**

- **Stolper-Samuelson (Paper §12.2).** Target-contract work is intensive in cost engineering, forecasting, collaboration and trust. As clients adopt it, the returns to those skills rise by more than the change in the price of the work that uses them. The returns to pure estimating, and to hidden pricing, fall.
- **Lower barriers from money.** Because the client finances work in progress, firms with thin balance sheets can grow under target contracts in a way Option A blocks (Part 1 §11). The industry's structure becomes less concentrated in firms with strong balance sheets.
- **Convergence of costs.** Open books across many contracts push Defined Cost rates towards each other (Section 8). Firms compete on productivity, learning and capability rather than on opaque prices. That is factor-price equalisation (Paper §12.8) through information.
- **Relational capital.** Repeated target contracts build trust between the same clients and contractors. That trust is a specific asset (Paper §13.3) that lowers the cost of the next open-book contract, and also makes switching partners costly.

---

## 12. Clause register

| Clause | Economic function | Sub-economy it acts on | How it propagates |
|---|---|---|---|
| The Prices (target) | The reference against which the share is measured | Firm economy | Each tier's target nests in the one above when back-to-back |
| Price for Work Done to Date: Defined Cost forecast to be paid, plus the Fee | Pays as cost is incurred: finance moves to the client | Money | Shorter lags wherever target subcontracts are used |
| Defined Cost and the Schedule of Cost Components | Defines cost; makes the factor content visible | Information; labour (cost engineers) | Payments to subcontractors are Defined Cost; their books stay closed unless their subcontracts are also target contracts |
| Disallowed Cost | Enforcement against padding; restores part of the quality incentive | Labour (client audit); firm economy | Each tier can disallow below it under a target subcontract |
| The Fee | Margin on cost; erodes the share to $s(1 + f) - f$ | Firm economy | The same erosion at each tier |
| The Contractor's share: percentages and ranges | Chooses the share; the bands shape the risk premium | Firm economy; money (settled late) | Shares can be set tier by tier to each tier's best share |
| 20.3 Advice on the design and on subcontracting | Brings construction know-how into the design | Arrangement level (emergence) | Subcontractors' advice can flow up the same way |
| 20.4 Forecasts of total Defined Cost | Shares information about the outturn as it develops | Information; labour | Forecasts aggregate up the chain |
| 26 Acceptance of subcontract documents | Gives the client a say in the forms below it | Firm economy | The client can shape propagation directly |
| 31.4 (Option C) | Links the Activity Schedule (the target) to the programme | Labour (planners) | As in Option A |
| 52 Accounts and records | Makes the open book auditable | Information; capital (cost systems) | Repeated in every target subcontract |
| 55.1 and 60.4 to 60.7 (Option D) | Remeasures the target; quantity risk to the client | Firm economy; labour (measurement) | As in Option B |
| 60 to 66 Compensation events | Move the target: accuracy matters for incentives | Firm economy | Target creep can travel up the chain |
| X1, X12, X20, X22 | Index the target; multiparty working; measures beyond cost; early contractor involvement | Arrangement level; labour | Shape collaboration across the tiers |

---

## 13. Design rules, tests and what comes next

**For clients choosing between the options.**

1. **Use a target option where the work is uncertain or the contractor is small relative to the risk.** That is where the risk premium under A or B outweighs the extra administration (Section 7).
2. **Prefer Option D to Option C where you design and can measure.** It removes quantity risk from the target and allows a higher share (Section 6).
3. **Set the share from the economics, not by habit.** Convert the best effective share to a nominal share with $s = (s^* + f)/(1 + f)$. Remember that "50/50" means a 45% effective share at a 10% fee.
4. **Use bands to cap the contractor's downside** where uncertainty is large, and accept the weaker average incentive that comes with them (Section 5).
5. **Fund the audit.** Disallowed Cost and the inspection of records are what make the open book honest. An open book without audit pays the contractor to pad.
6. **Assess compensation events accurately.** Under a target, they move the share as well as the price.
7. **Co-fund productivity investment.** The contractor keeps only $s_{\text{eff}}$ of the saving, so it will underinvest unless the investment is shared.
8. **Use clause 26 to shape the chain.** Let each tier carry the share it can bear, rather than passing the main contract's share down unchanged (Section 11).
9. **On well-defined work, compare a target option with Option A designed for finance** (shorter activities or X14) before concluding that the target option is cheaper.

**For contractors working under C or D.**

1. **Know your effective share**, not just your nominal one. Price the Fee and the share together.
2. **Treat cost recording as a core capability.** Disallowed Cost is a risk you manage through your records.
3. **Use clause 20.3.** Your advice on the design is how you earn your share honestly.
4. **Expect your costs to be seen.** Compete on capability and productivity, because the open book will expose opaque pricing.

**What to test.** In addition to the inputs listed in Parts 1 and 2:

- the share percentages and ranges used in practice, and the outturn ratio of PWDD to target;
- the amount of Disallowed Cost as a share of Defined Cost, and audit hours per £1m;
- target growth through compensation events against the original target;
- open-book administration hours for both parties;
- how often clause 20.3 advice changes the design, and what it saves.

`make_option_cd.py` recomputes every number from new inputs.

**Next: Part 4, Option E (cost reimbursable, Working Paper No. 5).** There the share is zero, so the effective share is $-f$ (−10% at a 10% fee), and the contractor gains from extra cost. Part 4 asks what replaces the share: the Scope, the Project Manager's control, the Fee's form, and the contractor's reputation.

---

## Notation

As in Parts 1 and 2, plus:

| Symbol | Meaning |
|---|---|
| $T$ | The target: the Total of the Prices |
| $D,\;PWDD$ | Defined Cost; Price for Work Done to Date, $D(1 + f)$ |
| $f$ | The fee percentage |
| $s,\;s_{\text{eff}}$ | Nominal share of the difference from target, and the effective share of a true pound of cost, $s(1 + f) - f$ |
| $\pi$ | Probability that a padded pound of cost is found and disallowed |

---

## References

- *Comparative Advantage Inside and Between Firms* (Working Paper No. 1), especially Sections 7.2, 10.10, 11.8, 12.2, 12.8, 13.3, 13.7, 13.8, 14.3, 14.9, 14.11, 15.3, 15.4, 15.7 and 15.14.
- Parts 1 and 2 of this series: Working Paper No. 2 and Working Paper No. 3.
- NEC4 Engineering and Construction Contract (2017, with amendments). London: Thomas Telford. Core clauses; Main Options C and D; Secondary Options X1, X12, X20 and X22.
- NEC4 Engineering and Construction Subcontract (2017). London: Thomas Telford.
- Holmström, B. and Milgrom, P. (1987). "Aggregation and Linearity in the Provision of Intertemporal Incentives." *Econometrica* 55(2), 303–328.
- Holmström, B. and Milgrom, P. (1991). "Multitask Principal–Agent Analyses: Incentive Contracts, Asset Ownership, and Job Design." *Journal of Law, Economics, and Organization* 7, 24–52.
- Williamson, O. E. (1985). *The Economic Institutions of Capitalism*. New York: Free Press.

*Clause references are to NEC4 as published in 2017. Check them against the edition and amendments used in a particular contract.*
