"""Radius-one Gaussian reference, integer residual certificate; not SU(2) Gibbs."""
from itertools import product, combinations
from collections import defaultdict, deque
from math import isqrt
from wilson_shell_symmetry import R

L=8
S=1<<72
AX=range(4)

def shift(x,i,d=1):return tuple(v+(d if j==i else 0) for j,v in enumerate(x))
def wrap(x):return tuple((v+3)%L-3 for v in x)
def word(x,i,j):return (((x,i),1),((shift(x,i),j),1),((shift(x,j),i),-1),((x,j),-1))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def nearest(a,b):
    assert b>0
    return (a+b//2)//b

def solve(mat,b):
    x=[0]*len(b);r=[S*v for v in b];p=r[:];rr=dot(r,r)
    for k in range(512):
        if rr <= (S//(1<<52))**2:break
        ap=mat(p);den=dot(p,ap);assert den>0
        x=[a+nearest(rr*v,den) for a,v in zip(x,p)]
        r=[S*v-u for v,u in zip(b,mat(x))]
        rr2=dot(r,r)
        p=[a+nearest(rr2*v,rr) for a,v in zip(r,p)]
        rr=rr2
    assert rr <= (S//(1<<52))**2
    assert r==[S*v-u for v,u in zip(b,mat(x))]
    return x,isqrt(rr)+1,k

def local():
    I=[(x,i) for x in product(range(-2,3),repeat=4) for i in AX if x[i]<2]
    tree={(shift(x,0,-1),0) for x in product(range(-1,2),repeat=4)}
    E=[e for e in I if e not in tree];ind={e:i for i,e in enumerate(E)}
    rows=[];keys=[]
    for x in product(range(-3,5),repeat=4):
        for i,j in combinations(AX,2):
            d={ind[e]:s for e,s in word(x,i,j) if e in ind}
            if d:rows.append(d);keys.append((x,i,j))
    inc=defaultdict(list)
    for p,d in enumerate(rows):
        for e in d:inc[e].append(p)
    unknown=list(map(len,rows));q=deque(i for i,n in enumerate(unknown) if n==1);cert={}
    while q:
        p=q.popleft();u=[e for e in rows[p] if e not in cert]
        if len(u)!=1:continue
        e=u[0];s=rows[p][e];c={p:s}
        for f,t in rows[p].items():
            if f==e:continue
            for k,v in cert[f].items():c[k]=c.get(k,0)-s*t*v
        cert[e]={k:v for k,v in c.items() if v}
        for j in inc[e]:
            unknown[j]-=1
            if unknown[j]==1:q.append(j)
    assert len(cert)==len(E)==1919 and len(rows)==4800
    for e,c in cert.items():
        d=defaultdict(int)
        for p,v in c.items():
            for f,t in rows[p].items():d[f]+=v*t
        assert {f:v for f,v in d.items() if v}=={e:1}
    F=sum(v*v for c in cert.values() for v in c.values());assert F==3140
    # D maps all relative edge fields to their curls, tree gauge does not change image.
    def curl(x):return [sum(s*x[e] for e,s in d.items()) for d in rows]
    def mat(x):
        out=[0]*len(E)
        for d,v in zip(rows,curl(x)):
            for e,s in d.items():out[e]+=s*v
        return out
    b=[0]*len(E)
    for e,s in rows[keys.index(((0,0,0,0),0,1))].items():b[e]=s
    x,rr,k=solve(mat,b)
    # ||D (x-x*)|| <= sqrt(F) ||residual||; use 57.
    err=R(57*rr,S);assert err<R(1,1<<44)
    print(f'LOCAL|links=2000|tree=81|free=1919|rows=4800|left_inverse_frobenius_sq={F}|iterations={k}|error_lt_2^-44|PASS')
    return {key:R(v,S) for key,v in zip(keys,curl(x))},err

def periodic():
    V=list(product(range(-3,5),repeat=4));idx={x:i for i,x in enumerate(V)}
    adj=[[idx[wrap(shift(x,i,d))] for i in AX for d in (-1,1)] for x in V]
    def mat(x):return [8*v-sum(x[j] for j in a) for v,a in zip(x,adj)]
    # On zero-mean fields, periodic scalar Laplacian floor 2-sqrt(2)>1/2.
    # Rounding can add constants, which cancel exactly in curls.
    u=[];errs=[]
    for j in (0,1):
        b=[0]*len(V)
        for (x,i),s in word((0,0,0,0),0,1):
            if i==j:b[idx[x]]+=s
        assert sum(b)==0
        x,rr,k=solve(mat,b);u.append(x);errs.append(R(2*rr,S))
        print(f'PERIODIC|component={j}|sites={len(V)}|iterations={k}|residual_lt_2^-52|PASS')
    out={}
    for x in V:
        for i,j in combinations(AX,2):
            out[x,i,j]=R(sum(s*u[k][idx[wrap(y)]] for (y,k),s in word(x,i,j) if k<2),S)
    err=2*sum(errs);assert err<R(1,1<<44)
    return out,err

def mul(a,b):
    vals=[x*y for x in a for y in b];return min(vals),max(vals)
def sub(a,b):return a[0]-b[1],a[1]-b[0]
def scale(a,k):return mul(a,(k,k))
def interval(x,e):return x-e,x+e
def floor(x,s):return x.n*s//x.d
def ceil(x,s):return -floor(-x,s)

def main():
    C,ec=local();P,ep=periodic()
    source=((0,0,0,0),0,1)
    assert -ep<=P[source]-R(4095,8192)<=ep
    bank=[(tuple(s*2 if k==n else 0 for k in AX),i,j) for n,s in product(AX,(-1,1)) for i,j in combinations([k for k in AX if k!=n],2)]
    groups=((1,2,7,8),(3,9),(4,5,10,11),(6,12),(13,16,19,22),(14,15,17,18,20,21,23,24))
    for n,J in enumerate(groups,1):
        B=[]
        for j in J:
            p=bank[j-1];c=interval(C[p],ec);g=interval(P[p],ep)
            # Three independent colors; Y=|curl|^2/4. Wick + total covariance.
            v=scale(mul(c,sub(scale(g,R(2)),c)),R(3,8));B.append(v)
        lo=max(a for a,b in B);hi=min(b for a,b in B);assert lo<=hi
        if n in (2,4):
            assert lo<=R(0)<=hi
            # Swap axes 2 and 3: source fixed, representative orientation reversed.
            for j in J:
                x,i,k=bank[j-1];assert (i,k)==(2,3) and x[2]==x[3]==0
            lo=hi=R(0)
        p=bank[J[0]-1]
        print(f'ORBIT|{n}|members={len(J)}|representative={p}|C_1e12={floor(C[p]-ec,10**12)},{ceil(C[p]+ec,10**12)}|P_1e12={floor(P[p]-ep,10**12)},{ceil(P[p]+ep,10**12)}|B_1e12={floor(lo,10**12)},{ceil(hi,10**12)}|PASS')
    print('SCOPE|Gaussian_reference_only|nonlinear_Wilson_cross_values=OPEN')
if __name__=='__main__':main()
