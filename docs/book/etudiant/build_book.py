#!/usr/bin/env python3
"""Build the student book (French and English) as self-contained HTML and PDF.

Usage:  python3 docs/book/etudiant/build_book.py [fr en]
Output: docs/book/etudiant/dist/Ramanujan_<lang>.html and .pdf  (not committed)

Needs: python package `markdown-it-py`, and Google Chrome or Chromium (headless).
Mathematics is typeset by MathJax (fetched once from a CDN at build time) and
stored in the HTML as SVG, so the resulting files need no network to read.
Figures come from make_figures.py, make_figures2.py and parts/make_figures3.py (SVG) and photographs from images/ (JPEG);
all are embedded in the HTML as base64.
"""
import base64
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile

from markdown_it import MarkdownIt

HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(HERE, "dist")
MATHJAX = "https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-svg.js"

CSS = """
@page { size: A4; margin: 24mm 21mm 25mm 21mm;
  @bottom-center { content: counter(page); font: 9.5pt "EB Garamond", Georgia, serif; color: #8a7f6a; }
  @top-left { content: string(running, first); }
}
@page :left  { @top-left  { content: "Ramanujan"; font: italic 9pt "EB Garamond", Georgia, serif; color: #8a7f6a; } @top-right { content: none; } }
@page :right { @top-right { content: "SocrateAI · CC BY-SA 4.0"; font: italic 9pt "EB Garamond", Georgia, serif; color: #8a7f6a; } @top-left { content: none; } }
@page cover { margin: 0; @bottom-center { content: none; } @top-left { content: none; } @top-right { content: none; } }
@page plain { @bottom-center { content: none; } @top-left { content: none; } @top-right { content: none; } }
html { font-size: 12pt; }
body { font-family: "EB Garamond", "Palatino Linotype", Palatino, "Book Antiqua", Georgia, serif;
       line-height: 1.42; color: #1d1b16; max-width: 46rem; margin: 2rem auto; padding: 0 1.2rem;
       font-variant-numeric: oldstyle-nums; font-feature-settings: "liga", "onum"; }
h1, h2, h3, h4 { font-family: "EB Garamond", Georgia, serif; font-weight: 500; }
h3 { font-size: 1.22rem; margin-top: 1.9rem; margin-bottom: .4rem; color: #1f5a7d; break-after: avoid; }
h4 { font-size: 1.05rem; color: #7a4b12; font-style: italic; break-after: avoid; }
hr { border: 0; text-align: center; margin: 1.6rem 0; height: 1.2rem; }
hr::after { content: "\2756"; color: #c28b2e; font-size: .9rem; letter-spacing: .5em; }
p, li { text-align: justify; hyphens: auto; orphans: 3; widows: 3; }
p { margin: .5rem 0; }
img { display: block; max-width: 100%; margin: 1.2rem auto .3rem; break-inside: avoid; }
img[src^="data:image/jpeg"], img[src^="data:image/png"] { max-height: 11.5cm; width: auto; border: 1px solid #d9cfb8;
       padding: 5px; background: #fff; box-shadow: 0 2px 8px rgba(60,40,10,.18); }
.caption, p > em:only-child { }
.caption { text-align: center; font-size: .86rem; color: #4a4338; margin: 0 1.2rem 1.5rem; line-height: 1.3; }
p:has(> img) + p > em:only-child { display: block; text-align: center; font-size: .86rem; color: #4a4338; margin: 0 1.2rem 1.5rem; line-height: 1.3; font-style: normal; }
table { border-collapse: collapse; margin: 1.1rem auto; font-size: .86rem; break-inside: auto; font-variant-numeric: lining-nums; }
th, td { border-bottom: 1px solid #d8cfba; padding: .3rem .55rem; text-align: left; vertical-align: top; }
th { background: #f1e8d3; border-bottom: 2px solid #c28b2e; font-weight: 600; }
tr:nth-child(even) td { background: #fbf8f1; }
code { font-family: "DejaVu Sans Mono", Menlo, Consolas, monospace; font-size: .8em; background: #f2eee4;
       padding: .05em .25em; border-radius: 3px; overflow-wrap: anywhere; }
pre { background: #f6f3ea; border-left: 4px solid #2d6a4f; padding: .7rem .9rem; overflow-x: auto;
      white-space: pre-wrap; break-inside: avoid; border-radius: 0 6px 6px 0; }
pre code { background: none; padding: 0; font-size: .78rem; }
blockquote { margin: 1.2rem 0; padding: .6rem 1.1rem; border-left: 4px solid #8d99ae; background: #f8f7f3; break-inside: avoid; }
blockquote.alexis { border-left-color: #e09f3e; background: #fff6e2; border-radius: 0 10px 10px 0; }
blockquote.alexis::before { content: "\2605"; color: #e09f3e; float: right; font-size: 1.3rem; margin-left: .6rem; }
blockquote.dedication { border: 0; background: none; text-align: center; font-style: italic; margin: 2.4rem 2rem; }
blockquote.dedication p { text-align: center; }
mjx-container[display="true"] { margin: .9rem 0 !important; break-inside: avoid; overflow-x: auto; overflow-y: hidden; }

/* cover */
.cover { page: cover; break-after: page; height: 297mm; width: 210mm; box-sizing: border-box; margin: 0 auto; padding: 22mm 20mm 18mm;
  position: relative; overflow: hidden; color: #f4ead2; text-align: center;
  background: radial-gradient(ellipse at 50% 0%, #27467a 0%, #12233f 55%, #0a1426 100%);
  -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.cover .stars { position: absolute; inset: 0; opacity: .75;
  background-image: radial-gradient(1.2px 1.2px at 12% 18%, #fff 60%, transparent), radial-gradient(1px 1px at 83% 9%, #fff 60%, transparent),
    radial-gradient(1.4px 1.4px at 66% 31%, #ffe9b0 60%, transparent), radial-gradient(1px 1px at 28% 41%, #fff 60%, transparent),
    radial-gradient(1.2px 1.2px at 91% 52%, #fff 60%, transparent), radial-gradient(1px 1px at 7% 63%, #fff 60%, transparent),
    radial-gradient(1.5px 1.5px at 47% 76%, #ffe9b0 60%, transparent), radial-gradient(1px 1px at 76% 88%, #fff 60%, transparent),
    radial-gradient(1px 1px at 19% 92%, #fff 60%, transparent), radial-gradient(1.2px 1.2px at 55% 12%, #fff 60%, transparent); }
.cover > * { position: relative; }
.cover .kicker { letter-spacing: .38em; text-transform: uppercase; font-size: 10.5pt; color: #e3b45f; margin-top: 2mm; }
.cover h1 { font-size: 54pt; letter-spacing: .12em; text-transform: uppercase; margin: 8mm 0 3mm; color: #f6ecd3; font-weight: 500; line-height: 1.05; text-align: center; border: 0; }
.cover .sub { font-size: 19pt; font-style: italic; color: #e3b45f; line-height: 1.25; margin: 0 8mm 7mm; }
.cover .portrait { width: 70mm; height: 88mm; margin: 0 auto 7mm; border-radius: 40mm 40mm 6mm 6mm; overflow: hidden;
  border: 2px solid #e3b45f; box-shadow: 0 0 0 5px rgba(227,180,95,.25), 0 6px 24px rgba(0,0,0,.5); }
.cover .portrait img { width: 100%; height: 100%; object-fit: cover; object-position: 50% 18%; margin: 0; border: 0; padding: 0; box-shadow: none; max-height: none; }
.cover .formula { font-size: 15pt; color: #cdbf9a; letter-spacing: .05em; margin: 4mm 0 0; font-style: italic; }
.cover .tag { font-size: 12pt; color: #d8cba8; margin: 4mm 14mm 0; line-height: 1.35; }
.cover .author { position: absolute; left: 0; right: 0; bottom: 24mm; font-size: 17pt; letter-spacing: .22em; text-transform: uppercase; color: #f6ecd3; }
.cover .edition { position: absolute; left: 0; right: 0; bottom: 13mm; font-size: 9.5pt; color: #a99e80; letter-spacing: .1em; }

/* dedication and contents */
.dedpage { page: plain; break-before: page; break-after: page; min-height: 200mm; display: flex; flex-direction: column; justify-content: center; }
.toc { page: plain; break-after: page; }
.toc h2.toc-title { break-before: auto; border: 0; font-size: 1.9rem; text-align: center; margin: 1rem 0 1.4rem; color: #12233f; }
.toc ol { list-style: none; margin: 0; padding: 0; }
.toc li { text-align: left; padding: .22rem 0; border-bottom: 1px dotted #cdbf9a; font-size: 1.02rem; }
.toc li a { color: #1d1b16; text-decoration: none; }
.toc li.part { border: 0; margin-top: .9rem; font-variant: small-caps; letter-spacing: .08em; color: #8a5a12; font-size: .95rem; }
.toc li .n { display: inline-block; width: 7.2rem; color: #a06a14; font-variant: small-caps; letter-spacing: .04em; }

/* chapter openers */
h2.chapter { break-before: page; border: 0; margin: 0 0 1.6rem; padding: 30mm 0 0; text-align: left; position: relative; }
h2.chapter .chno { display: block; font-variant: small-caps; letter-spacing: .3em; font-size: 1.05rem; color: #b5791a; margin-bottom: .35rem; }
h2.chapter .chtitle { display: block; font-size: 2.15rem; line-height: 1.12; color: #12233f; padding-bottom: .55rem; border-bottom: 3px double #c28b2e; }
h2.chapter.minor .chtitle { font-size: 2rem; }
.dropcap { float: left; font-size: 3.5em; line-height: .82; padding: .06em .1em 0 0; color: #b5791a; font-weight: 500; }

/* explainers */
section.explainer { margin: 1.8rem 0; padding: .2rem 1.1rem 1rem 1.2rem; background: #f3f7fb; border-left: 5px solid #2a6f97;
  border-radius: 0 10px 10px 0; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
section.explainer > h3 { margin-top: .9rem; color: #1b4f70; }
section.explainer > h3::before { content: "\25C6  "; color: #2a6f97; font-size: .8em; }

@media print { body { max-width: none; margin: 0; padding: 0; } a { color: inherit; text-decoration: none; } }
@media screen { .cover { margin: 0 auto 2rem; box-shadow: 0 4px 30px rgba(0,0,0,.35); } }
"""

