"""Fiche T8: check, on every irreducible character of M24, the 2-adic relation
   chi(1A) = 7 chi(2A) - 6 chi(2B) + 8 chi(4A) + 24 chi(4B) + 32 chi(4C) - 64 chi(8A)  (mod 1024)
used by Gannon (arXiv:1211.5531, proof of Thm 1), and the facts used in the Sylow-3 argument.
Character values transcribed from the M24 character table (GHV arXiv:1006.0221 Table 1 and
Gannon arXiv:1211.5531 Table 1; on these 2-power classes all values are rational integers,
and conjugate pairs of irreducibles have equal values).
Run: python -I t8_chartable_check.py
"""
import os

# columns: 1A 2A 2B 4A 4B 4C 8A
ROWS = {
    "1": (1, 1, 1, 1, 1, 1, 1),
    "23": (23, 7, -1, -1, 3, -1, 1),
    "45": (45, -3, 5, -3, 1, 1, -1),
    "231": (231, 7, -9, -1, -1, 3, -1),
    "252": (252, 28, 12, 4, 4, 0, 0),
    "253": (253, 13, -11, -3, 1, 1, -1),
    "483": (483, 35, 3, 3, 3, 3, -1),
    "770": (770, -14, 10, 2, -2, -2, 0),
    "990": (990, -18, -10, 6, 2, -2, 0),
    "1035a": (1035, 27, 35, 3, -1, 3, 1),
    "1035b": (1035, -21, -5, 3, 3, -1, -1),
    "1265": (1265, 49, -15, -7, 1, -3, 1),
    "1771": (1771, -21, 11, 3, -5, -1, -1),
    "2024": (2024, 8, 24, 8, 0, 0, 0),
    "2277": (2277, 21, -19, -3, 1, -3, -1),
    "3312": (3312, 48, 16, 0, 0, 0, 0),
    "3520": (3520, 64, 0, 0, 0, 0, 0),
    "5313": (5313, 49, 9, 1, -3, -3, -1),
    "5544": (5544, -56, 24, -8, 0, 0, 0),
    "5796": (5796, -28, 36, -4, 4, 0, 0),
    "10395": (10395, -21, -45, 3, -1, 3, 1),
}
out = []
ok = True
for name, (a1, a2, b2, a4, b4, c4, a8) in ROWS.items():
    r = a1 - (7 * a2 - 6 * b2 + 8 * a4 + 24 * b4 + 32 * c4 - 64 * a8)
    out.append("%6s: chi(1A) - RHS = %d = %d * 1024" % (name, r, r // 1024) if r % 1024 == 0
               else "%6s: FAILS (%d)" % (name, r))
    ok = ok and r % 1024 == 0
# sum of squares of degrees = |M24| (with conjugate pairs counted twice) as a transcription check
pairs = {"45", "231", "770", "990", "1035b"}
s = sum(v[0] ** 2 * (2 if k in pairs else 1) for k, v in ROWS.items())
out.append("sum of squared degrees = %d ; |M24| = %d ; equal: %s" % (s, 244823040, s == 244823040))
out.append("|M24| = 2^10 3^3 5 7 11 23 : %s" % (2 ** 10 * 27 * 5 * 7 * 11 * 23 == 244823040))
out.append("relation holds on all irreducibles: %s" % ok)
print("\n".join(out))
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "t8_chartable_check_out.txt"), "w",
          encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")
