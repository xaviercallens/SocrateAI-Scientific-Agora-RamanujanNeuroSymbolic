# Kernel replay of the compiled modules (`leanchecker`)

Tool: `leanchecker -v <module>` of the pinned toolchain (Lean v4.36.0), one module per call, inside
the sandbox of `build_local.py` (`--replay`), address space capped at 20 GB. `leanchecker` replays
every declaration of the named module through the kernel, in the environment of its imports; the
imports are trusted, not replayed. It uses the same kernel as `lean`: it detects declarations that
were added without going through the kernel, not kernel bugs. `--fresh` was not used.

Runs of 2026-12-25 and of the night that followed, and of 2026-12-26 for `Niemeier.Congruences`,
`RealZeros`, `ComplexZero`, `RootSystems`, `RealZeroIntervals`, `LevelTwoTrace`,
`FrustratedOptimality.LeechZeroGen` and `Niemeier.Audit`, on the `.olean` files produced by
`build_local.py`. The `.olean` files produced by `lake build` (route 2 of the README) were not
replayed. This file is generated from the logs by a script; no result is typed by hand.

## The 36 modules that are not TauCeti's

36 of 36 modules rc 0; total 935 s of checker time; slowest `Niemeier.ComplexZero` (114 s).

| Module | rc | seconds |
|---|---|---|
| `Niemeier.Bridge` | 0 | 84 |
| `Niemeier.Rootful` | 0 | 21 |
| `Niemeier.Frustrated` | 0 | 18 |
| `Niemeier.Ramanujan` | 0 | 18 |
| `Niemeier.Shells` | 0 | 17 |
| `Niemeier.Hecke` | 0 | 18 |
| `Niemeier.Zeros` | 0 | 17 |
| `Niemeier.Complete` | 0 | 17 |
| `Niemeier.Audit` | 0 | 22 |
| `DualScale.Elenchus.LostNotebook.RogersRamanujan` | 0 | 22 |
| `DualScale.Elenchus.LostNotebook.PartitionMod5` | 0 | 18 |
| `DualScale.Elenchus.Autoresearch.JacobiCube` | 0 | 14 |
| `DualScale.Elenchus.Autoresearch.H06` | 0 | 13 |
| `DualScale.Elenchus.Autoresearch.RamanujanCongruences` | 0 | 18 |
| `DualScale.Elenchus.Autoresearch.TauCongruences` | 0 | 19 |
| `DualScale.Elenchus.Autoresearch.Tau691` | 0 | 19 |
| `DualScale.Elenchus.Autoresearch.Tau691Unconditional` | 0 | 53 |
| `DualScale.Elenchus.Autoresearch.Tau691Corollaries` | 0 | 18 |
| `DualScale.Elenchus.Autoresearch.TauDerivative` | 0 | 17 |
| `FrustratedOptimality.LeechCoeff` | 0 | 12 |
| `FrustratedOptimality.LeechTau` | 0 | 47 |
| `FrustratedOptimality.LeechHecke` | 0 | 14 |
| `FrustratedOptimality.LeechZeta` | 0 | 12 |
| `LeechM5.Bridge` | 0 | 13 |
| `FrustratedOptimality.LeechEM` | 0 | 14 |
| `FrustratedOptimality.LeechEncl` | 0 | 15 |
| `FrustratedOptimality.LeechZeroExist` | 0 | 13 |
| `FrustratedOptimality.LeechZero1` | 0 | 34 |
| `LeechM5.BridgeZero` | 0 | 15 |
| `Niemeier.Congruences` | 0 | 24 |
| `Niemeier.RealZeros` | 0 | 17 |
| `Niemeier.ComplexZero` | 0 | 114 |
| `Niemeier.RootSystems` | 0 | 28 |
| `FrustratedOptimality.LeechZeroGen` | 0 | 78 |
| `Niemeier.RealZeroIntervals` | 0 | 21 |
| `Niemeier.LevelTwoTrace` | 0 | 21 |

The Niemeier modules whose comments were corrected after the first replay were compiled again and
replayed again; the table gives the last run of each module.

`JacobiCube` is the copy in `compat/`. `LeechEM`, `LeechHecke`, `LeechTau`, `LeechZero1` and
`LeechZeroExist` are the copies in `lean-m5/compat` of FrustratedOptimality; `LeechZeroGen` is the
copy in `compat/` of this package (three `set_option` lines added); its other modules come from
its `lean/` directory.

## TauCeti: the 145 modules of the Niemeier lattices

145 of 145 modules rc 0; total 3207 s of checker time; slowest `TauCeti.LinearAlgebra.RootSystem.SimplyConnectedRootDatum.E6.Basic` (516 s).

## TauCeti: 232 more modules (level-one Hecke theory and `ReferenceLattices`)

232 of 232 modules rc 0; total 3013 s of checker time; slowest `TauCeti.NumberTheory.ModularForms.Petersson.FiniteIndex` (19 s).

Run as three processes side by side.

One call needed a second attempt, and the reason is a limit of the tool, not of the module:

- `TauCeti.LinearAlgebra.Matrix.ProjectiveSpecialLinearGroup`: first call rc 139 after 15 s (139 is a segmentation fault of `leanchecker`).

What is established: this module has a compiled sub-module (`.FinTwo`), and the call reaches it
(with unbuffered output, the only line printed before the crash is `replaying ….FinTwo`), so
`leanchecker` takes its argument as a prefix. The crash is reproducible (five runs), does not
depend on the stack or address-space limits (four combinations tried), and happens in
`Lean.findOLean` during the import of a module while another thread releases memory (`gdb`
backtrace). The cause inside the tool was not looked for further. `build_local.py --replay` now
replays such a module through a tree of links that hides its sub-modules (`solo_root`); the
`.olean` replayed is a byte-for-byte copy of the compiled one. Result of that call:

- `TauCeti.LinearAlgebra.Matrix.ProjectiveSpecialLinearGroup`: rc 0, 12 s.

The sub-module `.FinTwo` was replayed by its own call (rc 0). No other module in these lists
has a compiled sub-module. In all the calls counted above, the output of the checker is the
single line `replaying <module>` with the module that was asked for.

## Not replayed

The TauCeti modules that were already compiled in the TauCeti build directory (the closure of the
Leech lattice, built earlier for FrustratedOptimality's M5): not replayed here. Mathlib: not
replayed.
