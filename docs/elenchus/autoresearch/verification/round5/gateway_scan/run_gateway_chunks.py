#!/usr/bin/env python3
"""Static scan of the five Lean files on the HiveMind gateway, in pieces the gateway reads in full.

The gateway reads about the first 8 KiB of a submission (see probe_limit.out), so each file is cut at line
boundaries into pieces of at most 6000 characters. The "signature" of a piece is one of its own lines, so
the signature test holds by construction: what this run tests is the gateway's scan for forbidden tokens
(sorry, admit, custom axiom), drift flags and vacuity flags. Two altered pieces are controls that must fail.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[6]
ANSE = os.environ.get("ANSE_DIR", str(Path.home() / "xdev" / "AutoevolveAI"))
OUT = Path(__file__).resolve().parent
FILES: list[str] = [
    "dualscale/lean/DualScale/Elenchus/Autoresearch/H61.lean",
    "dualscale/lean-niemeier/Niemeier/LevelTwoTrace.lean",
    "dualscale/lean/DualScale/Elenchus/Autoresearch/H65.lean",
    "dualscale/lean-niemeier/Niemeier/RealZeroIntervals.lean",
    "dualscale/lean/DualScale/Elenchus/Autoresearch/H76.lean",
]
LIMIT: int = 6000


def pieces(text: str) -> list[str]:
    out: list[str] = []
    cur = ""
    for line in text.splitlines(keepends=True):
        if cur and len(cur) + len(line) > LIMIT:
            out.append(cur)
            cur = ""
        cur += line
    if cur:
        out.append(cur)
    return out


def pick_signature(piece: str) -> str:
    lines = [ln.strip() for ln in piece.splitlines() if len(ln.strip()) > 12]
    for ln in lines:
        if ln.startswith(("theorem ", "lemma ", "def ", "noncomputable def ")):
            return ln
    return lines[0]


def remote(sig: str, code: str) -> dict[str, object]:
    res = subprocess.run([ANSE + "/.venv/bin/python", "-m", "anse.formal.jepa_leanlm_prover", "--audit", "--openrouter",
                          "--signature", sig, "--code", code], cwd=ANSE, capture_output=True, text=True, check=False,
                         timeout=180)
    try:
        r = json.loads(res.stdout)["remote_audit"]
    except (json.JSONDecodeError, KeyError):
        return {"error": (res.stderr.strip().splitlines() or ["no output"])[-1][:200]}
    return {k: r.get(k) for k in ("passed", "signature_preserved", "forbidden_tokens", "semantic_drift_flags",
                                  "physical_vacuity_flags", "disallowed_axioms")}


def main() -> int:
    rows: list[dict[str, object]] = []
    total_chars = 0
    for rel in FILES:
        text = (REPO / rel).read_text(encoding="utf-8")
        ps = pieces(text)
        assert "".join(ps) == text
        for i, p in enumerate(ps):
            total_chars += len(p)
            rows.append({"file": rel.rsplit("/", 1)[1], "piece": f"{i + 1}/{len(ps)}", "chars": len(p), **remote(pick_signature(p), p)})
            print(json.dumps(rows[-1]), flush=True)
    base = pieces((REPO / FILES[0]).read_text(encoding="utf-8"))[0]
    c1 = base + "\ntheorem control_one : (1 : Nat) = 2 := by sorry\n"
    c2 = base + "\naxiom control_two : (1 : Nat) = 2\n"
    ctrl = [{"file": "CONTROL sorry", **remote(pick_signature(base), c1)},
            {"file": "CONTROL axiom", **remote(pick_signature(base), c2)}]
    for c in ctrl:
        print(json.dumps(c), flush=True)
    n_pass = sum(1 for r in rows if r.get("passed") is True)
    ok = n_pass == len(rows) and all(c.get("passed") is False for c in ctrl)
    summary = {"pieces": len(rows), "pieces_passed": n_pass, "characters_scanned": total_chars,
               "controls_rejected": sum(1 for c in ctrl if c.get("passed") is False), "controls": len(ctrl), "ok": ok}
    (OUT / "chunks.json").write_text(json.dumps({"summary": summary, "rows": rows, "controls": ctrl}, indent=1), encoding="utf-8")
    print("SUMMARY", json.dumps(summary))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
