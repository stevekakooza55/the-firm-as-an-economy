# Choosing an NEC4 Option: a Synthesis

### Part 6 of a series reading each NEC4 main option clause by clause through *Comparative Advantage Inside and Between Firms*

<!-- working-paper front matter: start -->

**The Firm as an Economy Working Papers, No. 7** · Version 1.0 · 30 November 2026

**Steve Kato William Kakooza**, Magnaris Consulting Ltd, United Kingdom · Contact: <stevekakooza55@gmail.com>

| | |
|---|---|
| **Keywords** | NEC4; procurement strategy; contract choice; optimal risk sharing; decision procedure; construction contracts |
| **JEL classification** | D86, D81, H57, L74, L14 |
| **Cite as** | Kakooza, S. K. W. (2026). *Choosing an NEC4 Option: a Synthesis*. The Firm as an Economy Working Papers, No. 7, version 1.0. &lt;DOI or SSRN link, once posted&gt;. |
| **Licence** | © 2026 Steve Kato William Kakooza. Released under the Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International licence (CC BY-NC-ND 4.0): https://creativecommons.org/licenses/by-nc-nd/4.0/. You may share it with credit to the author, but not use it commercially or distribute changed versions without permission. |
| **Status** | Working paper, circulated for discussion and comment. Comments are welcome. |
| **Numbers** | Every numerical example is illustrative. None comes from a real project, client or employer. The scripts that reproduce every figure and number in the series are available at &lt;repository link&gt;. |

<!-- source: Economics - NEC4 Synthesis.md; sha256 32098291524add56a4cb9fac2c3a78ef44b96e2874e6ca8a114630cd535dbd8f -->
<!-- working-paper front matter: end -->

---

## Abstract

Parts 1 to 5 read each NEC4 main option through one framework, on one reference contract, with one model of effort, risk, money and administration. This part joins them into **one decision procedure**. It starts from a project's measurable characteristics:

- the uncertainty in its cost, and how much of that comes from quantities;
- the contractor's equity;
- each party's cost of money;
- the volume of change, and the cost of delay;
- who designs, and whether the design can be measured;
- how well the client can audit an open book.

From those it chooses the main option, the share, the fee, the secondary options, and the form of each subcontract.

The procedure rests on a single cost model, `make_synthesis.py`. It adds up seven costs for each option:

1. effort lost, because the contractor keeps less than all of what it saves;
2. the risk premium;
3. padding the client cannot audit away;
4. administration;
5. finance of work in progress, by both parties;
6. bargaining over change;
7. delay before work can start.

Five findings stand out.

1. **No option wins everywhere.** On the decision maps:
   - Option C wins well-defined work and contractor-designed work.
   - Option D wins client-designed work whose cost uncertainty comes mostly from quantities.
   - Option E wins where the scope is unknown and the contractor is small.
   - Option E followed by Option C (staging) wins where the scope is unknown and delay is costly.
2. **Options A and B do not win outright, but they tie.** Where the risk is small, a target contract with a share near 1 *is* a priced contract that pays as cost is incurred. The two are within a few per cent across large areas of the maps: 20% to 43% of each map is a near-tie. There, the simpler form, A or B, is the sensible choice unless the client finances much more cheaply.
3. **The share should come from the economics:** $s = (s^* + f)/(1 + f)$, with $s^* = 2\Phi/(2\Phi + \gamma\sigma^2)$. It ranges from 0.46 for contractor-designed process plant to 0.97 for well-defined building in the worked examples.
4. **Staging pays only when the scope is genuinely unknown.** Negotiating the second stage with the incumbent costs about 1.5% of its value, which outweighs the learning when the scope is already known.
5. **The same procedure applies at every tier.** A subcontractor's form should be chosen with its own equity and uncertainty. Part 7 shows what happens when it is not.

---

## Contents

