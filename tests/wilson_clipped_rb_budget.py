from itertools import product
from math import gcd

def q(n,d=1):
    assert d>0
    g=gcd(n,d)
    return n//g,d//g

def add(a,b):return q(a[0]*b[1]+b[0]*a[1],a[1]*b[1])
def neg(a):return -a[0],a[1]
def mul(a,b):return q(a[0]*b[0],a[1]*b[1])
def le(a,b):return a[0]*b[1]<=b[0]*a[1]
def absq(a):return abs(a[0]),a[1]
def total(xs):
    a=q(0)
    for b in xs:a=add(a,b)
    return a
def clip(a,lo,hi):return lo if le(a,lo) else hi if le(hi,a) else a

def dual(y,g,Y,G):
    a,b=add(y,neg(Y)),add(g,neg(G))
    return add(mul(a,b),neg(mul(q(1,2),mul(b,b))))

# Imported rarity constant C=193 at beta=9^12. e^(7/10)>2 by four terms.
assert 6000+4200+1470+343>12000
for T in (128,160,192):
    a=2*T-193
    b=10*a//7-(6*T+3).bit_length()
    assert b>0
    print(f'BUDGET|T={T}|tail_bits={b}|range={2*T*T}')

# Abstract correlated finite law, not a Wilson Gibbs calculation.
# Each atom has (source, two shell deficits), same marginal weights in both replicas.
# p=1/16 and both overshoot moments for every marginal are <=p/2.
T=8;p=q(1,16);lo=q(-3*T*T,2);hi=q(T*T,2)
checks=blocks=0
for mode in range(6):
    atoms=[(mode,2,3),(7,1,6),(9,9,0),(0,9,9),(9,0,9)]
    weights=(120,5,1,1,1)
    assert sum(weights)==128
    P=[q(w,128) for w in weights]
    for j in range(3):
        for d in (1,2):
            e=total(mul(w,q(max(0,x[j]-T) if d==1 else max(0,x[j]-T)*max(0,x[j]-T))) for w,x in zip(P,atoms))
            assert le(e,mul(p,q(1,2)))
    for a,b in ((1,1),(1,-1),(-1,1),(-1,-1),(2,0),(0,2)):
        def values(x,clipped):
            y,v,w=x
            if clipped:y,v,w=min(y,T),min(v,T),min(w,T)
            return q(y),q(a*v+b*w,2)
        pairs=[]
        for i,j in product(range(5),repeat=2):
            raw=dual(*values(atoms[i],False),*values(atoms[j],False))
            cut=dual(*values(atoms[i],True),*values(atoms[j],True))
            assert le(lo,cut) and le(cut,hi)
            w=mul(P[i],P[j]);pairs.append((i,j,w,raw,cut));checks+=1
        tail=total(mul(w,absq(add(raw,neg(cut)))) for i,j,w,raw,cut in pairs)
        assert le(tail,mul(q(6*T+3),p))
        # Conditional integration into four complement groups; exact check of
        # clipping AFTER Rao-Blackwell integration, including biased raw tails.
        A=q(0);B=q(0);err=q(0)
        for x,y in product(range(2),repeat=2):
            rows=[(w,r,c) for i,j,w,r,c in pairs if i%2==x and j%2==y]
            mass=total(w for w,r,c in rows)
            rawsum=total(mul(w,r) for w,r,c in rows)
            cutsum=total(mul(w,c) for w,r,c in rows)
            raw=mul(rawsum,q(mass[1],mass[0]));cut=mul(cutsum,q(mass[1],mass[0]))
            clipped=clip(raw,lo,hi)
            assert le(lo,cut) and le(cut,hi)
            assert le(absq(add(raw,neg(clipped))),absq(add(raw,neg(cut))))
            A=add(A,rawsum);B=add(B,mul(mass,clipped));err=add(err,mul(mass,absq(add(raw,neg(clipped)))))
            blocks+=1
        assert le(absq(add(A,neg(B))),err) and le(err,tail)
        # Exact two-point TV adversary attains the range * TV coefficient.
        delta=q(1,1024)
        assert mul(add(hi,neg(lo)),delta)==q(2*T*T,1024)
print(f'CONTROLS|paired_atoms={checks}|conditional_blocks={blocks}|clipping_after_integration=PASS|TV_range=PASS')
# Independent bounded samples: conservative Hoeffding power-of-two budget.
T=128;R=2*T*T
for d in (1,16):
    n=R*R*40*d*d//2
    assert 2*n==R*R*40*d*d
    print(f'SAMPLE_BUDGET|error=1/{d}|failure_at_most=2^-40|N={n}')
print('SCOPE|actual_Gibbs_expectation=OPEN|mixing_certificate=OPEN')
