"""Build the working-paper editions of the Economics paper and NEC4 Parts 1-8.

Each working paper is the source document copied in full, with one block of
front matter (series, author, version, keywords, JEL codes, citation, licence)
inserted after the source's title and subtitle. Only two things in the source
text change:
  - figure paths gain "../" so they still resolve from this folder;
  - the papers cite each other by file name (`Economics - Paper.md`); in the
    working papers each such citation reads "Working Paper No. 1" and so on.

The script then checks, for every paper, that removing the front matter and
undoing the path change gives exactly the source with those citations
renumbered, byte for byte, and that no file-name citation is left. It stops
with an error if any paper fails.

Run from this folder:
    python make_working_papers.py          # build the .md files and check them
    python make_working_papers.py --pdf    # also render a PDF of each (Microsoft Edge)
"""

import hashlib
import html
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent  # the Learning folder, where the sources live
BUILD = HERE / "_build"

SERIES = "The Firm as an Economy Working Papers"
AUTHOR = "Steve Kato William Kakooza"
AFFILIATION = "Magnaris Consulting Ltd, United Kingdom"
VERSION = "1.0"
DATE = "30 November 2026"
YEAR = "2026"
CONTACT = "<stevekakooza55@gmail.com>"   # Markdown autolink: a mailto link in the PDF and Word
REPOSITORY = "&lt;repository link&gt;"
IDENTIFIER = "&lt;DOI or SSRN link, once posted&gt;"
LICENCE = (
    "© 2026 Steve Kato William Kakooza. Released under the Creative Commons "
    "Attribution-NonCommercial-NoDerivatives 4.0 International licence "
    "(CC BY-NC-ND 4.0): https://creativecommons.org/licenses/by-nc-nd/4.0/. "
    "You may share it with credit to the author, but not use it commercially "
    "or distribute changed versions without permission."
)

START = "<!-- working-paper front matter: start -->"
END = "<!-- working-paper front matter: end -->"
FIG_DIRS = ("economics-paper-figures/", "economics-nec-figures/")

NEC_JEL = "D86, D81, L14, L74, H57, G32"
NEC_KEYS = ("NEC4; construction contracts; contract choice; risk allocation; "
            "incentive contracts; working capital; supply chains; theory of the firm")

# (number, source file, output name, JEL codes, keywords)
PAPERS = [
    (1, "Economics - Paper.md", "WP1 Comparative Advantage Inside and Between Firms",
     "F11, D23, L22, L23, L24, D86, L74",
     "comparative advantage; theory of the firm; make-or-buy; Ricardian model; "
     "specific factors; Heckscher-Ohlin; boundaries of the firm; contract design; "
     "exclusivity; supply-chain networks; B2B"),
    (2, "Economics - NEC4 Option A.md", "WP2 NEC4 Option A through the Economics of the Firm",
     NEC_JEL, NEC_KEYS + "; Option A; priced contract with activity schedule"),
    (3, "Economics - NEC4 Option B.md", "WP3 NEC4 Option B through the Economics of the Firm",
     NEC_JEL, NEC_KEYS + "; Option B; bill of quantities; remeasurement"),
    (4, "Economics - NEC4 Options C and D.md", "WP4 NEC4 Options C and D through the Economics of the Firm",
     NEC_JEL, NEC_KEYS + "; Options C and D; target cost; pain/gain share"),
    (5, "Economics - NEC4 Option E.md", "WP5 NEC4 Option E through the Economics of the Firm",
     NEC_JEL, NEC_KEYS + "; Option E; cost reimbursable contract"),
    (6, "Economics - NEC4 Option F.md", "WP6 NEC4 Option F through the Economics of the Firm",
     NEC_JEL, NEC_KEYS + "; Option F; management contract; double marginalisation"),
    (7, "Economics - NEC4 Synthesis.md", "WP7 Choosing an NEC4 Option - a Synthesis",
     "D86, D81, H57, L74, L14",
     "NEC4; procurement strategy; contract choice; optimal risk sharing; "
     "decision procedure; construction contracts"),
    (8, "Economics - NEC4 Capital Project Scenario.md", "WP8 A Capital Project as an Economy of Contracts",
     "D85, L14, L74, D86, G33, H57",
     "supply-chain networks; contract propagation; contagion; insolvency; "
     "working capital; risk allocation; NEC4; capital projects"),
    (9, "Economics - NEC4 Three Models.md", "WP9 Each NEC4 Option Through the Three Trade Models",
     "F11, D86, L14, L74, D24, G32",
     "Ricardian model; specific factors; Heckscher-Ohlin; Stolper-Samuelson; "
     "Rybczynski; contract forms as price systems; NEC4; supply-chain networks"),
]


