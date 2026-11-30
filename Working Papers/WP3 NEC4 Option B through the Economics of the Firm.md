# NEC4 Option B through the Economics of the Firm

### Part 2 of a series reading each NEC4 main option clause by clause through *Comparative Advantage Inside and Between Firms*

<!-- working-paper front matter: start -->

**The Firm as an Economy Working Papers, No. 3** · Version 1.0 · 30 November 2026

**Steve Kato William Kakooza**, Magnaris Consulting Ltd, United Kingdom · Contact: <stevekakooza55@gmail.com>

| | |
|---|---|
| **Keywords** | NEC4; construction contracts; contract choice; risk allocation; incentive contracts; working capital; supply chains; theory of the firm; Option B; bill of quantities; remeasurement |
| **JEL classification** | D86, D81, L14, L74, H57, G32 |
| **Cite as** | Kakooza, S. K. W. (2026). *NEC4 Option B through the Economics of the Firm*. The Firm as an Economy Working Papers, No. 3, version 1.0. &lt;DOI or SSRN link, once posted&gt;. |
| **Licence** | © 2026 Steve Kato William Kakooza. Released under the Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International licence (CC BY-NC-ND 4.0): https://creativecommons.org/licenses/by-nc-nd/4.0/. You may share it with credit to the author, but not use it commercially or distribute changed versions without permission. |
| **Status** | Working paper, circulated for discussion and comment. Comments are welcome. |
| **Numbers** | Every numerical example is illustrative. None comes from a real project, client or employer. The scripts that reproduce every figure and number in the series are available at &lt;repository link&gt;. |

<!-- source: Economics - NEC4 Option B.md; sha256 31dbc8c24b7102d44d69c7adbc5201dc6ede483ea9eba8331bcfea72285ce5e9 -->
<!-- working-paper front matter: end -->

---

## Abstract

Part 1 showed that Option A gives the contractor a share of 1 in every pound saved or lost, and that this carries three hidden prices: a risk premium, a working-capital cost, and a gap between tender and outturn. **Option B, the priced contract with a bill of quantities**, keeps the contractor's share of 1 on the *cost of each unit* of work. But it remeasures the *quantities*, so quantity risk passes to the client. That one change sets off five others.

