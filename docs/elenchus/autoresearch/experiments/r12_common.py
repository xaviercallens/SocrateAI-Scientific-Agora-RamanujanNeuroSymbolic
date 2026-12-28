"""Shared by H150 to H152 (round 12): RAMA v2 from scripts/, the compiled specs, and the expected numerators."""
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(REPO / "scripts"))
import rama_search as rs  # noqa: E402,F401
import rama_v2 as v  # noqa: E402,F401
from r11_page50 import FORMULAS  # noqa: E402

N = 400


def norm_term(t):
    """(e, eps, a, b, sa, sb) with a <= b (f(A, B) = f(B, A))."""
    e, eps, a, b, sa, sb = t
    return (e, eps, a, b, sa, sb) if a <= b else (e, eps, b, a, sb, sa)


def term_set(terms):
    return frozenset(norm_term(tuple(t)) for t in terms)


def page50_expected(series: str, r: int):
    """(leading sign, leading power of x, numerator terms) of H147 for component r of u or v."""
    sg, xp, t1, e2, s2, t2 = FORMULAS[(series, r)]
    return sg, xp, term_set([(0, 1, t1[0], t1[1], -1, -1), (e2, s2, t2[0], t2[1], -1, -1)])


def compiled() -> dict:
    return {s["id"]: (s, v.compile_spec(s, N)) for s in v.load_specs()}
