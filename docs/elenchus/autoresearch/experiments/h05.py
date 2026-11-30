"""H05: zeros of the Goellnitz-Gordon continued-fraction ratio are exactly an arithmetic progression (plus one point)."""
import time, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _qint import theta_ratio, emit, one, mul_1m, div_1m, mul, inv
t0 = time.time()
N = 6000
A = theta_ratio(N, 8, 3, 1)      # (q^3,q^5;q^8)/(q,q^7;q^8) = G/H as products
B = theta_ratio(N, 8, 1, 3)      # reciprocal
za = {n for n in range(N) if A[n] == 0}
zb = {n for n in range(N) if B[n] == 0}
claimA = za == {n for n in range(N) if n % 4 == 3} | {4}
claimB = zb == {n for n in range(N) if n % 4 == 2}
# independent check from the defining sums, to q^119: G = sum q^(n^2)(-q;q^2)_n/(q^2;q^2)_n, H = same with q^(n^2+2n)
M = 120
def gg(s):
    tot = [0] * M
    n = 0
    while n * n + 2 * s * n < M:
        a = one(M)
        for k in range(1, n + 1):
            for i in range(M - 1, 2 * k - 2, -1):
                a[i] += a[i - (2 * k - 1)]
            div_1m(a, 2 * k)
        e = n * n + 2 * s * n
        for i in range(M - e):
            tot[e + i] += a[i]
        n += 1
    return tot
G, H = gg(0), gg(1)
sums_ok = mul(G, inv(H)) == A[:M] if True else False
# controls (must be False): wrong residue / wrong shift
ctrl = dict(zeros_at_4n_plus_1=all(A[n] == 0 for n in range(1, N, 4)),
            zeros_at_4n_plus_2_for_A=all(A[n] == 0 for n in range(2, N, 4)),
            zeros_at_4n_plus_3_for_B=all(B[n] == 0 for n in range(3, N, 4)),
            zeros_at_8n_plus_3_only_A=za == {n for n in range(N) if n % 8 == 3} | {4})
emit(id="H05", ok=claimA and claimB and sums_ok and not any(ctrl.values()), range="n<%d" % N, cases=2 * N,
     controls_failed=sum(1 for x in ctrl.values() if not x), controls_total=len(ctrl),
     seconds=round(time.time() - t0, 2),
     detail=dict(claimA=claimA, claimB=claimB, sums_match_products_to_q119=sums_ok,
                 A_first=A[:14], B_first=B[:14], nonAP_zeros_A=sorted(n for n in za if n % 4 != 3),
                 nonAP_zeros_B=sorted(n for n in zb if n % 4 != 2), controls=ctrl))
