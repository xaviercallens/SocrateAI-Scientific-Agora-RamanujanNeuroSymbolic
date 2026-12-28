#!/usr/bin/env python3
"""The second route of the package `dualscale/lean-niemeier` for the thread: `lake build` with `lakefile.toml`,
as the workflow `lean-niemeier` does, but offline (`lake_local.py` of the package: a sandbox with no network, on
checkouts that already exist). One line per step in `<out>/lake_route.jsonl`.

    NIEMEIER_LAKE=<private work directory> python3 lake_route.py --root <repository root> --out <folder>

`NIEMEIER_LAKE` must be set: without it `lake_local.py` would write in its default work directory, which other
jobs of the machine use. The steps are those of the workflow, in its order, without the steps that need the
network (installing elan, fetching the dependencies and Mathlib's cache, the caches of the runner):

  controls_of_the_checker  `python3 test_check_axioms.py`
  lake_build               `lake build`; the log goes to lake_build_output.txt. As expected: exit code 0, the
                           last line says that the build completed, no line of the log mentions "sorry" (the
                           workflow's grep), and no line holds "error".
  audit_main, ledger_main  `lake lean Niemeier/Audit.lean`, compared with AXIOMS.txt by check_axioms.py: the
                           ledger that was in the repository before the thread must still match.
  audit_check              `python3 dualscale/ci/root_design_audit.py --check`
  audit_thread, ledger_thread
                           `lake lean Niemeier/RootDesignAudit.lean`, compared with ROOT_DESIGN_AXIOMS.txt.
  static_audit             `python3 dualscale/ci/audit_lean.py --root dualscale/lean-niemeier/Niemeier`

Not covered: the route that fetches everything from GitHub, and the workflow itself on a hosted runner.
The variable LEAN_WRAP (a command prefix, for instance a lock) is put in front of each call of `lake_local.py`.
Exit code 0 only if every step is as expected.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
import pathlib
import re
import shlex
import subprocess
import sys
import time
import tomllib

PACKAGE = "dualscale/lean-niemeier"
BUILT = re.compile(r"^\s*(✔|⚠|✖|ℹ)\s*\[(\d+)/(\d+)\]\s+(\S+)\s+(\S+)")


# Files of the thread whose content the build, the audit and the ledger of this route depend on; their sha256 at
# the start of the route is recorded, and make_report.py compares it with the files it reads.
THREAD_FILES = [
    "dualscale/lean/DualScale/Elenchus/Autoresearch/SphericalDesign.lean",
    "dualscale/lean-niemeier/Niemeier/RootDesign.lean",
    "dualscale/lean-niemeier/Niemeier/RootDesignSpherical.lean",
    "dualscale/lean-niemeier/Niemeier/RootDesignAudit.lean",
    "dualscale/lean-niemeier/ROOT_DESIGN_AXIOMS.txt",
    "dualscale/lean-niemeier/lake-manifest.json",
]

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    if not os.environ.get("NIEMEIER_LAKE"):
        print("NIEMEIER_LAKE is not set: refusing to use the default work directory", file=sys.stderr)
        return 2
    root = pathlib.Path(a.root).resolve()
    package = root / PACKAGE
    out = pathlib.Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    wrap = shlex.split(os.environ.get("LEAN_WRAP", ""))
    rows: list[dict] = []
    bad = 0

    def run(step: str, cmd: list[str], cwd: pathlib.Path, shown: str, stdout_to: str | None = None) -> dict:
        t0 = time.time()
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
        row = {"step": step, "command": shown, "rc": r.returncode, "seconds": round(time.time() - t0, 1),
               "when": datetime.datetime.now().isoformat(timespec="seconds")}
        if stdout_to:
            (out / stdout_to).write_text(r.stdout, encoding="utf-8")
            (out / stdout_to.replace("_output.txt", "_stderr_output.txt")).write_text(r.stderr, encoding="utf-8")
            row["output_file"] = stdout_to
        row["_stdout"], row["_stderr"] = r.stdout, r.stderr
        return row

    def keep(row: dict, ok: bool) -> None:
        nonlocal bad
        row["as_expected"] = bool(ok)
        bad += 0 if ok else 1
        row.pop("_stdout", None)
        row.pop("_stderr", None)
        rows.append(row)
        print(json.dumps(row, ensure_ascii=False), flush=True)

    lakefile = (package / "lakefile.toml").read_bytes()
    keep({"step": "inputs", "command": "-", "rc": 0, "seconds": 0,
          "lakefile_sha256": hashlib.sha256(lakefile).hexdigest(),
          "manifest_sha256": hashlib.sha256((package / "lake-manifest.json").read_bytes()).hexdigest(),
          "toolchain": (package / "lean-toolchain").read_text(encoding="utf-8").strip(),
          "sources_sha256": {rel: hashlib.sha256((root / rel).read_bytes()).hexdigest() for rel in THREAD_FILES},
          "roots_of_each_library": {lib["name"]: len(lib.get("roots", []))
                                    for lib in tomllib.loads(lakefile.decode("utf-8")).get("lean_lib", [])}},
         True)

    r = run("controls_of_the_checker", [sys.executable, "test_check_axioms.py"], package,
            "python3 test_check_axioms.py")
    r["last_line"] = (r["_stdout"] + r["_stderr"]).strip().splitlines()[-1][:200] if (r["_stdout"] + r["_stderr"]).strip() else ""
    keep(r, r["rc"] == 0)

    r = run("lake_build", wrap + [sys.executable, "lake_local.py", "build"], package, "python3 lake_local.py build")
    log = r["_stdout"] + r["_stderr"]
    (out / "lake_build_output.txt").write_text(log, encoding="utf-8")
    lines = log.splitlines()
    jobs = [BUILT.match(l) for l in lines]
    built = [m.group(5) for m in jobs if m and m.group(4) == "Built"]
    r.update(output_file="lake_build_output.txt", log_lines=len(lines),
             lines_with_sorry=sum(1 for l in lines if "sorry" in l.lower()),
             lines_with_error=sum(1 for l in lines if "error" in l.lower()),
             lines_with_warning=sum(1 for l in lines if "warning" in l.lower()),
             last_line=lines[-1][:200] if lines else "", modules_built=built,
             thread_modules_built=[m for m in built if "RootDesign" in m or m.endswith(".SphericalDesign")])
    keep(r, r["rc"] == 0 and r["lines_with_sorry"] == 0 and r["lines_with_error"] == 0
         and "Build completed successfully" in r["last_line"])

    for name, source, ledger in (("main", "Niemeier/Audit.lean", "AXIOMS.txt"),
                                 ("thread", "Niemeier/RootDesignAudit.lean", "ROOT_DESIGN_AXIOMS.txt")):
        if name == "thread":
            c = run("audit_check", [sys.executable, "dualscale/ci/root_design_audit.py", "--check"], root,
                    "python3 dualscale/ci/root_design_audit.py --check")
            c["last_line"] = (c["_stdout"] + c["_stderr"]).strip().splitlines()[-1][:200] if (c["_stdout"] + c["_stderr"]).strip() else ""
            keep(c, c["rc"] == 0)
        r = run(f"audit_{name}", wrap + [sys.executable, "lake_local.py", "lean", source], package,
                f"python3 lake_local.py lean {source}", stdout_to=f"lake_audit_{name}_output.txt")
        r["entries"] = len(re.findall(r"(?m)^'[^']+' (?:depends on axioms|does not depend on any axioms)", r["_stdout"]))
        r["print_axioms_lines_in_the_source"] = len(re.findall(r"(?m)^#print axioms ", (package / source).read_text(encoding="utf-8")))
        keep(r, r["rc"] == 0 and r["entries"] == r["print_axioms_lines_in_the_source"] and r["entries"] > 0)
        r = run(f"ledger_{name}", [sys.executable, "check_axioms.py", str(out / f"lake_audit_{name}_output.txt"), ledger],
                package, f"python3 check_axioms.py lake_audit_{name}_output.txt {ledger}")
        text = (r["_stdout"] + r["_stderr"]).strip()
        r["last_line"] = text.splitlines()[-1][:200] if text else ""
        keep(r, r["rc"] == 0)

    r = run("static_audit", [sys.executable, "dualscale/ci/audit_lean.py", "--root", f"{PACKAGE}/Niemeier"], root,
            f"python3 dualscale/ci/audit_lean.py --root {PACKAGE}/Niemeier")
    text = (r["_stdout"] + r["_stderr"]).strip()
    r["last_line"] = text.splitlines()[-1][:200] if text else ""
    keep(r, r["rc"] == 0)

    with open(out / "lake_route.jsonl", "w", encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"lake route: {len(rows)} steps, {bad} not as expected", file=sys.stderr)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
