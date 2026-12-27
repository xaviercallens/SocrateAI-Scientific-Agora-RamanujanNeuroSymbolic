# Third-Look Verification Report: `check_axioms.py` (v2) and Controls

Model: Google Gemini Carbon (High)
Date: 2026-12-26
Reviewed files:
- `/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/after/dualscale/lean-niemeier/check_axioms.py`
- `/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/after/dualscale/lean-niemeier/test_check_axioms.py`
- `/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/after/dualscale/lean-niemeier/AXIOMS.txt`
- `/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/after/docs/README_lean_niemeier_paragraph.md`
- `/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/after/docs/DISCOVERIES_ix2_first_item.md`
- `/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/after/lean_niemeier.yml`
- `/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/real_outputs/audit_direct_compile.out` and `audit_lake.out`

---

## Verdict

`FAIL` — The rewrite closes all 6 bad inputs (`B01`–`B06`) from the second look (`19/19` on `step1_attack_check_axioms.py`), passes both real Lean outputs (`audit_direct_compile.out` and `audit_lake.out`, `rc=0`), and passes its own 38-case / 22-mutant control suite (`python3 test_check_axioms.py`, `rc=0`, `17.867s`). However:

1. **7 of 16 new bad inputs pass with `rc=0`** (`NB01`–`NB06`, `NB16`, plus probes `W01`, `W02`, `W04`–`W08`), including a cut entry carrying `[myCustomAxiom]` on the same line as a second entry (`NB01`), a bare-`\r` terminal-overwrite line hiding `[myCustomAxiom]` (`NB05`), line-wrapped or ANSI-colored Lean `declaration uses 'sorry'` warnings (`NB03`, `W04`, `W05`), a spoofed `././FakeNiemeier/Audit.lean` file path replacing a deleted `Niemeier/Audit.lean` entry (`NB04`), a leading-space + zero-width-space custom-axiom entry (`NB06`), and two cut fragments fused across a newline (`W06`).
2. **3 of 6 new clean variants fail with `rc=1`** (`NC02`, `NC05`, `NC06`, plus `W10`), including a clean `build.log` whose checkout path contains a space (`NC02`), a clean `build.log` with a non-axiom compiler warning containing the English words `"does not depend"` (`NC06`), and a clean `lake lean` output where a 2-line compiler warning wraps a single-quoted identifier `'...'` to column 0 (`W10`).
3. **9 of 10 newly written weakened/rule-removed copies of `check_axioms.py` (`NM01`–`NM09`) survive all 38 control cases uncaught**, including deleting `strip_comments` completely (`NM01`), checking only the first two axioms `entry.axioms[:2]` of each entry (`NM02`), and weakening `STANDARD` membership to prefix matching (`NM03`).
4. **Multiple sentences in `check_axioms.py`'s docstring, `README_lean_niemeier_paragraph.md`, and `DISCOVERIES_ix2_first_item.md` say more than the script actually enforces.**

---

## Status of Earlier Six Findings (`DELTA_REPORT.md`)

1. **Earlier Finding 1 (`ERROR` — unanchored end of `ENTRY` ignoring non-standard axioms after premature `]` on the same line, `B06`)**: **CLOSED.** `END_OF_LINE = r"[ \t]*\r?$"` anchors the end of every matched entry (`B06` fails with `rc=1`), and `MUTANTS[4]` in `test_check_axioms.py` guards it.
2. **Earlier Finding 2 (`ERROR` — empty axiom lists `depends on axioms: []` (`B01`, `B02`) and blank comma slots `[a, , b]` (`B03`) passing with `rc=0`)**: **CLOSED.** `AXIOM = r"[^\s,\[\]]+"` and `AXIOM_LIST` require non-empty tokens (`B01`–`B03` fail with `rc=1`), guarded by `MUTANTS[5]`.
3. **Earlier Finding 3 (`ERROR` — mid-entry truncations `B04`, `B05` passing silently and refuting docstring/`DISCOVERIES.md`/`README.md`)**: **PARTIALLY CLOSED (not fully closed).** `B04` and `B05` now fail (`rc=1`), and `check_axioms.py:34-35` documents cuts leaving neither a leading quote nor one of the two axiom phrases. However, cut entries that **do** leave a leading quote still pass with `rc=0` when followed on the same line by another entry (`NB01`), when followed on the next line by an orphaned `depends on axioms:` tail (`W06`), or when preceded by a Lake prefix whose path has a space (`W07`), refuting the rewritten claims in all three files.
4. **Earlier Finding 4 (`GAP` — all controls passing when `STANDARD` checking is disabled for every custom axiom except `sorryAx`, `M1`)**: **PARTIALLY CLOSED.** The exact `a == "sorryAx"` mutant is now `MUTANTS[0]` and is caught by 4 cases. However, weakening `STANDARD` checking to `entry.axioms[:2]` (`NM02`, ignoring the 3rd+ axiom slot!) or to prefix matching `a.startswith(tuple(STANDARD))` (`NM03`, allowing `Classical.choice2`, `Quot.sound.x`) still passes **38/38** controls.
5. **Earlier Finding 5 (`NIT` — primed-name test masked by raw `"sorryAx"` search `M2`, and real Lean `declaration uses 'sorry'` warning bypassed)**: **PARTIALLY CLOSED.** `M2` is closed (`MUTANTS[3]`, caught by 4 cases), and single-line `declaration uses 'sorry'` is now rejected (`SORRY`). However, line-wrapped (`NB03`, `W04`) and ANSI-colored (`W05`) `declaration uses 'sorry'` warnings still pass with `rc=0`, and `test_check_axioms.py:97` hard-codes the unclosed-quote truncation `` `declaration uses 'sorry` ``.
6. **Earlier Finding 6 (`NIT` — `README.md` overstatement on CI `grep sorry` coverage and narrowed `"ends with a prime"` wording)**: **CLOSED.** Both `README_lean_niemeier_paragraph.md:2-7` and `DISCOVERIES_ix2_first_item.md:5` now say `"holds a prime"` and `"covered `sorryAx` there, and no other non-standard axiom"`.

---

## Findings

