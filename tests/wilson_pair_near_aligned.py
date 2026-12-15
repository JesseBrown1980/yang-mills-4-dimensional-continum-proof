"""Near-aligned original two-link Wilson marginal, integer rational bounds."""
from math import gcd, comb

class R:
    def __init__(self,n,d=1):
        assert type(n) is int and type(d) is int and d>0
        g=gcd(n,d); self.n=n//g; self.d=d//g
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

def ipow(x,n):
    assert n>=0
    a=1
    for _ in range(n):a*=x
    return a

def floor(x,s=1):return x.n*s//x.d
def ceil(x,s=1):return -floor(-x,s)
def poisson(theta,n):
    v=[R(1)]
    for j in range(n):v.append(theta*sum((comb(j,i)*v[i] for i in range(j+1)),R(0)))
    return v

def moments(lam,theta,N,shift=0):
    v=poisson(theta,N);c=[R(1)];out=[]
    for j in range(N+1):
        out.append(sum((a*b for a,b in zip(c,v)),R(0)).div(ipow(lam,j)))
        nxt=[R(0)]*(len(c)+1)
        for i,a in enumerate(c):
            nxt[i]+=a*R(2*j+3+2*shift,2);nxt[i+1]+=a
        c=nxt
    return out

def enclose(N,m):
    beta=N*N;cut=512
    assert beta>=2048 and 0<=m<=8
    r=R(m,2*N);r2=r*r
    p=4+(R(1)-r2).div(1+r2)
    q=(2*r).div(1+r2)
    d=N*q;lam=p+R(5,6);theta=(d*d).div(2*lam)
    assert R(5)<lam<=R(6) and R(0)<=theta<=R(7)
    H=moments(lam,theta,4);J=moments(lam,theta,4,1)
    K=[theta*x for x in J]
    H2=moments(lam.div(2),2*theta,4)
    tail=[4*ipow(3,ceil(theta))*x*R(1,1<<floor(lam*R(cut,2))) for x in H2]
    cap=2*36*beta*beta
    lo=[];hi=[]
    for j in range(3):
        lo.append(H[j]-H[j+1].div(2*beta)-H[j].div(4*beta)-H[j+2]*R(3,4*beta)-K[j+1].div(2*beta)-tail[j])
        hi.append(H[j]+H[j+1]*R(4,beta)+cap*tail[j])
    assert R(0)<lo[0]<=hi[0] and R(0)<lo[1]<=hi[1]
    zlo,zhi=lo[1].div(hi[0]),hi[1].div(lo[0])
    err=((4*hi[2]+hi[1]+hi[0]).div(beta)+2*beta*cap*tail[0]).div(lo[0])
    c=R(25,72);base=R(1,8)
    yl,yh=c*zlo+base-err,c*zhi+base+err
    assert R(0)<yl<yh
    return yl,yh,base+c*H[1]

def main():
    for N in (3**6,3**12):
        prev=None
        for m in (0,1,2,4,8):
            lo,hi,lead=enclose(N,m)
            assert lo<=lead<=hi
            if N==3**12:assert hi-lo<R(1,10**8)
            if prev is not None:assert prev<lo
            prev=hi
            print(f'NEAR|beta={N*N}|m={m}|Y_1e9={floor(lo,10**9)},{ceil(hi,10**9)}|width_1e12={ceil(hi-lo,10**12)}|PASS')
    print('COMPLETE|cases=10|production=5|scaled_error=PASS|scope=fixed_near_aligned_complements')

if __name__=='__main__':main()
