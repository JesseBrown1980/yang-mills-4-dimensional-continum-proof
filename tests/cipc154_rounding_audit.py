#!/usr/bin/env python3
"""CIPC154 candidate outward-enclosure checks on the actual D3P helpers.

For N an integer numerator, E >= 0 a numerator-error bound and S > 0,
c = N // S implies 0 <= N - S*c < S.  Thus
|true/S - c| <= E/S + (N-S*c)/S < E/S + 1.
floor(E/S)+2 is a conservative integer radius.  The old +1 is not
generally sufficient.  Historical receipts are not regenerated here.
"""
from itertools import product
import ym4_vol14d3p_exact as X


def req(ok, message):
    if not ok:
        raise SystemExit("CIPC154_FAIL|" + message)


def contains(ball, numerators, den):
    c, r = ball
    return r >= 0 and all(den*(c-r) <= n <= den*(c+r) for n in numerators)


def scalar_census(scale, step):
    old_bad = count = 0
    for a,b,ra,rb in product(range(-12,13),range(-12,13),range(6),range(6)):
        a,b,ra,rb = (v*step for v in (a,b,ra,rb))
        corners = [(a+sa*ra)*(b+sb*rb) for sa,sb in product((-1,1),repeat=2)]
        n = a*b
        e = abs(a)*rb+abs(b)*ra+ra*rb
        old = (n//scale,e//scale+1)
        old_bad += int(not contains(old,corners,scale))
        req(contains(X.smul((a,ra),(b,rb)),corners,scale),"scalar product")
        count += 1
    return count,old_bad


def scaling_census():
    count = 0
    for a,r,num,den in product(range(-8,9),range(5),range(-5,6),range(1,8)):
        corners = [(a-r)*num,(a+r)*num]
        req(contains(X.sscale((a,r),num,den),corners,den),"scalar scale")
        q=(a,-a,a+1,-a-1,r)
        z=X.qscale(q,num,den)
        for i in range(4):
            corners=[(q[i]-r)*num,(q[i]+r)*num]
            req(contains((z[i],z[4]),corners,den),"quaternion scale")
        count+=1
    return count


def quaternion_scalar_census(scale):
    count=0
    for a,r,c,t in product(range(-8,9),range(4),range(-8,9),range(4)):
        q=(a,-a,a+1,-a-1,r)
        z=X.qsmul(q,(c,t))
        for i in range(4):
            corners=[(q[i]+u*r)*(c+v*t) for u,v in product((-1,1),repeat=2)]
            req(contains((z[i],z[4]),corners,scale),"quaternion scalar product")
        count+=1
    return count


def main():
    saved=(X.P,X.ONE)
    try:
        X.P,X.ONE=2,4
        n,bad=scalar_census(4,1)
        req(n==22500 and bad==1080,"legacy rejection census")
        req(not contains((1,2),[0,14],4),"explicit legacy counterexample")
        req(contains(X.smul((7,0),(1,1)),[0,14],4),"explicit corrected example")
        scaled=scaling_census()
        qs=quaternion_scalar_census(4)
        X.P,X.ONE=saved
        n80,_=scalar_census(X.ONE,X.ONE//4)
        req(n80==22500,"production-scale coverage")
    finally:
        X.P,X.ONE=saved
    print("CIPC154|scale4=%d|legacy_rejected=%d|scale80=%d|scaling=%d|quaternion_scalar=%d|PASS"%
          (n,bad,n80,scaled,qs),flush=True)


if __name__=="__main__":
    main()
