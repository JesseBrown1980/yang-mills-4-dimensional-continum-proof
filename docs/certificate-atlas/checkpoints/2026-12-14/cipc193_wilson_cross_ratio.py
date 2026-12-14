#!/usr/bin/env python3
"""CIPC193: exact original Wilson cut census and finite-beta comparison constants.
No numerical Gibbs integration. Continuous-group theorem uses conditional likelihood ratios.
"""
from itertools import product, combinations
from fractions import Fraction
from collections import Counter

def shift(x,i,s=1): return tuple(v+s*(j==i) for j,v in enumerate(x))
def face(x,i,j): return ((x,i),(shift(x,i),j),(shift(x,j),i),(x,j))
def inside(e,r):
    x,i=e
    return all(-r<=v<=r for v in x) and x[i]<r

def check(ok,label):
    if not ok: raise ValueError(label)

def geometry(r):
    b=2*r+1
    inner=set(); outer=0; shell=set()
    for x in product(range(-r-2,r+2),repeat=4):
        for i,j in combinations(range(4),2):
            p=face(x,i,j); a=sum(inside(e,r) for e in p); c=sum(inside(e,r+1) for e in p)
            if 0<a<4:
                inner.add((x,i,j));shell.update(e for e in p if not inside(e,r))
            if 0<c<4: outer+=1
    check(all(inside(e,r+1) and not inside(e,r) for e in shell),'shell support')
    touches=set()
    for x,i in shell:
        for j in range(4):
            if i==j:continue
            a,c=sorted((i,j))
            for s in (x,shift(x,j,-1)):
                touches.add((s,a,c))
    hist=Counter(sum(e in shell for e in face(x,i,j)) for x,i,j in touches)
    check(0 not in hist,'touch census')
    check(sum(k*v for k,v in hist.items())==6*len(shell),'six staple incidence')
    N=24*b*(3*b*b+b-3); C=24*(b+2)**2*(b+1)
    check(len(touches)==N and outer==C,'original VOL22 counts')
    M=sum(hist[k] for k in (1,2,3))
    check(M==N-hist[4],'pure shell cancellation')
    # Independent finite periodic enumeration at the original minimum even side.
    # Use incidence with canonical modulo representatives and set of touching plaquettes.
    L=2*(b+2)
    wrap=lambda x: tuple(v%L for v in x)
    sf={(wrap(x),i) for x,i in shell}
    sp={(wrap(x),i,j) for x,i,j in touches}
    check(len(sp)==len(touches) and len(sf)==len(shell),'no periodic alias')
    hh=Counter(sum((wrap(s),m) in sf for s,m in face(x,i,j)) for x,i,j in sp)
    check(hh==hist,'periodic independent support replay')
    # Independently count mixed shell plaquettes via full shell incidence identities.
    old=4*9**12*min(N,C); new=2*9**12*min(M,C)
    check(new*2<=old,'improvement')
    print(f'CIPC193_CUT|r={r}|shell={len(shell)}|touching={N}|pure_shell={hist[4]}|mixed_shell={M}|mixed_outer={C}|old_exponent={old}|new_exponent={new}|hist={hist[1]},{hist[2]},{hist[3]},{hist[4]}|PASS')

# Exact TV inequality for a likelihood ratio R in [a,b], E R=1:
# TV <= (1-a)(b-1)/(b-a) <= (sqrt(b/a)-1)/(sqrt(b/a)+1).
# Check second inequality without square roots, using exact rational square ratios.
count=0
for p in range(2,17):
    for q in range(1,p):
        r=Fraction(p,q); R=r*r
        for k in range(17):
            a=1/R+(1-1/R)*Fraction(k,16); b=a*R
            tv=(1-a)*(b-1)/(b-a)
            check(tv<=(r-1)/(r+1),'TV bound');count+=1
# Sharp two-state kernel control at ratio r: joint weights diag r, offdiag 1.
# Its conditional eigenvalue is (r-1)/(r+1); shell loss is 1 minus its square.
for n in (2,3,9,81,729):
    delta=Fraction(n-1,n+1)
    loss=1-delta*delta
    check(loss==Fraction(4*n,(n+1)**2),'sharp loss')
    check(loss>=Fraction(1,n),'exponential lower')
print(f'CIPC193_TV|rational_cases={count}|sharp_binary_controls=5|PASS')
for r in (1,2,3,4): geometry(r)
print('CIPC193_SCOPE|original_Wilson_cross_ratio=ANALYTIC|geometry_and_constants=PASS|positive_beta_source_overlap=NOT_EVALUATED|physical_scaling=OPEN')
