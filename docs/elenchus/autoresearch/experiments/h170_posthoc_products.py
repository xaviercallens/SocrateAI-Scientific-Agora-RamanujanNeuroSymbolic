import sys; sys.path.insert(0, r"D:\agora_control\worktrees\rama\docs\elenchus\autoresearch\experiments")
import h170_unification as C
B=C.B
D=200
for m,coef in [(2,(-1,1,-1,0)),(3,(-1,1,-1,0)),(3,(-1,1,-1,1))]:
  s=B.all_sums(B.hfun(coef),m,3*D+20); seen=set()
  print("m",m,coef)
  for k,v in s.items():
    a=C.norm_list(v); c=C.compress(a[2],D)
    if c is None or tuple(c) in seen: continue
    seen.add(tuple(c))
    # exponents e_n with prod (1-y^n)^{-e_n} = c/c0
    f=[x/c[0] for x in c]; e=[0]*D; g=f[:]
    import math
    # log-derivative method
    L=[0.0]*D
    # n*a_n via recurrence: y f'/f = sum n e_n y^n/(1-y^n)
    num=[i*f[i] for i in range(D)]
    q=[0.0]*D
    for i in range(1,D):
      q[i]=num[i]-sum(q[j]*f[i-j] for j in range(1,i))
    # q = sum_n n e_n y^n/(1-y^n) -> mobius
    E=[0]*D
    for n in range(1,60):
      t=q[n]-sum(d*E[d] for d in range(1,n) if n%d==0)
      E[n]=round(t/n,3)
    print(" ",k,"d=?", E[1:43])
