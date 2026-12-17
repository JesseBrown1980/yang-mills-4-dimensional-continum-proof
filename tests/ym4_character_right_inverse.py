"""Exact right inverse on the signed-equivariant Fourier image.
Not an orthogonal projection, and not a positivity-preserving map.
"""
from collections import defaultdict
from itertools import product
from ym4_anchor_character_assembly import make_basis,expand,N
from ym4_character_fold import fold
from ym4_gram_redistribution import sub


def right_inverse(f,mask,basis,cache):
    keys,ix,maps,signs,chars,piv=basis
    offsets=[0]
    for p in piv:offsets.append(offsets[-1]+len(p))
    supports=defaultdict(list)
    for X,i in keys:supports[i].append(X)
    def coord(u):
        if u not in cache:cache[u]=expand({u:1},maps,signs,chars,piv)
        return cache[u]
    ids={c:i for i,c in enumerate(chars)}
    out=defaultdict(int)
    # Pick an ordered lifted pair for each attainable coefficient.
    # Expand both coordinate vectors at scale 16; character mask is
    # the signed reflection average, so the resulting scale is 256.
    for (d,i,j),v in f.items():
        assert v
        X,Y=next((X,Y) for X in supports[i] for Y in supports[j] if sub(Y,X)==d)
        a=coord(ix[X,i]);b=coord(ix[Y,j])
        for k,c in enumerate(chars):
            l=ids[tuple(x^y for x,y in zip(c,mask))]
            for u,r in a[k].items():
                for w,s in b[l].items():out[offsets[k]+u,offsets[l]+w]+=v*r*s
    return {k:v for k,v in out.items() if v}


def main():
    basis=make_basis();keys,ix,maps,signs,chars,piv=basis
    P=[r for p in piv for _,r in sorted(p.items())];labels=[c for c,p in zip(chars,piv) for _ in p]
    groups=defaultdict(list)
    for i,c in enumerate(labels):groups[c].append(i)
    cache={};checks=0;entries=0;folded=0
    for mask in product(range(2),repeat=4):
        # One nonzero probe for each transpose parity and character mask.
        c=(0,)*4;aa=sorted(groups[c],key=lambda i:(len(P[i]),i));bb=sorted(groups[mask],key=lambda i:(len(P[i]),i))
        a,b=aa[0],bb[1]
        assert a!=b
        for sign in (1,-1):
            f=fold(P,keys,[(a,b,3),(b,a,sign*3)])
            assert f
            R=right_inverse(f,mask,basis,cache)
            # Explicit transpose symmetrization at an extra factor two.
            rr=defaultdict(int)
            for (u,v),w in R.items():rr[u,v]+=w;rr[v,u]+=sign*w
            rr={k:v for k,v in rr.items() if v}
            assert all(labels[u]==tuple(x^y for x,y in zip(labels[v],mask)) for u,v in rr)
            assert all(rr.get((v,u),0)==sign*w for (u,v),w in rr.items())
            got=fold(P,keys,[(u,v,w) for (u,v),w in rr.items()])
            assert got=={k:512*v for k,v in f.items()}
            checks+=1;entries+=len(rr);folded+=len(f)
    assert checks==32
    print('RIGHT_INVERSE|masks=16|transpose_parities=2|checks=%d|scale=512|target_entries=%d|lift_entries=%d|cached_coordinate_expansions=%d|PASS'%(checks,folded,entries,len(cache)))
    print('SCOPE|signed_equivariant_affine_repair_only|no_PSD_claim')
if __name__=='__main__':main()
