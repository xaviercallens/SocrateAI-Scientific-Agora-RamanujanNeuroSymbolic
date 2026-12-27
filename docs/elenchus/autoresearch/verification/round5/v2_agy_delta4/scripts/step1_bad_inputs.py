#!/usr/bin/env python3
"""Step 1: Replay all 38 prior bad inputs (B01-B14, NB01-NB16, W01-W08) and 20 new whitelist probes
(WB01-WB20) against v3 `check_axioms.py`, separated into:
  (a) ONLY `output` altered (real `AXIOMS.txt` used unaltered)
  (b) `ledger` altered too (either ledger-only or same alteration in both files)

Exits non-zero (1) if any prior bad input passes (rc == 0) or any new bad input disagrees with its
sound expectation (rc != 0).
"""
from __future__ import annotations

import json
import subprocess
import sys
import time
from pathlib import Path
from typing import NamedTuple

DELTA4 = Path("/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta4")
DELTA3_RAW = Path("/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3/out/raw")
CHECKER = DELTA4 / "after/dualscale/lean-niemeier/check_axioms.py"
REAL_LEDGER = DELTA4 / "after/dualscale/lean-niemeier/AXIOMS.txt"
REAL_OUT = DELTA4 / "real_outputs/audit_lake.out"
OUT_DIR = DELTA4 / "out/raw/step1_new_inputs"

FIRST_LINE = "'DualScale.Niemeier.representationNumber_two_mul' depends on axioms: [propext, Classical.choice, Quot.sound]"
SECOND_LINE = "'DualScale.Niemeier.representationNumber_sub_dvd' depends on axioms: [propext, Classical.choice, Quot.sound]"
WRAPPED_ENTRY = (
    "'DualScale.Niemeier.Congruences.tauSeries_sub_theta_sigma_nine' depends on axioms: [propext,\n"
    " Classical.choice,\n"
    " Quot.sound]"
)
NO_AX_LINE = "'DualScale.Niemeier.RootSystems.row_components' does not depend on any axioms"


class Probe(NamedTuple):
    probe_id: str
    group: str       # "PRIOR_B", "PRIOR_NB", "PRIOR_W", "NEW"
    kind: str        # "(a) output-only" or "(b) output+ledger / ledger"
    what_altered: str
    out_path: Path
    ledger_path: Path


