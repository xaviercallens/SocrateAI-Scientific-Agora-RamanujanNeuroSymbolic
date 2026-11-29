import mpmath as mp
mp.mp.dps = 520
a = 1000
f = lambda m: mp.power(m, m-2) / mp.power(a+m, m)
for K in [20000, 40000]:
    head = mp.fsum(f(mp.mpf(m)) for m in range(1, K))
    tail = mp.nsum(f, [K, mp.inf], method='euler-maclaurin')
    deficit = mp.mpf(1)/a - (head + tail)
    print("K=", K, "deficit =", mp.nstr(deficit, 12), " tail=", mp.nstr(tail, 5))
