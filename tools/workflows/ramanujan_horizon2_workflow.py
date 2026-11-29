"""
tools/workflows/ramanujan_horizon2_workflow.py
==============================================
Top-tier Socratic Elenchus Multi-Agent Workflow for:
  - Horizon 1 Milestone M2 & M3 Completion (Legacy MockTheta/ContinuedFraction
    remediation, merged origin/main HoloAlg & Math c_eff sign + rfl + hygiene
    remediation, Dual CI Lake profile, 44-paper corpus BibTeX)
  - Horizon 2 Exact Kernel Core (`RamanujanHorizon2Core.lean` — standalone
    Init-only Lean 4.33.1, `MATHESIS-GATE: allow=propext`, 0 axioms, 0 sorry,
    0 vacuity):
      1. Dyson Rank & Andrews-Garvan Crank mod 5/7/11 (with neg_ctrl proving
         Dyson rank fails mod 11 on p(6)=11 while Crank succeeds!)
      2. Universal Glaisher's Partition Theorem (`∀ d ≥ 2, ∀ len : Nat`)
         generalizing Euler's Odd=Distinct theorem over exact FPS
      3. 5th-Order & 7th-Order Mock Theta Functions (Lost Notebook Parts I-II)
         + Ramanujan's 5th-order identity `χ_0(q) = 2 F_0(q) - φ_0(-q)`
      4. General Level-N Ono Theorem 1.64-1.65 & Cusp-Order Algebra (`∀ a b N c`)
         + Planned Horizon 2 Negative Controls (`neg_ctrl_saddlepoint_*`,
         `neg_ctrl_nb1_nb3_cusp0_negative_ceff`)
      5. Chudnovsky (1988) & Ramanujan Level-2 1/π Series (14/28-digit exact
         integer brackets + universal `∀ k` geometric convergence `< 2×10^{-14}`
         and `< 10^{-14}` for `k ≥ 1`)

Methodology — Socratic Elenchus (Prover -> Independent Skeptic -> Disjoint
Parallel Execution -> Live Lean 4.33.1 Kernel Gate -> Blind Auditor + Repair).
"""

import json
import os
import re
import subprocess
from pathlib import Path

REPO_ROOT = Path(WORKSPACES[0]) if WORKSPACES else Path.cwd()
_args = args if "args" in globals() and isinstance(args, dict) else {}
MAX_REPAIR_ROUNDS = min(max(int(_args.get("max_repair_rounds", 1)), 0), 2)
RESUME_STAGE1_PATH = _args.get("resume_stage1_path")
STAGE2_NOTES_PATH = _args.get("stage2_notes_path")

GUARDRAIL = (
    "\nMANDATORY REPO & ELENCHUS GUARDRAILS (AGENTS.md + Rules R1-R5):\n"
    "- NEVER read, glob, or dump `lean4/verify_*.lean`, `dualscale/lean/DualScale/Discovery/verify_*.lean`, "
    "`.lake/`, `inputs/`, `input/`, `docs/**/*.pdf`, `*.log`, or raw `namagiri.db` dumps.\n"
    "- NEVER run `lake build` or `lake update` (Mathlib `.lake/` is absent offline).\n"
    "- NEVER run `git commit` or `git rm`.\n"
    "- ONLY modify files strictly inside your assigned EXCLUSIVE FILE ALLOWLIST.\n"
    "- Enforce Epistemic Rules R1 (0 custom axioms), R2 (0 sorry), R3 (0 vacuity / Prop:=True / "
    "by trivial / bare by rfl tautologies / unused hypotheses / sign-inverted c_eff), "
    "R4 (verified citations only — NEVER invent arXiv IDs!), R5 (exact arithmetic certificates).\n"
    "- At the end of EVERY turn, ALWAYS call the `finish` tool with JSON matching the requested schema.\n"
)


def _run(cmd, timeout=300, env_extra=None):
    env = os.environ.copy()
    if env_extra:
        env.update(env_extra)
    proc = subprocess.run(
        cmd,
        cwd=str(REPO_ROOT),
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
        check=False,
    )
    return proc.returncode, proc.stdout


def _query_chroma(query: str, n: int = 3, collection: str = "all") -> list:
    venv_py = REPO_ROOT / ".venv/bin/python"
    if not venv_py.is_file():
        return [{"error": ".venv/bin/python not found"}]
    rc, out = _run(
        [str(venv_py), "src/literature/chroma_kb.py", "query", query, "--n", str(n), "--collection", collection],
        timeout=60,
    )
    if rc != 0:
        return [{"error": out[-300:]}]
    try:
        return json.loads(out)
    except Exception:
        return [{"raw": out[-300:]}]


def _verify_all() -> dict:
    checks = {}
    rc_gate, out_gate = _run(
        [
            "python3",
            "tools/mathesis-gate/mathesis_gate.py",
            "dualscale/lean/DualScale/Discovery",
            "--exclude", "verify_",
            "--exclude", "NormNumVerified",
            "--exclude", "Notebook",
        ],
        timeout=600,
    )
    counts = {}
    for m in re.finditer(r"(\w+\.lean):\s*(\d+)/(\d+)\s+footprint\(s\) as declared", out_gate):
        counts[m.group(1)] = {"verified": int(m.group(2)), "declared": int(m.group(3))}
    total_live = sum(v["verified"] for v in counts.values())
    checks["mathesis_gate_discovery_live"] = {
        "ok": rc_gate == 0 and "RamanujanHorizon2Core.lean" in counts and "RamanujanElenchusCanon.lean" in counts,
        "rc": rc_gate,
        "counts": counts,
        "total_live": total_live,
        "tail": out_gate[-1500:],
    }

    cmds = {
        "lean_h2_direct": (["lean", "dualscale/lean/DualScale/Discovery/RamanujanHorizon2Core.lean"], None),
        "audit_lean": (["python3", "dualscale/ci/audit_lean.py", "--root", "dualscale/lean/DualScale"], None),
        "mathesis_gate_strict": (
            ["python3", "tools/mathesis-gate/mathesis_gate.py", ".",
             "--lean-src", "dualscale/lean", "--exclude", "archive",
             "--exclude", "verify_", "--skip-footprints"],
            None,
        ),
        "audit_citations_v3": (
            ["python3", "dualscale/ci/audit_citations.py", "--paper-dir", "docs/v3_paper",
             "--bib", "dualscale/refs/bib/dualscale.bib"],
            None,
        ),
        "validate_refs": (["python3", "dualscale/ci/validate_refs.py"], None),
        "run_certificates": (["python3", "dualscale/ci/run_certificates.py"], None),
        "verify_qseries": (["python3", "dualscale/ci/verify_qseries.py"], None),
        "pytest": (["pytest", "-q"], {"PYTEST_DISABLE_PLUGIN_AUTOLOAD": "1"}),
    }
    for name, (cmd, env_extra) in cmds.items():
        rc, out = _run(cmd, timeout=300, env_extra=env_extra)
        checks[name] = {"ok": rc == 0, "rc": rc, "tail": out[-1200:]}

    rc_pre, out_pre = _run(
        ["python3", ".agents/skills/rigorous-math-workflow/scripts/preflight_audit.py", "--json"],
        timeout=300,
    )
    pre_json = {}
    try:
        pre_json = json.loads(out_pre)
    except Exception:
        pre_json = {"parse_error": out_pre[-600:]}
    pre_clean = (
        rc_pre == 0
        and pre_json.get("lean_core", {}).get("axiom_total") == 0
        and pre_json.get("lean_core", {}).get("sorry_total") == 0
        and len(pre_json.get("lean_core", {}).get("rfl_theorems", [1])) == 0
        and len(pre_json.get("lean_core", {}).get("suspicious_ceff_sign_files", [1])) == 0
        and len(pre_json.get("python_and_infra", {}).get("hardcoded_paths", [1])) == 0
    )
    checks["preflight_clean"] = {
        "ok": pre_clean,
        "rc": rc_pre,
        "active_tracks": pre_json.get("active_tracks"),
        "rfl_theorems": pre_json.get("lean_core", {}).get("rfl_theorems"),
        "suspicious_ceff_sign_files": pre_json.get("lean_core", {}).get("suspicious_ceff_sign_files"),
        "hardcoded_paths": pre_json.get("python_and_infra", {}).get("hardcoded_paths"),
        "tail": "" if pre_clean else json.dumps(pre_json.get("lean_core", {}))[-800:],
    }

    all_ok = all(v["ok"] for v in checks.values())
    return {"all_ok": all_ok, "counts": counts, "total_live": total_live, "checks": checks}


