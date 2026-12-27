#!/usr/bin/env python3
"""Step 2: Clean inputs, deliberate refusals check, and verification of the `evidence/` claim
on `lake lean Niemeier/Audit.lean` stdout vs stderr.

Exits non-zero (1) if any clean input is refused (or if any deliberate build-log/C02 refusal passes).
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
import time
from pathlib import Path
from typing import NamedTuple

DELTA4 = Path("/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4")
DELTA3_RAW = Path("/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/out/raw")
CHECKER = DELTA4 / "after/dualscale/lean-niemeier/check_axioms.py"
REAL_LEDGER = DELTA4 / "after/dualscale/lean-niemeier/AXIOMS.txt"
REAL_DIRECT = DELTA4 / "real_outputs/audit_direct_compile.out"
REAL_LAKE = DELTA4 / "real_outputs/audit_lake.out"
EV_STDOUT = DELTA4 / "evidence/lake_lean_audit_stdout.txt"
EV_STDERR = DELTA4 / "evidence/lake_lean_audit_stderr.txt"
EV_SCRIPT = DELTA4 / "evidence/lake_streams.py"
EV_TXT = DELTA4 / "evidence/lake_streams.txt"
OUT_DIR = DELTA4 / "out/raw/step2_clean_inputs"

STD = "[propext, Classical.choice, Quot.sound]"


class CleanProbe(NamedTuple):
    probe_id: str
    group: str      # "REQUIRED_CLEAN" or "DELIBERATE_REFUSAL"
    description: str
    out_path: Path
    ledger_path: Path
    expect_pass: bool


def wbytes(name: str, data: bytes) -> Path:
    p = OUT_DIR / name
    p.write_bytes(data)
    return p


def build_probes() -> list[CleanProbe]:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    clean = REAL_LAKE.read_text(encoding="utf-8")
    ledger = REAL_LEDGER.read_text(encoding="utf-8")

    probes: list[CleanProbe] = [
        CleanProbe("R01", "REQUIRED_CLEAN", "Real output `real_outputs/audit_direct_compile.out` vs `AXIOMS.txt`", REAL_DIRECT, REAL_LEDGER, True),
        CleanProbe("R02", "REQUIRED_CLEAN", "Real output `real_outputs/audit_lake.out` vs `AXIOMS.txt`", REAL_LAKE, REAL_LEDGER, True),
        CleanProbe("R03", "REQUIRED_CLEAN", "Evidence stdout `evidence/lake_lean_audit_stdout.txt` vs `AXIOMS.txt`", EV_STDOUT, REAL_LEDGER, True),
        CleanProbe("CL01", "REQUIRED_CLEAN", "The real ledger `AXIOMS.txt` given directly as the output (`check_axioms.py AXIOMS.txt AXIOMS.txt`)", REAL_LEDGER, REAL_LEDGER, True),
        CleanProbe(
            "CL01b", "REQUIRED_CLEAN",
            "`AXIOMS.txt` without its 7 `#` comment lines (retaining `=== Niemeier.Audit...` and `built 2/2`) given as the output",
            wbytes("cl01b_ledger_without_hash_comments.out", ("\n".join(l for l in ledger.splitlines() if not l.startswith("#")) + "\n").encode("utf-8")),
            REAL_LEDGER, True,
        ),
        CleanProbe(
            "CL02", "REQUIRED_CLEAN",
            "CRLF (`\\r\\n`) in output only against LF `AXIOMS.txt`",
            wbytes("cl02_crlf_output_only.out", clean.replace("\n", "\r\n").encode("utf-8")),
            REAL_LEDGER, True,
        ),
        CleanProbe(
            "CL03", "REQUIRED_CLEAN",
            "LF output against CRLF (`\\r\\n`) `AXIOMS.txt`",
            REAL_LAKE,
            wbytes("cl03_crlf_ledger_only.ledger", ledger.replace("\n", "\r\n").encode("utf-8")),
            True,
        ),
        CleanProbe(
            "CL04", "REQUIRED_CLEAN",
            "CRLF (`\\r\\n`) in both output and ledger (`C01`)",
            DELTA3_RAW / "step1_inputs/clean01_crlf.out",
            DELTA3_RAW / "step1_inputs/clean01_crlf.ledger",
            True,
        ),
        CleanProbe(
            "CL05", "REQUIRED_CLEAN",
            "Names with primes, double primes + Greek `τ_φ`, guillemets with quote/space and trailing dot (`C03`)",
            DELTA3_RAW / "step1_inputs/clean03_special_names.out",
            DELTA3_RAW / "step1_inputs/clean03_special_names.ledger",
            True,
        ),
        CleanProbe(
            "CL06", "REQUIRED_CLEAN",
            "Names with mid-identifier primes, triple trailing primes, and guillemets holding quotes/brackets/colons (`NC03`)",
            DELTA3_RAW / "step2_inputs/nc03_primes_and_guillemet_quotes.out",
            DELTA3_RAW / "step2_inputs/nc03_primes_and_guillemet_quotes.ledger",
            True,
        ),
        CleanProbe(
            "CL07", "REQUIRED_CLEAN",
            "Valid Lean guillemet theorem `'DualScale.Niemeier.«value does not depend on basis»'` (`NC05`, previously refused by v2)",
            DELTA3_RAW / "step2_inputs/nc05_guillemet_name_mentions_does_not_depend.out",
            DELTA3_RAW / "step2_inputs/nc05_guillemet_name_mentions_does_not_depend.ledger",
            True,
        ),
        CleanProbe(
            "CL08", "REQUIRED_CLEAN",
            "Primes immediately before/after guillemets (`'DualScale.'«odd, [name] 'with' quotes»'''`) + deeper-indented multi-line list",
            wbytes(
                "cl08_prime_adjacent_guillemets.out",
                (clean + "'DualScale.'«odd, [name] 'with' quotes»''' depends on axioms: [propext,\n   Classical.choice,\n   Quot.sound]\n").encode("utf-8"),
            ),
            wbytes(
                "cl08_prime_adjacent_guillemets.ledger",
                (ledger + "\n'DualScale.'«odd, [name] 'with' quotes»''' depends on axioms: [propext, Classical.choice, Quot.sound]\n").encode("utf-8"),
            ),
            True,
        ),
        CleanProbe(
            "CL09", "REQUIRED_CLEAN",
            "Output as `build_local.py Niemeier.Audit` prints it when all 14 imports are already up to date (`overlay`, `plan: 1`, `=== Niemeier.Audit`, entries, `built 1/1`)",
            wbytes(
                "cl09_build_local_single_module.out",
                (
                    "overlay: 0 new link(s) to TauCeti's build\n"
                    "plan: 1 module(s), 1 job(s)\n"
                    "=== Niemeier.Audit [Niemeier/Audit.lean]: rc=0 14s\n"
                    + clean
                    + "built 1/1\n"
                ).encode("utf-8"),
            ),
            REAL_LEDGER, True,
        ),
        CleanProbe(
            "CL10", "REQUIRED_CLEAN",
            "Output as `build_local.py Niemeier.Audit` prints it when 1 imported module (`Niemeier.Bridge`) is stale (`plan: 2`, `=== Niemeier.Bridge` + its 10 `#print axioms` lines, `=== Niemeier.Audit` + 169 entries, `built 2/2`)",
            wbytes(
                "cl10_build_local_two_modules_stale_dep.out",
                (
                    "overlay: 0 new link(s) to TauCeti's build\n"
                    "plan: 2 module(s), 1 job(s)\n"
                    "=== Niemeier.Bridge [Niemeier/Bridge.lean]: rc=0 5s\n"
                    + "\n".join(clean.splitlines()[:10]) + "\n"
                    + "=== Niemeier.Audit [Niemeier/Audit.lean]: rc=0 14s\n"
                    + clean
                    + "built 2/2\n"
                ).encode("utf-8"),
            ),
            REAL_LEDGER, True,
        ),
        # Deliberate refusals stated by producer
        CleanProbe("DR_C02", "DELIBERATE_REFUSAL", "Prior C02 (line breaks after `:` and `[`)", DELTA3_RAW / "step1_inputs/clean02_wrapped_multiline.out", REAL_LEDGER, False),
        CleanProbe("DR_C04", "DELIBERATE_REFUSAL", "Prior C04 (build log with mixed Lake `info:` prefixes)", DELTA3_RAW / "step1_inputs/clean04_buildlog_mixed_prefixes.log", REAL_LEDGER, False),
        CleanProbe("DR_NC01", "DELIBERATE_REFUSAL", "Prior NC01 (clean build log with warnings & other files)", DELTA3_RAW / "step2_inputs/nc01_clean_buildlog_with_warnings_and_other_files.log", REAL_LEDGER, False),
        CleanProbe("DR_NC02", "DELIBERATE_REFUSAL", "Prior NC02 (build log with space in path)", DELTA3_RAW / "step2_inputs/nc02_clean_filepath_with_space.log", REAL_LEDGER, False),
        CleanProbe("DR_NC04", "DELIBERATE_REFUSAL", "Prior NC04 (direct `lean` `file:line:col: info:` prefix)", DELTA3_RAW / "step2_inputs/nc04_direct_lean_info_prefix.log", REAL_LEDGER, False),
        CleanProbe("DR_NC06", "DELIBERATE_REFUSAL", "Prior NC06 (build log with warning saying `does not depend`)", DELTA3_RAW / "step2_inputs/nc06_clean_warning_prose_does_not_depend.log", REAL_LEDGER, False),
        CleanProbe("DR_W09", "DELIBERATE_REFUSAL", "Prior W09 (stdout with compiler `warning:` lines)", DELTA3_RAW / "step4_inputs/w09_lake_lean_with_normal_warnings.out", REAL_LEDGER, False),
        CleanProbe("DR_W10", "DELIBERATE_REFUSAL", "Prior W10 (stdout with wrapped `warning:` starting with `'`)", DELTA3_RAW / "step4_inputs/w10_lake_lean_wrapped_warning_leading_quote.out", REAL_LEDGER, False),
    ]
    return probes


def audit_evidence() -> dict[str, object]:
    b_direct = REAL_DIRECT.read_bytes()
    b_lake = REAL_LAKE.read_bytes()
    b_ev_out = EV_STDOUT.read_bytes()
    b_ev_err = EV_STDERR.read_bytes()

    sha_out = hashlib.sha256(b_ev_out).hexdigest()[:16]
    sha_err = hashlib.sha256(b_ev_err).hexdigest()[:16]

    err_lines = b_ev_err.decode("utf-8").splitlines()
    out_lines = b_ev_out.decode("utf-8").splitlines()

    jobs = sum(1 for l in err_lines if re.match(r"\S \[\d+/\d+\] ", l))
    replayed_jobs = sum(1 for l in err_lines if re.match(r"\S \[\d+/\d+\] Replayed ", l))
    ran_ir_jobs = sum(1 for l in err_lines if re.match(r"\S \[\d+/\d+\] Ran .*:irArts$", l))
    building_jobs = sum(1 for l in err_lines if "Building " in l)
    warnings = sum(1 for l in err_lines if l.startswith("warning: "))
    other_infos = sum(1 for l in err_lines if l.startswith("info: ") and ("depends on axioms" in l or "does not depend on any axioms" in l))
    tactic_infos = sum(1 for l in err_lines if l.startswith("info: ") and "depends on axioms" not in l and "does not depend on any axioms" not in l)
    audit_mentions_in_err = [l for l in err_lines if "Audit" in l]
    foreign_in_out = sum(1 for l in out_lines if l.startswith(("warning: ", "info: ", "error: ")) or re.match(r"\S \[\d+/\d+\] ", l))

    # Also test running producer's `evidence/lake_streams.py` directly where it sits in `evidence/`
    proc_ev = subprocess.run(
        [sys.executable, str(EV_SCRIPT), str(CHECKER), str(REAL_LEDGER)],
        capture_output=True, text=True, check=False,
    )

    info = {
        "direct_eq_lake": b_direct == b_lake,
        "lake_eq_evidence_stdout": b_lake == b_ev_out,
        "stdout_bytes": len(b_ev_out),
        "stdout_lines": b_ev_out.count(b"\n"),
        "stdout_sha256_16": sha_out,
        "stderr_bytes": len(b_ev_err),
        "stderr_lines": b_ev_err.count(b"\n"),
        "stderr_sha256_16": sha_err,
        "stderr_jobs_total": jobs,
        "stderr_replayed_jobs": replayed_jobs,
        "stderr_ran_irarts_jobs": ran_ir_jobs,
        "stderr_building_jobs": building_jobs,
        "stderr_warning_lines": warnings,
        "stderr_other_file_axiom_infos": other_infos,
        "stderr_other_tactic_infos": tactic_infos,
        "stderr_mentions_of_Audit": audit_mentions_in_err,
        "stdout_foreign_lines": foreign_in_out,
        "recorded_lake_streams_txt": EV_TXT.read_text(encoding="utf-8").strip(),
        "lake_streams_py_in_place_rc": proc_ev.returncode,
        "lake_streams_py_in_place_stderr_head": "\n".join(proc_ev.stderr.strip().splitlines()[-3:]),
    }
    return info


def main() -> int:
    probes = build_probes()
    results: list[dict[str, object]] = []
    failures: list[str] = []

    for p in probes:
        t0 = time.monotonic()
        proc = subprocess.run(
            [sys.executable, str(CHECKER), str(p.out_path), str(p.ledger_path)],
            capture_output=True, text=True, check=False,
        )
        dt = time.monotonic() - t0
        lines = proc.stdout.strip().splitlines()
        msg = " | ".join(l.strip() for l in lines[:3])
        ok = (proc.returncode == 0) == p.expect_pass
        if not ok:
            failures.append(f"{p.probe_id} ({p.group}): expected rc={'0' if p.expect_pass else '1'}, got rc={proc.returncode} -- {p.description}")
        results.append({
            "id": p.probe_id,
            "group": p.group,
            "description": p.description,
            "expected": "PASS (rc=0)" if p.expect_pass else "REFUSE (rc=1)",
            "observed_rc": proc.returncode,
            "matched": ok,
            "time_s": round(dt, 4),
            "first_lines": msg,
        })
        print(f"[{p.probe_id}] [{p.group}] [{'OK' if ok else 'REFUSED/MISMATCH'}] rc={proc.returncode} ({dt:.3f}s)")
        print(f"  Desc: {p.description}")
        print(f"  Msg:  {msg}")

    ev = audit_evidence()
    print("=" * 110)
    print("EVIDENCE AUDIT:")
    print(json.dumps(ev, indent=2))
    print("=" * 110)
    print(f"Mismatches / Refusals on required clean probes: {len(failures)}")
    for f in failures:
        print(f"  REFUSAL/MISMATCH: {f}")

    (DELTA4 / "out/raw/step2_results.json").write_text(
        json.dumps({"probes": results, "evidence": ev, "failures": failures}, indent=2),
        encoding="utf-8",
    )
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
