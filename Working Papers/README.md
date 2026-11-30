# Working Papers

These are the working-paper editions of the Economics paper and the NEC4 series, ready to post on SSRN or Zenodo. Built 30 November 2026, version 1.0.

| No. | Working paper | Source | PDF pages |
|---|---|---|---:|
| 1 | Comparative Advantage Inside and Between Firms | `Economics - Paper.md` | 120 |
| 2 | NEC4 Option A through the Economics of the Firm | `Economics - NEC4 Option A.md` | 26 |
| 3 | NEC4 Option B through the Economics of the Firm | `Economics - NEC4 Option B.md` | 23 |
| 4 | NEC4 Options C and D through the Economics of the Firm | `Economics - NEC4 Options C and D.md` | 23 |
| 5 | NEC4 Option E through the Economics of the Firm | `Economics - NEC4 Option E.md` | 23 |
| 6 | NEC4 Option F through the Economics of the Firm | `Economics - NEC4 Option F.md` | 22 |
| 7 | Choosing an NEC4 Option: a Synthesis | `Economics - NEC4 Synthesis.md` | 16 |
| 8 | A Capital Project as an Economy of Contracts | `Economics - NEC4 Capital Project Scenario.md` | 26 |
| 9 | Each NEC4 Option Through the Three Trade Models | `Economics - NEC4 Three Models.md` | 24 |

Author: Steve Kato William Kakooza (Magnaris Consulting Ltd). Contact: stevekakooza55@gmail.com.

Each paper exists in three forms:

- a `.pdf`, which is the one to post;
- a `.docx` Word document, for editing, sending to reviewers or tracking changes. Every equation is a native Word equation, so it can be edited in Word's equation editor.
- a `.md` file, the master text that the other two are built from.

## What was added, and what was kept

**Kept: everything.** Each working paper is its source document in full: every section, table, equation, figure, footnote and reference. Only two things in the source text change:

- **Figure paths** gain `../`, so the figures still load from this folder.
- **Citations between papers.** The sources cite each other by file name, for example `Economics - Paper.md`, or `Option B.md` in lists. In the working papers each of these reads "Working Paper No. 1", "Working Paper No. 3" and so on. That covers 55 citations across the nine papers (5, 3, 5, 7, 6, 7, 6, 8 and 8 in WP1–WP9). The `.md` sources keep the file names, which work as links on GitHub.

**Added:** one front-matter block after each paper's title and subtitle. It holds:

- the series name and number, version and date;
- the author and affiliation (Magnaris Consulting Ltd);
- keywords and JEL classification codes;
- a "Cite as" line;
- the licence;
- a status line inviting comments, and a note that all numbers are illustrative.

## Layout of the PDF and Word editions

- **Typeface and alignment:** Times New Roman throughout. Body text is justified; tables and lists stay left-aligned.
- **Sections:** each main section (a `##` heading) starts on a new page. Subsections run on.
- **Title page:** the title, subtitle and front matter.

## How the PDF and Word editions show diagrams and long equations

**Text diagrams become snippets.** Working Paper 1 draws 14 diagrams as text (the `text` blocks with box-drawing characters, such as "International trade → B2B economy"). In the PDF and Word editions, each is drawn as a clean snippet card:

- the text sits on an exact character grid;
- box lines and connectors are drawn as real, joined lines;
- arrows are in an accent colour;
- capitalised headings are bold.

The PDF uses a vector image, so it stays sharp at any zoom. Word uses a 300 dpi image. Each snippet is made from the diagram's own text when the papers are built, and that text is also the image's alternative text. The `.md` files keep the text diagrams unchanged.

**Long equations wrap.** On paper there's no scroll bar, so a display equation wider than the text column is never cut off at the page edge:

- **In the PDF,** it wraps onto further lines at its arrows, relations and operators, and keeps its box if it had one. In WP1, 32 equations wrap this way. Only a piece that can't be split, such as a long fraction or an aligned block, is shrunk slightly to fit; WP1 has 7 of these.
- **In Word,** display equations wrap at their operators. Word can't wrap an equation inside a box. So for boxed equations of more than 60 characters, the box is drawn round the paragraph instead, and the equation inside can then wrap.

