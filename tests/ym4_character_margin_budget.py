"""Integer stopping and adaptive share controls; no production PSD claim."""
from math import isqrt


def stop(sn,sd,tn,td,bn,bd,copies):
    assert sn>=0 and sd>0 and tn>=0 and td>0 and bn>0 and bd>0 and copies>0
    # ||minimum correction||^2 <= B^2 S/copies for identical independent maps.
    return bn*bn*sn*td*td<=copies*bd*bd*sd*tn*tn


def capacity(tn,td,in_,id_,rn,rd,bn,bd,q):
    """Largest grid share k/q with strictly positive remaining margin.

    t^2 > B^2 * (S_imag + (k/q)^2 S_real), all rational.
    Return -1 if even zero share fails; q if real residual is zero.
    """
    assert td>0 and id_>0 and rd>0 and bd>0 and bn>0 and q>0
    assert in_>=0 and rn>=0
    if tn<=0:return -1
    a=tn*tn*bd*bd*id_-bn*bn*in_*td*td
    if a<=0:return -1
    if rn==0:return q
    numerator=a*rd*q*q
    divisor=bn*bn*td*td*id_*rn
    return min(q,isqrt((numerator-1)//divisor))


def allocate(margins,imag,real,B,q):
    assert len(margins)==len(imag)==7 and imag[-1][0]==0
    caps=[capacity(*t,*i,*real,*B,q) for t,i in zip(margins,imag)]
    if min(caps)<0 or sum(caps)<q:return None
    # Deterministic feasible allocation, not an optimization of slack.
    shares=[];remaining=q
    for c in caps:
        k=min(c,remaining);shares.append(k);remaining-=k
    assert remaining==0
    return shares


def main():
    # Independent exhaustive strict-inequality checks on the share grid.
    checks=0
    for B in ((3,4),(80,1)):
        for q in (1,7,17,84):
            for t in ((0,1),(-1,1),(1,5),(1,1),(7,3),(100,1)):
                for im in ((0,1),(1,9),(4,7)):
                    for re in ((0,1),(1,11),(5,3)):
                        a,b=t;c,d=im;e,f=re;g,h=B
                        good=[k for k in range(q+1) if a>0 and a*a*h*h*d*f*q*q>g*g*b*b*(c*f*q*q+e*d*k*k)]
                        assert capacity(*t,*im,*re,*B,q)==max(good,default=-1)
                        checks+=1
    # Equal margins yield a known exact grid boundary: caps k=0..6,
    # strict at k<7 on a denominator 49, insufficient for seven blocks.
    for B in ((3,4),(80,1)):
        g,h=B
        for q in (7,49,84):
            m=[(g,7*h)]*7;im=[(0,1)]*7
            assert allocate(m,im,(1,1),B,q) is None
            m=[(2*g,7*h)]*7
            ans=allocate(m,im,(1,1),B,q)
            assert ans is not None and sum(ans)==q and all(49*k*k<4*q*q for k in ans)
            assert allocate([(0,1)]+m[1:],im,(1,1),B,q) is None
            assert allocate(m,im,(0,1),B,q)==[q]+[0]*6
    stops=0
    for B in ((3,4),(80,1)):
        g,h=B
        for copies in (1,7):
            for d in (1,17,65521,86016):
                assert stop(copies,d*d,g,h*d,g,h,copies)
                assert not stop(copies+1,d*d,g,h*d,g,h,copies)
                assert stop(0,1,0,1,g,h,copies)
                stops+=3
    print('CAPACITY|grid_controls=%d|seven_block_controls=24|strict_boundary=PASS'%checks)
    print('STOP|exact_controls=%d|single_and_joint=PASS'%stops)
    print('SCOPE|sufficient_compatible_residual_bounds_and_grid_share_only|production_PSD_OPEN')
if __name__=='__main__':main()