# ---------------------------------------------------------------------------
# STAGE 0 — Cross-Collection ChromaDB RAG Grounding & Preflight (0 LLM tokens)
# ---------------------------------------------------------------------------
phase("Stage 0: ChromaDB RAG Grounding + Preflight Diagnostics (Horizon 2 & M2-M3)")

rag_queries = [
    ("rank_crank", "Dyson rank Andrews Garvan crank partition congruences mod 5 7 11"),
    ("glaisher_rr_qseries", "Glaisher partition theorem Rogers Ramanujan Bailey lemma q-Pochhammer"),
    ("mock5_mock7", "fifth order mock theta functions chi_0 F_0 phi_0 seventh order Lost Notebook"),
    ("ono_cusp_sturm", "Ono Theorem 1.64 eta quotient cusp vanishing order Sturm bound Gamma_0"),
    ("chudnovsky_pi", "Chudnovsky Ramanujan-Sato series 1/pi 13591409 545140134 640320"),
]
rag_digest = {}
for key, q in rag_queries:
    lit = _query_chroma(q, n=3, collection="ramanujan_literature_v1")
    pri = _query_chroma(q, n=2, collection="ramanujan_primary_works_v1")
    rag_digest[key] = {
        "literature": [
            {
                "id": h.get("metadata", {}).get("arxiv_id"),
                "title": h.get("metadata", {}).get("title"),
                "page": h.get("metadata", {}).get("page"),
                "excerpt": h.get("excerpt", "")[:280],
            }
            for h in lit
        ],
        "primary": [
            {
                "source": h.get("metadata", {}).get("title"),
                "page": h.get("metadata", {}).get("page"),
                "excerpt": h.get("excerpt", "")[:280],
            }
            for h in pri
        ],
    }

rc_pre0, out_pre0 = _run(
    ["python3", ".agents/skills/rigorous-math-workflow/scripts/preflight_audit.py", "--json"],
    timeout=300,
)
pre0 = json.loads(out_pre0) if rc_pre0 == 0 else {"error": out_pre0[-500:]}
log(
    f"Stage 0 grounded: {len(rag_digest)} RAG packets | preflight rfl={pre0.get('lean_core', {}).get('rfl_theorems')} "
    f"| hardcoded_paths={pre0.get('python_and_infra', {}).get('hardcoded_paths')}"
)

# ---------------------------------------------------------------------------
# STAGE 1 — Prover / Thesis Architect (T2 Pro)
# ---------------------------------------------------------------------------
phase("Stage 1 (Elenchus Thesis): T2 Pro Horizon 2 Core & M2 Remediation Spec")

STAGE1_SCHEMA = {
    "type": "object",
    "properties": {
        "horizon2_lean_spec": {"type": "string"},
        "exact_numerical_formulas_verified": {
            "type": "object",
            "properties": {
                "mock5_chi0_identity": {"type": "string"},
                "chudnovsky_formula": {"type": "string"},
                "ramanujan_level2_pi_formula": {"type": "string"},
                "dyson_rank_and_crank_defs": {"type": "string"},
                "ono_cusp_order_formula": {"type": "string"},
            },
            "required": [
                "mock5_chi0_identity", "chudnovsky_formula", "ramanujan_level2_pi_formula",
                "dyson_rank_and_crank_defs", "ono_cusp_order_formula",
            ],
        },
        "m2_and_legacy_remediation_spec": {"type": "string"},
        "proposed_negative_controls": {"type": "array", "items": {"type": "string"}},
    },
    "required": [
        "horizon2_lean_spec",
        "exact_numerical_formulas_verified",
        "m2_and_legacy_remediation_spec",
        "proposed_negative_controls",
    ],
}

if RESUME_STAGE1_PATH and Path(RESUME_STAGE1_PATH).is_file():
    stage1_thesis = json.loads(Path(RESUME_STAGE1_PATH).read_text(encoding="utf-8"))
    log(
        f"Stage 1 resumed from {RESUME_STAGE1_PATH} (0 tokens): "
        f"{len(stage1_thesis.get('proposed_negative_controls', []))} negative controls proposed."
    )
