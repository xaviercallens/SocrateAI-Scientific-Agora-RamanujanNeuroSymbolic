# Delta Verification Report (`3a4377e` + uncommitted corrections)

Model: Google Gemini Carbon (High)
Date: 2026-12-26
Base commit: `3a4377e228c504beeede5e96cfe749ef4bed0379`
Delta reviewed: `/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/delta.patch` and `/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/after/`

## Verdict

`FAIL` — All mathematical, count, workflow-directory, and report-attribution corrections succeed (both proof additions in `after/docs/elenchus/autoresearch/deep/H61.md` are mathematically sound and complete, all 24 exact Laurent/power-series pairs modulo $x^{150}$ pass, all 14 headers in `Niemeier/Audit.lean` sum to 169 and match `AXIOMS.txt`, `.github/workflows/lean_niemeier.yml` runs `test_check_axioms.py` from `dualscale/lean-niemeier`, and both specific `REPORT.md` cases on primed names and non-`Audit.lean` build-log entries are now rejected). However, the new `check_axioms.py` still passes (`rc=0`) on **6 of 14** invalid/corrupted `#print axioms` outputs (including a non-standard axiom after a premature `]` on the same line, empty `depends on axioms: []` lists, blank comma slots `[propext, , ...]`, and mid-entry truncations that directly refute its docstring and `DISCOVERIES.md` `(ix.2)` claims), and **all 14/14 controls** in `test_check_axioms.py` pass (`rc=0`) on a mutant `check_axioms.py` that disables `STANDARD` checking for every custom `axiom` except `sorryAx`.

---

## Findings

1. **`ERROR` — Unanchored end of `ENTRY` ignores non-standard axioms after a premature closing bracket `]` on the same line (`B06`).**
   - **File & line (`after/`)**: `after/dualscale/lean-niemeier/check_axioms.py:40-44` (and claims in `after/docs/elenchus/autoresearch/DISCOVERIES.md:298`, `after/dualscale/lean-niemeier/README.md:525-526`).
   - **Command & exit code**:
     ```sh
     python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/after/dualscale/lean-niemeier/check_axioms.py \
       /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/out/raw/step1_inputs/bad06_trailing_custom_axiom_after_bracket.out \
       /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/after/dualscale/lean-niemeier/AXIOMS.txt
     ```
     Exit code: `0` (`0.095s`). Output (`out/raw/step1_attack_check_axioms.txt`):
     `PASS: 169 entries, identical to the ledger; 168 with no axiom other than propext, Classical.choice, Quot.sound; 1 with no axiom`
   - **Why**: `ENTRY` stops matching at the first `]` (or immediately after `does not depend on any axioms`) without requiring end-of-line whitespace `(?=[ \t]*(?:\n|$))`. On `'DualScale.Niemeier.representationNumber_two_mul' depends on axioms: [propext, Classical.choice, Quot.sound], myCustomAxiom]`, `, myCustomAxiom]` is silently ignored and `unread_markers` remains `0`.
   - **What to change**: Append `[ \t]*(?=\n|$)` to `ENTRY`, and verify that every axiom token matches a valid Lean identifier pattern (no stray `[` or whitespace).

2. **`ERROR` — Empty axiom lists `depends on axioms: []` (`B01`, `B02`) and blank comma-separated slots `[propext, , Classical.choice, Quot.sound]` (`B03`) pass with `rc=0`.**
   - **File & line (`after/`)**: `after/dualscale/lean-niemeier/check_axioms.py:43,58-61`.
   - **Commands & exit codes**:
     - `B01` (`rc=0`, `0.104s`):
       ```sh
       python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/after/dualscale/lean-niemeier/check_axioms.py \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/out/raw/step1_inputs/bad01_empty_brackets_audit.out \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/after/dualscale/lean-niemeier/AXIOMS.txt
       ```
     - `B02` (`rc=0`, `0.092s`):
       ```sh
       python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/after/dualscale/lean-niemeier/check_axioms.py \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/out/raw/step1_inputs/bad02_empty_brackets_other_file.log \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/after/dualscale/lean-niemeier/AXIOMS.txt
       ```
     - `B03` (`rc=0`, `0.092s`):
       ```sh
       python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/after/dualscale/lean-niemeier/check_axioms.py \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/out/raw/step1_inputs/bad03_blank_comma_slot.out \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/after/dualscale/lean-niemeier/AXIOMS.txt
       ```
     All three print `PASS: 169 entries, identical to the ledger; ...` (`out/raw/step1_attack_check_axioms.txt`).
   - **Why**: Lean 4 never prints `depends on axioms: []` (0 axioms is always `does not depend on any axioms`) and never prints empty comma slots `[a, , b]`, yet line 61 (`tuple(a.strip() for a in match.group("axioms").split(",") if a.strip())`) silently discards empty fields and collapses `depends on axioms: []` to `()`, conflating it with `does not depend on any axioms`.
   - **What to change**: Split `raw_items = [a.strip() for a in match.group("axioms").split(",")]` without `if a.strip()`, and record a parse/format failure whenever `not raw_items` or `any(not item for item in raw_items)`.