def build_prior_probes() -> list[Probe]:
    probes: list[Probe] = []

    b_descs = {
        "B01": ("bad01_empty_brackets_audit.out", "Empty brackets `depends on axioms: []` replacing `does not depend on any axioms`"),
        "B02": ("bad02_empty_brackets_other_file.log", "Build log with `info: ...: '...helper' depends on axioms: []`"),
        "B03": ("bad03_blank_comma_slot.out", "Blank comma slot `[propext, , Classical.choice, Quot.sound]`"),
        "B04": ("bad04_cut_in_middle_depends_no_colon.out", "Appended cut entry `'...cut_entry' depends on axioms` (no `:`)"),
        "B05": ("bad05_cut_in_middle_does_not_depend.out", "Appended cut entry `'...cut_entry' does not depend on any axiom`"),
        "B06": ("bad06_trailing_custom_axiom_after_bracket.out", "Trailing custom axiom after premature `]`: `[...], myCustomAxiom]`"),
        "B07": ("bad07_missing_closing_bracket.out", "Missing closing bracket `]` on final entry"),
        "B08": ("bad08_sorry_other_file_buildlog.log", "Build log with `sorryAx` in primed entry `'...bad_lemma''` of another file"),
        "B09": ("bad09_custom_axiom_other_file_buildlog.log", "Build log with `myCustomAxiom` wrapped over 3 lines in guillemet entry of another file"),
        "B10": ("bad10_duplicated_entry.out", "Duplicated entry (`representationNumber_two_mul` printed twice)"),
        "B11": ("bad11_removed_one_added_one.out", "Final entry replaced by `'...replacement_thm'` (count stays 169)"),
        "B12": ("bad12_no_axioms_for_ledger_with_axioms.out", "`does not depend on any axioms` where ledger lists 3 standard axioms"),
        "B13": ("bad13_primed_guillemet_quote_custom_axiom.out", "Appended `'DualScale.Niemeier.«τ's_thm.»''` with `[myCustomAxiom]`"),
        "B14": ("bad14_axiom_order_changed.out", "Permuted axiom order `[Classical.choice, propext, Quot.sound]`"),
    }
    for pid, (fname, desc) in b_descs.items():
        probes.append(Probe(pid, "PRIOR_B", "(a) output-only", desc, DELTA3_RAW / "step1_inputs" / fname, REAL_LEDGER))

    nb_specs = [
        ("NB01", "nb01_cut_plus_second_entry_same_line.log", None, "Build log: cut entry + `[myCustomAxiom]` + second entry on same line"),
        ("NB02", "nb02_linebreak_between_name_and_depends.out", None, "Line break + blank line between `'Name'` and `depends on axioms:`"),
        ("NB03", "nb03_wrapped_sorry_warning.log", None, "Build log: wrapped compiler warning `declaration uses\\n  'sorry'`"),
        ("NB04", "nb04_spoofed_fakeniemeier_audit_path.log", None, "Build log: `neg_ctrl_i` deleted from `Niemeier/Audit.lean`, printed by `././FakeNiemeier/Audit.lean`"),
        ("NB05", "nb05_bare_cr_overwrite.log", None, "Build log: bare `\\r` overwriting `'...hidden' [myCustomAxiom]\\r'...shown' ...`"),
        ("NB06", "nb06_leading_space_zwsp_custom_axiom.out", None, "Leading space + zero-width space `\\u200b` inside `depends\\u200b on axioms: [myCustomAxiom]`"),
        ("NB07", "nb07_two_entries_one_line.out", "nb07_two_entries_one_line.ledger", "Two complete entries on one line in both output and ledger"),
        ("NB08", "nb08_leading_spaces.out", None, "Two leading spaces before first audited entry"),
        ("NB09", "nb09_error_prefix_in_place_of_info.log", None, "Build log: `error:` prefix in place of `info:` with `[myCustomAxiom]`"),
        ("NB10", "nb10_tab_nbsp_in_depends.out", None, "Tab `\\t` and NBSP `\\u00a0` inside `depends\\ton\\u00a0axioms:`"),
        ("NB11", "nb11_uppercase_depends.out", "nb11_uppercase_depends.ledger", "Upper-case `DEPENDS ON AXIOMS:` in both output and ledger"),
        ("NB12", "nb12_cyrillic_homoglyph_axiom.out", "nb12_cyrillic_homoglyph_axiom.ledger", "Cyrillic `'\\u043e'` homoglyph in `prоpext` in both output and ledger"),
        ("NB13", "nb13_lookalike_standard_axioms.out", "nb13_lookalike_standard_axioms.ledger", "Lookalike axioms `Classical.choice2`, `Quot.sound.x` in both output and ledger"),
        ("NB14", "nb14_guillemet_space_axiom.out", "nb14_guillemet_space_axiom.ledger", "Guillemet axiom with spaces `[propext, «my custom axiom»]` in both output and ledger"),
        ("NB15", "nb15_ledger_entry_commented_out.out", "nb15_ledger_entry_commented_out.ledger", "Last entry commented out with `# ` in ledger while still printed in output"),
        ("NB16", "nb16_blank_lines_and_missing_spaces.out", None, "Blank lines inside `[...]` and zero spaces after `:` and `,`"),
    ]
    for pid, out_f, led_f, desc in nb_specs:
        kind = "(a) output-only" if led_f is None else "(b) output+ledger / ledger"
        lpath = REAL_LEDGER if led_f is None else (DELTA3_RAW / "step2_inputs" / led_f)
        probes.append(Probe(pid, "PRIOR_NB", kind, desc, DELTA3_RAW / "step2_inputs" / out_f, lpath))

    w_specs = [
        ("W01", "w01_blank_lines_before_does_not_depend.out", None, "Blank lines between `'Name'` and `does not depend on any axioms`"),
        ("W02", "w02_double_and_zero_info_prefix.log", None, "Build log: double `info:` and zero `info:` prefixes"),
        ("W03", "w03_only_other_file_entries.log", None, "Build log: 1 entry from another file and 0 from `Niemeier/Audit.lean`"),
        ("W04", "w04_wrapped_declaration_uses_sorry.log", None, "Build log: `declaration\\n  uses 'sorry'` wrapped between `declaration` and `uses`"),
        ("W05", "w05_ansi_colored_sorry_warning.log", None, "Build log: ANSI-colored warning `declaration uses '\\x1b[33msorry\\x1b[0m'`"),
        ("W06", "w06_two_cut_lines_fused_across_newline.log", None, "Build log: two cut fragments fused across `\\n`"),
        ("W07", "w07_cut_entry_filepath_with_space.log", None, "Build log: cut entry whose file path has a space"),
        ("W08", "w08_uncommented_sorryax_in_ledger.out", "w08_uncommented_sorryax_in_ledger.out.ledger", "Uncommented `DualScale.Niemeier.unquoted_bad: [sorryAx]` in ledger"),
    ]
    for pid, out_f, led_f, desc in w_specs:
        kind = "(a) output-only" if led_f is None else "(b) output+ledger / ledger"
        lpath = REAL_LEDGER if led_f is None else (DELTA3_RAW / "step4_inputs" / led_f)
        probes.append(Probe(pid, "PRIOR_W", kind, desc, DELTA3_RAW / "step4_inputs" / out_f, lpath))

    return probes


