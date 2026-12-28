#!/usr/bin/env python3
"""Step 6: Check rendered PDF text and review sources for language, clarity,
glued tokens, repeated words, and formatting defects (no *.log read)."""
from __future__ import annotations

import re
from pathlib import Path

REPO = Path("/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/ram-review-journal-v12")
AR = REPO / "docs/elenchus/autoresearch"
OUT = Path("/mnt/data/xdev-cache/agora-wt/agy-review-journal-v12-out")

pdf_txt = (OUT / "paper_pdftotext.txt").read_text(encoding="utf-8")

print("=== 1. REPEATED WORDS CHECK ===")
for name, p in [
    ("paper_pdftotext.txt", OUT / "paper_pdftotext.txt"),
    ("PRINCIPLES.md", AR / "programme/PRINCIPLES.md"),
    ("REGISTER.md", AR / "REGISTER.md"),
    ("open_hypotheses_review/README.md", AR / "open_hypotheses_review/README.md"),
]:
    txt = p.read_text(encoding="utf-8")
    for m in re.finditer(r"\b([A-Za-z]{2,})\s+\1\b", txt, re.I):
        w = m.group(1)
        if w.lower() in ("had", "that"):
            # still print with context
            pass
        lno = txt.count("\n", 0, m.start()) + 1
        line = txt.splitlines()[lno - 1]
        print(f"  {name}:{lno}: '{m.group(0)}' in: {line.strip()[:110]}")

print("\n=== 2. TABLE ORDER IN RENDERED PDF ===")
for i, line in enumerate(pdf_txt.splitlines(), 1):
    if re.match(r"^Table \d+:", line.strip()):
        print(f"  line {i:4d}: {line.strip()[:100]}")

print("\n=== 3. GLUED / SUSPICIOUS TOKENS IN PDF TEXT (nolinkurl spaces, raw quotes, ?? refs) ===")
for i, line in enumerate(pdf_txt.splitlines(), 1):
    if "??" in line or "notdeposited" in line or "’triad" in line or "’Deep" in line or "’S12" in line or "(title not checked" in line:
        print(f"  line {i:4d}: {line.strip()[:120]}")