## How "nothing deleted" is checked

`make_working_papers.py` builds every paper and then checks it. It removes the front-matter block and undoes the figure-path change. The result must equal the source **byte for byte**, with only its file-name citations changed to "Working Paper No. N". The script also checks that no file-name citation is left. If any paper differs, it stops with an error.

On 30 November 2026 all nine passed. Further checks on the PDFs:

- **Figures:** all 52 are embedded (19 in WP1; 3, 3, 3, 3, 2, 2, 11 and 6 in WP2–WP9), plus WP1's 14 diagram snippets.
- **Maths:** every equation is rendered; none is left as raw LaTeX.
- **Words:** every word of five letters or more in each source's body text is found in its PDF. The one exception is the word "propagation" in WP3, which appears only in a figure's alternative text; the figure itself is shown.

Checks on the Word files:

- **Equations:** every equation in each source is a Word equation (1,207 in WP1; 90, 36, 58, 26, 29, 45, 12 and 104 in WP2–WP9).
- **Figures:** all 52 are embedded, plus WP1's 14 diagram snippets. No text diagram is left as plain text.
- **Words:** every body-text word of five letters or more is present.
- **Format:** all nine files pass Office Open XML schema validation.
- **Layout:** A4 pages, 2 cm side margins, page numbers in the footer, and bordered tables.

## Before you post: fill in two things

`CONTACT` is set to stevekakooza55@gmail.com (30 November 2026). It appears on every paper's title page as a clickable email link. Open `make_working_papers.py` and replace these two settings at the top:

| Setting | Replace with |
|---|---|
| `REPOSITORY` | The link to the public repository holding the `make_*.py` scripts, once it exists |
| `IDENTIFIER` | The DOI or SSRN link (see below) |

Then rebuild:

```
python make_working_papers.py --pdf --docx
```

The PDF step uses Microsoft Edge and needs an internet connection, because it loads the maths fonts (KaTeX) and the body font from the web. The Word step uses pandoc, installed with `pip install pypandoc_binary`.

## Posting

**Zenodo** (free; it gives a DOI, a permanent citable identifier):

1. Create a new upload for WP1 and choose **"Reserve DOI"** before publishing.
2. Put that DOI in `IDENTIFIER`, rebuild, and upload the new PDF and the `.md` file.
3. Paste the abstract from the paper. Add the keywords and JEL codes from the front matter, and choose the licence (CC BY-NC-ND 4.0).
4. Publish. Repeat for WP2–WP9. Under "Related works", link each NEC4 paper to WP1 ("is supplement to").

Each paper has its own DOI, so the `IDENTIFIER` setting must be changed for each paper. The simplest way is to post WP1 first. Then either make the series' cite line generic ("available on Zenodo") or tell me the DOIs and I'll put each paper's own DOI in its front matter.

**SSRN** (the usual place for economics and law working papers):

- one paper per submission, as a PDF;
- the abstract, keywords and JEL codes from the front matter;
- your affiliation as Magnaris Consulting Ltd.

SSRN gives each paper a permanent link and an abstract ID once it's approved.

You can post on both. Many authors use Zenodo for the DOI and SSRN for readership.

## Licence

The front matter uses **CC BY-NC-ND 4.0**. Anyone may share the papers with credit to you, but not use them commercially or circulate changed versions without your permission. That protects the work while you build an advisory practice on it.

If you'd rather encourage reuse and adaptation, for example by academics building on the models, switch to **CC BY 4.0**. Change `LICENCE` in the script and rebuild.

## When a source paper changes

The source documents stay the master.

1. Edit the source.
2. Raise `VERSION` (1.0 → 1.1) and `DATE` in the script.
3. Rebuild, and post the new version as a new version of the same record. Zenodo and SSRN both keep earlier versions, so a posted version is never overwritten.

`_build\` holds the HTML used to make the PDFs. The script recreates it each time, so it can be deleted.
