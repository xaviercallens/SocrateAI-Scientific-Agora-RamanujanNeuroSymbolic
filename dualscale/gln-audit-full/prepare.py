#!/usr/bin/env python3
"""Fetch Challenge.lean of constantterm/gln at a pinned commit, check its SHA-256, and generate the witness files.

The witness files are those of ../gln-audit/GlnAudit, with one change: the import of an extract is replaced by the
import of the whole Challenge.lean. No proof is edited. Standard library only.

    python3 prepare.py [path/to/Challenge.lean]
"""
import hashlib
import pathlib
import re
import sys
import urllib.request

COMMIT = "9924a353b78b2920c20fdf585ae0e302d6206451"
SHA256 = "7192667d9446d5714487fb3907e57df3184e74b949f0810ab0477fc7f0b54e1d"
HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE.parent / "gln-audit" / "GlnAudit"
FILES = ("MotiveWitnesses", "PositivityWitnesses", "PositivityFamily")
IMPORTS = {"GlnAudit.MotiveSlice": "Challenge", "GlnAudit.PositivitySlice": "Full.MotiveWitnesses"}

if len(sys.argv) > 1:
    data = pathlib.Path(sys.argv[1]).read_bytes()
else:
    url = f"https://raw.githubusercontent.com/constantterm/gln/{COMMIT}/Challenge.lean"
    data = urllib.request.urlopen(url, timeout=120).read()
if hashlib.sha256(data).hexdigest() != SHA256:
    sys.exit("Challenge.lean: SHA-256 differs from the pinned one")
(HERE / "Challenge.lean").write_bytes(data)
for name in FILES:
    text = (SRC / f"{name}.lean").read_text(encoding="utf-8")
    found = re.findall(r"^import (\S+)$", text, flags=re.M)
    if len(found) != 1:
        sys.exit(f"{name}: expected exactly one import")
    new = IMPORTS.get(found[0], found[0].replace("GlnAudit.", "Full."))
    text = text.replace(f"import {found[0]}\n", f"import {new}\n", 1)
    (HERE / "Full" / f"{name}.lean").write_text(text, encoding="utf-8")
    print(f"Full/{name}.lean: import {found[0]} -> {new}")
