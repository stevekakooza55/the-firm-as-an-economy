# NEC4 Option F through the Economics of the Firm

### Part 5 of a series reading each NEC4 main option clause by clause through *Comparative Advantage Inside and Between Firms*

<!-- working-paper front matter: start -->

**The Firm as an Economy Working Papers, No. 6** · Version 1.0 · 30 November 2026

**Steve Kato William Kakooza**, Magnaris Consulting Ltd, United Kingdom · Contact: <stevekakooza55@gmail.com>

| | |
|---|---|
| **Keywords** | NEC4; construction contracts; contract choice; risk allocation; incentive contracts; working capital; supply chains; theory of the firm; Option F; management contract; double marginalisation |
| **JEL classification** | D86, D81, L14, L74, H57, G32 |
| **Cite as** | Kakooza, S. K. W. (2026). *NEC4 Option F through the Economics of the Firm*. The Firm as an Economy Working Papers, No. 6, version 1.0. &lt;DOI or SSRN link, once posted&gt;. |
| **Licence** | © 2026 Steve Kato William Kakooza. Released under the Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International licence (CC BY-NC-ND 4.0): https://creativecommons.org/licenses/by-nc-nd/4.0/. You may share it with credit to the author, but not use it commercially or distribute changed versions without permission. |
| **Status** | Working paper, circulated for discussion and comment. Comments are welcome. |
| **Numbers** | Every numerical example is illustrative. None comes from a real project, client or employer. The scripts that reproduce every figure and number in the series are available at &lt;repository link&gt;. |

<!-- source: Economics - NEC4 Option F.md; sha256 dadcc540ad0329d5e11f77738926ca26837377f35033f72ec413d753d04bcc21 -->
<!-- working-paper front matter: end -->

---

## Abstract

Parts 1 to 4 followed the contractor's share of the cost of the work it does. **Option F, the management contract, changes what the contractor does.** It manages the work; trade contractors carry it out under their own subcontracts. The contractor itself does only the work the Contract Data says it will. It is paid its Defined Cost, mostly its payments to subcontractors, plus the Fee. In the Paper's terms the client buys **coordination capability, not production** (Paper §14.4, §15.3). Four economic questions replace the share.

1. **Who bears the risk inside the packages?** The trade contractors do, under their own forms, and the client can **choose each package's form**. Putting each package on its best form instead of Option A cuts the package risk premiums from £94k to £55k on the reference project.
2. **Who bears the risk between the packages?** Under a general contract the main contractor bears interface disruption, and so has every reason to coordinate. Under Option F the client bears it. A manager paid a percentage fee on cost *gains* when disruption raises cost. Interface cost is £360k with a general contractor coordinating, £390k with a manager rewarded by key performance indicators, and £480k with a manager given no reason to coordinate.
3. **Who keeps the gains from buying?** A general contractor keeps its buying margin: £252k on £8.4m of packages. Under Option F those gains can pass to the client, but only if the client controls the buying. Otherwise the percentage fee rewards dearer packages, which costs £185k at 2% high.
4. **What happens to the chain?** Option F removes a tier, so it removes one layer of margin and one payment lag. That is the double-marginalisation saving of vertical economics.

On the reference project a general contract costs **£1,209k** in risk, interface disruption, buying, finance and administration. Option F costs:

- **£1,029k** with client-led buying and key performance indicators;
- **£897k** if each package is also let on its best form;
- **£1,304k** with a percentage fee, no buying control and no indicators, which is worse than the general contract.

**Option F is a management tool that pays only if the client manages the manager.**

---

## Contents

