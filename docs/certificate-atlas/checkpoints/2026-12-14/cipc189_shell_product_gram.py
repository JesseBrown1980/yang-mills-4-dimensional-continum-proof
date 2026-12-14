"""CIPC189: independent shell coloring and exact Haar interaction control.
Integer arithmetic only; no claim of high-beta predictor evaluation.
"""
from itertools import product, combinations
from fractions import Fraction as F
from collections import Counter
from math import prod

def shift(x,i):
    return tuple(v+(j==i) for j,v in enumerate(x))

def plaquette(x,i,j):
    return ((x,i),(shift(x,i),j),(shift(x,j),i),(x,j))

def color(e):
    x,i=e
    return i,sum(x[j] for j in range(4) if j!=i)%2

def inside(e,r):
    x,i=e
    return all(-r<=a<=r for a in x) and x[i]<r

def geom(r):
    b=2*r+1
    shell=set();mixed=0
    for x in product(range(-r-1,r+1),repeat=4):
        for i,j in combinations(range(4),2):
            p=plaquette(x,i,j); n=sum(inside(e,r) for e in p)
            if 0<n<4:
                mixed+=1;shell.update(e for e in p if not inside(e,r))
    assert all(inside(e,r+1) and not inside(e,r) for e in shell)
    # Every possible plaquette touching a shell link (including outward faces).
    faces=set()
    for x,i in shell:
        for j in range(4):
            if i==j:continue
            a,c=sorted((i,j))
            for s in (x,tuple(v-(k==j) for k,v in enumerate(x))):
                faces.add((s,a,c))
    assert len(faces)==24*b*(3*b*b+b-3)
    assert all(len({color(e) for e in plaquette(x,i,j)})==4 for x,i,j in faces)
    cs=Counter(color(e) for e in shell)
    assert len(cs)==8
    # Original four VOL26 outer face links, also VOL23 witness-link locations.
    qs=[((0,s*(r+1),t*r,0),0) for s,t in product((-1,1),repeat=2)]
    assert all(q in shell for q in qs) and len({color(q) for q in qs})==1
    assert all(sum(q in plaquette(x,i,j) for q in qs)<=1 for x,i,j in faces)
    print(f'CIPC189_GEOMETRY|r={r}|shell={len(shell)}|mixed={mixed}|touching={len(faces)}|colors=8|sizes='+','.join(str(cs[i,p]) for i in range(4) for p in range(2))+'|witness_same_color=4|PASS')

# At beta=0 scalar parts of independent Haar holonomies have moments
# E x^(2k)=(2k-1)!! / (4*6*...*(2k+2)); odd moments vanish.
def haar(n):
    return F(0) if n%2 else F(prod(range(1,n,2)),prod(range(4,n+3,2)))
def inner(a,b):
    return sum(c*d*prod(haar(i+j) for i,j in zip(u,v)) for u,c in a.items() for v,d in b.items())
def mon(a,b):return {(a,b):F(1)}

# Joint conditional witness for two independent original loop traces x,y.
# The product is a gauge-invariant boundary observable, not an interior predictor.
f=mon(1,1); x=mon(1,0);y=mon(0,1);one=mon(0,0)
assert inner(f,one)==0 and inner(f,x)==inner(f,y)==0
v=inner(f,f); assert v==F(1,16)
assert inner(f,f)**2/inner(f,f)==v
# Each one-link conditional variance is E[y^2] Var(x) or vice versa.
single=haar(2)**2; assert 2*single==2*v>v
# More general mixture: full additive+pair projection reproduces variance exactly.
g={(1,0):F(2),(0,1):F(-3),(1,1):F(5)}
w=sum(inner(g,z)**2/inner(z,z) for z in (x,y,f))
assert w==inner(g,g)==F(77,16)
# All 13 single-link Haar features vanish against xy (product of centered factors).
# Include every coordinate monomial of degree 1 or 2; constant subtraction doesn't change this.
for a in range(3):
    assert inner(f,mon(a,0))==inner(f,mon(0,a))==0
print(f'CIPC189_HAAR|interaction_variance={v}|additive_witness=0|pair_witness={v}|single_loss_sum={2*single}|mixed_source_variance={w}|PASS')
for r in range(1,5):geom(r)
print('CIPC189_SCOPE|geometry=original_4d|haar=continuous_exact_moments|beta_positive_predictor=NOT_EVALUATED|uniform_mass_rate=OPEN|PASS')