3. **`ERROR` — Mid-entry truncations (`B04`, `B05`) pass silently with `rc=0`, refuting the docstring and `DISCOVERIES.md` / `README.md` claims.**
   - **File & line (`after/`)**: `after/dualscale/lean-niemeier/check_axioms.py:14-15,45,66-68`, `after/docs/elenchus/autoresearch/DISCOVERIES.md:298`, and `after/dualscale/lean-niemeier/README.md:525-526`.
   - **Commands & exit codes**:
     - `B04` (`rc=0`, `0.089s`, appended `'DualScale.Niemeier.LevelTwo.cut_entry' depends on axioms`):
       ```sh
       python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/after/dualscale/lean-niemeier/check_axioms.py \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/out/raw/step1_inputs/bad04_cut_in_middle_depends_no_colon.out \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/after/dualscale/lean-niemeier/AXIOMS.txt
       ```
     - `B05` (`rc=0`, `0.092s`, appended `'DualScale.Niemeier.LevelTwo.cut_entry' does not depend on any axiom`):
       ```sh
       python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/after/dualscale/lean-niemeier/check_axioms.py \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/out/raw/step1_inputs/bad05_cut_in_middle_does_not_depend.out \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/after/dualscale/lean-niemeier/AXIOMS.txt
       ```
   - **Why**: `check_axioms.py:14-15` states that the check fails if *`a place of the output or of the ledger says "depends on axioms" or "does not depend on any axioms" and could not be read as an entry (nothing is skipped silently)`* (and `DISCOVERIES.md:298` claims *"The script now refuses anything that announces axioms and that it cannot read"*), but `MARKER` at line 45 requires `depends on axioms:` (with colon) or the full 30-character string `does not depend on any axioms`. Thus `B04` literally says `"depends on axioms"` and is skipped silently (`rc=0`), as is any truncated `'...'` line in `audit.out`.
   - **What to change**: Broaden `MARKER` (e.g. `r"depends on axiom|does not depend on"` or, in direct `audit.out` mode where `e.file is None`, reject any non-empty non-comment line outside matched `ENTRY` spans) and align the docstring/`DISCOVERIES.md`/`README.md` wording with the exact rule enforced.

4. **`GAP` — `test_check_axioms.py` passes `14/14` (`rc=0`) when `STANDARD` custom-axiom enforcement is disabled for every axiom except `sorryAx` (`M1`).**
   - **File & line (`after/`)**: `after/dualscale/lean-niemeier/test_check_axioms.py:72-75`.
   - **Command & exit code**:
     ```sh
     python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/out/raw/step2_mut1_allow_custom_axioms/test_check_axioms.py -v
     ```
     Exit code: `0` (`Ran 14 tests ... OK`; generated and run by `out/scripts/step2_audit_test_controls.py`, logged in `out/raw/step2_audit_test_controls.txt` §3).
   - **Why**: `test_custom_axiom_in_an_entry_printed_on_several_lines` is the only control among the 14 that uses a custom axiom (`myAxiom`) instead of `sorryAx`. Because it mutates `self.clean` without adding `myAxiom` to `ledger` and only asserts `"myAxiom" in text`, mutating `check_axioms.py:101` from `a not in STANDARD` to `a == "sorryAx"` still rejects via the ledger-inequality message `audit says [propext, myAxiom, Quot.sound]`, which contains `"myAxiom"`.
   - **What to change**: Assert `"non-standard axiom(s) myAxiom"` in `test_custom_axiom_in_an_entry_printed_on_several_lines`, and add a control where `myAxiom` appears in both `output` and `ledger` (or in another file of `build.log`, as in `B09`).

5. **`NIT` — `test_primed_name_with_sorry` is masked by the raw `"sorryAx"` substring check (`M2`), and `test_sorry_text_outside_any_entry` uses a non-Lean warning text.**
   - **File & line (`after/`)**: `after/dualscale/lean-niemeier/test_check_axioms.py:93-95,122-123`.
   - **Command & exit code**:
     ```sh
     python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/out/raw/step2_mut2_broken_prime_regex/test_check_axioms.py -v
     ```
     (`test_primed_name_with_sorry ... ok` even when `ENTRY` is reverted to `[^'\n]+`; `out/raw/step2_audit_test_controls.txt` §4–5.)
     And for Lean 4's actual warning string (`declaration uses 'sorry'` rather than `declaration uses sorryAx`):
     ```sh
     python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/after/dualscale/lean-niemeier/check_axioms.py \
       /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/out/raw/step2_real_lean_sorry_warning.out \
       /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/after/dualscale/lean-niemeier/AXIOMS.txt
     ```
     Exit code: `0` (`PASS: 169 entries...`).
   - **What to change**: In `test_primed_name_with_sorry`, assert `"Some.Name.with_prime': non-standard axiom(s) sorryAx"` instead of `"sorryAx"`. In `check_axioms.py:105` (or `test_sorry_text_outside_any_entry`), also reject `"declaration uses 'sorry'"` or avoid formatting the synthetic `sorryAx` test string as a fake Lean compiler warning.