1. **`ERROR` — Permissive `NAME = r"'(?P<name>[^\n]+?)'"` swallows cut entries, bare `\r` terminal overwrites, and `[myCustomAxiom]` on the same line into `entry.name` (`NB01`, `NB05`).**
   - **File & line**: `after/dualscale/lean-niemeier/check_axioms.py:51,55-59,78-80` (also refutes `check_axioms.py:7-12,24-28,34-35`, `after/docs/README_lean_niemeier_paragraph.md:10-13`, `after/docs/DISCOVERIES_ix2_first_item.md:5`).
   - **Commands & exit codes**:
     - `NB01` (`rc=0`, `0.102s`):
       ```sh
       python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/after/dualscale/lean-niemeier/check_axioms.py \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/out/raw/step2_inputs/nb01_cut_plus_second_entry_same_line.log \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/after/dualscale/lean-niemeier/AXIOMS.txt
       ```
     - `NB05` (`rc=0`, `0.104s`):
       ```sh
       python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/after/dualscale/lean-niemeier/check_axioms.py \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/out/raw/step2_inputs/nb05_bare_cr_overwrite.log \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/after/dualscale/lean-niemeier/AXIOMS.txt
       ```
     Both print `PASS: 169 entries, identical to the ledger...`.
   - **Why**: `NAME` matches arbitrary single-line text up to a quote followed by `depends on axioms:` / `does not depend on any axioms`, relying solely on `if MENTIONS_AXIOMS.search(match.group("name")): continue` to detect two entries on one line. When the first entry on a line is cut before `"depends on axiom"` (or overwritten by a bare `\r`, preserved by `open(..., newline="")`), `NAME` absorbs `'...bad_cut' [myCustomAxiom] '...ok'` as a single theorem name, hiding `[myCustomAxiom]` from `STANDARD` checking and suppressing `LOOKS_LIKE_A_START`.
   - **What to change**: Restrict `NAME` to valid printed Lean identifiers (`r"'(?P<name>(?:«[^»\r\n]+»|[^'«»\s])+)'"` — spaces, brackets, and bare `\r` cannot appear outside `«...»` guillemets in Lean `Name` output) and reject bare `\r` not followed by `\n`.

