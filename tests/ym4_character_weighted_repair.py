"""Exact weighted shared real repair and integer negative quadratic witness.
Production geometry sparse controls; no production feasibility assertion.
"""
from collections import defaultdict
from itertools import product
from ym4_character_fold import geometry, fold
import sys


def dot(a,b):
    return sum(v*b.get(k,0) for k,v in a.items())


def negative_witness(path):
    with open(path,encoding='ascii') as f:
        n,den=map(int,f.readline().split())
        assert n>0 and den>0
        v=list(map(int,f.readline().split()))
        a=[list(map(int,f.readline().split())) for _ in range(n)]
        assert not f.read().strip()
    assert len(v)==n and any(v) and all(len(row)==n for row in a)
    assert all(a[i][j]==a[j][i] for i in range(n) for j in range(i))
    q=sum(v[i]*a[i][j]*v[j] for i in range(n) for j in range(n))
    return n,den,q,sum(t*t for t in v)


def main():
    keys,P,labels,_,_=geometry()
    groups=defaultdict(list)
    for a,c in enumerate(labels):groups[c].append(a)
    # Numerators in units of 1/84: six planes 13 each, residual 6.
    # They minimize 6*sum_plane ||X_p||^2 + 13*||X_R||^2
    # at fixed sum, because 6*13 == 13*6. No PSD guarantee.
    shares=[13]*6+[6];costs=[6]*6+[13]
    assert sum(shares)==84 and len(set(w*s for w,s in zip(costs,shares)))==1
    probes=slots=0
    for mask in product(range(2),repeat=4):
        a,b=sorted(groups[mask],key=lambda k:(len(P[k]),k))[:2]
        C={(a,b):3,(b,a):3,(a,a):-2}
        F=fold(P,keys,[(i,j,v) for (i,j),v in C.items()]);assert F
        total=defaultdict(int)
        for share in shares:
            for k,v in fold(P,keys,[(i,j,share*v) for (i,j),v in C.items()]).items():total[k]+=v
        assert dict(total)=={k:84*v for k,v in F.items()}
        # Compare against nonoptimal allocation preserving the same total matrix.
        U={(a,a):2,(b,b):-3};assert U
        shifts=[1,-2,3,-4,5,-6,3];assert sum(shifts)==0
        obj0=obj1=0
        for w,s,t in zip(costs,shares,shifts):
            old={k:s*v for k,v in C.items()}
            new={k:old.get(k,0)+t*U.get(k,0) for k in C.keys()|U.keys()}
            obj0+=w*dot(old,old);obj1+=w*dot(new,new)
        assert obj1-obj0==sum(w*t*t for w,t in zip(costs,shifts))*dot(U,U)>0
        probes+=1;slots+=len(F)
    assert probes==16
    print('WEIGHTED|masks=%d|fold_slots=%d|share_den=84|plane_num=13|residual_num=6|weighted_stationarity=%d|PASS'%(probes,slots,probes))
    # Exact Rayleigh upper bound: q/(den*norm2) <= -a/b iff b*q <= -a*den*norm2.
    checks=0
    for den in (1,7,84,86016):
        for norm2 in (1,5,17,257):
            q=-2*den*norm2
            assert q<0 and 5*q<=-9*den*norm2
            assert not 5*q<=-11*den*norm2
            checks+=2
    print('RAYLEIGH|exact_bound_controls=%d|PASS'%checks)
    if len(sys.argv)==2:
        n,d,q,norm2=negative_witness(sys.argv[1]);assert q<0
        print('NEGATIVE|dimension=%d|denominator=%d|numerator=%d|vector_norm2=%d|PASS'%(n,d,q,norm2))
    print('SCOPE|weighted_sparse_controls_and_optional_negative_witness|joint_PSD_OPEN')
if __name__=='__main__':main()
