"""Exact factorized Fourier map and adjoint in the character basis."""
from collections import defaultdict,Counter
from itertools import product
from ym4_anchor_character_assembly import make_basis,N
from ym4_gram_redistribution import sub


def geometry():
    keys,_,_,_,chars,piv=make_basis()
    P=[r for p in piv for _,r in sorted(p.items())]
    labels=[c for c,p in zip(chars,piv) for _ in p]
    assert len(P)==len(keys)==4672
    supports=defaultdict(set)
    for X,i in keys:supports[i].add(X)
    offsets={sub(Y,X) for X in {x for x,i in keys} for Y in {x for x,i in keys}}
    return keys,P,labels,supports,offsets


def terms(P,keys,a,b):
    """F(e_a e_b^T): sparse integer Laurent coefficient dictionary."""
    out=defaultdict(int)
    for u,r in P[a].items():
        X,i=keys[u]
        for v,s in P[b].items():
            Y,j=keys[v];out[sub(Y,X),i,j]+=r*s
    return {k:v for k,v in out.items() if v}


def fold(P,keys,entries):
    out=defaultdict(int)
    for a,b,c in entries:
        for k,v in terms(P,keys,a,b).items():out[k]+=c*v
    return {k:v for k,v in out.items() if v}


def adjoint_entry(P,keys,a,b,y):
    # Independently evaluate P L(y) P^T, without calling fold/terms.
    return sum(r*s*y.get((sub(keys[v][0],keys[u][0]),keys[u][1],keys[v][1]),0)
               for u,r in P[a].items() for v,s in P[b].items())


def main():
    keys,P,labels,supports,offsets=geometry()
    # Count exact attainable ordered Fourier slots, not merely global offsets.
    # The union of offset sets depends on both physical coordinate types.
    kinds=Counter(tuple(sorted(v)) for v in supports.values());assert sum(kinds.values())==N
    total=0;hist=Counter();physical=0
    for a,na in kinds.items():
        for b,nb in kinds.items():
            ds={sub(y,x) for x in a for y in b};total+=na*nb*len(ds);hist[len(ds)]+=na*nb
            physical+=na*nb*sum(sum(map(abs,d))<=2 and max(map(abs,d))<=1 for d in ds)
    print('GEOMETRY|lift=%d|physical=%d|types=%d|global_offsets=%d|attainable_slots=%d|physical_support_slots=%d|off_support_slots=%d|PASS'%(len(keys),N,len(kinds),len(offsets),total,physical,total-physical))
    print('SLOT_CENSUS|%s|PASS'%','.join('%d:%d'%x for x in sorted(hist.items())))
    # Sparse deterministic symmetric and skew probes in all 16 masks.
    groups=defaultdict(list)
    for i,c in enumerate(labels):groups[c].append(i)
    count=0;control=0
    for mask in product(range(2),repeat=4):
        for sign in (1,-1):
            entries=defaultdict(int)
            for c,aa in sorted(groups.items()):
                bb=groups[tuple(x^y for x,y in zip(c,mask))]
                for k in range(3):
                    a=aa[(19*k+7)%len(aa)];b=bb[(31*k+11)%len(bb)];v=3+k
                    entries[a,b]+=v;entries[b,a]+=sign*v
            e=[(a,b,v) for (a,b),v in entries.items() if v]
            f=fold(P,keys,e)
            assert all(f.get((tuple(-x for x in d),j,i),0)==sign*v for (d,i,j),v in f.items())
            # A deterministic integer dual probe, independent of the folding code.
            y={k:(sum((a+2)*v for a,v in enumerate(k[0]))+7*k[1]+13*k[2])%23-11 for k in f}
            lhs=sum(v*y[k] for k,v in f.items())
            rhs=sum(v*adjoint_entry(P,keys,a,b,y) for a,b,v in e)
            assert lhs==rhs
            count+=1
            if f:
                k=next(iter(f));z={k:1};direct=sum(v*adjoint_entry(P,keys,a,b,z) for a,b,v in e)
                assert direct==f[k] and direct!=f[k]+1;control+=1
    print('ADJOINT|masks=16|symmetric_and_skew=%d|corruption_controls=%d|PASS'%(count,control))
    print('SCOPE|factorized_map_and_adjoint_controls_only|production_PSD_OPEN')
if __name__=='__main__':main()