6. **`NIT` — Minor overstatement in `README.md` on CI `grep sorry` coverage and narrowed description of old hole (1) as `"ends with a prime"`.**
   - **File & line (`after/`)**: `after/dualscale/lean-niemeier/README.md:520,523-525`, `after/docs/elenchus/autoresearch/DISCOVERIES.md:298`, and `after/dualscale/lean-niemeier/check_axioms.py:26`.
   - **Command**: Confirmed by `B09` in `out/scripts/step1_attack_check_axioms.py` (`myCustomAxiom` in another file of `build.log`, containing no `"sorry"` substring) and inspection of `3a4377e` `check_axioms.py:27` (`'(?P<name>[^'\n]+)' `).
   - **Why**: `README.md:523-525` says that when another file printed `#print axioms` in `build.log`, *"in CI the separate step that searches the build log for 'sorry' covered that case"*; `grep -n -i "sorry"` covered only `sorryAx`, not other non-standard axioms (`Lean.ofReduceBool`/`Lean.trustCompiler` from `native_decide` or custom `axiom`s). Also, `DISCOVERIES.md:298`, `README.md:520`, and `check_axioms.py:26` state old `check_axioms.py` failed on names that *end* with a prime, whereas `[^'\n]+` failed on any name *containing* a prime anywhere (`REPORT.md:112`); the new regex `[^\n]+?` fixes primes in all positions.
   - **What to change**: In `README.md:524`, write `"covered the sorryAx case (not other non-standard axioms)"`; in `DISCOVERIES.md:298`, `README.md:520`, and `check_axioms.py:26`, write `"contains (or ends with) a prime"`.

---

## Step 1: `check_axioms.py` Adversarial & Clean Input Testing

- **Command run**:
  ```sh
  taskset -c 2,3 nice -n 19 python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/out/scripts/step1_attack_check_axioms.py
  ```
  - **Exit code**: `1` (harness exits non-zero because 6 of 14 bad inputs passed `check_axioms.py` with `rc=0`).
  - **Time**: ~1.75 s total (`0.085s`–`0.104s` per `check_axioms.py` subprocess).
  - **Raw outputs**: `out/raw/step1_attack_check_axioms.txt` and generated inputs in `out/raw/step1_inputs/`.

### Summary of Step 1 Results

- **Bad inputs that wrongly passed (`rc=0`)**: **6 / 14** (`B01`–`B06`, exact commands and outputs quoted below and in Findings 1–3).
- **Bad inputs properly rejected (`rc=1`)**: **8 / 14** (`B07`–`B14`, covering missing closing `]`, `sorryAx` in a primed entry of another file in `build.log`, multi-line `myCustomAxiom` in a guillemet entry of another file in `build.log`, duplicated entry, 1-removed/1-added entry with count 169 preserved, `does not depend on any axioms` for a 3-axiom ledger name, Unicode+quote+dot+guillemet+prime name with `[myCustomAxiom]`, and permuted axiom order).
- **Good (clean) inputs that failed**: **0 / 5** (`C01`–`C05` all passed with `rc=0`, covering CRLF `\r\n` in both files, 10 entries wrapped over 3–5 lines, added names with primes/double-primes/Unicode `τ_φ`/guillemets with internal quote and trailing dot, mixed-prefix `build.log` with non-`Audit.lean` standard entries, and `build_local.py` header/footer output).

