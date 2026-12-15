"""Integer-only centered error for the PR232 Poisson-gamma reference."""
from math import gcd, comb, isqrt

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

def power(x,n):
    assert n>=0
    x=R.of(x);v=R(1)
    for _ in range(n):v=v*x
    return v

def ceil(x,s=1):return -((-x.n*s)//x.d)
def sqrt_up(x):
    assert R(0)<=x
    s=1<<100
    a=isqrt(x.n*s*s//x.d)+1
    y=R(a,s);assert x<=y*y
    return y

def poisson(theta,n):
    v=[R(1)]
    for j in range(n):v.append(theta*sum((comb(j,i)*v[i] for i in range(j+1)),R(0)))
    return v

def mixed(lam,theta,j,k):
    # E[z^j n^k]: multiply the rising gamma polynomial by n^k.
    c=[R(1)]
    for i in range(j):
        nxt=[R(0)]*(len(c)+1)
        for l,a in enumerate(c):
            nxt[l]+=a*R(2*i+3,2);nxt[l+1]+=a
        c=nxt
    v=poisson(theta,j+k)
    return sum((a*v[l+k] for l,a in enumerate(c)),R(0)).div(power(lam,j))

BETA=9**12
# On z<=cut, |f-1| <= P(z,n)/beta. Nonnegative coefficients.
# P=1/2+(9/2)z+(3/4)z^2+(1/2)n z.
P=((0,0,R(1,2)),(1,0,R(9,2)),(2,0,R(3,4)),(1,1,R(1,2)))

def error(lam,theta,beta,cut):
    assert beta>=4*cut and R(0)<=theta and R(8,3)<=lam<=6
    assert (lam*R(cut,2)).n//(lam*R(cut,2)).d-2*ceil(theta)-2>=512
    H=[mixed(lam,theta,j,0) for j in range(5)]
    assert H[0]==1
    var=R(3,2)+2*theta
    var=var.div(lam*lam)
    assert var==H[2]-H[1]*H[1]
    K1=mixed(lam,theta,1,1)
    assert K1==theta*(theta+R(5,2)).div(lam)
    T=[mixed(lam.div(2),2*theta,j,0).div(1<<512) for j in range(3)]
    cap=72*beta*beta
    em=(H[1]+1+K1).div(2*beta)+3*H[2].div(4*beta)+T[0]
    low=R(1)-em;assert R(0)<low
    P2=sum((a*b*mixed(lam,theta,j+l,k+m) for j,k,a in P for l,m,b in P),R(0))
    # E[(f-1)^2] on full reference domain: f=0 beyond 2 beta.
    norm2=P2.div(beta*beta)+(cap+1)*(cap+1)*T[0]
    dz=sqrt_up(var*norm2).div(low)
    U=[H[j]+4*H[j+1].div(beta)+cap*T[j] for j in range(3)]
    obs=((4*U[2]+U[1]+U[0]).div(beta)+2*beta*cap*T[0]).div(low)
    return dz.div(2)+obs,dz,obs

def old_width(lam,theta,beta,cut):
    H=[mixed(lam,theta,j,0) for j in range(5)]
    K=[mixed(lam,theta,j,1) for j in range(4)]
    T=[mixed(lam.div(2),2*theta,j,0).div(1<<512) for j in range(3)]
    cap=72*beta*beta
    em=[(H[j+1]+H[j]+K[j+1]).div(2*beta)+3*H[j+2].div(4*beta)+T[j] for j in range(3)]
    ep=[4*H[j+1].div(beta)+cap*T[j] for j in range(3)]
    l=R(1)-em[0];assert R(0)<l
    zerr=(em[1]+ep[1]+H[1]*(em[0]+ep[0])).div(l)
    U=[H[j]+ep[j] for j in range(3)]
    obs=((4*U[2]+U[1]+U[0]).div(beta)+2*beta*cap*T[0]).div(l)
    return zerr+2*obs

def main():
    for name,lam,theta,cut in (('narrow',R(8,3),R(12),512),('wide',R(24,5),R(12000),16384)):
        e,dz,obs=error(lam,theta,BETA,cut);old=old_width(lam,theta,BETA,cut)
        assert 2*e<old
        print(f'BOX|{name}|old_width_1e12={ceil(old,10**12)}|new_width_1e12={ceil(2*e,10**12)}|mean_z_error_1e12={ceil(dz,10**12)}|observable_error_1e12={ceil(obs,10**12)}|improvement_floor={old.div(2*e).n//old.div(2*e).d}|PASS')
    count=0
    for a in (4,R(9,2),5):
        for p in (4,R(9,2),5):
            for D in (0,64,256,4096,115200):
                a,p,D=R.of(a),R.of(p),R.of(D)
                if R(25)<p*p+D.div(BETA):continue
                lam=p+a.div(a+1);theta=D.div(2*lam)
                e,_,_=error(lam,theta,BETA,16384)
                wide,_,_=error(R(24,5),R(12000),BETA,16384)
                assert e<=wide
                count+=1
    print(f'GRID|wide_invariant_controls={count}|PASS')
    print('SCOPE|fixed_complement_mean=BOUNDED|actual_Gibbs_expectation=OPEN|continuum=OPEN')

if __name__=='__main__':main()
