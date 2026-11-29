#!/usr/bin/env python3
"""Build the student book (French and English) as self-contained HTML and PDF.

Usage:  python3 docs/book/etudiant/build_book.py [fr en]
Output: docs/book/etudiant/dist/Ramanujan_<lang>.html and .pdf  (not committed)

Needs: python package `markdown-it-py`, and Google Chrome or Chromium (headless).
Mathematics is typeset by MathJax (fetched once from a CDN at build time) and
stored in the HTML as SVG, so the resulting files need no network to read.
Figures come from make_figures.py and are embedded in the HTML.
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
@page { size: A4; margin: 22mm 20mm 22mm 20mm; }
html { font-size: 11.5pt; }
body { font-family: "Palatino Linotype", Palatino, "Book Antiqua", "URW Palladio L", Georgia, serif;
       line-height: 1.5; color: #1b1b2f; max-width: 46rem; margin: 2rem auto; padding: 0 1.2rem; }
h1 { font-size: 2.1rem; line-height: 1.2; text-align: center; margin: 5rem 0 1.5rem; }
h2 { font-size: 1.5rem; margin-top: 2.6rem; border-bottom: 2px solid #e09f3e; padding-bottom: .25rem;
     break-before: page; }
h3 { font-size: 1.15rem; margin-top: 1.8rem; color: #2a6f97; }
hr { border: 0; border-top: 1px solid #d8d8e0; margin: 2rem 0; }
p, li { text-align: justify; hyphens: auto; }
img { display: block; max-width: 100%; margin: 1.2rem auto .3rem; break-inside: avoid; }
img + em, p > img + br + em { display: block; text-align: center; }
table { border-collapse: collapse; margin: 1rem auto; font-size: .88rem; break-inside: auto; }
th, td { border: 1px solid #c9c9d6; padding: .28rem .55rem; text-align: left; vertical-align: top; }
th { background: #f3efe6; }
code { font-family: "DejaVu Sans Mono", Menlo, Consolas, monospace; font-size: .84em; background: #f4f4f8;
       padding: .05em .25em; border-radius: 3px; overflow-wrap: anywhere; }
pre { background: #f4f4f8; border-left: 4px solid #2d6a4f; padding: .7rem .9rem; overflow-x: auto;
      white-space: pre-wrap; break-inside: avoid; }
pre code { background: none; padding: 0; font-size: .8rem; }
blockquote { margin: 1.2rem 0; padding: .6rem 1rem; border-left: 4px solid #8d99ae; background: #fafafc;
             break-inside: avoid; }
blockquote.alexis { border-left-color: #e09f3e; background: #fff8ea; border-radius: 0 8px 8px 0; }
blockquote.dedication { border: 0; background: none; text-align: center; font-style: italic; margin: 3rem 2rem; }
blockquote.dedication p { text-align: center; }
.caption { text-align: center; font-size: .9rem; color: #444; margin: 0 1.5rem 1.4rem; }
mjx-container[display="true"] { margin: .9rem 0 !important; break-inside: avoid; overflow-x: auto; overflow-y: hidden; }
@media print { body { max-width: none; margin: 0; padding: 0; } a { color: inherit; text-decoration: none; } }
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


def embed_images(body, lang_dir):
    def sub(m):
        path = os.path.join(lang_dir, m.group(1))
        data = base64.b64encode(open(path, "rb").read()).decode()
        return f'src="data:image/svg+xml;base64,{data}"'

    return re.sub(r'src="(figures/[^"]+\.svg)"', sub, body)


def decorate(body):
    body = re.sub(r"<blockquote>\s*<p><strong>(Pour Alexis|For Alexis)\.", r'<blockquote class="alexis"><p><strong>\1.', body)
    body = re.sub(r"<blockquote>\s*<p><strong>(À mon fils|To my son)", r'<blockquote class="dedication"><p><strong>\1', body)
    body = re.sub(r"<blockquote>\s*<p><em>(À la déesse|To the goddess)", r'<blockquote class="dedication"><p><em>\1', body)
    body = re.sub(r"<p><em>(Figure \d+ — .*?)</em></p>", r'<p class="caption"><em>\1</em></p>', body, flags=re.S)
    return body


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
    body = embed_images(decorate(restore_math(body, store)), lang_dir)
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
