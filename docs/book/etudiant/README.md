# Student book — Ramanujan: The Man Who Understood Eternity and the Universe

A tribute to Srinivasa Ramanujan, to Namagiri, and to G. H. Hardy, in two languages.

| Language | Source | Figures |
|---|---|---|
| Français | [`fr/main.md`](fr/main.md) | `fr/figures/` |
| English | [`en/main.md`](en/main.md) | `en/figures/` |

Each idea is given three times: the intuition (diagram, worked example), a human
proof at university level (Appendix E), and the Lean 4 proof checked in this
repository (Appendix D explains how to read it). Every claim carries a tag saying
whether it is proved in Lean, a cited theorem, physics, a conjecture, or false.

## Build

```bash
python3 docs/book/etudiant/make_figures.py   # regenerates the SVG figures (both languages)
python3 docs/book/etudiant/build_book.py     # writes dist/Ramanujan_{fr,en}.{html,pdf}
```

`build_book.py` needs `markdown-it-py` and headless Chrome or Chromium. MathJax is
fetched from a CDN once, at build time; the HTML and PDF it writes are
self-contained. `dist/` is not committed; built books are attached to releases.