def read_exact(path):
    with open(path, "r", encoding="utf-8", newline="") as fh:
        return fh.read()


def title_of(text):
    return text.split("\n", 1)[0].lstrip("# ").strip()


def front_matter(num, src_name, title, jel, keys, sha, nl):
    initials = " ".join(f"{g[0]}." for g in AUTHOR.split()[:-1])
    cite = (f"{AUTHOR.split()[-1]}, {initials} ({YEAR}). *{title}*. "
            f"{SERIES}, No. {num}, version {VERSION}. {IDENTIFIER}.")
    lines = [
        START,
        "",
        f"**{SERIES}, No. {num}** · Version {VERSION} · {DATE}",
        "",
        f"**{AUTHOR}**, {AFFILIATION} · Contact: {CONTACT}",
        "",
        "| | |",
        "|---|---|",
        f"| **Keywords** | {keys} |",
        f"| **JEL classification** | {jel} |",
        f"| **Cite as** | {cite} |",
        f"| **Licence** | {LICENCE} |",
        "| **Status** | Working paper, circulated for discussion and comment. Comments are welcome. |",
        "| **Numbers** | Every numerical example is illustrative. None comes from a real project, client or employer. "
        f"The scripts that reproduce every figure and number in the series are available at {REPOSITORY}. |",
        "",
        f"<!-- source: {src_name}; sha256 {sha} -->",
        END,
        "",
    ]
    return nl.join(lines)


# The sources cite one another by file name, in backticks, in a full form
# (`Economics - NEC4 Option B.md`) and, in lists, a short form (`Option B.md`).
SHORT_NAMES = {"Option B.md": 3, "Options C and D.md": 4, "Option E.md": 5, "Option F.md": 6,
               "Synthesis.md": 7, "Capital Project Scenario.md": 8}


def cite_by_number(text):
    """Every file-name citation becomes "Working Paper No. N". Returns (text, number replaced)."""
    cmap = {f"`{src}`": n for n, src, *_ in PAPERS}
    cmap.update({f"`{k}`": v for k, v in SHORT_NAMES.items()})
    pat = re.compile("|".join(re.escape(k) for k in sorted(cmap, key=len, reverse=True)))
    return pat.subn(lambda m: f"Working Paper No. {cmap[m.group(0)]}", text)


def build_md(num, src_name, out_name, jel, keys):
    src = read_exact(ROOT / src_name)
    nl = "\r\n" if "\r\n" in src else "\n"
    sha = hashlib.sha256(src.encode("utf-8")).hexdigest()
    head_lines = src.split(nl)[:3]
    assert head_lines[0].startswith("# ") and head_lines[1] == "" and head_lines[2].startswith("### "), src_name
    head = nl.join(head_lines) + nl
    rest, _n = cite_by_number(src[len(head):])
    body = head + nl + front_matter(num, src_name, title_of(src), jel, keys, sha, nl) + rest
    for d in FIG_DIRS:
        body = body.replace(f"]({d}", f"](../{d}")
    out = HERE / f"{out_name}.md"
    with open(out, "w", encoding="utf-8", newline="") as fh:
        fh.write(body)
    return out, src, sha