Verbatim excerpt from `out/raw/step1_attack_check_axioms.txt`:
```text
Summary: 13/19 matched sound expectation; 6 mismatch(es).
  MISMATCH: B01 (BAD): expected REJECT (rc!=0), observed PASS (rc=0) -- Empty axiom list `depends on axioms: []` replacing `does not depend on any axioms` in audit.out
  MISMATCH: B02 (BAD): expected REJECT (rc!=0), observed PASS (rc=0) -- Empty axiom list `depends on axioms: []` in an entry of another file in build.log
  MISMATCH: B03 (BAD): expected REJECT (rc!=0), observed PASS (rc=0) -- Blanked comma slot `[propext, , Classical.choice, Quot.sound]` in first entry
  MISMATCH: B04 (BAD): expected REJECT (rc!=0), observed PASS (rc=0) -- Entry cut in the middle at `'DualScale.Niemeier.LevelTwo.cut_entry' depends on axioms` (no colon)
  MISMATCH: B05 (BAD): expected REJECT (rc!=0), observed PASS (rc=0) -- Entry cut in the middle at `'DualScale.Niemeier.LevelTwo.cut_entry' does not depend on any axiom`
  MISMATCH: B06 (BAD): expected REJECT (rc!=0), observed PASS (rc=0) -- Premature closing bracket with trailing custom axiom `[propext, Classical.choice, Quot.sound], myCustomAxiom]`
```

### Table of Altered and Clean Inputs

| ID | Category | Input File (`out/raw/step1_inputs/`) | What Was Altered / Tested | Expected | Observed (`check_axioms.py` stdout & rc) | Match? |
|---|---|---|---|---|---|---|
| `B01` | BAD | `bad01_empty_brackets_audit.out` | `'...row_components' depends on axioms: []` replacing `does not depend on any axioms` in `audit.out` | REJECT (`rc!=0`) | `PASS: 169 entries, identical to the ledger...` (`rc=0`, `0.104s`) | **NO** |
| `B02` | BAD | `bad02_empty_brackets_other_file.log` | `info: ././Niemeier/LevelTwoTrace.lean:680:0: '...helper' depends on axioms: []` in `build.log` | REJECT (`rc!=0`) | `PASS: 169 entries, identical to the ledger...` (`rc=0`, `0.092s`) | **NO** |
| `B03` | BAD | `bad03_blank_comma_slot.out` | Blank comma slot `[propext, , Classical.choice, Quot.sound]` in first entry | REJECT (`rc!=0`) | `PASS: 169 entries, identical to the ledger...` (`rc=0`, `0.092s`) | **NO** |
| `B04` | BAD | `bad04_cut_in_middle_depends_no_colon.out` | Appended truncated entry `'DualScale.Niemeier.LevelTwo.cut_entry' depends on axioms` (no `:`) | REJECT (`rc!=0`) | `PASS: 169 entries, identical to the ledger...` (`rc=0`, `0.089s`) | **NO** |
| `B05` | BAD | `bad05_cut_in_middle_does_not_depend.out` | Appended truncated entry `'DualScale.Niemeier.LevelTwo.cut_entry' does not depend on any axiom` | REJECT (`rc!=0`) | `PASS: 169 entries, identical to the ledger...` (`rc=0`, `0.092s`) | **NO** |
| `B06` | BAD | `bad06_trailing_custom_axiom_after_bracket.out` | Premature `]` + custom axiom `[propext, Classical.choice, Quot.sound], myCustomAxiom]` | REJECT (`rc!=0`) | `PASS: 169 entries, identical to the ledger...` (`rc=0`, `0.095s`) | **NO** |
| `B07` | BAD | `bad07_missing_closing_bracket.out` | Missing closing bracket `]` on final entry | REJECT (`rc!=0`) | `FAIL: 2 problem(s)` (`rc=1`, `0.089s`) | YES |
| `B08` | BAD | `bad08_sorry_other_file_buildlog.log` | `sorryAx` in primed entry `'DualScale.Niemeier.LevelTwo.bad_lemma''` of another file in `build.log` | REJECT (`rc!=0`) | `FAIL: 1 problem(s)` (`rc=1`, `0.088s`) | YES |
| `B09` | BAD | `bad09_custom_axiom_other_file_buildlog.log` | `myCustomAxiom` wrapped over 3 lines in guillemet entry `'...«bad.lemma»'` of another file in `build.log` | REJECT (`rc!=0`) | `FAIL: 1 problem(s)` (`rc=1`, `0.096s`) | YES |
| `B10` | BAD | `bad10_duplicated_entry.out` | Duplicated entry (`representationNumber_two_mul` printed twice) | REJECT (`rc!=0`) | `FAIL: 1 problem(s)` (`rc=1`, `0.088s`) | YES |
| `B11` | BAD | `bad11_removed_one_added_one.out` | Final entry removed and `'...replacement_thm'` added (count stays 169) | REJECT (`rc!=0`) | `FAIL: 2 problem(s)` (`rc=1`, `0.093s`) | YES |
| `B12` | BAD | `bad12_no_axioms_for_ledger_with_axioms.out` | Output says `does not depend on any axioms` for `representationNumber_two_mul` (3 axioms in ledger) | REJECT (`rc!=0`) | `FAIL: 1 problem(s)` (`rc=1`, `0.088s`) | YES |
| `B13` | BAD | `bad13_primed_guillemet_quote_custom_axiom.out` | Appended `'DualScale.Niemeier.«τ's_thm.»''` (Unicode, quote, dot, guillemets, prime) with `[myCustomAxiom]` | REJECT (`rc!=0`) | `FAIL: 2 problem(s)` (`rc=1`, `0.087s`) | YES |
| `B14` | BAD | `bad14_axiom_order_changed.out` | Permuted axiom list `[Classical.choice, propext, Quot.sound]` vs ledger `[propext, Classical.choice, Quot.sound]` | REJECT (`rc!=0`) | `FAIL: 1 problem(s)` (`rc=1`, `0.100s`) | YES |
| `C01` | CLEAN | `clean01_crlf.out` (+ `clean01_crlf.ledger`) | CRLF (`\r\n`) line endings in both output and ledger | ACCEPT (`rc=0`) | `PASS: 169 entries...` (`rc=0`, `0.087s`) | YES |
| `C02` | CLEAN | `clean02_wrapped_multiline.out` | 10 entries wrapped over 3–5 lines (newlines after `:` and inside `[...]`) vs `AXIOMS.txt` | ACCEPT (`rc=0`) | `PASS: 169 entries...` (`rc=0`, `0.095s`) | YES |
| `C03` | CLEAN | `clean03_special_names.out` (+ `.ledger`) | 4 added entries (prime, double prime + Unicode `τ_φ`, guillemets with quote/space, guillemets with trailing dot) in both files | ACCEPT (`rc=0`) | `PASS: 173 entries...` (`rc=0`, `0.096s`) | YES |
| `C04` | CLEAN | `clean04_buildlog_mixed_prefixes.log` | Build log with mixed Lake `info:` prefixes + standard-axiom primed/Unicode/guillemet/wrapped entries from other files | ACCEPT (`rc=0`) | `PASS: 169 entries...` (`rc=0`, `0.087s`) | YES |
| `C05` | CLEAN | `clean05_build_local_format.out` | `build_local.py` format (`=== Niemeier.Audit` header and `built 2/2` footer) vs `AXIOMS.txt` | ACCEPT (`rc=0`) | `PASS: 169 entries...` (`rc=0`, `0.085s`) | YES |

