#!/usr/bin/env python3
"""T10 fiche: congruence (local) lower bounds and finite checks.  Exact integer arithmetic only.

(1) For each form F and modulus M, R_M = {F(x,y)^2 mod M} (contains 0) and k_M(r) = least k with
    r in R_M + ... + R_M (k times).  Then w_F(n) >= k_M(n mod M) for every n (proved bound).
(2) H76: the recursion through odd terms; w(121) = 8, w(137) = 9 by the hand argument, checked
    against brute force; the class 9 mod 16 below 169.
(3) H107/H109: below 81 every term is prime to 3, so the number of terms is = n (mod 3).
(4) H166 and H107: the 4-descent lemma for even m, and the finite facts behind the families.
(5) The bounded Lean candidates of rama_check (n <= 300 / 400), re-evaluated in Python.
(6) Candido's identity x^4 + y^4 + (x+y)^4 = 2 (x^2 + xy + y^2)^2 (sympy).
Usage: python -I t10_local.py
"""
from math import isqrt
from itertools import combinations_with_replacement
import sympy as sp

FORMS = {"H76": (1, 1), "H107": (0, 1), "H109": (1, 2), "H166": (0, 2)}


def F(c, a, b):
    return a * a + c[0] * a * b + c[1] * b * b


def kM(c, M, kmax=12):
    R = sorted({pow(F(c, x, y), 2, M) for x in range(M) for y in range(M)})
    k = {0: 0}
    front = {0}
    for step in range(1, kmax + 1):
        nxt = {(s + t) % M for s in front for t in R}
        for v in nxt:
            k.setdefault(v, step)
        front = nxt
        if len(k) == M:
            break
    return [k.get(r, None) for r in range(M)], R


def norms(c, limit):
    s = set()
    Rr = 2 * isqrt(limit) + 2
    for a in range(-Rr, Rr + 1):
        for b in range(-Rr, Rr + 1):
            v = F(c, a, b)
            if 0 < v <= limit:
                s.add(v)
    return sorted(s)


def wtable(c, N):
    T = [m * m for m in norms(c, isqrt(N))]
    INF = 99
    w = [INF] * (N + 1)
    w[0] = 0
    for n in range(1, N + 1):  # plain dynamic programme (second method)
        best = INF
        for t in T:
            if t > n:
                break
            v = w[n - t] + 1
            if v < best:
                best = v
        w[n] = best
    return w, T


def reps(T, n, k):
    """all multisets of at most k elements of T with sum n (small n only)"""
    out = []
    Ts = [t for t in T if t <= n]
    for kk in range(1, k + 1):
        for comb in combinations_with_replacement(Ts, kk):
            if sum(comb) == n:
                out.append(comb)
        if out:
            return out
    return out


