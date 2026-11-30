# NEC4 Option E through the Economics of the Firm

### Part 4 of a series reading each NEC4 main option clause by clause through *Comparative Advantage Inside and Between Firms*

<!-- working-paper front matter: start -->

**The Firm as an Economy Working Papers, No. 5** · Version 1.0 · 30 November 2026

**Steve Kato William Kakooza**, Magnaris Consulting Ltd, United Kingdom · Contact: <stevekakooza55@gmail.com>

| | |
|---|---|
| **Keywords** | NEC4; construction contracts; contract choice; risk allocation; incentive contracts; working capital; supply chains; theory of the firm; Option E; cost reimbursable contract |
| **JEL classification** | D86, D81, L14, L74, H57, G32 |
| **Cite as** | Kakooza, S. K. W. (2026). *NEC4 Option E through the Economics of the Firm*. The Firm as an Economy Working Papers, No. 5, version 1.0. &lt;DOI or SSRN link, once posted&gt;. |
| **Licence** | © 2026 Steve Kato William Kakooza. Released under the Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International licence (CC BY-NC-ND 4.0): https://creativecommons.org/licenses/by-nc-nd/4.0/. You may share it with credit to the author, but not use it commercially or distribute changed versions without permission. |
| **Status** | Working paper, circulated for discussion and comment. Comments are welcome. |
| **Numbers** | Every numerical example is illustrative. None comes from a real project, client or employer. The scripts that reproduce every figure and number in the series are available at &lt;repository link&gt;. |

<!-- source: Economics - NEC4 Option E.md; sha256 f6b35d58a31d15d82664ee3abde1d613c9baecfae2e75f1b59465ed7a2d1a450 -->
<!-- working-paper front matter: end -->

---

## Abstract

Parts 1 to 3 traced the contractor's share of every pound saved or lost, from 1 in Options A and B to a chosen share in Options C and D. **Option E, the cost-reimbursable contract, sets the share to zero.** The contractor is paid its Defined Cost plus the Fee, on an open book, with no target and no share. This part asks what that costs, and what can justify it.

1. **The fee makes the share negative.** With a percentage fee, each extra true pound of cost earns the contractor 10p. Its effective share is $-f$, so it gains from cost. With a lump-sum fee (which needs a Z clause) the effective share is 0: the contractor neither gains nor loses from cost, and so has no reason to save it.
2. **On incentive and risk alone, Option E never wins.** As cost uncertainty grows, the best share under Option C falls towards zero, and its loss rises towards the loss of Option E with a lump-sum fee (£250k on the reference contract). It never exceeds it. Option E with a percentage fee is worse still (£302k–£332k).
3. **Option E's case lies outside the share.** It is efficient when:
   - the scope is too uncertain to set a meaningful target;
   - change is so frequent that bargaining over each change would cost more than the lost incentive;
   - delay before work can start is expensive.

   For emergency work, Option E costs £646k on the reference contract against £1,069k for Option C and £2,310k for Option A. **Staging is better still:** Option E while the scope is unknown, then Option C once it is defined, at £550k.
4. **What replaces the share is control, fee design and reputation:**
   - Disallowed Cost (including resources not used to Provide the Works);
   - the Project Manager's control;
   - a fee that does not grow with cost;
   - key performance indicators;
   - above all, the value of future work with the same client. With £1.8m of future margin at stake, slack stops paying once there is a 2.5% chance it is found.
5. **Option E buys capability, not output.** It is the contractual form of renting capacity by the hour (Paper §11.5). It moves the vertical boundary towards hierarchy: the client manages production with the contractor's people. The contractor's own internal market sends its best people elsewhere, because under Option E their productivity earns it nothing.

Passed down the chain, Option E's percentage fee on subcontract cost removes the main contractor's reason to buy well. Prices just 2% above competitive cost the client £176k. And if Option A is passed down beneath it, the uncertain scope's risk lands on the smallest firms (£736k). Client-led procurement with target subcontracts brings the chain's cost to £281k.

