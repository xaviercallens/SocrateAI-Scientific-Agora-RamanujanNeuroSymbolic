"""H05 round1. Iter1: extend to n<16000. Iter2: independent sum-side check G = A*H to q^1500 (different computation).
Iter3: sign/growth structure by residue mod 8 (reason for finiteness of other zeros). Exact integers."""
import sys, os, time, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from _qint import theta_ratio, one, mul, mul_1m, div_1m
t0 = time.time(); N = 16000
A = theta_ratio(N, 8, 3, 1); B = theta_ratio(N, 8, 1, 3)
out = dict(N=N, seconds=round(time.time() - t0, 1))
zA = [n for n in range(N) if A[n] == 0]; zB = [n for n in range(N) if B[n] == 0]
out["A_zero_not_3mod4"] = [n for n in zA if n % 4 != 3]
out["A_all_3mod4_zero"] = all(A[n] == 0 for n in range(3, N, 4))
out["B_zeros_equal_2mod4"] = zB == list(range(2, N, 4))
for nm, s in (("A", A), ("B", B)):
    d = {}
    for r in range(8):
        idx = [n for n in range(10, N) if n % 8 == r]
        sg = sorted({(s[n] > 0) - (s[n] < 0) for n in idx})
        viol = [n for i, n in enumerate(idx[1:]) if abs(s[n]) < abs(s[idx[i]])]
        d[r] = dict(signs=sg, last_abs_decrease=max(viol) if viol else None)
    out[nm + "_mod8"] = d
# iter2: sum side to q^1500
M = 1500
def sumseries(sft):
    tot = [0] * M; n = 0
    while n * n + sft * n < M:
        t = one(M)
        for j in range(n): mul_1m(t, 2 * j + 1, -1)
        for j in range(1, n + 1): div_1m(t, 2 * j)
        for i in range(M - n * n - sft * n): tot[i + n * n + sft * n] += t[i]
        n += 1
    return tot
G = sumseries(0); H = sumseries(2)
out["iter2_G_equals_A_times_H_q1500"] = mul(A[:M], H) == G
Hp = one(M)
for k in range(1, M):
    if k % 8 in (3, 4, 5): div_1m(Hp, k)
out["iter2_H_is_product"] = H == Hp
out["iter2_perturbed_fails"] = mul(A[:M], H) != [G[0] + 1] + G[1:]
print(json.dumps(out))