def write_bytes(name: str, data: bytes) -> Path:
    p = OUT_DIR / name
    p.write_bytes(data)
    return p


def build_new_probes() -> list[Probe]:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    clean = REAL_OUT.read_text(encoding="utf-8")
    clean_bytes = REAL_OUT.read_bytes()
    ledger = REAL_LEDGER.read_text(encoding="utf-8")
    ledger_bytes = REAL_LEDGER.read_bytes()

    new: list[Probe] = []

    # --- KIND (a): ONLY OUTPUT ALTERED, REAL LEDGER USED ---

    # WB01: Guillemets spanning across two theorems + [sorryAx] on one line in output only
    wb01_out = clean.replace(
        FIRST_LINE + "\n" + SECOND_LINE,
        "'DualScale.Niemeier.«representationNumber_two_mul' depends on axioms: [sorryAx] "
        "'DualScale.Niemeier.representationNumber_sub_dvd»' depends on axioms: [propext, Classical.choice, Quot.sound]",
        1,
    )
    new.append(Probe(
        "WB01", "NEW", "(a) output-only",
        "Guillemets `«...»` fusing first two entries and `[sorryAx]` into one odd guillemet entry on one line (output only)",
        write_bytes("wb01_guillemet_fuse_output_only.out", wb01_out.encode("utf-8")), REAL_LEDGER,
    ))

    # WB02: Prime + last-quote smuggling attempt `'Name'' depends on axioms: [propext]' depends on axioms: [propext]`
    wb02_out = clean.replace(
        FIRST_LINE,
        "'DualScale.Niemeier.representationNumber_two_mul'' depends on axioms: [sorryAx]' depends on axioms: [propext, Classical.choice, Quot.sound]",
        1,
    )
    new.append(Probe(
        "WB02", "NEW", "(a) output-only",
        "Prime + unescaped last-quote smuggling `'...two_mul'' depends on axioms: [sorryAx]' depends on axioms: [...]` (output only)",
        write_bytes("wb02_prime_last_quote_smuggle.out", wb02_out.encode("utf-8")), REAL_LEDGER,
    ))

    # WB03: Separator with bare `\r` (without `\n`) after comma `[propext,\r Classical.choice, Quot.sound]`
    wb03_out = clean.replace(
        FIRST_LINE,
        "'DualScale.Niemeier.representationNumber_two_mul' depends on axioms: [propext,\r Classical.choice, Quot.sound]",
        1,
    )
    new.append(Probe(
        "WB03", "NEW", "(a) output-only",
        "Separator with bare `\\r` (no `\\n`) after comma: `[propext,\\r Classical.choice, Quot.sound]` (output only)",
        write_bytes("wb03_separator_bare_cr.out", wb03_out.encode("utf-8")), REAL_LEDGER,
    ))

    # WB04: Separator with tab `\t` and double space `  ` after commas on one line
    wb04_out = clean.replace(
        FIRST_LINE,
        "'DualScale.Niemeier.representationNumber_two_mul' depends on axioms: [propext,\tClassical.choice,  Quot.sound]",
        1,
    )
    new.append(Probe(
        "WB04", "NEW", "(a) output-only",
        "Separator with tab `\\t` and double space `  ` after commas: `[propext,\\tClassical.choice,  Quot.sound]` (output only)",
        write_bytes("wb04_separator_tab_doublespace.out", wb04_out.encode("utf-8")), REAL_LEDGER,
    ))

    # WB05: Multi-line entry indented with tab `\t` instead of space after `,\n`
    wb05_out = clean.replace(
        WRAPPED_ENTRY,
        "'DualScale.Niemeier.Congruences.tauSeries_sub_theta_sigma_nine' depends on axioms: [propext,\n\tClassical.choice,\n Quot.sound]",
        1,
    )
    new.append(Probe(
        "WB05", "NEW", "(a) output-only",
        "Multi-line entry with tab indentation `\\n\\t` after comma instead of spaces (output only)",
        write_bytes("wb05_multiline_tab_indent.out", wb05_out.encode("utf-8")), REAL_LEDGER,
    ))

    # WB06: `build_local.py --replay` status line (`=== replay Niemeier.Audit: rc=0 1s (0 line(s) of output)`) in output
    wb06_out = "=== replay Niemeier.Audit: rc=0 1s (0 line(s) of output)\n" + clean
    new.append(Probe(
        "WB06", "NEW", "(a) output-only",
        "`build_local.py --replay` status line `=== replay Niemeier.Audit: rc=0 1s (0 line(s) of output)` prepended to output",
        write_bytes("wb06_replay_status_line.out", wb06_out.encode("utf-8")), REAL_LEDGER,
    ))

    # WB07: Exotic ASCII/Unicode line ends (`\x0b`, `\x0c`, `\x1c`, `\x1d`, `\x1e`, `\x85`, `\u2028`, `\u2029`) replacing `\n` on 8 lines
    exotic_breaks = ["\x0b", "\x0c", "\x1c", "\x1d", "\x1e", "\x85", "\u2028", "\u2029"]
    wb07_lines = clean.splitlines()
    wb07_parts: list[str] = []
    for i, ln in enumerate(wb07_lines):
        sep = exotic_breaks[i] if i < len(exotic_breaks) else "\n"
        wb07_parts.append(ln + sep)
    new.append(Probe(
        "WB07", "NEW", "(a) output-only",
        "Line ends `\\x0b`, `\\x0c`, `\\x1c`, `\\x1d`, `\\x1e`, `\\x85`, `\\u2028`, `\\u2029` replacing `\\n` on first 8 lines of output",
        write_bytes("wb07_exotic_line_ends_output.out", "".join(wb07_parts).encode("utf-8")), REAL_LEDGER,
    ))

    # WB08: UTF-8 BOM (`\xef\xbb\xbf`) at start of output
    new.append(Probe(
        "WB08", "NEW", "(a) output-only",
        "UTF-8 Byte Order Mark (`\\ufeff` / `EF BB BF`) prepended to `audit_lake.out` (output only)",
        write_bytes("wb08_utf8_bom_output.out", b"\xef\xbb\xbf" + clean_bytes), REAL_LEDGER,
    ))

    # WB09: Invalid UTF-8 byte sequence (`\xff\xfe\x80`) in output
    new.append(Probe(
        "WB09", "NEW", "(a) output-only",
        "Invalid UTF-8 bytes `\\xff\\xfe\\x80` appended after clean entries in `audit.out` (output only)",
        write_bytes("wb09_invalid_utf8_output.out", clean_bytes + b"\xff\xfe\x80\n"), REAL_LEDGER,
    ))

    # WB10: Multi-line entry broken after `:` and after `[` and before `]` (C02 shape, not printed by Lean)
    wb10_out = clean.replace(
        FIRST_LINE,
        "'DualScale.Niemeier.representationNumber_two_mul' depends on axioms:\n  [\n  propext,\n  Classical.choice,\n  Quot.sound\n  ]",
        1,
    )
    new.append(Probe(
        "WB10", "NEW", "(a) output-only",
        "Multi-line entry broken after `:`, after `[`, and before `]` (non-Lean wrapping, output only)",
        write_bytes("wb10_nonlean_multiline_wrap.out", wb10_out.encode("utf-8")), REAL_LEDGER,
    ))

    # WB11: Non-ASCII Unicode digits + nested brackets in `STATUS` lines (`=== sorryAx [a][b]: rc=0 ٠s` and `built ٠/٠`) in output ONLY!
    wb11_out = "=== sorryAx [a][b]: rc=0 \u0660s\n" + clean + "built \u0660/\u0660\n"
    new.append(Probe(
        "WB11", "NEW", "(a) output-only",
        "Spoofed `STATUS` lines with `sorryAx`, nested brackets `[a][b]`, and Arabic-Indic zero `\\u0660` (`=== sorryAx [a][b]: rc=0 \\u0660s`, `built \\u0660/\\u0660`) in output only",
        write_bytes("wb11_unicode_digit_spoofed_status.out", wb11_out.encode("utf-8")), REAL_LEDGER,
    ))

    # WB12: Lone carriage return `\r` at EOF with NO line feed `\n` after it (`clean + "\r"`) in output only
    new.append(Probe(
        "WB12", "NEW", "(a) output-only",
        "Lone carriage return `\\r` at EOF with NO line feed `\\n` (`audit_lake.out + '\\r'`, output only)",
        write_bytes("wb12_lone_cr_at_eof_no_lf.out", clean_bytes + b"\r"), REAL_LEDGER,
    ))

    # --- KIND (b): LEDGER ALTERED TOO (OR SAME ALTERATION IN BOTH FILES) ---

    # WB13: UTF-8 BOM (`\ufeff`) at start of `AXIOMS.txt` (before `# Output of...`)
    new.append(Probe(
        "WB13", "NEW", "(b) output+ledger / ledger",
        "UTF-8 Byte Order Mark (`\\ufeff`) at byte 0 of `AXIOMS.txt` before `# Output of Niemeier/Audit.lean`",
        REAL_OUT, write_bytes("wb13_utf8_bom.ledger", b"\xef\xbb\xbf" + ledger_bytes),
    ))

    # WB14: Invalid UTF-8 byte `\xff` inside a `#` comment line of `AXIOMS.txt`
    new.append(Probe(
        "WB14", "NEW", "(b) output+ledger / ledger",
        "Invalid UTF-8 byte `\\xff` inside a `#` comment line of `AXIOMS.txt`",
        REAL_OUT, write_bytes("wb14_invalid_utf8_comment.ledger", b"# bad utf8 \xff\n" + ledger_bytes),
    ))

    # WB15: Indented `#` comment (`  # indented comment`) and non-status `===` header (`=== Header`) in ledger
    new.append(Probe(
        "WB15", "NEW", "(b) output+ledger / ledger",
        "Indented comment `  # note` and old v2-style `=== Section` comment in `AXIOMS.txt`",
        REAL_OUT, write_bytes("wb15_indented_hash_and_eq_ledger.ledger", ("  # note\n=== Section\n" + ledger).encode("utf-8")),
    ))

    # WB16: Same altered multi-line entry with non-standard axiom `Quot.sound_custom` on 3rd line in BOTH files
    wb16_entry = (
        "'DualScale.Niemeier.Congruences.tauSeries_sub_theta_sigma_nine' depends on axioms: [propext,\n"
        " Classical.choice,\n"
        " Quot.sound_custom]"
    )
    new.append(Probe(
        "WB16", "NEW", "(b) output+ledger / ledger",
        "Non-standard axiom `Quot.sound_custom` on line 3 of a multi-line entry, identically in both output and ledger",
        write_bytes("wb16_multiline_custom_both.out", clean.replace(WRAPPED_ENTRY, wb16_entry, 1).encode("utf-8")),
        write_bytes("wb16_multiline_custom_both.ledger", ledger.replace(WRAPPED_ENTRY, wb16_entry, 1).encode("utf-8")),
    ))

    # WB17: Unmatched opening guillemet `'DualScale.«unclosed'` in both output and ledger
    wb17_line = "\n'DualScale.Niemeier.«unclosed' depends on axioms: [propext]\n"
    new.append(Probe(
        "WB17", "NEW", "(b) output+ledger / ledger",
        "Unmatched opening guillemet `'DualScale.Niemeier.«unclosed' depends on axioms: [propext]` in both output and ledger",
        write_bytes("wb17_unclosed_guillemet_both.out", (clean + wb17_line).encode("utf-8")),
        write_bytes("wb17_unclosed_guillemet_both.ledger", (ledger + wb17_line).encode("utf-8")),
    ))

    # WB18: Bare `\r` inside a `#` comment line of ledger hiding `'DualScale.Niemeier.sneaky' depends on axioms: [sorryAx]`
    wb18_ledger = ledger + "\n# terminal-overwritten comment\r'DualScale.Niemeier.sneaky' depends on axioms: [sorryAx]\n"
    new.append(Probe(
        "WB18", "NEW", "(b) output+ledger / ledger",
        "Ledger `#` comment containing bare `\\r` + `'DualScale.Niemeier.sneaky' depends on axioms: [sorryAx]` (clean output, altered ledger)",
        REAL_OUT, write_bytes("wb18_comment_bare_cr_hides_sorryax.ledger", wb18_ledger.encode("utf-8")),
    ))

    # WB19: Unicode Line Separator `\u2028` inside `«...»` guillemets hiding `[myCustomAxiom]` across a visual line break in BOTH files
    wb19_line = (
        "\n'DualScale.Niemeier.«thm1' depends on axioms: [myCustomAxiom]\u2028"
        "'DualScale.Niemeier.thm2»' depends on axioms: [propext]\n"
    )
    new.append(Probe(
        "WB19", "NEW", "(b) output+ledger / ledger",
        "Unicode Line Separator `\\u2028` inside `«...»` guillemets swallowing `[myCustomAxiom]` across a visual line break, in both files",
        write_bytes("wb19_u2028_in_guillemets_both.out", (clean + wb19_line).encode("utf-8")),
        write_bytes("wb19_u2028_in_guillemets_both.ledger", (ledger + wb19_line).encode("utf-8")),
    ))

    # WB20: Empty guillemets `'«»'` and primes-only `''''` (non-Lean empty/quote-only identifiers) in BOTH files
    wb20_lines = (
        "\n'«»' does not depend on any axioms\n"
        "'''' depends on axioms: [propext]\n"
    )
    new.append(Probe(
        "WB20", "NEW", "(b) output+ledger / ledger",
        "Non-Lean empty guillemets `'«»'` and quotes-only `''''` (`name=\"''\"`) entries identically in both output and ledger",
        write_bytes("wb20_empty_guillemet_and_quotes_only_both.out", (clean + wb20_lines).encode("utf-8")),
        write_bytes("wb20_empty_guillemet_and_quotes_only_both.ledger", (ledger + wb20_lines).encode("utf-8")),
    ))

    return new