---

## Contents

1. [Purpose and method](#1-purpose-and-method)
2. [What Option E is: the clauses that make it](#2-what-option-e-is-the-clauses-that-make-it)
3. [Risk: all with the client](#3-risk-all-with-the-client)
4. [Incentives: a share of zero, made negative by the fee](#4-incentives-a-share-of-zero-made-negative-by-the-fee)
5. [Option E is the limit of Option C, and never beats it on incentive and risk](#5-option-e-is-the-limit-of-option-c-and-never-beats-it-on-incentive-and-risk)
6. [When Option E is efficient: speed, change and the cost of a target](#6-when-option-e-is-efficient-speed-change-and-the-cost-of-a-target)
7. [What replaces the share](#7-what-replaces-the-share)
8. [Money, information and the vertical boundary](#8-money-information-and-the-vertical-boundary)
9. [The contractor's economies](#9-the-contractors-economies)
10. [The client's economies](#10-the-clients-economies)
11. [Propagation: down the chain and across the industry](#11-propagation-down-the-chain-and-across-the-industry)
12. [Clause register](#12-clause-register)
13. [Options A to E side by side](#13-options-a-to-e-side-by-side)
14. [Design rules, tests and what comes next](#14-design-rules-tests-and-what-comes-next)

[Notation](#notation) · [References](#references)

**Figures.** E1. Lost effort and risk premium against uncertainty (Section 5) · E2. When Option E is efficient (Section 6) · E3. Propagation down the chain (Section 11). The figures and every number in this paper come from `make_option_e.py` in the `economics-nec-figures` folder. All inputs are illustrative.

---

## 1. Purpose and method

The same five questions as Parts 1 to 3:

1. **Risk.** Which parts of the unit cost does the option put on the contractor, and is that the party that bears each at lower cost?
2. **Incentives.** What share of each pound saved or lost does the contractor keep, and what effort does that buy?
3. **Money and information.** When is the contractor paid, who therefore finances the work, and what does each party learn about the other's costs?
4. **The firms' economies.** What does the option do to each firm's labour, capital, money and arrangement economies?
5. **Propagation.** What happens when the option is passed down the chain, in the short and the long run?

The same reference contract (£10m price, £9m of cost, 12 months; a main contractor with £5m of equity borrowing at 12%, and a public client at 4%), the same firm X, and the same three-tier chain. "The Paper" is Working Paper No. 1; Parts 1, 2 and 3 are the papers on Options A, B, and C and D.

The model of effort and risk is the one used throughout: effort $e$ saves cost at a private cost $k e^2/2$; the contractor chooses $e = s_{\text{eff}}/k$; it bears a risk premium $\tfrac{1}{2}\gamma s_{\text{eff}}^2\sigma^2$. The joint loss against full effort with no risk is $\tfrac{1}{2k} - \big(e - \tfrac{k e^2}{2} - \tfrac{1}{2}\gamma s_{\text{eff}}^2\sigma^2\big)$, which is **£250k** when no effort is made at all (Part 1 §6, Part 3 §7).

---

## 2. What Option E is: the clauses that make it

| Clause or definition | What it does |
|---|---|
| **The Price for Work Done to Date** | The Defined Cost the Project Manager forecasts the contractor will have paid before the next assessment date, plus the Fee. The contractor is paid as cost is incurred. |
| **The Prices** | Under Option E the Prices are the Price for Work Done to Date. There is no target and no Contractor's share. |
| **Defined Cost and the Schedule of Cost Components** | What counts as cost, recorded and paid on an open book (as in Options C and D). |
| **Disallowed Cost** | Cost not paid. It includes cost not justified by accounts and records, cost that should not have been paid, the cost of resources not used to Provide the Works (after allowing for reasonable availability and utilisation), the cost of correcting Defects after Completion, Plant and Materials not used, and other listed items. |
| **The Fee** | The fee percentage applied to Defined Cost. A lump-sum fee requires a Z clause. |
| **Clause 20.3** | The contractor advises on the practical implications of the design and on subcontracting arrangements. |
| **Clause 20.4** | The contractor prepares forecasts of the total Defined Cost for the whole of the works. Under Option E these forecasts are the client's only running view of its outturn. |
| **Clause 26** | The contractor submits proposed subcontract documents for acceptance, unless the Project Manager agrees otherwise. |
| **Clause 52** | Accounts and records of Defined Cost, open to inspection. |
| **Clauses 60 to 66** | Compensation events still change the Completion Date and Key Dates. They change the Prices only in form, because the Prices are what has been paid. Under Option E they matter mainly for **time**. |

**Secondary options.** X1 (price adjustment for inflation) is not used with Option E: inflation reaches the client automatically through Defined Cost. X22 (early contractor involvement) may be used with Options C and E. X20 (key performance indicators), X5, X6 and X7 price the dimensions the payment leaves out.

---

## 3. Risk: all with the client

| Risk | Option A | Option B | Options C and D | Option E |
|---|---|---|---|---|
| Unit cost (productivity, factor prices) | Contractor | Contractor | Shared at $s$ | **Client** |
| Quantities | Contractor | Client | Shared (C) or client (D) | **Client** |
| Inflation | Contractor unless X1 | Contractor unless X1 | Shared unless X1 | **Client, automatically** |
| Finance of work in progress | Contractor | Contractor | Client | **Client** |
| Information about costs | Contractor keeps it | Contractor keeps it | Shared | **Shared fully** |

**Against the Paper's principle** (Paper §14.3), Option E is right about *bearing* risk: a large client bears it almost for free. It is wrong about *control*. The contractor still controls its productivity, but now bears none of its consequences. The client holds a risk it cannot control directly, so it must buy control another way: through the Project Manager, Disallowed Cost, key performance indicators and reputation (Section 7).

---

## 4. Incentives: a share of zero, made negative by the fee

**The effective share.** Part 3 §4 derived the share of each true pound of cost that the contractor bears, $s_{\text{eff}} = s(1 + f) - f$. With $s = 0$:

$$
\boxed{s_{\text{eff}} = -f}
$$

At a 10% fee, every extra true pound of cost earns the contractor 10p. Its privately best "effort" is negative, $e = -f/k$: it lets cost rise by **£50k** on the reference contract. The joint loss is **£302k**: the £250k of saving effort that never happens, plus the slack the fee rewards.

**A lump-sum fee removes the perverse part.** If the Fee is a fixed sum rather than a percentage, the effective share is 0. The contractor neither gains nor loses from cost, so the slack disappears. But so does any reason to save cost, and the loss is **£250k**. NEC4's fee is a percentage, so a lump-sum fee needs a Z clause. The economics favour one wherever Option E is used for more than a short period.

**Quality.** Disallowed Cost excludes the cost of correcting Defects after Completion, and of resources not used to Provide the Works. Under Option E these are the only price signals on quality and on idle resources inside the payment mechanism (Paper §15.7).

**Time.** The payment mechanism gives no reason to finish sooner: every extra week is paid. X7 (delay damages), X6 (a bonus for early completion) and key performance indicators (X20) are the only prices on time.

---

## 5. Option E is the limit of Option C, and never beats it on incentive and risk

Part 1 §6 showed that the best share falls as uncertainty rises: $s^* = 1/(1 + \gamma k\sigma^2)$. For the main contractor on the reference contract:

| Cost uncertainty $\sigma$ | Option A | Option C, best share (effective, nominal) | Option E, percentage fee | Option E, lump-sum fee |
|---:|---:|---:|---:|---:|
| 10% | £81k | £61k (0.76, 0.78) | £303k | £250k |
| 20% | £324k | £141k (0.44, 0.49) | £306k | £250k |
| 40% | £1,296k | £210k (0.16, 0.24) | £315k | £250k |
| 60% | £2,916k | £230k (0.08, 0.16) | £332k | £250k |

![Figure E1: lost effort and risk premium against uncertainty](../economics-nec-figures/figE1-loss-vs-uncertainty.png)

*Figure E1. As uncertainty rises, Option A's risk premium explodes. Option C's loss rises towards £250k as its best share falls, but never reaches it. Option E with a lump-sum fee sits at exactly £250k, and with a percentage fee higher still. A percentage fee also exposes the client's money to the contractor's negative share, so that loss rises slightly with uncertainty.*

**The result.** Option E is the limit of Option C as the share goes to zero, and the limit is never better than a small positive share. **On incentive and risk alone, there is always a target contract at least as good as Option E.** So Option E is justified only by costs that the effort-and-risk model leaves out. Section 6 names them.

---

## 6. When Option E is efficient: speed, change and the cost of a target

A target contract needs a target, and a priced contract needs prices. Setting either takes time, and every change to the work must then be priced and agreed. Where the scope is largely unknown, those costs dominate:

- **The cost of delay before work can start.** Pricing a full scope (Option A) or a target (Option C) takes weeks. Option E can start almost at once.
- **The cost of bargaining over change.** Under a priced or target contract, every change moves the price or the target, and each move is negotiated. Each negotiation consumes management time and invites the hold-up of Paper §13.9. Under Option E, changes move only the time.
- **The cost of a target that means nothing.** When $\sigma$ is very large, the target is largely noise, and the share pays out on luck rather than effort.

**The comparison.** At the start, the scope is largely unknown ($\sigma$ = 40% of cost). Change is expected to amount to 60% of cost, and bargaining over it costs 4p per pound of change under a priced or target contract. Pricing takes 8 weeks for Option A, 6 for Option C and 1 for Option E. The staged arrangement runs Option E for the first 20% of the work, during which the scope is defined and uncertainty falls to 12%, and then Option C with the best share for the rest.

| Arrangement | Ordinary work (delay costs £5k a week) | Emergency work (delay costs £50k a week) |
|---|---:|---:|
| Option A | £1,950k | £2,310k |
| Option C, best share | £799k | £1,069k |
| Option E (lump-sum fee, audited) | £602k | £646k |
| **Option E, then Option C** | **£505k** | **£550k** |

![Figure E2: when Option E is efficient](../economics-nec-figures/figE2-when-e-wins.png)

*Figure E2. When the scope is largely unknown, the costs that Option E avoids (bargaining over change, and delay before work can start) outweigh the incentive it gives up. Staging does better still: Option E while the scope is being found, then a target contract once it is known.*

**What this says.**

- **Option E is efficient when the scope is unknown, change is constant, or speed is worth a lot.** Emergency repair, early investigation, enabling works and the first stage of complex work are all examples.
- **Staging is the economically efficient use of Option E.** Converting to a target contract once the scope is known is a **real option**. Option E buys the time to learn; the conversion recovers the incentive as soon as a meaningful target can be set. X22 (early contractor involvement) and two-stage approaches put this into contract form.
- **Option E used for the whole of work whose scope becomes known is a mistake.** It pays £250k or more in lost incentive for flexibility no longer needed.

---

## 7. What replaces the share

With the share gone, five other things must do its work.

1. **Disallowed Cost and audit (clause 52).** Under Option E padding pays $(1 - s)(1 + f)(1 - \pi) = 1.1(1 - \pi)$ per pound, the largest of any option (Part 3 §4). Audit is not optional. The exclusion of resources not used to Provide the Works is the main defence against idle resources being charged.
2. **The Project Manager's control.** Instructions, acceptance of subcontracts (clause 26), and engagement with the contractor's forecasts (clause 20.4). Under Option E the client manages production, so it needs the people to do so (Section 10).
3. **Fee design.** A lump-sum fee removes the gain from extra cost (Section 4). A fee that is fixed for each defined stage does the same while allowing for scope to grow.
4. **Key performance indicators (X20).** They put a price on outcomes the payment ignores: productivity measures, programme, quality. A key performance indicator on cost per unit of output works like a small share, and so recovers part of the incentive.
5. **Reputation and future work.** This is the strongest discipline, and the reason Option E works best between parties who deal with each other repeatedly. A contractor that lets cost slip by 5% of the reference contract's cost earns £45k of fee from it. If the client expects to place £10m of work a year at a 5% margin for the next five years, the contractor has **£1.80m** of future margin at stake (at 12%). Slack stops paying if the chance of its being found, and the work being lost, exceeds

$$
\boxed{\pi_{\text{rep}} > \frac{\text{gain from slack}}{\text{value of future work}} = \frac{£45\text{k}}{£1{,}802\text{k}} = 2.5\%}
$$

**Option E is a relational contract** (Paper §14.15): it relies on the value of the relationship more than on its terms. That is why it suits frameworks, term contracts and repeat clients, and is risky for one-off work with a contractor who expects no more.

---

## 8. Money, information and the vertical boundary

**Money.** As in Options C and D, the contractor is paid as cost is incurred. Its working capital is small, and the client finances the work at its own cost of money (Part 3 §8). The **money barrier to entry is the lowest of any option.** A firm with almost no balance sheet can work under Option E, because it bears neither risk nor finance.

**Information.** The open book is complete. Under Options C and D the client learns costs *relative to a target*; under Option E it learns everything:

- the full factor content of the work (Paper §10.10);
- the contractor's productivity;
- the true cost of the scope as it emerges.

That is the strongest learning available to the client (Paper §13.7), and it is the information the client needs to **set the target for the next stage** (Section 6). The contractor's information protection is gone entirely (Paper §14.9). The firms that choose Option E work are those whose advantage is capability and reputation, not secret cost.

**The vertical boundary.** Option E buys **capability, not output**. That is the Paper's description of cost-reimbursable contracting (Paper §14.4): the supplier's capability is the scarce factor being bought. The client directs the work and the contractor supplies the people and plant, at Defined Cost plus the Fee. In the Paper's terms this is **renting capacity by the hour** (Paper §11.5), at a rental price $p_h = c\,(1 + f)$ per hour. On the continuum of Paper §13.9, Option E sits close to **hierarchy**: the client effectively makes the work, using rented factors.

The Paper's own-or-rent rule then applies. A client should rent (Option E) where its use is uncertain and uneven, and own, or fix a price or target, where the use is steady and known. Staging (Section 6) is the same rule over time.

---

## 9. The contractor's economies

**Level 1: the firm economy.** The contractor optimises against its Fee and against its relationship with the client. Its binding resources are:

- **resource availability:** having the right people and plant when the client asks for them;
- **cost recording**, to the Schedule of Cost Components, against Disallowed Cost;
- **its reputation**, which is the asset that brings the next Option E contract.

Illustrative contract-management hours per £1m: contractor **330**, client **150**, against 295 and 60 under Option A. The client's share is the largest of any option, because the client manages production.

**The labour economy: where the best people go.** Paper §15.2 showed that a contractor's internal labour market moves people to the contracts where each hour creates most value, $P_j\,MPL_j$. Under Option E the contractor is paid for hours, not output. So a more productive person earns it nothing extra on an Option E contract. On a fixed-price contract, a person 30% more productive than average is worth about **£18 an hour more** to the contractor at a £60 hourly cost. **The contractor's rational allocation sends its most productive people to its fixed-price and target work, and its average people to its Option E work.** That is the starvation effect of Paper §15.2, created by the payment mechanism itself. The client's defences are:

- **named key people.** This makes their labour specific to the contract (Paper §15.5), at the cost of the contractor's flexibility.
- **the Project Manager's acceptance of people.**
- **key performance indicators that reward productivity.**

**The capital economy.**

- **No investment in productivity.** With a share of zero, any saving goes entirely to the client, so the duration test of Paper §15.4 is never passed by the contractor alone. Productivity investment under Option E happens only if the client funds it.
- **A bias towards the contractor's own plant.** Equipment is paid at the rates in the Schedule of Cost Components. Where those rates exceed the contractor's true cost of owning plant, every extra hour of its own plant on the contract earns a margin. The contractor then has a reason to use more of its own equipment than the work needs. This is the bias of regulated cost-plus firms towards capital that Averch and Johnson (1962) described. The defences are rates set close to true cost, and the Disallowed Cost exclusion of resources not used to Provide the Works.
- **Money binds least of any option.**

**The arrangement level.** The contractor organises around **resource availability and utilisation**: timesheet control, rate recovery and keeping people chargeable (Paper §15.3). In practice its teams often sit inside the client's organisation, so the arrangement mirrors the client's structure, not the contractor's.

**Coherence checks** (Paper §13.12):

| Link | The check |
|---|---|
| Fee ↔ cost | The fee is a lump sum, or capped, so that cost does not earn margin |
| Best people ↔ this contract | Named key people, or KPIs that reward productivity, keep the contract from being staffed with the contractor's least productive people |
| Own plant ↔ rates | Schedule rates for the contractor's own equipment are close to its true cost |
| Stage ↔ form | A plan exists to convert to a target contract once the scope is known (Section 6) |
| Reputation ↔ pipeline | The client's expected future work is large enough to make slack unprofitable (Section 7) |

---

## 10. The client's economies

**Option E makes the client a production manager.** It must keep:

- **Project management and production control.** It directs the work, accepts resources and subcontracts, and judges what is efficient. This is the client's **binding resource**: its management attention.
- **Cost audit.** Padding pays most under Option E (Section 7).
- **Forecasting.** The contractor's forecasts under clause 20.4 are the client's only running view of its outturn. The client must read them critically, and act on them.
- **Budget for all the risk.** There is no target to hold cost against, so the client's contingency carries the whole of $\sigma$.

**What the client gains** is speed, flexibility and complete knowledge of the cost, which is exactly what it needs to set a good target for the next stage. **Option E is an investment in the client's information.** Its return is the better contract that follows it.

**The client's factor mix shifts** (Paper §15.11). Option E is intensive in the client's own management and commercial staff. A client that uses it widely must hold that capability, or buy it, for example through a Project Manager it engages.

---

## 11. Propagation: down the chain and across the industry

**The fee on subcontract cost.** Under Option E, the main contractor's payments to its subcontractors are Defined Cost, and earn the Fee. So the main contractor gains 10p for every pound its subcontracts cost, and **has no reason to buy well**. On the reference chain, with £8m subcontracted, prices just 2% above competitive levels cost the client **£176k**. The main contractor's fee on its subcontracts rises from £800k to £816k at the same time. Clause 26 is the client's defence: by accepting subcontract documents, and in practice leading or auditing the procurement of large subcontracts, the client can restore the competition the Fee removes.

**The form of the subcontracts.** Under an Option E main contract, the scope is uncertain for the whole chain ($\sigma$ = 25% of the work each tier performs). If the main contractor lets fixed-price (Option A) subcontracts, the uncertainty it does not bear lands on the subcontractors, the smallest firms in the chain, where the risk premium is highest:

| Design of the chain | Lost effort and risk premium | Finance | Subcontract prices 2% high | Total |
|---|---:|---:|---:|---:|
| Option E main contract, Option A subcontracts | £736k | £266k | £176k | **£1,178k** |
| Option E main contract, Option C subcontracts with the best share | £222k | £58k | £176k | **£457k** |
| As above, with client-led procurement of subcontracts | £222k | £58k | — | **£281k** |

![Figure E3: propagation down the chain](../economics-nec-figures/figE3-propagation.png)

*Figure E3. With Option E at the top, the cost of the chain is decided below it. Fixed-price subcontracts push the uncertain scope's risk onto the smallest firms. A percentage fee on subcontract cost removes the reason to buy well. Target subcontracts and client-led procurement address both.*

The totals cover risk, effort, finance and procurement, and leave out administration (as Parts 1 and 2 did), so the comparison is about the chain's structure.

**The short run.** Client-side project managers and cost auditors bind, wherever Option E work grows. On the contractor's side, nothing binds except available people and plant. That is why Option E can mobilise fastest.

**The long run, across the industry.**

- **Firms become suppliers of resources.** An industry in which much work is let on Option E rewards availability, flexibility and reputation, not productivity. Contractors' productivity capabilities, and their investment in them, grow slowly. The industry's learning (Paper §13.7) moves to the client side, which sees the costs.
- **Stolper-Samuelson (Paper §12.2).** The return to client-side management, cost-audit and forecasting skills rises by more than the change in the price of the work that uses them. The return to contractors' estimating and risk-pricing skills falls.
- **The lowest barriers to entry.** With neither risk nor finance to carry, small firms and labour suppliers can enter. Competition shifts from price to availability and reputation.
- **Relational capital.** Repeated Option E work builds trust between the same parties, a specific asset that makes the next contract cheaper to run (Paper §13.3) and switching partners costly. Used well, staged, with a fixed fee and a clear route to a target, Option E is how an industry handles what it cannot yet price.

---

## 12. Clause register

| Clause | Economic function | Sub-economy it acts on | How it propagates |
|---|---|---|---|
| Price for Work Done to Date; the Prices equal it | Pays cost as incurred, with no target: the share is zero | Money (finance with the client); firm economy | Subcontract payments are Defined Cost: the Fee applies to them |
| The Fee (a percentage) | Makes the effective share $-f$: extra cost earns margin | Firm economy | The main contractor gains from dearer subcontracts |
| Defined Cost and the Schedule of Cost Components | Defines cost; makes everything visible | Information; capital (the bias in plant rates) | Plant and people rates set the incentive to self-supply |
| Disallowed Cost | The main enforcement against padding and idle resources | Client labour (audit); firm economy | Each tier can disallow below it under a cost-based subcontract |
| 20.3 Advice on design and subcontracting | Know-how into the design while the scope is being found | Arrangement level | Advice can flow up from the tiers |
| 20.4 Forecasts of total Defined Cost | The client's only running view of its outturn | Information | Forecasts aggregate up the chain |
| 26 Acceptance of subcontract documents | Restores competition the Fee removes; shapes the chain's forms | Firm economy | The client's main lever on propagation (Section 11) |
| 52 Accounts and records | Makes the open book auditable | Information; capital (cost systems) | Repeated in every cost-based subcontract |
| 60 to 66 Compensation events | Change time, not price | Firm economy (time) | Time effects pass down the chain |
| X5, X6, X7 Sectional completion, bonus, delay damages | Price time, which payment ignores | Firm economy | Passed down in proportion |
| X20 Key performance indicators | Price productivity and quality; a KPI on unit cost works like a small share | Labour (where effort goes) | Measures can be passed down |
| X22 Early contractor involvement | Contract form for staging: learn the scope, then set a target | Arrangement level; information | Sets up the target contracts below |
| Z clause: a lump-sum or stage-fixed fee | Removes the gain from extra cost | Firm economy | Should be mirrored in cost-based subcontracts |

---

## 13. Options A to E side by side

| | A | B | C | D | E |
|---|---|---|---|---|---|
| Contractor's nominal share | 1 | 1 | Chosen | Chosen | 0 |
| Effective share at a 10% fee | 1 | 1 | $s(1.1) - 0.1$ | $s(1.1) - 0.1$ | **−0.10** |
| Quantity risk | Contractor | Client | Shared | Client | Client |
| Who finances work in progress | Contractor | Contractor | Client | Client | Client |
| Information | Contractor's | Contractor's (rates shown) | Open book | Open book | **Fully open** |
| Main hidden behaviour | Front-loading | Rate loading | Target creep; padding | Target creep; padding | **Slack; self-supply; weak procurement** |
| Main defence | Short activities; X14 | Accurate bill; 60.4 | Bands; audit | Bands; audit | **Fixed fee; audit; reputation; staging** |
| Contract-management hours per £1m (contractor + client) | 295 + 60 | 310 + 110 | 345 + 130 | 375 + 160 | 330 + 150 |
| Money barrier to entry | Highest | High | Low | Low | **Lowest** |
| Efficient when | Scope stable; contractor large | Client designs; quantities uncertain | Uncertain work; target can be set | As C, with a measurable design | **Scope unknown; change constant; speed valuable; best staged** |

---

## 14. Design rules, tests and what comes next

**For clients choosing Option E.**

1. **Use Option E only where a target cannot yet be set**, or where speed is worth more than the lost incentive (Section 6). On incentive and risk alone, a target contract always does at least as well (Section 5).
2. **Stage it.** Plan from the start to convert to a target contract once the scope is known. Use the open book of the first stage to set that target.
3. **Fix the fee.** Use a lump sum, or a fee fixed for each stage, by Z clause, so that cost does not earn margin.
4. **Fund the audit and the management.** Under Option E the client manages production; its project management and audit are its binding resources.
5. **Name the key people, or reward productivity with key performance indicators.** Otherwise the contractor's own allocation will staff the contract with its least productive people.
6. **Lead the procurement of large subcontracts** (clause 26), and prefer target subcontracts below an Option E main contract (Section 11).
7. **Use Option E with contractors who expect more work from you.** Reputation is the discipline that replaces the share.
8. **Set plant rates close to true cost**, and enforce the exclusion of resources not used to Provide the Works.

**For contractors working under Option E.**

1. **Your asset is your reputation.** Under Option E it is the only thing that brings the next contract.
2. **Record cost to the Schedule of Cost Components as a core capability.** Disallowed Cost is the main risk you carry.
3. **Offer the conversion.** Proposing a target once the scope is known builds trust and moves you to a contract where your productivity earns you something.

**What to test.** In addition to the inputs listed in Parts 1 to 3:

- how long pricing a target takes, and what delay before starting costs, on work where Option E was used;
- change as a share of cost, and the management time spent agreeing changes under target contracts;
- Disallowed Cost found under Option E against under Options C and D;
- the productivity of the people on Option E contracts against those on fixed-price work in the same firm;
- subcontract prices under Option E main contracts against competitive benchmarks.

`make_option_e.py` recomputes every number from new inputs.

**Next: Part 5, Option F (management contract, Working Paper No. 6).** There the contractor does almost none of the work itself. It manages subcontractors, who carry the work under their own contracts. Part 5 asks what the client buys when it buys coordination alone, and how the Paper's propagation works when the main contract carries almost none of the work.

---

## Notation

As in Parts 1 to 3, plus:

| Symbol | Meaning |
|---|---|
| $p_h = c\,(1 + f)$ | The hourly rental price of capacity under Option E: cost plus the Fee (Paper §11.5) |
| $\pi_{\text{rep}}$ | Probability that slack is found and future work is lost |

---

## References

- *Comparative Advantage Inside and Between Firms* (Working Paper No. 1), especially Sections 10.10, 11.5, 12.2, 13.3, 13.7, 13.9, 14.3, 14.4, 14.9, 14.15, 15.2–15.7 and 15.11.
- Parts 1 to 3 of this series: Working Paper No. 2, Working Paper No. 3, Working Paper No. 4.
- NEC4 Engineering and Construction Contract (2017, with amendments). London: Thomas Telford. Core clauses; Main Option E; Secondary Options X5, X6, X7, X20 and X22.
- NEC4 Engineering and Construction Subcontract (2017). London: Thomas Telford.
- Averch, H. and Johnson, L. L. (1962). "Behavior of the Firm Under Regulatory Constraint." *American Economic Review* 52(5), 1052–1069.
- Holmström, B. and Milgrom, P. (1987). "Aggregation and Linearity in the Provision of Intertemporal Incentives." *Econometrica* 55(2), 303–328.
- Williamson, O. E. (1985). *The Economic Institutions of Capitalism*. New York: Free Press.

*Clause references are to NEC4 as published in 2017. Check them against the edition and amendments used in a particular contract.*
