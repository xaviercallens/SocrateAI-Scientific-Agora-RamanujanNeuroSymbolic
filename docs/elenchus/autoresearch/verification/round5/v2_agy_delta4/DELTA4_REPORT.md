# Fourth-Look Verification Report (`DELTA4_REPORT.md`): `check_axioms.py` (v3 — Whitelist) and Controls

## Verdict

**`PASS WITH NOTES`** (`0 ERROR`, `1 GAP`, `4 NIT`)

Switching `check_axioms.py` from heuristic blacklist patterns to a full line-by-line whitelist — where every line of both files must be part of a `#print axioms` entry, an empty line, one of four `build_local.py` status lines, or (in the ledger only) a `#` comment, and build logs are no longer accepted — **closes the soundness holes of the first three versions**:

1. **Bad inputs (Step 1)**: **38/38** prior bad inputs from Looks 2 and 3 (`B01`–`B14`, `NB01`–`NB16`, `W01`–`W08`) are **refused (`rc=1`)**, including every Look-3 bypass (`NB01`–`NB06`, `NB16`, `W01`, `W02`, `W04`–`W08`). Across **20 new adversarial probes (`WB01`–`WB20`)**, **no kind-(a) input (output altered, real `AXIOMS.txt` used)** makes a non-standard axiom, missing entry, duplicated/reordered entry, changed entry, cut entry, build-log line, UTF-8 BOM, invalid UTF-8 byte sequence, or exotic line separator (`\x0b`, `\x0c`, `\x1c`–`\x1e`, `\x85`, `\u2028`, `\u2029`) pass. Only two non-entry boundary quirks in kind (a) (`WB11`: Unicode digits / nested brackets in `STATUS`; `WB12`: lone `\r` at EOF with no `\n`) and three ledger-tampered kind-(b) edge cases (`WB18`–`WB20`) exited `0` (all audited theorem entries and axioms remain verified; classified as `NIT`).
2. **Clean inputs & stream evidence (Step 2)**: Both real Lean outputs (`real_outputs/audit_direct_compile.out`, `real_outputs/audit_lake.out`), `evidence/lake_lean_audit_stdout.txt`, all CRLF combinations, all prime and guillemet theorem-name variants (including `NC05`, previously refused by v2), and single-module `build_local.py Niemeier.Audit` output **pass (`rc=0`)**. Two refusals on clean-probe variants are reported and analyzed (`CL01`: passing raw `AXIOMS.txt` directly as `output` fails closed on its 7 `#` header comments by deliberate rule 4; `CL10`: raw `build_local.py Niemeier.Audit` stdout when >=1 imported `Niemeier.*` module is stale fails closed with `a name is printed twice`). The `evidence/` files confirm that in the observed local `lake lean Niemeier/Audit.lean` run, Lake wrote all 48 job lines, 109 warnings, and 174 other-file `#print axioms` messages to `stderr` and only `Niemeier/Audit.lean`'s 169 entries to `stdout` (while not showing warnings emitted by `Audit.lean` itself, cold `Building` jobs, or the GitHub Actions hosted runner).
3. **Controls (Step 3)**: `python3 test_check_axioms.py` passes (`rc=0`, `15.532s`, `60 cases` / `34 altered copies`), catching all 9 Look-3 survivors (`NM01`–`NM09`) or retiring them with build-log removal. However, **10 of 11 newly written real-weakening copies (`WM01`–`WM10`) survive all 60 controls** (notably `WM05`, which ignores every non-entry `\r\n` line in CRLF outputs, and `WM03`, which allows leading spaces/tabs before entries because line 185 bundles leading space with `\u200b`), recorded as `GAP` (consistent with the script's own disclaimer at `test_check_axioms.py:12`).
4. **Wording (Step 4)**: Every sentence in `check_axioms.py`'s docstring and the two paragraphs in `after/docs/` accurately reflects v3's behavior, with three minor precision notes (`NIT`) documented below.

Model: Google Gemini Carbon (High)
Date: 2026-12-26
Reviewed files:
- `/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/after/dualscale/lean-niemeier/check_axioms.py`
- `/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/after/dualscale/lean-niemeier/test_check_axioms.py`
- `/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/after/dualscale/lean-niemeier/AXIOMS.txt`
- `/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/after/docs/README_lean_niemeier_paragraph.md`
- `/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/after/docs/DISCOVERIES_ix2_first_item.md`
- `/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/after/lean_niemeier.yml`
- `/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/real_outputs/audit_direct_compile.out` & `audit_lake.out`
- `/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/evidence/` (`lake_lean_audit_stdout.txt`, `lake_lean_audit_stderr.txt`, `lake_streams.py`, `lake_streams.txt`)

---

## Closure Status of the Six Findings from the Third Look (`DELTA3_REPORT.md`)

1. **DELTA3 Finding 1 (`ERROR` — permissive `NAME = r"'(?P<name>[^\n]+?)'"` swallowing cut entries, bare `\r`, and `[myCustomAxiom]` on the same line, `NB01`, `NB05`)**: **CLOSED.** `NAME = r"(?:«[^»\r\n]*»|[^«»\s\[\],])+"` (`check_axioms.py:68`) forbids whitespace (including `\r`, `\n`), square brackets, commas, and unmatched guillemets outside `«...»`. `NB01`, `NB05`, `WB01`, and `WB02` all exit `1`, guarded by `test_check_axioms.py:206-212,232`.
2. **DELTA3 Finding 2 (`ERROR` — `SORRY` missing line-wrapped `NB03`/`W04` and ANSI-colored `W05` `declaration uses 'sorry'` warnings, and never scanning the ledger `W08`)**: **CLOSED.** Every line of both files is now whitelisted (`check_axioms.py:91-114`), so `NB03`, `W04`, `W05`, and `W08` all fail with `rc=1`, guarded by `test_check_axioms.py:178-181,215,240-241` (and CI searches `build.log` separately via `grep -n -i "sorry"` at `lean_niemeier.yml:96`).
3. **DELTA3 Finding 3 (`ERROR` — multi-line `\s+`/`\s*` in `ENTRY` accepting blank lines after `'Name'` (`NB02`, `W01`), fusing cut lines (`W06`), non-Lean spacing (`NB16`), `././FakeNiemeier/Audit.lean` spoofing (`NB04`), and double/zero `info:` (`W02`))**: **CLOSED.** `ENTRY` (`check_axioms.py:70-77`) requires a single ASCII space after `'Name'` and `:`, uses `SEPARATOR = r",(?: |\r?\n +)"`, and removes build-log prefix parsing completely. `NB02`, `NB04`, `NB16`, `W01`, `W02`, and `W06` all exit `1`, guarded by `test_check_axioms.py:199-205,235-237`.
4. **DELTA3 Finding 4 (`ERROR` — clean inputs `NC02`, `NC05`, `NC06`, `W10` wrongly failing, while `NB06`, `W07`, `W08` silently passed)**: **CLOSED.** `NB06`, `W07`, and `W08` now exit `1`; valid guillemet name `NC05` (`'DualScale.Niemeier.«value does not depend on basis»'`) now passes (`CL07`, `rc=0`, guarded by `test_check_axioms.py:139`); and build-log inputs `NC02`, `NC06`, `W10` are intentionally refused along with all build logs.
5. **DELTA3 Finding 5 (`GAP` — 9 of 10 weakened copies `NM01`–`NM09` surviving `test_check_axioms.py`, plus unspecific needles)**: **PARTIALLY CLOSED.** All 9 Look-3 survivors (`NM01`–`NM09`) are either caught by new cases (`MUTANTS[2,4,22,32]`) or eliminated with build-log removal, and needles now include problem count, filename, stray line count/numbers, and missing theorem name. Remaining non-exhaustiveness (`WM01`–`WM10`) is tracked in **Finding 1 (`GAP`)** below.
6. **DELTA3 Finding 6 (`NIT` — documentation sentences overstating what v2 accepted/refused)**: **CLOSED.** All Look-3 false claims in `check_axioms.py`, `README_lean_niemeier_paragraph.md`, and `DISCOVERIES_ix2_first_item.md` were rewritten accurately to match the whitelist design.

---

## Step 5 — Findings (`0 ERROR`, `1 GAP`, `4 NIT`)

1. **`GAP` — 10 of 11 newly constructed real-weakening copies of `check_axioms.py` (`WM01`–`WM10`) survive all 60 controls in `test_check_axioms.py`, and two compound cases mask single-rule regressions.**
   - **File & line**: `after/dualscale/lean-niemeier/test_check_axioms.py:72,147-155,160-163,185,188,200-210` (note: `test_check_axioms.py:12` explicitly disclaims exhaustiveness: *"The altered copies are examples. They do not show that every rule of the script is tested."*).
   - **Command & exit code**:
     ```sh
     python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/out/scripts/step3_controls_and_mutants.py
     ```
     Exit code: `1` (`WM01`–`WM10` survive `60/60` controls; `WM11` caught; Probes A–D confirmed).
   - **Why**:
     - Zero rejection cases use CRLF (`\r\n`), so `WM05` (`line == "" or line.endswith("\r")`) passes `60/60` while silently ignoring every non-entry CRLF line in `audit.out` (including `warning: ... declaration uses 'sorry'\r\n` and `'Evil.thm' depends on axioms: [sorryAx] \r\n` against unaltered `AXIOMS.txt`).
     - Line 185 (`"space before an entry, and a zero-width space in the words"`) combines a leading space and `\u200b` on the same line, so `WM03` (`^[ \t]*'` allowing leading spaces/tabs before entries) still passes `60/60` via `\u200b`.
     - No case tests suffix-matching non-standard axioms (`Evil.propext`, `WM02`), 5-axiom lists (`WM01`), `\r`/`\n` inside `«...»` (`WM04`), 2+ spaces after `,` or `:` (`WM06`, `WM07`), swapping two interior entries (`WM08`), spaces inside `STATUS` `===` (`WM09`), indented `#` comments in the ledger (`WM10`), or the trailing axiom-usage counts in `passing()` (`Probe C`).
   - **What to change**: Split line 185 into two separate single-defect cases (`"space before an entry"` without `\u200b`, and `"zero-width space in the words"` without leading space), add at least one CRLF stray-line rejection case (`"warning ...\r\n"`), add cases for `[Evil.propext]`, `'Some.«a\nb»'`, two spaces after `,` and `:`, swapping two middle entries, `"  # comment"` in the ledger, and check the full `PASS:` line in `passing()`.

2. **`NIT` — `check_axioms.py:8-9` mentions `build_local.py Niemeier.Audit` without noting that all 14 `Niemeier.*` dependencies must already be built in `NIEMEIER_OUT` (`CL10`, `SW02`).**
   - **File & line**: `after/dualscale/lean-niemeier/check_axioms.py:8-9` (see also `AXIOMS.txt:4,182` and `dualscale/lean-niemeier/build_local.py:175-179`).
   - **Command & exit code**:
     ```sh
     python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/after/dualscale/lean-niemeier/check_axioms.py \
       /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/out/raw/step2_clean_inputs/cl10_build_local_two_modules_stale_dep.out \
       /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/after/dualscale/lean-niemeier/AXIOMS.txt
     ```
     Exit code: `1` (`FAIL: 1 problem(s)` / `a name is printed twice`).
   - **Why**: When `NIEMEIER_OUT` already has fresh `.olean`s for all 14 imported `Niemeier.*` modules (`CL09`, `built 1/1`), `build_local.py Niemeier.Audit` prints only `Niemeier.Audit` and passes (`rc=0`). When any imported `Niemeier.*` module is stale or unbuilt, `build_local.py:175-179` prints that dependency's `#print axioms` (and any `warning:`s from `stderr`) onto `stdout` before `Niemeier.Audit`, causing `check_axioms.py` to fail closed.
   - **What to change**: Clarify `check_axioms.py:8-9` as *"or `build_local.py Niemeier.Audit` (when its imports are already built in `NIEMEIER_OUT`)"*.

3. **`NIT` — Minor kind-(a) boundary looseness in `STATUS` (Unicode digits & `\[\S+\]`, `WB11`), bare `\r` at EOF without `\n` (`WB12`, `SW05`), and raw traceback on invalid UTF-8 (`WB09`, `WB14`).**
   - **File & line**: `after/dualscale/lean-niemeier/check_axioms.py:18,76,78-83,108,125-128`.
   - **Commands & exit codes**:
     - `WB11` (`rc=0`, `=== sorryAx [a][b]: rc=0 ٠s` and `built ٠/٠` with Arabic-Indic `\u0660`):
       ```sh
       python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/after/dualscale/lean-niemeier/check_axioms.py \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/out/raw/step1_new_inputs/wb11_unicode_digit_spoofed_status.out \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/after/dualscale/lean-niemeier/AXIOMS.txt
       ```
     - `WB12` / `SW05` (`rc=0`, bare `\r` at EOF with no `\n` line feed):
       ```sh
       python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/after/dualscale/lean-niemeier/check_axioms.py \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/out/raw/step1_new_inputs/wb12_lone_cr_at_eof_no_lf.out \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/after/dualscale/lean-niemeier/AXIOMS.txt
       ```
   - **What to change**: Compile `STATUS` with `re.ASCII` and `\[[^\[\]\s]+\]` (and optionally require `[1-9][0-9]*` in `built`), reject `text.endswith("\r")` in `parse()` so `\r` is accepted strictly before `\n`, and catch `UnicodeDecodeError` in `main()` to print a clean `FAIL:` line and `return 1`.

4. **`NIT` — In ledger/kind-(b) inputs, `strip_comments` erases text after a bare `\r` on a `#` line (`WB18`), and `NAME` accepts control/Unicode line-break characters inside `«...»` (`WB19`) and non-Lean `'«»'` / `''''` names (`WB20`).**
   - **File & line**: `after/dualscale/lean-niemeier/check_axioms.py:68,117-119`.
   - **Command & exit code**:
     ```sh
     python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/after/dualscale/lean-niemeier/check_axioms.py \
       /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/real_outputs/audit_lake.out \
       /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/out/raw/step1_new_inputs/wb18_comment_bare_cr_hides_sorryax.ledger
     ```
     Exit code: `0` (`PASS: 169 entries...`).
   - **What to change**: In `strip_comments`, preserve bare `\r` check (only blank `#` lines that contain no mid-line `\r`: `"" if line.startswith("#") and "\r" not in line.removesuffix("\r") else line`), and tighten `«[^»\r\n]*»` to `«[^»\x00-\x1f\x7f-\x9f\u2028\u2029]+»` (non-empty, no control or Unicode line-break chars).

5. **`NIT` — `evidence/lake_streams.py` hardcodes a `raw/` subdirectory that does not exist inside `delta4/evidence/`.**
   - **File & line**: `evidence/lake_streams.py:23,31`.
   - **Command & exit code**:
     ```sh
     python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/evidence/lake_streams.py \
       /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/after/dualscale/lean-niemeier/check_axioms.py \
       /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/after/dualscale/lean-niemeier/AXIOMS.txt
     ```
     Exit code: `1` (`FileNotFoundError: .../evidence/raw/lake_lean_audit_stdout.txt`).
   - **What to change**: Fallback to `Path(__file__).resolve().parent` when `raw/` is absent (`RAW = HERE / "raw" if (HERE / "raw").is_dir() else HERE`).

---

## Step 1 — Bad Inputs (38 Prior + 20 New Whitelist Probes)

- **Command run**:
  ```sh
  bash -o pipefail -c 'taskset -c 2,3 nice -n 19 python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/out/scripts/step1_bad_inputs.py | tee /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/out/raw/step1_bad_inputs.txt'
  ```
- **Exit code**: `1` (harness exits non-zero because 5 boundary/kind-(b) probes `WB11`, `WB12`, `WB18`, `WB19`, `WB20` returned `rc=0`; **38/38 prior bad inputs were refused with `rc=1`**).
- **Time**: ~`6.1s` total across 58 subprocess runs (`0.087s`–`0.375s` per run).
- **Raw outputs**: `out/raw/step1_bad_inputs.txt`, `out/raw/step1_results.json`, `out/raw/step1_new_inputs/`.

### 1A. Prior Bad Inputs (`B01`–`B14`, `NB01`–`NB16`, `W01`–`W08`): 38 / 38 Refused (`rc=1`)

- **Kind (a) — Output altered only, real `AXIOMS.txt` used (31 inputs: `B01`–`B14`, `NB01`–`NB06`, `NB08`–`NB10`, `NB16`, `W01`–`W07`)**: **31/31 refused (`rc=1`)**.
- **Kind (b) — Ledger altered too (7 inputs: `NB07`, `NB11`–`NB15`, `W08`)**: **7/7 refused (`rc=1`)**.

| ID | Kind | What Was Altered | Expected | Observed | Exit | First Lines of Message |
|---|---|---|---|---|---|---|
| `B01` | (a) | `depends on axioms: []` replacing `does not depend on any axioms` | REFUSE | REFUSED | `1` | `FAIL: 2 problem(s)` \| `...: 1 line(s) that are neither an entry, nor empty, nor a status line (line 125)` |
| `B02` | (a) | Build log `info: ...: '...helper' depends on axioms: []` | REFUSE | REFUSED | `1` | `FAIL: 171 problem(s)` \| `...: 176 line(s) that are neither an entry, nor empty, nor a status line (line 1, 2, ...)` |
| `B03` | (a) | Blank comma slot `[propext, , Classical.choice, Quot.sound]` | REFUSE | REFUSED | `1` | `FAIL: 2 problem(s)` \| `...: 1 line(s) ... (line 1)` |
| `B04` | (a) | Appended cut `'...cut_entry' depends on axioms` (no `:`) | REFUSE | REFUSED | `1` | `FAIL: 1 problem(s)` \| `...: 1 line(s) ... (line 174)` |
| `B05` | (a) | Appended cut `'...cut_entry' does not depend on any axiom` | REFUSE | REFUSED | `1` | `FAIL: 1 problem(s)` \| `...: 1 line(s) ... (line 174)` |
| `B06` | (a) | Premature `]` + trailing custom axiom `[...], myCustomAxiom]` | REFUSE | REFUSED | `1` | `FAIL: 2 problem(s)` \| `...: 1 line(s) ... (line 1)` |
| `B07` | (a) | Missing closing `]` on final entry | REFUSE | REFUSED | `1` | `FAIL: 2 problem(s)` \| `...: 1 line(s) ... (line 173)` |
| `B08` | (a) | Build log with `sorryAx` in primed entry of another file | REFUSE | REFUSED | `1` | `FAIL: 171 problem(s)` \| `...: 176 line(s) ... (line 1, 2, ...)` |
| `B09` | (a) | Build log with `myCustomAxiom` wrapped over 3 lines in guillemet entry | REFUSE | REFUSED | `1` | `FAIL: 171 problem(s)` \| `...: 178 line(s) ... (line 1, 2, ...)` |
| `B10` | (a) | Duplicated entry (`representationNumber_two_mul` twice) | REFUSE | REFUSED | `1` | `FAIL: 1 problem(s)` \| `...: a name is printed twice` |
| `B11` | (a) | Final entry replaced by `'...replacement_thm'` | REFUSE | REFUSED | `1` | `FAIL: 2 problem(s)` \| `DualScale.Niemeier.LevelTwo.neg_ctrl_i: in the ledger, not printed by the audit` |
| `B12` | (a) | `does not depend on any axioms` where ledger lists 3 axioms | REFUSE | REFUSED | `1` | `FAIL: 1 problem(s)` \| `...: ledger says [propext, Classical.choice, Quot.sound], audit says []` |
| `B13` | (a) | Appended `'DualScale.Niemeier.«τ's_thm.»''` with `[myCustomAxiom]` | REFUSE | REFUSED | `1` | `FAIL: 2 problem(s)` \| `DualScale.Niemeier.«τ's_thm.»': non-standard axiom(s) myCustomAxiom` |
| `B14` | (a) | Permuted axiom order `[Classical.choice, propext, Quot.sound]` | REFUSE | REFUSED | `1` | `FAIL: 1 problem(s)` \| `...: ledger says [...], audit says [Classical.choice, propext, Quot.sound]` |
| `NB01` | (a) | Build log: cut entry + `[myCustomAxiom]` + 2nd entry on same line | REFUSE | REFUSED | `1` | `FAIL: 171 problem(s)` \| `...: 176 line(s) ... (line 1, 2, ...)` |
| `NB02` | (a) | Line break + blank line between `'Name'` and `depends on axioms:` | REFUSE | REFUSED | `1` | `FAIL: 2 problem(s)` \| `...: 2 line(s) ... (line 1, 3)` |
| `NB03` | (a) | Build log: wrapped `declaration uses\n  'sorry'` warning | REFUSE | REFUSED | `1` | `FAIL: 171 problem(s)` \| `...: 177 line(s) ... (line 1, 2, ...)` |
| `NB04` | (a) | Build log: spoofed `././FakeNiemeier/Audit.lean` replacing `Audit.lean` | REFUSE | REFUSED | `1` | `FAIL: 171 problem(s)` \| `...: 175 line(s) ... (line 1, 2, ...)` |
| `NB05` | (a) | Build log: bare `\r` hiding `'...hidden' [myCustomAxiom]\r'...shown'` | REFUSE | REFUSED | `1` | `FAIL: 171 problem(s)` \| `...: 176 line(s) ... (line 1, 2, ...)` |
| `NB06` | (a) | Leading space + `\u200b` inside `depends\u200b on axioms: [myCustomAxiom]` | REFUSE | REFUSED | `1` | `FAIL: 1 problem(s)` \| `...: 1 line(s) ... (line 1)` |
| `NB07` | (b) | Two complete entries on one line in both output and ledger | REFUSE | REFUSED | `1` | `FAIL: 2 problem(s)` \| `...: 1 line(s) ... (line 174)` |
| `NB08` | (a) | Two leading spaces before first audited entry | REFUSE | REFUSED | `1` | `FAIL: 2 problem(s)` \| `...: 1 line(s) ... (line 1)` |
| `NB09` | (a) | Build log: `error:` prefix in place of `info:` with `[myCustomAxiom]` | REFUSE | REFUSED | `1` | `FAIL: 171 problem(s)` \| `...: 176 line(s) ... (line 1, 2, ...)` |
| `NB10` | (a) | Tab `\t` and NBSP `\u00a0` inside `depends\ton\u00a0axioms:` | REFUSE | REFUSED | `1` | `FAIL: 2 problem(s)` \| `...: 1 line(s) ... (line 1)` |
| `NB11` | (b) | Upper-case `DEPENDS ON AXIOMS:` in both output and ledger | REFUSE | REFUSED | `1` | `FAIL: 2 problem(s)` \| `...: 1 line(s) ... (line 1)` |
| `NB12` | (b) | Cyrillic `'\u043e'` homoglyph in `prоpext` in both files | REFUSE | REFUSED | `1` | `FAIL: 1 problem(s)` \| `...: non-standard axiom(s) prоpext` |
| `NB13` | (b) | Lookalike `Classical.choice2`, `Quot.sound.x` in both files | REFUSE | REFUSED | `1` | `FAIL: 1 problem(s)` \| `...: non-standard axiom(s) Classical.choice2, Quot.sound.x` |
| `NB14` | (b) | Guillemet axiom with spaces `[propext, «my custom axiom»]` in both files | REFUSE | REFUSED | `1` | `FAIL: 2 problem(s)` \| `...: 1 line(s) ... (line 1)` |
| `NB15` | (b) | Last entry commented out with `# ` in ledger while printed in output | REFUSE | REFUSED | `1` | `FAIL: 1 problem(s)` \| `DualScale.Niemeier.LevelTwo.neg_ctrl_i: printed by the audit, not in the ledger` |
| `NB16` | (a) | Blank lines inside `[...]` and zero spaces after `:` and `,` | REFUSE | REFUSED | `1` | `FAIL: 2 problem(s)` \| `...: 4 line(s) ... (line 1, 3, 5, 7)` |
| `W01` | (a) | Blank lines between `'Name'` and `does not depend on any axioms` | REFUSE | REFUSED | `1` | `FAIL: 2 problem(s)` \| `...: 2 line(s) ... (line 125, 127)` |
| `W02` | (a) | Build log: double `info:` and zero `info:` prefixes | REFUSE | REFUSED | `1` | `FAIL: 171 problem(s)` \| `...: 173 line(s) ... (line 1, 2, ...)` |
| `W03` | (a) | Build log: 1 entry from another file and 0 from `Audit.lean` | REFUSE | REFUSED | `1` | `FAIL: 171 problem(s)` \| `...: 1 line(s) ... (line 1)` |
| `W04` | (a) | Build log: `declaration\n  uses 'sorry'` | REFUSE | REFUSED | `1` | `FAIL: 171 problem(s)` \| `...: 175 line(s) ... (line 1, 2, ...)` |
| `W05` | (a) | Build log: ANSI-colored `declaration uses '\x1b[33msorry\x1b[0m'` | REFUSE | REFUSED | `1` | `FAIL: 171 problem(s)` \| `...: 174 line(s) ... (line 1, 2, ...)` |
| `W06` | (a) | Build log: two cut fragments fused across `\n` | REFUSE | REFUSED | `1` | `FAIL: 171 problem(s)` \| `...: 175 line(s) ... (line 1, 2, ...)` |
| `W07` | (a) | Build log: cut entry whose file path has a space | REFUSE | REFUSED | `1` | `FAIL: 171 problem(s)` \| `...: 174 line(s) ... (line 1, 2, ...)` |
| `W08` | (b) | Uncommented `DualScale.Niemeier.unquoted_bad: [sorryAx]` in ledger | REFUSE | REFUSED | `1` | `FAIL: 1 problem(s)` \| `...: 1 line(s) ... (line 184)` |

### 1B. 20 New Bad Inputs Aimed at the Whitelist (`WB01`–`WB20`)

#### Kind (a) — Only `output` Altered, Real `AXIOMS.txt` Used (`WB01`–`WB12`)

| ID | Kind | What Was Altered | Expected | Observed | Exit | First Lines of Message |
|---|---|---|---|---|---|---|
| `WB01` | (a) | Guillemets `«...»` fusing first two entries + `[sorryAx]` on one line | REFUSE | REFUSED | `1` | `FAIL: 3 problem(s)` \| `DualScale.Niemeier.representationNumber_two_mul: in the ledger, not printed by the audit` |
| `WB02` | (a) | Prime + last-quote smuggle `'...two_mul'' depends on axioms: [sorryAx]' depends on axioms: [...]` | REFUSE | REFUSED | `1` | `FAIL: 2 problem(s)` \| `...: 1 line(s) ... (line 1)` |
| `WB03` | (a) | Bare `\r` (no `\n`) after comma: `[propext,\r Classical.choice, Quot.sound]` | REFUSE | REFUSED | `1` | `FAIL: 2 problem(s)` \| `...: 1 line(s) ... (line 1)` |
| `WB04` | (a) | Tab `\t` and double space `  ` after commas: `[propext,\tClassical.choice,  Quot.sound]` | REFUSE | REFUSED | `1` | `FAIL: 2 problem(s)` \| `...: 1 line(s) ... (line 1)` |
| `WB05` | (a) | Multi-line entry with tab indentation `\n\t` after comma | REFUSE | REFUSED | `1` | `FAIL: 2 problem(s)` \| `...: 3 line(s) ... (line 82, 83, 84)` |
| `WB06` | (a) | `build_local.py --replay` status line `=== replay Niemeier.Audit: rc=0 1s (0 line(s) of output)` | REFUSE | REFUSED | `1` | `FAIL: 1 problem(s)` \| `...: 1 line(s) ... (line 1)` |
| `WB07` | (a) | Exotic line ends `\x0b`, `\x0c`, `\x1c`, `\x1d`, `\x1e`, `\x85`, `\u2028`, `\u2029` replacing `\n` | REFUSE | REFUSED | `1` | `FAIL: 10 problem(s)` \| `...: 1 line(s) ... (line 1)` |
| `WB08` | (a) | UTF-8 BOM (`\ufeff`) prepended to `audit_lake.out` | REFUSE | REFUSED | `1` | `FAIL: 2 problem(s)` \| `...: 1 line(s) ... (line 1)` |
| `WB09` | (a) | Invalid UTF-8 bytes `\xff\xfe\x80` appended to `audit.out` | REFUSE | REFUSED (traceback) | `1` | `Traceback (most recent call last):` \| `... UnicodeDecodeError` (on `stderr`) |
| `WB10` | (a) | Non-Lean multi-line wrap after `:`, after `[`, and before `]` | REFUSE | REFUSED | `1` | `FAIL: 2 problem(s)` \| `...: 6 line(s) ... (line 1, 2, 3, 4, 5, 6)` |
| `WB11` | (a) | Spoofed `STATUS` lines `=== sorryAx [a][b]: rc=0 ٠s` and `built ٠/٠` (Arabic-Indic `\u0660`, nested `][`) | REFUSE | **PASSED** (`NIT` #3) | **`0`** | `PASS: 169 entries, identical to the ledger; 168 with no axiom other than ...; 1 with no axiom` |
| `WB12` | (a) | Lone `\r` at EOF with no line feed `\n` (`audit_lake.out + '\r'`) | REFUSE | **PASSED** (`NIT` #3) | **`0`** | `PASS: 169 entries, identical to the ledger; 168 with no axiom other than ...; 1 with no axiom` |

#### Kind (b) — Ledger Altered Too (`WB13`–`WB20`)

| ID | Kind | What Was Altered | Expected | Observed | Exit | First Lines of Message |
|---|---|---|---|---|---|---|
| `WB13` | (b) | UTF-8 BOM (`\ufeff`) at byte 0 of `AXIOMS.txt` before `# Output...` | REFUSE | REFUSED | `1` | `FAIL: 1 problem(s)` \| `...: 1 line(s) ... (line 1)` |
| `WB14` | (b) | Invalid UTF-8 byte `\xff` inside `#` comment of `AXIOMS.txt` | REFUSE | REFUSED (traceback) | `1` | `Traceback (most recent call last):` \| `... UnicodeDecodeError` |
| `WB15` | (b) | Indented `  # note` and `=== Section` in `AXIOMS.txt` | REFUSE | REFUSED | `1` | `FAIL: 1 problem(s)` \| `...: 2 line(s) ... (line 1, 2)` |
| `WB16` | (b) | `Quot.sound_custom` on line 3 of multi-line entry in both files | REFUSE | REFUSED | `1` | `FAIL: 1 problem(s)` \| `...: non-standard axiom(s) Quot.sound_custom` |
| `WB17` | (b) | Unmatched opening guillemet `'DualScale.Niemeier.«unclosed'` in both files | REFUSE | REFUSED | `1` | `FAIL: 2 problem(s)` \| `...: 1 line(s) ... (line 175)` |
| `WB18` | (b) | Ledger `#` comment with bare `\r` hiding `'...sneaky' depends on axioms: [sorryAx]` | REFUSE | **PASSED** (`NIT` #4) | **`0`** | `PASS: 169 entries, identical to the ledger; ...` |
| `WB19` | (b) | `\u2028` inside `«...»` guillemets swallowing `[myCustomAxiom]` in both files | REFUSE | **PASSED** (`NIT` #4) | **`0`** | `PASS: 170 entries, identical to the ledger; ...` |
| `WB20` | (b) | Empty guillemets `'«»'` and quotes-only `''''` in both files | REFUSE | **PASSED** (`NIT` #4) | **`0`** | `PASS: 171 entries, identical to the ledger; ...` |

---

## Step 2 — Clean Inputs & `lake lean` Stdout/Stderr Evidence

- **Command run**:
  ```sh
  bash -o pipefail -c 'taskset -c 2,3 nice -n 19 python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/out/scripts/step2_clean_and_evidence.py | tee /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/out/raw/step2_clean_and_evidence.txt'
  ```
- **Exit code**: `1` (two reported refusals `CL01` and `CL10` below; all real outputs, CRLF variants, prime/guillemet names, and single-module `build_local.py` output passed with `rc=0`; all 8 deliberate refusals `C02`, `C04`, `NC01`, `NC02`, `NC04`, `NC06`, `W09`, `W10` exited `1`).
- **Time**: ~`2.4s` total across 23 subprocess runs (`0.091s`–`0.149s` per run).
- **Raw outputs**: `out/raw/step2_clean_and_evidence.txt`, `out/raw/step2_results.json`.

### 2A. Clean Inputs Table & Reported Refusals

1. **`CL01` — Raw `AXIOMS.txt` given directly as `output` (`python3 check_axioms.py AXIOMS.txt AXIOMS.txt`)**: **REFUSED (`rc=1`)** on lines `1–7` (`AXIOMS.txt: 7 line(s) that are neither an entry, nor empty, nor a status line (line 1, 2, 3, 4, 5, 6, 7)`). Intentional design of v3 (`check_axioms.py:29` *"4. In the ledger only: a comment, which is a line that starts with `#`."*, guarded by `test_check_axioms.py:186,248`): `#` comments are forbidden in `output` so `#` cannot comment out an entry or diagnostic in `audit.out`. Removing the 7 `#` lines (`CL01b`, keeping `=== Niemeier.Audit...` and `built 2/2`) passes (`rc=0`).
2. **`CL10` — Raw `build_local.py Niemeier.Audit` stdout when >=1 imported `Niemeier.*` module is stale**: **REFUSED (`rc=1`, `a name is printed twice`)** (`NIT` #2 above). When dependencies are already compiled (`CL09`, `built 1/1`), `build_local.py Niemeier.Audit` passes (`rc=0`).

| ID | Description | Expected | Observed | Exit | First Lines of Message |
|---|---|---|---|---|---|
| `R01` | `real_outputs/audit_direct_compile.out` vs `AXIOMS.txt` | PASS | PASS (`0.117s`) | `0` | `PASS: 169 entries, identical to the ledger; 168 with no axiom other than ...; 1 with no axiom` |
| `R02` | `real_outputs/audit_lake.out` vs `AXIOMS.txt` | PASS | PASS (`0.130s`) | `0` | `PASS: 169 entries, identical to the ledger; ...` |
| `R03` | `evidence/lake_lean_audit_stdout.txt` vs `AXIOMS.txt` | PASS | PASS (`0.117s`) | `0` | `PASS: 169 entries, identical to the ledger; ...` |
| `CL01` | Raw `AXIOMS.txt` given directly as `output` (`AXIOMS.txt AXIOMS.txt`) | PASS | **REFUSED** (`0.108s`) | **`1`** | `FAIL: 1 problem(s)` \| `.../AXIOMS.txt: 7 line(s) ... (line 1, 2, 3, 4, 5, 6, 7)` |
| `CL01b` | `AXIOMS.txt` without its 7 `#` comment lines given as `output` | PASS | PASS (`0.105s`) | `0` | `PASS: 169 entries, identical to the ledger; ...` |
| `CL02` | CRLF (`\r\n`) in `output` only vs LF `AXIOMS.txt` | PASS | PASS (`0.097s`) | `0` | `PASS: 169 entries, identical to the ledger; ...` |
| `CL03` | LF `output` vs CRLF (`\r\n`) `AXIOMS.txt` | PASS | PASS (`0.144s`) | `0` | `PASS: 169 entries, identical to the ledger; ...` |
| `CL04` | CRLF (`\r\n`) in both `output` and `AXIOMS.txt` (`C01`) | PASS | PASS (`0.099s`) | `0` | `PASS: 169 entries, identical to the ledger; ...` |
| `CL05` | Primes, double primes + `τ_φ`, guillemets with quote/space/dot (`C03`) | PASS | PASS (`0.096s`) | `0` | `PASS: 173 entries, identical to the ledger; ...` |
| `CL06` | Mid-identifier primes, triple primes, guillemets with quotes/brackets/colons (`NC03`) | PASS | PASS (`0.096s`) | `0` | `PASS: 172 entries, identical to the ledger; ...` |
| `CL07` | Guillemet name `'DualScale.Niemeier.«value does not depend on basis»'` (`NC05`) | PASS | PASS (`0.149s`) | `0` | `PASS: 170 entries, identical to the ledger; ...` |
| `CL08` | Primes adjacent to guillemets `'DualScale.'«odd, [name] 'with' quotes»'''` + 3-space wrapped list | PASS | PASS (`0.104s`) | `0` | `PASS: 170 entries, identical to the ledger; ...` |
| `CL09` | `build_local.py Niemeier.Audit` stdout when imports are up to date (`plan: 1` .. `built 1/1`) | PASS | PASS (`0.125s`) | `0` | `PASS: 169 entries, identical to the ledger; ...` |
| `CL10` | `build_local.py Niemeier.Audit` stdout when 1 import (`Niemeier.Bridge`) is stale (`built 2/2`) | PASS | **REFUSED** (`0.118s`) | **`1`** | `FAIL: 1 problem(s)` \| `...: a name is printed twice` |

### 2B. Evaluation of the Producer's `evidence/` Claim

- **Verified against the two files**:
  - `lake_lean_audit_stdout.txt` (`17,117` B, `173` lines, SHA-256 `ae78e4bbf770dfd6`) is byte-identical to `real_outputs/audit_lake.out` and `real_outputs/audit_direct_compile.out`: 169 entries, `0` Lake job lines, `0` `info:`/`warning:`/`error:` prefixes (`check_axioms.py` exits `0`).
  - `lake_lean_audit_stderr.txt` (`52,927` B, `358` lines, SHA-256 `dc31dedd6a4fee38`) contains `48` Lake job lines (`31` `Replayed` + `17` `Ran ...:irArts`, `0` `Building`), `109` `warning: ` lines, `174` `info: <file>:<line>:<col>: '...'` axiom messages from imported files, and `1` tactic `info: ` line — matching `evidence/lake_streams.txt` identically.
- **What the two files do NOT show**:
  1. **Warnings/diagnostics emitted by `Niemeier/Audit.lean` itself**: `lake lean <file>` replays/builds dependencies via Lake on `stderr`, then invokes `lean` directly on `Niemeier/Audit.lean`; the `lean` CLI writes target-file diagnostics (`info`, `warning`, `error`) to **`stdout`**. Because `Niemeier/Audit.lean` currently emits zero warnings (`0` mentions of `Audit` in `stderr`), these files do not show that a future warning on `Audit.lean` itself (e.g. deprecated theorem name or `module` import warning) would land in `audit.out` and cause `check_axioms.py` to fail closed (`rc=1`).
  2. **Non-cached `Building` jobs and the GitHub Actions `ubuntu-latest` hosted runner**: Every dependency in `lake_lean_audit_stderr.txt` was replayed from local cache inside `lake_local.py`'s offline `bwrap` sandbox (though in `lean_niemeier.yml:82,103`, `lake build` runs immediately before `lake lean Niemeier/Audit.lean`).
  3. **`build_local.py` multi-module compilation**: Unlike `lake lean`, `build_local.py` combines `res.stdout + res.stderr` onto `stdout` for every compiled module (`CL10`).

---

## Step 3 — Controls (`test_check_axioms.py` & Custom Weakened Copies)

- **Direct execution of `test_check_axioms.py`**:
  - **Command**: `python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/after/dualscale/lean-niemeier/test_check_axioms.py`
  - **Exit code**: `0`
  - **Time**: `15.532s` wall (`Ran 4 tests in 15.276s ... OK`)
  - **Last line of output**:
    ```text
    controls: 60 cases (9 that must pass, 51 that must be rejected); 34 altered copies of the script
    ```
- **Custom weakened-copies & needle-specificity harness**:
  - **Command**:
    ```sh
    bash -o pipefail -c 'taskset -c 2,3 nice -n 19 python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/out/scripts/step3_controls_and_mutants.py | tee /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/out/raw/step3_controls_and_mutants.txt'
    ```
  - **Exit code**: `1` (**10 of 11** distinct weakened copies survived all 60 controls; 1 was caught).
  - **Time**: ~`22.0s` total (`15.532s` subprocess run + ~`5.1s` across 11 custom mutants and 4 needle probes).
  - **Raw outputs**: `out/raw/step3_controls_and_mutants.txt`, `out/raw/step3_results.json`.

### 3A. 11 Newly Written Altered Copies (All Distinct from the 34 in `test_check_axioms.py`)

| ID | Real Weakening (`old` -> `new`) | Caught? | Which Case Caught It | Concrete Bad Input Rejected by v3 (`rc=1`) That Mutant Accepts (`rc=0`) |
|---|---|---|---|---|
| `WM01` | Check only first 4 axioms (`entry.axioms` -> `entry.axioms[:4]`) | **NO (`0/60`)** | None | 5-axiom entry `[propext, Classical.choice, Quot.sound, propext, sorryAx]` in both files |
| `WM02` | Suffix match on `STANDARD` (`a not in STANDARD` -> `not a.endswith(tuple(STANDARD))`) | **NO (`0/60`)** | None | `[Evil.propext, Fake.Classical.choice, Bad_Quot.sound]` in both files |
| `WM03` | Allow leading spaces/tabs before an entry (`^'` -> `^[ \t]*'`) | **NO (`0/60`)** | None | Kind (a): 4 leading spaces `"    'DualScale...'` before line 1 of `audit.out` |
| `WM04` | Allow `\r`/`\n` inside guillemets (`«[^»\r\n]*»` -> `«[^»]*»`) | **NO (`0/60`)** | None | Multi-line guillemet `'DualScale.«cut'\ndepends on axioms: [sorryAx]\n'DualScale.ok»' ...` in both files |
| `WM05` | Ignore any non-entry CRLF line (`line in ("", "\r")` -> `line == "" or line.endswith("\r")`) | **NO (`0/60`)** | None | Kind (a): `warning: ... declaration uses 'sorry'\r\n` + `'Evil.thm' depends on axioms: [sorryAx] \r\n` prepended to `audit.out` |
| `WM06` | Allow 2+ spaces after comma on one line (`r",(?: \|\r?\n +)"` -> `r",(?: +\|\r?\n +)"`) | **NO (`0/60`)** | None | Kind (a): `[propext,    Classical.choice,   Quot.sound]` in `audit.out` |
| `WM07` | Allow 2+ spaces after colon (`depends on axioms: \[` -> `depends on axioms: +\[`) | **NO (`0/60`)** | None | Kind (a): `depends on axioms:    [propext, ...]` in `audit.out` |
| `WM08` | Check entry order only on first 2 and last 2 entries (`(got[:2], got[-2:])`) | **NO (`0/60`)** | None | Kind (a): middle entries 10 and 11 swapped in `audit.out` |
| `WM09` | Allow spaces/text in `STATUS` `===` (`=== \S+ \[\S+\]` -> `=== .+ \[.+\]`) | **NO (`0/60`)** | None | Kind (a): `=== warning: declaration uses 'sorry' [RealZeros.lean]: rc=0 0s` in `audit.out` |
| `WM10` | Allow indented `#` comments in ledger (`line.startswith("#")` -> `line.lstrip().startswith("#")`) | **NO (`0/60`)** | None | `"   # 'Evil.thm' depends on axioms: [sorryAx]\n"` prepended to `AXIOMS.txt` |
| `WM11` | Allow trailing spaces/tabs after entry (`\r?$` -> `[ \t]*\r?$`) | **YES (`1/60`)** | `space at the end of an entry` | Kind (a): trailing spaces after `]` on line 1 of `audit.out` |

- **Why surviving copy `WM05` is a real weakening**: Changing `line in ("", "\r")` (`check_axioms.py:108`) to `line == "" or line.endswith("\r")` passes all 60 controls because none of the 51 rejection controls uses `\r\n`, yet on any CRLF output file it turns the whitelist back off — `warning: ././Niemeier/RealZeros.lean:12:8: declaration uses 'sorry'\r\n` and `'Evil.thm' depends on axioms: [sorryAx] \r\n` prepended to `audit.out` pass with `rc=0` against the unaltered `AXIOMS.txt`.

### 3B. Cases Whose Expected Words Can Be Produced for Another Reason

1. **`"space before an entry, and a zero-width space in the words"` (`test_check_axioms.py:185`)**: Produces its exact expected `STRAY` message solely from `\u200b` when leading spaces before entries are allowed (`WM03`, Probe A `holds=True`), and solely from the leading space when `\u200b` is stripped (`holds=True`).
2. **`"cut entry, custom axiom and another entry on one line, in both files"` (`test_check_axioms.py:209`)**: Produces its exact expected `STRAY` message solely from `[myAxiom]`'s brackets when spaces are allowed in `NAME` (`Probe B`, `holds=True`), and solely from spaces when brackets are allowed in `NAME` (`holds=True`).
3. **All 9 `passing()` cases (`test_check_axioms.py:72`)**: Match `"PASS: {entries} entries, identical to the ledger"` even when `no_axiom = 0` prints wrong axiom-free counts (`Probe C`, `60/60` pass).
4. **`"custom axiom in an entry printed on several lines"` (`test_check_axioms.py:147-149`)**: Checks `"FAIL: 2 problem(s)"` and `non-standard axiom(s) myAxiom` without pinning the 2nd problem string (`Probe D`).

---

## Step 4 — Wording Audit (Docstring & `after/docs/` Paragraphs)

- **Command run**:
  ```sh
  bash -o pipefail -c 'taskset -c 2,3 nice -n 19 python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/out/scripts/step4_wording_audit.py | tee /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/out/raw/step4_wording_audit.txt'
  ```
- **Exit code**: `1` (`14/17` probes held unconditionally; `3/17` exposed the minor `NIT` qualifications noted below; **0 false sentences**).
- **Time**: ~`1.7s` total across 17 subprocess runs (`0.085s`–`0.108s` per run).
- **Raw outputs**: `out/raw/step4_wording_audit.txt`, `out/raw/step4_results.json`, `out/raw/step4_wording_inputs/`.

| Location | Sentence Saying What the Script Accepts, Refuses, or Does Not Do | True / False | Concrete Input Showing It |
|---|---|---|---|
| `check_axioms.py:2` | *"Compare what Lean prints for `Niemeier/Audit.lean` with the committed ledger `AXIOMS.txt`."* | **TRUE** | `R01`, `R02` (`rc=0`); `B11`, `B12` (`rc=1`). |
| `check_axioms.py:8-9` | *"The first file is the standard output of Lean for `Niemeier/Audit.lean`, as `lake lean`, `lake_local.py lean` or `build_local.py Niemeier.Audit` give it."* | **TRUE (with `NIT` #2)** | `R02` (`lake lean`, `rc=0`), `R03` (`lake_local.py lean`, `rc=0`), and `SW01`/`CL09` (`build_local.py Niemeier.Audit` when imports are up to date, `rc=0`); refused when `build_local.py` also compiles a stale `Niemeier.*` import (`SW02`/`CL10`, `rc=1`). |
| `check_axioms.py:9-10` | *"It is not a build log: a line with Lake's prefix (`info: <file>:<line>:<col>: ...`), a warning, or any other text is refused."* | **TRUE** | `SW03`, `DR_C04`, `DR_NC01`, `DR_W09` (`rc=1`). |
| `check_axioms.py:11` | *"Every line of the two files must be one of the following; a line that is none of them is a failure."* | **TRUE** | `B04` (output stray, `rc=1`), `W08` (ledger stray, `rc=1`). |
| `check_axioms.py:13-17` | *"1. Part of an entry. An entry is what Lean prints for `#print axioms`, character for character: `'Name' depends on axioms: [a, b, c]` / `'Name' does not depend on any axioms`"* | **TRUE (as defined by lines 18–25)** | `R01`, `R02` (`rc=0`); `WB10`/`DR_C02` (`rc=1`). (Note `NIT` #4: lines 18–25 slightly over-approximate valid Lean names on `'«»'` / `''''` in `SW16`/`WB20` when both files are altered.) |
| `check_axioms.py:18-19` | *"It starts at the start of a line and ends its line (a carriage return before the line feed is accepted)."* | **TRUE (with `NIT` #3 at EOF)** | `NB08` (leading space, `rc=1`), `SW04` (trailing space, `rc=1`), `CL02`–`CL04` (`\r\n`, `rc=0`), `WB03`/`NB05` (mid-file bare `\r`, `rc=1`); at EOF without `\n`, `\r?$` also accepts a trailing `\r` (`SW05`/`WB12`, `rc=0`). |
| `check_axioms.py:19` | *"There is one space after the name and one after the colon."* | **TRUE** | `NB02` (`\n` after name, `rc=1`), `SW06` (two spaces after `:`, `rc=1`), `WB10` (`\n` after `:`, `rc=1`). |
| `check_axioms.py:19-22` | *"The list holds one axiom or more; an axiom is a run of characters other than white space, commas and square brackets; two axioms are separated by a comma followed either by one space, or by a line break and one space or more (Lean breaks a long list after each comma)."* | **TRUE** | `B01` (`[]`, `rc=1`), `B03` (`[a, , b]`, `rc=1`), `WB04`/`WB05` (`\t` or `  ` after `,`, `rc=1`), `SW07` (1 axiom & `,\n   ` wrap, `rc=0`). |
| `check_axioms.py:22-25` | *"A name is not empty. Outside guillemets it holds no white space, square bracket or comma; it may hold primes (Lean prints `'foo''` for `foo'`). Between guillemets it holds anything but a closing guillemet, a carriage return and a line feed."* | **TRUE** | `SW08` (`''`, `rc=1`), `WB02` (space/bracket outside guillemets, `rc=1`), `CL05`/`CL06` (primes, `rc=0`), `SW09` (`\n` inside `«...»`, `rc=1`), `CL07`/`WB19` (arbitrary non-`»\r\n` text inside `«...»`, `rc=0`). |
| `check_axioms.py:25` | *"2. An empty line."* | **TRUE** | `SW10` (`\t\n` refused, `rc=1`); `\n\n` and `\r\n\r\n` accepted (`CL04`, `rc=0`). |
| `check_axioms.py:26-28` | *"3. A status line of `build_local.py`: `=== <module> [<file>]: rc=0 <n>s`, `built <n>/<n>` (the same number twice), `plan: <n> module(s), <n> job(s)`, `overlay: <n> new link(s) to TauCeti's build`."* | **TRUE (with `NIT` #3)** | `SW01`/`CL09` (all 4 lines, `rc=0`); `SW11` (`built 1/2`, `rc=1`), `WB06` (`=== replay ...`, `rc=1`). (`WB11`: `\d+`/`\S+` also match Unicode digits and `][`.) |
| `check_axioms.py:29` | *"4. In the ledger only: a comment, which is a line that starts with `#`."* | **TRUE** | `AXIOMS.txt` (`#` in ledger, `rc=0`); `SW12`/`CL01` (`#` in output, `rc=1`); `WB15` (`  #` in ledger, `rc=1`). |
| `check_axioms.py:33-38` | *"The check fails (exit code 1) if * a line of the output or of the ledger is none of the above; * an entry of the output depends on an axiom other than `propext`, `Classical.choice`, `Quot.sound` (compared as whole words; this covers `sorryAx`); * the output or the ledger holds no entry; * the entries of the output and those of the ledger differ: a name that is missing, a name that is new, a name that occurs twice, a different order, or a different list of axioms for a name."* | **TRUE** | `W08` (stray line, `rc=1`), `NB13`/`SW13` (`Classical.choice2`, `Evil.propext`, `rc=1`), `SW14` (status-only output with 0 entries, `rc=1`), `B10`/`B11`/`B12`/`B14`/`SW15` (`rc=1`). |
| `check_axioms.py:40-44` | *"What this script does not do. It does not read a build log: in the workflow a separate step searches the build log for "sorry". It does not know whether the first file really is the output of `Niemeier/Audit.lean` at the current commit (the workflow produces it in the same step), nor whether `Niemeier/Audit.lean` names every theorem of the package. A guillemet name may hold any text, so a line that Lean could have printed for one oddly named theorem is read as that one entry."* | **TRUE** | `DR_C04` (`rc=1`), `lean_niemeier.yml:95-104`, `CL07` (`rc=0` in both files) & `WB01` (`rc=1` when output-only). |
| `README_lean_niemeier_paragraph.md:17-22` & `DISCOVERIES_ix2_first_item.md:5` | *"Every line of the output and of the ledger must be part of an entry exactly as Lean prints it, an empty line, a status line of `build_local.py` [the local build script] or, in the ledger, a comment; a line that is none of these is a failure. It no longer reads a build log... The grammar of an entry and what the script does not do are [written] in its docstring."* | **TRUE** | Defers explicitly to the docstring grammar; verified across `R01`–`R03`, `CL09`, `DR_C04`, `W08` (subject to `NIT` #3/#4). |
| `README_lean_niemeier_paragraph.md:28-32` | *"It gives the script the standard output of `lake lean Niemeier/Audit.lean`. In one local run with the pinned toolchain, Lake wrote its own messages and the messages of the other files to the standard error, and the standard output held the entries only... If Lake wrote anything else to the standard output there, the step would fail and name the lines."* | **TRUE** | Verified against `lean_niemeier.yml:103-104`, `evidence/lake_lean_audit_stdout.txt` & `stderr.txt`, and `SW17` (`⚠ [19584/19587] Replayed ...` -> `FAIL` naming `(line 1)`, `rc=1`). |

*(Workflow check on `after/lean_niemeier.yml`: Step `"Controls of the axiom checker"` at line 45 runs `python3 test_check_axioms.py` first in `dualscale/lean-niemeier`; `"The build log mentions no sorry"` at lines 95–99 checks `build.log`; `"Axioms of the theorems, against AXIOMS.txt"` at lines 101–104 redirects `lake lean Niemeier/Audit.lean > "$RUNNER_TEMP/audit.out"` and passes `"$RUNNER_TEMP/audit.out" AXIOMS.txt` to `check_axioms.py`.)*

---

## Not Checked

- Live execution of Lean 4 (`lean`) or Lake (`lake build`, `lake lean Niemeier/Audit.lean`), including live verification of stream routing when `Niemeier/Audit.lean` itself emits a compiler warning or when `lake lean` runs on a cold cache — prohibited by hard rules.
- Live execution of the GitHub Actions workflow `after/lean_niemeier.yml` on `ubuntu-latest` — prohibited (no network access).
- Whether `Niemeier/Audit.lean` lists every theorem declared across all 14 `Niemeier/*.lean` modules (out of scope for `check_axioms.py`, as noted in `check_axioms.py:42`).

---

## Limits of This Review

- Python 3 standard library dynamic and static analysis only (`subprocess`, `re`, `hashlib`, `importlib`, `unittest`, `json`, `tempfile`); Lean and `lake` were never invoked.
- The git worktree and all input directories outside `/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4/out/` were treated strictly read-only.
