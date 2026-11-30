#!/usr/bin/env python3
"""Integer path-area moments and rational face-factor bounds at b=3."""
from itertools import product, permutations
from functools import lru_cache
from math import gcd

B = tuple(product((-1, 0, 1), repeat=4))
W = 81*24*24
ZERO = (0,)*4


def require(ok, why):
    if not ok:
        raise ValueError(why)


def rev(w):
    return tuple((i,-s) for i,s in reversed(w))


def word(z):
    return tuple((i,s) for i,s in enumerate(z) if s)


def check_box(w, start, lo, hi):
    x = list(start)
    for i,s in w:
        x[i] += s
        require(all(a<=v<=b for a,v,b in zip(lo,x,hi)), 'path outside box')
    require(tuple(x)==start, 'not closed')


@lru_cache(None)
def area(w):
    # Commute one letter past perpendicular letters to the next same-axis
    # letter if it is inverse; then cancel. Each candidate is a legal filling.
    if not w:
        return 0
    candidates = []
    for i,(a,s) in enumerate(w):
        for j in range(i+1,len(w)):
            b,t=w[j]
            if a!=b:
                continue
            if t==-s:
                candidates.append(j-i-1+area(w[:i]+w[i+1:j]+w[j+1:]))
            break
    require(bool(candidates), 'no inverse cancellation')
    return min(candidates)


def moments(mu):
    n2=s2=t2=mass=paths=0
    hi=tuple(4 if i==mu else 1 for i in range(4))
    lo=(-1,)*4
    v0=tuple(-1 if i==mu else 0 for i in range(4))
    for z in B:
        w=word(z)
        ps=tuple(permutations(w))
        require(24%len(ps)==0,'weight')
        weight=(24//len(ps))**2
        v=tuple(-1 if i==mu else s for i,s in enumerate(z))
        transverse=tuple((i,s) for i,s in w if i!=mu)
        for a in ps:
            for b in ps:
                full=a+((mu,1),)*3+rev(b)+((mu,-1),)*3
                suffix=((mu,1),)*(1+z[mu])+rev(b)
                tree_loop=suffix+word(v)
                crossing_loop=transverse+suffix+((mu,-1),)
                check_box(full,ZERO,lo,hi)
                check_box(tree_loop,v,lo,(1,)*4)
                check_box(crossing_loop,v0,lo,(1,)*4)
                n,s,t=area(full),area(tree_loop),area(crossing_loop)
                require(n<=15 and s<=9 and t<=9,'area caps')
                mass+=weight;paths+=1
                n2+=weight*n*n;s2+=weight*s*s;t2+=weight*t*t
    require(mass==W and paths==10473,'path coverage')
    return n2,s2,t2


def fraction(a,b):
    g=gcd(a,b)
    return str(a//g)+'/'+str(b//g)


def main():
    expected=((2556288,496512,496512),(2556288,359424,496512),
              (2556288,249984,496512),(2556288,168192,496512))
    for mu in range(4):
        n,s,t=moments(mu)
        require((n,s,t)==expected[mu],'moments')
        # E n^2 <= (15/2)^2, E s^2 and E t^2 <= (10/3)^2.
        require(4*n<=225*W and 9*max(s,t)<=100*W,'rms')
        print('D3M_AREA|axis='+str(mu)+'|paths=10473|weight='+str(W)+'|n2='+str(n)+'|s2='+str(s)+'|t2='+str(t)+'|json=0')
    # r >= 1 - E n^2/(2*30^2) >= 31/32.
    require(32*2556288<=2*30*30*W,'mean floor')
    # Raw face quadratic floor >= 1 - (15/2+2*10/3)^2/(2*30^2).
    a,b=6,85
    d=2*30*30*a*a
    kden=d-b*b
    k_num,k_den=d//gcd(d,kden),kden//gcd(d,kden)
    require((k_num,k_den)==(2592,2303),'face bound')
    require(32*k_den<=31*k_num and 20*k_num<=23*k_den,'all factors')
    print('D3M_FACE|delta=1/30|mean_ge=31/32|raw_face_floor_ge=2303/2592|kappa_le=2592/2303|target_23/20=PASS|json=0')
    for p,q,cn,cd in ((201,200,29,10000),(257,256,9,5000)):
        # 1/(194*k^2)-k^2*c(t)
        num=cd*k_den**4-194*cn*k_num**4
        den=194*cd*k_num*k_num*k_den*k_den
        require(num>0,'positive locality floor')
        require(num*3000>=den,'floor at least 1/3000')
        print('D3M_LOCALITY|t='+fraction(p,q)+'|floor_ge='+fraction(num,den)+'|floor_ge_1/3000=PASS|json=0')
    # Replacing delta by 1/20 does not pass the same sufficient fast-rate test.
    den=2*20*20*a*a; lo=den-b*b
    require(10000*lo**4<=194*29*den**4,'larger delta control')
    print('D3M_SCOPE|delta_1/20_fast_test=REJECTED|D2_rate_65/64=OPEN|charged_uniform_floor=OPEN|continuum=OPEN|json=0')


if __name__=='__main__':
    main()