def main():
    print("(1) congruence lower bounds k_M(r) (w(n) >= k_M(n mod M))")
    for name, c in FORMS.items():
        for M in (16, 32, 64, 128, 9, 27, 81, 25, 49):
            ks, R = kM(c, M)
            mx = max(ks)
            arg = [r for r in range(M) if ks[r] == mx]
            line = f"  {name} M={M}: |R_M|={len(R)}, max k_M = {mx} at r in {arg[:12]}"
            if M == 16:
                line += f"\n      k_16 by r = {ks}"
            print(line)
    # H76: k_128(r) for r not = 0 mod 16 depends only on r mod 16?
    ks128, _ = kM((1, 1), 128)
    ks16, _ = kM((1, 1), 16)
    print("  H76: k_128(r) == k_16(r mod 16) for all r with 16 not | r:",
          all(ks128[r] == ks16[r % 16] for r in range(128) if r % 16))
    print("  H76: k_16(r) == r mod 8 for r mod 8 != 0, k_16(8) = 8:",
          all(ks16[r] == r % 8 for r in range(16) if r % 8) and ks16[8] == 8)

    print("\n(2) H76 small table and the class 9 mod 16")
    c = FORMS["H76"]
    N0 = 20000
    w, T = wtable(c, N0)
    print("  T up to 200:", [t for t in T if t <= 200])
    print("  elements of T that are 9 mod 16, up to 400:", [t for t in T if t <= 400 and t % 16 == 9])
    cls9 = [(n, w[n], 1 + w[(n - 9) // 16]) for n in range(9, 169, 16)]
    print("  n = 9 mod 16, n < 169: (n, w(n), 1 + w((n-9)/16)):", cls9)
    print("  all equal:", all(a == b for _, a, b in cls9))
    print("  representations: 121 ->", reps(T, 121, 8)[:3], "; 137 ->", reps(T, 137, 9)[:3])
    # the recursion identity w(n) = min over decompositions (odd part, 16 * even part)
    print("  w(105), w(121), w(137) =", w[105], w[121], w[137])
    # reduction of class 9 mod 16 to six terms in the classes outside {0,7,8,15}
    bad6 = [m for m in range(1, N0 + 1) if m % 16 not in (0, 7, 8, 15) and w[m] > 6]
    print(f"  m <= {N0}, m mod 16 not in {{0,7,8,15}}, w(m) > 6: {bad6}")
    print("  residues {0,7,8,15} cap {1,2,9,10} (m and m-10 both bad) is empty:",
          not ({0, 7, 8, 15} & {(r + 10) % 16 for r in (0, 7, 8, 15)}))

    print("\n(3) below 81: number of terms = n (mod 3) for H107 and H109")
    for name in ("H107", "H109"):
        c = FORMS[name]
        w, T = wtable(c, 2000)
        small = [t for t in T if t < 81]
        print(f"  {name}: T below 81 = {small}, all = 1 mod 3: {all(t % 3 == 1 for t in small)}")
        hard = [(n, w[n]) for n in range(1, 81) if w[n] >= 6]
        print(f"  {name}: n < 81 with w >= 6: {hard}")
        print(f"  {name}: w(n) = n mod 3 (mod 3) for all n < 81: {all((w[n] - n) % 3 == 0 for n in range(1, 81))}")

    print("\n(4) 4-descent families (H166, H107)")
    for name, roots in (("H166", (59, 236, 286, 466, 71, 284)), ("H107", (11, 44, 14, 15, 60, 240, 960))):
        c = FORMS[name]
        w, T = wtable(c, 4000)
        for r in roots:
            rp = reps(T, r, 5)
            print(f"  {name}: w({r}) = {w[r]}; a shortest representation: {rp[0] if rp else None}")
        # odd squares are 1 mod 8, even terms are 4 * T
        odd = [t for t in T if t % 2]
        even = [t for t in T if t % 2 == 0]
        print(f"  {name}: odd elements = 1 mod 8: {all(t % 8 == 1 for t in odd)}; "
              f"even elements are 4*T: {all(t % 4 == 0 and (t // 4) in set(T) for t in even)}")

    print("\n(5) bounded Lean candidates (rama_check/keep_lean_batch1.jsonl), re-evaluated")
    for name, c, Nb in (("H76", (1, 1), 300), ("H107", (0, 1), 400), ("H109", (1, 2), 300), ("H166", (0, 2), 300)):
        w, T = wtable(c, Nb)
        if name == "H76":
            ok = all(w[n] <= 9 and ((w[n] <= 8) == (n != 137)) and
                     ((w[n] <= 7) == (not (n % 16 == 8 or n in (128, 121, 137)))) for n in range(1, Nb + 1))
        elif name == "H107":
            ok = all(w[n] <= 6 for n in range(1, Nb + 1))
            print("   H107 n<=400 with w=6:", [n for n in range(1, Nb + 1) if w[n] == 6])
        elif name == "H109":
            ok = all(w[n] <= 8 and ((w[n] <= 7) == (n != 47)) for n in range(1, Nb + 1))
        else:
            L = [51, 59, 71, 79, 111, 151, 183, 191, 223, 231, 236, 263, 271, 286]
            ok = all(w[n] <= 5 and ((w[n] <= 4) == (n not in L)) for n in range(1, Nb + 1))
        print(f"  {name} (n <= {Nb}): statement true in Python: {ok}")

    print("\n(6) Candido's identity")
    x, y = sp.symbols("x y")
    print("  x^4+y^4+(x+y)^4 - 2(x^2+xy+y^2)^2 expands to", sp.expand(x**4 + y**4 + (x + y)**4 - 2 * (x*x + x*y + y*y)**2))


if __name__ == "__main__":
    main()
