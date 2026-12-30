/-
The solution side of the comparison: the four modules of `../Niemeier` that prove the eight
statements of `TauChallenge.lean`. Nothing is proved here.

Why not `Niemeier.Audit`: it imports `Niemeier.ComplexZero`, hence this package's copy of
`FrustratedOptimality.LeechZeroGen` (in `compat/`). The dependency `leech_m5` also builds modules
under `FrustratedOptimality`, and the comparator's export looks the module up there, where it is
not built. These four modules do not import it.
-/
import Niemeier.Hecke
import Niemeier.Frustrated
import Niemeier.Ramanujan
import Niemeier.Congruences