else:
    stage1_thesis = await agent(
        prompt=(
            "You are the Stage 1 Elenchus Prover & Formalization Architect (T2 Pro).\n"
            "Using the ChromaDB RAG context and repository source files, design TWO exact specifications:\n\n"
            "PART 1 — `horizon2_lean_spec`: Exact, self-contained Lean 4.33.1 (`Init`-only, `MATHESIS-GATE: env=none`, "
            "`MATHESIS-GATE: allow=propext`, ZERO custom axioms, ZERO `sorry`, ZERO vacuity) specification for "
            "`dualscale/lean/DualScale/Discovery/RamanujanHorizon2Core.lean` (`namespace DualScale.RamanujanHorizon2Core`) "
            "covering 5 major Horizon 2 mathematical pillars:\n"
            "  (1) **Dyson Rank & Andrews–Garvan Crank (Domain D1 / M8):**\n"
            "      - Exact computable partition enumeration `partitionsOf (n : Nat) : List (List Nat)` (non-increasing "
            "positive parts summing to `n`), verified against exact `p(n)` (`partList`) for `n = 0..14`!\n"
            "      - Exact `dysonRank` (largest part minus number of parts) and exact `andrewsGarvanCrank` "
            "(Andrews-Garvan 1988: if `ω(λ) = 0` then `largest(λ)`, else `μ(λ) - ω(λ)` where `ω(λ)` = number of 1s "
            "and `μ(λ)` = number of parts strictly greater than `ω(λ)`).\n"
            "      - Universal theorems on rank/crank (e.g., `∀ n ≥ 1, dysonRank [n] = (n : Int) - 1`, "
            "`∀ n ≥ 1, dysonRank (List.replicate n 1) = 1 - (n : Int)`, `∀ n ≥ 2, andrewsGarvanCrank [n] = n`, "
            "`∀ n ≥ 1, andrewsGarvanCrank (List.replicate n 1) = -(n : Int)`).\n"
            "      - Kernel-proved equidistribution: Dyson rank splits `p(4)=5, p(9)=30, p(14)=135` equally mod 5 AND "
            "`p(5)=7, p(12)=77` equally mod 7; Andrews-Garvan crank splits `p(4)=5, p(9)=30` equally mod 5, "
            "`p(5)=7, p(12)=77` equally mod 7, AND **`p(6)=11` equally mod 11 (`[1,1,1,1,1,1,1,1,1,1,1]`)**!\n"
            "      - **Mandatory Negative Control `neg_ctrl_dyson_rank_fails_mod11`**: Dyson's rank FAILS to split "
            "`p(6)=11` equally mod 11 (distribution has non-uniform counts including 0 and 2)!\n"
            "  (2) **Universal Glaisher's Partition Theorem (`∀ d ≥ 2, ∀ len : Nat` — Domain D1/D2 / M6):**\n"
            "      - Formalize `FPS := Nat → Int` with `fpsMul`, `prodGeom (d : Nat)` (representing "
            "`∏_{m≥1} (1 + q^m + q^{2m} + ... + q^{(d-1)m})`, i.e., partitions where each part repeats `< d` times) "
            "and `prodNotDiv (d : Nat)` (representing `∏_{k≥1, d ∤ k} 1/(1 - q^k)`, i.e., parts not divisible by `d`).\n"
            "      - Prove **UNIVERSALLY** `∀ (d : Nat), 2 ≤ d → ∀ (len : Nat), ...` that `prodGeom d` and `prodNotDiv d` "
            "agree at every coefficient (using exact FPS cancellation `(1 - q^m)(1 + q^m + ... + q^{(d-1)m}) = 1 - q^{dm}` "
            "and `prodAllMinus` / `prodDilatedMinus` telescoping)! Also instantiate at `d = 2` (Euler!), `d = 3`, `d = 4`, `d = 5`.\n"
            "      - **Mandatory Negative Control `neg_ctrl_glaisher_d1_degenerate`**: at `d = 1`, `prodGeom 1 = 1` "
            "while `d = 2` gives non-trivial distinct partitions (`coeff 3 = 2 ≠ 0`), plus a wrong-modulus control!\n"
            "  (3) **5th-Order & 7th-Order Mock Theta Functions (Lost Notebook Parts I–II — Domain D4):**\n"
            "      - Exact integer `qPochList` / `polyInv` computable generators matching `src/math_engine/exact_qseries.py` for "
            "5th-order `f_0, φ_0, F_0, ψ_0, f_1, χ_0` (OEIS `A053256`–`A053260`, `A053262`) and 7th-order `F_0^{(7)}, F_1^{(7)}, F_2^{(7)}` "
            "(OEIS `A053275`–`A053277`).\n"
            "      - Exact coefficient theorems to `q^15` + stabilization theorems `∀ n` + Ramanujan's famous 5th-order "
            "Mock Theta Conjecture / Watson-Ramanujan relation **`χ_0(q) = 2 F_0(q) - φ_0(-q)`** verified to `q^15` (and "
            "verify exact formula for `χ_0(q) = ∑_{n≥0} q^n / (q^{n+1}; q)_n` — check carefully via exact arithmetic!).\n"
            "      - **Mandatory Negative Controls:** `neg_ctrl_mock5_chi0_sign_error` (`χ_0(q) ≠ 2 F_0(q) - φ_0(q)`), "
            "`neg_ctrl_mock5_f0_not_stub` (refuting legacy stub `[1,1,-1,0,0,1,-1,0,1,-1]` vs exact `f_0(q)`!).\n"
            "  (4) **General Level-N Ono Theorem 1.64–1.65, Multi-Cusp Vanishing Algebra, & Planned Horizon 2 Negative Controls (Domain D5/D9/D10 / M5):**\n"
            "      - Exact `cuspOrderNum (eq : EtaQuot) (N c : Nat) : Int` representing the numerator of Ono Thm 1.65 "
            "`v_{a/c}(f) = (N / (24 gcd(c^2, N))) ∑_{d|N} gcd(d,c)^2 r_d / d`.\n"
            "      - **UNIVERSAL theorems (`∀ a b N c`):** `cuspOrderNum_append`, `cuspOrderNum_inv`, "
            "`cuspOrderNum_mul_inv_zero`, `ono164_closed_under_append`, `ono164_closed_under_inv`, `sturmBound_pos`.\n"
            "      - Concrete Level-N holomorphicity & Sturm bound verifications on `N ∈ {1, 2, 4, 6, 12}`.\n"
            "      - **ALL 3 Planned Horizon 2 Negative Controls from `docs/RAMANUJAN_LEAN4_ELENCHUS_ROADMAP.md`:**\n"
            "        * `neg_ctrl_saddlepoint_pentagonal_negative_ceff` (`[(1, 1)]` has `c_eff(0) = -1 < 0` and sign-oscillating coeffs)\n"
            "        * `neg_ctrl_saddlepoint_even_dilation_zero_odd_coeffs` (`[(2, -1)]` has `c_eff(0) = +1/2 > 0` yet "
            "**UNIVERSALLY** `∀ m : Nat`, odd-indexed coefficient `2*m + 1` is `0`!)\n"
            "        * `neg_ctrl_nb1_nb3_cusp0_negative_ceff` (exact `c_eff(0) < 0` for `nb1_ch2` = `-25/72`, `nb3` = `-119/330` "
            "[while cusp-3 = `+109/330 > 0`], and `deepBurn` = `-823/2310 < 0`).\n"
            "  (5) **Chudnovsky (1988) & Ramanujan Level-2 `1/π` Family (Domain D6 / M9):**\n"
            "      - Exact integer-squared `k=0` bracket (14 decimal digits) AND `k=0,1` alternating bracket (28 decimal digits) "
            "for Chudnovsky's series `1/π = 12 ∑ (-1)^k (6k)! (13591409 + 545140134 k) / ((3k)! (k!)^3 640320^{3k+3/2})`.\n"
            "      - **UNIVERSAL `∀ k : Nat` geometric convergence bound** proving Chudnovsky's term ratio satisfies "
            "`|t_{k+1}/t_k| < 2 / 10^{14}` for EVERY `k : Nat` and `< 1 / 10^{14}` for all `k ≥ 1` (so > 14 decimal digits per term universally!).\n"
            "      - Exact Ramanujan 1914 Level-2 series (`1123 + 21460 k`, base `882`): verify the exact prefactor and "
            "`k=0,1` exact rational bracket (11+ digits) + universal `∀ k` ratio bound `< 1 / 10^5`!\n"
            "      - **Mandatory Negative Controls:** perturbing `13591409 → 13591408` breaks the 14-digit Chudnovsky bracket; "
            "dropping the alternating `(-1)^k` sign breaks the 28-digit `k=1` bracket!\n\n"
            "PART 2 — `m2_and_legacy_remediation_spec`: Exact fix specification for Milestone M2 (`MockTheta.lean`, "
            "`ContinuedFraction.lean`) and legacy merged `origin/main` files (`DualScale/HoloAlg/*`, "
            "`DualScale/Math/EtaQuotient.lean`, `tools/run_cache_discovery_batch.py`, `tools/monitor_rama.py`, "
            "`tests/test_monitoring.py`, `.github/workflows/dualscale_ci.yml`). Note carefully: `DualScale/HoloAlg/Basic.lean`, "
            "`VertexOperatorAlgebra.lean`, `F1Falsification.lean`, `ArnoldHydrodynamics.lean`, and `DualScale/Math/EtaQuotient.lean` "
            "had the legacy sign-inverted `+∑ r_d/d` instead of `-∑ r_d/d` (`deep_burn_voa.central_charge` MUST be `-823/2310 < 0`, "
            "NON-UNITARY!), `Operators.lean` had 2 bare `:= by rfl` theorems, and `Act1_TDuality.lean` / `Act3_Resolution.lean` had "
            "broken references (`CategoryG.is_stable_vacuum`, unaligned `DualScale.Physics.{AubinLions,Enstrophy}` usage).\n\n"
            f"ChromaDB RAG Context:\n{json.dumps(rag_digest, indent=2)[:12000]}\n"
            + GUARDRAIL
        ),
        schema=STAGE1_SCHEMA,
        role="Stage 1 (T2 Pro): Horizon 2 & M2 Thesis Architect",
        model="pro",
        type_name="research",
    )
    log(f"Stage 1 complete: {len(stage1_thesis['proposed_negative_controls'])} negative controls proposed.")

