"""First-order corrected Wilson pair mean; explicit integer pairs only."""
from math import gcd, comb, isqrt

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

def power(x,n):
    assert n>=0
    v=R(1)
    for _ in range(n):v=v*x
    return v

def mixed(l,t,j,k):
    v=[R(1)]
    for i in range(j+k):v.append(t*sum(comb(i,h)*v[h] for h in range(i+1)))
    c=[R(1)]
    for i in range(j):
        b=[R(0)]*(len(c)+1)
        for h,a in enumerate(c):b[h]+=a*R(2*i+3,2);b[h+1]+=a
        c=b
    return sum(a*v[h+k] for h,a in enumerate(c)).div(power(l,j))

def prod(A,B):return [(j+l,k+m,a*b) for j,k,a in A for l,m,b in B]
def mean(P,l,t):return sum(a*mixed(l,t,j,k) for j,k,a in P)
def sqrtup(x):
    assert R(0)<=x
    s=1<<100;y=R(isqrt(x.n*s*s//x.d)+1,s);assert x<=y*y
    return y

def ceil(x,s):return -((-x.n*s)//x.d)
BETA=9**12
P=[(0,0,R(1,2)),(1,0,R(9,2)),(2,0,R(3,4)),(1,1,R(1,2))]
Q=prod(P,P)+[(2,0,4),(1,0,2),(0,0,2),(3,0,1),(4,0,1),(2,2,1)]
B=[(2,0,1),(1,0,1),(0,0,1)]

def budget(l,t,cut):
    beta=BETA
    assert 4*cut<=beta and R(8,3)<=l<=6 and R(0)<=t
    z=l*R(cut,2)
    assert z.n//z.d-2*ceil(t,1)-2>=512
    H=[mixed(l,t,j,0) for j in range(5)]
    T=[mixed(l.div(2),2*t,j,0).div(1<<512) for j in range(4)]
    cap=72*beta*beta
    p=mean(P,l,t).div(beta)+(cap+1)*T[0];low=R(1)-p
    assert R(0)<low
    var=(R(3,2)+2*t).div(l*l)
    assert var==H[2]-H[1]*H[1]
    p2=mean(prod(P,P),l,t)
    norm2=p2.div(beta*beta)+(cap+1)*(cap+1)*T[0]
    r2=mean(prod(Q,Q),l,t).div(power(R(beta),4))+2*(cap+1)*(cap+1)*T[0]+2*mean(prod(P,P),l.div(2),2*t).div((1<<512)*beta*beta)
    zerr=(sqrtup(var*r2)+sqrtup(var*p2).div(beta)*p).div(low)
    berr=sqrtup(mean(prod(B,B),l,t)*norm2).div(low*beta)
    U=[H[j]+4*H[j+1].div(beta)+cap*T[j] for j in range(4)]
    obs=(2*sum(U).div(beta*beta)+8*beta*cap*T[0]).div(low)
    return zerr.div(2)+berr+obs

def center(a,p,D):
    S=a+1;A=a.div(S);b=2*a.div(S*S)
    l=p+A;t=D.div(2*l)
    H=mixed(l,t,1,0)
    F1=[(1,0,R(-1,4)+3*b.div(4)),(0,0,-R(3,8).div(S)),(2,0,-S*b*b.div(8)),(1,1,R(-1,2))]
    Y1=[(2,0,A*b.div(4)-3*b*b.div(16)),(1,0,3*(b-A).div(4*S)),(0,0,-R(3,16).div(S*S))]
    cov=sum(c*mixed(l,t,j+1,k) for j,k,c in F1)-H*mean(F1,l,t)
    c=A*A.div(2);d=R(3,4).div(S)
    return d+c*H+(c*cov+mean(Y1,l,t)).div(BETA),l,t

def main():
    n=budget(R(8,3),R(12),512);w=budget(R(24,5),R(12000),16384)
    assert 2*n<R(1,10**17) and 2*w<R(7,10**7)
    print(f'BOX|narrow|width_1e21={ceil(2*n,10**21)}|PASS')
    print(f'BOX|wide|width_1e15={ceil(2*w,10**15)}|PASS')
    count=0
    for a in (4,R(9,2),5):
        for p in (4,R(9,2),5):
            for D in (0,64,256,4096,115200):
                a,p,D=R.of(a),R.of(p),R.of(D)
                if R(25)<p*p+D.div(BETA):continue
                y,l,t=center(a,p,D);e=budget(l,t,16384)
                assert R(0)<y-e and e<=w
                count+=1
    y,l,t=center(R(5),R(5),R(0));e=budget(l,t,512)
    assert R(3,14)-R(1,10**10)<y-e<=y+e<R(3,14)+R(1,10**10)
    print(f'GRID|wide_invariant_controls={count}|flat_center_1e18={ceil(y,10**18)}|flat_width_1e24={ceil(2*e,10**24)}|PASS')
    print('SCOPE|fixed_complement_mean=BOUNDED|Gibbs_expectation=OPEN')

if __name__=='__main__':main()