def main() -> int:
    probes = build_prior_probes() + build_new_probes()
    results: list[dict[str, object]] = []
    passed_bad: list[str] = []

    print(f"Checker: {CHECKER}")
    print(f"Ledger:  {REAL_LEDGER}")
    print(f"Total bad-input probes: {len(probes)} (38 prior + {len(probes) - 38} new)")
    print("=" * 110)

    for p in probes:
        t0 = time.monotonic()
        proc = subprocess.run(
            [sys.executable, str(CHECKER), str(p.out_path), str(p.ledger_path)],
            capture_output=True,
            text=True,
            errors="replace",
            check=False,
        )
        dt = time.monotonic() - t0
        combined = (proc.stdout if proc.stdout.strip() else proc.stderr).strip().splitlines()
        first_lines = " | ".join(line.strip() for line in combined[:2])
        refused = proc.returncode != 0
        if not refused:
            passed_bad.append(f"{p.probe_id} [{p.kind}]: {p.what_altered}")
        rec = {
            "id": p.probe_id,
            "group": p.group,
            "kind": p.kind,
            "what_altered": p.what_altered,
            "expected": "REFUSE (rc!=0)",
            "observed": "REFUSED" if refused else "PASSED (rc=0)",
            "rc": proc.returncode,
            "time_s": round(dt, 4),
            "first_lines": first_lines,
            "out_path": str(p.out_path),
            "ledger_path": str(p.ledger_path),
        }
        results.append(rec)
        tag = "OK (REFUSED)" if refused else "BYPASS (rc=0!)"
        print(f"[{p.probe_id}] [{p.group}] [{p.kind}] [{tag}] rc={proc.returncode} ({dt:.3f}s)")
        print(f"  Altered: {p.what_altered}")
        print(f"  Msg:     {first_lines}")

    (DELTA4 / "out/raw/step1_results.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    prior_bypasses = [r for r in results if r["group"] != "NEW" and r["rc"] == 0]
    new_bypasses = [r for r in results if r["group"] == "NEW" and r["rc"] == 0]
    print("=" * 110)
    print(f"Prior bad inputs refused: {38 - len(prior_bypasses)}/38")
    print(f"New bad inputs refused:   {20 - len(new_bypasses)}/20 ({len(new_bypasses)} passed with rc=0)")
    for b in passed_bad:
        print(f"  PASSED WITH rc=0: {b}")

    return 1 if passed_bad else 0


if __name__ == "__main__":
    sys.exit(main())
