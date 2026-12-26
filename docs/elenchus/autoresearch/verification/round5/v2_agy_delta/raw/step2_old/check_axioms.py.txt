#!/usr/bin/env python3
"""Compare the output of `Niemeier/Audit.lean` with the committed ledger `AXIOMS.txt`.

Usage:
  lake env lean Niemeier/Audit.lean > audit.out
  python3 check_axioms.py audit.out AXIOMS.txt

The check fails (exit code 1) if

* the output contains no `#print axioms` entry at all;
* an entry depends on an axiom other than `propext`, `Classical.choice`, `Quot.sound`
  (this covers `sorryAx`);
* the entries of the output and those of the ledger differ: a name that is missing, a name
  that is new, a different order, or a different list of axioms for the same name.

Lines of the ledger that start with `#` or `===` are comments. Lean prints a long entry on
several lines; both files are parsed as a whole, not line by line. Lake's prefix
`info: <file>:<line>:<col>: ` is accepted, so a build log can be read as well; then only the
entries printed by `Niemeier/Audit.lean` are kept.
"""
from __future__ import annotations

import re
import sys

STANDARD: frozenset[str] = frozenset({"propext", "Classical.choice", "Quot.sound"})

ENTRY = re.compile(
    r"(?:^|\n)(?P<prefix>(?:info: )?(?P<file>[^\s:']+\.lean):\d+:\d+: (?:info: )?)?"
    r"'(?P<name>[^'\n]+)' "
    r"(?:depends on axioms: \[(?P<axioms>[^\]]*)\]|(?P<none>does not depend on any axioms))"
)


def parse(text: str, only_file: str | None) -> list[tuple[str, tuple[str, ...]]]:
    """Return the `(name, axioms)` entries of `text`, in order."""
    entries: list[tuple[str, tuple[str, ...]]] = []
    for match in ENTRY.finditer(text):
        source = match.group("file")
        if only_file is not None and source is not None and not source.endswith(only_file):
            continue
        if match.group("none") is not None:
            axioms: tuple[str, ...] = ()
        else:
            axioms = tuple(a.strip() for a in match.group("axioms").split(",") if a.strip())
        entries.append((match.group("name"), axioms))
    return entries


def strip_comments(text: str) -> str:
    """Drop the comment lines of the ledger."""
    return "\n".join(
        line for line in text.splitlines() if not line.startswith("#") and not line.startswith("===")
    )


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    with open(argv[0], encoding="utf-8") as handle:
        got = parse(handle.read(), "Niemeier/Audit.lean")
    with open(argv[1], encoding="utf-8") as handle:
        want = parse(strip_comments(handle.read()), None)

    failures: list[str] = []
    if not got:
        failures.append(f"{argv[0]}: no `#print axioms` entry found")
    if not want:
        failures.append(f"{argv[1]}: no entry found in the ledger")
    for name, axioms in got:
        extra = [a for a in axioms if a not in STANDARD]
        if extra:
            failures.append(f"{name}: non-standard axiom(s) {', '.join(extra)}")
    got_map = dict(got)
    want_map = dict(want)
    if len(got_map) != len(got):
        failures.append(f"{argv[0]}: a name is printed twice")
    if len(want_map) != len(want):
        failures.append(f"{argv[1]}: a name is listed twice")
    for name in want_map:
        if name not in got_map:
            failures.append(f"{name}: in the ledger, not printed by the audit")
    for name, axioms in got_map.items():
        if name not in want_map:
            failures.append(f"{name}: printed by the audit, not in the ledger")
        elif want_map[name] != axioms:
            failures.append(
                f"{name}: ledger says [{', '.join(want_map[name])}], audit says [{', '.join(axioms)}]"
            )
    if not failures and [n for n, _ in got] != [n for n, _ in want]:
        failures.append("same entries, different order")

    if failures:
        print(f"FAIL: {len(failures)} problem(s)")
        for line in failures[:12]:
            print("  " + line)
        if len(failures) > 12:
            print(f"  ... and {len(failures) - 12} more")
        return 1
    no_axiom = sum(1 for _, axioms in got if not axioms)
    print(
        f"PASS: {len(got)} entries, identical to the ledger; "
        f"{len(got) - no_axiom} with no axiom other than propext, Classical.choice, Quot.sound; "
        f"{no_axiom} with no axiom"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
