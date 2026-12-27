#!/usr/bin/env python3
"""Compare what Lean prints for `Niemeier/Audit.lean` with the committed ledger `AXIOMS.txt`.

Usage:
  lake lean Niemeier/Audit.lean > audit.out          (standard output only)
  python3 check_axioms.py audit.out AXIOMS.txt

The first file is the standard output of Lean for `Niemeier/Audit.lean`, as `lake lean` or
`lake_local.py lean` give it, or as `build_local.py Niemeier.Audit` gives it when the modules that
`Audit.lean` imports are already built (otherwise that script prints their messages as well, and
the check fails). It is not a build log: a line with Lake's prefix
(`info: <file>:<line>:<col>: ...`), a warning, or any other text is refused. Both files must be
valid UTF-8.

Every line of the two files must be one of the following; a line that is none of them is a failure.

1. Part of an entry. An entry is what Lean prints for `#print axioms`, character for character:

       'Name' depends on axioms: [a, b, c]
       'Name' does not depend on any axioms

   It starts at the start of a line and ends its line (a carriage return right before the line
   feed is accepted). There is one space after the name and one after the colon. The list holds
   one axiom or more; an axiom is a run of characters other than white space, commas and square
   brackets; two axioms are separated by a comma followed either by one space, or by a line break
   and one space or more (Lean breaks a long list after each comma). A name is not empty and does
   not start with a prime; it may hold primes after that (Lean prints `'foo''` for `foo'`).
   Outside guillemets it holds no white space, control character, square bracket or comma. Between
   guillemets it holds one character or more, none of them a closing guillemet, a control
   character (line feed and carriage return included) or a Unicode line separator.
2. An empty line.
3. A status line of `build_local.py`: `=== <module> [<file>]: rc=0 <n>s`, `built <n>/<n>` (the same
   number twice, not zero), `plan: <n> module(s), <n> job(s)`,
   `overlay: <n> new link(s) to TauCeti's build`. Numbers are ASCII digits; the module is made of
   ASCII letters, digits, `_` and `.`, the file of the same and `/`.
4. In the ledger only: a comment, which is a line that starts with `#`.

A carriage return that is not right before a line feed is a failure wherever it is (in an entry, in
a comment of the ledger, at the very end of a file).

The check fails (exit code 1) if

* a line of the output or of the ledger is none of the above, or a file is not valid UTF-8;
* an entry of the output depends on an axiom other than `propext`, `Classical.choice`,
  `Quot.sound` (compared as whole words; this covers `sorryAx`);
* the output or the ledger holds no entry;
* the entries of the output and those of the ledger differ: a name that is missing, a name that is
  new, a name that occurs twice, a different order, or a different list of axioms for a name.

What this script does not do. It does not read a build log: in the workflow a separate step
searches the build log for "sorry". It does not know whether the first file really is the output
of `Niemeier/Audit.lean` at the current commit (the workflow produces it in the same step), nor
whether `Niemeier/Audit.lean` names every theorem of the package. A guillemet name may hold any
text but control characters, so a line that Lean could have printed for one oddly named theorem
is read as that one entry. Names are compared as strings of characters: two names that look alike
on a screen (a zero-width character, a letter of another alphabet) are two names.

History, 2026-12-26. A verifier of another model family read this script four times that day.
First: an entry whose name holds a prime was not read, and on a build log the entries of other
files were dropped before their axioms were looked at. Second (first correction): an empty list, an
empty place between commas, text after the closing bracket and cut entries passed. Third (second
correction, which searched for lines that "look like" an entry): a cut entry followed by another
entry on its line, a list with blank lines, and other inputs still passed, and clean build logs
were refused. Since then the rule is the other way round: every line must be accounted for, and
build logs are no longer read. Fourth (that third version): no bad output passed against the real
ledger except two that carry no entry (a status line with digits of another script, a carriage
return at the very end of the file); with an altered ledger, a carriage return inside a comment
and odd names between guillemets passed; ten altered copies of the script that the verifier wrote
were seen by no control. The rules about carriage returns, control characters, status lines, the
first character of a name and UTF-8 were tightened after that report, and controls were added;
no second family has read these last changes. The reports are in
docs/elenchus/autoresearch/verification/round5. The controls, and the altered copies of this
script that they must catch, are in `test_check_axioms.py`.
"""
from __future__ import annotations

import re
import sys
from typing import NamedTuple

STANDARD: frozenset[str] = frozenset({"propext", "Classical.choice", "Quot.sound"})

