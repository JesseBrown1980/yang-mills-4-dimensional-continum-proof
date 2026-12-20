from math import gcd,isqrt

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

def floor(x,s):return x.n*s//x.d
def ceil(x,s):return -floor(-x,s)
BETA=9**12
S=1<<120

def sqrt_interval(x):
    assert R(0)<=x
    z=isqrt(x.n*S*S//x.d)
    lo,hi=R(z,S),R(z+1,S)
    assert lo*lo<=x<=hi*hi
    return lo,hi

def h_interval(A,t):
    # A = squared norm; t nonnegative
    a,b=sqrt_interval(A)
    return sqrt_interval(A+1+2*a*t)[0],sqrt_interval(A+1+2*b*t)[1]

def parameters(A,B,C):
    al,ah=sqrt_interval(A)
    assert R(1)<al<=ah<=R(5)+R(1,S) and R(0)<C
    p0,p1=C.div(ah),C.div(al)
    q0=sqrt_interval(B-p1*p1)[0]
    q1=sqrt_interval(B-p0*p0)[1]
    assert R(1,2)<=q0<=q1<=5
    return al,ah,p0,p1,q0,q1

def derivative(A,P,t):
    al,ah,p0,p1,q0,q1=P
    sl,sh=sqrt_interval(R(1)-t*t)
    hl,hh=h_interval(A,t)
    assert R(0)<sl and R(0)<hl
    return p0-(q1*t).div(sl)+al.div(hh),p1-(q0*t).div(sh)+ah.div(hl)

def enclose(A,B,C):
    P=parameters(A,B,C);al,ah,p0,p1,q0,q1=P
    l,u=R(19,20),R(999,1000)
    assert R(0)<derivative(A,P,l)[0] and derivative(A,P,u)[1]<0
    for _ in range(52):
        m=(l+u).div(2);dl,dh=derivative(A,P,m)
        if R(0)<dl:l=m
        elif dh<0:u=m
        else:raise AssertionError('ambiguous root')
    rad=R(1,65536);w=R(1,1024*BETA)
    assert u-l<w
    mid=(l+u).div(2)
    assert R(19,20)<l-rad and u+rad<R(999,1000)
    assert R(19,20)<mid-w and mid+w<R(999,1000)
    # On [19/20,999/1000], |g'|<256; beta*256*(w+(u-l)/2)<1.
    assert R(0)<p0 and p1<=5 and ah<=5+R(1,S)
    assert R(1,23)*R(1,23)<R(1)-R(999,1000)*R(999,1000)
    assert R(1)<al-1 and q1<=5
    assert BETA*256*(w+(u-l).div(2))<1
    # On [19/20,1), -g''>=q0*27>=12.
    assert R(1)-R(19,20)*R(19,20)<R(1,9)
    assert R(12)<=q0*27
    exponent=floor(BETA*6*rad*rad,1)
    # density <= exp(beta g), lower on interval mid+-w >= exp(beta g*)/(3*16*(6 beta)^2).
    # h<=6; sinh argument >=1 on central interval.
    assert R(1)<=BETA*q0*R(1,23) and R(2)<=BETA*(al-1)
    factor=1024*3*16*36*BETA*BETA*BETA
    tailbits=exponent-factor.bit_length()
    assert tailbits>=250
    tail=R(1,1<<tailbits)
    # conditional E W = L(t) E[t_radial], L=(At+1)/h increasing for A norm>1.
    t0,t1=l-rad,u+rad
    h0,h1=h_interval(A,t0),h_interval(A,t1)
    wl=(al*t0+1).div(h0[1])*(R(1)-R(3,BETA))-2*tail
    wh=(ah*t1+1).div(h1[0])+2*tail
    assert R(0)<wl<wh<R(1)
    ylo=(R(1)-wh)*R(BETA,2);yhi=(R(1)-wl)*R(BETA,2)
    assert R(0)<ylo<=yhi
    return l,u,wl,wh,ylo,yhi,tailbits

def main(cases):
    rows={}
    for i,j,A,B,C in cases:
        if not (i or j):continue
        l,u,wl,wh,yl,yh,bits=enclose(A,B,C)
        rows[i,j]=(wl,wh)
        print(f'PAIR|u={i}|v={j}|t_1e12={floor(l,10**12)},{ceil(u,10**12)}|W_1e9={floor(wl,10**9)},{ceil(wh,10**9)}|Y={floor(yl,1)},{ceil(yh,1)}|tail_bits={bits}|PASS')
    a,b=rows[0,1];c,d=rows[1,0]
    assert a<=d and c<=b
    print('COMPLETE|noncollinear=3|swap_overlap=PASS|production=282429536481|scope=fixed_complement|PASS')

if __name__=='__main__':
    main([(0,1,R(25),R(109,5),R(23)),(1,0,R(109,5),R(25),R(23)),(1,1,R(109,5),R(109,5),R(529,25))])
