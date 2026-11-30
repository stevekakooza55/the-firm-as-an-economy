# The Firm as an Economy

**Working papers and replication scripts.** A business-to-business theory of the firm built from three models of international trade (Ricardo, Specific Factors and Heckscher-Ohlin), and a companion series that reads each NEC4 main contract option through that theory.

Steve Kato William Kakooza · Magnaris Consulting Ltd, United Kingdom · Version 1.0, 30 November 2026

## The idea in one paragraph

Treat each firm as an economy and each supply contract as a trade between economies. The make-or-buy decision then follows comparative advantage, not absolute cost. A firm's people and capital behave like a country's factors of production. The contract form (priced, remeasured, target cost, cost reimbursable or management) acts as a price system: it decides who carries each pound of cost, who has a reason to control it, and how that choice reorganises the team and the whole supply chain.

## The papers

| No. | Working paper (PDF) | Source | Pages |
|---|---|---|---:|
| 1 | [Comparative Advantage Inside and Between Firms](<Working Papers/WP1 Comparative Advantage Inside and Between Firms.pdf>) | [`Economics - Paper.md`](<Economics - Paper.md>) | 120 |
| 2 | [NEC4 Option A through the Economics of the Firm](<Working Papers/WP2 NEC4 Option A through the Economics of the Firm.pdf>) | [`Economics - NEC4 Option A.md`](<Economics - NEC4 Option A.md>) | 26 |
| 3 | [NEC4 Option B through the Economics of the Firm](<Working Papers/WP3 NEC4 Option B through the Economics of the Firm.pdf>) | [`Economics - NEC4 Option B.md`](<Economics - NEC4 Option B.md>) | 23 |
| 4 | [NEC4 Options C and D through the Economics of the Firm](<Working Papers/WP4 NEC4 Options C and D through the Economics of the Firm.pdf>) | [`Economics - NEC4 Options C and D.md`](<Economics - NEC4 Options C and D.md>) | 23 |
| 5 | [NEC4 Option E through the Economics of the Firm](<Working Papers/WP5 NEC4 Option E through the Economics of the Firm.pdf>) | [`Economics - NEC4 Option E.md`](<Economics - NEC4 Option E.md>) | 23 |
| 6 | [NEC4 Option F through the Economics of the Firm](<Working Papers/WP6 NEC4 Option F through the Economics of the Firm.pdf>) | [`Economics - NEC4 Option F.md`](<Economics - NEC4 Option F.md>) | 22 |
| 7 | [Choosing an NEC4 Option: a Synthesis](<Working Papers/WP7 Choosing an NEC4 Option - a Synthesis.pdf>) | [`Economics - NEC4 Synthesis.md`](<Economics - NEC4 Synthesis.md>) | 16 |
| 8 | [A Capital Project as an Economy of Contracts](<Working Papers/WP8 A Capital Project as an Economy of Contracts.pdf>) | [`Economics - NEC4 Capital Project Scenario.md`](<Economics - NEC4 Capital Project Scenario.md>) | 26 |
| 9 | [Each NEC4 Option Through the Three Trade Models](<Working Papers/WP9 Each NEC4 Option Through the Three Trade Models.pdf>) | [`Economics - NEC4 Three Models.md`](<Economics - NEC4 Three Models.md>) | 24 |

Working Paper 1 is the theory. Papers 2 to 6 take one NEC4 main option each and ask the same five questions: risk, incentives, money and information, the firm's economies, and propagation down the chain. Paper 7 brings them together into a decision procedure. Paper 8 simulates a 16-firm capital project as a network of contracts. Paper 9 dissects every option through the three trade models.

Each working paper is in [`Working Papers/`](<Working Papers/>) as a PDF (the version to read and cite), a Word document and a Markdown file. Each one is its source document in full, plus a front-matter block with the series number, keywords, JEL codes, citation and licence.

**All numbers are illustrative.** None comes from a real project, client or employer.

## What is in this repository

```
Economics - Paper.md                  the source papers (Markdown; maths in LaTeX)
Economics - NEC4 *.md
economics-paper-figures/              figure scripts and figures for Working Paper 1
economics-nec-figures/                figure scripts and figures for Working Papers 2-9
Working Papers/                       PDF, Word and Markdown editions, and the script that builds them
```

The source `.md` files render on GitHub, including the equations and figures.

## Reproducing every figure and number

Every figure, and every number quoted in the papers, comes from a script in this repository. Nothing is typed in by hand.

You need Python 3.10 or later.

```
pip install -r requirements.txt

cd economics-paper-figures
python make_figures.py .

cd ../economics-nec-figures
python make_option_a.py
python make_option_b.py
python make_option_cd.py
python make_option_e.py
python make_option_f.py
python make_synthesis.py
python make_scenario.py
python make_three_models.py
```

Each script prints the numbers used in its paper and writes its figures next to itself. The scenario simulation (`make_scenario.py`) uses fixed random seeds, so it gives the same results every run. The figures use the Arial font; on a machine without Arial, matplotlib substitutes another font, so the images can differ slightly while the numbers stay the same.

Before release, every script was re-run from a clean folder and reproduced all of its figures byte for byte.

## Rebuilding the working papers

```
cd "Working Papers"
python make_working_papers.py --pdf --docx
```

The script copies each source in full, adds the front matter, and checks that removing the front matter gives back the source **byte for byte**, so nothing in a working paper can differ from its source. The PDF step uses Microsoft Edge in headless mode and needs an internet connection for the maths fonts. The Word step uses pandoc, which `pypandoc_binary` installs. See [`Working Papers/README.md`](<Working Papers/README.md>) for the full checks.

## How to cite

Use the "Cite this repository" button on GitHub (it reads [`CITATION.cff`](CITATION.cff)), or the "Cite as" line in each working paper's front matter. To cite the series as a whole:

> Steve Kato William Kakooza (2026). *The Firm as an Economy: working papers and replication scripts*, version 1.0. Magnaris Consulting Ltd, United Kingdom.

## Comments and critique

Critique is welcome, especially from economists, contract specialists and anyone who can test the models against real project data. Please open an issue on this repository, or email stevekakooza55@gmail.com.

## Licence

© 2026 Steve Kato William Kakooza. Everything in this repository (papers, figures and scripts) is released under [Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International (CC BY-NC-ND 4.0)](https://creativecommons.org/licenses/by-nc-nd/4.0/). You may share it with credit to the author. You may not use it commercially, or distribute changed versions, without permission. See [`LICENSE.md`](LICENSE.md).

You are free to run the scripts to check the results.
