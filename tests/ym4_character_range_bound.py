"""Structural equivariance and multiplicity-weighted normal operator bounds.
No numerical feasibility or production PSD assertion.
"""
from collections import Counter, defaultdict
from itertools import product
from ym4_anchor_character_assembly import make_basis
from ym4_anchor_character_basis import action, reflect, add
from ym4_gram_redistribution import sub, E, rows


def main():
    keys,ix,maps,signs,chars,piv=make_basis()
    # Each reflection sends (X,i) to (reflect(X,s)+shift_i,k),
    # with coefficients depending on i,k alone. Thus on ordered pairs
    # the induced Fourier action depends only on (Y-X,i,j), not X,Y.
    count=terms=0
    for s in signs:
        act=action(s)
        shifts={i:add(a,tuple(int(v<0) for v in s)) for i,(a,_) in enumerate(act)} if isinstance(act,list) else {i:add(a,tuple(int(v<0) for v in s)) for i,(a,_) in act.items()}
        for u,(X,i) in enumerate(keys):
            expected={ix[add(reflect(X,s),shifts[i]),k]:v for k,v in act[i][1].items()}
            assert maps[s][u]==expected
            count+=1;terms+=len(expected)
    assert count==16*4672
    supports=defaultdict(set)
    for X,i in keys:supports[i].add(X)
    kinds=Counter(tuple(sorted(v)) for v in supports.values())
    hist=Counter()
    for a,na in kinds.items():
        for b,nb in kinds.items():
            for m in Counter(sub(y,x) for x in a for y in b).values():hist[m]+=na*nb
    assert sum(hist.values())==6086448 and sum(k*v for k,v in hist.items())==4672**2
    # For D=diag(m), D^(-1/2) L has orthonormal rows on attainable slots.
    # Prior exact norm bounds: ||P0||^2 <= 600/11, ||P0^-1||^2 <= 80.
    # Mask projection is orthogonal in character coordinates. Equivariance
    # guarantees that masking the unrestricted right inverse recovers any
    # compatible residual in the masked range, even if output group action
    # is not orthogonal. Thus singular values on range lie in [1/80,600/11].
    print('EQUIVARIANCE|lift_rows=%d|map_terms=%d|reflections=16|PASS'%(count,terms))
    print('RANGE|attainable_slots=%d|ordered_pairs=%d|min_m=%d|max_m=%d|PASS'%(sum(hist.values()),sum(k*v for k,v in hist.items()),min(hist),max(hist)))
    print('BOUND|normalized_normal_lower=1/6400|upper=360000/121|condition_upper=2304000000/121|range_only')
    # Independently enumerate all original anchor offset counts. The weighted
    # per-occurrence repair minimizes sum of squared corrections with cost
    # 1 on each plane occurrence and w on each residual occurrence.
    pc=Counter(sub(y,x) for _,bs,_ in rows() for x in bs for y in bs)
    rc=Counter(sub(y,x) for x in E for y in E)
    offsets=pc.keys()|rc.keys();checks=0
    for d in offsets:
        neg=tuple(-v for v in d);p,r=pc[d],rc[d]
        assert (p,r)==(pc[neg],rc[neg])
        for w in (1,2,4,8):
            scale=w*p+r;assert scale>0
            a,b=w,1
            assert p*a+r*b==scale and a==w*b
            # Perturb two occurrences, maintaining sum. The cross term
            # vanishes; the positive quadratic term is exact.
            weights=[1]*p+[w]*r;shares=[a]*p+[b]*r
            if len(weights)>1:
                u=[0]*len(weights);u[0]=3;u[-1]=-3
                base=sum(c*x*x for c,x in zip(weights,shares))
                trial=sum(c*(x+y)**2 for c,x,y in zip(weights,shares,u))
                assert trial-base==sum(c*y*y for c,y in zip(weights,u))>0
            checks+=1
    print('ANCHOR_WEIGHT|offsets=%d|plane_pairs=%d|residual_pairs=%d|weight_checks=%d|PASS'%(len(offsets),sum(pc.values()),sum(rc.values()),checks))
    print('SCOPE|structural_range_bound_and_weighted_projection|production_PSD_OPEN')
if __name__=='__main__':main()
