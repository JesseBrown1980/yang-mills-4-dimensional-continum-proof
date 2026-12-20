"""Integer-rational conditional variance bounds for the original Wilson pair."""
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
    def __rsub__(self,x):return R.of(x)+-self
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

def mean(P,l,t):return sum((a*mixed(l,t,j,k) for j,k,a in P),R(0))
def prod(P,Q):return [(j+l,k+m,a*b) for j,k,a in P for l,m,b in Q]
def sqrtup(x):
    assert R(0)<=x
    s=1<<100;y=R(isqrt(x.n*s*s//x.d)+1,s);assert x<=y*y
    return y
def ceil(x,s):return -((-x.n*s)//x.d)
def floor(x,s):return x.n*s//x.d
BETA=9**12
P=[(0,0,R(1,2)),(1,0,R(9,2)),(2,0,R(3,4)),(1,1,R(1,2))]
B=[(2,0,4),(1,0,1),(0,0,1)]

def budget(l,t,cut):
    beta=BETA
    assert 4*cut<=beta and R(8,3)<=l<=6 and R(0)<=t
    z=l*R(cut,2);assert floor(z,1)-2*ceil(t,1)-2>=512
    H=[mixed(l,t,j,0) for j in range(6)]
    T=[mixed(l.div(2),2*t,j,0).div(1<<512) for j in range(5)]
    cap=72*beta*beta
    p=mean(P,l,t).div(beta)+(cap+1)*T[0];low=R(1)-p
    assert R(0)<low
    V=(R(3,2)+2*t).div(l*l)
    K4=6*(R(3,2)+4*t).div(power(l,4))
    assert V==H[2]-H[1]*H[1]
    assert K4+3*V*V==H[4]-4*H[1]*H[3]+6*H[1]*H[1]*H[2]-3*power(H[1],4)
    norm2=mean(prod(P,P),l,t).div(beta*beta)+(cap+1)*(cap+1)*T[0]
    dz=sqrtup(V*norm2).div(low)
    # Centered quadratic variance, including change of mean.
    dv=sqrtup((K4+2*V*V)*norm2).div(low)+dz*dz
    vu=V+dv
    U=[H[j]+4*H[j+1].div(beta)+cap*T[j] for j in range(5)]
    # On the physical tail |m-m0|<=2 beta, V_cond and V0 <=2 beta^2.
    e2=((16*U[4]+8*U[3]+9*U[2]+2*U[1]+U[0]).div(beta*beta)+4*beta*beta*cap*T[0]).div(low)
    ve=((2*U[2]+3*U[1]+2*U[0]).div(beta)+4*beta*beta*cap*T[0]).div(low)
    # c<=1/2; slope of V0<=1/6. All envelopes monotone.
    err=dv.div(4)+sqrtup(vu*e2)+e2+dz.div(6)+ve
    # Cov(z,Y)=Cov(z,m); reference center c*V.
    cov_err=dv.div(2)+sqrtup(vu*e2)
    # X = sum of five exclusive scaled deficits on v. Up to an additive
    # constant, its angular mean is represented by K=p z/2-n.
    dn=sqrtup(t*norm2).div(low)
    dnvar=sqrtup((t+2*t*t)*norm2).div(low)+dn*dn
    mu4z=K4+3*V*V;mu4n=t+3*t*t
    dzn=sqrtup(sqrtup(mu4z*mu4n)*norm2).div(low)+dz*dn
    kerr=R(25,4)*dv+dnvar+5*dzn
    kup=R(25,2)*vu+2*(t+dnvar)
    crosserr=(R(5,2)*dv+dzn).div(2)+sqrtup(kup*e2)
    xerr=kerr+dn.div(2)
    return err,cov_err,V,H[1],crosserr,xerr

def evaluate(a,p,D,cut):
    S=a+1;A=a.div(S);l=p+A;t=D.div(2*l)
    err,ce,V,H1,xe,ve=budget(l,t,cut)
    c=A*A.div(2);s=A*A.div(2*S)
    center=c*c*V+R(3,8).div(S*S)+s*H1
    zn=t.div(l)
    cross=c*(p*V.div(2)-zn)
    vx=p*p*V.div(4)+t.div(2)-p*zn
    return center,err,c*V,ce,cross,xe,vx,ve

def main():
    n,nc,_,_,nx,nv=budget(R(8,3),R(12),512)
    w,wc,_,_,wx,wv=budget(R(24,5),R(12000),16384)
    print(f'BOX|narrow|variance_width_1e12={ceil(2*n,10**12)}|covariance_width_1e12={ceil(2*nc,10**12)}|exclusive_cov_width_1e12={ceil(2*nx,10**12)}|exclusive_var_width_1e12={ceil(2*nv,10**12)}|PASS')
    print(f'BOX|wide|variance_width_1e12={ceil(2*w,10**12)}|covariance_width_1e12={ceil(2*wc,10**12)}|exclusive_cov_width_1e12={ceil(2*wx,10**12)}|exclusive_var_width_1e12={ceil(2*wv,10**12)}|PASS')
    count=0
    for a0 in (4,R(9,2),5):
        for p0 in (4,R(9,2),5):
            for D0 in (0,64,256,4096,115200):
                a,p,D=R.of(a0),R.of(p0),R.of(D0)
                if R(25)<p*p+D.div(BETA):continue
                v,e,c,ce,x,xe,vx,ve=evaluate(a,p,D,16384)
                assert e<=w and ce<=wc and xe<=wx and ve<=wv and R(0)<v-e
                # Reference covariance block is PSD; true covariance is PSD
                # by construction, not by every point of interval product.
                assert R(0)<=vx and x*x<=v*vx
                count+=1
    v,e,c,ce,x,xe,vx,ve=evaluate(R(5),R(5),R(0),512)
    assert v==R(3,98) and c==R(3,196) and x==R(15,392) and vx==R(135,490)
    print(f'FLAT|var_1e12={floor(v-e,10**12)},{ceil(v+e,10**12)}|cov_zY_1e12={floor(c-ce,10**12)},{ceil(c+ce,10**12)}|PASS')
    print(f'FLAT_EXCLUSIVE|cov_1e12={floor(x-xe,10**12)},{ceil(x+xe,10**12)}|var_1e12={floor(vx-ve,10**12)},{ceil(vx+ve,10**12)}|PASS')
    print(f'COMPLETE|grid={count}|scope=conditional_shared_and_exclusive_plaquette_covariance|PASS')

if __name__=='__main__':main()
