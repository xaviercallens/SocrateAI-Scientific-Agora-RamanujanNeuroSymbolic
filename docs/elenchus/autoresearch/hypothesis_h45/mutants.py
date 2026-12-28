"""Mutants of the Lean statements of H45Complete.lean (hypothesis H45 of the register).

Each mutant changes one STATEMENT, or one DEFINITION, and keeps every proof. Lean must then refuse the file, and
the first error must fall in the declaration named in the column `expected_declaration`: the changed statement
itself, or, for a changed definition, the first declaration whose proof depends on the changed part. A control
without change must compile.
"First" is by position in the file, not by order of printing: Lean checks proofs in parallel and prints out of
order. A docstring belongs to the declaration that follows it.
A refusal shows that the proof depends on the changed part; it does not show that the changed statement is
false. The column `why` says why it is false, and names the check of h45_exact.py that gives the numbers.

Usage:  python3 mutants.py --package dualscale/lean --out mutants_output.jsonl [--only ID] [--plan]
The module H45 must be built first: a mutant of H45Complete.lean imports it.
The variable LEAN_WRAP (a command prefix, for instance a lock and a set of cores) is put in front of `lean`.
Exit code 0 only if every expectation holds.
"""
import argparse, hashlib, json, os, pathlib, re, shlex, subprocess, sys, tempfile, time

