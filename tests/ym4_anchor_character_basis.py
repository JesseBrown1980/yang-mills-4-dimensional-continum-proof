"""Exact character covector basis for the reflection-stable lift."""
from itertools import product
from collections import defaultdict
from math import gcd
from ym4_harmonic_symmetry_census import action,piv,reflect,inc,N,E,add

def reduce_row(r,pivots):
    while r:
        j=min(r)
        if j not in pivots:
            d=0
            for v in r.values():d=gcd(d,v)
            if r[j]<0:d=-d
            return {k:v//d for k,v in r.items()}
        t=pivots[j];a,b=t[j],r[j];g=gcd(a,b);a//=g;b//=g
        r={k:a*v for k,v in r.items()}
        for k,v in t.items():
            z=r.get(k,0)-b*v
            if z:r[k]=z
            elif k in r:del r[k]
        d=0
        for v in r.values():d=gcd(d,v)
        if d>1:r={k:v//d for k,v in r.items()}
    return r

def main():
    signs=list(product((1,-1),repeat=4));chars=list(product((0,1),repeat=4));actions={s:action(s) for s in signs}
    def exponent(X,s,j):return add(add(reflect(X,s),actions[s][j][0]),tuple(int(v<0) for v in s))
    keys=[(X,j) for j in range(N) for X in sorted({exponent(X,s,j) for X in E for s in signs})];ix={v:i for i,v in enumerate(keys)};D=len(keys);assert D==4672
    maps={s:[{ix[exponent(X,s,j),k]:v for k,v in actions[s][j][1].items()} for X,j in keys] for s in signs}
    gs=[tuple(-1 if i==axis else 1 for i in range(4)) for axis in range(4)]
    ranks={};count=0;nnz=0;peak=0
    for c in chars:
        p={}
        for i in range(D):
            r=defaultdict(int)
            for s in signs:
                chi=(-1 if sum(a*(b<0) for a,b in zip(c,s))%2 else 1)
                for j,v in maps[s][i].items():inc(r,j,chi*v)
            r=reduce_row(dict(r),p)
            if r:p[min(r)]=r
        for r in p.values():
            for axis,g in enumerate(gs):
                acc=defaultdict(int)
                for i,v in r.items():
                    for j,u in maps[g][i].items():inc(acc,j,v*u)
                assert dict(acc)=={i:(-1 if c[axis] else 1)*v for i,v in r.items()};count+=1
        rank=len(p);expected=sum((-1 if sum(a*(b<0) for a,b in zip(c,s))%2 else 1)*sum(r.get(i,0) for i,r in enumerate(maps[s])) for s in signs)//16
        assert rank==expected
        ranks[c]=rank;z=sum(len(r) for r in p.values());nnz+=z;peak=max(peak,max(abs(v) for r in p.values() for v in r.values()))
        print('BASIS|character=%s|rank=%d|nonzeros=%d|generator_identities=%d|PASS'%(c,rank,z,4*rank),flush=True)
    assert sum(ranks.values())==D and count==4*D
    print('BASIS_TOTAL|dimension=%d|nonzeros=%d|max_abs=%d|generator_identities=%d|PASS'%(D,nnz,peak,count))
    for m in range(4):
        for n in range(m+1,4):
            groups=defaultdict(int)
            for c,d in ranks.items():groups[tuple(c[i] for i in range(4) if i not in (m,n))]+=d
            assert len(groups)==4 and sum(groups.values())==D
            print('ANCHOR_BLOCKS|plane=%d%d|sizes=%s|largest=%d|PASS'%(m,n,','.join(str(v) for v in groups.values()),max(groups.values())))
    print('SCOPE|exact_character_basis_and_anchored_family_block_pattern|joint_PSD_OPEN')
if __name__=='__main__':main()
