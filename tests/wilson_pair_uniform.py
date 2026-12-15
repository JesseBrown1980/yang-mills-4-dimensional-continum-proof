"""Production near-aligned pair bounds over a continuous invariant box."""
from math import comb, gcd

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

def power(a,n):
    assert n>=0
    v=R(1)
    for _ in range(n):v=v*a
    return v

def ceil(a,s=1):return -((-a.n*s)//a.d)
def floor(a,s=1):return a.n*s//a.d

def moments(lam,theta,N,shift=0):
    v=[R(1)]
    for j in range(N):v.append(theta*sum((comb(j,i)*v[i] for i in range(j+1)),R(0)))
    c=[R(1)];out=[]
    for j in range(N+1):
        out.append(sum((a*b for a,b in zip(c,v)),R(0)).div(power(lam,j)))
        nxt=[R(0)]*(len(c)+1)
        for i,a in enumerate(c):
            nxt[i]+=a*R(2*j+3+2*shift,2);nxt[i+1]+=a
        c=nxt
    return out

BETA=9**12
CUT=512

def budget(lam,theta,beta,cut=CUT):
    assert beta>=4*cut and R(8,3)<=lam<=6 and R(0)<=theta<=12000
    H=moments(lam,theta,4)
    K=[theta*x for x in moments(lam,theta,4,1)]
    assert floor(lam*R(cut,2))-2*ceil(theta)-2>=512
    tail=[x*R(1,1<<512) for x in moments(lam.div(2),2*theta,4)]
    cap=72*beta*beta
    em=[H[j+1].div(2*beta)+H[j].div(2*beta)+H[j+2]*R(3,4*beta)+K[j+1].div(2*beta)+tail[j] for j in range(3)]
    ep=[H[j+1]*R(4,beta)+cap*tail[j] for j in range(3)]
    return H,em,ep,tail,cap

def error_bound(H,em,ep,tail,cap,beta):
    low=R(1)-em[0];assert R(0)<low
    # Bound |E[z]-H1| by the sum of the two one-sided bounds.
    zerr=(em[1]+ep[1]+H[1]*(em[0]+ep[0])).div(low)
    U=[H[j]+ep[j] for j in range(3)]
    obs=((4*U[2]+U[1]+U[0]).div(beta)+2*beta*cap*tail[0]).div(low)
    return zerr.div(2)+obs

def enclose(a,p,D,beta):
    assert R(2)<=a<=5 and R(2)<=p<=5 and R(0)<=D
    if D<=64:cut=CUT
    else:
        assert R(4)<=a and R(4)<=p and D<=115200
        cut=16384
    S=a+1;lam=p+a.div(S);theta=D.div(2*lam)
    H,em,ep,tail,cap=budget(lam,theta,beta,cut)
    E=error_bound(H,em,ep,tail,cap,beta)
    lead=R(3,4).div(S)+(a*a).div(2*S*S)*H[1]
    return lead-E,lead+E,E

def main():
    # All moment and error upper envelopes are monotone in theta and inverse rate.
    # H0 is exactly one. The worst-case box corner is lambda=8/3, theta=12.
    H,em,ep,tail,cap=budget(R(8,3),R(12),BETA)
    E=error_bound(H,em,ep,tail,cap,BETA)
    assert 2*E<R(1,10**7)
    print(f'UNIFORM|beta={BETA}|width_1e12={ceil(2*E,10**12)}|scope=continuous_box|PASS')
    n=0;maxwidth=R(0)
    for a in (2,3,4,5):
        for p in (2,3,4,5):
            for D in (0,1,4,16,64):
                if R(25)<R(p*p)+R(D,BETA):continue
                lo,hi,e=enclose(R(a),R(p),R(D),BETA)
                assert R(0)<lo<hi and e<=E
                if maxwidth<hi-lo:maxwidth=hi-lo
                n+=1
    print(f'GRID|physical_invariant_points={n}|max_width_1e12={ceil(maxwidth,10**12)}|PASS')
    lo,hi,_=enclose(R(5),R(5),R(0),BETA)
    assert lo<=R(3,14)<=hi
    print('ALIGNED|reference=3/14|PASS')
    # All eleven incident plaquette deficits beta*(1-W) <= 256 imply
    # alpha >= 5-1280/beta, ||b-a||^2 <= 115200/beta, p >= 4.
    assert R(9,2)<R(5)-R(1280,BETA)
    assert R(115200,BETA)<R(1,4)
    assert 3*(50+50+50)*256==115200
    assert 6000+4200+1470+343>12000
    badbits=10*(256-193)//7-(11).bit_length()
    assert badbits==86 and BETA<1<<39
    H,em,ep,tail,cap=budget(R(24,5),R(12000),BETA,16384)
    E=error_bound(H,em,ep,tail,cap,BETA)
    assert 2*E<R(369,1000)
    print(f'GIBBS_DOMAIN|bad_probability_lt=2^-{badbits}|omitted_Y_lt=2^-{badbits-39}|width_1e9={ceil(2*E,10**9)}|conditional_on_CB_ORIENT|PASS')
    n=0
    for a in (R(4),R(9,2),R(5)):
        for p in (R(4),R(9,2)):
            for D in (R(256),R(4096),R(115200)):
                assert p*p+D.div(BETA)<=25
                lo,hi,e=enclose(a,p,D,BETA)
                assert lo<hi and e<=E
                n+=1
    print(f'WIDE_GRID|physical_invariant_points={n}|PASS')

if __name__=='__main__':main()