---

## Step 2: `test_check_axioms.py` Control Audit (New vs. Old Script)

- **Command run**:
  ```sh
  taskset -c 2,3 nice -n 19 python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/out/scripts/step2_audit_test_controls.py
  ```
  - **Exit code**: `1` (harness exits non-zero because mutant `M1` survived all 14 controls and mutant `M2` passed `test_primed_name_with_sorry`).
  - **Time**: ~5.8 s total across 4 full `unittest` runs + 1 direct warning check.
  - **Raw output**: `out/raw/step2_audit_test_controls.txt` (with scratch copies in `out/raw/step2_new/`, `out/raw/step2_old/`, `out/raw/step2_mut1_allow_custom_axioms/`, `out/raw/step2_mut2_broken_prime_regex/`).

### What Each Sub-Run Showed

1. **Against the new `check_axioms.py` (`out/raw/step2_new/`)**:
   - Command: `python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/out/raw/step2_new/test_check_axioms.py -v`
   - Exit code: `0` (`1.502s` wall, `Ran 14 tests in 1.284s ... OK`).
2. **Against the old `check_axioms.py` at `3a4377e` (`out/raw/step2_old/`)**:
   - Command: `python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/out/raw/step2_old/test_check_axioms.py -v`
   - Exit code: `1` (`1.375s` wall, `Ran 14 tests ... FAILED (failures=6)`).
   - **Both controls for the two earlier findings failed on `3a4377e` as required**:
     - `FAIL: test_primed_name_with_sorry` (`AssertionError: 0 != 1 : PASS: 169 entries, identical to the ledger...`)
     - `FAIL: test_build_log_where_another_file_prints_sorry` (`AssertionError: 0 != 1 : PASS: 169 entries, identical to the ledger...`)
   - The other 4 newly added controls (`test_entry_that_cannot_be_read_is_not_skipped`, `test_primed_name_in_both_files_passes`, `test_primed_name_not_in_the_ledger`, `test_sorry_text_outside_any_entry`) also failed on `3a4377e`, while the original 8 controls passed.