# ---------------------------------------------------------------------------
# STAGE 2 — Independent Socratic Elenchus Skeptic (T2 Pro)
# ---------------------------------------------------------------------------
phase("Stage 2 (Elenchus Cross-Examination): Independent T2 Pro Skeptic")

STAGE2_SCHEMA = {
    "type": "object",
    "properties": {
        "elenchus_challenges": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "target": {"type": "string"},
                    "flaw_or_risk": {"type": "string"},
                    "required_hardening": {"type": "string"},
                },
                "required": ["target", "flaw_or_risk", "required_hardening"],
            },
        },
        "hardened_horizon2_spec": {"type": "string"},
        "hardened_m2_remediation_spec": {"type": "string"},
        "mandatory_negative_controls": {"type": "array", "items": {"type": "string"}},
    },
    "required": [
        "elenchus_challenges",
        "hardened_horizon2_spec",
        "hardened_m2_remediation_spec",
        "mandatory_negative_controls",
    ],
}

_stage2_prior_notes = ""
if STAGE2_NOTES_PATH and Path(STAGE2_NOTES_PATH).is_file():
    _stage2_prior_notes = (
        "\n\nRECOVERED PRIOR STAGE 2 BENCHMARK & AUDIT NOTES (use these verified timings & catches directly "
        "without redoing 100 steps of Lean trial-and-error, while independently checking any remaining gaps):\n"
        + Path(STAGE2_NOTES_PATH).read_text(encoding="utf-8")[:16000]
    )

stage2_skeptic = await agent(
    prompt=(
        "You are the Stage 2 Independent Socratic Elenchus Skeptic (T2 Pro).\n"
        "Cross-examine and attack Stage 1's specifications BEFORE any code is written!\n"
        "Check with ruthless mathematical & Lean 4.33.1 `Init`-only rigor:\n"
        "1. Verify EVERY formula algebraically (don't trust memory — double check signs, shifts, edge cases):\n"
        "   - **Andrews–Garvan Crank (1988):** For a nonempty partition `λ` of `n ≥ 1`, let `l(λ)` = largest part, "
        "`ω(λ)` = number of 1s in `λ`, `μ(λ)` = number of parts strictly greater than `ω(λ)`. "
        "`crank(λ) = l(λ)` if `ω(λ) = 0`, else `μ(λ) - ω(λ)`. Check `n = 1` (`[1]`: `ω=1, μ=0 => crank = -1`), "
        "`n = 6` (`p(6) = 11` partitions — verify exact crank values mod 11 give all 11 residues `{0..10}` once each, "
        "whereas Dyson rank on `p(6)=11` gives repeated residues!). Check kernel speed of `partitionsOf 14` (`135` partitions "
        "— prefer accumulator-based `partRevGo` with zero quadratic `List.append` so Lean 4 kernel evaluates in ~4s!).\n"
        "   - **Universal Glaisher's Theorem (`∀ d ≥ 2, ∀ len : Nat`):** Make sure the FPS proof uses ZERO `Quot.sound` "
        "and ZERO `Classical.choice` (`allow=propext` only!), avoids huge term explosion, and proves genuine coefficient "
        "equality for ALL `d ≥ 2` and ALL `n : Nat` (using exact FPS `fpsMul`, telescoping `(1 - q^m)(∑_{j=0}^{d-1} q^{jm}) = 1 - q^{dm}`, "
        "and exact `prodNotDiv` vs `prodGeom`!).\n"
        "   - **5th-order Mock Theta `χ_0(q) = 2 F_0(q) - φ_0(-q)`:** Double check the exact definition of `χ_0(q)` "
        "(OEIS A053260: `∑_{n≥0} q^n / (q^{n+1}; q)_n = 1 + q + q^2 + 2q^3 + q^4 + 3q^5 + 2q^6 + 3q^7 + ...`) vs "
        "`F_0(q) = ∑_{n≥0} q^{2n^2} / (q; q^2)_n` (A053258) and `φ_0(q) = ∑_{n≥0} q^{n^2} (-q; q^2)_n` (A053257). "
        "Verify whether `χ_0(q) = 2 F_0(q) - φ_0(-q)` holds at `q^0, q^1, ..., q^15` (note: `χ_0(q)` starts `1 + q + q^2 + ...`, "
        "`2 F_0(q) - φ_0(-q)` starts `2(1) - 1 = 1` at `q^0`, `2(0) - (-1) = 1` at `q^1`, `2(1) - 1 = 1` at `q^2`, "
        "`2(1) - 0 = 2` at `q^3`, `2(1) - 1 = 1` at `q^4`, `2(1) - (-1) = 3` at `q^5` — CHECK `q^6..q^15` carefully!).\n"
        "   - **Chudnovsky & Ramanujan Level-2 `1/π`:** Double check the EXACT prefactor of Ramanujan's Level-2 `882` series: "
        "`4 / π = ∑_{k≥0} (-1)^k (4k)! (1123 + 21460 k) / ((k!)^4 4^{4k} 882^{2k+1})` — WAIT: check `k=0`! "
        "`1123 / 882 = 1.2732426...` vs `4 / π = 1.2732395447...`! YES!! `1123/882 ≈ 4/π` to 5 digits, and at `k=1`: "
        "`1123/882 - 24*(1123+21460)/(256 * 882^3) = 1123/882 - 541992 / 175655688192 = 1.27323954473...` vs "
        "`4/π = 1.2732395447351627...` (11 digits!!). Check Chudnovsky `k=0`: `12 * 13591409 / 640320^(3/2)` => "
        "square is `144 * 13591409^2 / 640320^3 ≈ 0.101321183642337771...` vs `1/π^2 ≈ 0.101321183642337771...`! "
        "And check the `k=1` Chudnovsky ratio: `|(6k+6)..(6k+1) / ((3k+3)(3k+2)(3k+1)(k+1)^3 640320^3)| * (13591409 + 545140134(k+1))/(13591409 + 545140134k)`. "
        "Wait: at `k=0`, `(13591409 + 545140134) / 13591409 ≈ 41.1`, while `(6*5*4*3*2*1)/(3*2*1 * 1^3 * 640320^3) = 120 / 262537412640768000 ≈ 4.57e-16`, "
        "product `≈ 1.88e-14 < 10^{-13}` (wait: `1.88e-14` is `< 10^{-13}`, NOT `< 10^{-14}`!! WHAT A CATCH!! At `k=0` the ratio is "
        "`≈ 1.879e-14`, which is `< 2 / 10^{14}` or `< 1 / 10^{13}`, and for `k ≥ 1` it is `< 1 / 10^{14}`! CHECK THAT CAREFULLY!!).\n"
        "   - **Ono Thm 1.65 cusp order & `neg_ctrl_saddlepoint_even_dilation_zero_odd_coeffs`:** Ensure the universal "
        "`∀ m : Nat, coeff (etaQuot [(2, -1)]) (2*m + 1) = 0` theorem is stated cleanly on the exact FPS generator `1 / ∏(1 - q^{2k})`!\n"
        "2. Check Stage 1's M2 remediation spec for `DualScale/HoloAlg/*` and `DualScale/Math/EtaQuotient.lean` to ensure "
        "NO `audit_lean.py`, `mathesis_gate.py`, or `preflight_audit.py` check can fail (0 axioms, 0 sorry, 0 bare `by rfl`, "
        "0 suspicious `c_eff` sign files, 0 hardcoded paths!).\n"
        "3. Mandate at least **10 genuine, executable `neg_ctrl_*` falsification theorems** inside `RamanujanHorizon2Core.lean`.\n\n"
        f"Stage 1 Thesis:\n{json.dumps(stage1_thesis, indent=2)[:45000]}"
        f"{_stage2_prior_notes}\n"
        + GUARDRAIL
    ),
    schema=STAGE2_SCHEMA,
    role="Stage 2 (T2 Pro): Socratic Elenchus Skeptic",
    model="pro",
    type_name="research",
)
log(
    f"Stage 2 Elenchus cross-examination complete: {len(stage2_skeptic['elenchus_challenges'])} challenges, "
    f"{len(stage2_skeptic['mandatory_negative_controls'])} mandatory negative controls."
)

