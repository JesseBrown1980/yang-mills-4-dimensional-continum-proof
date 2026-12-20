"""Exact aligned-staple Wilson pair; original geometry, integer rationals."""
from itertools import product, combinations
from math import gcd, comb

class R:
    def __init__(self,n,d=1):
        assert type(n) is int and type(d) is int and d>0
        g=gcd(n,d);self.n=n//g;self.d=d//g
    @staticmethod
    def of(x):return x if isinstance(x,R) else R(x)
    def __add__(self,x):
        x=R.of(x);return R(self.n*x.d+x.n*self.d,self.d*x.d)
    __radd__=__add__
    def __neg__(self):return R(-self.n,self.d)
    def __sub__(self,x):return self+-R.of(x)
    def __mul__(self,x):
        x=R.of(x);return R(self.n*x.n,self.d*x.d)
    __rmul__=__mul__
    def div(self,x):
        x=R.of(x);assert x.n>0;return R(self.n*x.d,self.d*x.n)
    def __lt__(self,x):
        x=R.of(x);return self.n*x.d<x.n*self.d
    def __le__(self,x):
        x=R.of(x);return self.n*x.d<=x.n*self.d
    def __eq__(self,x):
        x=R.of(x);return self.n==x.n and self.d==x.d

BETA=9**12
CUT=512

def geometry():
    dims=(2,2,2,10)
    def shift(x,i):return tuple((v+int(i==j))%dims[j] for j,v in enumerate(x))
    return tuple(((x,i,1),(shift(x,i),j,1),(shift(x,j),i,-1),(x,j,-1)) for x in product(*(range(d) for d in dims)) for i in range(4) for j in range(i+1,4))

def fields(words):
    x=(0,0,0,0);u=(x,0);v=(x,1)
    U=[];V=[];S=[]
    for w in words:
        p={(y,i) for y,i,s in w}
        if u in p and v in p:
            assert next(s for y,i,s in w if (y,i)==u)==-next(s for y,i,s in w if (y,i)==v)
            S.append(p-{u,v})
        elif u in p:U.append(p-{u})
        elif v in p:V.append(p-{v})
    assert (len(U),len(V),len(S))==(5,5,1)
    bank=U+V+S
    cand=sorted(set.union(*bank)-S[0])
    # Choose external links whose flips alter exactly one of the ten single-link plaquettes.
    unique=[next(e for e in cand if sum(e in p for p in bank)==1 and e in w) for w in U+V]
    assert len(set(unique))==10
    for a,b in product((1,3,5),repeat=2):
        flipped=set(unique[:(5-a)//2]+unique[5:5+(5-b)//2])
        def sign(p):return -1 if len(p&flipped)%2 else 1
        assert sum(sign(p) for p in U)==a and sum(sign(p) for p in V)==b and sign(S[0])==1
        yield a,b,len(flipped)

def enclose(a,b,beta):
    assert 1<=a<=5 and 1<=b<=5 and beta>=1024
    S=a+b;lam=R(S+a*b,S)
    assert R(3,2)<=lam and CUT<=beta
    G=[R(1)]
    for j in range(4):G.append(G[-1]*R(2*j+3,2).div(lam))
    # Tail <= G_j * 2^(j+2) * 2^-floor(lam CUT/2).
    e=lam.n*CUT//(2*lam.d)
    tail=[G[j]*R(1<<(j+2),1<<e) for j in range(3)]
    # Relative to e^(beta*S) sqrt(2/pi)/(beta*S)^(3/2), Z(beta*R) <= e^(beta*R).
    A=2*beta*beta*S*S
    raw=[]
    for j in range(3):
        lo=G[j]-G[j+1].div(2*beta)-G[j]*R(3,2*beta*S)-G[j+2]*R(S,8*beta)-tail[j]
        hi=G[j]+G[j+1]*R(4,beta)+tail[j]*A
        assert R(0)<lo<=hi
        raw.append((lo,hi))
    mean=raw[1][0].div(raw[0][1]),raw[1][1].div(raw[0][0])
    second=raw[2][0].div(raw[0][1]),raw[2][1].div(raw[0][0])
    assert mean[0]<=G[1]<=mean[1] and second[0]<=G[2]<=second[1]
    return mean,second

def ipow(a,n):
    assert n>=0
    v=1
    for _ in range(n):v*=a
    return v

def df(n):
    v=1
    for j in range(1,n+1,2):v*=j
    return v

def radial(j,k):
    s=R(df(2*j+1),ipow(2,j))
    for m in range(1,7):s-=R((comb(2*m-2,m-1)//m)*df(2*(j+m)+1),ipow(2,j+4*m-1)*ipow(k,m))
    e=R(df(2*(j+7)+1),ipow(2,j+14)*ipow(k,7))
    return s-e,s+e

def independent(beta):
    k=6*beta;d=radial(0,k);n=radial(1,k)
    a=n[0].div(d[1]);b=n[1].div(d[0])
    return a.div(6)-(b*b).div(72*beta),b.div(6)-(a*a).div(72*beta)

def floor(x,s):return x.n*s//x.d
def ceil(x,s):return -floor(-x,s)

def main(words):
    assert len(words)==480
    for a,b,n in fields(words):
        for beta in (1024,BETA):
            m,s=enclose(a,b,beta);scale=10**12
            if beta==BETA:assert m[1]-m[0]<R(1,10**9)
            print(f'PAIR|a={a}|b={b}|flips={n}|beta={beta}|z_1e12={floor(m[0],scale)},{ceil(m[1],scale)}|Y_1e12={floor(m[0].div(2),scale)},{ceil(m[1].div(2),scale)}')
    m,_=enclose(5,5,BETA)
    a,b=independent(BETA)
    assert m[1].div(2)<a
    print(f'INDEPENDENT|beta={BETA}|Y_1e12={floor(a,10**12)},{ceil(b,10**12)}|strict_pair_difference=PASS')
    print('COMPLETE|center_complements=9|coupling_cases=18|shared_plaquette=1|single_link_plaquettes=10|scope=fixed_aligned_staples|PASS')

if __name__=='__main__':main(geometry())