NS = "DualScale/Elenchus/Autoresearch"
C = "H45Complete"
SET01 = "m = 0 ∨ m = 1 ∨ m = 3 ∨ m = 5 ∨ m = 7 ∨ m = 11"
SET12 = "m = 0 ∨ m = 1 ∨ m = 3 ∨ m = 4 ∨ m = 7 ∨ m = 9 ∨ m = 13"
ZEROS = "theorem a0_eq_zero_iff (m : ℕ) : a0 m = 0 ↔ m = 2 ∨ m = 6 := by"
EQ01 = f"theorem a0_eq_a1_iff (m : ℕ) : a0 m = a1 m ↔ {SET01} := by"
EQ12 = f"theorem a1_eq_a2_iff (m : ℕ) :\n    a1 m = a2 m ↔ {SET12} := by"
STRICT01 = f"theorem one_le_a1_sub_a0 {{m : ℕ}} (h : ¬ ({SET01})) :"
STRICT12 = f"theorem one_le_a2_sub_a1 {{m : ℕ}} (h : ¬ ({SET12})) :"
DIFF01 = "theorem a1_sub_a0 (m : ℕ) : a1 m - a0 m = ∑ k ∈ range m, coeff m (D1 (k + 1)) := by"
DIFF12 = "theorem a2_sub_a1 (j : ℕ) : a2 (j + 1) - a1 (j + 1) = ∑ k ∈ range j, coeff (j + 1) (D2 (k + 1)) := by"
# id, module, old, new, expected ('fail' or 'ok'), declaration of the first error (None: the changed one), why
MUTANTS = [
    ("control", C, None, None, "ok", None, "no change: the harness must accept the original"),
    ("zeros_without_six", C, ZEROS, ZEROS.replace("m = 2 ∨ m = 6", "m = 2"), "fail", None,
     "a0(6) = 0 and 6 is not 2 (h45_exact.py: mutant_zeros, zeros_of_a0)"),
    ("zeros_eight_for_six", C, ZEROS, ZEROS.replace("m = 2 ∨ m = 6", "m = 2 ∨ m = 8"), "fail", None,
     "a0(8) = 1, and a0(6) = 0 (h45_exact.py: mutant_zeros)"),
    ("equal_01_without_eleven", C, EQ01, EQ01.replace(" ∨ m = 11", ""), "fail", None,
     "a0(11) = a1(11) = 2 (h45_exact.py: mutant_equal_01, a0_equals_a1)"),
    ("equal_01_nine_for_eleven", C, EQ01, EQ01.replace("m = 11", "m = 9"), "fail", None,
     "a0(9) = 2 and a1(9) = 3; and a0(11) = a1(11) (h45_exact.py: mutant_equal_01)"),
    ("equal_12_without_thirteen", C, EQ12, EQ12.replace(" ∨ m = 13", ""), "fail", None,
     "a1(13) = a2(13) = 4 (h45_exact.py: mutant_equal_12, a1_equals_a2)"),
    ("equal_12_five_for_four", C, EQ12, EQ12.replace("m = 4", "m = 5"), "fail", None,
     "a1(5) = 1 and a2(5) = 2; and a1(4) = a2(4) = 2 (h45_exact.py: mutant_equal_12)"),
    ("positive_a0_at_six", C,
     "theorem one_le_a0 {m : ℕ} (h2 : m ≠ 2) (h6 : m ≠ 6) : 1 ≤ a0 m := by",
     "theorem one_le_a0 {m : ℕ} (h2 : m ≠ 2) : 1 ≤ a0 m := by", "fail", None,
     "false at m = 6: a0(6) = 0 (h45_exact.py: mutant_zeros)"),
    ("strict_01_at_eleven", C, STRICT01, STRICT01.replace(" ∨ m = 11", ""), "fail", None,
     "false at m = 11: a1(11) - a0(11) = 0 (h45_exact.py: mutant_equal_01)"),
    ("strict_12_at_thirteen", C, STRICT12, STRICT12.replace(" ∨ m = 13", ""), "fail", None,
     "false at m = 13: a2(13) - a1(13) = 0 (h45_exact.py: mutant_equal_12)"),
    ("first_difference_shifted", C, DIFF01, DIFF01.replace("D1 (k + 1)", "D1 (k + 2)"), "fail", None,
     "false at m = 2: a1(2) - a0(2) = 1, and the terms n = 2 and n = 3 have no coefficient of q^2 "
     "(h45_exact.py: mutant_first_difference_shifted)"),
    ("second_difference_shifted", C, DIFF12, DIFF12.replace("D2 (k + 1)", "D2 k"), "fail", None,
     "false at m = 2: a2(2) - a1(2) = 1, and the term n = 0, which is 1, has no coefficient of q^2 "
     "(h45_exact.py: mutant_second_difference_shifted)"),
    ("first_difference_exponent", C,
     "noncomputable def D1 (n : ℕ) : PS := X ^ (n * n + n) * Q (n + 1) (2 * n + 1)",
     "noncomputable def D1 (n : ℕ) : PS := X ^ (n * n) * Q (n + 1) (2 * n + 1)", "fail", "X_pow_mul_T0",
     "a changed definition. X_pow_mul_T0 becomes false at n = 1: q times the term 1 of F0 has the coefficient 1 "
     "at q^2 and the changed term has 0; and a1_sub_a0 becomes false at m = 1: a1(1) - a0(1) = 0 and the changed "
     "sum is 1 (h45_exact.py: mutant_first_difference_exponent)"),
    ("second_difference_interval", C,
     "noncomputable def D2 (n : ℕ) : PS := X ^ (n * (n + 1)) * Q (n + 2) (2 * n + 2)",
     "noncomputable def D2 (n : ℕ) : PS := X ^ (n * (n + 1)) * Q (n + 1) (2 * n + 2)", "fail", "a2_sub_a1",
     "a changed definition: a2_sub_a1 becomes false at m = 4, where a2(4) - a1(4) = 0 and the changed sum is 1 "
     "(h45_exact.py: mutant_second_difference_interval)"),
    ("support_F0_from_ten", C, "      (3 ≤ n ∧ 9 ≤ m) := by", "      (3 ≤ n ∧ 10 ≤ m) := by", "fail", None,
     "the term n = 3 of F0 starts at q^9 with the coefficient 1 (h45_exact.py: "
     "first_exponent_of_the_later_terms)"),
    ("support_first_difference_from_thirteen", C, "(2 ≤ n ∧ 12 ≤ m) := by", "(2 ≤ n ∧ 13 ≤ m) := by", "fail", None,
     "the term n = 3 of the first difference starts at q^12 with the coefficient 1 (h45_exact.py: "
     "first_exponent_of_the_later_terms)"),
    ("support_second_difference_from_twenty_one", C, "(3 ≤ n ∧ 20 ≤ m) := by", "(3 ≤ n ∧ 21 ≤ m) := by", "fail",
     None,
     "the term n = 4 of the second difference starts at q^20 with the coefficient 1 (h45_exact.py: "
     "first_exponent_of_the_later_terms)"),
    ("support_F0_other_parts", C, "(n = 2 ∧ ∃ x y, m = 4 + 3 * x + 4 * y) ∨",
     "(n = 2 ∧ ∃ x y, m = 4 + 3 * x + 5 * y) ∨", "fail", None,
     "the term n = 2 of F0 has the coefficient 1 at q^8, and 4 is not 3x + 5y (h45_exact.py: mutant_support)"),
    ("product_without_sign", C,
     "lemma le_coeff_mul {φ ψ : PS} (hφ : NN φ) (hψ : NN ψ) (i j : ℕ) :",
     "lemma le_coeff_mul {φ ψ : PS} (i j : ℕ) :", "fail", None,
     "false for 1 - q and 1 + q at i = 0, j = 1: the product of the two coefficients is 1 and the coefficient "
     "of q in 1 - q^2 is 0 (h45_exact.py: mutant_product_without_sign)"),
    ("two_partitions", C,
     "lemma one_le_coeff_P_mul_P (a b x y : ℕ) : 1 ≤ coeff (a * x + b * y) (P a * P b) := by",
     "lemma one_le_coeff_P_mul_P (a b x y : ℕ) : 2 ≤ coeff (a * x + b * y) (P a * P b) := by", "fail", None,
     "false at x = y = 0: the constant coefficient of the product is 1 (h45_exact.py: "
     "mutant_constant_coefficient)"),
    ("convention_at_zero", C, "theorem a1_zero : a1 0 = 1 := by", "theorem a1_zero : a1 0 = 0 := by", "fail", None,
     "the sum for F1 starts at n = 0 in H45.lean, with the term 1: its a1(0) is 1; 0 is the value with the usual "
     "definition (h45_exact.py: mutant_values)"),
    ("usual_sum_at_zero", C,
     "theorem a1_eq_sum_succ {m : ℕ} (hm : m ≠ 0) : a1 m = ∑ n ∈ range m, coeff m (T1 (n + 1)) := by",
     "theorem a1_eq_sum_succ {m : ℕ} : a1 m = ∑ n ∈ range m, coeff m (T1 (n + 1)) := by", "fail", None,
     "false at m = 0: a1(0) = 1 and the sum is empty (h45_exact.py: mutant_values)"),
    ("complete_two_for_one", C, "(a0 m = 0 ↔ m = 2 ∨ m = 6) ∧ 1 ≤ a1 m ∧ 1 ≤ a2 m :=",
     "(a0 m = 0 ↔ m = 2 ∨ m = 6) ∧ 2 ≤ a1 m ∧ 1 ≤ a2 m :=", "fail", None,
     "a1(1) = 1 (h45_exact.py: mutant_values)"),
    ("complete_order_exchanged", C, "    (a0 m ≤ a1 m ∧ a1 m ≤ a2 m) ∧", "    (a1 m ≤ a0 m ∧ a1 m ≤ a2 m) ∧", "fail",
     None, "a0(2) = 0 and a1(2) = 1 (h45_exact.py: mutant_values)"),
    ("value_a1_at_two", C, "theorem a1_two : a1 2 = 1 := by", "theorem a1_two : a1 2 = 2 := by", "fail", None,
     "a1(2) = 1 (h45_exact.py: mutant_values, values_at_2)"),
    ("value_a2_at_two", C, "theorem a2_two : a2 2 = 2 := by", "theorem a2_two : a2 2 = 3 := by", "fail", None,
     "a2(2) = 2 (h45_exact.py: mutant_values, values_at_2)"),
]


