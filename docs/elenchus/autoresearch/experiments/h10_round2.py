#!/usr/bin/env python3
"""H10 round 2: second, independent implementation, residues mod m via Kronecker substitution (exact integer arithmetic).

Independent of experiments/h10.py in: (i) Z_K3(tau,y=-1) from the Eisenstein-type formula Z = 24 P(y) phi_{-2,1}(y)
(P = Weierstrass p/(2 pi i)^2, divisor sums), not theta quotients; (ii) all products via the pentagonal-number
theorem E(q)=prod(1-q^n); (iii) arithmetic mod m with Newton inversion on Kronecker-packed Python ints.
Same Appell-Lerch sum (checked y-independent in h10.py for n<=50).
Usage: h10_round2.py N [modulus]   prints one JSON line.
"""
import json, sys, time

def legendre(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)

class Ring:
    def __init__(self, N, m):
        self.N, self.m = N, m
        self.bits = (N * m * m).bit_length() + 2
        self.bits += (-self.bits) % 8
        self.nb = self.bits // 8
    def pack(self, a):
        b = self.bits
        return int.from_bytes(b"".join((x % self.m).to_bytes(self.nb, "little") for x in a), "little")
    def unpack(self, v, n):
        raw = v.to_bytes((v.bit_length() + 7) // 8 + self.nb * n, "little")
        nb, m = self.nb, self.m
        return [int.from_bytes(raw[i * nb:(i + 1) * nb], "little") % m for i in range(n)]
    def mul(self, a, b):
        N = self.N
        return self.unpack(self.pack(a[:N]) * self.pack(b[:N]), N)
    def inv(self, a):  # a[0]==1
        N, m = self.N, self.m
        b = [1]; k = 1
        while k < N:
            k = min(2 * k, N)
            r = Ring(k, m)
            ab = r.mul(a[:k], b + [0] * (k - len(b)))
            t = [(-x) % m for x in ab]; t[0] = (t[0] + 2) % m
            b = r.mul(b + [0] * (k - len(b)), t)
        return b
    def pw(self, a, e):
        r = [1] + [0] * (self.N - 1)
        for _ in range(e): r = self.mul(r, a)
        return r

def h_modm(N, m):
    R = Ring(N, m)
    E1 = [0] * N
    k = 0
    while True:
        done = True
        for kk in ((k, -k) if k else (0,)):
            e = kk * (3 * kk - 1) // 2
            if e < N: E1[e] = (E1[e] + (-1) ** (kk % 2)) % m; done = False
        if done and k > 0: break
        k += 1
    E1inv = R.inv(E1)
    sub2 = lambda s: [s[i // 2] if i % 2 == 0 else 0 for i in range(N)]  # q -> q^2
    E2 = sub2(E1); E2inv = sub2(E1inv)
    E1inv2 = R.mul(E1inv, E1inv); E1inv4 = R.mul(E1inv2, E1inv2)
    E2sq = R.mul(E2, E2)
    Q = R.mul(E2sq, E1inv4)                      # prod((1+q^n)/(1-q^n))^2
    G = R.mul(Q, Q)
    S = [0] * N                                  # sum of odd divisors
    for d in range(1, N, 2):
        for n in range(d, N, d): S[n] += d
    c = [(24 * s) % m for s in S]; c[0] = 1
    Z = [(16 * x) % m for x in R.mul(c, G)]
    A = [0] * N
    for j in range(1, N):
        e = j * (j + 1) // 2
        if e >= N: break
        t = 0
        for pos in range(e, N, j):
            A[pos] = (A[pos] + 2 * (-1) ** t) % m; t += 1   # q^e/(1+q^j)=sum_t (-1)^t q^{e+jt}
        # A holds 2*sum q^e/(1+q^j); U = Q*(2A+1) = Q*(1+4*sum)
    twoA1 = [(2 * x) % m for x in A]; twoA1[0] = (twoA1[0] + 1) % m
    U = R.mul(Q, twoA1)
    V = [(z - 24 * u) % m for z, u in zip(Z, U)]
    assert all(v % 4 == 0 for v in V)            # needs 4 | m
    V = [(v // 4) % (m // 4) for v in V]
    R2 = Ring(N, m // 4)
    E1p = [x % (m // 4) for x in E1]
    E2invp = [x % (m // 4) for x in E2inv]
    E2inv4 = R2.pw(E2invp, 4) if False else None
    # h = V * E1^5 / E2^4 (mod m/4): E2^{-4}
    ee = R2.mul(E2invp, E2invp); ee = R2.mul(ee, ee)
    e5 = R2.pw(E1p, 5)
    return R2.mul(R2.mul(V, e5), ee), m // 4

if __name__ == "__main__":
    N = int(sys.argv[1]); t0 = time.time()
    P = 3 * 5 * 7 * 11 * 23
    m = int(sys.argv[2]) if len(sys.argv) > 2 else 4 * P
    h, mm = h_modm(N, m)
    out = {"id": "H10-round2", "N": N, "modulus": mm, "h_first": [x if x < mm // 2 else x - mm for x in h[:6]]}
    if mm % P == 0:
        laws = {}
        for p in (3, 5, 7, 11, 23):
            sel = [n for n in range(1, N) if legendre(1 - 8 * n, p) == -1]
            laws[p] = {"cases": len(sel), "violations": [n for n in sel if h[n] % p][:5]}
        out["laws"] = laws
    out["seconds"] = round(time.time() - t0, 1)
    out["h_head"] = h[:12]
    print(json.dumps(out))