# ---------------------------------------------------------------------------
# STAGE 3 — Parallel Disjoint Execution (Workers A, B, C)
# ---------------------------------------------------------------------------
phase("Stage 3 (Parallel Execution): Worker A (H2 Kernel) + Worker B (M2/Hygiene) + Worker C (Bib/CI/Pkg)")

WORKER_A_SCHEMA = {
    "type": "object",
    "properties": {
        "lean_file": {"type": "string"},
        "test_file": {"type": "string"},
        "theorem_count": {"type": "integer"},
        "negative_control_count": {"type": "integer"},
        "universal_theorem_names": {"type": "array", "items": {"type": "string"}},
        "negative_control_names": {"type": "array", "items": {"type": "string"}},
        "lean_compiled_ok": {"type": "boolean"},
        "mathesis_gate_ok": {"type": "boolean"},
        "summary": {"type": "string"},
    },
    "required": [
        "lean_file", "test_file", "theorem_count", "negative_control_count",
        "universal_theorem_names", "negative_control_names",
        "lean_compiled_ok", "mathesis_gate_ok", "summary",
    ],
}

WORKER_B_SCHEMA = {
    "type": "object",
    "properties": {
        "files_modified": {"type": "array", "items": {"type": "string"}},
        "audit_lean_ok": {"type": "boolean"},
        "pytest_monitoring_ok": {"type": "boolean"},
        "summary": {"type": "string"},
    },
    "required": ["files_modified", "audit_lean_ok", "pytest_monitoring_ok", "summary"],
}

WORKER_C_SCHEMA = {
    "type": "object",
    "properties": {
        "files_modified": {"type": "array", "items": {"type": "string"}},
        "corpus_bib_entries": {"type": "integer"},
        "summary": {"type": "string"},
    },
    "required": ["files_modified", "corpus_bib_entries", "summary"],
}

worker_a = agent(
    prompt=(
        "You are Worker A (Tier T2 Pro — Lean 4.33.1 Horizon 2 Exact Kernel Prover).\n"
        "EXCLUSIVE FILE ALLOWLIST:\n"
        "  - dualscale/lean/DualScale/Discovery/RamanujanHorizon2Core.lean\n"
        "  - tests/test_ramanujan_horizon2_core.py\n\n"
        "Implement `dualscale/lean/DualScale/Discovery/RamanujanHorizon2Core.lean` following EVERY requirement from "
        "Stage 2's Elenchus-Hardened Spec below:\n"
        "- Standalone `Init`-only Lean 4.33.1 (ZERO `import Mathlib.*`).\n"
        "- Top-of-file Mathesis-Gate contract:\n"
        "    -- MATHESIS-GATE: env=none\n"
        "    -- MATHESIS-GATE: allow=propext\n"
        "- Namespace: `namespace DualScale.RamanujanHorizon2Core`.\n"
        "- ZERO `axiom`, ZERO `sorry`, ZERO `: Prop := True`, ZERO `:= by trivial`, ZERO bare `:= by rfl` tautologies.\n"
        "- Avoid `Quot.sound` and `Classical.choice` completely — use explicit structural proofs (like "
        "`AllNAndPropositionsVerified.lean` / `RamanujanElenchusCanon.lean`) so EVERY `#print axioms` footprint is `⊆ {propext}`.\n"
        "- Cover ALL 5 Horizon 2 pillars (Dyson Rank & Andrews-Garvan Crank mod 5/7/11; Universal Glaisher's Partition "
        "Theorem `∀ d ≥ 2, ∀ n`; 5th-order & 7th-order Mock Theta Functions + `χ_0(q) = 2 F_0(q) - φ_0(-q)`; General Level-N "
        "Ono 1.64-1.65 & Cusp-Order Algebra `∀ a b N c` + all 3 planned Roadmap Negative Controls; Chudnovsky 14/28-digit + "
        "Ramanujan Level-2 `882` `1/π` series + universal `∀ k` geometric ratio bounds).\n"
        "- Include at least **10 explicit kernel-proved `neg_ctrl_*` Negative Controls**.\n"
        "- Emit `#print axioms <thm>` at the bottom for EVERY exported theorem (positive AND `neg_ctrl_*`).\n"
        "- Create `tests/test_ramanujan_horizon2_core.py` cross-checking all computed values in Python (partitions/rank/crank "
        "mod 5/7/11, Glaisher d=2..5, 5th/7th mock thetas & `χ_0 = 2F_0 - φ_0(-q)` against `src/math_engine/exact_qseries.py`, "
        "Ono cusp orders & planned negative controls, Chudnovsky & Ramanujan level-2 exact rational brackets) AND verifying "
        "`RamanujanHorizon2Core.lean` passes `mathesis_gate.py --skip-footprints` and has `>= 10` `neg_ctrl_` theorems.\n"
        "- Compile & verify LIVE before finishing:\n"
        "  * `lean dualscale/lean/DualScale/Discovery/RamanujanHorizon2Core.lean`\n"
        "  * `python3 tools/mathesis-gate/mathesis_gate.py dualscale/lean/DualScale/Discovery/RamanujanHorizon2Core.lean`\n"
        "  * `env PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 pytest tests/test_ramanujan_horizon2_core.py -q`\n\n"
        f"Stage 2 Hardened Horizon 2 Spec:\n{stage2_skeptic['hardened_horizon2_spec']}\n\n"
        f"Verified Formulas:\n{json.dumps(stage1_thesis['exact_numerical_formulas_verified'], indent=2)}\n\n"
        f"Mandatory Negative Controls:\n{json.dumps(stage2_skeptic['mandatory_negative_controls'], indent=2)}\n"
        + GUARDRAIL
    ),
    schema=WORKER_A_SCHEMA,
    role="Worker A (T2 Pro): RamanujanHorizon2Core.lean",
    model="pro",
)

