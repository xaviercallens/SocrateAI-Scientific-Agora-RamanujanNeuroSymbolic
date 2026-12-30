# T7: independent second computation of c(n) mod 385 for n <= NBIG, directly from the
# DEFINITION omega(q) = sum_k q^{2k(k+1)}/(q;q^2)_{k+1}^2 (Horner nesting), where each
# division by (1 - q^a) is a cumulative sum along residue classes mod a (numpy, mod 385).
# Compares with t7_big.py (Hecke-type identity + Newton inversion) on the whole range.
# Run: python -I t7_big_def.py [NBIG]
import sys, json, time
import numpy as np

NBIG = int(sys.argv[1]) if len(sys.argv) > 1 else 2_100_000
P = 385
N = NBIG


def div_one_minus(S, a):
    L = len(S)
    pad = (-L) % a
    T = np.concatenate([S, np.zeros(pad, dtype=np.int64)]).reshape(-1, a)
    T = np.cumsum(T, axis=0) % P
    return T.reshape(-1)[:L]


t0 = time.time()
K = 0
while 2 * (K + 1) * (K + 2) <= N:
    K += 1
S = None
for k in range(K, -1, -1):
    if S is None:
        S = np.zeros(N + 1, dtype=np.int64); S[0] = 1
    else:
        sh = 4 * (k + 1)
        T = np.zeros(N + 1, dtype=np.int64); T[0] = 1
        T[sh:] += S[: N + 1 - sh]
        S = T % P
    a = 2 * k + 1
    S = div_one_minus(div_one_minus(S, a), a)
t1 = time.time()

n = np.arange(N + 1)
res = {"NBIG": N, "time_s": round(t1 - t0, 1)}
D = json.load(open("t7_data.json"))
exact = [int(x) for x in D["c"]]
res["agrees_with_exact_n<=20000"] = all(int(S[i]) == exact[i] % P for i in range(len(exact)))
for l, (r, eps) in {5: (3, -1), 7: (7, 1), 11: (3, 1)}.items():
    sq = {(x * x) % l for x in range(1, l)}
    chi = np.array([0] + [1 if x in sq else -1 for x in range(1, l)])[(3 * n + 2) % l]
    mask = (n % 8 == r) & (chi == eps)
    res[f"law_mod{l}"] = {"cases": int(mask.sum()), "violations": int((S[mask] % l != 0).sum())}
H = np.load("c_mod385_hecke.npy")          # written by t7_big.py
m = min(len(H), len(S))
res["identical_to_t7_big_mod385_on_n<"] = m if bool(np.array_equal(H[:m], S[:m])) else "MISMATCH"
print(json.dumps(res, indent=1))