1. [Purpose](#1-purpose)
2. [One cost model for every option](#2-one-cost-model-for-every-option)
3. [The inputs](#3-the-inputs)
4. [The procedure](#4-the-procedure)
5. [Decision maps](#5-decision-maps)
6. [Five worked examples](#6-five-worked-examples)
7. [Setting the details](#7-setting-the-details)
8. [What moves the answer](#8-what-moves-the-answer)
9. [What the model leaves out](#9-what-the-model-leaves-out)

**Figures.** S1. Decision maps (Section 5) · S2. The decision procedure (Section 4). The figures and every number come from `make_synthesis.py` in the `economics-nec-figures` folder. All inputs are illustrative.

---

## 1. Purpose

Each part of the series answered five questions about one option: risk, incentives, money and information, the firms' economies, and propagation. A practitioner choosing a contract needs the reverse. Starting from the project, which option, and on what terms? This part answers that. Every element of the procedure is derived in an earlier part. The synthesis adds only the comparison, and the honesty about where the comparison is close.

---

## 2. One cost model for every option

For a project of value $V$ and cost $C = 0.9V$, the economic cost of each option is the sum of seven parts:

| Part | Formula | Source |
|---|---|---|
| Lost effort | $\Phi(1 - s_{\text{eff}})^2$, where $\Phi = 2.78\%$ of $C$ is the value of full cost-saving effort | Part 1 §6 |
| Risk premium | $\tfrac{1}{2}\gamma s_{\text{eff}}^2\sigma_{\text{rel}}^2$, where $\gamma = 1/\text{equity}$, and $\sigma_{\text{rel}}$ is the whole uncertainty for A, C and E, and the unit-cost part for B and D | Parts 1 §6, 2 §3 |
| Padding not audited away | $0.02\,C\,(1 - s)(1 + f)(1 - \pi)$ for open-book options, where $\pi$ is the client's audit strength | Part 3 §4 |
| Administration | Hours per £1m (A 355, B 420, C 475, D 535, E 480, both parties) × £55 | Parts 1–4 |
| Finance | The contractor at its own rate on its lag (A 1.5 months with finance designed, B 1.5, C/D/E 0.25 months), plus the client at its rate on what it pays earlier | Parts 1 §5, 3 §7 |
| Bargaining over change | 1.5p per pound of change under priced and target forms; none under E | Part 4 §6 |
| Delay before starting | Pricing time (A and B 8 weeks, C and D 6, E 1) × the cost of delay a week | Part 4 §6 |

**The best share.** Minimising lost effort plus risk premium over $s$:

$$
\frac{d}{ds}\Big[\Phi(1 - s)^2 + \tfrac{1}{2}\gamma s^2\sigma^2\Big] = -2\Phi(1 - s) + \gamma s\sigma^2 = 0
\quad\Longrightarrow\quad
\boxed{s^* = \frac{2\Phi}{2\Phi + \gamma\sigma^2}}
$$

This is the same result as Part 1 §6, $1/(1 + \gamma k\sigma^2)$, written for any size of project. The nominal share that delivers it at fee $f$ is $s = (s^* + f)/(1 + f)$ (Part 3 §5).

**Staging (Option E, then C).** The first 20% of the work is let on Option E with a fixed fee. That stage resolves the *scope* part of the uncertainty: everything above an irreducible 10% falls to a quarter. It also resolves three-quarters of the scope-driven change. The rest of the work is then let on Option C with its best share. Two costs are added:

- the incentive lost in the first stage;
- a 1.5% premium on the second stage, because its target is negotiated with the incumbent rather than competed. That is the fundamental transformation of Paper §13.9.

---

## 3. The inputs

| Input | Symbol | How to measure it |
|---|---|---|
| Value and duration | $V$, months | The estimate and programme |
| Cost uncertainty | $\sigma$ | The spread of outturn against estimate on comparable past work |
| Share of that uncertainty from quantities | $q$ | The same records, split between quantity and rate variance |
| Contractor's equity | $E$ | Accounts; $\gamma = 1/E$ |
| Costs of money | $i_X$, $i_C$ | The contractor's facility rate; the client's borrowing rate |
| Fee | $f$ | Tendered fee percentages |
| Change | — | Change as a share of cost on comparable work |
| Cost of delay | — | The weekly cost of starting later: lost revenue, extended works, emergency exposure |
| Design responsibility; measurability | — | Is the design the client's, and complete enough to measure? |
| Audit strength | $\pi$ | The client's capability to inspect and disallow (0 to 1) |
| Packages and their interfaces | $n$ | For the packaging question of Part 5 |

---

## 4. The procedure

![Figure S2: the decision procedure](../economics-nec-figures/figS2-procedure.png)

*Figure S2. The procedure. Step 2 asks whether a meaningful target can be set now. If not, stage the work. Step 3 asks who designs: client design with a measurable design opens Options B and D. Step 4 asks whether $\gamma k\sigma^2$ is small, which decides between a share near 1 (A or B, or a target with a share near 1) and a chosen share (C or D). Steps 5 to 7 set the details, choose each subcontract's form the same way, and check coherence. The packaging question (Option F) runs alongside.*

1. **Measure the project** (Section 3).
2. **Can a meaningful target be set now?** If the scope is largely unknown, let the first stage on Option E, with a fixed fee, audit, key performance indicators and X22. Then return to step 3 for the rest (Part 4 §6).
3. **Does the client design, with a measurable design?** If so, Options B and D are available and remove quantity risk from the contractor (Part 2). If not, choose among A, C and E.
4. **Is $\gamma k\sigma^2$ small?**
   - **If yes** (a large contractor relative to its risk, or low uncertainty), a share near 1 is right: Option A or B, or a target with a share near 1. These are within a few per cent of each other (Section 5).
   - **If no**, choose the share from $s^*$: Option C, or D where the design is measurable.
5. **Set the details** (Section 7).
6. **Choose each subcontract's form** by the same steps, using the subcontractor's own equity and uncertainty, not the main contract's form by habit (Parts 1 §11, 3 §11, 5 §4; Part 7).
7. **Check coherence:** one set of prices, the fixed-proportion links, and the factor trade balance (Paper §13.12).

**Alongside: the packaging question.** If the work divides into many closely coupled trades and the client is capable, compare a general contract with Option F, run with client-led buying, priced coordination and a form for each package (Part 5).

---

## 5. Decision maps

The maps show which option costs least across ranges of cost uncertainty (horizontally) and the contractor's equity or the cost of delay (vertically). The other inputs are those of the reference contract. Change rises with uncertainty (1.5 times $\sigma$, up to 80% of cost).

![Figure S1: decision maps](../economics-nec-figures/figS1-decision-maps.png)

*Figure S1. Which main option costs least.*

- *(a) The client designs, with a measurable design.*
- *(b) The contractor designs.*
- *(c) The client designs, but cannot audit an open book (audit strength 0.2).*
- *(d) A £5m contractor; the cost of delay varies.*

*Hatching marks where the best option is within 3% of the runner-up.*

**Reading the maps.**

- **Low uncertainty, any equity: Option C with a share near 1** (top-left of every map). Here Option C is effectively Option A with payment as cost is incurred. The two are close. **Option A is the sensible choice wherever the hatching shows a near-tie, especially where the client cannot audit** (map c).
- **Client design, moderate uncertainty: Option D** (map a). Removing quantity risk and choosing the share on the unit-cost risk that remains beats every alternative across a broad band. When the client cannot audit, the D region grows (map c), because Option D's share stays high and so pays less for padding.
- **Contractor design: Option C** across all moderate uncertainty (map b), since Options B and D are not available.
- **High uncertainty, small contractor: Option E.** Below about £2m to £5m of equity, no target share is both meaningful and bearable.
- **High uncertainty, larger contractor, or costly delay: stage, Option E then C** (maps a, b and d). Above about £20k a week of delay cost (map d), staging wins across almost all levels of uncertainty, because a target takes weeks to price.
- **Near-ties cover a large part of every map:** 43% of map (a), 20% of (b), 42% of (c) and 43% of (d). **The decision is often close, and the model then says only that several forms are economically acceptable.** The choice should rest on what the model leaves out (Section 9).

**Why Option A never wins outright, and why that matters little.** Where risk is small, the best share is near 1. A target contract at a share near 1 differs from Option A only in payment timing and the open book. With a 4% client and a 12% contractor, paying as cost is incurred saves more finance than the open book costs in administration, but only just. If the contractor's money is as cheap as the client's, Option B wins the reference contract outright (Section 8). **Options A and B are what a share near 1 looks like when the client does not want to finance the work or run an open book.**

---

## 6. Five worked examples

| Project | Best | Runner-up | The others | Recommended details |
|---|---|---|---|---|
| **1. Well-defined building**: £20m, 18 months, $\sigma$ 6%, contractor equity £30m | C, share 0.97: **£761k** | A: £787k (3% more) | D £820k; B £852k; staged £1,057k; E £1,277k | In effect a priced contract; Option A is a sound alternative. X20. |
| **2. Uncertain civils, client design**: £15m, 20 months, $\sigma$ 20% (65% from quantities), equity £4m | D, share 0.58: **£883k** | Staged: £931k | C £940k; E £964k; B £1,042k; A £1,581k | Bands above 110%; X1 (over 18 months); X20 |
| **3. Emergency repair, scope unknown**: £3m, 4 months, $\sigma$ 45%, delay costs £50k a week | Staged, then share 0.73: **£233k** | E: £241k | C £503k; A £903k | Fixed fee (Z clause); X22; X20; X7 and X6 |
| **4. Process plant, contractor design**: £40m, 24 months, $\sigma$ 15%, equity £10m | C, share 0.46: **£2,282k** | Staged: £2,459k | E £2,564k; A £3,137k | Bands; X1; X20; X7 and X6 |
| **5. Small specialist, uncertain fit-out**: £4m, 9 months, $\sigma$ 20%, equity £0.8m | Staged, then share 0.60: **£256k** | E: £258k | C £265k; A £513k | Close three-way: the simplest workable form is E with a fixed fee and KPIs |

**What the examples show.**

- **The share differs a great deal between projects:** 0.97, 0.58, 0.46. A standard "50/50" would be wrong for four of the five.
- **Option A's penalty grows fastest with uncertainty and smallness.** It costs 79% more than the best on uncertain civils (example 2), and twice the best for the small specialist (example 5).
- **Where the best three are within a few per cent** (examples 1 and 5), the model's answer is a range, not a point.

---

## 7. Setting the details

| Decision | Rule | Source |
|---|---|---|
| Nominal share | $s = (s^* + f)/(1 + f)$, with $s^* = 2\Phi/(2\Phi + \gamma\sigma_{\text{rel}}^2)$ | Parts 1 §6, 3 §5 |
| Share bands | Where $\sigma \ge 15\%$: a reduced share above about 110% of target caps the downside; a reduced share below 90% limits windfalls | Part 3 §5 |
| Fee form | A fixed or capped fee (Z clause) wherever the effective share is small: Option E, the first stage of a staged contract, and Option F | Parts 4 §4, 5 §5 |
| X1 | On contracts over about 18 months under Options A to D, indexed to the factors the work actually uses | Paper §14.5 |
| X14 | Under Options A and B, where the contractor's cost of money exceeds the client's by 5 points or more; or use short activities | Part 1 §5 |
| X20 | Under Options C to F, on quality, programme and productivity, which payment leaves unpriced | Parts 3 to 5 |
| X22 | Where the work is staged | Part 4 §6 |
| X7 and X6 | Where the cost of delay is material | Parts 1 §4, 4 §4 |
| X12 | Where several firms' work is closely coupled | Part 5 §5 |
| Each subcontract's form | By the same procedure, with the subcontractor's own equity, uncertainty and the parent's audit strength. Pass quantity risk *up* where the parent is remeasured | Parts 1 §11, 2 §11, 3 §11; Part 7 |
| Coherence | One set of prices; check the fixed-proportion links; the factor trade balance | Paper §13.12 |

---

## 8. What moves the answer

The reference contract ($V$ £10m, $\sigma$ 15%, half from quantities, equity £5m, 12 months, client design) is best let on **Option D, at £510k**. Changing one input at a time:

| Change | Best option | Cost |
|---|---|---:|
| $\sigma$ 5% | C | £405k |
| $\sigma$ 10% | C | £464k |
| $\sigma$ 20% | D | £560k |
| $\sigma$ 30% | Staged | £604k |
| Equity £1m | D | £618k |
| Equity £20m | C | £445k |
| Delay £20k a week | Staged | £598k |
| Delay £50k a week | Staged | £628k |
| Quantities 10% of the uncertainty | C | £521k |
| Quantities 80% of the uncertainty | D | £470k |
| Contractor's money at 6% | **B** | £479k |
| Contractor's money at 20% | D | £525k |

**Three inputs move the answer most:**

- **the size and source of the uncertainty**, which decides between share and remeasurement;
- **the cost of delay**, which decides staging;
- **the gap between the parties' costs of money**, which decides between priced and target forms when risk is small.

---

## 9. What the model leaves out

The model prices what can be priced. It leaves out:

- **The client's appetite and capability** beyond audit: whether it wants to manage cost actively, and whether it has the people (Parts 3 §10, 4 §10, 5 §10).
- **The tender market.** How many bidders there are, and how they respond to each form. Option A relies on competition at tender (Part 1 §8).
- **Relationships and reputation.** Repeat work disciplines every form, and Option E most (Part 4 §7).
- **The contractors' preferences.** Firms whose advantage is private cost prefer Option A, so the form partly selects the bidders (Part 3 §8).
- **Law, policy and custom.** Public procurement rules, client standard practice, and the legal limits on each clause (Paper §14.15).

**Where the maps are hatched, these considerations should decide.** Where they are not hatched, the economic case is strong enough to argue for, against custom if need be.

**Next: Part 7, a capital project.** It applies the procedure, and the failure to apply it, to a whole supply chain. A principal contractor on one form; tier-1 contractors on others; tier-2 subcontractors on others again. It follows what that mix does to each firm, to the boundaries between them, and to the industry.

---

## References

- *Comparative Advantage Inside and Between Firms* (Working Paper No. 1), especially Sections 13.9, 13.12, 14.3–14.15 and 15.
- Parts 1 to 5 of this series: Working Paper No. 2, Working Paper No. 3, Working Paper No. 4, Working Paper No. 5, Working Paper No. 6.
- NEC4 Engineering and Construction Contract (2017, with amendments). London: Thomas Telford.
- Holmström, B. and Milgrom, P. (1987). "Aggregation and Linearity in the Provision of Intertemporal Incentives." *Econometrica* 55(2), 303–328.
- Williamson, O. E. (1985). *The Economic Institutions of Capitalism*. New York: Free Press.