worker_b = agent(
    prompt=(
        "You are Worker B (Tier T1 Flash — Milestone M2 Legacy Remediation & Merged Repo Hygiene Engineer).\n"
        "EXCLUSIVE FILE ALLOWLIST:\n"
        "  - dualscale/lean/DualScale/QSeries/MockTheta.lean\n"
        "  - dualscale/lean/DualScale/QSeries/ContinuedFraction.lean\n"
        "  - dualscale/lean/DualScale/HoloAlg/Basic.lean\n"
        "  - dualscale/lean/DualScale/HoloAlg/Operators.lean\n"
        "  - dualscale/lean/DualScale/HoloAlg/VertexOperatorAlgebra.lean\n"
        "  - dualscale/lean/DualScale/HoloAlg/F1Falsification.lean\n"
        "  - dualscale/lean/DualScale/HoloAlg/ArnoldHydrodynamics.lean\n"
        "  - dualscale/lean/DualScale/HoloAlg/Act1_TDuality.lean\n"
        "  - dualscale/lean/DualScale/HoloAlg/Act2_Dictionary.lean\n"
        "  - dualscale/lean/DualScale/HoloAlg/Act3_Resolution.lean\n"
        "  - dualscale/lean/DualScale/Math/EtaQuotient.lean\n"
        "  - tools/run_cache_discovery_batch.py\n"
        "  - tools/monitor_rama.py\n"
        "  - tests/test_monitoring.py\n"
        "  - .github/workflows/dualscale_ci.yml\n\n"
        "Execute ALL tasks cleanly and verify with Layer-0 tools (`audit_lean.py`, `mathesis_gate.py --skip-footprints`, `pytest`):\n"
        "1. **`dualscale/lean/DualScale/QSeries/MockTheta.lean` (M2):**\n"
        "   - Fix the swapped OEIS annotations (`phi_q` is `A053250`, `psi_q` is `A053251`).\n"
        "   - Remove ALL `[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]` and `[1, 0, ..., 0]` stub approximations!\n"
        "   - Implement exact computable `qPoch` / `polyInv` (using `DualScale.QSeries.Basic` `mul`, `inv`, `add`, `qShift`, `pow`) "
        "generating ALL 7 3rd-order (`f_q, phi_q, psi_q, chi_q, omega_q, nu_q, rho_q`), 5 5th-order (`f0_q, f1_q, F0_q, phi0_q, psi0_q`), "
        "and 3 7th-order (`F0_7_q, F1_7_q, F2_7_q`) mock theta functions matching `src/math_engine/exact_qseries.py` verbatim!\n"
        "   - Include exact non-rfl theorems (using `decide`) checking leading coefficients against OEIS (NO bare `:= by rfl`, NO `sorry`, NO `axiom`).\n"
        "2. **`dualscale/lean/DualScale/QSeries/ContinuedFraction.lean` (M2):**\n"
        "   - Keep existing `ContinuedFractionData`, `evalConvergent`, `RogersRamanujanIdentityHypothesis` intact, and add "
        "exact integer Euler-Wallis convergent pair recurrence `cfConvergentPQ` + determinant identity lemma aligned with "
        "M1's `RamanujanElenchusCanon.lean`.\n"
        "3. **`dualscale/lean/DualScale/HoloAlg/*` and `dualscale/lean/DualScale/Math/EtaQuotient.lean` (R1-R3 & Sign Audit):**\n"
        "   - Fix `c_eff` sign in `HoloAlg/Basic.lean`, `HoloAlg/VertexOperatorAlgebra.lean`, and `Math/EtaQuotient.lean` to the "
        "true modular convention **`c_eff(0) = -∑ r_d / d`** (matching `DualScale/QSeries/EtaQuotient.lean` and `AllNAndPropositionsVerified.lean`!).\n"
        "   - Update `VertexOperatorAlgebra.lean`, `F1Falsification.lean`, and `ArnoldHydrodynamics.lean`: `deep_burn_voa.central_charge = -823 / 2310` "
        "and `¬ deep_burn_voa.is_unitary` (`< 0`, non-unitary signed index — Tier X falsification of legacy positive Kerr/VOA claim, "
        "consistent with `AllNAndPropositionsVerified.lean` and `entropy_sen_kerr_comparison.json`!).\n"
        "   - Fix `HoloAlg/Operators.lean`: replace the 2 bare `:= by rfl` theorems (`opW_eigenvalue`, `opC_eigenvalue`) with "
        "genuine structural theorems (`opW_single`, `opC_single`, `opW_append`, `opC_append` proved by `dsimp`/`simp`/`ring`, ZERO bare `:= by rfl`!).\n"
        "   - Fix `HoloAlg/Act1_TDuality.lean` & `Act3_Resolution.lean`: fix broken `is_stable_vacuum` reference and align "
        "`DualScale.Physics.{AubinLions,Enstrophy}` imports (`FluidSystem`, `EnergyEnstrophyBounded`, `AubinLionsPrinciple`) "
        "so `act3_macroscopic_enstrophy_bound` is stated honestly as a strictly conditional Tier C implication taking "
        "`AubinLionsPrinciple` as an explicit Tier L hypothesis parameter — NEVER claim unconditional 3D Navier-Stokes blowup exclusion!).\n"
        "   - Fix `DualScale/Math/EtaQuotient.lean`: `cEff` uses `-∑ r_d / d`, update `cEff_empty` (use `simp [cEff]` not bare `rfl`), "
        "`weight_empty`, `groundStateShift_empty`, and `cEff_concat` cleanly.\n"
        "4. **Hygiene & CI (M3):**\n"
        "   - `tools/run_cache_discovery_batch.py`: replace hardcoded `/home/callensxavier_gmail_com/...` with `str(Path(__file__).resolve().parents[1])`.\n"
        "   - `tools/monitor_rama.py` & `tests/test_monitoring.py`: add optional `output_path: str = 'dashboard_data.json'` arg to "
        "`sync_web_json(self, state, output_path='dashboard_data.json')`, and update `test_sync_web_json` in `tests/test_monitoring.py` "
        "to pass a `tempfile.TemporaryDirectory()` path so pytest NEVER mutates tracked `dashboard_data.json`!\n"
        "   - `.github/workflows/dualscale_ci.yml`: add `'elenchus/**'` to push/PR branches AND add an opt-in `mathlib-full` "
        "`workflow_dispatch` job (`if: github.event_name == 'workflow_dispatch'`) with `actions/cache@v4` caching `dualscale/lean/.lake` "
        "(completing Milestone M3 Dual CI Profile!).\n\n"
        "Verify before finishing:\n"
        "  * `python3 dualscale/ci/audit_lean.py --root dualscale/lean/DualScale`\n"
        "  * `python3 tools/mathesis-gate/mathesis_gate.py . --lean-src dualscale/lean --exclude archive --exclude verify_ --skip-footprints`\n"
        "  * `env PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 pytest tests/test_monitoring.py -q`\n\n"
        f"Stage 2 Hardened M2 Remediation Spec:\n{stage2_skeptic['hardened_m2_remediation_spec']}\n"
        + GUARDRAIL
    ),
    schema=WORKER_B_SCHEMA,
    role="Worker B (T1 Flash): M2 Remediation & Hygiene",
    model="flash",
)

