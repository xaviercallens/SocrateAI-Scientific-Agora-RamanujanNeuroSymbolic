#!/usr/bin/env python3
"""Controls for `check_axioms.py`.

Two kinds of controls, none of which needs a Lean build (the inputs are built from `AXIOMS.txt`):

* cases: an output and a ledger, with the verdict that the checker must give and the words that its
  message must hold. For a rejection these are the number of problems, the problem itself, and for
  a line that is not an entry the file and the line number, so that a rejection for another reason
  does not count;
* altered copies of the script (one rule taken out or weakened in each): every one of them must
  give a wrong verdict or a wrong message on at least one case. This shows that the cases can fail.
  The altered copies are examples. They do not show that every rule of the script is tested.

Usage:  python3 test_check_axioms.py          (exit code 0 only if every control holds)
"""
from __future__ import annotations

import contextlib
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Callable, NamedTuple

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "check_axioms.py"
LEDGER = HERE / "AXIOMS.txt"
STD = "[propext, Classical.choice, Quot.sound]"
WRAPPED = "[propext,\n Classical.choice,\n Quot.sound]"
NONE = "does not depend on any axioms"
STRAY = "line(s) that are neither an entry, nor empty, nor a status line"


def entries_only() -> str:
    """What `lake lean Niemeier/Audit.lean` prints when it agrees with the ledger: the ledger without
    its comments and without the two status lines of `build_local.py`."""
    lines = LEDGER.read_text(encoding="utf-8").splitlines()
    return "\n".join(l for l in lines if not l.startswith(("#", "=== ", "built "))) + "\n"


def number_of_entries(text: str) -> int:
    """Counted without the parser under test."""
    return text.count("depends on axioms: [") + text.count(NONE)


def line_of(text: str, piece: str) -> int:
    """Number of the line where `piece` first occurs."""
    return text[: text.index(piece)].count("\n") + 1


def name_at(text: str, line: int) -> str:
    """The name of the entry that starts on that line (found by hand, not by the parser under test)."""
    start = text.splitlines()[line - 1]
    for phrase in (" depends on axioms: [", " " + NONE):
        if phrase in start:
            return start[1 : start.index("'" + phrase)]
    raise AssertionError(start)


class Built(NamedTuple):
    output: str
    ledger: str | None  # None: the file AXIOMS.txt, unaltered
    needles: tuple[str, ...]


class Case(NamedTuple):
    name: str
    build: Callable[[str], Built]
    passes: bool


def passing(output: str, ledger: str | None, entries: int) -> Built:
    """The whole line that the checker prints; the entries without axiom are counted here by hand."""
    none = output.count("' " + NONE)
    return Built(output, ledger, (
        f"PASS: {entries} entries, identical to the ledger; {entries - none} with no axiom other than "
        f"propext, Classical.choice, Quot.sound; {none} with no axiom\n",))


def in_both(c: str, lines: str, *needles: str) -> Built:
    """The same lines added at the end of the output and of a ledger without comments."""
    return Built(c + lines, c + lines, needles)


def stray_added(c: str, lines: str, count: int = 1) -> Built:
    """Lines added at the end of the output only, which are not entries: one problem, on those lines."""
    first = c.count("\n") + 1
    shown = ", ".join(str(first + i) for i in range(count))
    return Built(c + lines, None, ("FAIL: 1 problem(s)", f"audit.out: {count} {STRAY} (line {shown})"))


def entry_broken(c: str, old: str, new: str, lines: tuple[int, ...] = (0,)) -> Built:
    """One entry of the output made unreadable: two problems, the line(s) and the missing name."""
    first = line_of(c, old)
    shown = ", ".join(str(first + i) for i in lines)
    return Built(c.replace(old, new, 1), None, (
        "FAIL: 2 problem(s)", f"audit.out: {len(lines)} {STRAY} (line {shown})",
        f"{name_at(c, first)}: in the ledger, not printed by the audit"))


def one_problem(c: str, old: str, new: str, problem: str, both: bool = False) -> Built:
    """One entry of the output changed (or of both files), which gives exactly one problem."""
    changed = c.replace(old, new, 1)
    return Built(changed, changed if both else None,
                 ("FAIL: 1 problem(s)", problem.replace("{name}", name_at(c, line_of(c, old)))))


def without_line(c: str, line: int) -> str:
    lines = c.splitlines()
    return "\n".join(lines[: line - 1] + lines[line:]) + "\n"


