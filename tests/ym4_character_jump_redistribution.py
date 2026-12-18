"""Exact common-residual preservation for affine character jumps."""
from collections import defaultdict
from itertools import combinations
from ym4_character_fold import geometry,fold


def controls():
    keys,P,labels,_,_=geometry()
    groups=defaultdict(list)
    for i,c in enumerate(labels):groups[c].append(i)
    labs=sorted(groups);assert len(labs)==16
    maps=[];dimensions=0
    for m,n in combinations(range(4),2):
        by=defaultdict(list)
        for c in labs:by[tuple(c[i] for i in range(4) if i not in (m,n))].append(c)
        maps.append({c:(k,offset) for k,cs in enumerate(by.values()) for c,offset in zip(cs,[sum(len(groups[d]) for d in cs[:j]) for j in range(len(cs))])})
        assert sum(len(groups[c]) for c in maps[-1])==4672
        dimensions+=len(by)
    checks=slots=embeddings=0
    for c in labs:
        a=groups[c];u,v=a[7],a[11]
        delta=[(u,u,17),(u,v,-31),(v,u,-31),(v,v,43)]
        target=fold(P,keys,[(i,j,6*x) for i,j,x in delta])
        combined=defaultdict(int)
        for m,n,mp in zip([p[0] for p in combinations(range(4),2)],[p[1] for p in combinations(range(4),2)],maps):
            k,offset=mp[c]
            # Construct the plane local ordering independently; recover the same global rows.
            classes=[d for d in labs if all(d[j]==c[j] for j in range(4) if j not in (m,n))]
            local=[i for d in classes for i in groups[d]]
            assert local[offset:offset+len(a)]==a
            assert k in range(4)
            piece=[(local[offset+a.index(i)],local[offset+a.index(j)],x) for i,j,x in delta]
            for key,x in fold(P,keys,piece).items():combined[key]+=x
            embeddings+=1
        assert {k:v for k,v in combined.items() if v}==target
        checks+=1;slots+=len(target)
    print('JUMP_REDISTRIBUTION|residual_groups=%d|plane_blocks=%d|embeddings=%d|fold_slots=%d|PASS'%(checks,dimensions,embeddings,slots))
    print('SCOPE|exact_linear_budget_preservation_only|production_PSD_OPEN')
if __name__=='__main__':controls()