worker_c = agent(
    prompt=(
        "You are Worker C (Tier T1 Flash — BibTeX 44-Paper Corpus, Certificate Validator, & Packaging Sync).\n"
        "EXCLUSIVE FILE ALLOWLIST:\n"
        "  - docs/literature/corpus_44.bib\n"
        "  - dualscale/ci/run_certificates.py\n"
        "  - tools/build_publication_packages.py\n\n"
        "Execute ALL 3 tasks cleanly:\n"
        "1. **`docs/literature/corpus_44.bib`:** Read `docs/literature/corpus_manifest.json` and programmatically generate a clean, "
        "valid BibTeX file `docs/literature/corpus_44.bib` containing ALL 44 arXiv manifest papers (with exact `eprint`, `archivePrefix = {arXiv}`, "
        "`url`, `year`, `author`, `title`, `note = {Pillar: ...}`) PLUS the 4 Andrews & Berndt *Ramanujan's Lost Notebook* Parts I–IV "
        "monograph entries (48 BibTeX entries total). Do NOT modify `dualscale/refs/bib/dualscale.bib` so `audit_citations.py` on "
        "`docs/v3_paper` keeps 0 unused warnings!\n"
        "2. **`dualscale/ci/run_certificates.py`:** Extend `_validate_reports` so that if `ramanujan_horizon2_audit_ledger.json` "
        "exists in `dualscale/certificates/`, it validates `approved is True`, `overall_verdict == 'APPROVED'`, and all "
        "`elenchus_audit_scores` are `True` (exactly mirroring `ramanujan_elenchus_audit_ledger.json` validation).\n"
        "3. **`tools/build_publication_packages.py`:** Update so it dynamically detects and counts `#print axioms` in "
        "`dualscale/lean/DualScale/Discovery/RamanujanHorizon2Core.lean` (if present), includes `RamanujanHorizon2Core.lean`, "
        "`ramanujan_horizon2_audit_ledger.json`, and `docs/literature/corpus_44.bib` in `Final_Release_Package.zip` and `MANIFEST.md` "
        "(updating the header/metrics dynamically to reflect all 4 live Discovery modules!).\n\n"
        "Verify `python3 dualscale/ci/run_certificates.py` passes before finishing.\n"
        + GUARDRAIL
    ),
    schema=WORKER_C_SCHEMA,
    role="Worker C (T1 Flash): 44-Paper BibTeX & Packaging",
    model="flash",
)

res_a, res_b, res_c = await parallel([worker_a, worker_b, worker_c], lambda x: x)
log(
    f"Stage 3 done | Worker A: {res_a['theorem_count']} thms ({res_a['negative_control_count']} neg ctrls, "
    f"lean={res_a['lean_compiled_ok']}, gate={res_a['mathesis_gate_ok']}) | "
    f"Worker B: {len(res_b['files_modified'])} files (audit={res_b['audit_lean_ok']}) | "
    f"Worker C: {res_c['corpus_bib_entries']} bib entries"
)

# ---------------------------------------------------------------------------
# STAGE 4 — Zero-Token Deterministic Verification & Live Kernel Footprints
# ---------------------------------------------------------------------------
phase("Stage 4 (Kernel Gate): Live Footprints (4 Modules) + Full Regression & Preflight")
verif = _verify_all()
log(
    f"Stage 4 all_ok={verif['all_ok']} | total_live={verif['total_live']} | "
    f"counts={verif['counts']} | failed={[k for k, v in verif['checks'].items() if not v['ok']]}"
)

# ---------------------------------------------------------------------------
# STAGE 5 — Independent Blind Elenchus Auditor + Bounded Repair + Owner's Ledger
# ---------------------------------------------------------------------------
phase("Stage 5 (Elenchus Audit): Independent Blind Skeptic & Bounded Repair")

AUDIT_SCHEMA = {
    "type": "object",
    "properties": {
        "approved": {"type": "boolean"},
        "overall_verdict": {"type": "string", "enum": ["APPROVED", "NEEDS_REPAIR"]},
        "elenchus_audit_scores": {
            "type": "object",
            "properties": {
                "r1_zero_custom_axioms": {"type": "boolean"},
                "r2_zero_sorry": {"type": "boolean"},
                "r3_anti_vacuity_and_sign_consistency": {"type": "boolean"},
                "r4_grounded_citations_and_corpus_bib": {"type": "boolean"},
                "r5_exact_arithmetic_and_negative_controls": {"type": "boolean"},
                "elenchus_prover_skeptic_compliance": {"type": "boolean"},
            },
            "required": [
                "r1_zero_custom_axioms", "r2_zero_sorry", "r3_anti_vacuity_and_sign_consistency",
                "r4_grounded_citations_and_corpus_bib", "r5_exact_arithmetic_and_negative_controls",
                "elenchus_prover_skeptic_compliance",
            ],
        },
        "audited_pillars": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "pillar": {"type": "string"},
                    "positive_theorems": {"type": "array", "items": {"type": "string"}},
                    "negative_controls": {"type": "array", "items": {"type": "string"}},
                    "epistemic_tier": {"type": "string", "enum": ["A", "B", "L", "C", "X"]},
                    "audit_verdict": {"type": "string"},
                    "notes": {"type": "string"},
                },
                "required": ["pillar", "positive_theorems", "negative_controls", "epistemic_tier", "audit_verdict", "notes"],
            },
        },
        "defects_found": {"type": "array", "items": {"type": "string"}},
        "repair_instructions": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "file": {"type": "string"},
                    "fix": {"type": "string"},
                },
                "required": ["file", "fix"],
            },
        },
        "executive_audit_summary": {"type": "string"},
    },
    "required": [
        "approved", "overall_verdict", "elenchus_audit_scores",
        "audited_pillars", "defects_found", "repair_instructions",
        "executive_audit_summary",
    ],
}

