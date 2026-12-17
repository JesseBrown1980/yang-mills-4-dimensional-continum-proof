"""Integer factor-residual spectral floors for real symmetric matrices."""
from math import lcm, gcd


def lower_bound(a, ad, l, ld, sn, sd):
    """Return rational lower floor for A/ad, using L/ld and shift sn/sd."""
    n=len(a)
    assert n>0 and len(l)==n
    assert all(type(v) is int for v in (ad,ld,sn,sd)) and min(ad,ld,sd)>0
    assert all(len(row)==n and all(type(x) is int for x in row) for row in a+l)
    assert all(a[i][j]==a[j][i] for i in range(n) for j in range(i))
    assert all(l[i][j]==0 for i in range(n) for j in range(i+1,n))
    d=lcm(ad,ld*ld,sd); sa=d//ad; sl=d//(ld*ld); ss=sn*(d//sd)
    diag=[0]*n; off=[0]*n
    for i in range(n):
        for j in range(i+1):
            v=sa*a[i][j]-sl*sum(l[i][k]*l[j][k] for k in range(j+1))
            if i==j:diag[i]=v+ss
            else:off[i]+=abs(v);off[j]+=abs(v)
    floor=min(x-y for x,y in zip(diag,off))-ss
    g=gcd(floor,d)
    return floor//g,d//g


def controls():
    exact=perturbed=negative=0
    for n in range(1,9):
        for ld in (1,3,17):
            l=[[((i*7+j*3)%11-5) if j<i and i<n-1 else (i+1 if j==i and i<n-1 else 0) for j in range(n)] for i in range(n)]
            ad=ld*ld*7;sn=5;sd=7
            a=[[7*sum(x*y for x,y in zip(l[i],l[j]))-(sn*ld*ld if i==j else 0) for j in range(n)] for i in range(n)]
            assert lower_bound(a,ad,l,ld,sn,sd)==(-5,7);exact+=1
            # Add a rank-one PSD error: signed Gershgorin is exact for the two-entry control.
            b=[row.copy() for row in a];b[-1][-1]-=3
            want=-(sn*ld*ld+3);g=gcd(want,ad)
            assert lower_bound(b,ad,l,ld,sn,sd)==(want//g,ad//g);perturbed+=1
            # Off diagonal error with known minimum -2 in an isolated 2x2 block.
            if n>=2:
                zero=[[0]*n for _ in range(n)];c=[row.copy() for row in zero];c[0][1]=c[1][0]=2
                assert lower_bound(c,1,zero,1,0,1)==(-2,1);perturbed+=1
    for a,ad,l,ld,sn,sd in (([[1]],0,[[1]],1,0,1),([[1,2],[0,1]],1,[[1,0],[0,1]],1,0,1),([[1,0],[0,1]],1,[[1,1],[0,1]],1,0,1)):
        try:lower_bound(a,ad,l,ld,sn,sd)
        except AssertionError:negative+=1
        else:raise AssertionError('invalid accepted')
    print('FLOOR|exact_shifted_factors=%d|perturbed_controls=%d|invalid_rejected=%d|PASS'%(exact,perturbed,negative))
    print('SCOPE|real_symmetric_factor_residual_floor_only|production_joint_PSD_OPEN')


if __name__=='__main__':controls()