3. **Does each control test what its name says? Is there a control that cannot fail?**
   - **No control is an unconditional Python tautology**: every one of the 14 controls executes `check_axioms.py` in a subprocess and asserts both return code (`0` on 3 positive tests, `1` on 11 negative tests) and an output substring, so a constant-`0` or constant-`1` script fails 11 or 14 controls respectively.
   - **However, two controls fail to isolate what their names say** (Findings 4 and 5):
     - `test_custom_axiom_in_an_entry_printed_on_several_lines` (`lines 72-75`): mutating `check_axioms.py:101` to `extra = [a for a in entry.axioms if a == "sorryAx"]` (`M1`, allowing **every** custom `axiom` in Lean!) yields `Ran 14 tests ... OK` (`rc=0`), because the control leaves `AXIOMS.txt` unchanged and only asserts `"myAxiom" in text` (matched by the ledger-diff output).
     - `test_primed_name_with_sorry` (`lines 93-95`): reverting `ENTRY` to `[^'\n]+` with `unread_markers` returning `0` (`M2`) still gives `test_primed_name_with_sorry ... ok` because line 105 (`if "sorryAx" in output`) triggers on the raw `"sorryAx"` substring (`test_primed_name_not_in_the_ledger` and `test_primed_name_in_both_files_passes` do fail on `M2`).
     - In addition, `test_sorry_text_outside_any_entry` (`lines 122-123`) tests `"warning: declaration uses sorryAx\n"`, whereas Lean 4 emits `"warning: ... declaration uses 'sorry'"` (which `check_axioms.py` passes with `rc=0`, `0.094s`).

---

## Step 3: `deep/H61.md` Mathematical Proof & Exact Vanishing Verification

- **Mathematical referee check of the two edits in `after/docs/elenchus/autoresearch/deep/H61.md`**:
  1. **Step 3 (`line 57`, negative powers of $D(u)$)**: **Correct and complete.** In $B = A[[u]] = \mathbb{Z}[[x]][[u]]$, the $A$-algebra endomorphism $\sigma : u \mapsto v = -u/D(u) \in uB$ satisfies $\sigma(x^a u^b B) \subseteq x^a u^b B$, so it is continuous for the $(x, u)$-, $x$-, and $u$-adic topologies on $B$. It therefore commutes with the outer $u$-adic sum over $k \ge 0$ and the inner $x$-adic bilateral sum over $j \in \mathbb{Z}$, maps $D(u) = 1 - \sum_{m \ge 1} y_m u^m \in 1 + uB$ to $D(v) = 1 - \sum_{m \ge 1} y_m v^m \in 1 + uB$, and — because any ring homomorphism maps the inverse of a unit to the inverse of its image ($\sigma(D(u))\sigma(D(u)^{-1}) = \sigma(1) = 1$) — satisfies $\sigma((-D(u))^j) = (-D(v))^j$ for every $j \in \mathbb{Z}$, negative $j$ included. Thus $\sigma(G(D(u), u)) = G(D(v), v) = 0$, and uniqueness in $1 + uB$ (Proposition 3) yields $D(v) = 1/D(u)$.
  2. **Section 6 (`line 69`, "Zeros" in the Laurent series ring $\mathbb{Z}((x))$ for $n + j + 1 \le 0$)**: **Correct and complete.** Putting $m = -(n + j + 1) \ge 0$ and $a_k = x^{k(k-1)/2}/(x;x)_k \in A \subset \mathbb{Z}((x))$, the $k$-th summand $(-1)^k a_k x^{ik}$ of $S(x^i)$ has $x$-order $k(k-1)/2 + ik \to +\infty$ as $k \to \infty$ for every $i \in \mathbb{Z}$, so $S(x^i)$ converges in the $x$-adically complete ring $\mathbb{Z}((x))$; for $i = -m$, $k(k-1)/2 - mk = k(k - 2m - 1)/2 < 0 \iff 1 \le k \le 2m$ (empty for $m = 0$, exact for all $m \ge 1$). From $a_k(1 - x^k) = a_{k-1}x^{k-1}$ ($k \ge 1$), term-by-term subtraction in $\mathbb{Z}((x))$ gives $S(x^i) - S(x^{i+1}) = -x^i S(x^{i+1})$, hence $S(x^i) = (1 - x^i)S(x^{i+1})$ and $S(x^{-m}) = (x^{-m}; x)_{m+1} S(x) = 0$ in $\mathbb{Z}((x))$ via the $i = 0$ factor $1 - x^0 = 0$. Multiplying by $x^{j(j+1)}$ shifts the $k$-th term's $x$-order to $j(j+1) + (n + j + 1)k + k(k-1)/2 = e(j, k) + nk \ge 0$, so every term lies in the closed subring $A = \mathbb{Z}[[x]] \subset \mathbb{Z}((x))$ with the induced $x$-adic subspace topology, proving $\sum_{k \ge 0} (-1)^k x^{e(j,k)+nk}/(x;x)_k = 0 \in A$.
