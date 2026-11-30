# A Capital Project as an Economy of Contracts

### Part 7 of a series reading the NEC4 options through *Comparative Advantage Inside and Between Firms*

<!-- working-paper front matter: start -->

**The Firm as an Economy Working Papers, No. 8** · Version 1.0 · 30 November 2026

**Steve Kato William Kakooza**, Magnaris Consulting Ltd, United Kingdom · Contact: <stevekakooza55@gmail.com>

| | |
|---|---|
| **Keywords** | supply-chain networks; contract propagation; contagion; insolvency; working capital; risk allocation; NEC4; capital projects |
| **JEL classification** | D85, L14, L74, D86, G33, H57 |
| **Cite as** | Kakooza, S. K. W. (2026). *A Capital Project as an Economy of Contracts*. The Firm as an Economy Working Papers, No. 8, version 1.0. &lt;DOI or SSRN link, once posted&gt;. |
| **Licence** | © 2026 Steve Kato William Kakooza. Released under the Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International licence (CC BY-NC-ND 4.0): https://creativecommons.org/licenses/by-nc-nd/4.0/. You may share it with credit to the author, but not use it commercially or distribute changed versions without permission. |
| **Status** | Working paper, circulated for discussion and comment. Comments are welcome. |
| **Numbers** | Every numerical example is illustrative. None comes from a real project, client or employer. The scripts that reproduce every figure and number in the series are available at &lt;repository link&gt;. |

<!-- source: Economics - NEC4 Capital Project Scenario.md; sha256 9c72fbf9c5d6c243a9d5dd8044e4b3ecdd497d95b8293541fcb006f4cb3646fd -->
<!-- working-paper front matter: end -->

---

## Abstract

Parts 1 to 6 studied each NEC4 option, and then the choice between them, one contract at a time. Real capital projects are **networks of contracts**. A client lets a main contract to a principal contractor on one form. The principal contractor lets packages to tier-1 contractors on others. They let work to tier-2 subcontractors on others again. This part builds such a project and simulates it 200,000 times. It follows how risk, cash, information and failure travel through the network, and reads what results at three levels: each firm, the boundaries between firms, and the industry.

**The project.** £120m, 30 months. The principal contractor works on Option C with a 50% share. Five tier-1 contractors work on Options A, B, C and E. Nine tier-2 subcontractors work on A, B and E. Each contract passes cost to the firm above it in its own way:

- **Option A** keeps every pound of deviation.
- **Option B** passes up the quantities.
- **Option C** passes up $(1 - s)(1 + f)$ of each pound.
- **Option E** passes up $(1 + f)$, more than the whole pound.

**Six findings:**

1. **Risk ends up where the capacity to bear it is smallest.** Tier-2 firms hold 12% of the network's risk but on only £7m of equity. Their risk is 21% of equity, against 3.5% for the principal contractor. Earthworks carries risk equal to 65% of its equity and has an 11.6% chance of losing more than its margin and half its equity.
2. **Mismatched forms turn transfers into deadweight.** Civils is remeasured by the principal contractor (Option B) but lets earthworks on a fixed price (Option A). A 25% earthworks quantity overrun (£1.75m) then:
   - gives civils a **£0.9m windfall**;
   - gives earthworks a **72% chance of failing**;
   - destroys **£0.84m** in replacement costs.

   With earthworks on Option B back-to-back, the same overrun is a clean transfer to the client and principal contractor, and nobody fails.
3. **The smallest firms finance the most.** The longest payment waits fall on the firms with the dearest money. Tier-2 firms finance £1.28m of the project's work in progress at 15% to 18%. The client, at 4%, finances £0.74m.
4. **Information is thinnest where risk is largest.** Open books reach only one tier down, and only through Options C and E. No one above tier 1 sees a tier-2 firm's costs.
5. **Margins stack.** £110.4m of direct work becomes a £130.1m price after markups and fees at three tiers. £0.79m of it is the principal contractor's fee charged on the margins of the tiers below.
6. **Choosing each subcontract's form by the procedure of Part 6 cuts the network's economic cost from £10.40m to £8.72m.** That is a saving of £1.68m, mostly from lower risk premiums, fewer failures and cheaper finance.

---

## Contents

