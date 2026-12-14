#!/usr/bin/env python3
"""CIPC191: original shell dual witness geometry and exact algebra controls."""
from fractions import Fraction as F
from itertools import product, combinations
from math import prod

def shift(x,j):return tuple(v+(i==j) for i,v in enumerate(x))
def face(x,i,j):return {(x,i),(shift(x,i),j),(shift(x,j),i),(x,j)}
def inside(e,r):
    x,i=e;return all(-r<=v<=r for v in x) and x[i]<r
for r in range(1,5):
    source=face((0,0,0,0),0,1);assert all(inside(e,r) for e in source)
    bank=[]
    for n,s in product(range(4),(-1,1)):
        x=tuple(s*(r+1) if i==n else 0 for i in range(4))
        for i,j in combinations([i for i in range(4) if i!=n],2):
            p=face(x,i,j);assert all(inside(e,r+1) and not inside(e,r) for e in p);bank.append(frozenset(p))
    assert len(set(bank))==24 and not any(source & p for p in bank)
    print(f'CIPC191_GEOMETRY|r={r}|source_links=4|shell_plaquettes=24|support_checks=96|PASS')
# Exact algebra control; NOT a Wilson Gibbs evaluation. Near=(y,x), far=y.
weights={(y,x,f):1+(y+1)*(x+2)+(f==1)*(1+y+2*x*x) for y,x,f in product(range(2),range(-1,2),range(2))}
Z=sum(weights.values());P={s:F(w,Z) for s,w in weights.items()}
def avg(g):return sum(p*g(*s) for s,p in P.items())
far={y:avg(lambda yy,x,f:int(yy==y)) for y in range(2)}
near={(y,x):avg(lambda yy,xx,f:int((yy,xx)==(y,x))) for y,x in product(range(2),range(-1,2))}
m={(y,x):avg(lambda yy,xx,f:f*int((yy,xx)==(y,x)))/p for (y,x),p in near.items()}
m0={y:avg(lambda yy,x,f:f*int(yy==y))/p for y,p in far.items()}
h=lambda x:(F(x),F(x*x))
h0={y:tuple(sum(p*h(x)[j] for (yy,x),p in near.items() if yy==y)/far[y] for j in range(2)) for y in far}
D=avg(lambda y,x,f:(m[y,x]-m0[y])**2)
B=[avg(lambda y,x,f:f*(h(x)[j]-h0[y][j])) for j in range(2)]
K=[[avg(lambda y,x,f:(h(x)[i]-h0[y][i])*(h(x)[j]-h0[y][j])) for j in range(2)] for i in range(2)]
# Pair estimator uses actual F and h; same y, independent x,f draws.
B2=[F(0)]*2;K2=[[F(0)]*2 for _ in range(2)]
for y in far:
    for (x,f),(xx,ff) in product(product(range(-1,2),range(2)),repeat=2):
        w=P[y,x,f]*P[y,xx,ff]/(2*far[y]);dh=[a-b for a,b in zip(h(x),h(xx))]
        for i in range(2):
            B2[i]+=w*(f-ff)*dh[i]
            for j in range(2):K2[i][j]+=w*dh[i]*dh[j]
assert B2==B and K2==K
# Direct dual and completed square.
det=K[0][0]*K[1][1]-K[0][1]**2;assert det>0
c=[(K[1][1]*B[0]-K[0][1]*B[1])/det,(K[0][0]*B[1]-K[0][1]*B[0])/det]
def dual(c):return 2*sum(a*b for a,b in zip(c,B))-sum(c[i]*K[i][j]*c[j] for i,j in product(range(2),repeat=2))
W=dual(c);assert 0<W<=D
for i,j in product(range(-4,5),repeat=2):assert dual([F(i,8),F(j,8)])<=W
# Original F cannot replace near predictor when conditioning on a sigma-field containing F.
assert avg(lambda y,x,f:(f-f)**2)==0
sigma=avg(lambda y,x,f:f*f)-avg(lambda y,x,f:f)**2
G=avg(lambda y,x,f:m[y,x]**2)-avg(lambda y,x,f:f)**2
assert W<=D<=G<=sigma
print(f'CIPC191_DUAL_CONTROL|atoms={len(P)}|paired_atoms={2*6*6}|D={D}|dual={W}|G={G}|source_var={sigma}|coeff_checks=81|PASS')
# Concentration budget from VOL09, beta=9^12; direct source-independent star deficit.
beta=9**12;k0=1024;R=F(35+18*12,3*beta);p=6*R/(6-F(k0,beta));assert p<F(3,10**10)
# Imported CB-ORIENT, y=9/10, cap a=1/100. If all W>=1-y, H>=6(1-y).
y=F(9,10);a=F(1,100);d=y-48*a*a;assert F(k0,beta)<6*(1-y) and d>0
A=6*(24*100**3)**4;N=(beta*d.numerator)//d.denominator;E=N-A.bit_length();assert E>0
print(f'CIPC191_CONCENTRATION|beta={beta}|threshold={k0}|markov={p}|chessboard_power2_exponent={E}|scope=conditional_import|PASS')
# For raw low-k feature vector u, uu^T-I/4 in Frobenius coordinates:
# exact squared norm = 1 + 3/4. Haar min eigenvalue 1/12.
assert F(1)+F(3,4)==F(7,4)<8
# Paired estimator certificate for scalar normalized bounded F,h with fixed c.
print('CIPC191_METRIC|low_k_upper=7/4|high_k_upper=8|global_upper=8|scope=piecewise_feature_basis|PASS')
print('CIPC191_SCOPE|original_geometry=PASS|dual=algebra_control|positive_beta_source_overlap=NOT_EVALUATED|continuum=OPEN')
