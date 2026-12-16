"""Original radius-one geometry; exact local SU(2) moments and support obstruction."""
from ym4_integer_ratio import F, div, integer_power
from itertools import product, combinations
from collections import defaultdict, Counter
from wilson_heatbath_moments import BETA, bracket, sqrt_bounds

AX=range(4); V=list(product(range(-3,5),repeat=4)); I=(1,0,0,0)
GROUPS=((1,2,7,8),(3,9),(4,5,10,11),(6,12),(13,16,19,22),(14,15,17,18,20,21,23,24))
C=[F(n,integer_power(10, 12)) for n in (73652216,-3423138,3191188493,-148398391,1964354431,-104722240)]
def shift(x,i):return tuple(((v+int(j==i)+3)%8)-3 for j,v in enumerate(x))
def word(x,i,j):return ((x,i,1),(shift(x,i),j,1),(shift(x,j),i,-1),(x,j,-1))
def edges(w):return {(x,i) for x,i,s in w}
SOURCE=word((0,0,0,0),0,1)
BANK=[word(tuple(s*2 if k==n else 0 for k in AX),i,j) for n,s in product(AX,(-1,1)) for i,j in combinations([k for k in AX if k!=n],2)]
W=[SOURCE]+BANK
weights=[F(0)]*25
for c,J in zip(C,GROUPS):
    for j in J:weights[j]=div(c, len(J))
assert sum(abs(c) for c in C)<F(1,100)

def qc(q):return (q[0],-q[1],-q[2],-q[3])
def qm(a,b):
    w,x,y,z=a;v,p,q,r=b
    return (w*v-x*p-y*q-z*r,w*p+x*v+y*r-z*q,w*q-x*r+y*v+z*p,w*r+x*q-y*p+z*v)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def scale(a,c):return tuple(c*x for x in a)
def prod(qs):
    q=I
    for a in qs:q=qm(q,a)
    return q

def coeff(w,e,field):
    # Re(U H) = dot(U, conjugate(H)); cyclically rotate to selected link.
    p=next(i for i,(x,j,s) in enumerate(w) if (x,j)==e)
    s=w[p][2]; rest=w[p+1:]+w[:p]
    H=prod(field[x,j] if t==1 else qc(field[x,j]) for x,j,t in rest)
    return qc(H) if s==1 else H

def imul(a,b):
    z=[x*y for x in a for y in b];return min(z),max(z)
def isum(a,b):return a[0]+b[0],a[1]+b[1]
def iscale(a,c):return imul(a,(c,c))
def covlin(a,b,axis,n2,m):
    # covariance tensor = transverse*I + (longitudinal-transverse)*ee^T.
    if n2==0:return (div(dot(a, b), 4),)*2
    u,v=m;long=(v[0]-integer_power(u[1], 2),v[1]-integer_power(u[0], 2));trans=(div(2 * u[0] - v[1], 3),div(2 * u[1] - v[0], 3))
    par=div(dot(a, axis) * dot(b, axis), n2)
    return isum(iscale(long,par),iscale(trans,dot(a,b)-par))

def main():
    inner={(x,i) for x in product(range(-2,3),repeat=4) for i in AX if x[i]<2}
    words=[word(x,i,j) for x in V for i,j in combinations(AX,2)]
    inc=defaultdict(list)
    for w in words:
        for e in edges(w):inc[e].append(w)
    assert len(inc)==16384 and all(len(v)==6 for v in inc.values()) and len(inner)==2000
    src=edges(SOURCE);bank=set().union(*(edges(w) for w in BANK));assert src.isdisjoint(bank) and src|bank<=inner
    # One-link random-scan support expansion. Exterior links can be read but not updated.
    reach=set(bank);dist=0;layers=[len(reach)]
    while not reach&src:
        reach|=set().union(*(edges(w) for e in reach&inner for w in inc[e]));dist+=1;layers.append(len(reach))
    print('GEOMETRY|links=16384|plaquettes=24576|interior=2000|source_links=4|shell_links='+str(len(bank))+'|PASS')
    print('SUPPORT|distance='+str(dist)+'|layers='+','.join(map(str,layers))+'|cross_zero_through_lag='+str(dist)+'|PASS')
    for j,J in enumerate(GROUPS,1):
        b=set().union(*(edges(BANK[i-1]) for i in J));r=b.copy();d=0
        while not r&src:
            r|=set().union(*(edges(w) for e in r&inner for w in inc[e]));d+=1
        pairs={(a,e) for a in src for e in b if any(a in edges(w) for w in inc[e])}
        assert d==(2,3,1,2,2,2)[j-1]
        print(f'CLASS|{j}|links={len(b)}|cross_zero_through_lag={d}|adjacent_pairs={len(pairs)}|PASS')
    unit=[I,(F(3,5),F(4,5),0,0),(F(3,5),0,F(4,5),0),(F(3,5),0,0,F(4,5))]
    # Flat and its rational pure gauge transform; one nonflat rational defect.
    gauge={x:unit[sum((j+1)*v for j,v in enumerate(x))%4] for x in V}
    flat={e:tuple(map(F,I)) for e in inc}
    pure={ (x,i):qm(gauge[x],qc(gauge[shift(x,i)])) for x,i in inc}
    defect=dict(flat);defect[((0,0,0,0),0)]=unit[1];defect[min(bank)]=unit[2]
    ref=None
    for name,field in [('flat',flat),('pure_gauge',pure),('two_defects',defect)]:
        vals=[];count=0
        for e in sorted(src|bank):
            a=[coeff(w,e,field) for w in inc[e]]
            axis=tuple(sum(v[j] for v in a) for j in AX);n2=dot(axis,axis)
            assert 0<=n2<=36
            # Direct oriented plaquette reconstruction on current link.
            for w,b in zip(inc[e],a):
                q=prod(field[x,i] if s==1 else qc(field[x,i]) for x,i,s in w)
                assert dot(field[e],b)==q[0];count+=1
            norm=sqrt_bounds(n2);m=bracket(BETA*norm[0],BETA*norm[1],2) if n2 else None
            g=tuple(F(0) for _ in AX)
            for w,c in zip(W,weights):
                if e in edges(w):g=add(g,scale(coeff(w,e,field),-BETA*c))
            y=scale(coeff(SOURCE,e,field),-BETA) if e in src else (F(0),)*4
            a=covlin(y,y,axis,n2,m);b=covlin(g,g,axis,n2,m);c=covlin(y,g,axis,n2,m)
            assert c==(0,0) and a[1]>=0 and b[1]>=0
            vals.append((a,b))
        if ref is None:ref=vals
        elif name=='pure_gauge':assert vals==ref
        s=div(sum((b[0] for a, b in vals), F(0)), len(inner));t=div(sum((b[1] for a, b in vals), F(0)), len(inner))
        assert s>0 and s<=t
        print(f'FIELD|{name}|local_staples={len(vals)}|orientation_checks={count}|witness_variance_1e12={s*integer_power(10, 12)//1},{-(-t*integer_power(10, 12)//1)}|PASS')
    print('SCOPE|fixed_field_local_conditional_moments|global_Gibbs_expectation_OPEN')
if __name__=='__main__':main()