def middle_pair(c: str) -> int:
    """Number of a line near the middle such that it, the line before and the two lines after are
    entries printed on one line."""
    lines = c.splitlines()

    def whole(line: str) -> bool:
        return line.startswith("'") and (line.endswith("]") or line.endswith(NONE))

    for i in range(len(lines) // 2, len(lines) - 4):
        if all(whole(lines[k]) for k in (i - 2, i - 1, i, i + 1)):
            return i
    raise AssertionError("no four one-line entries in a row in the middle of the ledger")


def swapped(c: str, i: int, j: int) -> str:
    lines = c.splitlines()
    lines[i - 1], lines[j - 1] = lines[j - 1], lines[i - 1]
    return "\n".join(lines) + "\n"


def cases(c: str) -> list[Case]:
    n = number_of_entries(c)
    ledger = LEDGER.read_text(encoding="utf-8")
    first = line_of(c, STD)                                   # first entry with the three axioms on one line
    last = len(c.splitlines())                                # last entry (one line)
    second = first + 1
    last_name, first_name = name_at(c, last), name_at(c, first)
    wrapped_line = line_of(c, "[propext,\n")
    primed = "'Some.Name.with_prime'' depends on axioms: [myAxiom]\n"
    middle = middle_pair(c)
    crlf = c.replace("\n", "\r\n")
    after_ledger = ledger.count("\n") + 1                     # number of a line added at the end of the ledger
    both_stray = ("FAIL: 2 problem(s)", f"audit.out: 1 {STRAY} (line {last + 1})", f"AXIOMS.txt: 1 {STRAY} (line {last + 1})")
    ten = "[" + ", ".join(["propext", "Classical.choice", "Quot.sound"] * 3 + ["myAxiom"]) + "]"
    quote = "'"
    return [
        # ---------------------------------------------------------------- must pass
        Case("unaltered output", lambda c: passing(c, None, n), True),
        Case("output as build_local.py prints it (status lines)", lambda c: passing(
            "overlay: 3 new link(s) to TauCeti's build\nplan: 2 module(s), 2 job(s)\n"
            "=== Niemeier.Audit [Niemeier/Audit.lean]: rc=0 14s\n" + c + "built 2/2\n", None, n), True),
        Case("empty lines between entries", lambda c: passing(c.replace("\n", "\n\n", 3), None, n), True),
        Case("CRLF line ends in both files", lambda c: passing(c.replace("\n", "\r\n"), ledger.replace("\n", "\r\n"), n), True),
        Case("names with primes, in both files", lambda c: passing(*in_both(
            c, f"'Some.a'' depends on axioms: {STD}\n'Some.a'b' depends on axioms: {STD}\n'Some.c'''' {NONE}\n")[:2], n + 3), True),
        Case("names between guillemets, in both files", lambda c: passing(*in_both(
            c, f"'Some.«it's odd.»' depends on axioms: {STD}\n'Some.«value does not depend on basis»' {NONE}\n"
               f"'Some.«a [b], c»'' depends on axioms: {STD}\n")[:2], n + 3), True),
        Case("entry with one axiom, in both files", lambda c: passing(*in_both(c, "'Some.one' depends on axioms: [propext]\n")[:2], n + 1), True),
        Case("list broken after each comma with a deeper indentation",
             lambda c: passing(c.replace(WRAPPED, "[propext,\n   Classical.choice,\n   Quot.sound]", 1), None, n), True),
        Case("comment of the ledger that looks like an entry with a custom axiom",
             lambda c: passing(c, ledger + "# 'Some.commented' depends on axioms: [myAxiom]\n", n), True),
        # ---------------------------------------------------------------- axioms
        Case("sorryAx in an existing entry", lambda c: Built(c.replace(STD, "[propext, sorryAx]", 1), None, (
            "FAIL: 2 problem(s)", f"{first_name}: non-standard axiom(s) sorryAx", f"{first_name}: ledger says")), False),
        Case("custom axiom in an entry printed on several lines", lambda c: Built(
            c.replace(WRAPPED, "[propext,\n myAxiom,\n Quot.sound]", 1), None,
            ("FAIL: 2 problem(s)", f"{name_at(c, wrapped_line)}: non-standard axiom(s) myAxiom",
             f"{name_at(c, wrapped_line)}: ledger says [propext, Classical.choice, Quot.sound], audit says [propext, myAxiom, Quot.sound]")), False),
        Case("custom axiom in the output and in the ledger alike",
             lambda c: one_problem(c, STD, "[propext, myAxiom]", "{name}: non-standard axiom(s) myAxiom", both=True), False),
        Case("custom axiom in the first place, in both files",
             lambda c: one_problem(c, STD, "[myAxiom, Classical.choice, Quot.sound]", "{name}: non-standard axiom(s) myAxiom", both=True), False),
        Case("custom axiom in the fourth place, in both files",
             lambda c: one_problem(c, STD, "[propext, Classical.choice, Quot.sound, myAxiom]", "{name}: non-standard axiom(s) myAxiom", both=True), False),
        Case("custom axiom in the tenth place, in both files",
             lambda c: one_problem(c, STD, ten, "{name}: non-standard axiom(s) myAxiom", both=True), False),
        Case("axioms whose names end like standard ones, in both files",
             lambda c: one_problem(c, STD, "[Evil.propext, Fake.Classical.choice, Bad_Quot.sound]",
                                   "{name}: non-standard axiom(s) Evil.propext, Fake.Classical.choice, Bad_Quot.sound", both=True), False),
        Case("axioms whose names start like standard ones, in both files",
             lambda c: one_problem(c, STD, "[propext, Classical.choice2, Quot.sound.x]",
                                   "{name}: non-standard axiom(s) Classical.choice2, Quot.sound.x", both=True), False),
        Case("Cyrillic letter in propext, in both files",
             lambda c: one_problem(c, STD, "[pr\u043epext, Classical.choice, Quot.sound]", "{name}: non-standard axiom(s) pr\u043epext", both=True), False),
        Case("primed name with a custom axiom, in both files",
             lambda c: in_both(c, primed, "FAIL: 1 problem(s)", "Some.Name.with_prime': non-standard axiom(s) myAxiom"), False),
        # ---------------------------------------------------------------- comparison with the ledger
        Case("first entry missing", lambda c: Built(without_line(c, first), None, (
            "FAIL: 1 problem(s)", f"{first_name}: in the ledger, not printed by the audit")), False),
        Case("last entry missing", lambda c: Built(without_line(c, last), None, (
            "FAIL: 1 problem(s)", f"{last_name}: in the ledger, not printed by the audit")), False),
        Case("new entry", lambda c: Built(c + f"'Some.new_theorem' depends on axioms: {STD}\n", None, (
            "FAIL: 1 problem(s)", "Some.new_theorem: printed by the audit, not in the ledger")), False),
        Case("primed name that the ledger does not list", lambda c: Built(c + f"'Some.new'' depends on axioms: {STD}\n", None, (
            "FAIL: 1 problem(s)", "Some.new': printed by the audit, not in the ledger")), False),
        Case("first two one-line entries swapped", lambda c: Built(swapped(c, first, second), None, (
            "FAIL: 1 problem(s)", "same entries, different order")), False),
        Case("last two entries swapped", lambda c: Built(swapped(c, last - 1, last), None, (
            "FAIL: 1 problem(s)", "same entries, different order")), False),
        Case("two entries in the middle swapped", lambda c: Built(swapped(c, middle, middle + 1), None, (
            "FAIL: 1 problem(s)", "same entries, different order")), False),
        Case("an entry printed twice", lambda c: Built(c + c.splitlines()[last - 1] + "\n", None, (
            "FAIL: 1 problem(s)", "audit.out: a name is printed twice")), False),
        Case("an entry listed twice in the ledger", lambda c: Built(c, c + c.splitlines()[last - 1] + "\n", (
            "FAIL: 1 problem(s)", "AXIOMS.txt: a name is listed twice")), False),
        Case("no axiom in the output where the ledger lists three",
             lambda c: one_problem(c, f"depends on axioms: {STD}", NONE, "{name}: ledger says [propext, Classical.choice, Quot.sound], audit says []"), False),
        Case("axioms in another order than in the ledger",
             lambda c: one_problem(c, STD, "[Classical.choice, propext, Quot.sound]",
                                   "{name}: ledger says [propext, Classical.choice, Quot.sound], audit says [Classical.choice, propext, Quot.sound]"), False),
        Case("empty output", lambda c: Built("", None, (f"FAIL: {n + 1} problem(s)", "audit.out: no `#print axioms` entry found")), False),
        Case("ledger with comments only", lambda c: Built(c, "# nothing\n", (
            f"FAIL: {n + 1} problem(s)", "AXIOMS.txt: no entry found in the ledger")), False),
        # ---------------------------------------------------------------- lines that are not an entry
        Case("name without quotes", lambda c: stray_added(c, "Some.name_without_quotes depends on axioms: [propext]\n"), False),
        Case("text before an entry on its line", lambda c: stray_added(c, "note 'Some.x' depends on axioms: [myAxiom]\n"), False),
        Case("entry with Lake's prefix (a build log is not read)",
             lambda c: stray_added(c, f"info: ././Niemeier/LevelTwoTrace.lean:680:0: 'Other.fine_thm' depends on axioms: {STD}\n"), False),
        Case("Lean's warning for sorry", lambda c: stray_added(c, "warning: ././Niemeier/RealZeros.lean:12:8: declaration uses 'sorry'\n"), False),
        Case("Lean's warning for sorry, on two lines",
             lambda c: stray_added(c, "warning: ././Niemeier/RealZeros.lean:12:8: declaration uses\n  'sorry'\n", 2), False),
        Case("entry cut after `depends on axioms`", lambda c: stray_added(c, "'Some.cut_entry' depends on axioms\n"), False),
        Case("entry cut after `does not depend on any axiom`", lambda c: stray_added(c, "'Some.cut_entry' does not depend on any axiom\n"), False),
        Case("entry cut after the name", lambda c: stray_added(c, "'Some.cut_entry' dep\n"), False),
        Case("the words in capitals", lambda c: stray_added(c, "'Some.x' DEPENDS ON AXIOMS: [propext]\n"), False),
        Case("space before an entry", lambda c: stray_added(c, f" 'Some.sneaky' depends on axioms: {STD}\n"), False),
        Case("tab before an entry", lambda c: stray_added(c, f"\t'Some.sneaky' depends on axioms: {STD}\n"), False),
        Case("zero-width space in the words", lambda c: stray_added(c, "'Some.sneaky' depends\u200b on axioms: [myAxiom]\n"), False),
        Case("warning in an output with CRLF line ends", lambda c: Built(
            crlf + "warning: ././Niemeier/RealZeros.lean:12:8: declaration uses 'sorry'\r\n", None,
            ("FAIL: 1 problem(s)", f"audit.out: 1 {STRAY} (line {last + 1})")), False),
        Case("entry with sorryAx and a space at its end, CRLF line ends", lambda c: Built(
            crlf + "'Evil.thm' depends on axioms: [sorryAx] \r\n", None,
            ("FAIL: 1 problem(s)", f"audit.out: 1 {STRAY} (line {last + 1})")), False),
        Case("carriage return at the very end of the output, in place of the line feed", lambda c: Built(
            c[:-1] + "\r", None, ("FAIL: 1 problem(s)", f"audit.out: 1 {STRAY} (line {last})")), False),
        Case("carriage return alone after the last line of the output", lambda c: Built(
            c + "\r", None, ("FAIL: 1 problem(s)", f"audit.out: 1 {STRAY} (line {last + 1})")), False),
        Case("byte order mark at the start of the output", lambda c: Built("\ufeff" + c, None, (
            "FAIL: 2 problem(s)", f"audit.out: 1 {STRAY} (line 1)", f"{name_at(c, 1)}: in the ledger, not printed by the audit")), False),
        Case("output that is not valid UTF-8", lambda c: Built(c + "\udcff\udcfe\n", None, (
            "FAIL: 1 problem(s)", "audit.out: not valid UTF-8")), False),
        Case("ledger that is not valid UTF-8", lambda c: Built(c, ledger + "# \udcff\n", (
            "FAIL: 1 problem(s)", "AXIOMS.txt: not valid UTF-8")), False),
        Case("commented entry in the output", lambda c: stray_added(c, "# 'Some.commented' depends on axioms: [myAxiom]\n"), False),
        Case("line of two spaces", lambda c: stray_added(c, "  \n"), False),
        Case("status line with a non-zero return code", lambda c: stray_added(c, "=== Niemeier.Audit [Niemeier/Audit.lean]: rc=1 3s\n"), False),
        Case("status line `built 1/2`", lambda c: stray_added(c, "built 1/2\n"), False),
        Case("status line `built 2/2 FAILED`", lambda c: stray_added(c, "built 2/2 FAILED\n"), False),
        Case("status line `built 0/0`", lambda c: stray_added(c, "built 0/0\n"), False),
        Case("status line `built` with digits of another script", lambda c: stray_added(c, "built \u0661/\u0661\n"), False),
        Case("status line with a warning in the place of the module",
             lambda c: stray_added(c, "=== warning: declaration uses 'sorry' [RealZeros.lean]: rc=0 0s\n"), False),
        Case("status line with two groups of brackets", lambda c: stray_added(c, "=== sorryAx [a][b]: rc=0 1s\n"), False),
        Case("status line with digits of another script for the time",
             lambda c: stray_added(c, "=== Niemeier.Audit [Niemeier/Audit.lean]: rc=0 \u0663s\n"), False),
        Case("empty list where the ledger says no axiom", lambda c: entry_broken(c, NONE, "depends on axioms: []"), False),
        Case("empty place between two commas", lambda c: entry_broken(c, STD, "[propext, , Classical.choice, Quot.sound]"), False),
        Case("custom axiom after the closing bracket", lambda c: entry_broken(c, STD, STD + ", myAxiom]"), False),
        Case("text after `does not depend on any axioms`", lambda c: entry_broken(c, NONE, NONE + ", myAxiom"), False),
        Case("space at the end of an entry", lambda c: entry_broken(c, STD + "\n", STD + " \n"), False),
        Case("no closing bracket on the first entry", lambda c: entry_broken(c, STD, STD[:-1]), False),
        Case("two spaces after a comma", lambda c: entry_broken(c, STD, "[propext,  Classical.choice, Quot.sound]"), False),
        Case("two spaces after the colon", lambda c: entry_broken(c, "depends on axioms: " + STD, "depends on axioms:  " + STD), False),
        Case("no space after a comma", lambda c: entry_broken(c, STD, "[propext,Classical.choice, Quot.sound]"), False),
        Case("no space after the colon", lambda c: entry_broken(c, "depends on axioms: " + STD, "depends on axioms:" + STD), False),
        Case("two spaces after the name", lambda c: entry_broken(c, "' depends on axioms: " + STD, "'  depends on axioms: " + STD), False),
        Case("line break between the name and the words",
             lambda c: entry_broken(c, "' depends on axioms: " + STD, "'\ndepends on axioms: " + STD, (0, 1)), False),
        Case("empty line inside a list printed on several lines",
             lambda c: entry_broken(c, WRAPPED, "[propext,\n\n Classical.choice,\n Quot.sound]", (0, 2, 3)), False),
        Case("two entries on one line, the first with a custom axiom, in both files", lambda c: in_both(
            c, f"'Some.a' depends on axioms: [myAxiom] 'Some.b' depends on axioms: {STD}\n",
            "FAIL: 2 problem(s)", f"audit.out: 1 {STRAY} (line {last + 1})", f"AXIOMS.txt: 1 {STRAY} (line {last + 1})"), False),
        Case("cut entry, custom axiom and another entry on one line, in both files", lambda c: in_both(
            c, "'Some.bad_cut' [myAxiom] 'Some.ok' depends on axioms: [propext]\n",
            "FAIL: 2 problem(s)", f"audit.out: 1 {STRAY} (line {last + 1})", f"AXIOMS.txt: 1 {STRAY} (line {last + 1})"), False),
        Case("carriage return alone inside a line, in both files", lambda c: in_both(
            c, "'Some.hidden' [myAxiom]\r'Some.shown' depends on axioms: [propext]\n",
            "FAIL: 2 problem(s)", f"audit.out: 1 {STRAY} (line {last + 1})", f"AXIOMS.txt: 1 {STRAY} (line {last + 1})"), False),
        Case("space inside a name, in both files", lambda c: in_both(c, "'Some bad' depends on axioms: [propext]\n", *both_stray), False),
        Case("square brackets inside a name, in both files",
             lambda c: in_both(c, "'Some.bad[myAxiom]' depends on axioms: [propext]\n", *both_stray), False),
        Case("comma inside a name, in both files", lambda c: in_both(c, "'Some.a,b' depends on axioms: [propext]\n", *both_stray), False),
        Case("empty name between guillemets, in both files", lambda c: in_both(c, f"'«»' depends on axioms: {STD}\n", *both_stray), False),
        Case("name made of primes only, in both files", lambda c: in_both(c, f"{quote * 4} depends on axioms: {STD}\n", *both_stray), False),
        Case("line separator inside a name between guillemets, in both files",
             lambda c: in_both(c, "'Some.«a\u2028[myAxiom] b»' depends on axioms: [propext]\n", *both_stray), False),
        Case("control character inside a name, in both files", lambda c: in_both(c, "'Some.a\x08b' depends on axioms: [propext]\n", *both_stray), False),
        Case("line break inside a name between guillemets, in both files", lambda c: in_both(
            c, "'Some.«cut'\ndepends on axioms: [sorryAx]\n'Some.ok»' depends on axioms: [propext]\n",
            "FAIL: 2 problem(s)", f"audit.out: 3 {STRAY} (line {last + 1}, {last + 2}, {last + 3})",
            f"AXIOMS.txt: 3 {STRAY} (line {last + 1}, {last + 2}, {last + 3})"), False),
        Case("indented comment in the ledger", lambda c: Built(c, ledger + "   # 'Evil.thm' depends on axioms: [sorryAx]\n", (
            "FAIL: 1 problem(s)", f"AXIOMS.txt: 1 {STRAY} (line {after_ledger})")), False),
        Case("carriage return inside a comment of the ledger, before an entry with sorryAx", lambda c: Built(
            c, ledger + "# note\r'Some.sneaky' depends on axioms: [sorryAx]\n", (
                "FAIL: 1 problem(s)", f"AXIOMS.txt: 1 {STRAY} (line {after_ledger})")), False),
        Case("comment at the very end of the ledger that ends with a carriage return and no line feed", lambda c: Built(
            c, ledger + "# note\r", ("FAIL: 1 problem(s)", f"AXIOMS.txt: 1 {STRAY} (line {after_ledger})")), False),
        Case("axiom between guillemets with spaces, in both files", lambda c: in_both(
            c, "'Some.x' depends on axioms: [«my custom axiom»]\n",
            "FAIL: 2 problem(s)", f"audit.out: 1 {STRAY} (line {last + 1})", f"AXIOMS.txt: 1 {STRAY} (line {last + 1})"), False),
        Case("line of the ledger that is not an entry", lambda c: Built(c, ledger + "DualScale.Niemeier.unquoted_bad: [sorryAx]\n", (
            "FAIL: 1 problem(s)", f"AXIOMS.txt: 1 {STRAY} (line {ledger.count(chr(10)) + 1})")), False),
    ]


class Mutant(NamedTuple):
    name: str
    old: str
    new: str


# Each altered copy of the script takes one rule out. `old` must occur exactly once in the script.
MUTANTS: list[Mutant] = [
    # --- axioms
    Mutant("every custom axiom allowed except sorryAx", "a not in STANDARD", 'a == "sorryAx"'),
    Mutant("no check of the axioms at all", "extra = [a for a in entry.axioms if a not in STANDARD]", "extra = []"),
    Mutant("only the first three axioms of an entry checked", "for a in entry.axioms if", "for a in entry.axioms[:3] if"),
    Mutant("only the first nine axioms of an entry checked", "for a in entry.axioms if", "for a in entry.axioms[:9] if"),
    Mutant("an axiom accepted when its name ends like a standard one", "if a not in STANDARD]", "if not a.endswith(tuple(STANDARD))]"),
    Mutant("the first axiom of an entry not checked", "for a in entry.axioms if", "for a in entry.axioms[1:] if"),
    Mutant("an axiom accepted when its name starts like a standard one", "if a not in STANDARD]", "if not a.startswith(tuple(STANDARD))]"),
    # --- grammar of an entry
    Mutant("names with a prime not read", r'''|[^«»\s\[\],"''', r'''|[^«»\s\[\],'"'''),
    Mutant("names between guillemets not read", r'NAME = r"(?:«[^»" + CONTROL + r"]+»|[^«»', r'NAME = r"(?:[^«»'),
    Mutant("any text accepted as a name", r'NAME = r"(?:«[^»" + CONTROL + r"]+»|[^«»\s\[\]," + CONTROL + r"])+"', r'NAME = r"[^\n]+?"'),
    Mutant("spaces accepted in a name", r'|[^«»\s\[\],"', r'|[^«»\t\r\n\[\],"'),
    Mutant("square brackets accepted in a name", r'|[^«»\s\[\],"', r'|[^«»\s,"'),
    Mutant("commas accepted in a name", r'|[^«»\s\[\],"', r'|[^«»\s\[\]"'),
    Mutant("control characters accepted in a name", r'|[^«»\s\[\]," + CONTROL + r"])+"', r'|[^«»\s\[\],])+"'),
    Mutant("an empty name accepted between guillemets", r'CONTROL + r"]+»|', r'CONTROL + r"]*»|'),
    Mutant("line ends and control characters accepted between guillemets", r'NAME = r"(?:«[^»" + CONTROL + r"]+»', r'NAME = r"(?:«[^»]+»'),
    Mutant("line separators accepted between guillemets", r"\x7f-\x9f\u2028\u2029", r"\x7f-\x9f"),
    Mutant("a name may start with a prime", r'''r"^'(?!')(?P<name>"''', r'''r"^'(?P<name>"'''),
    Mutant("spaces and tabs accepted before an entry", r'''r"^'(?!')(?P<name>"''', r'''r"^[ \t]*'(?!')(?P<name>"'''),
    Mutant("an entry need not end its line", 'r"|(?P<none>does not depend on any axioms))\\r?$",', 'r"|(?P<none>does not depend on any axioms))",'),
    Mutant("no carriage return accepted at the end of a line", 'r"|(?P<none>does not depend on any axioms))\\r?$",', 'r"|(?P<none>does not depend on any axioms))$",'),
    Mutant("any white space accepted after a comma", 'SEPARATOR = r",(?: |\\r?\\n +)"', 'SEPARATOR = r",\\s*"'),
    Mutant("several spaces accepted after a comma", r'SEPARATOR = r",(?: |\r?\n +)"', r'SEPARATOR = r",(?: +|\r?\n +)"'),
    Mutant("several spaces accepted after the colon", r"depends on axioms: \[", r"depends on axioms: +\["),
    Mutant("any white space accepted after the name", "r\")' \"", "r\")'\\s+\""),
    Mutant("the space after the colon optional", r"depends on axioms: \[", r"depends on axioms: ?\["),
    Mutant("an empty place accepted in a list", 'AXIOM = r"[^\\s,\\[\\]]+"', 'AXIOM = r"[^\\s,\\[\\]]*"'),
    Mutant("the words read in any case", "    re.MULTILINE,\n)", "    re.MULTILINE | re.IGNORECASE,\n)"),
    # --- every line must be accounted for
    Mutant("lines of the output that are not entries ignored", "in ((argv[0], stray_output), (argv[1], stray_ledger)):", "in ((argv[1], stray_ledger),):"),
    Mutant("lines of the ledger that are not entries ignored", "in ((argv[0], stray_output), (argv[1], stray_ledger)):", "in ((argv[0], stray_output),):"),
    Mutant("lines of white space accepted as empty", 'line in ("", "\\r")', "not line.strip()"),
    Mutant("any line that ends with a carriage return accepted", 'line in ("", "\\r")', '(line == "" or line.endswith("\\r"))'),
    Mutant("a carriage return accepted anywhere", "        if number in lone:\n", "        if False:\n"),
    Mutant("status line with any return code", r"rc=0 [0-9]+s", r"rc=[0-9]+ [0-9]+s"),
    Mutant("status line `built` with two different numbers", r"built (?P<n>[1-9][0-9]*)/(?P=n)", r"built (?P<n>[1-9][0-9]*)/[0-9]+"),
    Mutant("status line `built 0/0` accepted", r"built (?P<n>[1-9][0-9]*)/(?P=n)", r"built (?P<n>[0-9]+)/(?P=n)"),
    Mutant("digits of any script accepted in `built`", r"built (?P<n>[1-9][0-9]*)/(?P=n)", r"built (?P<n>\d+)/(?P=n)"),
    Mutant("digits of any script accepted for the time", r"rc=0 [0-9]+s", r"rc=0 \d+s"),
    Mutant("any text accepted in the status line of a module", r"=== [A-Za-z0-9_.]+ \[[A-Za-z0-9_./]+\]", r"=== .+ \[.+\]"),
    Mutant("any text without space accepted in the status line of a module", r"=== [A-Za-z0-9_.]+ \[[A-Za-z0-9_./]+\]", r"=== \S+ \[\S+\]"),
    Mutant("a status line need not be the whole line", "STATUS.fullmatch(", "STATUS.match("),
    Mutant("comments accepted in the output", "parse(output)", "parse(strip_comments(output))"),
    Mutant("comments of the ledger not removed", "parse(strip_comments(ledger))", "parse(ledger)"),
    Mutant("a comment of the ledger may hold a carriage return", 'if line.startswith("#") and "\\r" not in line[:-1]:', 'if line.startswith("#"):'),
    Mutant("a carriage return at the end of a comment not kept", 'kept.append("\\r" if line.endswith("\\r") else "")', 'kept.append("")'),
    Mutant("indented comments accepted in the ledger", 'if line.startswith("#") and', 'if line.lstrip(" ").startswith("#") and'),
    Mutant("a file that is not UTF-8 read with its bad bytes replaced", 'open(path, encoding="utf-8", newline="")',
           'open(path, encoding="utf-8", errors="replace", newline="")'),
    Mutant("a file that is not UTF-8 stops the script with an error", "    except UnicodeDecodeError:\n", "    except KeyError:\n"),
    # --- comparison with the ledger
    Mutant("an empty output accepted", "    if not got:\n", "    if False:\n"),
    Mutant("an empty ledger accepted", "    if not want:\n", "    if False:\n"),
    Mutant("a name printed twice accepted", "if len(got_map) != len(got):", "if False:"),
    Mutant("a name listed twice accepted", "if len(want_map) != len(want):", "if False:"),
    Mutant("a missing entry accepted", "        if name not in got_map:\n", "        if False:\n"),
    Mutant("a new entry accepted", "        if name not in want_map:\n            failures.append(f\"{name}: printed by the audit, not in the ledger\")\n        elif",
           "        if name not in want_map:\n            pass\n        elif"),
    Mutant("different axioms than in the ledger accepted", "elif want_map[name] != axioms:", "elif False:"),
    Mutant("axioms compared with the ledger after sorting", "elif want_map[name] != axioms:", "elif sorted(want_map[name]) != sorted(axioms):"),
    Mutant("another order accepted", "if not failures and [n for n, _ in got] != [n for n, _ in want]:", "if False:"),
    Mutant("order compared on the first two entries only", "[n for n, _ in got] != [n for n, _ in want]:", "[n for n, _ in got[:2]] != [n for n, _ in want[:2]]:"),
    Mutant("order compared on the first two and the last two entries only", "[n for n, _ in got] != [n for n, _ in want]:",
           "[n for n, _ in got[:2] + got[-2:]] != [n for n, _ in want[:2] + want[-2:]]:"),
    Mutant("wrong count of the entries without axiom in the PASS line", "no_axiom = sum(1 for _, axioms in got if not axioms)", "no_axiom = 0"),
    Mutant("always PASS", "    if failures:\n        print(f\"FAIL", "    if False:\n        print(f\"FAIL"),
]

CAUGHT: dict[str, list[str]] = {}  # filled by the control on the altered copies, printed at the end


def load(source: str) -> Callable[[list[str]], int]:
    """`main` of the script given by its source."""
    namespace: dict[str, object] = {"__name__": "check_axioms_under_test"}
    exec(compile(source, "check_axioms_under_test.py", "exec"), namespace)
    return namespace["main"]  # type: ignore[return-value]


def holds(case: Case, main: Callable[[list[str]], int], clean: str, folder: Path) -> tuple[bool, str]:
    """Does this `main` give on `case` the verdict of the checker, with the expected words?"""
    built = case.build(clean)
    out_path, ledger_path = folder / "audit.out", folder / "AXIOMS.txt"
    # "surrogateescape": a case writes a byte that is not UTF-8 as a lone surrogate ("\udcff" is the byte ff)
    out_path.write_bytes(built.output.encode("utf-8", "surrogateescape"))
    ledger_path.write_bytes(LEDGER.read_bytes() if built.ledger is None else built.ledger.encode("utf-8", "surrogateescape"))
    printed = io.StringIO()
    try:
        with contextlib.redirect_stdout(printed):
            code = int(main([str(out_path), str(ledger_path)]))
    except Exception as error:  # the script must answer whatever the files hold: an error is a wrong answer
        return False, f"{type(error).__name__}: {error}"
    text = printed.getvalue()
    ok = code == (0 if case.passes else 1) and all(needle in text for needle in built.needles)
    return ok, f"exit code {code}: {text[:400]}"


class CheckAxiomsControls(unittest.TestCase):
    clean = ""
    table: list[Case] = []

    @classmethod
    def setUpClass(cls) -> None:
        cls.clean = entries_only()
        cls.table = cases(cls.clean)

    def test_the_ledger_has_what_the_cases_alter(self) -> None:
        for piece in (STD, WRAPPED, NONE):
            self.assertIn(piece, self.clean)
        self.assertEqual(len({case.name for case in self.table}), len(self.table))
        self.assertTrue(self.clean.splitlines()[-1].endswith(STD))
        for case in self.table:
            if not case.passes:
                self.assertTrue(case.build(self.clean).needles[0].startswith("FAIL: "), case.name)

    def test_every_case_gets_the_expected_verdict_and_message(self) -> None:
        main = load(SCRIPT.read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as folder:
            for case in self.table:
                with self.subTest(case=case.name):
                    ok, seen = holds(case, main, self.clean, Path(folder))
                    self.assertTrue(ok, f"expected {case.build(self.clean).needles}; {seen}")

    def test_every_altered_copy_of_the_script_is_caught(self) -> None:
        source = SCRIPT.read_text(encoding="utf-8")
        self.assertEqual(len({m.name for m in MUTANTS}), len(MUTANTS))
        with tempfile.TemporaryDirectory() as folder:
            for mutant in MUTANTS:
                with self.subTest(mutant=mutant.name):
                    self.assertEqual(source.count(mutant.old), 1, "the text to alter must occur exactly once in the script")
                    main = load(source.replace(mutant.old, mutant.new))
                    caught = [case.name for case in self.table if not holds(case, main, self.clean, Path(folder))[0]]
                    CAUGHT[mutant.name] = caught
                    self.assertTrue(caught, "no case sees the difference")

    def test_command_line(self) -> None:
        """The script as the workflow calls it: exit code 0 on the clean output, 1 on an altered one, 2 without arguments."""
        with tempfile.TemporaryDirectory() as folder:
            good, bad = Path(folder) / "good.out", Path(folder) / "bad.out"
            good.write_text(self.clean, encoding="utf-8")
            bad.write_text(self.clean.replace(STD, "[propext, sorryAx]", 1), encoding="utf-8")
            for arguments, expected in (([str(good), str(LEDGER)], 0), ([str(bad), str(LEDGER)], 1), ([], 2)):
                done = subprocess.run([sys.executable, str(SCRIPT), *arguments], capture_output=True, text=True, check=False)
                self.assertEqual(done.returncode, expected, done.stdout[:300])


def summary() -> str:
    table = cases(entries_only())
    return (f"controls: {len(table)} cases ({sum(c.passes for c in table)} that must pass, "
            f"{sum(not c.passes for c in table)} that must be rejected); {len(MUTANTS)} altered copies of the script")


if __name__ == "__main__":
    program = unittest.main(exit=False)
    for mutant_name, caught_by in CAUGHT.items():
        print(f"altered copy `{mutant_name}`: caught by {len(caught_by)} case(s)" + (f", first: {caught_by[0]}" if caught_by else ""))
    print(summary())
    sys.exit(0 if program.result.wasSuccessful() else 1)
