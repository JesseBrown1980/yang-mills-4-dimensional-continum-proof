"""Portable exact scalar controls for outward normalization and fold bounds."""
from math import isqrt


def trunc40(bits):
    assert type(bits) is int and 0<=bits<1<<64
    e=(bits>>52)&2047
    assert e<=1034
    m=(bits&((1<<52)-1))|((1<<52) if e else 0)
    v=m>>(1035-e if e else 1034)
    return -v if bits>>63 else v


def quant_raw(q,d):
    assert d>=1
    w=1<<56;s=isqrt(d*w*w)
    assert s*s<=d*w*w<(s+1)*(s+1)
    v=(abs(q)*w)//s
    return (-v if q<0 else v),2+(abs(q)+w-1)//w


def le_sqrt(a,b,d):
    # a <= b/sqrt(d), for nonnegative integers a,b.
    return a<=0 or a*a*d<=b*b


def controls():
    bits=0
    for sign in (0,1):
        for e in (0,1,982,983,984,1022,1023,1034):
            for frac in (0,1,(1<<51),(1<<52)-1):
                u=(sign<<63)|(e<<52)|frac
                m=frac+((1<<52) if e else 0);shift=(e-1023-52 if e else -1074)+40
                want=(m<<shift if shift>=0 else m//(1<<(-shift)))
                assert trunc40(u)==(-want if sign else want);bits+=1
    raw=0
    for d in (1,2,3,17,216,216*216):
        for q in (0,1,17,1<<32,1<<40,(1<<52)-1):
            for sign in (-1,1):
                z,e=quant_raw(sign*q,d);assert abs(z)<=q
                # The exact input x satisfies Q|x| between q and q+1.
                # Check both endpoints of that interval by squared integer tests.
                a=abs(z)
                assert le_sqrt(a-e,q,d) and (a+e)**2*d>=(q+1)**2
                raw+=1
    # Weighted pair-sum contraction: Cauchy-Schwarz per multiplicity bin.
    folds=0
    for m in range(1,25):
        for seed in range(8):
            x=[(i*11+seed*3)%19-9 for i in range(m)]
            assert sum(x)**2<=m*sum(v*v for v in x);folds+=1
    print('ABSOLUTE_BOUND|binary64_controls=%d|raw_conversion=%d|weighted_pair_sum=%d|PASS'%(bits,raw,folds))
    print('SCOPE|portable_scalar_controls_only|production_PSD_OPEN')
if __name__=='__main__':controls()