auditor = agent(
    prompt=(
        "You are the Stage 5 Independent Blind Elenchus Auditor (T2 Pro).\n"
        "You did NOT write any of the Stage 3 files.\n"
        "Audit ruthlessly:\n"
        "1. Read `dualscale/lean/DualScale/Discovery/RamanujanHorizon2Core.lean` directly and inspect EVERY theorem "
        "and negative control (checking Glaisher's universal proof, Dyson rank vs Andrews-Garvan crank mod 5/7/11, "
        "5th/7th-order mock thetas & `χ_0(q) = 2F_0(q) - φ_0(-q)`, Ono 1.64-1.65 cusp algebra & planned negative controls, "
        "Chudnovsky & Ramanujan level-2 `1/π` brackets & universal ratio bounds).\n"
        "2. Inspect remediated `dualscale/lean/DualScale/QSeries/MockTheta.lean`, `ContinuedFraction.lean`, "
        "`DualScale/HoloAlg/{Basic,Operators,VertexOperatorAlgebra,F1Falsification,ArnoldHydrodynamics,Act3_Resolution}.lean`, "
        "and `DualScale/Math/EtaQuotient.lean` — verify ZERO stubs, ZERO sign-inverted `c_eff`, ZERO bare `by rfl`, "
        "ZERO broken imports or unconditional NS blowup claims.\n"
        "3. Verify ALL Stage 4 deterministic checks (`mathesis_gate_discovery_live`, `lean_h2_direct`, `audit_lean`, "
        "`mathesis_gate_strict`, `audit_citations_v3`, `validate_refs`, `run_certificates`, `verify_qseries`, `pytest`, "
        "`preflight_clean`).\n"
        "Reject (`approved: false`, `overall_verdict: 'NEEDS_REPAIR'`) if ANY mathematical, formalization, sign, "
        "negative-control, or hygiene defect exists.\n"
        + GUARDRAIL
    ),
    role="Stage 5 (T2 Pro): Independent Blind Elenchus Auditor",
    model="pro",
    type_name="research",
)

audit = None
for round_idx in range(MAX_REPAIR_ROUNDS + 1):
    compact_checks = {
        k: {"ok": v["ok"], "rc": v["rc"], "tail": "" if v["ok"] else v.get("tail", "")}
        for k, v in verif["checks"].items()
    }
    audit = await auditor(
        f"Horizon 2 Elenchus Audit Round {round_idx}:\n"
        f"Worker A Summary:\n{json.dumps(res_a, indent=2)}\n\n"
        f"Worker B Summary:\n{json.dumps(res_b, indent=2)}\n\n"
        f"Worker C Summary:\n{json.dumps(res_c, indent=2)}\n\n"
        f"Stage 4 Verification (all_ok={verif['all_ok']}, total_live={verif['total_live']}):\n"
        f"{json.dumps({'counts': verif['counts'], 'checks': compact_checks}, indent=2)}\n",
        schema=AUDIT_SCHEMA,
    )
    log(
        f"Stage 5 Auditor round {round_idx}: approved={audit['approved']} | "
        f"verdict={audit['overall_verdict']} | defects={len(audit['defects_found'])}"
    )

    if audit["approved"] and verif["all_ok"]:
        break
    if round_idx < MAX_REPAIR_ROUNDS:
        phase(f"Stage 5.{round_idx + 1}: Bounded Elenchus Repair Round (T2 Pro)")
        failed = {k: v for k, v in verif["checks"].items() if not v["ok"]}
        repair_res = await agent(
            prompt=(
                "Fix ALL defects raised by the Independent Blind Elenchus Auditor and any failed Stage 4 checks.\n"
                "EXCLUSIVE FILE ALLOWLIST:\n"
                "  - dualscale/lean/DualScale/Discovery/RamanujanHorizon2Core.lean\n"
                "  - tests/test_ramanujan_horizon2_core.py\n"
                "  - dualscale/lean/DualScale/QSeries/MockTheta.lean\n"
                "  - dualscale/lean/DualScale/QSeries/ContinuedFraction.lean\n"
                "  - dualscale/lean/DualScale/HoloAlg/Basic.lean\n"
                "  - dualscale/lean/DualScale/HoloAlg/Operators.lean\n"
                "  - dualscale/lean/DualScale/HoloAlg/VertexOperatorAlgebra.lean\n"
                "  - dualscale/lean/DualScale/HoloAlg/F1Falsification.lean\n"
                "  - dualscale/lean/DualScale/HoloAlg/ArnoldHydrodynamics.lean\n"
                "  - dualscale/lean/DualScale/HoloAlg/Act1_TDuality.lean\n"
                "  - dualscale/lean/DualScale/HoloAlg/Act2_Dictionary.lean\n"
                "  - dualscale/lean/DualScale/HoloAlg/Act3_Resolution.lean\n"
                "  - dualscale/lean/DualScale/Math/EtaQuotient.lean\n"
                "  - tools/run_cache_discovery_batch.py\n"
                "  - tools/monitor_rama.py\n"
                "  - tests/test_monitoring.py\n"
                "  - .github/workflows/dualscale_ci.yml\n"
                "  - docs/literature/corpus_44.bib\n"
                "  - dualscale/ci/run_certificates.py\n"
                "  - tools/build_publication_packages.py\n\n"
                f"Defects:\n{json.dumps(audit['defects_found'], indent=2)}\n\n"
                f"Repair Instructions:\n{json.dumps(audit['repair_instructions'], indent=2)}\n\n"
                f"Failed Checks:\n{json.dumps(failed, indent=2)}\n\n"
                "Re-verify live with `lean`, `mathesis_gate.py`, `audit_lean.py`, and `pytest` before finishing.\n"
                + GUARDRAIL
            ),
            schema={
                "type": "object",
                "properties": {"files_modified": {"type": "array", "items": {"type": "string"}}, "summary": {"type": "string"}},
                "required": ["files_modified", "summary"],
            },
            role=f"Horizon 2 Bounded Repair #{round_idx + 1} (T2 Pro)",
            model="pro",
        )
        log(f"Repair round {round_idx + 1} complete: {repair_res['files_modified']}")
        verif = _verify_all()
        log(f"Post-repair Stage 4 all_ok={verif['all_ok']} | total_live={verif['total_live']}")

del auditor

# Emit Owner's Epistemic Ledger for Horizon 2
ledger_path = REPO_ROOT / "dualscale/certificates/ramanujan_horizon2_audit_ledger.json"
ledger_payload = {
    "workflow": "ramanujan_horizon2_workflow",
    "methodology": "Socratic Elenchus (Prover -> Independent Skeptic -> Negative Controls -> Lean 4.33.1 Kernel & Mathesis-Gate -> Blind Auditor)",
    "approved": bool(audit["approved"] and verif["all_ok"]),
    "overall_verdict": audit["overall_verdict"],
    "live_lean_kernel_summary": {
        "modules": verif["counts"],
        "total_live_kernel_theorems": verif["total_live"],
        "axioms_subset": ["propext"],
        "horizon2_negative_controls_count": res_a["negative_control_count"],
    },
    "horizon2_lean_artifact": "dualscale/lean/DualScale/Discovery/RamanujanHorizon2Core.lean",
    "m2_remediated_files": res_b["files_modified"],
    "corpus_bib_artifact": "docs/literature/corpus_44.bib",
    "elenchus_audit_scores": audit["elenchus_audit_scores"],
    "audited_pillars": audit["audited_pillars"],
    "deterministic_checks": {k: {"ok": v["ok"], "rc": v["rc"]} for k, v in verif["checks"].items()},
    "defects_found": audit["defects_found"],
    "executive_audit_summary": audit["executive_audit_summary"],
}
ledger_path.write_text(json.dumps(ledger_payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
log(f"Wrote Horizon 2 Elenchus Audit Ledger to {ledger_path} (approved={ledger_payload['approved']})")

print(json.dumps({
    "approved": ledger_payload["approved"],
    "overall_verdict": ledger_payload["overall_verdict"],
    "live_lean_kernel_summary": ledger_payload["live_lean_kernel_summary"],
    "elenchus_audit_scores": ledger_payload["elenchus_audit_scores"],
    "defects_found": ledger_payload["defects_found"],
}, indent=2, ensure_ascii=False))