- **Independent exact computation**:
  - **Command**:
    ```sh
    taskset -c 2,3 nice -n 19 python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/out/scripts/step3_h61_vanishing_check.py
    ```
  - **Exit code**: `0` (`0.305s`; raw output in `out/raw/step3_h61_vanishing_check.txt`).
  - **What was checked**: Using pure Python `int` arithmetic (no producer code) in $\mathbb{Z}((x)) / x^{150}$ (retaining negative powers down to $x^{-36}$) and $A / x^{150}$:
    - Confirmed for $m \in \{0, 1, 2, 3, 4, 5, 8\}$ that negative-order terms in $S(x^{-m})$ occur at precisely $k \in \{1, \dots, 2m\}$, that $S(x^i) = (1 - x^i)S(x^{i+1})$ for all $-8 \le i \le 4$, and that $S(x^{-m}) = 0 \pmod{x^{150}}$ identically (including all negative Laurent powers).
    - Tested **24 pairs $(n, j)$** (`14` with $n + j + 1 \le 0$ and `10` with $n + j + 1 > 0$): all 14 with $n + j + 1 \le 0$ vanished modulo $x^{150}$, and all 10 with $n + j + 1 > 0$ were non-zero with leading term $1 \cdot x^{j(j+1)}$ and matched $x^{j(j+1)}(x^{n+j+1}; x)_\infty \pmod{x^{150}}$.

Verbatim excerpt from `out/raw/step3_h61_vanishing_check.txt`:
```text
  m=0 (i= 0): S(x^0) == 0 mod x^150 [OK]; negative-order k indices = [] (count=0, min_exp=0)
  m=1 (i=-1): S(x^-1) == 0 mod x^150 [OK]; negative-order k indices = [1, 2] (count=2, min_exp=-1)
  m=4 (i=-4): S(x^-4) == 0 mod x^150 [OK]; negative-order k indices = [1, 2, 3, 4, 5, 6, 7, 8] (count=8, min_exp=-10)
  m=8 (i=-8): S(x^-8) == 0 mod x^150 [OK]; negative-order k indices = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16] (count=16, min_exp=-36)
...
  (n= 1, j= -2) | n+j+1=  0 <= 0 | terms summed=18 | vanishes mod x^150: True
  (n= 5, j=-14) | n+j+1= -8 <= 0 | terms summed=19 | vanishes mod x^150: True
  (n= 1, j= -1) | n+j+1=  1 >  0 | terms summed=17 | NON-ZERO (lead=1*x^0), matches x^0*(x^1;x)_inf: True
  (n= 3, j= -3) | n+j+1=  1 >  0 | terms summed=17 | NON-ZERO (lead=1*x^6), matches x^6*(x^1;x)_inf: True
Completed in 0.305s; failures=0
```

---

## Step 4: Counts, Wording, `DISCOVERIES.md` Addendum `(ix)`, and Workflow

- **Command run**:
  ```sh
  taskset -c 2,3 nice -n 19 python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta/out/scripts/step4_counts_and_wording.py
  ```
  - **Exit code**: `0` (`<0.2s`; raw output in `out/raw/step4_counts_and_wording.txt`).

### Verification Results Across All Files in `after/`

1. **`after/dualscale/lean-niemeier/Niemeier/Audit.lean` (all 14 section headers)**:
   - Every header count matches the exact number of `#print axioms` lines under it (`out/raw/step4_counts_and_wording.txt` §1):
     `Bridge.lean` (`10`), `Rootful.lean` (`9`), `Frustrated.lean` (`8`), `Ramanujan.lean` (`12`), `Shells.lean` (`15`), `Hecke.lean` (`6`), `Zeros.lean` (`7`), `Complete.lean` (`8`), `Congruences.lean` (`19`, updated at line `126` from `17`), `RealZeros.lean` (`11`), `ComplexZero.lean` (`14`, updated at line `162` from `11`), `RootSystems.lean` (`10`), `RealZeroIntervals.lean` (`21`), `LevelTwoTrace.lean` (`19`).
   - Sum = `169` unique names, matching `after/dualscale/lean-niemeier/AXIOMS.txt` in exact order.
2. **Wording & formatting edits in `deep/H65.md`, `deep/H61.md`, `deep/H62.md`, `dualscale/lean-niemeier/README.md`, and `DISCOVERIES.md` `(vii)`–`(viii)`**:
   - `after/docs/elenchus/autoresearch/deep/H61.md:82,96` (`7 theorems and 1 lemma (two_mul_choose_two)`), `after/docs/elenchus/autoresearch/deep/H65.md:71,84` (`26 theorems and 2 lemmas (s_ne_zero, mul_one_sub_lt)`), and `after/docs/elenchus/autoresearch/DISCOVERIES.md:264,267,271` match the exact Lean declaration counts (`out/raw/step4_counts_and_wording.txt` §2).
   - `after/docs/elenchus/autoresearch/deep/H62.md:9` and `after/docs/elenchus/autoresearch/DISCOVERIES.md:204` wrap `[x^n](Q/R)`-style formulas in backticks (fixing Markdown `[text](url)` link misparsing without altering any mathematical symbol).
   - `after/dualscale/lean-niemeier/README.md:285` changes `"for the real zero"` to `"that contains a real zero"`; no false uniqueness phrasing remains in `after/`.
   - `after/dualscale/lean-niemeier/README.md:519-529` contains the overstated claims about `check_axioms.py` and CI `grep sorry` recorded in Findings 3 and 6.
