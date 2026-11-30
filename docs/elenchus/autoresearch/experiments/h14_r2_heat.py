import json
from fractions import Fraction as Fr
from collections import defaultdict
NQ=8
c={int(k):v for k,v in json.load(open('B500.json')).items()}
X={}  # (n,l)->coef of phi01
for n in range(NQ):
    for l in range(-2*n-2,2*n+3):
        D=4*n-l*l
        if D>=-1: X[(n,l)]=Fr(c[D],2)
def mul(A,B):
    R=defaultdict(Fr)
    for (n1,l1),a in A.items():
        for (n2,l2),b in B.items():
            if n1+n2<NQ: R[(n1+n2,l1+l2)]+=a*b
    return {k:v for k,v in R.items() if v}
def inv1(A): # A=1+..., inverse in q
    R={(0,0):Fr(1)}
    # iterative: R = 1 - (A-1)R
    Am={k:v for k,v in A.items() if k!=(0,0)}
    for _ in range(NQ):
        T=mul(Am,R); R={(0,0):Fr(1)}; 
        for k,v in T.items(): R[k]=R.get(k,0)-v
    return R
# phi_{-2,1} = (y-2+1/y) prod (1-q^n y)^2 (1-q^n/y)^2 /(1-q^n)^4
Y={(0,1):Fr(1),(0,0):Fr(-2),(0,-1):Fr(1)}
for n in range(1,NQ):
    f={(0,0):Fr(1),(n,1):Fr(-1)}; g={(0,0):Fr(1),(n,-1):Fr(-1)}; h={(0,0):Fr(1),(n,0):Fr(-1)}
    hi=inv1(h)
    for t in (f,f,g,g,hi,hi,hi,hi): Y=mul(Y,t)
def L(A): return {(n,l):(4*n-l*l)*v for (n,l),v in A.items()}
def E(k,cst):
    from sympy import divisor_sigma
    return {(n,0):(Fr(1) if n==0 else cst*int(divisor_sigma(n,k-1))) for n in range(NQ)}
E2=E(2,Fr(-24));E4=E(4,Fr(240));E6=E(6,Fr(-504))
def add(*ts):
    R=defaultdict(Fr)
    for co,A in ts:
        for k,v in A.items(): R[k]+=co*v
    return {k:v for k,v in R.items() if v}
# unknown coeffs: LX = a E2 X + b E4 Y ; LY = cc E2 Y + d X
import sympy as sp
def fit(LA,B1,B2):
    # solve LA = s*B1 + t*B2 using least squares exact via sympy on all keys
    keys=set(LA)|set(B1)|set(B2)
    s,t=sp.symbols('s t')
    eqs=[sp.Rational(LA.get(k,0).numerator,LA.get(k,0).denominator)-s*sp.Rational(B1.get(k,0).numerator,B1.get(k,0).denominator)-t*sp.Rational(B2.get(k,0).numerator,B2.get(k,0).denominator) for k in keys]
    sol=sp.solve(eqs,[s,t],dict=True); return sol
print("LX",fit(L(X),mul(E2,X),mul(E4,Y)))
print("LY",fit(L(Y),mul(E2,Y),X))
d=add((1,X),(-1,Y)); print("X-Y mod 3 all integral multiples of 3:", all(v.denominator==1 and v.numerator%3==0 for v in d.values()))
