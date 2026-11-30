# NEC4 Option A through the Economics of the Firm

### Part 1 of a series reading each NEC4 main option clause by clause through *Comparative Advantage Inside and Between Firms*

<!-- working-paper front matter: start -->

**The Firm as an Economy Working Papers, No. 2** · Version 1.0 · 30 November 2026

**Steve Kato William Kakooza**, Magnaris Consulting Ltd, United Kingdom · Contact: <stevekakooza55@gmail.com>

| | |
|---|---|
| **Keywords** | NEC4; construction contracts; contract choice; risk allocation; incentive contracts; working capital; supply chains; theory of the firm; Option A; priced contract with activity schedule |
| **JEL classification** | D86, D81, L14, L74, H57, G32 |
| **Cite as** | Kakooza, S. K. W. (2026). *NEC4 Option A through the Economics of the Firm*. The Firm as an Economy Working Papers, No. 2, version 1.0. &lt;DOI or SSRN link, once posted&gt;. |
| **Licence** | © 2026 Steve Kato William Kakooza. Released under the Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International licence (CC BY-NC-ND 4.0): https://creativecommons.org/licenses/by-nc-nd/4.0/. You may share it with credit to the author, but not use it commercially or distribute changed versions without permission. |
| **Status** | Working paper, circulated for discussion and comment. Comments are welcome. |
| **Numbers** | Every numerical example is illustrative. None comes from a real project, client or employer. The scripts that reproduce every figure and number in the series are available at &lt;repository link&gt;. |

<!-- source: Economics - NEC4 Option A.md; sha256 d2e53d40f8343637bef87508bfcae6b854eedfdf29a28e3574b0ec983117b383 -->
<!-- working-paper front matter: end -->

---

## Abstract

*Comparative Advantage Inside and Between Firms* (Working Paper No. 1, cited here as "the Paper") treats a contract as the written form of the economics of a transaction. Once signed, the contract becomes part of the price system that both firms organise around, and, passed down the supply chain, the price system of every firm below them. This series applies that framework to each NEC4 Engineering and Construction Contract main option in turn. It asks:

- what each clause does economically;
- what it does to the economy of each firm, and to the firm's labour, capital, money and information economies;
- how it propagates down the supply chain and across the industry.

**Option A, the priced contract with an activity schedule**, comes first. It gives the contractor a share of 1 in every pound it saves or loses. It pays only for completed activities. It keeps the contractor's costs private. And it prices changes as small cost-plus-fee contracts with forecasts that are never revised.

Each of these features has an economic price that the form does not show:

- a **risk premium** that rises with the square of the cost uncertainty and falls with the contractor's equity;
- a **working-capital cost** that makes the contractor a lender to the client at the contractor's own, higher cost of money;
- a **gap between tender and outturn** wherever the Scope is unstable.

Passed back-to-back, these costs gather at the lower tiers, where firms are small and money is dear. In the illustrative chain they reach 4.1% of the client's price, against 1.75% if risk sat with the main contractor and the client financed work in progress.

Option A is the efficient choice when the Scope is stable, the contractor is large relative to its risk, and quality can be verified. Outside those conditions its hidden costs grow quickly.

---

## Contents