CONTROL = r"\x00-\x1f\x7f-\x9f\u2028\u2029"  # control characters (line ends included), two line separators
NAME = r"(?:«[^»" + CONTROL + r"]+»|[^«»\s\[\]," + CONTROL + r"])+"
AXIOM = r"[^\s,\[\]]+"
SEPARATOR = r",(?: |\r?\n +)"
ENTRY = re.compile(
    r"^'(?!')(?P<name>" + NAME + r")' "
    r"(?:depends on axioms: \[(?P<axioms>" + AXIOM + r"(?:" + SEPARATOR + AXIOM + r")*)\]"
    r"|(?P<none>does not depend on any axioms))\r?$",
    re.MULTILINE,
)
STATUS = re.compile(
    r"=== [A-Za-z0-9_.]+ \[[A-Za-z0-9_./]+\]: rc=0 [0-9]+s"
    r"|built (?P<n>[1-9][0-9]*)/(?P=n)"
    r"|plan: [0-9]+ module\(s\), [0-9]+ job\(s\)"
    r"|overlay: [0-9]+ new link\(s\) to TauCeti's build"
)
LONE_CR = re.compile(r"\r(?!\n)")  # a carriage return that is not right before a line feed


class Entry(NamedTuple):
    name: str
    axioms: tuple[str, ...]


def parse(text: str) -> tuple[list[Entry], list[int]]:
    """Return the entries of `text`, in order, and the numbers of the lines that are neither part of
    an entry, nor empty, nor a status line, or that hold a carriage return elsewhere than right
    before their line feed."""
    entries: list[Entry] = []
    inside: set[int] = set()  # offsets of the starts of the lines that an entry covers
    for match in ENTRY.finditer(text):
        if match.group("none") is not None:
            axioms: tuple[str, ...] = ()
        else:
            axioms = tuple(re.split(SEPARATOR, match.group("axioms")))
        entries.append(Entry(match.group("name"), axioms))
        offset = match.start()
        while offset != -1 and offset < match.end():
            inside.add(offset)
            offset = text.find("\n", offset) + 1 or -1
    lone = {text.count("\n", 0, match.start()) + 1 for match in LONE_CR.finditer(text)}
    stray: list[int] = []
    offset = 0
    for number, line in enumerate(text.split("\n"), 1):
        start, offset = offset, offset + len(line) + 1
        if number in lone:
            stray.append(number)
            continue
        if start in inside or line in ("", "\r"):
            continue
        if STATUS.fullmatch(line.removesuffix("\r")):
            continue
        stray.append(number)
    return entries, stray


def strip_comments(text: str) -> str:
    """Empty the comment lines of the ledger; the line numbers and the line ends stay those of the
    file. A comment that holds a carriage return before its last character is left as it is, and is
    then a line that is not an entry."""
    kept: list[str] = []
    for line in text.split("\n"):
        if line.startswith("#") and "\r" not in line[:-1]:
            kept.append("\r" if line.endswith("\r") else "")
        else:
            kept.append(line)
    return "\n".join(kept)


def read(path: str) -> str | None:
    """The text of the file, with its line ends as they are; None if it is not valid UTF-8."""
    try:
        with open(path, encoding="utf-8", newline="") as handle:
            return handle.read()
    except UnicodeDecodeError:
        return None


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    output, ledger = read(argv[0]), read(argv[1])
    unreadable = [path for path, text in ((argv[0], output), (argv[1], ledger)) if text is None]
    if output is None or ledger is None:
        print(f"FAIL: {len(unreadable)} problem(s)")
        for path in unreadable:
            print(f"  {path}: not valid UTF-8")
        return 1
    printed, stray_output = parse(output)
    listed, stray_ledger = parse(strip_comments(ledger))
    got = [(e.name, e.axioms) for e in printed]
    want = [(e.name, e.axioms) for e in listed]

    failures: list[str] = []
    for label, stray in ((argv[0], stray_output), (argv[1], stray_ledger)):
        if stray:
            shown = ", ".join(str(n) for n in stray[:8]) + (" ..." if len(stray) > 8 else "")
            failures.append(f"{label}: {len(stray)} line(s) that are neither an entry, nor empty, "
                            f"nor a status line (line {shown})")
    if not got:
        failures.append(f"{argv[0]}: no `#print axioms` entry found")
    if not want:
        failures.append(f"{argv[1]}: no entry found in the ledger")
    for entry in printed:
        extra = [a for a in entry.axioms if a not in STANDARD]
        if extra:
            failures.append(f"{entry.name}: non-standard axiom(s) {', '.join(extra)}")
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
        if stray_output or stray_ledger:
            print("  (this script reads the standard output of Lean for Niemeier/Audit.lean, not a build log)")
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