1. **The contractor's risk premium falls.** Only the unit-cost part of the cost uncertainty remains with it. In the reference cases the premium falls by a third to two-thirds, and by £583k for a small subcontractor on uncertain work.
2. **Rates become the price system.** Fixing the total at tender does not fix the outturn, so a contractor that expects quantities to move can load its rates and earn more without changing its tender.
3. **Clause 60.4 reprices a rate when a change in quantity changes the unit cost.** In economic terms it corrects the fixed cost hidden inside a rate (the Paper's $AC = F/Q + v$).
4. **Cash flow improves.** Work is paid as it is measured, which cuts working capital by a third against two-month activities under Option A.
5. **Measurement becomes a factor of production.** It is a skill specific to each method of measurement, and both parties must employ it.

Passed down the supply chain, Option B carries **£262k of hidden cost (2.6% of the client's price)**, against £413k (4.1%) under Option A. About £45k of extra measurement labour partly offsets that saving.

Option B is the efficient choice when the client's design is complete enough to measure but the quantities are uncertain. It also commits the client to keeping the design, which places the boundary between design and construction *between* two firms. Interactions between design and buildability then cross a firm boundary that no rate captures.

---

## Contents

1. [Purpose and method](#1-purpose-and-method)
2. [What Option B is: the clauses that make it](#2-what-option-b-is-the-clauses-that-make-it)
3. [Risk: splitting cost into quantity and unit cost](#3-risk-splitting-cost-into-quantity-and-unit-cost)
4. [Incentives: a share of 1 on unit cost, and of 0 on quantity](#4-incentives-a-share-of-1-on-unit-cost-and-of-0-on-quantity)
5. [Rates as the price system: loading and money](#5-rates-as-the-price-system-loading-and-money)
6. [When Option B is the efficient choice](#6-when-option-b-is-the-efficient-choice)
7. [Clause 60.4: the fixed cost inside a rate](#7-clause-604-the-fixed-cost-inside-a-rate)
8. [Information and the vertical boundary of design](#8-information-and-the-vertical-boundary-of-design)
9. [The contractor's economies](#9-the-contractors-economies)
10. [The client's economies](#10-the-clients-economies)
11. [Propagation: down the chain and across the industry](#11-propagation-down-the-chain-and-across-the-industry)
12. [Clause register](#12-clause-register)
13. [Options A and B side by side](#13-options-a-and-b-side-by-side)
14. [Design rules, tests and what comes next](#14-design-rules-tests-and-what-comes-next)

[Notation](#notation) · [References](#references)

**Figures.** B1. Remeasurement and the risk premium (Section 3) · B2. The fixed cost inside a rate and clause 60.4 (Section 7) · B3. Propagation, Options A and B (Section 11). The figures and every number in this paper come from `make_option_b.py` in the `economics-nec-figures` folder. All inputs are illustrative.

---

## 1. Purpose and method

This part asks the same five questions as Part 1 (Part 1 §1):

1. **Risk.** Which parts of the unit cost does the option put on the contractor, and is that the party that bears each at lower cost?
2. **Incentives.** What share of each pound saved or lost does the contractor keep, and what effort does that buy?
3. **Money and information.** When is the contractor paid, who therefore finances the work, and what does each party learn about the other's costs?
4. **The firms' economies.** What does the option do to each firm's labour, capital, money and arrangement economies?
5. **Propagation.** What happens when the option is passed down the chain, in the short and the long run?

It uses the same reference contract (£10m, £9m of cost, 12 months; a contractor borrowing at 12% and a public client at 4%), the same firm X, and the same three-tier supply chain. Every comparison with Option A is therefore like for like. "The Paper" is Working Paper No. 1; "Part 1" is Working Paper No. 2.

---

## 2. What Option B is: the clauses that make it

Under Option B the contractor prices a **bill of quantities**: items of work, each with a quantity, a rate and an amount, plus lump-sum items. The work is **remeasured**. The contractor is paid the rate for the quantity actually done, not for the quantity in the bill.

| Clause or definition | What it does |
|---|---|
| **The Bill of Quantities** and **the Prices** | The Prices are the lump sums, plus each rate multiplied by its quantity. The bill is prepared under the **method of measurement** named in the Contract Data, for example CESMM for civil engineering or NRM2 for building. |
| **The Price for Work Done to Date** | The quantity of work completed for each item multiplied by its rate, plus the completed proportion of each lump sum. Payment follows measured progress, not completed activities. |
| **Clause 55.1** | Information in the Bill of Quantities is not Scope or Site Information. The bill is a pricing document, not a statement of what to build. |
| **Clause 60.4** | A difference between the final total quantity and the bill quantity for an item is a compensation event if all three of these hold: the difference does not come from a change to the Scope; it changes the Defined Cost per unit; and the rate multiplied by the final total quantity is more than 0.5% of the total of the Prices at the Contract Date. |
| **Clause 60.5** | A difference in quantity that delays Completion or a Key Date is a compensation event. |
| **Clause 60.6** | The Project Manager corrects mistakes in the bill that depart from the method of measurement or come from ambiguities or omissions. Each correction is a compensation event. |
| **Clause 60.7** | Where the bill is inconsistent with another document, the contractor is assumed to have taken the bill as correct. |
| **Defined Cost (Options A and B)** | Assessed with the Short Schedule of Cost Components. Used to price compensation events, not to pay for the work. |
| **Clauses 60 to 66** | As in Option A. Compensation events are assessed on forecast Defined Cost plus the Fee, and forecasts are not revised (clause 66.3). Where the parties agree, rates and lump sums may be used instead (clause 63). |

**What Option B does not have.** It has no Activity Schedule and no link between activities and the programme (clause 31.4 applies to Options A and C). It has no open book, no Disallowed Cost and no pain/gain share.

**Common secondary options** are the same as for Option A (Part 1 §2): X1, X5, X6, X7, X13, X14, X16, X18, X20 and Y(UK)2.

---

## 3. Risk: splitting cost into quantity and unit cost

**The split.** The cost of an item is its quantity times its unit cost, $C_j = q_j\,u_j$. The unit cost $u_j$ is the Paper's $w\,a_L + r\,a_K$ per unit of that item (Paper §14.3). If quantity and unit cost vary independently, the variance of the contractor's total cost has two parts:

$$
\boxed{\sigma^2 \approx \sigma_q^2 + \sigma_u^2}
$$

where $\sigma_q$ is the uncertainty that comes from quantities, and $\sigma_u$ the uncertainty in the cost of each unit (productivity and factor prices). **Derivation.** For a product of independent variables with small proportional variations, the proportional variance of the product is approximately the sum of the proportional variances. Summing across items gives the same split for the total.

**The allocation.**

| Risk | Option A | Option B | Where in Option B |
|---|---|---|---|
| Quantities within the design | Contractor | **Client** | Remeasurement; 60.4, 60.5 |
| Unit cost (productivity, factor prices) | Contractor | Contractor (unless X1) | The rates |
| Mistakes in the measured description | Contractor | **Client** | 60.6, 60.7 |
| Change to the Scope, physical conditions, weather, the client's own delays | Client | Client | 60.1 |
| Finance of work in progress | Contractor, on completed activities | Contractor, on measured work, with a shorter lag | Price for Work Done to Date |

**Against the Paper's principle** (Paper §14.3: each risk to the party that controls it, or bears it, at the lower cost):

- **Quantity risk.** It belongs with whoever controls the quantities. Under Option B that is usually the client, because the client's design produces the bill. The client is also larger and close to risk-neutral. So Option B passes this test, as long as the client really did design the work.
- **Unit-cost risk.** It stays with the contractor, which controls its methods. Option B passes here too.
- **Measurement mistakes.** They go to the party that wrote the bill. Option B passes, and the result is that the client must employ the measurement skill to write it well (Section 10).

**The risk premium.** The contractor now prices only $\tfrac{1}{2}\gamma\sigma_u^2$, not $\tfrac{1}{2}\gamma\sigma^2$. Using the reference cases of Part 1 §6, with the uncertainty split between quantity and unit cost:

| Contractor and design | $\sigma_q$ | $\sigma_u$ | Premium under Option A | Premium under Option B | Best share on unit cost |
|---|---:|---:|---:|---:|---:|
| Main contractor (£5m equity), well-defined design | 3% | 4% | £20k | £13k | 0.95 |
| Main contractor, uncertain quantities | 12% | 9% | £182k | **£66k** | 0.79 |
| Small subcontractor (£1m equity), well-defined design | 3% | 4% | £101k | £65k | 0.79 |
| Small subcontractor, uncertain quantities | 12% | 9% | £911k | **£328k** | 0.43 |

![Figure B1: remeasurement and the risk premium](../economics-nec-figures/figB1-risk-split.png)

*Figure B1. Remeasurement takes the quantity part out of the premium. The saving is largest where quantities are most uncertain and the contractor smallest.*

**The client takes on the quantity risk, but bears it cheaply.** For a large client it costs almost nothing in risk premium, because the client is close to risk-neutral. It does cost something in budgeting: the client must hold a contingency against final quantities, because its own outturn now moves with them.

---

## 4. Incentives: a share of 1 on unit cost, and of 0 on quantity

**On unit cost**, Option B keeps Option A's strength. The rate is fixed, so the contractor keeps every pound it saves per unit. The condition of Paper §14.11, $s\,\partial\Delta C/\partial e = g'(e)$ with $s = 1$, buys the efficient effort on productivity.

**On quantity**, the contractor's share is 0, or worse. It is paid for the quantity it does, so it gains nothing by reducing quantities, and it gains its margin on every extra unit. That does no harm where the contractor *cannot* change quantities, because the client's design fixes them. It does harm where the contractor *can*, through over-excavation, generous temporary works, or design it controls. **Option B gives no reason to economise on quantities.** That is one more reason it suits work designed by the client, not by the contractor.

**Quality and time** are left unpriced exactly as in Option A (Part 1 §4). So Option B needs the same testing and Defects regime (clauses 40 to 46), the same Supervisor, and X6 or X7 if time is to be priced.

---

## 5. Rates as the price system: loading and money

**Rates are the internal price system.** The contractor allocates its people and plant to items by the value each creates at the margin, rate times productivity (Paper §4.4, §15.2). Items with good rates attract its best people. Items with thin rates are starved.

**Rate loading.** Competition fixes the tender total *at the bill quantities*. It does not fix the outturn, which is paid *at the final quantities*. A contractor that expects some quantities to rise and others to fall can raise the rates on the first and lower those on the second, keeping the tender total unchanged. **Example:**

- **The bill.** Excavation 50,000 m³ at £12, concrete 4,000 m³ at £180, formwork 10,000 m² at £45: a tender of **£1,770k**.
- **The contractor's expectation.** Excavation will rise to 60,000 m³ and concrete fall to 3,600 m³.
- **The loading.** It adds £1.50 to the excavation rate and takes £18.75 off the concrete rate. The tender is still £1,770k.
- **The outturn.** £1,840.5k against £1,818.0k with balanced rates: **£22.5k more for exactly the same work**.

The gain is the sum over items of the change in rate times the difference between final and bill quantity:

$$
\boxed{\text{Gain from loading} = \sum_j \Delta r_j\,\big(q_j^{final} - q_j^{BoQ}\big)}
$$

Loading pays only where the contractor knows the quantities better than the bill does. So it is **the price of an inaccurate bill**, paid by the client that wrote it. Clause 60.4 does not correct it, because loading does not change the Defined Cost per unit. The client's defences are an accurate bill and a check of tendered rates against benchmarks before award.

**Money.** Under Option B the contractor is paid for measured work. It waits only for the next assessment date and for payment, plus a short delay while quantities are agreed. With a lag of about 1.5 months, work in progress is **£1.12m**, financed at 12% for **£135k** a year, against £202k under Option A with two-month activities (Part 1 §5). **Option B is less money-intensive than Option A.** Firms with dearer money can compete for it more easily. The finance is still held by the party with the dearer money: at the client's 4% it would cost £45k.

Front-loading still exists, through the preliminaries and the lump-sum items paid early. The same answer applies as in Part 1 §5: finance openly through X14 with a bond, rather than unsecured through the rates.

---

## 6. When Option B is the efficient choice

Part 1 §6 derived the best share, $s^* = 1/(1 + \gamma k\sigma^2)$. Under Option B the same model applies to the unit-cost risk alone: $s_u^* = 1/(1 + \gamma k\sigma_u^2)$. A share of 1 on unit cost is close to the best when $\gamma k\sigma_u^2$ is small. For the main contractor, $s_u^*$ is 0.95 on well-defined design and 0.79 on uncertain quantities (Section 3). Remeasurement has removed the part of the risk the contractor could neither control nor bear cheaply.

**Option B is the efficient choice when:**

1. **The client designs the work,** completely enough for it to be measured, so the client controls the quantities;
2. **The quantities are uncertain** (ground, earthworks, repair and renewal), so $\sigma_q$ is large and is better held by the client;
3. **The unit-cost risk is moderate** relative to the contractor's capacity to bear it;
4. **The bill can be written accurately,** so that loading and corrections under clause 60.6 stay small.

**When it is not.** Where the contractor designs, Option B pays it for quantities it chooses (Section 4). Where the design is incomplete, the bill cannot be accurate, so loading and corrections grow. Where unit costs themselves are very uncertain, a target cost is needed (Part 3).

---

## 7. Clause 60.4: the fixed cost inside a rate

**Why a rate holds fixed cost.** Many items carry costs that do not vary with quantity: mobilising plant, setting up a process, temporary works. When the contractor prices such an item at a single rate, it spreads its fixed cost $F$ over the bill quantity $q^{BoQ}$. The rate then contains $F/q^{BoQ}$ per unit. This is the Paper's average-cost formula, $AC = F/Q + v$ (Paper §13.5), applied to one item.

**What a change in quantity does.** Paid at the rate for the final quantity, the contractor recovers $F\,q^{final}/q^{BoQ}$ of its fixed cost, so it over- or under-recovers by

$$
\boxed{F\left(\frac{q^{final}}{q^{BoQ}} - 1\right)}
$$

**Example.** Excavation carries £200k of fixed cost spread over 50,000 m³, so £4 of each m³'s rate is fixed cost.

| Final quantity | Fixed cost recovered | Over (+) or under (−) recovery |
|---:|---:|---:|
| 35,000 m³ | £140k | **−£60k** |
| 50,000 m³ | £200k | 0 |
| 60,000 m³ | £240k | **+£40k** |

![Figure B2: the fixed cost inside a rate](../economics-nec-figures/figB2-quantity-rate.png)

*Figure B2. A rate that contains fixed cost under-recovers when quantities fall and over-recovers when they rise. Clause 60.4 lets either party have the rate changed when the change in quantity changes the Defined Cost per unit.*

**Clause 60.4 is the correction.** When the difference in quantity changes the Defined Cost per unit, which is exactly what the fixed cost inside a rate does, the rate is reassessed as a compensation event. The correction can go either way: it raises the rate when quantities fall, and lowers it when they rise. The **0.5% threshold** stops small items generating events whose administration would cost more than the correction is worth. On the £10m reference contract the threshold is £50k of final value, and the excavation item, at £420k to £720k, is well above it.

**The better design is to separate fixed from variable cost.** Methods of measurement that let the contractor price fixed and time-related costs separately from quantity-proportional costs (for example CESMM's method-related charges) take the fixed cost out of the rate. That reduces both the need for 60.4 events and the scope for loading. **It is the Paper's distinction between fixed and variable cost (Paper §11.5, §13.5) written into the bill.**

---

## 8. Information and the vertical boundary of design

**Information.** Option B reveals more than Option A but less than an open book:

- **Rates show the price of each item.** The client can build a cost database, benchmark rates across contracts, and estimate future work more accurately. That is a learning gain Option A does not give (Part 1 §8).
- **Rates are prices, not costs.** The contractor's factor content and margins stay private, so its information leakage is still small (Paper §14.9).
- **Measurement is public.** Both parties see the quantities, which takes one source of private information, and of hold-up, out of the relationship.

**The vertical boundary of design.** Option B needs a bill, and a bill needs a complete design. So the client, or its consultant, designs, and the contractor builds. Option B therefore commits the project to **design and construction in separate firms**: the vertical disintegration of Paper §13.2. Paper §13.8 showed what that costs. The interactions between design and construction, such as buildability, temporary works, sequencing and the use of the contractor's methods, become terms $I_{ij}$ that sit across a firm boundary, where no rate captures them.

Three consequences follow:

- **Errors at the boundary become compensation events.** Mistakes in the bill (60.6) and inconsistencies with other documents (60.7) are the price of the interface.
- **The contractor's know-how about cheaper methods has no route into the design.** Option B gives it no reason to share it, because it is paid for the quantities the design specifies.
- **Option B is the market solution to design.** The client keeps design and buys construction. Paper §13.9 says that is efficient when coordination costs are low, that is when the design is stable and conventional.

---

## 9. The contractor's economies

**Level 1: the firm economy.** The contractor optimises against its rates. Its binding resource changes over the contract:

- **At tender, estimating binds.** Pricing rates, and judging which quantities will move, is the work.
- **On site, productivity per unit binds.**
- **Throughout, measurement and compensation-event capacity bind.**

Illustrative contract-management hours per £1m of work:

| Hours per £1m | Option A | Option B |
|---|---:|---:|
| Commercial (compensation events, valuations) | 170 | 130 |
| Measurement | — | 80 |
| Planning | 110 | 80 |
| Claims and disputes at the end | 15 | 20 |
| **Contractor total** | **295** | **310** |
| **Client total** (Project Manager, quantity surveying, Supervisor's commercial support) | **60** | **110** |

Option B moves commercial effort from compensation events and activity planning into **measurement**. It also slightly raises the end-of-job disputes, because measurement can itself be disputed. Firm X's four commercial staff (560 hours a month) can administer **£1.81m** a month of Option B work. While they bind, each hour is worth **£258** at the margin, against £271 under Option A.

**The labour economy.**

| Labour | Mobile or specific under Option B | What Option B asks of it |
|---|---|---|
| Measurement quantity surveyors | **Specific to the method of measurement**: a CESMM surveyor and an NRM surveyor are not interchangeable without retraining | Monthly measurement; agreeing final quantities; 60.4 and 60.6 events |
| Estimators | Specific to pricing | Rates, and judging which quantities will move (Section 5) |
| Planners | Mobile; less loaded than under Option A | A programme, without the link to an Activity Schedule |
| Site teams | Organised by work section | Productivity per unit, which they keep in full |

The method of measurement makes part of the commercial workforce **specific to a sector**. That divides the labour market (Section 11).

**The capital economy.**

- **Productivity capital pays in full per unit,** as in Option A. But an investment that reduces *quantities* pays nothing (Section 4).
- **Money is less binding than under Option A** (Section 5). Measurement systems and cost databases become capital of their own: the contractor's record of rates is what lets it judge quantity risk.

**The arrangement level.** The organisation mirrors the bill (Paper §15.6). Under Option A teams form around activities; under Option B they form around work sections and trades, because that is how the bill is organised and paid.

**Coherence checks** (Paper §13.12):

| Link | The check |
|---|---|
| Rates ↔ resources | No item is priced so thinly that it starves of people; loading does not leave items under cost |
| Measurement capacity ↔ the 60.4 and 60.6 volume | Enough measurement staff to agree quantities monthly and raise events on time |
| Fixed cost ↔ rates | Fixed cost is priced as method-related charges where the method of measurement allows, not buried in rates (Section 7) |
| Cash ↔ cost of money | Measured payment keeps work in progress within what the firm can finance |

---

## 10. The client's economies

**Option B makes the client do more:**

- **Design capability**, enough to produce a measurable design. The client keeps the design side of the vertical boundary (Section 8).
- **Measurement capability**, to write an accurate bill. Mistakes become 60.6 events, and an inaccurate bill invites loading. This is the client's binding resource *before* tender.
- **A contingency for quantities.** The client now bears quantity risk, so its outturn moves with the final quantities.
- **Monthly measurement and assessment** capacity: about 110 hours per £1m against 60 under Option A, or **£27.5k more** on the reference contract.

**What the client gains:**

- the **risk premium** the contractor no longer prices (Section 3);
- **cheaper working capital**, inside the rates;
- **cost knowledge**: a rate database that improves every future estimate.

For a client that procures the same kind of work repeatedly, that knowledge compounds. It is learning in the Paper's sense (§13.7), held by the client.

---

## 11. Propagation: down the chain and across the industry

**Down the chain.** Back-to-back, each tier remeasures the tier below. Quantity risk therefore travels **up** to the client, the party best able to bear it, and each tier keeps only its unit-cost risk. Using the same chain as Part 1 §11, with unit-cost uncertainty of 6% of the value each tier performs (the 10% of Part 1, split into 8% from quantity and 6% from unit cost), and payment lags of 1.5, 2.0 and 2.5 months:

| Tier | Option A: risk premium + finance | Option B: risk premium + finance |
|---|---:|---:|
| Main contractor | £4k + £38k | £1k + £25k |
| Tier 1 | £58k + £132k | £21k + £96k |
| Tier 2 | £51k + £130k | £18k + £100k |
| **Chain** | **£413k (4.1%)** | **£262k (2.6%)** |

![Figure B3: propagation, Options A and B](../economics-nec-figures/figB3-propagation-a-vs-b.png)

*Figure B3. Option B passed down the chain. Remeasurement removes the quantity risk from every tier, and measured payment shortens every lag. The saving is largest at tiers 1 and 2, where Option A's costs gathered.*

**Against that saving, Option B adds measurement labour at every tier.** About 15 more contractor hours per £1m, multiplied through the chain ($\chi = 2.12$), cost **£17.5k**. The client's extra 50 hours per £1m cost **£27.5k**. Even so, the chain is about **£106k better off** than under Option A, provided the design is the client's and the bill is accurate.

**The short run.** Measurement surveyors become the binding resource wherever Option B work grows faster than their supply. Their shadow price rises (Paper §11.8, §15.14).

**The long run, across the industry.**

- **Specific human capital by sector.** Each method of measurement trains surveyors in its own conventions. An industry that uses Option B widely builds a large stock of measurement skill, but **divided by method**: civil engineering surveyors and building surveyors become partly separate labour markets. This is the skill specificity of Paper §6, created by a standard.
- **Stolper-Samuelson (Paper §12.2).** Where clients move work towards Option B, the return to measurement skill rises by more than the change in the price of the work that uses it. Where they move away, for example towards design and build, measurement surveyors lose relative value, and the loss persists.
- **Shared standards as an industry asset.** A method of measurement is a public good of the industry. Each firm's measurement capability is cheaper because every other firm uses the same rules. That is the network effect of Paper §15.14, and it locks the industry into its methods (Paper §13.3).
- **A divided industry.** Option B also sustains an industry in which design and construction sit in separate firms (Section 8). Firms specialise on one side of that boundary, and the integrated design-and-construct capability that Option A or C would build grows more slowly.

---

## 12. Clause register

| Clause | Economic function | Sub-economy it acts on | How it propagates |
|---|---|---|---|
| Bill of Quantities; method of measurement | Fixes the internal price system as rates; makes measurement a specific skill | Firm economy; labour (measurement surveyors) | Every tier measures to the same method |
| Price for Work Done to Date (Option B definition) | Payment follows measured progress | Money (shorter lag than Option A) | Shorter lags at every tier |
| 55.1 The bill is not Scope | Separates the price document from the obligation | Information | The same separation at every tier |
| 60.4 Quantity change that changes unit cost | Corrects the fixed cost inside a rate (Section 7) | Firm economy; labour (measurement) | Each tier can raise or meet 60.4 events |
| 60.5 Quantity change that delays Completion | Moves the time effect of quantity risk to the client | Firm economy | Passed up the chain with the quantity risk |
| 60.6 and 60.7 Bill mistakes and inconsistencies | Puts the cost of measurement errors on the party that wrote the bill | Client labour (measurement capability) | Each tier carries the risk of its own bill to the tier below |
| 63 Defined Cost (Short Schedule) plus Fee; rates by agreement | Prices change at cost plus fee, or at bill rates if agreed | Firm economy; information | As Option A |
| 66.3 Forecasts not revised | Each compensation event is a small fixed-price contract | Firm economy | As Option A |
| 40 to 46 Quality and Defects | Prices quality, which the rate share leaves unpriced | Labour (Supervisor, quality staff) | As Option A |
| X1, X6, X7, X13, X14, X16, X20, Y(UK)2 | As in Option A (Part 1 §12) | As Option A | As Option A |

---

## 13. Options A and B side by side

| | Option A | Option B |
|---|---|---|
| Price system | Lump sums per activity | Rates per item, remeasured |
| Contractor's share on unit cost | 1 | 1 |
| Contractor's share on quantity | 1 (lump sums) | 0 (remeasured) |
| Quantity risk | Contractor | Client |
| Risk premium, main contractor, uncertain quantities | £182k | £66k |
| Working capital at 12% | £202k (two-month activities) | £135k |
| Main hidden pricing behaviour | Front-loading activities | Loading rates on items expected to grow |
| Correction for fixed cost when quantities move | None needed: the lump sum is fixed | Clause 60.4 |
| Contract-management hours per £1m (contractor + client) | 295 + 60 | 310 + 110 |
| What the client learns | Little: prices of activities | Rates by item: a cost database |
| Who designs | Either; suits contractor design | The client |
| Chain hidden cost (risk premium + finance) | £413k (4.1%) | £262k (2.6%) |
| Efficient when | Scope stable; contractor large relative to risk; contractor may design | Client designs; quantities uncertain; bill can be accurate |

**In one sentence:** Option A asks the contractor to bear quantity risk and pays it for completed activities. Option B moves quantity risk to the client, who controls the design, and pays as work is measured. The cost is that the client must design and measure well, and that design stays on the other side of a firm boundary.

---

## 14. Design rules, tests and what comes next

**For clients choosing Option B.**

1. **Use Option B when you design the work** and quantities are uncertain (Section 6). Do not use it where the contractor designs: it would be paid for quantities it chooses.
2. **Invest in the bill.** An accurate bill is your binding resource before tender. Inaccuracy is paid for twice: through 60.6 corrections and through rate loading.
3. **Use a method of measurement that separates fixed from variable cost**, such as method-related charges. That reduces 60.4 events and the room for loading (Section 7).
4. **Check rates against benchmarks before award,** and look for loading where your quantities are least certain.
5. **Hold a contingency for quantities.** The risk is now yours, and you bear it cheaply, but only if you budget for it.
6. **Use the rate data.** Build the cost database that Option B makes possible. It is the client's own learning curve.
7. **Find another route for buildability.** Because Option B separates design from construction, use early contractor involvement or reviews of buildability to capture interactions that no rate will.

**For contractors working under Option B.**

1. **Price only unit-cost risk** in your rates ($\tfrac{1}{2}\gamma\sigma_u^2$). Quantity risk is the client's.
2. **Price fixed cost as fixed cost** where the method of measurement allows. Where it does not, track your fixed-cost recovery and raise 60.4 events when quantities move.
3. **Treat measurement as a core capability.** It is your binding commercial resource and a skill specific to the method of measurement.
4. **Pass Option B down where your subcontractors' work is measurable.** It moves quantity risk up the chain to the party that bears it best, and costs the chain less than Option A (Section 11).

**What to test.** In addition to the inputs listed in Part 1 §14:

- the split of cost uncertainty between quantity and unit cost on past contracts;
- the volume of 60.4 and 60.6 events as a share of the Prices;
- measurement hours per £1m, for the contractor and for the client;
- the spread of tendered rates around benchmarks, as a sign of loading.

`make_option_b.py` recomputes every number from new inputs.

**Next: Part 3, Options C and D (target contracts, Working Paper No. 4).** There the share $s$ is chosen rather than fixed. Part 1 §6 showed that for uncertain work the best share lies between 0.3 and 0.7, so Part 3 asks what that choice does to the open book, to Disallowed Cost, to the firms' economies, and to the chain.

---

## Notation

As in Part 1, plus:

| Symbol | Meaning |
|---|---|
| $q_j,\;u_j,\;r_j$ | Quantity, unit cost and rate for item $j$ |
| $q_j^{BoQ},\;q_j^{final}$ | Bill quantity and final measured quantity |
| $\sigma_q,\;\sigma_u$ | The parts of the cost uncertainty that come from quantities and from unit cost |
| $s_u^*$ | The best share on unit cost, $1/(1 + \gamma k\sigma_u^2)$ |
| $F$ | Fixed cost of an item, spread through its rate |

---

## References

- *Comparative Advantage Inside and Between Firms* (Working Paper No. 1), especially Sections 4.4, 6, 11.5, 11.8, 12.2, 13.2, 13.3, 13.5, 13.7–13.9, 14.3–14.11 and 15.
- *NEC4 Option A through the Economics of the Firm* (Working Paper No. 2), Part 1 of this series.
- NEC4 Engineering and Construction Contract (2017, with amendments). London: Thomas Telford. Core clauses; Main Option B, including clauses 55.1 and 60.4 to 60.7; Secondary Options.
- NEC4 Engineering and Construction Subcontract (2017). London: Thomas Telford.
- Institution of Civil Engineers. *CESMM4: Civil Engineering Standard Method of Measurement*, 4th edition. London: ICE Publishing.
- RICS. *NRM2: Detailed measurement for building works*. London: Royal Institution of Chartered Surveyors.
- Holmström, B. and Milgrom, P. (1987). "Aggregation and Linearity in the Provision of Intertemporal Incentives." *Econometrica* 55(2), 303–328.
- Williamson, O. E. (1985). *The Economic Institutions of Capitalism*. New York: Free Press.

*Clause references are to NEC4 as published in 2017. Check them against the edition and amendments used in a particular contract.*