1. [Purpose and method](#1-purpose-and-method)
2. [What Option A is: the clauses that make it](#2-what-option-a-is-the-clauses-that-make-it)
3. [Risk: who bears which part of the unit cost](#3-risk-who-bears-which-part-of-the-unit-cost)
4. [Incentives: a share of 1, and what it leaves unpriced](#4-incentives-a-share-of-1-and-what-it-leaves-unpriced)
5. [Money: paid on completed activities](#5-money-paid-on-completed-activities)
6. [When Option A is the efficient choice: the best share](#6-when-option-a-is-the-efficient-choice-the-best-share)
7. [Compensation events: small fixed-price contracts inside the contract](#7-compensation-events-small-fixed-price-contracts-inside-the-contract)
8. [Information: what Option A reveals and what it keeps private](#8-information-what-option-a-reveals-and-what-it-keeps-private)
9. [The contractor's economies](#9-the-contractors-economies)
10. [The client's economies](#10-the-clients-economies)
11. [Propagation: down the chain and across the industry](#11-propagation-down-the-chain-and-across-the-industry)
12. [Clause register](#12-clause-register)
13. [Design rules](#13-design-rules)
14. [What to test, and what comes next](#14-what-to-test-and-what-comes-next)

[Notation](#notation) · [References](#references)

**Figures.** A1. The best share (Section 6) · A2. Propagation of Option A's costs down the chain (Section 11) · A3. Working capital and activity length (Section 5). The figures and every number in this paper come from `make_option_a.py` in the `economics-nec-figures` folder. All inputs are illustrative and should be replaced by figures from real contracts (Section 14).

---

## 1. Purpose and method

The Paper's central claim about contracts (Paper §14, §15) is that **each clause allocates a surplus or a risk, and the contract then becomes part of the price system that the parties, and every firm below them, organise around**. Paper §15.14 showed that the form of contract propagates down the supply chain and across the industry.

This series takes that claim to the level of individual clauses. For each NEC4 main option it asks five questions:

1. **Risk.** Which parts of the unit cost $P = w\,a_L + r\,a_K + m$ does the option put on the contractor, and is that the party that bears each at lower cost (Paper §14.3)?
2. **Incentives.** What share $s$ of each pound saved or lost does the contractor keep, and what does that share buy in effort (Paper §14.11, §15.7)?
3. **Money and information.** When is the contractor paid, who therefore finances the work, and what does each party learn about the other's costs (Paper §14.9)?
4. **The firms' economies.** What does the option do to the contractor's and the client's labour, capital, money and arrangement economies, and do those economies stay coherent (Paper §13.11, §13.12)?
5. **Propagation.** What happens when the option is passed down the chain, in the short run and in the long run (Paper §15.14)?

**The reference contract.** A £10m NEC4 contract, with a contractor's cost of £9m, delivered over 12 months. The contractor borrows at 12%; the client, a public body, at 4%. Where the analysis needs a firm, it is X from the Paper: a tier-1 specialist with four commercial and planning staff. Every number is illustrative.

---

## 2. What Option A is: the clauses that make it

Option A is the **priced contract with an activity schedule**. The contractor prices the work as a list of activities, each with a lump sum. It is paid the lump sum for each activity when that activity is completed. The NEC4 core clauses (early warnings, the programme, compensation events and the rest) apply as in every option. Option A adds its own definitions and clauses on top of them.

| Clause or definition | What it does |
|---|---|
| **The Activity Schedule** and **the Prices** | The contractor's list of activities, each with a lump-sum price. The total of the Prices is the contract price. |
| **The Price for Work Done to Date** | The total of the Prices for completed activities and completed groups of activities. This is what the contractor is paid. |
| **Clause 31.4** | The contractor shows how each activity on the Activity Schedule relates to the operations on each programme it submits. |
| **Clause 54: the Activity Schedule** | Information in the Activity Schedule is not Scope. If the contractor changes its method so that the activities no longer match the Accepted Programme, it submits a revised schedule. The Project Manager can refuse a revision that does not match the programme, that does not distribute the Prices reasonably, or that changes their total. |
| **Defined Cost (Options A and B)** | Defined Cost is assessed with the **Short Schedule of Cost Components**. It is used only to price compensation events, not to pay for the work. |
| **Clauses 60 to 66: compensation events** | Assessed as the effect on Defined Cost plus the Fee, including risk allowances. Once implemented, an assessment is not revised if a forecast it relied on proves wrong (clause 66.3). |
| **Clauses 50 and 51: payment** | The amount due is assessed at each assessment date and paid within three weeks of it (clause 51). |

**What Option A does not have.** It has no Disallowed Cost, no open-book payment of Defined Cost, and no pain/gain share. Those belong to Options C, D and E. Under Option A, the client does not see the contractor's costs except where a compensation event is assessed.

**Common secondary options with Option A.**

- **X1**: price adjustment for inflation.
- **X5**: sectional completion.
- **X6**: bonus for early completion.
- **X7**: delay damages.
- **X13**: performance bond.
- **X14**: advance payment to the Contractor.
- **X16**: retention.
- **X18**: limitation of liability.
- **X20**: key performance indicators.
- **Y(UK)2**: the Housing Grants, Construction and Regeneration Act payment provisions.

---

## 3. Risk: who bears which part of the unit cost

From Paper §14.3, a price decomposes as

$$
P = \underbrace{w\,a_L}_{\text{labour}} + \underbrace{r\,a_K}_{\text{capital}} + m
$$

and every risk in the contract is a risk on one of these terms, on the quantity, or on what "the work" actually is. Option A allocates them as follows:

| Risk | Option A puts it on | Where in the contract | Economic consequence |
|---|---|---|---|
| **Factor prices** ($w$, $r$) | Contractor, unless X1 is used | The lump-sum Prices; X1 moves it to the client by index | Without X1, the contractor prices a premium for inflation of the factors it uses (Paper §14.5) |
| **Productivity** ($a_L$, $a_K$) | Contractor | The lump-sum Prices; no Defined Cost payment | The contractor keeps every pound saved or lost: a share $s = 1$ (Section 4) |
| **Quantities within the Scope** | Contractor | Lump sums, not remeasured | The contractor bears quantity risk; Option B would move it to the client |
| **Change to the Scope** | Client | Compensation event 60.1(1) | Each change is priced as a new small contract (Section 7) |
| **Physical conditions and weather beyond the stated limits** | Client | Compensation events 60.1(12) and 60.1(13) | The client holds the risks it can bear more cheaply because they are infrequent and large |
| **The client's own late provision** | Client | Compensation event 60.1(3) | Interface risk goes to the party that controls it |
| **Coordination and interfaces** | Shared through procedure | Early warnings (clause 15), the programme (clauses 31 and 32) | Procedures lower expected interface cost (Paper §13.8, §14.7) |
| **Finance of work in progress** | Contractor | Payment only for completed activities | The contractor lends to the client at its own cost of money (Section 5) |
| **Information** | Contractor keeps its cost information | No open book | The contractor's cost advantage stays private (Section 8) |

**Testing the allocation against the Paper's principle.** Paper §14.3 says: allocate each risk to the party that can control it, or bear it, at the lower economic cost.

- **Productivity risk.** Option A passes the test. The contractor controls its methods, so it is the party best able to bear this risk.
- **Factor-price risk.** It passes only for short contracts, or where the contractor's portfolio diversifies it. X1 exists for the rest.
- **Finance.** It fails whenever the client's money is cheaper than the contractor's, which is usual for public clients. Section 5 prices the failure.
- **Large productivity risks.** It also fails when the contractor is small relative to the risk it carries. Section 6 prices that.

---

## 4. Incentives: a share of 1, and what it leaves unpriced

**The share.** Under Option A the contractor is paid the Prices whatever its costs turn out to be, so it keeps the whole of any saving and bears the whole of any overrun: its share is $s = 1$. Paper §14.11 derived the effort that a share buys. If effort $e$ saves cost $\Delta C(e)$ and costs the contractor $g(e)$, the contractor chooses effort where

$$
\boxed{s\,\frac{\partial \Delta C}{\partial e} = g'(e)}
$$

With $s = 1$ this is exactly the condition that maximises the joint gain, $\Delta C(e) - g(e)$. **Option A buys the efficient effort on cost.** No other option does this for cost. That is its central economic strength, and it is why the contractor's organisation under Option A is driven by productivity (Paper §15.3).

**What it leaves unpriced.** The share applies only to cost. Holmström and Milgrom's multitask result (Paper §15.7) says that effort moves towards what is rewarded and away from what is not. Under Option A, every pound spent on quality, documentation or anything else that is not separately priced comes straight out of the contractor's margin. Three parts of the contract hold the line:

- **The Scope**, which defines what must be delivered;
- **testing and Defects** (clauses 40 to 46): searching for Defects (43), correcting them (44), the client's option to accept them for a price (45), and the cost of uncorrected Defects (46);
- **the Supervisor**, who inspects for the client.

**Monitoring therefore moves to the client.** Option A economises on cost monitoring, because there is no open book. It does so by increasing the need for *quality* monitoring. The client's Supervisor is a retained capability that Option A makes necessary (Section 10).

**Time.** Under Option A the contractor trades cost against time itself, because both come out of its own margin. X7 (delay damages) and X6 (a bonus for early completion) put a price on time. Acceleration (clause 36) is a separately priced deal inside the contract, a small market between the parties. The contractor accelerates only if the price offered exceeds its own marginal cost of time.

---

## 5. Money: paid on completed activities

**Why the contractor is a lender.** Under Option A the contractor is paid only for completed activities. Money spent on an activity comes back only after the activity is finished, the next assessment date arrives, and payment follows within three weeks (clause 51). Until then the contractor finances the work.

**Deriving the cost.** Suppose cost is spent evenly at $c_m$ a month and activities last $d$ months on average. Cash spent on an activity waits, on average:

- **$d/2$** months for the activity to finish (cost is spent evenly across it);
- **$t_a$** months for the next assessment date (half a month on average with monthly assessments);
- **$t_p$** months for payment ($t_p = 0.75$ for three weeks).

So the average lag between spending and being paid is $\ell = d/2 + t_a + t_p$, and the contractor carries work in progress of

$$
\boxed{W = c_m\,\ell = c_m\left(\frac{d}{2} + t_a + t_p\right)}
$$

At a cost of money $i$, financing it costs $i\,W$ a year. For the reference contract ($c_m = £0.75$m a month, $i = 12\%$):

| Average activity length | Lag | Work in progress | Finance a year | Share of the price |
|---:|---:|---:|---:|---:|
| 0.5 months | 1.50 months | £1.12m | £135k | 1.35% |
| 1 month | 1.75 months | £1.31m | £158k | 1.57% |
| 2 months | 2.25 months | £1.69m | £202k | 2.02% |
| 3 months | 2.75 months | £2.06m | £248k | 2.48% |

![Figure A3: working capital and activity length](../economics-nec-figures/figA3-working-capital.png)

*Figure A3. Longer activities on the Activity Schedule make the contractor carry more work in progress. Financed at the contractor's 12%, two-month activities cost £202k a year. Financed at the client's 4%, the same work in progress would cost a third as much.*

**The finance is held by the wrong party.** This is comparative advantage in bearing finance, the same principle as Paper §14.3. With two-month activities, the client could finance the same £1.69m at 4% instead of 12%, which saves **£135k a year**. Option A puts the finance with the party whose money is dearer. The contractor prices that cost into its lump sums, so the client pays for it without seeing it. This is the same pattern as exclusivity (Paper §14.9): a real cost that the form does not show.

**Retention (X16).** At 5%, retention builds up to £0.5m by completion and averages £0.25m over the contract. At 12% that costs the contractor another £30k a year, again priced into the Prices.

**Front-loading is hidden finance.** A contractor can price its early activities above their cost and its later ones below, keeping the total unchanged. Option A allows this in the tendered schedule. Clause 54 limits only *revisions*, which must distribute the Prices reasonably and keep their total. Suppose the first four months' activities are priced 15% above their even share:

- The client pays **£0.50m** earlier than it otherwise would.
- At 12%, that is worth **£27k** to the contractor in present value. At 4%, it costs the client **£10k**. The pair is **£17k** better off, because finance has moved to the party with cheaper money.
- But the client is exposed to the contractor's failure for up to **£0.50m**, with no security.

So front-loading is a **disguised advance payment without a bond**. The efficient form of the same transaction is explicit:

- **X14 (advance payment to the Contractor)**, secured by an advance payment bond;
- **shorter activities** on the Activity Schedule, which reduce $d$ and with it $W$.

Both move finance to the cheaper party *openly* and price the credit risk. Neither leaves the client lending unsecured without knowing it.

---

## 6. When Option A is the efficient choice: the best share

Section 4 showed that $s = 1$ buys the efficient effort. Section 3 noted that it also puts all the cost risk on the contractor. The best share balances the two.

**The model** (Holmström and Milgrom, 1987):

- The contractor's cost is $C = c_0 - e + \varepsilon$, where $e$ is its effort to save cost and $\varepsilon$ is random, with standard deviation $\sigma$.
- Effort costs the contractor $k e^2/2$.
- The contractor keeps a share $s$ of any saving or overrun.
- It is risk-averse, with coefficient $\gamma$. Roughly, $\gamma \approx 1/\text{equity}$: a firm whose equity is small relative to the risk is more averse to it.
- The client is a large public body and is close to risk-neutral.

**Effort.** The contractor's certainty equivalent is its expected gain, $s\,e - k e^2/2$, minus the cost of the risk it bears, $\tfrac{1}{2}\gamma s^2\sigma^2$. Maximising over $e$ gives $s = k e$, so

$$
e = \frac{s}{k}
$$

**The joint surplus.** For the two parties together it is the cost saved, minus the cost of effort, minus the risk premium:

$$
S(s) = \frac{s}{k} - \frac{s^2}{2k} - \frac{1}{2}\gamma s^2 \sigma^2
$$

**The best share.** Setting $dS/ds = 1/k - s/k - \gamma s\sigma^2 = 0$:

$$
\boxed{s^* = \frac{1}{1 + \gamma\,k\,\sigma^2}}
$$

**In words: the best share falls as the cost uncertainty, the contractor's risk aversion and the cost of effort rise.** Option A is the corner $s = 1$. It is the best choice only as $\gamma k \sigma^2 \to 0$, that is when uncertainty is small *relative to the contractor's capacity to bear it*. Under Option A the contractor bears a risk premium of $\tfrac{1}{2}\gamma\sigma^2$.

With $k = 2$ and the reference £9m of cost:

| Contractor and Scope | $\gamma$ (1/equity, per £m) | $\sigma$ | Best share $s^*$ | Risk premium under Option A | Surplus lost by using Option A instead of $s^*$ |
|---|---:|---:|---:|---:|---:|
| Main contractor (£5m equity), well-defined Scope | 0.20 | £0.45m (5%) | 0.93 | £20k | £2k |
| Main contractor, uncertain Scope | 0.20 | £1.35m (15%) | 0.58 | £182k | £77k |
| Small subcontractor (£1m equity), well-defined Scope | 1.00 | £0.45m | 0.71 | £101k | £29k |
| Small subcontractor, uncertain Scope | 1.00 | £1.35m | 0.22 | **£911k** | **£715k** |

![Figure A1: the best share](../economics-nec-figures/figA1-best-share.png)

*Figure A1. The best share against cost uncertainty. For a large contractor on well-defined work, $s^*$ is close to 1 and Option A loses almost nothing. For a small subcontractor on uncertain work, the best share is near 0.2, and forcing Option A on it costs far more than any effort it buys.*

**What this says.**

- **Option A is efficient for a large contractor on well-defined work.** Here the loss is only £2k.
- **It is inefficient for uncertain work, and badly so for small firms.** The risk premium rises with the *square* of the uncertainty and in proportion to $\gamma$. Under Option A the small subcontractor on uncertain work must price in £911k, about 10% of the contract, or go bust if it does not.
- **The usual Option C and D share ranges, roughly 0.3 to 0.7, are where $s^*$ lies for uncertain work.** That is the economic case for target cost, and the subject of Part 3 of this series.

---

## 7. Compensation events: small fixed-price contracts inside the contract

**How they are priced.** Under Option A a compensation event changes the Prices by its forecast effect on Defined Cost, using the Short Schedule of Cost Components, plus the Fee. The assessment includes risk allowances for matters at the contractor's risk. Once implemented, it is **not revised** if a forecast proves wrong (clause 66.3). Each compensation event is therefore a **small fixed-price contract**, priced at forecast cost plus fee, with the contractor bearing the risk of its own forecast. The Paper's analysis of fixed price (§14.4, §15.3) applies to every one of them.

**Three economic consequences.**

1. **Change is priced at cost plus fee, not at tender levels.** The Prices for the original work reflect the competition at tender. Compensation events reflect Defined Cost and the Fee, unless the parties agree to use rates and lump sums instead (clause 63). So a contractor that bid low can recover margin on change. If competition is strong, the expected fee on future change is passed into a lower bid.

    Suppose compensation events are expected to add Defined Cost of 20% of cost, £1.8m, with a 10% Fee:
    - the Fee on change is worth **£180k**;
    - competition can push the tender down to **£9.82m**;
    - the outturn is then **£11.80m**.

    **Under Option A, the tender is a poor guide to the outturn wherever the Scope is unstable.**
2. **Hold-up after award.** Once the contract is signed, the contractor is the only party pricing changes to its own work. That is Williamson's fundamental transformation (Paper §13.9). The client's protections are the forward-looking, cost-based assessment, the Project Manager's own assessment where a quotation is not acceptable (clause 64), and the time limits.
3. **The time limits create commercial labour demand.** A quotation is due within three weeks of instruction, and the Project Manager replies within two (clause 62). Missed time limits have consequences under the deemed-acceptance provisions. So the volume of change sets the commercial hours each firm must hold (Section 9).

**The client's comparative advantage is in the Scope.** The cheapest way for the client to control the cost of Option A is to change less. That is a capability it builds *before* tender, not a procedure it applies after award.

---

## 8. Information: what Option A reveals and what it keeps private

**The contractor's costs stay private.** There is no open book. The client sees the contractor's Prices and its Activity Schedule, which show how the price is broken down, but not its costs or its factor content. Defined Cost appears only where a compensation event is assessed, and then only for the changed work, priced through the Short Schedule of Cost Components.

**Consequences in the Paper's terms.**

- **For the contractor, information leakage is minimal** (Paper §14.9). Its cost structure is its comparative advantage (Paper §7.2), and Option A protects it at no cost in scale. This is one reason strong contractors prefer Option A.
- **For the client, learning is limited.** It cannot see the factor content of what it buys (Paper §10.10, §14.5), compare the contractor's rates with its own shadow prices, or learn what the work really costs. It relies instead on competition at tender. So Option A suits markets with **enough competing bidders**, and becomes risky where there are few.
- **Governance.** On the Paper's continuum (Paper §13.9, §14.12), Option A sits at the market end: a fixed price, set by competition, with the relationship governed by procedure rather than shared information.

---

## 9. The contractor's economies

Paper §13.11 and §13.12 treat a firm as an economy of economies: a firm economy containing a labour economy, a capital economy (including money), and arrangements, all inside the B2B market. Option A sets prices in each.

**Level 1: the firm economy.** The lump-sum Prices are the external prices the contractor optimises against. Its binding resource (Paper §11.8) changes over the life of the contract:

- **At tender, estimating binds.** The lump sums must be right, because there is no open book to fall back on.
- **After award, productivity binds,** because every pound saved is kept.
- **Where change is heavy, commercial capacity binds,** because compensation-event time limits must be met.

Illustrative contract-management hours per £1m of work:

| Hours per £1m | Traditional lump sum | NEC4 Option A | NEC4 Option C |
|---|---:|---:|---:|
| Commercial management | 120 | 170 | 220 |
| Planning | 40 | 110 | 110 |
| Claims and disputes at the end | 60 | 15 | 15 |
| **Total** | **220** | **295** | **345** |

Option A needs more than a traditional lump sum, because of compensation-event quotations and programme management. It needs less than Option C, because there is no cost recording for payment. Firm X's four commercial and planning staff (560 hours a month) can administer £1.90m a month of Option A work. While they are the binding resource, each of their hours is worth **£271** at the margin, against £232 under Option C (Paper §15.14). The figure is higher under Option A because each pound of turnover needs fewer of those hours.

**The labour economy.**

| Labour | Mobile or specific under Option A | What Option A asks of it | Pay design that fits |
|---|---|---|---|
| Estimators | Specific to pricing; scarce at tender peaks | Accurate lump sums and a correct risk premium (Section 6) | Employ the base, contract the peak (Paper §11.5) |
| Planners | Mobile across contracts | Link activities to operations (clause 31.4) and revise the programme (clause 32) | Common rate, so they flow to where the programme work is |
| Commercial managers | Mobile; binding where change is heavy | Quotations within the time limits (clause 62) | Common rate; capacity sized to the expected change |
| Production managers and site teams | Specific to the contract's activities | Finish activities: cash arrives only on completion | Variable pay tied to activities *completed*, balanced by quality measures (Section 4) |

**The capital economy.**

- **Productivity capital pays in full.** With $s = 1$, every investment in templates, prefabrication, tooling or automation that lowers $a_L$ or $a_K$ returns its whole saving to the contractor (Paper §15.3). It is made if the margin it earns over the contract's life passes the test of Paper §15.4: $\sum_t m_t/(1 + i)^t > I$.
- **Money is a factor of production.** Option A is **money-intensive**: it needs working capital (Section 5), retention (X16) and bonds (X13). In Heckscher-Ohlin terms (Paper §9.6, §10.1), firms rich in cheap money have a comparative advantage in Option A work. Firms with dear money are at a structural disadvantage, whatever their productivity.

**The arrangement level.** The Activity Schedule is linked to the programme (clause 31.4), and payment follows completed activities. So the contractor's organisation comes to **mirror its Activity Schedule** (Paper §15.6): teams form around activities, and site management focuses on *finishing* activities rather than *starting* many.

**Coherence checks (Paper §13.12).** Each of these links between economies must agree:

| Link | The check |
|---|---|
| Activities ↔ programme | Every activity maps to operations on the programme (clause 31.4), and revisions keep the total of the Prices (clause 54) |
| Cash ↔ working capital ↔ cost of money | Activity lengths and payment timing give a work-in-progress balance the firm can finance at its own cost of money |
| Commercial capacity ↔ change | Commercial hours are sized to meet the compensation-event time limits at the expected volume of change |
| Productivity investment ↔ term | Investments pass the duration test of Paper §15.4 within this contract or across the firm's portfolio |
| Completion bonuses ↔ quality | Pay for finishing activities is balanced by Defect measures, so the incentive does not trade quality for speed |

---

## 10. The client's economies

**What the client must keep under Option A** (its intelligent client function, Paper §15.11):

- **Scope-writing capability.** This is its binding resource *before* tender, because unstable Scope is the main source of outturn above the tender (Section 7).
- **A Project Manager** with the commercial capacity to assess compensation events (clause 64).
- **A Supervisor** to monitor quality, because Option A does not price quality (Section 4).
- **No cost-audit team.** The client saves that capability, which Options C, D and E would require.

**The client's money.** Under Option A the client keeps its cash until activities are complete. It is in effect borrowing from the contractor at the contractor's rate. A public client with cheap money gains by financing work in progress openly, through shorter activities or X14 with a bond (Section 5), rather than paying for the contractor's finance inside the Prices.

**The client's information.** The client learns little about real costs from Option A work (Section 8). If it buys the same kind of work repeatedly, that lost learning is a cost, and it argues for occasionally using an open-book option on comparable work, to keep its estimates honest.

---

## 11. Propagation: down the chain and across the industry

**Down the chain.** Paper §15.14 showed that a client's choice of form is passed down through back-to-back subcontracts. Each £1 of client spend becomes $\chi = 1 + \psi_1 + \psi_1\psi_2 + \cdots$ of contract volume under the same form, where $\psi_i$ is the share of its work that tier $i$ subcontracts. Under Option A, two of its features compound as they travel:

1. **Working-capital finance.** Each tier is paid only for its completed activities, after the tier above has been assessed. So payment lags lengthen down the chain, and lower tiers usually borrow at higher rates. The Y(UK)2 provisions, which apply the Housing Grants Act, prohibit pay-when-paid except on insolvency and set a payment framework. That limits the cascade, but it does not remove it.
2. **Risk premiums.** Each tier bears the cost risk on the work it performs itself, priced at $\tfrac{1}{2}\gamma\sigma^2$ with its own $\gamma$. Smaller firms have a higher $\gamma$.

The illustrative chain. The main contractor subcontracts 80% of its work, and tier 1 subcontracts 40% of its share. Cost uncertainty is 10% of the value each tier performs:

| Tier | Contract | Work it performs | Equity | Cost of money | Payment lag | Risk premium | Working-capital finance |
|---|---:|---:|---:|---:|---:|---:|---:|
| Main contractor | £10.0m | £2.0m | £5m | 10% | 2.25 months | £4k | £38k |
| Tier 1 | £8.0m | £4.8m | £2m | 12% | 2.75 months | £58k | £132k |
| Tier 2 | £3.2m | £3.2m | £1m | 15% | 3.25 months | £51k | £130k |
| **Chain** | | | | | | **£113k** | **£300k** |

Together these hidden costs are **£413k, 4.1% of the client's price**. Two alternatives would cost far less:

- if the main contractor held all the cost risk, its premium would be **£100k**;
- if the client financed all the work in progress at 4%, the finance would cost **£75k**.

Together that is **£175k, 1.75%**, a saving of £238k.

![Figure A2: propagation down the chain](../economics-nec-figures/figA2-propagation.png)

*Figure A2. Option A passed back-to-back. The main contractor performs little of the work itself, so its costs are small. Tiers 1 and 2 perform most of it, carry it with dearer money and longer lags, and are less able to bear the risk. The hidden costs gather where money is dearest.*

**The short run.** For subcontractors, money and commercial capacity bind first. A tier-2 firm with £1m of equity cannot carry a long payment lag at 15% and a large risk premium together. It either prices both in, declines the work, or fails. That is the specific-factors adjustment of Paper §4.6, with money as the factor that cannot move.

**The long run, across the industry.** If large clients use Option A widely, the industry's work becomes intensive in three factors: **cheap money, estimating skill and productivity capital**. Then:

- **Stolper-Samuelson (Paper §12.2).** The returns to balance-sheet strength and to estimating rise by more than the change in the price of the work that uses them. Firms with cheap money win more of the work.
- **Rybczynski (Paper §9.8).** As the industry's stock of such firms grows, Option A-type work expands by more than that stock, and firms with dear money are pushed down the tiers or out of the market.
- **Concentration and fragility.** Work concentrates in large firms with strong balance sheets at the top. The finance and risk costs gather in small firms at the bottom. The industry becomes efficient at productivity and fragile in finance. That fragility is the long-run shadow of Section 5's finding: Option A, passed down the chain, makes the industry's weakest balance sheets its lenders.

**Breaking the chain where it costs least.** The main contractor does not have to pass Option A down. The best share of Section 6 applies tier by tier. Where a subcontractor's $\gamma k\sigma^2$ is large, a different subcontract option, or risk retained above, is cheaper for the whole chain. **Back-to-back is a habit, not an optimum.**

---

## 12. Clause register

| Clause | Economic function | Sub-economy it acts on | How it propagates |
|---|---|---|---|
| 10.2 Mutual trust and co-operation | Relational governance where the contract is incomplete (Paper §14.15) | Arrangement level | Sets the tone each tier repeats |
| 15 Early warning | Lowers the expected cost of risk events; under Option A it also serves the contractor, which bears the cost | Labour (meeting time); arrangement (joint problem-solving) | Passed down as each tier's own early-warning duty |
| 31 and 32 The programme; 31.4 activities to operations | Makes the timing of the price system visible; ties cash to the plan | Labour (planners); arrangement (teams mirror activities) | Each tier builds its own planning capability |
| 36 Acceleration | A priced market for time inside the contract | Labour and capital (extra resources) | Each tier prices its own share of the acceleration |
| 40 to 46 Quality, testing and Defects | Prices quality, which the cost share leaves unpriced (Section 4) | Labour (Supervisor at the client; quality staff at the contractor) | Quality risk passed down with the work |
| 50 and 51 Assessment and payment | Payment for completed activities: the contractor finances work in progress | Money | Lags cascade; finance gathers in the lower tiers (Section 11) |
| 54 The Activity Schedule | Fixes the internal price system; limits rebalancing of the Prices after award | Firm economy; money (front-loading is set at tender) | Each tier's schedule nests inside the one above |
| Price for Work Done to Date (Option A definition) | Cash follows output, not cost | Money; labour (completion focus) | Same at every tier |
| 60.1 Compensation events | Allocates the client-side risks: change, physical conditions, weather, the client's own delays | Firm economy (the risk boundary) | Each tier's events are triggered from the tier above |
| 62 to 64 Quotations and assessments, with time limits | Creates commercial labour demand; protects the client from hold-up | Labour (commercial capacity binds) | Multiplied by $\chi$ through the chain |
| 63 Defined Cost (Short Schedule) plus Fee, with risk allowances | Prices change at cost plus fee, not tender levels | Firm economy; information (a partial window on costs) | Bid shading where change is expected (Section 7) |
| 66.3 Forecasts not revised | Makes each compensation event a small fixed-price contract | Firm economy (forecast risk) | Each tier bears its own forecast risk |
| X1 Price adjustment for inflation | Moves factor-price risk to the client by index (Paper §14.5) | Labour and capital (input prices) | Should index the factor each tier actually uses |
| X6 and X7 Bonus and delay damages | Price time | Firm economy | Usually passed down in proportion |
| X13 Performance bond | Secures performance; consumes credit capacity | Money | Bonding capacity binds small firms |
| X14 Advance payment, with bond | Moves finance to the cheaper party openly (Section 5) | Money | Rarely passed down, though it should be where money is dearest |
| X16 Retention | Security for the client; finance cost for the contractor | Money | Retention cascades down the tiers |
| X20 Key performance indicators | Prices the dimensions that the cost share ignores (Paper §15.7) | Labour (where attention goes) | Measures can be passed down to the tiers |
| Y(UK)2 Housing Grants Act provisions | Statutory payment framework; no pay-when-paid except insolvency | Money | Limits, but does not remove, the cascade of lags |

---

## 13. Design rules

**For clients choosing Option A.**

1. **Use Option A when** the Scope is stable and complete, the contractor is large relative to the risk (so $\gamma k\sigma^2$ is small and $s^*$ is close to 1, Section 6), quality can be verified, and there are enough competing bidders (Section 8).
2. **Invest in the Scope before tender.** That is the client's comparative advantage, and the main control on outturn under Option A (Section 7).
3. **Finance openly.** Use shorter activities, or X14 with an advance payment bond, rather than paying for the contractor's finance at 12% inside the Prices or tolerating front-loading unsecured (Section 5).
4. **Use X1 on long contracts.** Where the contract is long and its factor markets volatile, index the factors the work actually uses (Paper §14.5).
5. **Keep a Supervisor and a quality regime** proportionate to the incentive Option A creates to economise on quality (Section 4).
6. **Price high enough in the gains interval** to attract the contractor's best people (Paper §15.2). Under Option A, a contract priced too low is starved of them as surely as any other.

**For contractors working under Option A.**

1. **Price the risk premium explicitly:** $\tfrac{1}{2}\gamma\sigma^2$ on the work you perform yourself. Know your $\gamma$, which is roughly your equity relative to your risks.
2. **Know your binding resource** at each stage: estimating at tender, productivity on site, commercial capacity wherever change is heavy (Section 9).
3. **Manage working capital as a factor of production.** Propose finer activities. Offer X14 where your money is dear. Treat front-loading as finance, not as profit.
4. **Invest in productivity when the term or portfolio passes the duration test** (Paper §15.4). Under Option A, the saving is all yours.
5. **Choose the subcontract option tier by tier by the best share, not by habit** (Section 11). Passing Option A to a small subcontractor on uncertain work can cost the chain more than any effort it buys.

---

## 14. What to test, and what comes next

**Replace the illustrative inputs.** Every number above comes from `make_option_a.py` and can be recomputed from real figures. The most valuable to collect from practice are:

| Input | Where it comes from | What it changes |
|---|---|---|
| Contract-management hours per £1m under Option A, against Option C and a traditional form | Commercial and planning timesheets on real contracts | The binding commercial capacity and its shadow price (Section 9) |
| Change (compensation event Defined Cost) as a share of the original Prices | Compensation-event registers on completed contracts | The gap between tender and outturn (Section 7) |
| Average activity length and actual payment lag at each tier | Activity Schedules; payment records | Working capital and its cost (Sections 5 and 11) |
| Cost of money and equity of firms at each tier | Accounts; facility terms | The risk premium and finance cost at each tier (Sections 6 and 11) |
| Cost uncertainty $\sigma$ on comparable work | Outturn against tender on past contracts | The best share $s^*$ (Section 6) |

**The series continues** with Option B (priced contract with bill of quantities, Working Paper No. 3), which moves quantity risk to the client. Then Options C and D (target contracts), where the share $s$ is chosen rather than fixed at 1; Option E (cost reimbursable); and Option F (management contract). Each part will use the same five questions, the same reference contract and the same chain, so that the options can be compared like for like.

---

## Notation

| Symbol | Meaning |
|---|---|
| $P$ | Price; under Option A, the total of the Prices on the Activity Schedule |
| $w,\;r,\;a_L,\;a_K,\;m$ | Wage, return to capital, labour and capital per unit, margin (Paper §14.3) |
| $s$ | Share of each pound saved or lost that the contractor keeps; $s = 1$ under Option A |
| $s^*$ | The best share, $1/(1 + \gamma k\sigma^2)$ |
| $e,\;k$ | The contractor's cost-saving effort, and the curvature of its cost, $k e^2/2$ |
| $\sigma$ | Standard deviation of the contractor's cost |
| $\gamma$ | The contractor's risk aversion, roughly 1/equity |
| $c_m,\;d,\;t_a,\;t_p,\;\ell$ | Monthly cost, average activity length, waits for the assessment date and for payment, and the resulting lag |
| $W,\;i$ | Work in progress financed by the contractor, and its cost of money |
| $\psi_i,\;\chi$ | Share of its work that tier $i$ subcontracts, and the propagation multiplier (Paper §15.14) |

---

## References

- *Comparative Advantage Inside and Between Firms* (Working Paper No. 1), especially Sections 4.6–4.7, 9.6–9.8, 10.1, 10.10, 11.5, 11.8, 12.2, 13.8–13.12, 14.3–14.15 and 15.
- NEC4 Engineering and Construction Contract (2017, with amendments). London: Thomas Telford. Core clauses; Main Option A; Secondary Options X1, X5, X6, X7, X13, X14, X16, X18, X20; Y(UK)2.
- NEC4 Engineering and Construction Subcontract (2017). London: Thomas Telford.
- Holmström, B. and Milgrom, P. (1987). "Aggregation and Linearity in the Provision of Intertemporal Incentives." *Econometrica* 55(2), 303–328.
- Holmström, B. and Milgrom, P. (1991). "Multitask Principal–Agent Analyses: Incentive Contracts, Asset Ownership, and Job Design." *Journal of Law, Economics, and Organization* 7, 24–52.
- Williamson, O. E. (1985). *The Economic Institutions of Capitalism*. New York: Free Press.
- Housing Grants, Construction and Regeneration Act 1996, as amended by the Local Democracy, Economic Development and Construction Act 2009.

*Clause references are to NEC4 as published in 2017. Check them against the edition and amendments used in a particular contract.*