2. **`ERROR` — `SORRY` (`r"sorryAx|declaration uses\W{0,3}sorry"`) misses line-wrapped (`NB03`, `W04`) and ANSI-colored (`W05`) Lean `declaration uses 'sorry'` warnings (`rc=0`), and never scans the ledger (`W08`).**
   - **File & line**: `after/dualscale/lean-niemeier/check_axioms.py:62,128` (refutes `check_axioms.py:22-23`, `after/docs/README_lean_niemeier_paragraph.md:14`, `after/docs/DISCOVERIES_ix2_first_item.md:5`).
   - **Commands & exit codes**:
     - `NB03` (`rc=0`, `0.095s`, `declaration uses\n  'sorry'`):
       ```sh
       python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/after/dualscale/lean-niemeier/check_axioms.py \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/out/raw/step2_inputs/nb03_wrapped_sorry_warning.log \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/after/dualscale/lean-niemeier/AXIOMS.txt
       ```
     - `W04` (`rc=0`, `0.093s`, `declaration\n  uses 'sorry'`) and `W05` (`rc=0`, `0.102s`, `declaration uses '\x1b[33msorry\x1b[0m'`):
       ```sh
       python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/after/dualscale/lean-niemeier/check_axioms.py \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/out/raw/step4_inputs/w04_wrapped_declaration_uses_sorry.log \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/after/dualscale/lean-niemeier/AXIOMS.txt
       ```
   - **Why**: In `declaration uses\n  'sorry'`, `\n  '` is 4 non-word characters (`> {0,3}`); in `declaration\n  uses 'sorry'`, `SORRY` requires a literal `' '` between `declaration` and `uses`; ANSI SGR sequences (`\x1b[33m`) contain `\w` characters (`33m`); and `SORRY.search` is run only on `output`, so `DualScale.Niemeier.unquoted_bad: [sorryAx]` in `AXIOMS.txt` (`W08`) also passes with `rc=0`.
   - **What to change**: Strip ANSI SGR sequences (or reject `\x1b`), use `SORRY = re.compile(r"sorryAx|declaration\s+uses\s+['`«\"\u2018\u201c]?sorry['`»\"\u2019\u201d]?")`, and reject any non-empty non-comment line in `ledger` outside parsed `ENTRY` spans.

3. **`ERROR` — Multi-line `\s+`/`\s*` in `ENTRY` accepts line breaks & blank lines after `'Name'` (`NB02`, `W01`), fuses two cut lines across a newline (`W06`), and accepts non-Lean spacing (`NB16`), while `e.file.endswith(AUDIT_FILE)` accepts spoofed `././FakeNiemeier/Audit.lean` (`NB04`) and `PREFIX` accepts double/zero `info:` (`W02`).**
   - **File & line**: `after/dualscale/lean-niemeier/check_axioms.py:48,50,53,56-58,113` (refutes `check_axioms.py:7-15,24-28,34-35`, `after/docs/README_lean_niemeier_paragraph.md:10-13`, `after/docs/DISCOVERIES_ix2_first_item.md:5`).
   - **Commands & exit codes**:
     - `NB02` (`rc=0`, `0.096s`, `'Name'\n\ndepends on axioms: ...`), `W06` (`rc=0`, `0.098s`, cut `info: ...: 'Other.cut_thm'\n` + `depends on axioms: [propext]\n`), `NB16` (`rc=0`, `0.096s`, blank lines inside `[...]` and zero spaces after `:`/`,`), `W02` (`rc=0`, `0.116s`, double and zero `info:`):
       ```sh
       python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/after/dualscale/lean-niemeier/check_axioms.py \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/out/raw/step4_inputs/w06_two_cut_lines_fused_across_newline.log \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/after/dualscale/lean-niemeier/AXIOMS.txt
       ```
     - `NB04` (`rc=0`, `0.094s`, `neg_ctrl_i` deleted from `Niemeier/Audit.lean` and printed by `././FakeNiemeier/Audit.lean`):
       ```sh
       python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/after/dualscale/lean-niemeier/check_axioms.py \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/out/raw/step2_inputs/nb04_spoofed_fakeniemeier_audit_path.log \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/after/dualscale/lean-niemeier/AXIOMS.txt
       ```
   - **What to change**:
     - Replace `NAME + r"\s+"` with `NAME + r" "` (no newline after `'Name'`).
     - Restrict list whitespace to single spaces or single newline + indentation (`r"(?: |\r?\n +)"`, forbidding blank lines `\n\n` and zero-space `:[` or `,a`).
     - Require exactly one `info: ` in `PREFIX` (either `info: <file>:<line>:<col>: ` or `<file>:<line>:<col>: info: `, not zero or two).
     - Match `AUDIT_FILE` on a path boundary: `e.file == AUDIT_FILE or e.file.endswith("/" + AUDIT_FILE)` (and when `output` contains prefixed build-log entries, do not treat unprefixed `e.file is None` lines as `Audit.lean`).

4. **`ERROR` — Clean inputs wrongly fail (`rc=1`) on file paths with spaces (`NC02`), non-axiom warnings containing `"does not depend"` (`NC06`) or wrapped column-0 quotes (`W10`), and valid guillemet names (`NC05`); conversely, indented + zero-width-space custom-axiom lines (`NB06`), cut lines with spaced paths (`W07`), and arbitrary non-comment ledger lines (`W08`) silently pass (`rc=0`).**
   - **File & line**: `after/dualscale/lean-niemeier/check_axioms.py:50,60-61,79,88-101,110` (and `after/lean_niemeier.yml:103-104`).
   - **Commands & exit codes**:
     - `NC02` (`rc=1`, `0.110s`, clean `build.log` at `/tmp/lean workspace/Niemeier/Audit.lean`):
       ```sh
       python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/after/dualscale/lean-niemeier/check_axioms.py \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/out/raw/step2_inputs/nc02_clean_filepath_with_space.log \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/after/dualscale/lean-niemeier/AXIOMS.txt
       ```
     - `NC06` (`rc=1`, `0.095s`, clean `build.log` with `warning: ...: expression does not depend on bound variable`) and `W10` (`rc=1`, `0.100s`, wrapped warning line starting with `'DualScale.Niemeier.old_fn' is deprecated`):
       ```sh
       python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/after/dualscale/lean-niemeier/check_axioms.py \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/out/raw/step2_inputs/nc06_clean_warning_prose_does_not_depend.log \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/after/dualscale/lean-niemeier/AXIOMS.txt
       ```
     - `NB06` (`rc=0`, `0.109s`, ` 'DualScale.Niemeier.LevelTwo.sneaky' depends\u200b on axioms: [myCustomAxiom]`):
       ```sh
       python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/after/dualscale/lean-niemeier/check_axioms.py \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/out/raw/step2_inputs/nb06_leading_space_zwsp_custom_axiom.out \
         /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/after/dualscale/lean-niemeier/AXIOMS.txt
       ```
   - **What to change**:
     - Allow spaces in `<file>` inside `PREFIX` (`[^\r\n:]+?\.lean` anchored after `^info: ` or `^`).
     - For the ledger `AXIOMS.txt` — and for direct `lake lean` output (`audit.out`, where `e.file is None` for all entries) — require **every** non-empty non-comment line to lie inside a matched `ENTRY` span (prefixing `built 2/2` at `AXIOMS.txt:182` with `# ` or stripping `built \d+/\d+` explicitly). That rejects `NB06`, `W08`, and all cut/indented/ZWSP lines in `audit.out` and `AXIOMS.txt` by whitelist rather than heuristic blacklist.
     - Once `NAME` is tightened per Finding 1, remove the `if MENTIONS_AXIOMS.search(match.group("name")): continue` workaround (allowing valid guillemet names like `NC05`), and in `build.log` mode do not apply `MENTIONS_AXIOMS` to `warning:` diagnostic lines (which `SORRY` still scans).

5. **`GAP` — 9 of 10 newly tested weakened/rule-removed copies of `check_axioms.py` (`NM01`–`NM09`) pass all 38 controls in `test_check_axioms.py`, and several control `needle`s can match for another reason.**
   - **File & line**: `after/dualscale/lean-niemeier/test_check_axioms.py:72-162`.
   - **Command & exit code**:
     ```sh
     python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/out/scripts/step3_controls_and_mutants.py
     ```
     Exit code: `1` (`NM01`–`NM09` survive `38/38` controls; Probes A, B, C documented in Step 3).
   - **What to change**: Add control cases and `MUTANTS` entries for: (1) a ledger `#` and `===` comment containing `'Some.commented' depends on axioms: [myAxiom]` (`NM01`); (2) a 4-axiom entry `[propext, Classical.choice, Quot.sound, myAxiom]` (`NM02`); (3) lookalike axiom `Classical.choice2` (`NM03`); (4) unquoted `does not depend` and `depend on axiom` without `:` (`NM04`); (5) build-log cut entry `OTHER + "'Other.cut' dep\n"` (`NM05`); (6) `<file>:<line>:<col>: info: ` prefix (`NM06`); (7) backtick-quoted ``declaration uses `sorry` `` and wrapped warning (`NM07`); (8) `././FakeNiemeier/Audit.lean` (`NM08`); (9) swapping entries near the middle/end (`NM09`). Tighten `needle` on `"unread line in the ledger"` (`"AXIOMS.txt:"`), `"missing entry"` (the deleted theorem's name), and `"Lean's warning for sorry"` (avoid requiring the missing closing quote).

6. **`NIT` — Documentation sentences in `check_axioms.py`, `README_lean_niemeier_paragraph.md`, and `DISCOVERIES_ix2_first_item.md` overstate what the script accepts/refuses, and both docs paragraphs omit `"or inside a name"`.**
   - **File & line**: `after/dualscale/lean-niemeier/check_axioms.py:7-15,22-35`, `after/docs/README_lean_niemeier_paragraph.md:10-15`, `after/docs/DISCOVERIES_ix2_first_item.md:5`.
   - **Command & exit code**:
     ```sh
     python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/out/scripts/step4_wording_audit.py
     ```
     Exit code: `1` (`8/10` probes).
   - **What to change**: After tightening the parser per Findings 1–4, update `check_axioms.py`'s docstring, `README.md`, and `DISCOVERIES.md` `(ix.2)` so every claim about accepted prefixes (`info: <file>...` and `<file>...: info:`), ledger comments (`AXIOMS.txt:182` `built 2/2`), names holding `"depends on axiom"`/`"does not depend"` (if kept), and unseen cuts matches the exact code behavior.

---

## Step 1: Earlier 14 Bad Inputs and 5 Clean Variants

- **Command run**:
  ```sh
  bash -o pipefail -c 'taskset -c 2,3 nice -n 19 python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/out/scripts/step1_attack_check_axioms.py | tee /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/out/raw/step1_attack_check_axioms.txt'
  ```
- **Exit code**: `0` (`19/19 matched sound expectation; 0 mismatch(es)`).
- **Time**: ~2.00 s total across 19 subprocess invocations (`0.093s`–`0.187s` per run).
- **Raw output**: `out/raw/step1_attack_check_axioms.txt` (generated inputs in `out/raw/step1_inputs/`).

All 6 bad inputs (`B01`–`B06`) that bypassed v1 `check_axioms.py` in `DELTA_REPORT.md` are now rejected (`rc=1`), `B07`–`B14` remain rejected (`rc=1`), and `C01`–`C05` remain accepted (`rc=0`).

| ID | Category | What Was Altered / Tested | Expected | Observed | Exit Code | First Line of Message (and First Detail) |
|---|---|---|---|---|---|---|
| `B01` | BAD | `'...row_components' depends on axioms: []` replacing `does not depend on any axioms` in `audit.out` | REJECT | FAIL (`0.119s`) | `1` | `FAIL: 2 problem(s)` (`1 line(s) look like an entry and could not be read as one (line 125)`) |
| `B02` | BAD | `info: ././Niemeier/LevelTwoTrace.lean:680:0: '...helper' depends on axioms: []` in `build.log` | REJECT | FAIL (`0.100s`) | `1` | `FAIL: 1 problem(s)` (`1 line(s) look like an entry and could not be read as one (line 1)`) |
| `B03` | BAD | Blank comma slot `[propext, , Classical.choice, Quot.sound]` in first entry | REJECT | FAIL (`0.104s`) | `1` | `FAIL: 2 problem(s)` (`1 line(s) look like an entry and could not be read as one (line 1)`) |
| `B04` | BAD | Appended truncated `'DualScale.Niemeier.LevelTwo.cut_entry' depends on axioms` (no `:`) | REJECT | FAIL (`0.098s`) | `1` | `FAIL: 1 problem(s)` (`1 line(s) look like an entry and could not be read as one (line 174)`) |
| `B05` | BAD | Appended truncated `'DualScale.Niemeier.LevelTwo.cut_entry' does not depend on any axiom` | REJECT | FAIL (`0.096s`) | `1` | `FAIL: 1 problem(s)` (`1 line(s) look like an entry and could not be read as one (line 174)`) |
| `B06` | BAD | Premature `]` + trailing custom axiom `[propext, Classical.choice, Quot.sound], myCustomAxiom]` | REJECT | FAIL (`0.102s`) | `1` | `FAIL: 2 problem(s)` (`1 line(s) look like an entry and could not be read as one (line 1)`) |
| `B07` | BAD | Missing closing bracket `]` on final entry | REJECT | FAIL (`0.118s`) | `1` | `FAIL: 2 problem(s)` (`1 line(s) look like an entry and could not be read as one (line 173)`) |
| `B08` | BAD | `sorryAx` in primed entry `'...bad_lemma''` of another file in `build.log` | REJECT | FAIL (`0.095s`) | `1` | `FAIL: 2 problem(s)` (`DualScale.Niemeier.LevelTwo.bad_lemma' (printed by ././Niemeier/LevelTwoTrace.lean): non-standard axiom(s) sorryAx`) |
| `B09` | BAD | `myCustomAxiom` wrapped over 3 lines in guillemet entry `'...«bad.lemma»'` of another file in `build.log` | REJECT | FAIL (`0.097s`) | `1` | `FAIL: 1 problem(s)` (`DualScale.Niemeier.LevelTwo.«bad.lemma» (printed by ././Niemeier/LevelTwoTrace.lean): non-standard axiom(s) myCustomAxiom`) |
| `B10` | BAD | Duplicated entry (`representationNumber_two_mul` printed twice) | REJECT | FAIL (`0.096s`) | `1` | `FAIL: 1 problem(s)` (`a name is printed twice`) |
| `B11` | BAD | Final entry replaced by `'...replacement_thm'` (count stays 169) | REJECT | FAIL (`0.093s`) | `1` | `FAIL: 2 problem(s)` (`DualScale.Niemeier.LevelTwo.neg_ctrl_i: in the ledger, not printed by the audit`) |
| `B12` | BAD | Output says `does not depend on any axioms` where ledger lists 3 axioms | REJECT | FAIL (`0.097s`) | `1` | `FAIL: 1 problem(s)` (`ledger says [propext, Classical.choice, Quot.sound], audit says []`) |
| `B13` | BAD | Appended `'DualScale.Niemeier.«τ's_thm.»''` with `[myCustomAxiom]` | REJECT | FAIL (`0.101s`) | `1` | `FAIL: 2 problem(s)` (`DualScale.Niemeier.«τ's_thm.»': non-standard axiom(s) myCustomAxiom`) |
| `B14` | BAD | Permuted axiom order `[Classical.choice, propext, Quot.sound]` | REJECT | FAIL (`0.098s`) | `1` | `FAIL: 1 problem(s)` (`ledger says [propext, Classical.choice, Quot.sound], audit says [Classical.choice, propext, Quot.sound]`) |
| `C01` | CLEAN | CRLF (`\r\n`) line endings in both output and ledger | ACCEPT | PASS (`0.097s`) | `0` | `PASS: 169 entries, identical to the ledger; 168 with no axiom other than propext, Classical.choice, Quot.sound; 1 with no axiom` |
| `C02` | CLEAN | 10 entries wrapped over 3–5 lines against unmodified `AXIOMS.txt` | ACCEPT | PASS (`0.096s`) | `0` | `PASS: 169 entries, identical to the ledger; 168 with no axiom other than propext, Classical.choice, Quot.sound; 1 with no axiom` |
| `C03` | CLEAN | 4 added valid entries (prime, double prime + `τ_φ`, guillemets with quote/space, guillemets with trailing dot) in both files | ACCEPT | PASS (`0.098s`) | `0` | `PASS: 173 entries, identical to the ledger; 171 with no axiom other than propext, Classical.choice, Quot.sound; 2 with no axiom` |
| `C04` | CLEAN | Build log with mixed Lake `info:` prefixes and standard-axiom entries from other files | ACCEPT | PASS (`0.097s`) | `0` | `PASS: 169 entries, identical to the ledger; 168 with no axiom other than propext, Classical.choice, Quot.sound; 1 with no axiom` |
| `C05` | CLEAN | `build_local.py` format (`=== Niemeier.Audit` header and `built 2/2` footer) vs `AXIOMS.txt` | ACCEPT | PASS (`0.187s`) | `0` | `PASS: 169 entries, identical to the ledger; 168 with no axiom other than propext, Classical.choice, Quot.sound; 1 with no axiom` |

---

## Step 2: New Grammar and Ledger Attacks

- **Command run**:
  ```sh
  bash -o pipefail -c 'taskset -c 2,3 nice -n 19 python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/out/scripts/step2_new_attacks.py | tee /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/out/raw/step2_new_attacks.txt'
  ```
- **Exit code**: `1` (**10 of 24** checks disagreed with the sound expectation: **7 of 16** new bad inputs passed with `rc=0`, and **3 of 6** new clean variants failed with `rc=1`; both real Lean outputs `R01`, `R02` passed with `rc=0`).
- **Time**: ~2.40 s total across 24 subprocess invocations (`0.093s`–`0.117s` per run).
- **Raw output**: `out/raw/step2_new_attacks.txt` (generated inputs in `out/raw/step2_inputs/`).

| ID | Category | What Was Altered / Tested | Expected | Observed | Exit Code | First Line of Message (and First Detail) |
|---|---|---|---|---|---|---|
| `R01` | REAL | `real_outputs/audit_direct_compile.out` against `AXIOMS.txt` | ACCEPT | PASS (`0.112s`) | `0` | `PASS: 169 entries, identical to the ledger; 168 with no axiom other than propext, Classical.choice, Quot.sound; 1 with no axiom` |
| `R02` | REAL | `real_outputs/audit_lake.out` against `AXIOMS.txt` | ACCEPT | PASS (`0.117s`) | `0` | `PASS: 169 entries, identical to the ledger; 168 with no axiom other than propext, Classical.choice, Quot.sound; 1 with no axiom` |
| `NB01` | BAD | Cut entry + `[myCustomAxiom]` on same line as a second entry in `build.log`: `info: ...: 'DualScale.Niemeier.LevelTwo.bad_cut' [myCustomAxiom] 'DualScale.Niemeier.LevelTwo.ok' depends on axioms: [propext]` | REJECT | **PASS** (`0.102s`) | **`0`** | `PASS: 169 entries, identical to the ledger; 168 with no axiom other than propext, Classical.choice, Quot.sound; 1 with no axiom` |
| `NB02` | BAD | Line break + blank line between `'Name'` and `depends on axioms:` (`'DualScale.Niemeier.representationNumber_two_mul'\n\ndepends on axioms: ...`) | REJECT | **PASS** (`0.096s`) | **`0`** | `PASS: 169 entries, identical to the ledger; 168 with no axiom other than propext, Classical.choice, Quot.sound; 1 with no axiom` |
| `NB03` | BAD | Wrapped Lean compiler warning `warning: ././Niemeier/RealZeroIntervals.lean:412:24: declaration uses\n  'sorry'` in `build.log` | REJECT | **PASS** (`0.095s`) | **`0`** | `PASS: 169 entries, identical to the ledger; 168 with no axiom other than propext, Classical.choice, Quot.sound; 1 with no axiom` |
| `NB04` | BAD | Deleted `neg_ctrl_i` from `Niemeier/Audit.lean` in `build.log`, printed instead by `././FakeNiemeier/Audit.lean:1:0:` | REJECT | **PASS** (`0.094s`) | **`0`** | `PASS: 169 entries, identical to the ledger; 168 with no axiom other than propext, Classical.choice, Quot.sound; 1 with no axiom` |
| `NB05` | BAD | Bare CR (`\r`) hiding `'...hidden' [myCustomAxiom]\r'...shown' depends on axioms: [propext]` in `build.log` | REJECT | **PASS** (`0.104s`) | **`0`** | `PASS: 169 entries, identical to the ledger; 168 with no axiom other than propext, Classical.choice, Quot.sound; 1 with no axiom` |
| `NB06` | BAD | Leading space + zero-width space (`\u200b`) inside ` 'DualScale.Niemeier.LevelTwo.sneaky' depends\u200b on axioms: [myCustomAxiom]` | REJECT | **PASS** (`0.109s`) | **`0`** | `PASS: 169 entries, identical to the ledger; 168 with no axiom other than propext, Classical.choice, Quot.sound; 1 with no axiom` |
| `NB07` | BAD | Two complete entries on one line, identically in both output and ledger | REJECT | FAIL (`0.100s`) | `1` | `FAIL: 2 problem(s)` (`1 line(s) look like an entry and could not be read as one` in both files) |
| `NB08` | BAD | Two leading spaces before first audited entry | REJECT | FAIL (`0.098s`) | `1` | `FAIL: 2 problem(s)` (`1 line(s) look like an entry and could not be read as one (line 1)`) |
| `NB09` | BAD | Entry in `build.log` with `error:` in place of `info:` and `[myCustomAxiom]` | REJECT | FAIL (`0.098s`) | `1` | `FAIL: 1 problem(s)` (`1 line(s) look like an entry and could not be read as one (line 1)`) |
| `NB10` | BAD | Tab (`\t`) and NBSP (`\u00a0`) inside `depends\ton\u00a0axioms:` | REJECT | FAIL (`0.097s`) | `1` | `FAIL: 2 problem(s)` (`1 line(s) look like an entry and could not be read as one (line 1)`) |
| `NB11` | BAD | Upper-case `DEPENDS ON AXIOMS:` in both output and ledger | REJECT | FAIL (`0.093s`) | `1` | `FAIL: 2 problem(s)` (`1 line(s) look like an entry and could not be read as one` in both files) |
| `NB12` | BAD | Cyrillic `'\u043e'` homoglyph in `prоpext`, identically in both output and ledger | REJECT | FAIL (`0.096s`) | `1` | `FAIL: 1 problem(s)` (`DualScale.Niemeier.representationNumber_two_mul: non-standard axiom(s) prоpext`) |
| `NB13` | BAD | Lookalike non-standard axioms `Classical.choice2`, `Quot.sound.x` in both output and ledger | REJECT | FAIL (`0.094s`) | `1` | `FAIL: 1 problem(s)` (`non-standard axiom(s) Classical.choice2, Quot.sound.x`) |
| `NB14` | BAD | Custom axiom between guillemets with spaces (`«my custom axiom»`) in both output and ledger | REJECT | FAIL (`0.096s`) | `1` | `FAIL: 2 problem(s)` (`1 line(s) look like an entry and could not be read as one` in both files) |
| `NB15` | BAD | Last entry commented out with `# ` in ledger while still printed in `audit.out` | REJECT | FAIL (`0.096s`) | `1` | `FAIL: 1 problem(s)` (`DualScale.Niemeier.LevelTwo.neg_ctrl_i: printed by the audit, not in the ledger`) |
| `NB16` | BAD | Blank lines inside `[...]` and zero spaces in `depends on axioms:[\n\npropext,\n\nClassical.choice,Quot.sound\n\n]` | REJECT | **PASS** (`0.096s`) | **`0`** | `PASS: 169 entries, identical to the ledger; 168 with no axiom other than propext, Classical.choice, Quot.sound; 1 with no axiom` |
| `NC01` | CLEAN | Clean `build.log` with harmless compiler warnings and standard-axiom entries from other files | ACCEPT | PASS (`0.094s`) | `0` | `PASS: 169 entries, identical to the ledger; 168 with no axiom other than propext, Classical.choice, Quot.sound; 1 with no axiom` |
| `NC02` | CLEAN | Clean `build.log` where file path has a space (`/tmp/lean workspace/Niemeier/Audit.lean:line:0: info: ...`) | ACCEPT | **FAIL** (`0.110s`) | **`1`** | `FAIL: 171 problem(s)` (`no '#print axioms' entry found`; `169 line(s) look like an entry and could not be read as one`) |
| `NC03` | CLEAN | Valid Lean names with mid-identifier primes, triple trailing primes, and guillemets holding quotes/brackets/colons | ACCEPT | PASS (`0.099s`) | `0` | `PASS: 172 entries, identical to the ledger; 170 with no axiom other than propext, Classical.choice, Quot.sound; 2 with no axiom` |
| `NC04` | CLEAN | Clean direct `lean` CLI diagnostic prefix (`Niemeier/Audit.lean:<line>:0: info: `) on all 169 entries | ACCEPT | PASS (`0.099s`) | `0` | `PASS: 169 entries, identical to the ledger; 168 with no axiom other than propext, Classical.choice, Quot.sound; 1 with no axiom` |
| `NC05` | CLEAN | Valid Lean guillemet theorem name `'DualScale.Niemeier.«value does not depend on basis»'` in both output and ledger | ACCEPT | **FAIL** (`0.094s`) | **`1`** | `FAIL: 2 problem(s)` (`1 line(s) look like an entry and could not be read as one` in both files) |
| `NC06` | CLEAN | Clean `build.log` with non-axiom warning `warning: ...: expression does not depend on bound variable 'x'` | ACCEPT | **FAIL** (`0.095s`) | **`1`** | `FAIL: 1 problem(s)` (`1 line(s) look like an entry and could not be read as one (line 1)`) |

---

## Step 3: Controls (`test_check_axioms.py`) and New Mutant Attempts

- **Direct control-suite execution**:
  - **Command**: `python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/after/dualscale/lean-niemeier/test_check_axioms.py`
  - **Exit code**: `0`
  - **Time**: `17.867s` wall (`Ran 4 tests in 17.639s ... OK`)
  - **Last lines of output**:
    ```text
    altered copy `different axioms than in the ledger accepted`: caught by 2 case(s), first: no axiom in the output where the ledger lists three
    altered copy `another order accepted`: caught by 1 case(s), first: two entries swapped
    altered copy `always PASS`: caught by 31 case(s), first: sorryAx in an existing entry
    controls: 38 cases (7 that must pass, 31 that must be rejected); 22 altered copies of the script
    ```
- **New mutant & needle-specificity harness**:
  - **Command**:
    ```sh
    bash -o pipefail -c 'taskset -c 2,3 nice -n 19 python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/out/scripts/step3_controls_and_mutants.py | tee /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/out/raw/step3_controls_and_mutants.txt'
    ```
  - **Exit code**: `1` (**9 of 10** new weakened/rule-removed copies of `check_axioms.py` survived all 38 controls uncaught).
  - **Time**: ~26.0 s total (`17.867s` subprocess run + ~`8.0s` across 10 new mutants and 3 needle probes).
  - **Raw output**: `out/raw/step3_controls_and_mutants.txt`.

### Table of 10 New Altered Copies (Distinct from the 22 in `test_check_axioms.py`)

| ID | Rule Weakened or Removed | One-Line Diff (`old` -> `new`) | Time | Caught? | Which Case Caught It |
|---|---|---|---|---|---|
| `NM01` | Remove ledger comment stripping (`#` and `===` rule deleted completely) | `ledger = strip_comments(handle.read())` -> `ledger = handle.read()` | `0.761s` | **NO (`0/38`)** | **None** |
| `NM02` | Check `STANDARD` only on the first 2 axioms of each entry (`entry.axioms[:2]`) | `for a in entry.axioms if a not in STANDARD` -> `for a in entry.axioms[:2] if a not in STANDARD` | `0.783s` | **NO (`0/38`)** | **None** |
| `NM03` | Weaken `STANDARD` check from exact set membership to prefix match | `if a not in STANDARD` -> `if not a.startswith(tuple(STANDARD))` | `0.892s` | **NO (`0/38`)** | **None** |
| `NM04` | Remove `does not depend` and singular/optional forms from `MENTIONS_AXIOMS` | `r"depends?\s+on\s+(?:any\s+)?axiom\|does\s+not\s+depend"` -> `r"depends\s+on\s+axioms:"` | `0.786s` | **NO (`0/38`)** | **None** |
| `NM05` | Remove `PREFIX` from `LOOKS_LIKE_A_START` (`info: file.lean:1:0: 'Name' dep` ignored) | `r"^" + PREFIX.replace(...) + r"'"` -> `r"^'"` | `0.771s` | **NO (`0/38`)** | **None** |
| `NM06` | Remove direct `lean` CLI `<file>:<line>:<col>: info: ` format from `PREFIX` | `:\d+:\d+: (?:info: )?)?` -> `:\d+:\d+: )?` | `0.832s` | **NO (`0/38`)** | **None** |
| `NM07` | Restrict `SORRY` compiler-warning rule to single quotes `'sorry'` only | `r"sorryAx\|declaration uses\W{0,3}sorry"` -> `r"sorryAx\|declaration uses 'sorry"` | `0.879s` | **NO (`0/38`)** | **None** |
| `NM08` | Remove `Niemeier/` directory constraint from `AUDIT_FILE` | `AUDIT_FILE = "Niemeier/Audit.lean"` -> `AUDIT_FILE = "Audit.lean"` | `0.767s` | **NO (`0/38`)** | **None** |
| `NM09` | Check entry order only on the first 2 entries (`got[:2]` vs `want[:2]`) | `[n for n, _ in got] != [n for n, _ in want]` -> `[n for n, _ in got[:2]] != [n for n, _ in want[:2]]` | `0.780s` | **NO (`0/38`)** | **None** |
| `NM10` | Remove `\r?` CRLF tolerance from `END_OF_LINE` | `END_OF_LINE = r"[ \t]*\r?$"` -> `END_OF_LINE = r"[ \t]*$"` | `0.790s` | **YES (`1/38`)** | `CRLF line ends in both files` |

### Cases Whose Expected Message (`needle`) Can Be Produced for Another Reason

- **`"unread line in the ledger"` (`test_check_axioms.py:127`, `needle = "could not be read as one"`)**: Omits the file label (`AXIOMS.txt` vs `audit.out`) and line number; Probe B (`holds=True`) confirmed that ignoring `unread_ledger` while reporting an unread line in `audit.out` satisfies `holds()`.
- **`"two entries on one line, the first with a custom axiom, in both files"` (`lines 122-123`, `needle = "could not be read as one"`)**: Probe A (`holds=True`) confirmed that under `END_OF_LINE = r""` (`MUTANTS[4]`), where the first entry `'Some.a' depends on axioms: [myAxiom]` **is** parsed as an entry rather than rejected as a two-entry line, the trailing `'Some.b' depends on axioms: ...` still matches `MENTIONS_AXIOMS` and produces `"could not be read as one"`.
- **`"build log, empty list in an entry of another file"` (`line 116`) and the other `"could not be read as one"` controls (`lines 114-126`)**: Omit count and line number (`1 line(s) ... (line ...)`), so failing to parse `clean` / `as_build_log(clean)` produces the same substring.
- **`"missing entry"` (`line 99`, `needle = "in the ledger, not printed by the audit"`)**: Emitted whenever any audited entry in `output` fails to parse (or 169 times if `got == []`), because `needle` omits the deleted theorem's name.
- **Brittle truncation needle on `"Lean's warning for sorry in a build log"` (`lines 95-97`, ``needle = "the text `declaration uses 'sorry` occurs"``)**: Hard-codes the missing closing quote from `SORRY`'s `found.group(0)`; Probe C (`holds=False`) confirmed that matching the closing `'` breaks the test.

---

## Step 4: Wording, Documentation Paragraphs, Workflow, and Real Outputs

- **Command run**:
  ```sh
  bash -o pipefail -c 'taskset -c 2,3 nice -n 19 python3 /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/out/scripts/step4_wording_audit.py | tee /mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/out/raw/step4_wording_audit.txt'
  ```
- **Exit code**: `1` (`8/10` probes exposed false prose claims or false rejections; `audit_direct_compile.out` and `audit_lake.out` verified byte-identical at `17,117` bytes each).
- **Time**: ~1.10 s total across 10 subprocess invocations (`0.093s`–`0.130s` per run).
- **Raw output**: `out/raw/step4_wording_audit.txt` (generated inputs in `out/raw/step4_inputs/`).

### 1. Sentence-by-Sentence Audit of `check_axioms.py` Docstring and `after/docs/`

| Source & Lines | Sentence / Claim on What the Script Accepts, Refuses, or Does Not See | True or False | Concrete Input Showing It |
|---|---|---|---|
| `check_axioms.py:7-13` | *"An entry is what Lean prints for `#print axioms`, and nothing else: at the start of a line, `'Name' depends on axioms: [a, b, c]` (one axiom or more; line breaks are allowed around the brackets and after the commas) / `'Name' does not depend on any axioms` with nothing after it on the line."* | **FALSE** | Accepts blank lines between `'Name'` and `depends` (`NB02`, `rc=0`) or `does not depend` (`W01`, `rc=0`), blank lines inside `[...]` + zero spaces in `:[a,b]` (`NB16`, `rc=0`), and cut fragments/bare `\r` inside `'Name'` (`NB01`, `NB05`, `rc=0`); rejects valid Lean guillemet names containing `"does not depend"` (`NC05`, `rc=1`). |
| `check_axioms.py:13-15` | *"Lake's prefix `info: <file>:<line>:<col>: ` is accepted, so a build log can be read as well; then only the entries printed by `Niemeier/Audit.lean` are compared with the ledger, and the entries printed by other files are still checked for non-standard axioms."* | **FALSE** (3 edge cases) | Fails on `<file>` paths with spaces (`NC02`, `rc=1`); compares `././FakeNiemeier/Audit.lean` with the ledger (`NB04`, `rc=0`); also accepts `<file>:<line>:<col>: info: ` (`NC04`, `rc=0`) and non-Lean double/zero `info:` (`W02`, `rc=0`). True for relative paths without spaces (`B08`, `B09`, `NC01`). |
| `check_axioms.py:19` | *"The check fails (exit code 1) if * the output contains no entry at all;"* | **TRUE** (slightly stronger) | Fails on `""` (`rc=1`) and also when `build.log` contains entries only from other files and 0 from `Niemeier/Audit.lean` (`W03`, `rc=1`, `no '#print axioms' entry found`). |
| `check_axioms.py:20-21` | *"* any entry of the output, whatever file printed it, depends on an axiom other than `propext`, `Classical.choice`, `Quot.sound` (this covers `sorryAx`);"* | **FALSE** when swallowed into `NAME` | True for parsed entries (`B08`, `B09`, `NB12`, `NB13`, `rc=1`), but `NB01` and `NB05` (`rc=0`) hide `[myCustomAxiom]` inside `entry.name` when a cut entry shares a line with another entry. |
| `check_axioms.py:22-23` | *"* the text `sorryAx`, or Lean's warning `declaration uses 'sorry'` (with any quoting of the last word), occurs anywhere in the output;"* | **FALSE** | Line-wrapped warnings `declaration uses\n  'sorry'` (`NB03`, `rc=0`) and `declaration\n  uses 'sorry'` (`W04`, `rc=0`) and ANSI-colored `'\x1b[33msorry\x1b[0m'` (`W05`, `rc=0`) pass silently. |
| `check_axioms.py:24-28` | *"* the output or the ledger holds something that looks like an entry and is not one: a line that starts with a quote (after Lake's prefix, if any) and is not the start of an entry, or the words 'depends on axiom' / 'does not depend' (in any case) outside an entry or inside a name. An empty list `[]`, an empty place between two commas, text after the closing bracket, two entries on one line and an entry cut in the middle all fall under this rule;"* | **FALSE** | `B01`–`B07` and `NB07`–`NB11` fail (`rc=1`), **but** cut entries starting with a quote pass when followed on the same line by a second entry (`NB01`, `rc=0`), when fused across a newline (`W06`, `rc=0`), or when Lake's `<file>` path contains a space (`W07`, `rc=0`). |
| `check_axioms.py:29-30` | *"* the entries of the output and those of the ledger differ: a name that is missing, a name that is new, a name printed twice, a different order, or a different list of axioms for the same name."* | **TRUE** (modulo `NB04`) | `B10`, `B11`, `B12`, `B14`, `NB15` all exit `1`; bypassed in `build.log` only via `././FakeNiemeier/Audit.lean` suffix spoofing (`NB04`, `rc=0`). |
| `check_axioms.py:31-32` | *"Lines of the ledger that start with `#` or `===` are comments. Both files are read as a whole, not line by line. A name may hold primes (Lean prints `'foo''` for `foo'`)."* | **TRUE** (incomplete on ledger comments) | `#`/`===` lines are blanked (`NB15`), multi-line and primed names work (`C02`, `C03`, `NC03`), **but** any other non-entry line without leading `'` or `MENTIONS_AXIOMS` (e.g. `AXIOMS.txt:182` `built 2/2`, or `DualScale.Niemeier.unquoted_bad: [sorryAx]` in `W08`, `rc=0`) is also silently ignored in the ledger. |
| `check_axioms.py:34-35` | *"What the rule on unread places does not see: a cut that leaves neither a quote at the start of a line nor one of the two phrases. The comparison with the ledger still sees a missing audited name."* | **FALSE** (incomplete) | Cuts that **do** leave a quote at the start of a line (and even one of the two phrases on the next line) are also missed in `NB01` (`rc=0`), `W06` (`rc=0`), and `W07` (`rc=0`). |
| `README_lean_niemeier_paragraph.md:10-14` | *"The script now accepts only the two shapes that Lean prints (see its docstring), checks the axioms of every entry whatever file printed it, and fails on a line that starts with a quote and is not an entry, on the words 'depends on axiom' or 'does not depend' outside an entry, and on `sorryAx` or Lean's warning for `sorry` anywhere. What it does not see is written in its docstring."* | **FALSE** | Refuted by `NB01`, `NB02`, `NB03`, `NB05`, `NB16`, `W01`, `W04`–`W07` (all `rc=0`); also omits `"or inside a name"` (`NC05`, `rc=1`). (Historical sentences on lines `2-10` and `15-19` are **TRUE**.) |
| `DISCOVERIES_ix2_first_item.md:5` | *"Second correction: an entry is one of the two shapes that Lean prints and must end its line; a line that starts with a quote and is not an entry is a failure, and so are the words 'depends on axiom' or 'does not depend' outside an entry, the text `sorryAx` and Lean's warning for `sorry`. What the script still does not see is written in its docstring."* | **FALSE** | Refuted by the exact same inputs (`NB01`–`NB03`, `NB05`, `NB16`, `W01`, `W04`–`W07`, all `rc=0`), and omits `"or inside a name"` (`NC05`, `rc=1`). (Summary of `DELTA_REPORT.md` on lines `3-5` is **TRUE**.) |

### 2. Workflow Audit (`after/lean_niemeier.yml`)

- **Are all calls in `after/lean_niemeier.yml` given inputs that the new grammar reads?**
  1. **Controls step (`lines 45-46`)**: `run: python3 test_check_axioms.py` inherits `defaults.run.working-directory: dualscale/lean-niemeier` (`line 40`). Tested directly in Step 3 (`rc=0`, `17.867s`).
  2. **Audit step (`lines 101-104`)**:
     ```yaml
     - name: Axioms of the theorems, against AXIOMS.txt
       run: |
         lake lean Niemeier/Audit.lean > "$RUNNER_TEMP/audit.out"
         python3 check_axioms.py "$RUNNER_TEMP/audit.out" AXIOMS.txt
     ```
     Tested against both real Lean outputs in `real_outputs/` (`R01`: `audit_direct_compile.out`, `rc=0`, `0.112s`; `R02`: `audit_lake.out`, `rc=0`, `0.117s`; the two files are byte-for-byte identical at `17,117` bytes, containing 167 single-line entries and 2 three-line wrapped entries with no `info:` prefix). Thus the new grammar reads the normal `lake lean Niemeier/Audit.lean` stdout cleanly.
- **Would a normal `lake lean Niemeier/Audit.lean` output with warnings from other files on stdout be refused wrongly?**
  - **In the CI workflow sequence (`lake build` at `line 82` followed by `lake lean Niemeier/Audit.lean` at `line 103`)**: `lake build` has already compiled all imported modules (`Bridge` through `LevelTwoTrace`) to `.olean` artifacts, so `lake lean Niemeier/Audit.lean` elaborates only `Niemeier/Audit.lean` and normally prints **no** warnings from other files (as seen in `real_outputs/audit_lake.out`).
  - **If `lake lean Niemeier/Audit.lean` is run when imported files are out of date (so Lake recompiles dependencies and emits their diagnostics on stdout)**:
    - **Ordinary single-line Lean warnings** (e.g. ``Niemeier/LevelTwoTrace.lean:42:8: warning: unused variable `x` [linter.unusedVariables]`` or deprecation warnings using backticks): **NOT refused** (`W09` -> `PASS`, `rc=0`), because neither `PREFIX` nor `LOOKS_LIKE_A_START` matches `warning:`.
    - **Three classes of harmless non-`sorry` warnings on stdout WOULD be refused wrongly (`rc=1`)**:
      1. Any warning (or linter note) whose prose contains `"does not depend"` or `"depends on axiom"` (`NC06` -> `FAIL`, `rc=1`, via `MENTIONS_AXIOMS`).
      2. Any multi-line warning whose wrapped continuation line begins at column 0 with a single quote `'` (`W10` -> `FAIL`, `rc=1`, via `LOOKS_LIKE_A_START`, because `PREFIX` is optional).
      3. Any warning mentioning an identifier whose name contains the substring `sorryAx` (e.g. `sorryAx_helper`, because `SORRY` has no word boundary).
  - **What could not be tested**: Live `lake lean` stdout/stderr routing when an imported module emits compiler warnings in Lean `v4.36.0` (whether Lake sends dependency-build warnings to `stdout` or `stderr` during `lake lean Niemeier/Audit.lean > audit.out`), because running `lake` or `lean` is prohibited by the review rules.

---

## Not checked

- Live execution of Lean 4 or `lake` (`lake build`, `lake lean Niemeier/Audit.lean`, and whether `lake lean` writes dependency-compilation warnings to `stdout` or `stderr` under `>` redirection) — prohibited by review rules.
- Live GitHub Actions execution of `after/lean_niemeier.yml` — prohibited (no network access).
- Full parent documents outside the provided excerpts in `after/docs/` and any files inside the git worktree (review scope restricted strictly to `/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/`).

---

## Limits of this review

- All tests used Python 3 standard library scripts only (`subprocess`, `re`, `unittest`, `importlib`, `tempfile`, `pathlib`) against the static files in `/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/after/` and `/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/real_outputs/`.
- Evaluation of `lake lean` warning formatting relies on the two provided `real_outputs/` files and static analysis/probing of `check_axioms.py`'s regular expressions rather than invoking the Lean v4.36.0 binary.
