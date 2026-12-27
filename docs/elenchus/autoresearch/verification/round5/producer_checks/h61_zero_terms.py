"""Exact check of the sentence of deep/H61.md, section 6: for n + j + 1 <= 0 the sum over k of
(-1)^k x^(e(j,k)+nk)/(x;x)_k is 0, and it is NOT a substitution inside Z[[x]] (negative exponents occur
before the factor x^(j(j+1)) is put in).  Integers only, truncation x^N."""
N = 120
def inv_poch(k):                      # 1/(x;x)_k mod x^N
    s = [0] * N; s[0] = 1
    for m in range(1, k + 1):
        for i in range(m, N):
            s[i] += s[i - m]
    return s
def e(j, k): return j * (j + 1) + k * (j + 1) + k * (k - 1) // 2
bad = 0; cases = 0; neg = 0
for n in range(1, 5):
    for j in range(-n - 6, n + 3):
        total = [0] * N; k = 0
        m = -(n + j + 1)
        while True:
            ex = e(j, k) + n * k
            assert ex >= 0
            if ex >= N and k > 2 * abs(m) + 2: break
            if ex < N:
                p = inv_poch(k)
                for i in range(N - ex): total[ex + i] += (-1) ** k * p[i]
            if m >= 1 and k * (k - 1) // 2 - m * k < 0: neg += 1
            k += 1
        zero = all(c == 0 for c in total)
        cases += 1
        if (n + j + 1 <= 0) != zero: bad += 1
print(f"cases {cases}, mismatches {bad} (expected: zero exactly when n+j+1 <= 0), "
      f"terms of S(x^-m) with a negative exponent met: {neg}, truncation x^{N}")
raise SystemExit(1 if bad else 0)