1. [The project](#1-the-project)
2. [The economic atmosphere: four levels](#2-the-economic-atmosphere-four-levels)
3. [How the network passes cost](#3-how-the-network-passes-cost)
4. [Each firm's economy](#4-each-firms-economy)
5. [Risk and failure across the network](#5-risk-and-failure-across-the-network)
6. [A shock, and what mismatched forms do to it](#6-a-shock-and-what-mismatched-forms-do-to-it)
7. [Money: the cash cascade](#7-money-the-cash-cascade)
8. [Information: who can see whose costs](#8-information-who-can-see-whose-costs)
9. [The vertical boundaries: depth and stacked margins](#9-the-vertical-boundaries-depth-and-stacked-margins)
10. [The horizontal boundaries: interfaces and shared suppliers](#10-the-horizontal-boundaries-interfaces-and-shared-suppliers)
11. [The industry and the economy](#11-the-industry-and-the-economy)
12. [The network re-designed](#12-the-network-re-designed)
13. [Design rules for each party](#13-design-rules-for-each-party)
14. [Limits](#14-limits)

**Figures.** P0. The four levels (Section 2) · P1. The network (Section 1) · P2. Risk and failure (Section 5) · P3. Who bears risk and who finances (Sections 5 and 7) · P4. The cash cascade (Section 7) · P5. The shock (Section 6) · P6. Information (Section 8) · P7. Skills demanded (Section 11) · P8. Stacked margins (Section 9) · P9. The re-designed network (Section 12) · P10. The cost of each design (Section 12). All come from `make_scenario.py` in the `economics-nec-figures` folder. All inputs are illustrative.

---

## 1. The project

A public client lets a **£120m, 30-month** building and infrastructure project to a **principal contractor on NEC4 Option C**, with a 50% share and a 10% fee. The principal contractor does £38m of the work itself, including preliminaries, temporary works and its own trades. It lets the rest:

| Tier | Firm | Form with the firm above | Contract value | Equity | Cost of money | Cost uncertainty on its own work |
|---|---|---|---:|---:|---:|---:|
| 0 | Principal contractor | C, 50% share | £120m | £60m | 8% | 10% |
| 1 | Civils and groundworks | **B** | £28m | £6m | 10% | 15% (65% from quantities) |
| 1 | Steel frame | **A** | £12m | £4m | 10% | 8% |
| 1 | Mechanical and electrical (M&E) | **C**, 60% share | £26m | £5m | 11% | 18% |
| 1 | Facade | **A** | £10m | £2.5m | 12% | 10% |
| 1 | Controls and commissioning | **E** | £6m | £1m | 14% | 30% |
| 2 | Earthworks (under civils) | A | £7m | £1.5m | 15% | 14% (75% from quantities) |
| 2 | Piling (under civils) | A | £5m | £1.2m | 15% | 10% |
| 2 | Drainage (under civils) | B | £3m | £0.5m | 16% | 12% |
| 2 | Steel erection gang (under steel) | E | £2.5m | £0.2m | 18% | 15% |
| 2 | Electrical (under M&E) | A | £8m | £1.5m | 15% | 10% |
| 2 | Ductwork (under M&E) | B | £4m | £0.6m | 16% | 10% |
| 2 | Labour-only gangs (under M&E) | E | £2m | £0.15m | 18% | 20% |
| 2 | Glazing (under facade) | A | £5m | £0.8m | 15% | 8% |
| 2 | Access and scaffold hire (under facade) | E | £1m | £0.3m | 16% | 15% |
| 2 | Test agency (under commissioning) | A | £1m | £0.25m | 15% | 10% |

![Figure P1: the network](../economics-nec-figures/figP1-network.png)

*Figure P1. The project as a network of firms. Each line is a contract, labelled and coloured by its NEC4 option. Green dashed arrows are interfaces between tier-1 packages, the horizontal links of Section 10. The dotted purple link shows labour-only gangs serving both the steel and M&E packages.*

This mix is typical. Each firm chose its forms by its own habits and its own bargaining position, not by any procedure. The principal contractor uses Option C with the client, but fixed-price forms for steel and facade. Civils is remeasured, but lets fixed-price work below. Commissioning is cost-reimbursable, but buys testing on a fixed price.

---

## 2. The economic atmosphere: four levels

Paper §13.12 described a firm as an **economy of economies**. A capital project adds a level. The project itself is an economy, whose price system is its contracts:

![Figure P0: the four levels](../economics-nec-figures/figP0-levels.png)

*Figure P0. The economic atmosphere of a capital project, as four nested levels.*

- ***Level 0: the industry and the economy.*** *Factor markets for commercial skills, the cost of money by firm size, and the industry's structure.*
- ***Level 1: the project economy.*** *Its prices are the contract terms. Risk, cash and information flow along the contract lines, and interfaces run across them.*
- ***Level 2: each firm's economy.*** *Its binding resource, its finance, and its vertical and horizontal boundaries.*
- ***Level 3: each firm's factor economies.*** *Labour, capital and money.*

*Each level's prices are set by the level above; its costs, by the level below.*

**What makes this an "atmosphere"** is that no firm chooses the conditions it works in. Its prices come from the contract above it and its costs from the contracts below it. It joins the network on terms set by others, and passes terms on to others again. The conditions each firm faces are an emergent property of the whole network (Paper §13.8), not of any one contract.

---

## 3. How the network passes cost

Each firm's cost moves by its own work's deviation plus whatever its subcontracts pass to it. It then passes part of that total up to the firm above, by the rule of its own contract form:

| Form with the firm above | What it passes up of each pound its own cost moves | What it keeps |
|---|---|---|
| **A** | Nothing (ignoring compensation events) | **All of it** |
| **B** | The change in every quantity in its bill, including items it has sublet | Everything except the quantities |
| **C** (share $s$) | $(1 - s)(1 + f)$ | $s(1 + f) - f$ |
| **E** | $(1 + f)$ | $-f$: a gain |

**Derivation.** Under Option C the firm above pays Defined Cost plus Fee, less the firm's share of any overrun. So it pays $(1 - s)(1 + f)$ of each extra pound, and the firm keeps the rest (Part 3 §4). Under Option E the firm above pays $(1 + f)$ (Part 4 §4). Under Option B it pays the remeasured quantities (Part 2 §3). Under Option A it pays nothing extra.

**The simulation.** Each firm's own deviation is drawn at random, split into quantity and unit cost. The deviations are passed up the network by these rules, from tier 2 to the client, 200,000 times. A firm **fails** when its retained loss exceeds its expected margin plus half its equity. A failure adds a replacement cost (20% of the failed firm's contract) to the firm above, which then passes it up by its own rule. This is **contagion**.

---

## 4. Each firm's economy

| Firm | Forms: above / below | Retained risk (1 sd) | As % of equity | Risk premium | Chance of failure (own losses → with contagion) |
|---|---|---:|---:|---:|---|
| Principal contractor | C / B, A, C, A, E | £2,087k | 3% | £36k | 0% → 0% |
| Civils | B / A, A, B | £1,476k | 25% | £181k | 0.14% → 0.18% |
| Steel frame | A / E | £866k | 22% | £94k | 0.09% → 0.09% |
| M&E | C / A, B, E | £1,247k | 25% | £156k | 0% → 0% |
| Facade | A / A, E | £432k | 17% | £37k | 0% → 0.10% |
| Commissioning | E / A | £150k | 15% | £11k | 0% → 0% |
| Earthworks | A / — | £978k | **65%** | £319k | **11.6%** |
| Piling | A / — | £501k | 42% | £105k | 3.7% |
| Drainage | B / — | £228k | 46% | £52k | 4.0% |
| Steel erection gang | E / — | £38k | 19% | £4k | 0% |
| Electrical | A / — | £801k | **53%** | £214k | **6.3%** |
| Ductwork | B / — | £283k | 47% | £67k | 3.9% |
| Labour-only gangs | E / — | £40k | 27% | £5k | 0% |
| Glazing | A / — | £401k | 50% | £100k | 4.1% |
| Scaffold hire | E / — | £15k | 5% | £0k | 0% |
| Test agency | A / — | £100k | 40% | £20k | 3.2% |

**Five firm economies, read through the series.**

- **The principal contractor** sits between an open book above (Option C) and mostly closed books below. Its Defined Cost includes the *prices* of its fixed-price subcontracts, so the client sees what the principal contractor pays, not what the work costs. It runs four forms at once. That is the internal tension of Paper §15.10: its steel and facade teams manage fixed prices, its M&E team runs an open book, and its commissioning team supervises cost reimbursement. Its binding resource is commercial capacity across all of them.
- **Civils** is paid by remeasurement but pays its earthworks and piling subcontractors fixed prices. When quantities rise, it is paid more and pays no more. When they fall, the reverse. **It is long quantity risk without having chosen to be** (Section 6).
- **M&E** shares its cost risk with the principal contractor at a 60% share (an effective 56%). Below it, electrical bears its own risk on a fixed price, while labour-only gangs are paid their cost plus fee. Its own economy is a hinge between shared risk above and two opposite forms below.
- **Commissioning** is paid cost plus fee (Option E). It has no reason to save cost, and gains 10p on each pound spent, while pressing a fixed price on its test agency. **The firm with the least risk of its own imposes the most risk, relative to equity, on the firm below it** (40% of the agency's equity).
- **The small tier-2 firms on fixed prices** (earthworks, electrical, glazing, piling, the test agency) carry risk between 40% and 65% of their equity. Each prices a risk premium of £20k to £319k. Three have more than a 4% chance of failing on this project alone, and four more between 3% and 4%. In the series' terms: $\gamma\sigma^2$ is large, and their best share is far below 1 (Part 1 §6), but they have been given a share of 1.

---

## 5. Risk and failure across the network

![Figure P2: risk and failure](../economics-nec-figures/figP2-risk-and-failure.png)

*Figure P2. (a) Each firm's retained cost risk as a percentage of its equity, coloured by its form with the firm above. The fixed-price and remeasured tier-2 firms carry the most risk relative to their capacity. (b) The probability of losing more than margin plus half of equity, from own losses alone and with failures passed up the chain.*

![Figure P3: who bears risk and who finances](../economics-nec-figures/figP3-who-bears-who-finances.png)

*Figure P3. (a) Shares of the network's retained cost risk: client 37%, principal contractor 25%, tier 1 27%, tier 2 12%. (b) The same risk as a percentage of each group's equity: the principal contractor 3.5%, tier 1 12%, tier 2 21%. (c) Who finances the work in progress (Section 7).*

**Risk is allocated by position in the chain, not by capacity.** The client, with the deepest pockets, bears the largest share, through Option C. The principal contractor bears a quarter on £60m of equity. Tier 2 bears only 12%, but on £7m of equity, so its risk *relative to capacity* is six times the principal contractor's. That is the reverse of Paper §14.3's principle, that risk should go to whoever bears it at least cost.

**Contagion.** Including failures passed up the chain:

- the expected **deadweight** from replacement is **£416k**;
- the client's expected cost rises by **£42k**;
- facade's chance of failure rises from 0% to 0.10%, entirely because of glazing below it;
- civils' rises from 0.14% to 0.18%.

The expected effects are modest. The *conditional* effects are not: when earthworks fails, civils carries a £1.4m replacement cost on £6m of equity. **Failure travels upwards. It is absorbed by the first firm with enough equity, which pays for a risk it priced as somebody else's.**

---

## 6. A shock, and what mismatched forms do to it

Suppose earthworks quantities come in **25% above the bill: £1.75m** of extra work. Two designs of the same chain:

| Who pays (expected) | As designed: civils on B, earthworks on A | Aligned: earthworks on B, back-to-back |
|---|---:|---:|
| Client (55% of the principal contractor's overrun) | £958k | £962k |
| Principal contractor (45%) | £784k | £787k |
| Civils | **−£902k (a windfall)** | £0 |
| Earthworks | **£1,750k** | £0 |
| Deadweight from failure | **£840k** | £0 |
| Chance earthworks fails | **72%** | 1% |

![Figure P5: the shock](../economics-nec-figures/figP5-shock.png)

*Figure P5. Who ends up paying for a £1.75m quantity overrun in earthworks. When the forms are aligned, the overrun travels up to the client and principal contractor, who were meant to bear quantity risk. When civils is remeasured but earthworks is not, civils pockets a windfall, earthworks likely fails, and the failure destroys £0.84m.*

**What happened.** The client chose remeasurement for civils so that *it*, not the contractors, would bear quantity risk (Part 2 §3). It does bear it: the client and principal contractor pay the same either way. But civils let earthworks on a fixed price. So the quantity risk the client intended to keep was *also* imposed on the smallest firm in the chain, which was paid nothing for it. The client paid once and earthworks paid again.

**A mismatch of forms creates a risk that no one priced and a windfall that no one earned. When the risk lands on a firm too small to bear it, the transfer becomes a deadweight loss.** This is the propagation of Paper §15.14 at its most damaging. **The rule:** where the firm above is remeasured, pass the remeasurement down (Part 2 §11).

---

## 7. Money: the cash cascade

Each firm waits for its money according to its form, plus about half a month for each tier above it, as payments cascade down:

![Figure P4: the cash cascade](../economics-nec-figures/figP4-cash-cascade.png)

*Figure P4. The average wait between spending and being paid, for each firm, with its cost of money. The longest waits fall on the tier-2 firms on fixed-price forms. They borrow at 15% to 18%, against the principal contractor's 8% and the client's 4%.*

**Who finances the project** (Figure P3c):

| Group | Finance cost over the project | Typical cost of money |
|---|---:|---:|
| Client | £736k | 4% |
| Principal contractor | £58k | 8% |
| Tier 1 | £617k | 10–14% |
| Tier 2 | **£1,279k** | 15–18% |

**The firms with the dearest money and the least equity carry the largest share of the finance.** The principal contractor's own position is light, because it is paid as cost is incurred under Option C. It passes the finance burden down by paying its fixed-price subcontractors on completed activities and measured work. Part 1 §5's finding, that Option A makes the contractor a lender to the client, holds at every tier. Here it is the smallest lenders who lend most. The Housing Grants Act payment provisions limit the cascade but do not remove it (Part 1 §11).

---

## 8. Information: who can see whose costs

![Figure P6: information](../economics-nec-figures/figP6-information.png)

*Figure P6. Who can see whose costs. An observer sees a firm's costs (dark) only through an open-book form (Options C and E), and only one tier down. It sees prices (light) under Options A and B. It sees nothing beyond the next tier.*

**Three consequences.**

- **The client's view stops at the principal contractor.** Under Option C it sees the principal contractor's costs, which include the *prices* of its subcontracts, but not the subcontractors' costs. The client's learning (Part 3 §10) is about the principal contractor, not about the work.
- **Information is thinnest where risk is largest.** The tier-2 firms with the highest risk relative to equity (Section 5) are the ones whose costs nobody above can see. **Distress is invisible until it is failure.**
- **Open books do not compose.** An open book at one link does not open the links below it. The network's transparency is set by its most closed link, not its most open one.

---

## 9. The vertical boundaries: depth and stacked margins

Each firm draws its vertical boundary (Paper §13.2). It decides what to do itself and what to let. Here, the principal contractor does 32% of the work itself, civils 46%, M&E 46%, and steel 79%. Each decision adds a tier, and each tier adds its own markup on top of the prices below it:

![Figure P8: stacked margins](../economics-nec-figures/figP8-margin-stack.png)

*Figure P8. Building the price up the chain. £110.4m of direct work becomes a price of £130.1m after markups and fees at three tiers: £2.26m at tier 2, £5.61m at tier 1 and £11.83m at the principal contractor.*

**Double marginalisation** (Part 5 §6). The principal contractor's fee is charged on its Defined Cost, which includes the tier-1 prices. Those prices already contain the tier-1 and tier-2 markups. So **£0.79m of the principal contractor's fee is a fee on other firms' margins**. A flatter chain, or a fee charged on direct cost only, would remove it.

**Depth also multiplies the other costs.** Each tier is another payment lag (Section 7), another form that can be mismatched (Section 6), and another link that closes the books (Section 8). The propagation multiplier of Paper §15.14 is here about $1 + 0.68 + 0.32 \approx 2.0$: each £1 the client spends becomes about £2 of contracts.

---

## 10. The horizontal boundaries: interfaces and shared suppliers

**Interfaces between packages.** The five tier-1 packages interact (Figure P1, green). Civils hands over to steel; steel to facade and M&E; M&E to commissioning. Disruption at an interface is negative emergence (Paper §13.8). In this network the **principal contractor** bears it: a tier-1 contractor delayed by another claims against the principal contractor. Under Option C the principal contractor bears 45% of such costs and passes 55% to the client. So the client pays most of the interface cost but controls none of the coordination. That is the weakness Part 5 §5 found in management contracting, present here in milder form.

**Shared suppliers.** Labour-only gangs serve both steel and M&E, and scaffold hire serves the facade and, in practice, other trades. These firms' horizontal boundary spans packages. That brings the aggregation benefits of Paper §13.5: their pooled demand keeps them busy and cheap. But it is also a **horizontal contagion channel**. If a shared supplier fails, two packages lose it at once. Its risk is low here (it works on Option E), but its failure would cut across the tree that the contracts describe.

**Competition for scarce skills across firms.** All 15 firms draw on the same regional market for commercial staff, planners and cost engineers (Section 11). Each firm's horizontal boundary in the labour market is where a project's form mix competes with every other project's.

---

## 11. The industry and the economy

**The project as a demand for skills.** The forms of contract determine what kind of commercial work the project demands. Using the hours per £1m of contract from Parts 1 to 5:

| Skill | Hours demanded over the project |
|---|---:|
| Commercial and change management | 32,610 |
| Planning | 25,175 |
| Open-book cost recording (Options C and E) | 14,865 |
| Client audit and project management | 15,600 |
| Claims and disputes | 3,725 |
| Measurement (Option B) | 2,800 |
| **Total** | **94,775** |

![Figure P7: skills demanded](../economics-nec-figures/figP7-skills.png)

*Figure P7. The project's demand for contract-management skills, by kind, as designed and re-designed (Section 12). The form mix decides the mix of skills: more open-book work demands cost engineers and auditors; more remeasurement demands measurement surveyors.*

**Three effects at the level of the economy.**

1. **Factor markets.** Multiply this project by every project in a region, and the mix of forms sets regional demand for each skill. As clients move work towards target and open-book forms, the returns to cost engineers and auditors rise by more than the change in the price of the work that uses them (Paper §12.2, Part 3 §11). Measurement surveyors and claims specialists fall in relative value.
2. **The cost of money by firm size.** Sections 5 and 7 showed that this network moves risk and finance towards the smallest firms with the dearest money. Repeated across an industry, that keeps small firms small. They cannot accumulate the equity that would lower their $\gamma$, and they pay the highest risk premiums and finance costs on every project. **The industry's structure, concentrated at the top and fragmented and fragile below, is in part an output of its contract forms**, not only an input to them.
3. **Path dependence.** Each firm's forms are habits formed on past projects, and each firm's capabilities were built to operate them (Paper §13.3, §15.13). The industry reproduces its form mix because its firms are organised around it.

Part 8 reads these three effects through the trade models: Stolper-Samuelson for the factor markets, Heckscher-Ohlin comparative advantage in forms for the cost of money by firm size, and the Specific Factors model for the capabilities each form leaves behind.

---

## 12. The network re-designed

Applying the procedure of Part 6 to **each subcontract separately** means choosing the form that minimises the sum of:

- lost effort;
- the risk premium;
- finance;
- administration;
- padding the parent cannot audit;
- the fixed cost of open-book systems.

Each subcontract is assessed with the subcontractor's own equity and uncertainty, and with the parent's audit strength (0.7 for the principal contractor, 0.5 for a tier-1 firm). The result:

| Firm | As designed | Re-designed | Why |
|---|---|---|---|
| Civils | B | **B** | Quantity risk belongs with the client; the form was right |
| Steel frame | A | **C, share 0.79** | Moderate risk on £4m of equity; finance cheaper with payment as cost is incurred |
| M&E | C, 0.60 | **C, 0.45** | High uncertainty on £5m of equity; a lower share |
| Facade | A | **C, 0.78** | As steel |
| Commissioning | E | **C, 0.18** | Some share, rather than none; in practice, Option E with a cost KPI |
| Earthworks | A | **B** | Pass the remeasurement down (Section 6) |
| Piling | A | **C, 0.59** | |
| Drainage | B | **B** | |
| Steel erection gang | E | **C, 0.23** | In practice, Option E with KPIs |
| Electrical | A | **C, 0.54** | 53% of equity at risk under A |
| Ductwork | B | **C, 0.49** | |
| Labour-only gangs | E | **C, 0.17** | In practice, Option E with KPIs |
| Glazing | A | **C, 0.60** | |
| Scaffold hire | E | **C, 0.46** | |
| Test agency | A | **A** | Small, well-defined; the open book costs more than it saves |

![Figure P9: the re-designed network](../economics-nec-figures/figP9-reoptimised-network.png)

*Figure P9. The re-designed network. Quantity risk is passed down where the parent is remeasured. Small firms on uncertain work carry chosen shares instead of all the risk. Failure probabilities of 0.5% or more are shown: only drainage, earthworks and the test agency remain above it.*

![Figure P10: the cost of each design](../economics-nec-figures/figP10-chain-cost.png)

*Figure P10. The economic cost of the whole network, as designed and re-designed.*

| Part of the cost | As designed | Re-designed |
|---|---:|---:|
| Lost effort | £678k | £761k |
| Risk premiums | £1,400k | £626k |
| Finance (firms) | £1,955k | £1,200k |
| Finance (client) | £736k | £736k |
| Administration | £5,213k | £5,346k |
| Deadweight from failures | £416k | £49k |
| **Total** | **£10,397k** | **£8,717k** |

**The re-design saves £1.68m, 1.4% of the project's price.** Risk premiums fall by more than half. Failure deadweight falls by 88%. Firms' finance falls by £0.76m. The price is a little more lost effort (lower shares) and a little more administration (more open books).

**A practical caution.** The model chooses Option C with low shares (0.17 to 0.23) for labour-only gangs, the erection gang and commissioning. Firms that small rarely have open-book systems. In practice the same economics are delivered by Option E with key performance indicators on cost and productivity: a small share achieved through a bonus rather than a target. **The model identifies the economics; the form that delivers them should fit the firm's capability.**

---

## 13. Design rules for each party

**For the client.**

1. **Look beyond the main contract.** The form you choose propagates. Use clause 26 to see, and where necessary to shape, the forms below.
2. **Where you remeasure, require remeasurement to be passed down.** Otherwise you pay for quantity risk twice (Section 6).
3. **Finance openly.** You have the cheapest money in the network, so finance the work in progress through payment terms that reach the lower tiers (Section 7).
4. **Ask for visibility below tier 1** on the riskiest packages: subcontract forms, payment performance, and the financial health of key tier-2 firms (Section 8).

**For the principal contractor.**

1. **Choose each subcontract's form by the subcontractor's own economics**, not by your own form or by habit (Part 6, step 6).
2. **Do not charge your fee on other firms' margins** without knowing it (Section 9).
3. **Manage the interfaces.** You bear them, and pass most of their cost to the client. Price coordination in your own team's targets (Part 5 §5).
4. **Watch tier 2.** Your exposure to failure there is real and invisible (Section 5).

**For tier-1 contractors.**

1. **Match the forms below to the form above.** Remeasured above means remeasured below. Cost-reimbursed above means a fixed price below shifts all risk to the smallest firm.
2. **Your subcontractors' failure is your cost** (Section 5).

**For tier-2 firms.**

1. **Price the risk you are given.** Know your equity relative to it.
2. **Ask for the form that fits your size.** Where your risk is a large share of your equity, propose a target share, or a fixed fee with KPIs.

**For the industry.** The mix of forms shapes which firms can grow, which skills are rewarded, and where failure happens. Moving risk and finance to the parties with the deepest pockets is not generosity. It lowers the price of every project by the risk premiums and finance costs it removes.

---

## 14. Limits

- **Every input is illustrative:** the firms, values, equities, uncertainties, costs of money, and the rules for failure and replacement. The model shows mechanisms, not forecasts.
- **Deviations are independent across firms.** In reality, shared causes (ground conditions, weather, design changes) correlate them, which makes contagion worse.
- **Compensation events are not modelled separately.** Under every form, client-caused change is passed to the client. The model covers the risk each form leaves with the contractor.
- **Relationships, reputation and law** shape how firms actually respond (Parts 4 §7, 6 §9; Paper §14.15).

`make_scenario.py` recomputes every number and figure from new inputs. It can be re-run with a real project's chain, firm by firm.

**Next: Part 8, each option through the three trade models (Working Paper No. 9).** It explains why the network went wrong. Each form is a price system, with a factor intensity of its own: fixed prices use equity and working capital intensively, and targets and open books use contract-management labour. Each firm therefore has a comparative advantage in forms, set by its equity, its cost of money and its scale. Part 8 reproduces every re-designed form of Section 12 from that endowment alone, and shows that the network as designed traded against comparative advantage.

---

## References

- *Comparative Advantage Inside and Between Firms* (Working Paper No. 1), especially Sections 12.2, 13.2–13.12, 14.3, 15.10–15.14.
- Parts 1 to 6 of this series: Working Paper No. 2, Working Paper No. 3, Working Paper No. 4, Working Paper No. 5, Working Paper No. 6, Working Paper No. 7.
- NEC4 Engineering and Construction Contract and Engineering and Construction Subcontract (2017, with amendments). London: Thomas Telford.
- Housing Grants, Construction and Regeneration Act 1996, as amended by the Local Democracy, Economic Development and Construction Act 2009.
- Spengler, J. J. (1950). "Vertical Integration and Antitrust Policy." *Journal of Political Economy* 58(4), 347–352.
- Williamson, O. E. (1985). *The Economic Institutions of Capitalism*. New York: Free Press.
