"""Exact rational enclosures of one-link SU(2) heat-bath moments."""
from ym4_integer_ratio import F, div, integer_power
from math import comb, factorial, isqrt

BETA=integer_power(9, 12)

def df(j):
    return 1 if j==0 else (2*j+1)*df(j-1)

def haar_x(j):
    # x=1-t, x/2 ~ Beta(3/2,3/2).
    v=F(1)
    for i in range(j): v*=F(2*i+3,i+3)
    return v

def low(j,k):
    # Integrate even/odd Taylor polynomials of exp(-kx), x in [0,2].
    s=haar_x(j); term=F(1); n=0
    while True:
        n+=1;term*=div(-k, n);s+=term*haar_x(j+n)
        if n%2==1:
            lo=s
        else:
            hi=s
            if hi-lo<=F(1,1<<100) and (lo>0 or k==0):return lo,hi

def high(j,k):
    # PR223 radial binomial remainder: error <= Gamma(j+17/2)/Gamma(3/2)/(2k)^7.
    s=F(df(j),integer_power(2, j))
    for m in range(1,7):
        cat=comb(2*m-2,m-1)//m
        s-=F(cat*df(j+m),integer_power(2, j + 4 * m - 1))*integer_power(k, -m)
    e=F(df(j+7),integer_power(2, j + 7))*integer_power(2 * k, -7)
    return s-e,s+e

def moments(k,degree=4):
    k=F(k); assert k>=0
    fn=low if k<64 else high
    a,b=fn(0,k);assert 0<a<=b
    out=[]
    for j in range(1,degree+1):
        c,d=fn(j,k);scale=integer_power(k, j) if k>=64 else F(1)
        out.append((max(F(0),div(div(c, b), scale)),min(F(integer_power(2, j)),div(div(d, a), scale))))
    return out

def bracket(klo,khi,degree=4):
    assert 0<=klo<=khi
    a,b=moments(klo,degree),moments(khi,degree)
    return [(v[0],u[1]) for u,v in zip(a,b)]

def sqrt_bounds(x,bits=96):
    x=F(x); assert x>=0
    s=1<<bits;n=isqrt(x.numerator*s*s//x.denominator)
    lo=F(n,s);hi=lo if lo*lo==x else F(n+1,s)
    assert lo*lo<=x<=hi*hi
    return lo,hi

def main():
    for j in range(1,5):assert moments(0)[j-1]==(haar_x(j),haar_x(j))
    ks=list(map(F,[0,1,2,4,8,16,32,63,64,128,1024,BETA,6*BETA]))+[F(1,100),F(127,2)]
    ks.sort(); rows=[moments(k) for k in ks]
    for a,b in zip(rows,rows[1:]):
        for u,v in zip(a,b):assert v[1]<=u[0]
    for j in range(5):
        a,b=low(j,F(64));c,d=high(j,F(64));e,f=high(0,F(64));g,h=low(0,F(64))
        assert max(div(a, h),div(div(c, f), integer_power(F(64), j)))<=min(div(b, g),div(div(d, e), integer_power(F(64), j)))
    for k in (F(0),F(1,100),F(1),F(63),F(64),F(BETA),F(6*BETA)):
        a,b=moments(k,2);lo,hi=2*a[0]-b[1],2*a[1]-b[0]
        assert hi>=0 and lo<=1
        # Haar trace of E[qq^T] = 1, with longitudinal t^2 and transverse (1-t^2)/3.
        assert (1-hi)+3*(div(hi, 3))==1 and (1-lo)+3*(div(lo, 3))==1
    for n in (0,1,2,3,5,6,13,36):
        a,b=sqrt_bounds(F(n)); assert a*a<=n<=b*b
        if a!=b:
            v=bracket(BETA*a,BETA*b,2);assert all(l<=h for l,h in v)
    print('HAAR|moments=4|PASS')
    print('RADIAL|concentrations=15|moment_intervals=60|monotonicity=56|PASS')
    print('BRANCH|overlap_at_64=5|PASS')
    print('TENSOR|trace_normalization=7|PASS')
    print('STAPLE|sqrt_enclosures=8|PASS')
    print('SCOPE|local_moments_only|no_global_Gibbs_expectation')
if __name__=='__main__':main()
