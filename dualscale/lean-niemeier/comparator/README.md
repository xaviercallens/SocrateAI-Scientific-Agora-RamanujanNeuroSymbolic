# Statements apart from proofs: a trial on eight theorems about τ

**Status (2026-12-30): trial, written by an AI (Claude Code). No human has read the statements.**
The theorems are classical and were already proved in this package. Nothing new is proved here.

`TauChallenge.lean` holds two definitions and eight statements, and imports Mathlib only. A reader
who wants to know what is claimed reads that file and nothing else. `lake comparator` (part of Lean
since 4.35) then checks that the package proves exactly these statements, from these definitions, with
no axiom beyond `propext`, `Quot.sound` and `Classical.choice`, and replays the proofs in the kernel.

| configuration | what is altered | expected verdict |
|---|---|---|
| `accept.json` | nothing | accepted |
| `reject_statement.json` | `tau_mod36` with modulus 72 (`TauMutantStatement.lean`) | rejected: statement |
| `reject_definition.json` | `tauSeries` with exponent 12 (`TauMutantDefinition.lean`) | rejected: definition |
| `reject_axiom.json` | `Classical.choice` not permitted | rejected: axiom |

`TauSolution.lean` only imports the four modules of `../Niemeier` that hold the proofs. (`Niemeier.Audit`
cannot serve: through `ComplexZero` it imports a module whose name `leech_m5` also uses, and the
comparator's export then looks for it in the wrong package.)

`run_comparator.py` checks the reason of each rejection, not only the exit code: a failed build also
exits with 1 and must not pass for a rejection.

## What this does not say

- It does not say that the statements mean what their names say. That is the reading of
  `TauChallenge.lean`, by a human.
- It covers eight theorems, not the package. `AXIOMS.txt` and `REVIEW_DEFINITIONS.md` stay as they are.
- `abs_tau_le` is a bound of order `n⁶`, not Ramanujan's bound (Deligne).

## Running it

`bubblewrap` is required. The comparator hides the home directory from the build, except the package
itself, and this package reads `../lean`. From a clone inside the home directory, give it another path:

```
sudo mkdir -p /opt/ramanujan && sudo mount --bind "$(git rev-parse --show-toplevel)" /opt/ramanujan
cd /opt/ramanujan/dualscale/lean-niemeier
lake build && python3 comparator/run_comparator.py
```

The three files of this directory hold `sorry` on purpose. Their library, `TauComparator`, is not a
default target, so `lake build` does not compile them.
