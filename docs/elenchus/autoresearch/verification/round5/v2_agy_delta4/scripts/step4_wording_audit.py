#!/usr/bin/env python3
"""Step 4: Sentence-by-sentence empirical wording audit of `check_axioms.py` docstring,
`after/docs/README_lean_niemeier_paragraph.md`, and `after/docs/DISCOVERIES_ix2_first_item.md`.

Tests every sentence that states what the script accepts, refuses, or does not do with concrete
inputs, recording exit code, message, and truth value.
Exits non-zero (1) if any prose sentence is refuted or requires a qualification/edge-case note.
"""
from __future__ import annotations

import json
import subprocess
import sys
import time
from pathlib import Path
from typing import NamedTuple

DELTA4 = Path("/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4")
CHECKER = DELTA4 / "after/dualscale/lean-niemeier/check_axioms.py"
REAL_LEDGER = DELTA4 / "after/dualscale/lean-niemeier/AXIOMS.txt"
REAL_LAKE = DELTA4 / "real_outputs/audit_lake.out"
OUT_DIR = DELTA4 / "out/raw/step4_wording_inputs"

STD = "[propext, Classical.choice, Quot.sound]"
FIRST = "'DualScale.Niemeier.representationNumber_two_mul' depends on axioms: [propext, Classical.choice, Quot.sound]"
SECOND = "'DualScale.Niemeier.representationNumber_sub_dvd' depends on axioms: [propext, Classical.choice, Quot.sound]"


class SentenceProbe(NamedTuple):
    sid: str
    location: str
    sentence: str
    probe_desc: str
    out_bytes: bytes
    ledger_bytes: bytes | None
    expected_rc_if_literal: int


