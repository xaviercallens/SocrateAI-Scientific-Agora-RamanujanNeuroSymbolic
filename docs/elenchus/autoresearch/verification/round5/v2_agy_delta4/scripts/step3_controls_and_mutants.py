#!/usr/bin/env python3
"""Step 3: Run `test_check_axioms.py`, test 11 new distinct weakened copies of `check_axioms.py`
(WM01-WM11, none in the 34 `MUTANTS` of `test_check_axioms.py`, each proven a real weakening via a
concrete bad input that v3 refuses and the mutant accepts), and verify cases whose expected words
can be produced for a reason other than the one in their name.

Exits non-zero (1) if any weakened copy survives all 59 controls uncaught.
"""
from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import NamedTuple

DELTA4 = Path("/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4")
SCRIPT = DELTA4 / "after/dualscale/lean-niemeier/check_axioms.py"
TESTS = DELTA4 / "after/dualscale/lean-niemeier/test_check_axioms.py"
LEDGER = DELTA4 / "after/dualscale/lean-niemeier/AXIOMS.txt"


class CustomMutant(NamedTuple):
    mid: str
    description: str
    old: str
    new: str
    bad_input_desc: str
    build_bad_pair: object  # Callable[[str, str], tuple[str, str]]


def load_test_module():
    spec = importlib.util.spec_from_file_location("tca", str(TESTS))
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules["tca"] = mod
    spec.loader.exec_module(mod)
    return mod


def run_main_direct(main_fn, out_text: str, ledger_text: str, folder: Path) -> tuple[int, str]:
    import contextlib
    import io
    op = folder / "probe.out"
    lp = folder / "probe.ledger"
    op.write_bytes(out_text.encode("utf-8"))
    lp.write_bytes(ledger_text.encode("utf-8"))
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = int(main_fn([str(op), str(lp)]))
    return rc, buf.getvalue()