1. [Purpose and method](#1-purpose-and-method)
2. [What Option F is: the clauses that make it](#2-what-option-f-is-the-clauses-that-make-it)
3. [What the client buys: coordination](#3-what-the-client-buys-coordination)
4. [Risk inside the packages: one form per package](#4-risk-inside-the-packages-one-form-per-package)
5. [Risk between the packages: interfaces and the incentive to coordinate](#5-risk-between-the-packages-interfaces-and-the-incentive-to-coordinate)
6. [Buying the packages: who keeps the gain](#6-buying-the-packages-who-keeps-the-gain)
7. [The arrangements compared](#7-the-arrangements-compared)
8. [How many packages?](#8-how-many-packages)
9. [Money and information](#9-money-and-information)
10. [The manager's, the trade contractors' and the client's economies](#10-the-managers-the-trade-contractors-and-the-clients-economies)
11. [Propagation: a flatter chain, a divided industry](#11-propagation-a-flatter-chain-a-divided-industry)
12. [Clause register](#12-clause-register)
13. [Options A to F side by side](#13-options-a-to-f-side-by-side)
14. [Design rules, tests and the end of the series](#14-design-rules-tests-and-the-end-of-the-series)

[Notation](#notation) · [References](#references)

**Figures.** F1. The arrangements compared (Section 7) · F2. How many packages (Section 8). The figures and every number in this paper come from `make_option_f.py` in the `economics-nec-figures` folder. All inputs are illustrative.

---

## 1. Purpose and method

The same five questions as Parts 1 to 4:

1. **Risk.** Which parts of the unit cost does the option put on the contractor, and is that the party that bears each at lower cost?
2. **Incentives.** What share of each pound saved or lost does the contractor keep, and what effort does that buy?
3. **Money and information.** When is the contractor paid, who therefore finances the work, and what does each party learn about the other's costs?
4. **The firms' economies.** What does the option do to each firm's labour, capital, money and arrangement economies?
5. **Propagation.** What happens when the option is passed down the chain, in the short and the long run?

The project is the reference project of the series (£10m price, £9m of cost, 12 months). It is split into **eight trade packages of £1.05m each**, plus £0.6m of management, site services and work the manager does itself. Four packages are well defined (cost uncertainty 5%); four are uncertain (20%). The trade contractors are small firms with about £1m of equity each.

The comparison is with a **general contract**: an Option A main contract whose contractor lets the same eight packages on Option A subcontracts, which is the most common alternative.

---

## 2. What Option F is: the clauses that make it

| Clause or definition | What it does |
|---|---|
| **Clause 20 (Option F)** | The contractor manages its design, the provision of Site services, and the construction and installation of the works. It subcontracts them, except the work the Contract Data says it will do itself. |
| **Defined Cost (Option F)** | The amounts due to subcontractors for the work subcontracted, plus the cost of the components in the Schedule of Cost Components for the work the contractor does itself. |
| **The Price for Work Done to Date** | The Defined Cost the Project Manager forecasts the contractor will have paid before the next assessment date, plus the Fee. As in Options C to E, payment follows cost. |
| **The Fee** | The fee percentage applied to Defined Cost, so it applies to every pound paid to the trade contractors. |
| **Disallowed Cost** | Applies as in Options C to E: cost not justified by records, cost that should not have been paid, and the other listed items. |
| **Clause 26** | The contractor submits the proposed subcontract documents for acceptance. Under Option F this clause is the client's main lever on almost all of the cost. |
| **Clause 52** | Accounts and records of Defined Cost, open to inspection. |
| **Clauses 60 to 66** | Compensation events change the Completion Date and Key Dates. As in Option E, the price follows cost. Changes to the trade packages are priced *within the subcontracts*, under their own forms. |

**No share and no target.** Like Option E, Option F has no Contractor's share. Unlike Option E, almost none of the cost is the contractor's own work: it is the trade contractors' prices, set under their own contracts. **How the contractor's own management staff are paid** (through Defined Cost for the work it does itself, or within the Fee) depends on the Contract Data. Check it against the edition in use. This paper treats the manager's own costs as part of the £0.6m it does itself.

**Secondary options that matter most:** X20 (key performance indicators), X5, X6 and X7 (time), X12 (multiparty collaboration, which can bind the trade contractors into shared objectives).

---

## 3. What the client buys: coordination

**The client buys coordination capability.** Paper §14.4 identified the management contract as the case in which the buyer is buying coordination capability rather than production capability. Paper §15.3 predicted what that does to the supplier: it builds planning, procurement and interface management, and its own production capability shrinks.

**The vertical boundary moves twice.**

- **Production moves out**, to the trade contractors, each specialised in its own trade. That is the vertical disintegration of Paper §13.2, carried as far as it goes.
- **Ownership of the bundle moves in**, to the client. Under a general contract the main contractor owns the bundle of packages: it prices the whole, bears the risk between the parts, and keeps what it saves. Under Option F the client owns the bundle and hires the manager to run it.

**Option F splits the general contractor's job into three parts** and allocates each separately:

| The general contractor's job | Under Option F it goes to |
|---|---|
| Producing the work | The trade contractors, under their own forms |
| Bearing the risk of the whole, including the interfaces | The client |
| Coordinating the parts | The manager, for the Fee |

The economics of Option F come from whether each part has gone to the party that does it best (Paper §14.3), and whether the incentives that held the three together under one firm can be rebuilt between three parties.

---

## 4. Risk inside the packages: one form per package

**The advantage.** Under a general contract, the main contractor usually lets its packages back-to-back on its own form, so every package bears the same form whatever its risk (Part 1 §11). Under Option F the client, through clause 26 and the manager, chooses **each package's form separately**. The best share of Part 1 §6, $s^* = 1/(1 + \gamma k\sigma^2)$, can then be applied package by package.

For the reference packages (trade contractors with £1m of equity, $\gamma = 1$):

| Package | Option A: risk premium | Best share | Lost effort and risk premium on the best form |
|---|---:|---:|---:|
| Well defined ($\sigma$ = 5%) | £1.4k | 0.95 | £1.3k |
| Uncertain ($\sigma$ = 20%) | £22.1k | 0.57 | £12.6k |
| **All eight** | **£94k** | | **£55k** |

**Putting each package on its form** (Option A or B for the well-defined ones, Option C or D with a share of about 0.6 for the uncertain ones) **cuts the cost of package risk by £39k.** The saving is largest where the packages are uncertain and the trade contractors small. That is where a general contract's single form serves the chain worst.

**The manager bears almost none of this risk.** It is paid its cost. So the risk premium a general contractor prices for holding the whole (Part 1 §6) disappears from the manager's price. The risk does not disappear. It moves to the client, who bears it cheaply (Part 4 §3), and to the trade contractors, who bear only their own packages.

---

## 5. Risk between the packages: interfaces and the incentive to coordinate

**Interfaces are where the packages interact.** Paper §13.8 showed that the value of a system lies partly in what its parts do to each other, the interaction terms $I_{ij}$. With $n$ packages there are $n(n - 1)/2$ pairs. On a building or an engineering project many of them interact: the frame and the cladding, the services and the ceilings, the controls and everything they control. **Disruption at an interface** (one package delaying or obstructing another) is negative emergence. Paper §13.8 priced the buffer against it.

**Who bears interface cost.**

- **Under a general contract, the main contractor does.** A trade contractor delayed by another claims from the main contractor, who has priced the whole. Its share of interface cost is 1, so it has every reason to coordinate.
- **Under Option F, the client does.** A trade contractor delayed by another claims under its own subcontract. That claim becomes Defined Cost, and the client pays it, *plus the Fee*. The manager's effective share of interface cost is $-f$: disruption raises its fee.

**The model.** On the reference project, uncoordinated disruption across the active interfaces is expected to cost **£480k**. Coordination effort reduces it, at a rising cost (the same effort model as before; full effort halves it):

| Who coordinates, and why | Disruption avoided | Interface cost plus cost of coordination effort |
|---|---:|---:|
| A general contractor bearing interface cost (share 1) | £240k | **£360k** |
| A manager rewarded by key performance indicators worth a share of 0.5 | £120k | **£390k** |
| A manager on a percentage fee with no indicators | £0 | **£480k** |

**This is Option F's central weakness.** Separating the bearing of risk from the work of coordinating it removes the coordinator's reason to coordinate. **The general contractor's single firm held the incentive inside one boundary. Option F must rebuild it by contract.** The tools are:

- **Key performance indicators (X20)** on programme, interfaces and disruption, which price coordination directly;
- **a fee that does not grow with cost:** a fixed or capped fee, by Z clause, as in Part 4 §4;
- **X12 (multiparty collaboration)**, which can bind the trade contractors into shared objectives, so that each also has a reason to help the others;
- **reputation** with a client who places repeat work (Part 4 §7).

---

## 6. Buying the packages: who keeps the gain

**Under a general contract**, the main contractor prices the packages at tender from its own estimates, then buys them competitively after award. The difference, its **buying margin**, is its to keep. At 3% on £8.4m of packages that is **£252k**, paid by the client inside the main contract price.

**Under Option F**, the packages are paid at what they actually cost. If they are bought competitively, the client keeps the buying gain. But the manager's fee is a percentage of what the packages cost, so **the manager has no reason to buy well**, the same problem as Option E (Part 4 §11). Packages bought just 2% above competitive prices cost the client **£185k**, including the Fee on the excess.

**So the buying gain goes to the client only if the client controls the buying**: through clause 26, by setting or approving the tender lists, attending openings, or requiring competition for every package above a threshold. Without that control, Option F can be dearer to buy than a general contract.

**Double marginalisation.** Each tier in a chain prices above its own marginal cost. When tiers stack, the margins compound, and the final price is higher than one integrated firm would charge (Spengler, 1950). Option F removes a tier: the trade contractors deal, in effect, with the client. The manager's fee replaces the general contractor's margin *and its risk premium*, because the manager bears no risk to price.

---

## 7. The arrangements compared

Four arrangements for the same project. Each is costed by package risk, interface disruption and coordination effort, buying, working-capital finance, and administration by the contractor or manager and the client:

| Arrangement | Package risk | Interfaces | Buying | Finance | Administration | **Total** |
|---|---:|---:|---:|---:|---:|---:|
| General contract: Option A main contract, Option A packages | £99k | £360k | £252k | £302k | £195k | **£1,209k** |
| Option F, Option A packages, client-led buying, key performance indicators | £94k | £390k | £0 | £238k | £308k | **£1,029k** |
| Option F, best form per package, client-led buying, key performance indicators | £55k | £390k | £0 | £133k | £319k | **£897k** |
| Option F, percentage fee, no buying control, no indicators | £94k | £480k | £185k | £238k | £308k | **£1,304k** |

![Figure F1: the arrangements compared](../economics-nec-figures/figF1-arrangements.png)

*Figure F1. Option F beats a general contract by recovering the buying margin, removing a payment lag, and letting each package carry its own form. It loses on coordination and administration. Without control of the buying and a price on coordination, it is the dearest arrangement of the four.*

**What the comparison says.**

- **Option F, well run, beats the general contract by £180k, and by £312k with forms chosen per package.** The gains come from three places: the buying margin returned to the client, one fewer payment lag, and target forms where packages are uncertain, which also pay as cost is incurred.
- **Option F, run passively, is the dearest arrangement.** A percentage fee, no buying control and no indicators make it £95k dearer than the general contract.
- **Administration is Option F's price.** The manager runs eight procurements and eight subcontracts on an open book. The client must decide the packaging, approve the subcontracts and audit the cost (about 420 and 140 hours per £1m, against 295 and 60 under Option A).

---

## 8. How many packages?

**The trade-off.** Splitting the work into more packages lets each be let to a closer specialist, with more competition. That is the gain from specialisation and the extent of the market (Paper §13.5). But the number of interfaces grows with the *square* of the number of packages. With $n$ packages, half of whose pairs interact:

$$
\boxed{\text{Net value}(n) = V\,g\left(1 - \frac{1}{n}\right) - c_I\,\frac{n(n - 1)}{4}\,(1 - \eta)}
$$

where:

- $V$ is the value of the packaged work;
- $g$ is the most that specialisation can save;
- $c_I$ is the expected disruption per interacting pair before coordination;
- $\eta$ is the share of that disruption that coordination removes.

**Derivation.** The specialisation gain rises towards $Vg$ with diminishing increments as packages narrow. The number of pairs is $n(n - 1)/2$, half of which interact, giving $n(n - 1)/4$ active interfaces, each costing $c_I(1 - \eta)$ after coordination.

With $V = £8.4$m, $g = 6\%$, $c_I = £12$k:

| Coordinator | $\eta$ | Best number of packages | Net value at best | Net value at 8 packages | Splitting stops paying at |
|---|---:|---:|---:|---:|---:|
| A general contractor bearing interface cost | 0.50 | 6 | £375k | £357k | 19 packages |
| A manager with interface indicators | 0.25 | 5 | £358k | £315k | 15 packages |
| A manager with no reason to coordinate | 0 | 5 | £343k | £273k | 13 packages |

![Figure F2: how many packages](../economics-nec-figures/figF2-number-of-packages.png)

*Figure F2. Splitting the work pays only as far as coordination can hold it. The best number of packages moves little, but the cost of splitting too far rises much faster when no one has a reason to coordinate.*

**What this says.** The decision on packaging is itself an economic design. **Under Option F the client makes it**, and must make it knowing that its manager's incentive to coordinate is weaker than a general contractor's. The rule is to package *less finely* under Option F than under a general contract, unless coordination is priced.

---

## 9. Money and information

**Money.**

- **The manager is paid as cost is incurred**, so it finances almost nothing.
- **The trade contractors are paid under their own forms,** one tier closer to the client than under a general contract. Their lag shortens from 2.75 to 2.25 months on Option A packages, and to about a week on target packages.
- **Finance falls** from £302k under the general contract to £238k under Option F with Option A packages, and £133k with target forms for the uncertain packages.
- **Barriers to entry fall,** both for the manager, which needs little balance sheet, and for trade contractors on target forms.

**Information.**

- **The client sees every package's price** and, on target packages, its cost. That gives it a market view of each trade that no other option provides: what the market charges for each trade, package by package. It is learning in the Paper's sense (§13.7), held by the client, and it improves every future packaging decision and estimate.
- **The manager holds little private information.** Its own cost is small and visible.
- **What the manager keeps is coordination know-how.** It learns which interfaces fail and how to prevent it. That is its comparative advantage, and the asset that wins it the next management contract.

---

## 10. The manager's, the trade contractors' and the client's economies

**The manager.**

| Economy | Under Option F |
|---|---|
| Labour | Almost entirely coordination: package managers, planners, procurement and subcontract administration, design coordination, interface management. In Heckscher-Ohlin terms (Paper §9.6), a management contractor is a firm abundant in **coordination labour**, and Option F work is intensive in it. |
| Capital | Light: coordination systems (programme, design-coordination models, procurement databases). Production plant is the trade contractors'. |
| Money | Very light: paid as cost is incurred. |
| Arrangement | The organisation mirrors the **packages and their interfaces** (Paper §15.6). Teams sit at the interfaces, where the coordination work is. |
| Binding resource | Experienced package managers and planners: about 420 hours per £1m. Firm X's four commercial and planning staff could manage only £1.33m a month on their own. |

**The trade contractors.**

- They deal one tier closer to the client, with shorter payment lags, and under a form chosen for their package.
- They specialise: each trade contractor's work is its comparative advantage (Paper §7.2), and Option F lets it compete for that work directly.
- They carry the production risk of their own package, priced for their own size, so the form chosen for them matters most to them (Section 4).

**The client.** Option F gives the client the largest strategic role of any option:

- **the packaging decision** (Section 8);
- **the choice of form for each package** (Section 4);
- **control of the buying** (Section 6);
- **the price on coordination**: key performance indicators and the fee structure (Section 5);
- **bearing interface risk**, and auditing the open book.

Its binding resource is **senior commercial and technical judgement** (about 140 hours per £1m, against 60 under Option A). A client without that capability should not use Option F. It would be paying for coordination while doing the coordinating itself.

---

## 11. Propagation: a flatter chain, a divided industry

**A flatter chain.** Under a general contract, £1 of client spend becomes about £2.12 of contracts through two tiers ($\chi = 2.12$, Paper §15.14). Under Option F the trade packages sit directly beneath the manager, and the manager does little work itself. The chain is one tier shallower. **One fewer layer of margin, one fewer payment lag, and one fewer back-to-back form** to pass the wrong risk down. Each package's form is chosen, not inherited.

**The short run.** Package managers and procurement staff bind, on the manager's side and the client's. Trade contractors, now facing the client's buying directly, see sharper competition.

**The long run, across the industry.** An industry that uses Option F widely divides into two kinds of firm:

- **Managers**, abundant in coordination labour and light in capital. They compete on coordination know-how and reputation.
- **Specialist trade contractors**, abundant in production skill and specific plant. They compete on productivity within their trade.

That is the Paper's vertical disintegration (§13.2) and Heckscher-Ohlin specialisation (§9.7) at industry scale. Three consequences follow.

- **Stolper-Samuelson (Paper §12.2).** The return to coordination skills rises by more than the change in the price of the work that uses them. The return to the general contractor's integrating skill, pricing and bearing the whole, falls.
- **Risk moves down to small firms.** Production risk sits with the trade contractors. If the client lets their packages on fixed-price forms by habit, the risk premiums of Part 1 §11 reappear in the smallest firms. Option F's promise of the right form per package is kept only if clients use it.
- **The managers' know-how can wear away.** A manager that never produces loses touch with production. Its ability to coordinate depends on knowing how the trades actually work, and that knowledge was built by doing (Paper §13.7). An industry of pure managers risks coordination that no longer understands what it coordinates. Keeping some self-delivered work (the work the Contract Data says the manager will do itself) is one defence.

---

## 12. Clause register

| Clause | Economic function | Sub-economy it acts on | How it propagates |
|---|---|---|---|
| Clause 20 (Option F): manage and subcontract | Separates coordination from production; the client buys coordination | Firm economy (the boundary) | Flattens the chain by one tier |
| Work the contractor does itself (Contract Data) | Keeps some production inside the manager | Labour; learning | Protects the manager's production know-how |
| Defined Cost (Option F): payments to subcontractors plus own work | The client pays the packages' actual prices | Money; information | Package prices visible to the client |
| Price for Work Done to Date | Pays as cost is incurred | Money | The manager finances almost nothing |
| The Fee (a percentage) | Effective share $-f$ on all package cost, including interface claims | Firm economy | Rewards dearer packages and more disruption unless controlled |
| Disallowed Cost; clause 52 | Enforcement of the open book | Client labour (audit) | Applies to the manager's own costs and payments |
| Clause 26 | The client's lever on buying and on each package's form | Firm economy | **The main control on propagation under Option F** |
| 60 to 66 Compensation events | Change time; changes to packages are priced inside the subcontracts | Firm economy | Interface claims flow up as Defined Cost |
| X20 Key performance indicators | Prices coordination, which the Fee does not | Labour (where the manager's effort goes) | Can be mirrored in the packages |
| X12 Multiparty collaboration | Binds trade contractors into shared objectives | Arrangement level | Rebuilds across firms the incentive a general contractor held inside one |
| X5, X6, X7 | Price time | Firm economy | Passed into the packages |
| Z clause: a fixed or capped fee | Removes the gain from dearer packages and from disruption | Firm economy | Should be the default for Option F |

---

## 13. Options A to F side by side

| | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| What the client buys | A priced output | A remeasured output | Output against a target | As C, remeasured | Capability by the hour | **Coordination** |
| Contractor's nominal share | 1 | 1 | Chosen | Chosen | 0 | 0, on almost no own work |
| Effective share at a 10% fee | 1 | 1 | $s(1.1) - 0.1$ | $s(1.1) - 0.1$ | −0.10 | −0.10, applied to every package and every interface claim |
| Who bears production risk | Contractor | Contractor (unit cost) | Shared | Shared (unit cost) | Client | **Trade contractors, on forms the client chooses** |
| Who bears interface risk | Contractor | Contractor | Shared | Shared | Client | **Client** |
| Who keeps buying gains | Contractor | Contractor | Mostly client | Mostly client | Client, if controlled | **Client, if controlled** |
| Who finances work in progress | Contractor | Contractor | Client | Client | Client | Client and trade contractors (shorter lags) |
| Main hidden behaviour | Front-loading | Rate loading | Target creep; padding | Target creep; padding | Slack; self-supply | **Passive buying; no coordination** |
| Main defence | Short activities; X14 | Accurate bill; 60.4 | Bands; audit | Bands; audit | Fixed fee; staging; reputation | **Client-led buying; KPIs; fixed fee; forms per package** |
| Hours per £1m (contractor + client) | 295 + 60 | 310 + 110 | 345 + 130 | 375 + 160 | 330 + 150 | **420 + 140** |
| Chain depth | Deep, back-to-back | Deep | Deep, shares by tier | Deep | Deep | **One tier shallower** |
| Efficient when | Scope stable; contractor large | Client designs; quantities uncertain | Uncertain work; target can be set | As C, measurable design | Scope unknown; speed; best staged | **Many trades; a capable client; buying controlled; coordination priced** |

---

## 14. Design rules, tests and the end of the series

**For clients choosing Option F.**

1. **Use Option F only if you can manage the manager.** You will decide the packaging, the forms, the buying and the price of coordination. Without that capability, a general contract is cheaper (Section 7).
2. **Control the buying.** Set or approve tender lists, and require competition above a threshold, through clause 26. That is where Option F recovers the general contractor's margin.
3. **Price coordination.** Use key performance indicators on programme and interfaces, a fixed or capped fee, and X12 where the trades are closely coupled. Without them, the manager gains from disruption.
4. **Choose each package's form by its own economics:** Option A or B for well-defined packages, C or D for uncertain ones, with the share set by the trade contractor's size (Section 4).
5. **Package less finely than you would under a general contract**, unless coordination is priced (Section 8).
6. **Keep some work with the manager**, so it keeps its production know-how.

**For management contractors.**

1. **Your product is coordination.** Measure it, offer to be paid for it, and build the reputation that brings the next contract.
2. **Offer a fixed fee.** It removes the client's main reason to distrust you.
3. **Keep some production capability.** It is what makes your coordination credible.

**What to test.**

- the buying margins general contractors actually achieve against tender allowances;
- the cost of interface disruption on comparable projects let each way;
- administration hours for managers and clients;
- package prices under client-led and manager-led buying.

`make_option_f.py` recomputes every number from new inputs.

**The series so far.** Five parts have read the six NEC4 main options through one framework, with one reference project and one chain:

| Option | Part | The single most important economic fact |
|---|---|---|
| A | 1 | A share of 1 buys full effort but prices all the risk; the contractor becomes a lender |
| B | 2 | Remeasurement moves quantity risk to the client, who controls the design; rates become the price system |
| C and D | 3 | The share becomes a choice, eroded by the fee: "50/50" is really 45/55 |
| E | 4 | A share of zero, made negative by the fee; justified only by speed and an unknown scope, and best staged |
| F | 5 | The client buys coordination, and must rebuild by contract the incentives a general contractor held inside one firm |

**The synthesis is Part 6** (Working Paper No. 7), and Part 7 (Working Paper No. 8) applies it to a whole supply chain. The synthesis is one decision procedure that, from a project's measurable characteristics, chooses the main option, the share, the fee structure, the secondary options and the form of each subcontract. Its inputs are those defined across Parts 1 to 5:

- cost uncertainty and its split between quantity and unit cost;
- the contractor's equity;
- the cost of money on each side;
- the volume of change;
- the cost of delay;
- the number of packages and how they interact;
- the client's own capability.

---

## Notation

As in Parts 1 to 4, plus:

| Symbol | Meaning |
|---|---|
| $n$ | Number of trade packages |
| $V,\;g$ | Value of the packaged work, and the most that specialisation can save |
| $c_I,\;\eta$ | Expected disruption per interacting pair of packages before coordination, and the share coordination removes |

---

## References

- *Comparative Advantage Inside and Between Firms* (Working Paper No. 1), especially Sections 7.2, 9.6, 9.7, 12.2, 13.2, 13.5, 13.7, 13.8, 14.3, 14.4, 15.3, 15.6 and 15.14.
- Parts 1 to 4 of this series: Working Paper No. 2, Working Paper No. 3, Working Paper No. 4, Working Paper No. 5.
- NEC4 Engineering and Construction Contract (2017, with amendments). London: Thomas Telford. Core clauses; Main Option F; Secondary Options X5, X6, X7, X12 and X20.
- NEC4 Engineering and Construction Subcontract (2017). London: Thomas Telford.
- Spengler, J. J. (1950). "Vertical Integration and Antitrust Policy." *Journal of Political Economy* 58(4), 347–352.
- Holmström, B. and Milgrom, P. (1987). "Aggregation and Linearity in the Provision of Intertemporal Incentives." *Econometrica* 55(2), 303–328.
- Williamson, O. E. (1985). *The Economic Institutions of Capitalism*. New York: Free Press.

*Clause references are to NEC4 as published in 2017. Check them against the edition and amendments used in a particular contract, particularly how the contractor's own management costs are paid under Option F.*
