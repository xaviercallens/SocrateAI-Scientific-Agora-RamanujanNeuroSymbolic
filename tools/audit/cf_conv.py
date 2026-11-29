import mpmath as mp
mp.mp.dps = 30
def cf(x, depth):
    v = mp.mpf((2*depth-1)**2)/(2*x)
    for k in range(depth-1, 0, -1):
        v = (2*k-1)**2/(2*x + v)
    return 4/(x + v)
for x in [mp.mpf('0.37'), mp.mpf('0.1'), mp.mpf(1), mp.mpf(3)]:
    t = (mp.gamma((x+1)/4)/mp.gamma((x+3)/4))**2
    row = []
    for d in [1000, 4000, 16000, 64000, 64001]:
        row.append(mp.nstr(cf(x, d)-t, 3))
    print("x=", x, "target", mp.nstr(t, 10), "diffs@1k,4k,16k,64k,64k+1:", row)