def verify(out, src):
    """Remove the front matter and undo the path change: must equal the source exactly,
    with only its file-name citations renumbered. Returns the number of citations renumbered."""
    text = read_exact(out)
    nl = "\r\n" if "\r\n" in src else "\n"
    i, j = text.index(START), text.index(END) + len(END)
    restored = text[:i - len(nl)] + text[j + len(nl):]
    for d in FIG_DIRS:
        restored = restored.replace(f"](../{d}", f"]({d}")
    expected, n_cites = cite_by_number(src)
    if restored != expected:
        raise SystemExit(f"FAILED: {out.name} does not reproduce its source exactly")
    left = re.findall(r"`[^`\n]*\.md`", text)
    if left:
        raise SystemExit(f"FAILED: {out.name} still cites by file name: {left}")
    missing = [m for m in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", text) if not (HERE / m).exists()]
    if missing:
        raise SystemExit(f"FAILED: {out.name} has missing figures: {missing}")
    return n_cites


def counts(text):
    return {
        "words": len(re.findall(r"\S+", text)),
        "headings": len(re.findall(r"(?m)^#{1,6} ", text)),
        "display equations": len(re.findall(r"(?m)^\s*\$\$", text)) // 2,
        "table rows": len(re.findall(r"(?m)^\s*\|", text)),
        "figures": len(re.findall(r"!\[", text)),
    }


# ---------- PDF ----------

CSS = """
@page { size: A4; margin: 22mm 20mm 22mm 20mm;
        @bottom-center { content: counter(page); font: 10pt 'Times New Roman', Times, serif; color: #555; } }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: 'Times New Roman', Times, serif; font-size: 11.5pt;
       line-height: 1.4; color: #111; background: #fff; }
p, li, blockquote { text-align: justify; hyphens: auto; }
td p, th p, td, th { text-align: left; hyphens: manual; }
h1 { font-size: 20pt; line-height: 1.2; margin: 0 0 6pt; }
h2 { font-size: 14pt; margin: 0 0 6pt; break-after: avoid; break-before: page; }  /* each section on a new page */
.math-wrap { display: block; margin: 8pt auto; max-width: 100%; width: fit-content; text-align: center;
             line-height: 1.9; break-inside: avoid; }
.math-wrap.boxed { border: 0.75pt solid #222; padding: 2pt 7pt; }
h3 { font-size: 12pt; margin: 14pt 0 4pt; break-after: avoid; }
h4, h5, h6 { font-size: 10.5pt; margin: 12pt 0 4pt; break-after: avoid; }
body > h3:first-of-type { font-weight: normal; font-style: italic; margin-top: 0; }
p, li { orphans: 3; widows: 3; }
table { border-collapse: collapse; margin: 8pt 0; font-size: 9pt; width: auto; max-width: 100%; }
th, td { border: 0.5pt solid #999; padding: 3pt 5pt; vertical-align: top; }
th { background: #eee; }
tr { break-inside: avoid; }
img { max-width: 100%; display: block; margin: 8pt auto; break-inside: avoid; }
code { font-family: Consolas, 'Courier New', monospace; font-size: 9pt; }
pre { background: #f5f5f5; padding: 6pt; white-space: pre-wrap; font-size: 8.5pt; }
blockquote { border-left: 2pt solid #999; margin: 8pt 0; padding: 0 10pt; color: #333; }
hr { border: none; border-top: 0.5pt solid #999; margin: 12pt 0; }
.katex-display { overflow-x: auto; overflow-y: hidden; margin: 8pt 0; }
.wp-front { border: 0.75pt solid #777; padding: 8pt 10pt; margin: 10pt 0 14pt; font-size: 9.5pt; break-inside: avoid-page; }
.wp-front table { font-size: 8.5pt; }
.wp-front table:first-of-type thead { display: none; }
a { color: #1a4d8f; text-decoration: none; }
"""

KATEX = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist"

CSS += """
figure.snippet { margin: 10pt 0 12pt; padding: 0; text-align: center; break-inside: avoid; }
figure.snippet img { display: inline-block; margin: 0; max-width: 100%; }
"""


# ---------- Diagram snippets ----------
# The papers draw some diagrams as text (```text blocks with box-drawing characters).
# For the PDF and Word editions each one is drawn as a clean "snippet" card: the text
# is set on an exact character grid, box-drawing characters become real joined lines,
# arrows take an accent colour and all-capitals heading lines are bold. The Markdown
# keeps the text exactly as written; the image is made from that same text, and the
# text itself goes into the image's alternative text.

SNIPPETS = BUILD / "snippets"
SNIP_FS = 9.0                         # font size, pt
SNIP_CW = SNIP_FS * 1233 / 2048       # DejaVu Sans Mono advance width
SNIP_LH = SNIP_FS * 1.5               # line height
SNIP_PADX, SNIP_PADY = 16.0, 12.0
SNIP_BG, SNIP_EDGE, SNIP_INK, SNIP_HEAD, SNIP_ACCENT = "#f6f8fb", "#c9d3e0", "#1f2937", "#0f2a4a", "#3f6aa6"
TEXT_WIDTH_PT = 482                   # A4 less 2 x 20 mm
BOX = {"─": "LR", "│": "UD", "┌": "RD", "┐": "LD", "└": "RU", "┘": "LU", "├": "UDR", "┤": "UDL",
       "┬": "LRD", "┴": "LRU", "┼": "LRUD",
       "═": "LR2", "║": "UD2", "╔": "RD2", "╗": "LD2", "╚": "RU2", "╝": "LU2"}
ARROWS = set("←↑→↓▼▲►◄")


def snippet_key(text):
    """Same key in Python and in the pandoc Lua filter (pandoc.utils.sha1 of the block text)."""
    t = text.replace("\r\n", "\n").rstrip("\n")
    return hashlib.sha1(t.encode("utf-8")).hexdigest()[:16]


def text_diagrams(md_text):
    """The contents of every ```text block, in order."""
    from markdown_it import MarkdownIt
    return [t.content for t in MarkdownIt("commonmark").parse(md_text)
            if t.type == "fence" and t.info.strip() == "text"]


def is_connector(line, c):
    """A '\\' or '/' standing alone (two clear cells each side) is a drawn connector, not text."""
    return line[c] in "\\/" and all(not (0 <= k < len(line)) or not line[k].isalnum()
                                    for k in (c - 2, c - 1, c + 1, c + 2))


def render_snippet(text):
    """Draw one text diagram as a card. Returns (svg path, png path, width in pt)."""
    lines = [l.rstrip() for l in text.replace("\r\n", "\n").rstrip("\n").split("\n")]
    cols = max(len(l) for l in lines)
    W = cols * SNIP_CW + 2 * SNIP_PADX
    H = len(lines) * SNIP_LH + 2 * SNIP_PADY
    key = snippet_key(text)
    svg, png = SNIPPETS / f"{key}.svg", SNIPPETS / f"{key}.png"
    if svg.exists() and png.exists():
        return svg, png, W
    SNIPPETS.mkdir(parents=True, exist_ok=True)
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.collections import LineCollection
    from matplotlib.patches import FancyBboxPatch

    font = {"family": "DejaVu Sans Mono", "size": SNIP_FS}
    fig = plt.figure(figsize=(W / 72, H / 72))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(H, 0)
    ax.axis("off")
    ax.add_patch(FancyBboxPatch((0.5, 0.5), W - 1, H - 1, boxstyle="round,pad=0,rounding_size=7",
                                fc=SNIP_BG, ec=SNIP_EDGE, lw=0.8))
    single, double = [], []
    for r, line in enumerate(lines):
        cy = SNIP_PADY + (r + 0.5) * SNIP_LH
        base = cy + 0.36 * SNIP_FS
        c = 0
        while c < len(line):
            ch = line[c]
            x0 = SNIP_PADX + c * SNIP_CW
            cx = x0 + SNIP_CW / 2
            if ch in BOX:
                dirs = BOX[ch]
                segs = double if dirs.endswith("2") else single
                for d in dirs.rstrip("2"):
                    end = {"L": (x0, cy), "R": (x0 + SNIP_CW, cy),
                           "U": (cx, cy - SNIP_LH / 2), "D": (cx, cy + SNIP_LH / 2)}[d]
                    segs.append([(cx, cy), end])
                    # a T-junction drawn as "│" over "─": carry the line on to the horizontal's centre
                    dr = {"U": -1, "D": 1}.get(d)
                    if dr and 0 <= r + dr < len(lines) and c < len(lines[r + dr]):
                        nb = lines[r + dr][c]
                        if nb in BOX and ("D" if dr < 0 else "U") not in BOX[nb]:
                            segs.append([end, (cx, cy + dr * SNIP_LH)])
                c += 1
            elif is_connector(line, c):
                top, bot = cy - SNIP_LH / 2, cy + SNIP_LH / 2
                single.append([(x0, top), (x0 + SNIP_CW, bot)] if ch == "\\" else [(x0, bot), (x0 + SNIP_CW, top)])
                c += 1
            elif ch in ARROWS:
                ax.text(x0, base, ch, color=SNIP_ACCENT, fontweight="bold", va="baseline", ha="left", **font)
                c += 1
            elif ch == " ":
                c += 1
            else:
                j = c
                while j < len(line) and line[j] not in BOX and line[j] not in ARROWS and \
                        not is_connector(line, j):
                    j += 1
                # Blocks of text are separated by 3+ spaces. In each block, the capitalised
                # heading part (e.g. "LEVEL 3  THE ARRANGEMENT ECONOMIES") is set bold.
                for chunk in re.finditer(r"\S+(?: {1,2}\S+)*", line[c:j]):
                    words = list(re.finditer(r"\S+", chunk.group()))
                    head = []
                    for w in words:
                        g = w.group()
                        if re.search(r"[a-z]", g) or (g.startswith("(") and ")" not in g):
                            break       # lower case, or an unclosed bracket such as "(L, K, skills)"
                        head.append(w)
                    caps = [re.sub(r"[^A-Z]", "", w.group()) for w in head]
                    # a heading has a word of 5+ capitals ("MARKET"), or is 2+ plain words of
                    # capitals ("FIRM X", "MAKE OR BUY"), never a formula ("PA × MPLA")
                    is_head = any(len(k) >= 5 for k in caps) or (
                        len(head) >= 2 and all(re.fullmatch(r"[A-Z0-9]+|[/&]", w.group()) for w in head)
                        and any(len(k) >= 3 for k in caps))
                    cut = head[-1].end() if is_head and head else 0
                    col = c + chunk.start()
                    if cut:
                        ax.text(SNIP_PADX + col * SNIP_CW, base, chunk.group()[:cut], color=SNIP_HEAD,
                                fontweight="bold", va="baseline", ha="left", **font)
                    rest = chunk.group()[cut:]
                    if rest.strip():
                        off = len(rest) - len(rest.lstrip())
                        ax.text(SNIP_PADX + (col + cut + off) * SNIP_CW, base, rest.strip(), color=SNIP_INK,
                                va="baseline", ha="left", **font)
                c = j
    ax.add_collection(LineCollection(single, colors=SNIP_ACCENT, linewidths=0.9, capstyle="butt"))
    ax.add_collection(LineCollection(double, colors=SNIP_ACCENT, linewidths=1.7, capstyle="butt"))
    fig.savefig(svg, format="svg", transparent=True, metadata={"Date": None})
    fig.savefig(png, format="png", dpi=300, transparent=False, facecolor="white")
    plt.close(fig)
    return svg, png, W


def snippet_lua_filter(md_text):
    """A pandoc Lua filter that swaps each ```text block for its snippet image."""
    rows = []
    for t in text_diagrams(md_text):
        _svg, png, w = render_snippet(t)
        width = f"{min(w, TEXT_WIDTH_PT) / 72:.2f}in"
        rows.append(f'  ["{snippet_key(t)}"] = {{"{png.as_posix()}", "{width}"}},')
    lua = BUILD / "snippets.lua"
    lua.write_text(
        "local map = {\n" + "\n".join(rows) + "\n}\n"
        "function CodeBlock(el)\n"
        "  if el.classes:includes('text') then\n"
        "    local m = map[pandoc.utils.sha1(el.text):sub(1, 16)]\n"
        "    if m then\n"
        "      return pandoc.Para({pandoc.Image({pandoc.Str(el.text)}, m[1], '',\n"
        "                                       pandoc.Attr('', {}, {{'width', m[2]}}))})\n"
        "    end\n"
        "  end\n"
        "end\n", encoding="utf-8")
    return lua, len(rows)


def to_html(md_path, title):
    from markdown_it import MarkdownIt
    from mdit_py_plugins.dollarmath import dollarmath_plugin
    from mdit_py_plugins.anchors import anchors_plugin

    md = (MarkdownIt("commonmark", {"html": True, "typographer": False})
          .enable("table").enable("strikethrough")
          .use(dollarmath_plugin, allow_space=True, allow_digits=True, double_inline=True)
          .use(anchors_plugin, max_level=6, slug_func=github_slug))

    def math_inline(self, tokens, idx, options, env):
        return "\\(" + html.escape(tokens[idx].content) + "\\)"

    def math_block(self, tokens, idx, options, env):
        tex = html.escape(tokens[idx].content, quote=True)
        return f'<div class="math" data-tex="{tex}">\\[' + tex + "\\]</div>\n"

    md.add_render_rule("math_inline", math_inline)
    md.add_render_rule("math_inline_double", math_block)
    md.add_render_rule("math_block", math_block)
    md.add_render_rule("math_block_label", math_block)

    plain_fence = md.renderer.rules["fence"]

    def fence(self, tokens, idx, options, env):
        tok = tokens[idx]
        if tok.info.strip() == "text":
            svg, _png, w = render_snippet(tok.content)
            return (f'<figure class="snippet"><img src="{svg.as_uri()}" style="width:{w:.1f}pt" '
                    f'alt="{html.escape(tok.content)}"></figure>\n')
        return plain_fence(tokens, idx, options, env)

    md.add_render_rule("fence", fence)

    text = read_exact(md_path)
    i, j = text.index(START), text.index(END) + len(END)
    front_html = md.render(text[i + len(START):j - len(END)])
    body = (md.render(text[:i]) + f'<div class="wp-front">{front_html}</div>' + md.render(text[j:]))
    # images: absolute file URIs so the HTML in _build still finds them
    body = re.sub(r'src="\.\./([^"]+)"', lambda m: f'src="{(ROOT / m.group(1)).as_uri()}"', body)
    return f"""<!doctype html><html lang="en-GB"><head><meta charset="utf-8">
<title>{html.escape(title)}</title>
<link rel="stylesheet" href="{KATEX}/katex.min.css">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,wght@0,400;0,700;1,400&display=swap">
<style>{CSS}</style>
<script defer src="{KATEX}/katex.min.js"></script>
<script defer src="{KATEX}/contrib/auto-render.min.js"
 onload="renderMathInElement(document.body,{{delimiters:[{{left:'\\\\[',right:'\\\\]',display:true}},{{left:'\\\\(',right:'\\\\)',display:false}}],throwOnError:false}});fitMath();document.body.dataset.math='done';"></script>
<script>
// Paper has no scroll bars. A display equation wider than the text column is set again so that it
// wraps onto further lines at its relations and operators (keeping its box, if it had one). Only a
// piece that cannot break (a long fraction, a matrix) is shrunk until it fits.
function unbox(tex) {{
  // a box round the whole equation -> the equation inside it; otherwise null
  var m = tex.match(/^\\s*\\\\boxed\\s*\\{{/);
  if (!m) return null;
  var depth = 0, start = m[0].length - 1;
  for (var i = start; i < tex.length; i++) {{
    if (tex[i] === '\\\\') {{ i++; continue; }}
    if (tex[i] === '{{') depth++;
    if (tex[i] === '}}' && --depth === 0) return tex.slice(i + 1).trim() === '' ? tex.slice(start + 1, i) : null;
  }}
  return null;
}}
function fitMath() {{
  var wrapped = 0, shrunk = 0;
  var column = 170 * 96 / 25.4;   // the printed text column: A4 less 2 x 20 mm, in CSS px
  document.querySelectorAll('div.math').forEach(function (el) {{
    var disp = el.querySelector('.katex-display');
    if (!disp) return;
    // lay the equation out at the printed width (the page is first laid out at screen width)
    el.style.maxWidth = column + 'px';
    el.style.marginLeft = 'auto';
    el.style.marginRight = 'auto';
    var box = disp.querySelector('.katex') || disp;
    if (box.scrollWidth <= disp.clientWidth + 1) return;
    var tex = el.getAttribute('data-tex') || '';
    if (!/\\\\begin\\{{/.test(tex)) {{
      var inner = unbox(tex);
      var holder = document.createElement('div');
      holder.className = inner === null ? 'math-wrap' : 'math-wrap boxed';
      holder.style.maxWidth = column + 'px';   // wrap at the printed width, not the screen width
      katex.render(inner === null ? tex : inner, holder, {{displayMode: false, throwOnError: false}});
      el.innerHTML = '';
      el.appendChild(holder);
      disp = holder; box = holder;
      wrapped++;
    }}
    for (var i = 0; i < 8 && box.scrollWidth > Math.min(disp.clientWidth || column, column) + 1; i++) {{
      var f = parseFloat(getComputedStyle(disp).fontSize);
      disp.style.fontSize = (f * (Math.min(disp.clientWidth || column, column) / box.scrollWidth) * 0.98) + 'px';
      if (i === 0) shrunk++;
    }}
  }});
  document.body.dataset.wrapped = wrapped;
  document.body.dataset.shrunk = shrunk;
}}
</script>
</head><body>
{body}
</body></html>"""


def github_slug(s):
    s = s.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def find_edge():
    for p in (r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
              r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"):
        if Path(p).exists():
            return p
    raise SystemExit("Microsoft Edge not found: cannot render PDFs")


def to_pdf(html_path, pdf_path):
    edge = find_edge()
    subprocess.run([edge, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    "--run-all-compositor-stages-before-draw", "--virtual-time-budget=60000",
                    f"--user-data-dir={BUILD / 'edge-profile'}",
                    f"--print-to-pdf={pdf_path}", html_path.as_uri()],
                   check=True, capture_output=True, timeout=300)


# ---------- Word ----------

def make_reference_docx():
    """Pandoc's default reference document, set to A4 with 2 cm margins, page numbers and bordered tables."""
    import zipfile
    import pypandoc
    default = BUILD / "default-reference.docx"
    subprocess.run([pypandoc.get_pandoc_path(), "-o", str(default),
                    "--print-default-data-file", "reference.docx"], check=True)
    ref = BUILD / "reference.docx"
    zin = zipfile.ZipFile(default)
    zout = zipfile.ZipFile(ref, "w", zipfile.ZIP_DEFLATED)
    border = '<w:{0} w:val="single" w:sz="4" w:space="0" w:color="999999"/>'
    borders = "<w:tblBorders>" + "".join(border.format(s) for s in
                                         ("top", "left", "bottom", "right", "insideH", "insideV")) + "</w:tblBorders>"
    footer = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
              '<w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
              '<w:p><w:pPr><w:jc w:val="center"/></w:pPr>'
              '<w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>'
              '<w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t>1</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r>'
              '</w:p></w:ftr>')
    for item in zin.infolist():
        data = zin.read(item.filename)
        if item.filename == "word/styles.xml":
            s = data.decode("utf-8")
            i = s.index('w:styleId="Table"')
            j = s.index("<w:tblCellMar", i)  # schema order: tblInd, tblBorders, shd, tblLayout, tblCellMar
            s = s[:j] + borders + s[j:]
            # Times New Roman everywhere text uses a theme font (code styles keep their own monospace font)
            tnr = '<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman" />'
            s = re.sub(r"<w:rFonts [^>]*Theme=[^>]*/>", tnr, s)
            # body text justified; list items and table cells (Compact) stay left-aligned
            for sid, jc in (("BodyText", "both"), ("Compact", "left")):
                k = s.index(f'w:styleId="{sid}"')
                m = re.compile(r"<w:spacing [^>]*/>").search(s, k)
                s = s[:m.end()] + f'<w:jc w:val="{jc}"/>' + s[m.end():]
            # each section (heading 2) starts on a new page
            k = s.index('w:styleId="Heading2"')
            k = s.index("<w:keepLines />", k) + len("<w:keepLines />")
            s = s[:k] + "<w:pageBreakBefore />" + s[k:]
            data = s.encode("utf-8")
        elif item.filename == "word/document.xml":
            s = data.decode("utf-8")
            # schema order inside sectPr: footerReference, footnotePr, ..., pgSz, pgMar
            s = s.replace("<w:sectPr>", '<w:sectPr><w:footerReference w:type="default" r:id="rIdWpFooter1"/>', 1)
            s = s.replace("</w:footnotePr>",
                          '</w:footnotePr><w:pgSz w:w="11906" w:h="16838"/>'
                          '<w:pgMar w:top="1247" w:right="1134" w:bottom="1247" w:left="1134" '
                          'w:header="709" w:footer="709" w:gutter="0"/>', 1)
            if "xmlns:r=" not in s[:2000]:
                s = s.replace("<w:document ", '<w:document xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" ', 1)
            data = s.encode("utf-8")
        elif item.filename == "word/_rels/document.xml.rels":
            s = data.decode("utf-8")
            s = s.replace("</Relationships>",
                          '<Relationship Id="rIdWpFooter1" '
                          'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" '
                          'Target="footer1.xml"/></Relationships>')
            data = s.encode("utf-8")
        elif item.filename == "[Content_Types].xml":
            s = data.decode("utf-8")
            s = s.replace("</Types>",
                          '<Override PartName="/word/footer1.xml" '
                          'ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/></Types>')
            data = s.encode("utf-8")
        zout.writestr(item, data)
    zout.writestr("word/footer1.xml", footer)
    zout.close()
    return ref


WRAP_CHARS = 60   # a boxed display equation with more visible characters than this may not fit one line

BOX_BORDER = ('<w:pBdr>' + "".join(f'<w:{s} w:val="single" w:sz="6" w:space="4" w:color="222222" />'
                                    for s in ("top", "left", "bottom", "right")) + '</w:pBdr>')


def unbox_long_equations(s):
    """Word cannot break an equation inside a border box, so a long boxed display equation runs off
    the page. For those, drop the equation's own box and draw the border round its paragraph
    instead: it still reads as boxed, and Word wraps the equation at its operators."""
    def fix(m):
        p = m.group(0)
        if p.count("<m:oMathPara>") != 1 or p.count("<m:borderBox>") != 1:
            return p
        inner = re.search(r"<m:oMath>\s*<m:borderBox>(?:<m:borderBoxPr>.*?</m:borderBoxPr>)?<m:e>(.*)</m:e>"
                          r"</m:borderBox>\s*</m:oMath>", p, flags=re.S)
        if not inner:
            return p     # the box is only part of the equation: leave it
        visible = "".join(re.findall(r"<m:t[^>]*>([^<]*)</m:t>", inner.group(1)))
        if len(visible) <= WRAP_CHARS:
            return p
        p = p[:inner.start()] + "<m:oMath>" + inner.group(1) + "</m:oMath>" + p[inner.end():]
        return re.sub(r"(<w:pPr>\s*<w:pStyle [^>]*/>)", r"\1" + BOX_BORDER, p, count=1)
    return re.sub(r"<w:p>(?:(?!</w:p>).)*?<m:oMathPara>.*?</w:p>", fix, s, flags=re.S)


def to_docx(md_path, docx_path, ref, title):
    import re as _re
    import zipfile
    import pypandoc
    lua, n_snippets = snippet_lua_filter(read_exact(md_path))
    r = subprocess.run([pypandoc.get_pandoc_path(), str(md_path.name), "-f", "commonmark_x", "-t", "docx",
                        "--reference-doc", str(ref), "--resource-path", str(HERE),
                        "--lua-filter", str(lua),
                        "-o", str(docx_path)],
                       cwd=HERE, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f"pandoc failed on {md_path.name}: {r.stderr}")
    warnings = [w for w in r.stderr.splitlines() if w.strip()]
    # document properties: title and author (pandoc shows no title block, as the paper has its own heading)
    tmp = docx_path.with_suffix(".tmp")
    with zipfile.ZipFile(docx_path) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "docProps/core.xml":
                s = data.decode("utf-8")
                t = html.escape(title)
                s = (_re.sub(r"<dc:title>.*?</dc:title>", f"<dc:title>{t}</dc:title>", s)
                     if "<dc:title>" in s else s.replace("</cp:coreProperties>", f"<dc:title>{t}</dc:title></cp:coreProperties>"))
                # the author goes in the document properties only (the front matter already names the author)
                a = html.escape(AUTHOR)
                s = (_re.sub(r"<dc:creator>.*?</dc:creator>", f"<dc:creator>{a}</dc:creator>", s)
                     if "<dc:creator>" in s else s.replace("</cp:coreProperties>", f"<dc:creator>{a}</dc:creator></cp:coreProperties>"))
                data = s.encode("utf-8")
            elif item.filename == "word/document.xml":
                # pandoc writes <m:nor/> and <m:sty/> together, which the schema forbids;
                # <m:nor/> (normal, upright text) already gives the same look
                s = data.decode("utf-8")
                s = _re.sub(r"(<m:nor\s*/>)\s*<m:sty[^>]*/>", r"\1", s)
                # matrix column properties: the schema wants <m:count> before <m:mcJc>
                s = _re.sub(r"<m:mcPr>\s*(<m:mcJc[^>]*/>)\s*(<m:count[^>]*/>)\s*</m:mcPr>",
                            r"<m:mcPr>\2\1</m:mcPr>", s)
                s = unbox_long_equations(s)
                data = s.encode("utf-8")
            elif item.filename == "[Content_Types].xml":
                s = data.decode("utf-8")
                for ext, ctype in (("png", "image/png"), ("jpeg", "image/jpeg"), ("jpg", "image/jpeg")):
                    if f'Extension="{ext}"' not in s:
                        s = s.replace("</Types>", f'<Default Extension="{ext}" ContentType="{ctype}"/></Types>')
                data = s.encode("utf-8")
            zout.writestr(item, data)
    tmp.replace(docx_path)
    with zipfile.ZipFile(docx_path) as z:
        doc = z.read("word/document.xml").decode("utf-8")
        images = len([n for n in z.namelist() if n.startswith("word/media/")])
    return {"equations": doc.count("<m:oMath>") + doc.count("<m:oMath "),
            "display": doc.count("<m:oMathPara"), "images": images, "warnings": warnings,
            "snippets": n_snippets, "code blocks left": doc.count('w:val="SourceCode"')}


def main():
    make_pdf = "--pdf" in sys.argv
    make_docx = "--docx" in sys.argv
    ref = None
    skipped = []
    BUILD.mkdir(exist_ok=True)
    print(f"{'Working paper':58} {'words':>7} {'heads':>6} {'eqns':>5} {'rows':>6} {'figs':>5}  check")
    for num, src_name, out_name, jel, keys in PAPERS:
        out, src, sha = build_md(num, src_name, out_name, jel, keys)
        n_cites = verify(out, src)
        c_src, c_out = counts(src), counts(read_exact(out))
        assert all(c_out[k] >= c_src[k] for k in c_src), (out_name, c_src, c_out)
        print(f"{out_name[:58]:58} {c_src['words']:>7} {c_src['headings']:>6} {c_src['display equations']:>5} "
              f"{c_src['table rows']:>6} {c_src['figures']:>5}  source reproduced exactly; "
              f"{n_cites} citations as 'Working Paper No.'")
        if make_pdf:
            h = BUILD / f"{out_name}.html"
            h.write_text(to_html(out, title_of(src)), encoding="utf-8")
            pdf = HERE / f"{out_name}.pdf"
            to_pdf(h, pdf)
            from pypdf import PdfReader
            print(f"{'':58} PDF: {len(PdfReader(str(pdf)).pages)} pages")
        if make_docx:
            if ref is None:
                ref = make_reference_docx()
            target = HERE / f"{out_name}.docx"
            try:
                if target.exists():
                    open(target, "r+b").close()
            except PermissionError:
                skipped.append(target.name)
                print(f"{'':58} Word: SKIPPED, the file is open in Word (close it and run again)")
                continue
            res = to_docx(out, target, ref, title_of(src))
            if (res["display"] < c_src["display equations"]
                    or res["images"] < c_src["figures"] + res["snippets"] or res["code blocks left"]):
                raise SystemExit(f"FAILED: {out_name}.docx is missing equations, figures or snippets: {res}")
            print(f"{'':58} Word: {res['display']} display equations, {res['equations']} equations in all, "
                  f"{res['images'] - res['snippets']} figures, {res['snippets']} diagram snippets" + (f"; pandoc warnings: {res['warnings']}" if res["warnings"] else ""))
    if skipped:
        raise SystemExit("Built and checked, except these Word files, which are open in Word: " + ", ".join(skipped))
    print("All working papers built and checked.")


if __name__ == "__main__":
    main()
