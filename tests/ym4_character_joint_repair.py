"""Exact uniform-pair joint repair for the all-anchor family.
The correction is oblique and not positivity preserving.
"""
from collections import defaultdict,Counter
from itertools import combinations
from math import gcd
from ym4_anchor_character_assembly import make_basis,expand
from ym4_character_fold import fold
from ym4_gram_redistribution import sub

def main():
    keys,ix,maps,signs,chars,piv=make_basis();P=[r for p in piv for _,r in sorted(p.items())];D=len(P)
    labels=[c for c,p in zip(chars,piv) for _ in p];groups=defaultdict(list);supports=defaultdict(list)
    for i,c in enumerate(labels):groups[c].append(i)
    for X,i in keys:supports[i].append(X)
    kinds=Counter(tuple(v) for v in supports.values());hist=Counter()
    for a,na in kinds.items():
        for b,nb in kinds.items():
            for m in Counter(sub(y,x) for x in a for y in b).values():hist[m]+=na*nb
    scale=1
    for m in hist:scale=scale*m//gcd(scale,m)
    assert sum(hist.values())==6086448
    print('MULTIPLICITY|census=%s|lcm=%d|PASS'%(','.join('%d:%d'%x for x in sorted(hist.items())),scale),flush=True)
    cache={};starts=[0]
    for p in piv:starts.append(starts[-1]+len(p))
    def row(u):
        if u not in cache:cache[u]={starts[c]+j:v for c,b in enumerate(expand({u:1},maps,signs,chars,piv)) for j,v in b.items()}
        return cache[u]
    def repair(f,allowed,parity):
        out=defaultdict(int)
        for (d,i,j),v in f.items():
            pairs=[(ix[X,i],ix[Y,j]) for X in supports[i] for Y in supports[j] if sub(Y,X)==d];assert pairs and scale%len(pairs)==0
            t=v*(scale//len(pairs))
            for u,vv in pairs:
                for a,r in row(u).items():
                    for b,s in row(vv).items():
                        if allowed(labels[a],labels[b]):out[a,b]+=t*r*s
        out={k:v for k,v in out.items() if v}
        assert all(out.get((b,a),0)==parity*v for (a,b),v in out.items())
        got=fold(P,keys,[(a,b,v) for (a,b),v in out.items()]);assert got=={k:256*scale*v for k,v in f.items()}
        return out
    c=(0,)*4;aa=sorted(groups[c],key=lambda i:(len(P[i]),i));a,b=aa[:2]
    f=fold(P,keys,[(a,b,3),(b,a,3)])
    C=repair(f,lambda c,d:c==d,1)
    # The real correction is shared by six planes and the common residual.
    # Each at scale 7*256*lcm carries one seventh of the total correction.
    total=fold(P,keys,[(a,b,7*v) for (a,b),v in C.items()]);assert total=={k:7*256*scale*v for k,v in f.items()}
    print('REAL|blocks=7|target_entries=%d|lift_entries_per_block=%d|common_scale=%d|PASS'%(len(f),len(C),7*256*scale),flush=True)
    for m,n in combinations(range(4),2):
        # A sum of all four orientation-adjusted Walsh masks on the plane bits.
        entries=[]
        for x,y in ((0,0),(0,1),(1,0),(1,1)):
            mask=tuple(x if i==m else y if i==n else 0 for i in range(4));bb=sorted(groups[mask],key=lambda i:(len(P[i]),i));b=bb[1];assert a!=b
            entries.extend(((a,b,3+x+2*y),(b,a,-3-x-2*y)))
        f=fold(P,keys,entries)
        R=repair(f,lambda c,d:all(c[i]==d[i] for i in range(4) if i not in (m,n)),-1)
        print('SKEW|plane=%d%d|four_masks=PASS|target_entries=%d|lift_entries=%d|scale=%d|PASS'%(m,n,len(f),len(R),256*scale),flush=True)
    print('SCOPE|uniform_joint_repair_controls_only|joint_PSD_OPEN')
if __name__=='__main__':main()
