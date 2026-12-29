"""Shared by H153 to H160 (round 13): RAMA v2 and v3 from scripts/, products written from their factors, counts."""
import random
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(REPO / "scripts"))
import rama_search as rs  # noqa: E402,F401
import rama_v2 as v  # noqa: E402,F401
import rama_v3 as w  # noqa: E402,F401


def poch(factors: list[tuple[int, int, int, int]], n: int) -> list[int]:
    """prod over (sg, r, P, pw) of (sg x^r; x^P)_inf^pw modulo x^n, 1 <= r <= P, pw in Z (negative: divide).
    Built factor by factor, (1 - sg x^k) for k = r, r + P, ..., independently of rama_search."""
    s = [1] + [0] * (n - 1)
    for sg, r, p, pw in factors:
        assert 1 <= r <= p
        for _ in range(abs(pw)):
            for k in range(r, n, p):
                if pw > 0:
                    for i in range(n - 1, k - 1, -1):
                        s[i] -= sg * s[i - k]
                else:
                    for i in range(k, n):
                        s[i] += sg * s[i - k]
    return s


def E(d: int, pw: int = 1) -> tuple[int, int, int, int]:
    """(x^d; x^d)_inf^pw as a factor of poch."""
    return (1, d, d, pw)


def T(r: int, p: int, pw: int = 1, sg: int = 1) -> tuple[int, int, int, int]:
    """(sg x^r; x^p)_inf^pw as a factor of poch."""
    return (sg, r, p, pw)


def scaled(c: int, shift: int, s: list[int], n: int) -> list[int]:
    out = [0] * n
    for i in range(n - shift):
        out[i + shift] = c * s[i]
    return out


def comps(series: list[int], m: int) -> dict[tuple[str, int], list[int]]:
    inv = v.inverse(series, len(series))
    return {(name, r): s[r::m] for name, s in (("s", series), ("1/s", inv)) for r in range(m)}


def count_products(rows: list[dict]) -> int:
    return sum(1 for r in rows if r["stage"] == "product")


def shuffled_tail(s: list[int], start: int, seed: int) -> list[int]:
    t = s[start:]
    random.Random(seed).shuffle(t)
    return s[:start] + t


def slim(rows: list[dict]) -> list[dict]:
    keep = ("of", "m", "r", "length", "stage", "expression", "period", "exponents", "first", "first_coefficient",
            "first_shift", "second", "second_period", "rebuilt_equal", "pool_size", "why", "denominator", "shift")
    return [{k: r[k] for k in keep if k in r} for r in rows]