def run_probe(p: SentenceProbe) -> dict[str, object]:
    op = OUT_DIR / f"{p.sid.lower()}.out"
    op.write_bytes(p.out_bytes)
    if p.ledger_bytes is not None:
        lp = OUT_DIR / f"{p.sid.lower()}.ledger"
        lp.write_bytes(p.ledger_bytes)
    else:
        lp = REAL_LEDGER
    t0 = time.monotonic()
    proc = subprocess.run([sys.executable, str(CHECKER), str(op), str(lp)], capture_output=True, text=True, check=False)
    dt = time.monotonic() - t0
    lines = proc.stdout.strip().splitlines()
    msg = " | ".join(l.strip() for l in lines[:2])
    holds = proc.returncode == p.expected_rc_if_literal
    return {
        "id": p.sid,
        "location": p.location,
        "sentence": p.sentence,
        "probe_desc": p.probe_desc,
        "expected_rc": p.expected_rc_if_literal,
        "observed_rc": proc.returncode,
        "literal_holds": holds,
        "time_s": round(dt, 4),
        "first_lines": msg,
        "out_path": str(op),
        "ledger_path": str(lp),
    }


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    clean = REAL_LAKE.read_text(encoding="utf-8")
    clean_b = REAL_LAKE.read_bytes()
    ledger = REAL_LEDGER.read_text(encoding="utf-8")
    ledger_b = REAL_LEDGER.read_bytes()

    probes: list[SentenceProbe] = [
        SentenceProbe(
            "SW01", "check_axioms.py:8-9 (single-module build_local.py)",
            "The first file is the standard output of Lean for `Niemeier/Audit.lean`, as `lake lean`, `lake_local.py lean` or `build_local.py Niemeier.Audit` give it.",
            "`build_local.py Niemeier.Audit` stdout when imports are already built (`overlay`, `plan: 1`, `=== Niemeier.Audit`, 169 entries, `built 1/1`)",
            ("overlay: 0 new link(s) to TauCeti's build\nplan: 1 module(s), 1 job(s)\n=== Niemeier.Audit [Niemeier/Audit.lean]: rc=0 14s\n" + clean + "built 1/1\n").encode("utf-8"),
            None, 0,
        ),
        SentenceProbe(
            "SW02", "check_axioms.py:8-9 (multi-module build_local.py when a dependency is stale)",
            "The first file is the standard output of Lean for `Niemeier/Audit.lean`, as ... `build_local.py Niemeier.Audit` give it.",
            "`build_local.py Niemeier.Audit` stdout when `Niemeier.Bridge` is stale (`plan: 2` .. `built 2/2`, printing `Bridge`'s 10 `#print axioms` lines before `Audit`'s 169)",
            ("overlay: 0 new link(s) to TauCeti's build\nplan: 2 module(s), 1 job(s)\n=== Niemeier.Bridge [Niemeier/Bridge.lean]: rc=0 5s\n"
             + "\n".join(clean.splitlines()[:10]) + "\n=== Niemeier.Audit [Niemeier/Audit.lean]: rc=0 14s\n" + clean + "built 2/2\n").encode("utf-8"),
            None, 0,  # Literal naive reading of `build_local.py Niemeier.Audit` expects 0; script returns 1
        ),
        SentenceProbe(
            "SW03", "check_axioms.py:9-10",
            "It is not a build log: a line with Lake's prefix (`info: <file>:<line>:<col>: ...`), a warning, or any other text is refused.",
            "Clean entries preceded by `info: Niemeier/Audit.lean:27:0: ` on line 1 and `warning: unused variable` on line 2",
            (f"info: Niemeier/Audit.lean:27:0: {FIRST}\nwarning: Niemeier/Audit.lean:1:0: unused\n" + clean).encode("utf-8"),
            None, 1,
        ),
        SentenceProbe(
            "SW04", "check_axioms.py:18-19 (trailing text / leading space)",
            "It starts at the start of a line and ends its line (a carriage return before the line feed is accepted).",
            "Trailing space after `]` on line 1 of output (`[propext, Classical.choice, Quot.sound] `)",
            clean.replace(FIRST, FIRST + " ", 1).encode("utf-8"),
            None, 1,
        ),
        SentenceProbe(
            "SW05", "check_axioms.py:18-19 (bare CR at EOF with no LF)",
            "It starts at the start of a line and ends its line (a carriage return before the line feed is accepted).",
            "Final entry ending with bare `\\r` at EOF and NO line feed `\\n` (`clean[:-1] + '\\r'`)",
            clean_b[:-1] + b"\r",
            None, 1,  # Strict reading "before the line feed" would reject bare \r without \n; `\r?$` accepts it (rc=0)
        ),
        SentenceProbe(
            "SW06", "check_axioms.py:19",
            "There is one space after the name and one after the colon.",
            "Two spaces after colon (`depends on axioms:  [propext, ...]`) in output",
            clean.replace("depends on axioms: [", "depends on axioms:  [", 1).encode("utf-8"),
            None, 1,
        ),
        SentenceProbe(
            "SW07", "check_axioms.py:19-22",
            "The list holds one axiom or more; an axiom is a run of characters other than white space, commas and square brackets; two axioms are separated by a comma followed either by one space, or by a line break and one space or more.",
            "1-axiom entry + 3-space wrapped entry in both files",
            (clean + "'DualScale.one_ax' depends on axioms: [propext]\n'DualScale.wrap_ax' depends on axioms: [propext,\n   Classical.choice,\n   Quot.sound]\n").encode("utf-8"),
            (ledger + "\n'DualScale.one_ax' depends on axioms: [propext]\n'DualScale.wrap_ax' depends on axioms: [propext, Classical.choice, Quot.sound]\n").encode("utf-8"),
            0,
        ),
        SentenceProbe(
            "SW08", "check_axioms.py:22-25 (empty name `''`)",
            "A name is not empty. Outside guillemets it holds no white space, square bracket or comma; it may hold primes (Lean prints `'foo''` for `foo'`). Between guillemets it holds anything but a closing guillemet, a carriage return and a line feed.",
            "Empty name `'' does not depend on any axioms` in both files",
            (clean + "'' does not depend on any axioms\n").encode("utf-8"),
            (ledger + "\n'' does not depend on any axioms\n").encode("utf-8"),
            1,
        ),
        SentenceProbe(
            "SW09", "check_axioms.py:22-25 (newline inside guillemets)",
            "Between guillemets it holds anything but a closing guillemet, a carriage return and a line feed.",
            "Line feed `\\n` inside guillemets `'DualScale.«line1\\nline2»' does not depend on any axioms` in both files",
            (clean + "'DualScale.«line1\nline2»' does not depend on any axioms\n").encode("utf-8"),
            (ledger + "\n'DualScale.«line1\nline2»' does not depend on any axioms\n").encode("utf-8"),
            1,
        ),
        SentenceProbe(
            "SW10", "check_axioms.py:25 (`2. An empty line.`)",
            "2. An empty line.",
            "Tab-only line `\\t\\n` between entries in output",
            ("\t\n" + clean).encode("utf-8"),
            None, 1,
        ),
        SentenceProbe(
            "SW11", "check_axioms.py:26-28 (`3. A status line of build_local.py`)",
            "3. A status line of `build_local.py`: `=== <module> [<file>]: rc=0 <n>s`, `built <n>/<n>` (the same number twice), `plan: <n> module(s), <n> job(s)`, `overlay: <n> new link(s) to TauCeti's build`.",
            "`built 1/2` (different numbers) in output",
            (clean + "built 1/2\n").encode("utf-8"),
            None, 1,
        ),
        SentenceProbe(
            "SW12", "check_axioms.py:29 (`4. In the ledger only: a comment, which is a line that starts with #.`)",
            "4. In the ledger only: a comment, which is a line that starts with `#`.",
            "`# comment` line in output (`rc=1` expected) vs `# comment` line in ledger",
            ("# comment in output\n" + clean).encode("utf-8"),
            None, 1,
        ),
        SentenceProbe(
            "SW13", "check_axioms.py:34-35 (whole-word standard axiom check)",
            "an entry of the output depends on an axiom other than `propext`, `Classical.choice`, `Quot.sound` (compared as whole words; this covers `sorryAx`);",
            "Suffix lookalike `Evil.propext` in both files",
            clean.replace(STD, "[Evil.propext, Classical.choice, Quot.sound]", 1).encode("utf-8"),
            ledger.replace(STD, "[Evil.propext, Classical.choice, Quot.sound]", 1).encode("utf-8"),
            1,
        ),
        SentenceProbe(
            "SW14", "check_axioms.py:36 (no entry in output or ledger)",
            "the output or the ledger holds no entry;",
            "Output containing ONLY valid status lines (`=== Niemeier.Audit [Niemeier/Audit.lean]: rc=0 1s\\nbuilt 1/1\\n`) and zero entries",
            b"=== Niemeier.Audit [Niemeier/Audit.lean]: rc=0 1s\nbuilt 1/1\n",
            None, 1,
        ),
        SentenceProbe(
            "SW15", "check_axioms.py:37-38 (duplicate in ledger & order difference)",
            "the entries of the output and those of the ledger differ: a name that is missing, a name that is new, a name that occurs twice, a different order, or a different list of axioms for a name.",
            "Middle entries 1 and 2 swapped in output against unaltered ledger",
            clean.replace(FIRST + "\n" + SECOND, SECOND + "\n" + FIRST, 1).encode("utf-8"),
            None, 1,
        ),
        SentenceProbe(
            "SW16", "README_lean_niemeier_paragraph.md:17-20 & DISCOVERIES_ix2_first_item.md:5",
            "Every line of the output and of the ledger must be part of an entry exactly as Lean prints it, an empty line, a status line of `build_local.py` or, in the ledger, a comment; a line that is none of these is a failure.",
            "Non-Lean identifier `'«»' does not depend on any axioms` (empty guillemets) in both files",
            (clean + "'«»' does not depend on any axioms\n").encode("utf-8"),
            (ledger + "\n'«»' does not depend on any axioms\n").encode("utf-8"),
            1,  # Lean cannot print `'«»'`, yet the docstring grammar (`«[^»\r\n]*»`) accepts it (rc=0)
        ),
        SentenceProbe(
            "SW17", "README_lean_niemeier_paragraph.md:31-32",
            "If Lake wrote anything else to the standard output there, the step would fail and name the lines.",
            "Lake job progress line `\u26a0 [19584/19587] Replayed Niemeier.LevelTwoTrace` on line 1 of `audit.out`",
            ("\u26a0 [19584/19587] Replayed Niemeier.LevelTwoTrace\n" + clean).encode("utf-8"),
            None, 1,
        ),
    ]

    results = [run_probe(p) for p in probes]
    qualifications = [r for r in results if not r["literal_holds"]]
    for r in results:
        tag = "HOLDS" if r["literal_holds"] else "QUALIFIED / EDGE MISMATCH"
        print(f"[{r['id']}] [{tag}] exp={r['expected_rc']} obs={r['observed_rc']} ({r['time_s']:.3f}s) @ {r['location']}")
        print(f"  Probe: {r['probe_desc']}")
        print(f"  Msg:   {r['first_lines']}")

    (DELTA4 / "out/raw/step4_results.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    print("=" * 110)
    print(f"Summary: {len(results) - len(qualifications)}/{len(results)} held unconditionally; {len(qualifications)} exposed minor qualifications.")
    return 1 if qualifications else 0


if __name__ == "__main__":
    sys.exit(main())