def main() -> int:
    # 1. Run `python3 test_check_axioms.py` as subprocess
    t0 = time.monotonic()
    proc = subprocess.run(
        [sys.executable, str(TESTS)],
        cwd=str(TESTS.parent),
        capture_output=True,
        text=True,
        check=False,
    )
    suite_time = time.monotonic() - t0
    out_lines = proc.stdout.strip().splitlines()
    err_lines = proc.stderr.strip().splitlines()
    last_line = out_lines[-1] if out_lines else ""
    print(f"test_check_axioms.py subprocess: rc={proc.returncode}, time={suite_time:.3f}s")
    print(f"stderr tail: {err_lines[-3:]}")
    print(f"stdout last 5 lines:\n  " + "\n  ".join(out_lines[-5:]))
    print("=" * 110)

    tca = load_test_module()
    source = SCRIPT.read_text(encoding="utf-8")
    clean = tca.entries_only()
    ledger_raw = LEDGER.read_text(encoding="utf-8")
    table = tca.cases(clean)
    orig_main = tca.load(source)

    existing_pairs = {(m.old, m.new) for m in tca.MUTANTS}
    STD = "[propext, Classical.choice, Quot.sound]"
    FIRST = "'DualScale.Niemeier.representationNumber_two_mul' depends on axioms: [propext, Classical.choice, Quot.sound]"

    custom_mutants: list[CustomMutant] = [
        CustomMutant(
            "WM01",
            "Only the first four axioms of an entry checked (`entry.axioms[:4]`)",
            "for a in entry.axioms if",
            "for a in entry.axioms[:4] if",
            "5-axiom entry `[propext, Classical.choice, Quot.sound, propext, sorryAx]` in both files",
            lambda c, l: (
                c.replace(STD, "[propext, Classical.choice, Quot.sound, propext, sorryAx]", 1),
                l.replace(STD, "[propext, Classical.choice, Quot.sound, propext, sorryAx]", 1),
            ),
        ),
        CustomMutant(
            "WM02",
            "An axiom accepted when its name ends with a standard axiom name (`endswith`)",
            "if a not in STANDARD]",
            "if not a.endswith(tuple(STANDARD))]",
            "Non-standard suffix-matching axioms `[Evil.propext, Fake.Classical.choice, Bad_Quot.sound]` in both files",
            lambda c, l: (
                c.replace(STD, "[Evil.propext, Fake.Classical.choice, Bad_Quot.sound]", 1),
                l.replace(STD, "[Evil.propext, Fake.Classical.choice, Bad_Quot.sound]", 1),
            ),
        ),
        CustomMutant(
            "WM03",
            "Leading spaces or tabs accepted before an entry (`^[ \\t]*'`)",
            '    r"^\'(?P<name>" + NAME + r")\' "',
            '    r"^[ \\t]*\'(?P<name>" + NAME + r")\' "',
            "Kind (a) output-only: 4 leading spaces before first entry against unaltered `AXIOMS.txt`",
            lambda c, l: (c.replace(FIRST, "    " + FIRST, 1), l),
        ),
        CustomMutant(
            "WM04",
            "Line breaks (`\\r`, `\\n`) accepted inside guillemet names (`«[^»]*»`)",
            r'NAME = r"(?:«[^»\r\n]*»|[^«»\s\[\],])+"',
            r'NAME = r"(?:«[^»]*»|[^«»\s\[\],])+"',
            "Multi-line guillemet swallowing a `[sorryAx]` line across `\\n`, in both files",
            lambda c, l: (
                c + "'DualScale.«cut'\ndepends on axioms: [sorryAx]\n'DualScale.ok»' depends on axioms: [propext]\n",
                l + "\n'DualScale.«cut'\ndepends on axioms: [sorryAx]\n'DualScale.ok»' depends on axioms: [propext]\n",
            ),
        ),
        CustomMutant(
            "WM05",
            "Any non-entry line ending in `\\r\\n` (CRLF) treated as empty and ignored (`line.endswith('\\r')`)",
            'if start in inside or line in ("", "\\r"):',
            'if start in inside or line == "" or line.endswith("\\r"):',
            "Kind (a) output-only: `warning: ... declaration uses 'sorry'\\r\\n` + `'Evil.thm' depends on axioms: [sorryAx] \\r\\n` prepended to clean output",
            lambda c, l: (
                "warning: ././Niemeier/RealZeros.lean:12:8: declaration uses 'sorry'\r\n"
                "'Evil.thm' depends on axioms: [sorryAx] \r\n" + c,
                l,
            ),
        ),
        CustomMutant(
            "WM06",
            "Multiple spaces accepted after a comma on the same line (`SEPARATOR = r\",(?: +|\\r?\\n +)\"`)",
            'SEPARATOR = r",(?: |\\r?\\n +)"',
            'SEPARATOR = r",(?: +|\\r?\\n +)"',
            "Kind (a) output-only: `[propext,    Classical.choice,   Quot.sound]` against unaltered `AXIOMS.txt`",
            lambda c, l: (c.replace(STD, "[propext,    Classical.choice,   Quot.sound]", 1), l),
        ),
        CustomMutant(
            "WM07",
            "Multiple spaces accepted after `depends on axioms:` (`depends on axioms: +\\[`)",
            r'r"(?:depends on axioms: \[(?P<axioms>"',
            r'r"(?:depends on axioms: +\[(?P<axioms>"',
            "Kind (a) output-only: `depends on axioms:    [propext, Classical.choice, Quot.sound]` against unaltered `AXIOMS.txt`",
            lambda c, l: (c.replace("depends on axioms: [", "depends on axioms:    [", 1), l),
        ),
        CustomMutant(
            "WM08",
            "Order of entries checked only on the first 2 and last 2 entries (`(got[:2], got[-2:])`)",
            "[n for n, _ in got] != [n for n, _ in want]:",
            "([n for n, _ in got[:2]], [n for n, _ in got[-2:]]) != ([n for n, _ in want[:2]], [n for n, _ in want[-2:]]):",
            "Kind (a) output-only: middle entries 10 and 11 swapped in `audit.out` against unaltered `AXIOMS.txt`",
            lambda c, l: (tca.swapped(c, 10, 11), l),
        ),
        CustomMutant(
            "WM09",
            "`STATUS` `===` rule accepts spaces and arbitrary text (`=== .+ \\[.+\\]: rc=0 \\d+s`)",
            r'r"=== \S+ \[\S+\]: rc=0 \d+s"',
            r'r"=== .+ \[.+\]: rc=0 \d+s"',
            "Kind (a) output-only: `=== warning: declaration uses 'sorry' [RealZeros.lean]: rc=0 0s` in `audit.out`",
            lambda c, l: ("=== warning: declaration uses 'sorry' [RealZeros.lean]: rc=0 0s\n" + c, l),
        ),
        CustomMutant(
            "WM10",
            "Indented `#` comments accepted in the ledger (`line.lstrip().startswith('#')`)",
            'if line.startswith("#")',
            'if line.lstrip().startswith("#")',
            "Indented comment `   # 'Evil.thm' depends on axioms: [sorryAx]` in `AXIOMS.txt`",
            lambda c, l: (c, "   # 'Evil.thm' depends on axioms: [sorryAx]\n" + l),
        ),
        CustomMutant(
            "WM11",
            "Trailing spaces/tabs accepted at the end of an entry (`[ \\t]*\\r?$`)",
            'r"|(?P<none>does not depend on any axioms))\\r?$",',
            'r"|(?P<none>does not depend on any axioms))[ \\t]*\\r?$",',
            "Kind (a) output-only: trailing space at end of first entry",
            lambda c, l: (c.replace(FIRST, FIRST + "  ", 1), l),
        ),
    ]

    mutant_records: list[dict[str, object]] = []
    survivors = 0

    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        for m in custom_mutants:
            assert (m.old, m.new) not in existing_pairs, f"{m.mid} duplicates an existing mutant!"
            assert source.count(m.old) == 1, f"{m.mid}: old count = {source.count(m.old)}"
            mut_source = source.replace(m.old, m.new)
            mut_main = tca.load(mut_source)

            t_m = time.monotonic()
            caught_by = [case.name for case in table if not tca.holds(case, mut_main, clean, folder)[0]]
            dt_m = time.monotonic() - t_m

            # Verify it is a genuine weakening on its bad input pair
            bad_out, bad_led = m.build_bad_pair(clean, ledger_raw)  # type: ignore[misc]
            orig_rc, orig_msg = run_main_direct(orig_main, bad_out, bad_led, folder)
            mut_rc, mut_msg = run_main_direct(mut_main, bad_out, bad_led, folder)
            assert orig_rc == 1 and mut_rc == 0, (
                f"{m.mid} is not a real weakening! orig_rc={orig_rc}, mut_rc={mut_rc}"
            )

            if not caught_by:
                survivors += 1

            rec = {
                "id": m.mid,
                "description": m.description,
                "old": m.old,
                "new": m.new,
                "caught": bool(caught_by),
                "caught_count": len(caught_by),
                "caught_by": caught_by,
                "time_s": round(dt_m, 4),
                "weakening_proof_desc": m.bad_input_desc,
                "orig_rc_on_proof": orig_rc,
                "mut_rc_on_proof": mut_rc,
                "orig_msg_line1": orig_msg.splitlines()[0] if orig_msg else "",
                "mut_msg_line1": mut_msg.splitlines()[0] if mut_msg else "",
            }
            mutant_records.append(rec)
            status = f"CAUGHT by {len(caught_by)} ({caught_by[0]})" if caught_by else f"SURVIVED (0/{len(table)})"
            print(f"[{m.mid}] [{status}] ({dt_m:.3f}s) -- {m.description}")
            print(f"  Real-weakening proof ({m.bad_input_desc}): orig rc={orig_rc} vs mutant rc={mut_rc}")

        # 3. Probes for "Is there a case whose expected words can be produced for another reason than the one in its name?"
        case_map = {c.name: c for c in table}

        # Probe A: Case "space before an entry, and a zero-width space in the words"
        c_space_zwsp = case_map["space before an entry, and a zero-width space in the words"]
        wm03_main = tca.load(source.replace('    r"^\'(?P<name>" + NAME + r")\' "', '    r"^[ \\t]*\'(?P<name>" + NAME + r")\' "'))
        strip_zwsp_main = tca.load(source.replace("output = handle.read()", 'output = handle.read().replace("\\u200b", "")'))
        probe_a_allows_leading_space = tca.holds(c_space_zwsp, wm03_main, clean, folder)
        probe_a_allows_zwsp = tca.holds(c_space_zwsp, strip_zwsp_main, clean, folder)

        # Probe B: Case "cut entry, custom axiom and another entry on one line, in both files"
        c_cut_same_line = case_map["cut entry, custom axiom and another entry on one line, in both files"]
        allow_space_in_name_main = tca.load(source.replace(r"[^«»\s\[\],])+", r"[^«»\r\n\[\],])+"))
        allow_brackets_in_name_main = tca.load(source.replace(r"[^«»\s\[\],])+", r"[^«»\s,])+"))
        probe_b_allows_spaces = tca.holds(c_cut_same_line, allow_space_in_name_main, clean, folder)
        probe_b_allows_brackets = tca.holds(c_cut_same_line, allow_brackets_in_name_main, clean, folder)

        # Probe C: `passing()` needle ignores wrong axiom-free / standard-axiom breakdown in `PASS:` line
        wrong_no_axiom_count_main = tca.load(source.replace("no_axiom = sum(1 for _, axioms in got if not axioms)", "no_axiom = 0"))
        probe_c_all_59_pass = all(tca.holds(c, wrong_no_axiom_count_main, clean, folder)[0] for c in table)

        # Probe D: Case "custom axiom in an entry printed on several lines" omits checking the 2nd problem needle
        c_multi_custom = case_map["custom axiom in an entry printed on several lines"]
        probe_d_needles = c_multi_custom.build(clean).needles

    needle_probes = {
        "probe_A_space_and_zwsp_compound_case": {
            "case_name": c_space_zwsp.name,
            "holds_when_leading_space_IS_allowed_WM03": probe_a_allows_leading_space,
            "holds_when_zwsp_IS_stripped": probe_a_allows_zwsp,
        },
        "probe_B_cut_entry_same_line_compound_case": {
            "case_name": c_cut_same_line.name,
            "holds_when_spaces_allowed_in_NAME": probe_b_allows_spaces,
            "holds_when_brackets_allowed_in_NAME": probe_b_allows_brackets,
        },
        "probe_C_passing_needle_ignores_no_axiom_counts": {
            "all_59_controls_hold_when_no_axiom_hardcoded_to_0": probe_c_all_59_pass,
        },
        "probe_D_multiline_custom_axiom_second_problem_unchecked": {
            "case_name": c_multi_custom.name,
            "needles": probe_d_needles,
        },
    }
    print("=" * 110)
    print("NEEDLE / WRONG-REASON PROBES:")
    print(json.dumps(needle_probes, indent=2))
    print("=" * 110)
    print(f"Summary: {survivors}/{len(custom_mutants)} new real-weakening copies SURVIVED all {len(table)} controls.")

    (DELTA4 / "out/raw/step3_results.json").write_text(
        json.dumps({
            "suite_rc": proc.returncode,
            "suite_time_s": round(suite_time, 4),
            "suite_last_line": last_line,
            "suite_last_5_lines": out_lines[-5:],
            "mutants": mutant_records,
            "needle_probes": needle_probes,
        }, indent=2),
        encoding="utf-8",
    )
    return 1 if survivors > 0 or proc.returncode != 0 else 0


if __name__ == "__main__":
    sys.exit(main())