DECL = re.compile(r"(?:(?:private|protected|noncomputable)\s+)*(?:theorem|def|lemma|abbrev|instance)\s+([^\s:({\[]+)")
UNNAMED = re.compile(r"instance\s*:\s*(.+?)\s*:=")
ERROR = re.compile(r":(\d+):(\d+): error(?:\([^)\n]*\))?: ([^\n]*)")


def declarations(lines):
    """(first line, name) of every declaration, 1-based and in order. The first line is that of the attributes
    and of the docstring when the declaration has them."""
    out = []
    for i, line in enumerate(lines):
        m = DECL.match(line)
        u = None if m else UNNAMED.match(line)
        if not m and not u:
            continue
        start = i
        while start > 0 and lines[start - 1].startswith("@["):
            start -= 1
        if start > 0 and lines[start - 1].rstrip().endswith("-/"):
            j = start - 1
            while j > 0 and not lines[j].lstrip().startswith("/-"):
                j -= 1
            if lines[j].lstrip().startswith("/--"):
                start = j
        out.append((start + 1, m.group(1) if m else "instance : " + u.group(1)))
    return out


def decl_at(lines, lineno):
    """Name of the declaration that holds the 1-based line number (None above the first one)."""
    name = None
    for start, n in declarations(lines):
        if start > lineno:
            break
        name = n
    return name