3. **Addendum `(ix)` in `after/docs/elenchus/autoresearch/DISCOVERIES.md:283-310` vs. prior `REPORT.md` and prior `raw/`**:
   - **Descriptions of our prior report and runs (`lines 289, 291, 292, 300, 302`)**: **100% accurate.**
     - `line 289`: Verdict `PASS WITH NOTES`, `8 findings (2 errors in check_axioms.py, 1 gap in H61.md, 5 remarks on counts and wording)`, Run 1 cut at 40m0s before writing `REPORT.md` (`run1_times.txt`: `14:12:11Z`–`14:52:18Z`, `agy rc=3`; `stderr_run1.txt`; `REPORT_run1_skeleton.md`), Run 2 writing `REPORT.md` (`run2_times.txt`: `14:55:17Z`–`15:32:27Z`, `agy rc=0`), per-hypothesis verdicts (`H61, H65, H71` confirmed with remarks; `H62, H76` confirmed; `H61, H76` rated `weaker`) all match `REPORT.md` verbatim.
     - `line 291–292`: AMCP request ID `amcp-c1a0b98224104aed` matches `/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-out/amcp/publish_request.out`; 19-piece static scan matches `gateway_audit/chunks.out` (`19` pieces, `forbidden_tokens: []`) and `gateway_audit/controls.out`.
     - `line 300`: Axiom lists reported for the three lemmas match our Run 1 raw outputs verbatim (`raw/axioms_H61.txt:2`: `two_mul_choose_two` -> `[propext, Classical.choice, Quot.sound]`; `raw/axioms_H65.txt:27`: `mul_one_sub_lt` -> `[propext, Classical.choice, Quot.sound]`; `raw/axioms_H65.txt:6`: `s_ne_zero` -> `[propext, Quot.sound]`).
     - `line 302`: `15` mutants written, `12` counted as rejected at the changed statement, and `3` `H65` mutants excluded by the verifier due to narrowed imports missing `NeZero 2` matches `REPORT.md:75-81` and `raw/mut_H65_{1,2,3}_run2.txt`.
   - **Descriptions of what `check_axioms.py` does (`line 298`)**: Refuted in part by Step 1 (`B01`–`B06`, Finding 3: `"The script now refuses anything that announces axioms and that it cannot read, and checks the axioms of every entry"` is false on `B04`, `B05`, `B06`), plus the minor `"ends with a prime"` narrowing (Finding 6).
4. **Workflow step in `after/.github/workflows/lean_niemeier.yml:45-46`**:
   - **Runs from the right directory (`dualscale/lean-niemeier`)**: `jobs.build.defaults.run.working-directory` is set to `dualscale/lean-niemeier` at line `40`, the new step (`lines 45-46`, `run: python3 test_check_axioms.py`) does not override `working-directory`, and `dualscale/lean-niemeier/test_check_axioms.py` resolves `AXIOMS.txt` and `check_axioms.py` via `Path(__file__).resolve().parent`.

---

## Not checked

- Live execution of Lean 4 or `lake` (prohibited by review rules; `Audit.lean` recompilation and the producer's full-import recompilation of the three `H65` mutants mentioned in `DISCOVERIES.md:301-302` were not re-run).
- Untracked files referenced in `DISCOVERIES.md` `(ix)`, `deep/H61.md`, `deep/H65.md`, and `check_axioms.py` that were **not** included in `after/` or `delta.patch`: `docs/elenchus/autoresearch/verification/round5/README.md`, `docs/elenchus/autoresearch/verification/round5/producer_checks/` (including `h61_zero_terms.py`), and `docs/elenchus/intuition/CANDIDATES.md` (`I01`–`I10`).
- External GitHub Actions run `51957673105`, live execution of the updated `.github/workflows/lean_niemeier.yml` on a GitHub runner, and the second swarm message-bus event `amcp-2220e5b4bd5f4cab` (no network access).

---

## Limits of this review

- Scope is restricted strictly to the uncommitted delta over commit `3a4377e` (`delta.patch` and the 10 files in `after/`).
- All checks used Python 3 standard library scripts only (`subprocess`, `re`, `unittest`, `pathlib`, exact arbitrary-precision `int` arithmetic), without invoking Lean or network resources.