MATH = re.compile(r"\$\$(.+?)\$\$|\$(?!\s)([^$\n]+?)(?<!\s)\$", re.S)
FENCE = re.compile(r"(^```.*?^```[ \t]*$)", re.S | re.M)


def protect_math(md):
    """Replace TeX by placeholders so Markdown does not touch it (outside code fences)."""
    store = []

    def sub(m):
        disp = m.group(1) is not None
        tex = m.group(1) if disp else m.group(2)
        store.append((disp, tex))
        return f"\x02M{len(store) - 1}\x03"

    parts = FENCE.split(md)
    for i in range(0, len(parts), 2):
        # keep inline code spans untouched
        chunks = re.split(r"(`[^`\n]*`)", parts[i])
        parts[i] = "".join(c if c.startswith("`") else MATH.sub(sub, c) for c in chunks)
    return "".join(parts), store


def restore_math(body, store):
    def sub(m):
        disp, tex = store[int(m.group(1))]
        tex = html.escape(tex, quote=False)
        return f"\\[{tex}\\]" if disp else f"\\({tex}\\)"

    return re.sub("\x02M(\\d+)\x03", sub, body)


MIME = {".svg": "image/svg+xml", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png"}


def embed_images(body, lang_dir):
    """Embed figures (SVG, in <lang>/figures/) and photographs (JPEG or PNG, in images/) as base64.

    A source is looked up relative to the language folder first (figures/x.svg, ../images/x.jpg),
    then relative to this folder (images/x.jpg), so that both spellings work.
    """
    def sub(m):
        rel = m.group(1)
        for base in (lang_dir, HERE):
            path = os.path.normpath(os.path.join(base, rel))
            if os.path.isfile(path):
                break
        else:
            sys.exit("image not found: " + rel)
        mime = MIME[os.path.splitext(path)[1].lower()]
        data = base64.b64encode(open(path, "rb").read()).decode()
        return f'src="data:{mime};base64,{data}"'

    return re.sub(r'src="((?:\.\./)?(?:figures|images)/[^"]+\.(?:svg|jpe?g|png))"', sub, body)


def decorate(body):
    body = re.sub(r"<blockquote>\s*<p><strong>(Pour Alexis|For Alexis)\.", r'<blockquote class="alexis"><p><strong>\1.', body)
    body = re.sub(r"<blockquote>\s*<p><strong>(À mon fils|To my son)", r'<blockquote class="dedication"><p><strong>\1', body)
    body = re.sub(r"<blockquote>\s*<p><em>(À la déesse|To the goddess)", r'<blockquote class="dedication"><p><em>\1', body)
    body = re.sub(r"<p><em>(Figure \d+ — .*?)</em></p>", r'<p class="caption"><em>\1</em></p>', body, flags=re.S)
    return body


COVER = {
    "en": dict(kicker="A student's book · a tribute", title="Ramanujan",
               sub="The Man Who Understood Eternity and the Universe",
               tag="Intuition, proof and the machine — from the notebooks of Kumbakonam to black holes",
               formula="1 + 2 + 3 + 4 + … = −1/12", toc="Contents",
               edition="Fifth edition · English · CC BY-SA 4.0", part_ch="Chapter", part_app="Appendix"),
    "fr": dict(kicker="Un livre de l'étudiant · un hommage", title="Ramanujan",
               sub="L'homme qui avait compris l'éternité et l'univers",
               tag="L'intuition, la preuve et la machine — des carnets de Kumbakonam aux trous noirs",
               formula="1 + 2 + 3 + 4 + … = −1/12", toc="Table des matières",
               edition="Cinquième édition · français · CC BY-SA 4.0", part_ch="Chapitre", part_app="Annexe"),
}


def slug(text):
    t = re.sub(r"<[^>]+>|\\\(.*?\\\)", "", text)
    t = re.sub(r"[^A-Za-z0-9]+", "-", t).strip("-").lower()
    return t[:40] or "sec"


def restructure(body, lang):
    """Cover, dedication page, table of contents, chapter openers, drop caps and explainer boxes."""
    c = COVER[lang]
    # drop the markdown title block (h1, tagline, author) up to the first rule
    m = re.search(r"<hr\s*/?>", body)
    head = body[:m.end()]
    body = body[m.end():]
    author = re.search(r"<p><em>([^<]+)</em></p>", head)
    author = author.group(1) if author else "Xavier Callens"
    portrait = ""
    pp = os.path.join(HERE, "images", "img01_ramanujan_1913.jpg")
    if os.path.isfile(pp):
        portrait = ('<div class="portrait"><img alt="" src="data:image/jpeg;base64,%s"></div>'
                    % base64.b64encode(open(pp, "rb").read()).decode())
    cover = (f'<section class="cover"><div class="stars"></div><div class="kicker">{c["kicker"]}</div>'
             f'<h1>{c["title"]}</h1><div class="sub">{c["sub"]}</div>{portrait}'
             f'<div class="formula">{c["formula"]}</div><div class="tag">{c["tag"]}</div>'
             f'<div class="author">{html.escape(author)}</div><div class="edition">{c["edition"]}</div></section>')
    # dedication page: everything up to the next rule
    m = re.search(r"<hr\s*/?>", body)
    ded = body[:m.start()]
    body = body[m.end():]
    # headings -> structured openers with ids; collect the table of contents
    toc, used = [], set()

    def h2(mm):
        inner = mm.group(1)
        mc = re.match(r"(Chapter|Chapitre) (\d+) — (.*)$", inner, re.S)
        ma = re.match(r"(Appendix|Annexe) ([A-Z]) — (.*)$", inner, re.S)
        mi = re.match(r"(Interlude) — (.*)$", inner, re.S)
        sid = slug(inner)
        while sid in used:
            sid += "x"
        used.add(sid)
        if mc:
            no, ti = f"{mc.group(1)} {mc.group(2)}", mc.group(3)
            toc.append(("ch", no, ti, sid))
            return f'<h2 class="chapter" id="{sid}"><span class="chno">{no}</span><span class="chtitle">{ti}</span></h2>'
        if mi:
            no, ti = mi.group(1), mi.group(2)
            toc.append(("int", no, ti, sid))
            return f'<h2 class="chapter interlude" id="{sid}"><span class="chno">{no}</span><span class="chtitle">{ti}</span></h2>'
        if ma:
            no, ti = f"{ma.group(1)} {ma.group(2)}", ma.group(3)
            toc.append(("app", no, ti, sid))
            return f'<h2 class="chapter" id="{sid}"><span class="chno">{no}</span><span class="chtitle">{ti}</span></h2>'
        toc.append(("misc", "", inner, sid))
        return f'<h2 class="chapter minor" id="{sid}"><span class="chtitle">{inner}</span></h2>'

    body = re.sub(r"<h2>(.*?)</h2>", h2, body, flags=re.S)
    # drop cap on the first paragraph after each chapter opener
    def drop(mm):
        p = mm.group(2)
        if re.match(r"[A-Za-zÀ-ÿ]", p):
            p = f'<span class="dropcap">{p[0]}</span>{p[1:]}'
        return mm.group(1) + p

    body = re.sub(r'(</h2>\s*<p>)(?=[^<\\])(.*?)(?=</p>)', lambda mm: drop(mm), body, count=0, flags=re.S) if False else body
    body = re.sub(r'(<h2 class="chapter[^>]*>.*?</h2>\s*<p>)([A-Za-zÀ-ÿ])', lambda mm: mm.group(1) + f'<span class="dropcap">{mm.group(2)}</span>', body, flags=re.S)
    # explainer boxes: from an "Explainer"/"Explication" h3 to the next h2/h3
    def expl(mm):
        return f'<section class="explainer">{mm.group(0)}</section>'

    body = re.sub(r'<h3>(?:Explainer|Explication)\b.*?(?=<h2|<h3|<hr|$)', expl, body, flags=re.S)
    # table of contents
    items = []
    for kind, no, ti, sid in toc:
        if kind == "misc":
            items.append(f'<li class="part"><a href="#{sid}">{ti}</a></li>')
        else:
            items.append(f'<li><a href="#{sid}"><span class="n">{no}</span>{ti}</a></li>')
    tocs = f'<nav class="toc"><h2 class="toc-title">{c["toc"]}</h2><ol>{"".join(items)}</ol></nav>'
    return cover + f'<section class="dedpage">{ded}</section>' + tocs + body


def chrome():
    for name in ("google-chrome", "chromium", "chromium-browser"):
        if shutil.which(name):
            return name
    sys.exit("Chrome or Chromium is required")


def build(lang):
    lang_dir = os.path.join(HERE, lang)
    md = open(os.path.join(lang_dir, "main.md"), encoding="utf-8").read()
    title = re.search(r"^# (.+)$", md, re.M).group(1)
    text, store = protect_math(md)
    body = MarkdownIt("commonmark", {"html": True}).enable("table").render(text)
    body = embed_images(restructure(decorate(restore_math(body, store)), lang), lang_dir)
    page = f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<style>{CSS}</style>
<script>window.MathJax = {{ tex: {{ inlineMath: [['\\\\(', '\\\\)']], displayMath: [['\\\\[', '\\\\]']] }},
  svg: {{ fontCache: 'none' }}, options: {{ enableMenu: false }} }};</script>
<script id="mj" src="{MATHJAX}"></script>
</head><body>
{body}
</body></html>
"""
    os.makedirs(DIST, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        raw = os.path.join(tmp, "raw.html")
        open(raw, "w", encoding="utf-8").write(page)
        base = [chrome(), "--headless", "--no-sandbox", "--disable-gpu", "--virtual-time-budget=60000"]
        dom = subprocess.run(base + ["--dump-dom", "file://" + raw], capture_output=True, text=True, check=True).stdout
    if "<mjx-container" not in dom:
        sys.exit("MathJax did not run (no network?)")
    # drop the scripts: the typeset SVG is now part of the document
    dom = re.sub(r"<script\b.*?</script>", "", dom, flags=re.S)
    out_html = os.path.join(DIST, f"Ramanujan_{lang}.html")
    open(out_html, "w", encoding="utf-8").write(dom)
    out_pdf = os.path.join(DIST, f"Ramanujan_{lang}.pdf")
    subprocess.run([chrome(), "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={out_pdf}", "file://" + out_html], capture_output=True, check=True)
    print(lang, out_html, os.path.getsize(out_html), out_pdf, os.path.getsize(out_pdf))


if __name__ == "__main__":
    for lang in sys.argv[1:] or ["fr", "en"]:
        build(lang)