def errors(out):
    """(line, column, message) of every error that Lean printed, in the order of the file."""
    return sorted((int(m.group(1)), int(m.group(2)), m.group(3)) for m in ERROR.finditer(out))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--package", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--only", help="one id, or several separated by commas: a trial, not the run of the report")
    ap.add_argument("--plan", action="store_true", help="check that every replacement applies, compile nothing")
    a = ap.parse_args()
    package = pathlib.Path(a.package).resolve()
    src = package / NS
    wrap = shlex.split(os.environ.get("LEAN_WRAP", ""))
    env = dict(os.environ)
    if not a.plan:
        env["LEAN_PATH"] = subprocess.run(["lake", "env", "printenv", "LEAN_PATH"], cwd=package,
                                          capture_output=True, text=True, check=True).stdout.strip()
    bad, rows = 0, []
    script_sha = hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest()
    work = pathlib.Path(tempfile.mkdtemp(prefix="mutants_h45_"))
    for mid, module, old, new, expected, where, why in MUTANTS:
        if a.only and mid not in a.only.split(","):
            continue
        raw = (src / f"{module}.lean").read_bytes()
        text = raw.decode("utf-8")
        if old is None:
            mutated, mline = text, None
        else:
            n = text.count(old)
            if n != 1 or old == new:
                print(f"{mid}: the text to replace occurs {n} times, or the replacement changes nothing", file=sys.stderr)
                bad += 1
                continue
            mutated = text.replace(old, new)
            mline = text[: text.index(old)].count("\n") + 1
        lines = mutated.split("\n")
        changed = decl_at(lines, mline) if mline else None
        row = {"id": mid, "module": module, "source_sha256": hashlib.sha256(raw).hexdigest(),
               "script_sha256": script_sha,
               "expected": expected, "why": why, "mutated_declaration": changed,
               "expected_declaration": (where or changed) if expected == "fail" else None}
        if a.plan:
            rows.append(row)
            print(json.dumps(row, ensure_ascii=False), flush=True)
            continue
        f = work / f"{mid}__{module}.lean"
        f.write_text(mutated, encoding="utf-8")
        t0 = time.time()
        r = subprocess.run(wrap + ["lean", str(f)], cwd=package, env=env, capture_output=True, text=True)
        out = r.stdout + r.stderr
        errs = errors(out)
        row.update(rc=r.returncode, seconds=round(time.time() - t0, 1), errors=len(errs),
                   lines_with_error=sum(1 for line in out.splitlines() if "error" in line.lower()),
                   first_error_line=errs[0][0] if errs else None,
                   first_error=errs[0][2][:160] if errs else None,
                   first_error_declaration=decl_at(lines, errs[0][0]) if errs else None,
                   error_declarations=list(dict.fromkeys(decl_at(lines, e[0]) for e in errs)))
        if expected == "ok":
            ok = r.returncode == 0 and not errs
        else:
            ok = r.returncode != 0 and bool(errs) and row["first_error_declaration"] == row["expected_declaration"]
        row["as_expected"] = ok
        bad += 0 if ok else 1
        rows.append(row)
        print(json.dumps(row, ensure_ascii=False), flush=True)
    with open(a.out, "w", encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"mutants: {len(rows)} listed, {bad} not as expected", file=sys.stderr)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
