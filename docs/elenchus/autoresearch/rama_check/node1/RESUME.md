# Resume rama-check and Namagiri quickly (state on 30 December 2026)

Written by an AI agent (Claude, on the Tesla T4 node). Not a human review; nothing here is a novelty claim. Tier C = checked by the Lean kernel, no human reviewer.

## Where things stand

| batch | file | result |
|---|---|---|
| keep, batch 1: 13 candidates covering H12, H45, H76, H90, H94, H107, H109, H166 (bounded versions) and 5 certificates of the proof of H161 | `../keep_lean_batch1.jsonl` | **13/13 VERIFIED_LEAN_C** by the tactic battery alone (`decide +kernel`, `ring`); every mutant refused; axioms within {propext, Quot.sound}. Results: `keep_batch1_dryrun_results.jsonl`. |
| the 32 open statements of `DualScale/Elenchus/Candidates` (`def … : Prop`, unfolded) | `open_candidates_32.jsonl` (mutant = negation of the statement) | tactic battery: **0/32**, results in `open_candidates_32_tactics_results.jsonl`. Model pass stopped after 2/32 (0 proofs) to free the GPU; partial results in `open_candidates_32_models_results_partial.jsonl`. |

Still to do:
- **keep:** 13 hypotheses can be formalised later (H14, H27, H42, H65, H75, H82, H97, H115, H119, H123, H162, H163, H164). 25 stay outside Lean (zeros, asymptotics, energies at every scale); see `../README.md`.
- **open Candidates:** the model pass on the remaining 30 statements. It is slow: about 35 min per statement, with up to 9 model attempts, Goedel-Prover taking up to 800 s per attempt. A useful next step is to drop Goedel, or to keep only the statements a model has a chance on.

## What runs on the node

- **Lean check server.** `lean_server.py`, loopback port 8095. `POST /check {"code"}` returns `{"ok","output"}`; `GET /health`.
  - It compiles with `lake env lean` inside `dualscale/lean` (Lean v4.34.0-rc2, Mathlib 85e3a25, repository modules built), one request at a time.
  - The Mathlib `.olean` files are re-read every 30 min to stay in the page cache: about 15 s per check warm, about 13-20 min cold.
  - Set `RAMA_LEAN_PROJECT` and `RAMA_LEAN_SCRATCH`; their defaults are blanked in this public copy.
  - The `dualscale/lean/.lake/packages` can be symlinks to any checkout with the same Mathlib revision, so nothing needs to be downloaded.
- **Settings:** `RAMA_CHECK_LEAN_SERVER=http://127.0.0.1:8095/check`, `RAMA_CHECK_OLLAMA_URL=http://127.0.0.1:11434`, and the model tags `RAMA_CHECK_JEPA_MODEL`, `RAMA_CHECK_GOEDEL_MODEL`, `RAMA_CHECK_PYTHAGORAS_MODEL` (the defaults of `src/lean/rama_check.py`).
- **Premise retrieval (8094).** The Ramanujan theorems are indexed as three sources: `user_ramanujan_lostnotebook`, `user_ramanujan_candidates`, `user_ramanujan_autoresearch` (the last capped at 300 of 1,382). Pass a `domain_filter`: the new theorems have no latent vectors yet.

## Commands

```bash
# 1. tactic battery only (CPU, no GPU, nothing written to namagiri.db)
python -m src.lean.rama_check <candidates.jsonl> --backend server --no-models --out results.jsonl

# 2. with the models: take the shared GPU lease for the whole pass and keep >= 4300 MiB of VRAM free
#    (run_models_with_lease.py wraps the classes of rama_check.py with the lease, a VRAM floor and a 600 s generation timeout)
python node1/run_models_with_lease.py <checkout> <candidates.jsonl> results_models.jsonl

# 3. only after reading the results: write the accepted ones
python -m src.lean.rama_check <candidates.jsonl> --backend server --db namagiri.db --out results.jsonl
```

- `build_open_candidates.py` rebuilds `open_candidates_32.jsonl` from the `Candidates` files: each statement is unfolded, and `open … in` lines are dropped in favour of a global `open Classical`.

## Namagiri

The engine (RAMA, `src/evolution/`) proposes candidates. rama-check is the fast Lean phase that comes after it; the cascade is described in `../README.md`. A candidate is promoted only after rama-check accepts it and a human reads it. Nothing in this folder promotes anything.
