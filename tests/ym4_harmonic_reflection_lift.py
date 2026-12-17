"""Construct a reflection-stable enlarged monomial lift; no Gram feasibility claim."""
from itertools import product
from collections import defaultdict,Counter
from ym4_harmonic_symmetry_census import action,piv,reflect,Z,inc,N,E,add,unit

def main():
    signs=list(product((1,-1),repeat=4));identity=(1,)*4
    types=[i if x[i]==1 else -1 for j in range(N) for x,i in [piv[j]]]
    assert Counter(types)=={-1:136,0:26,1:26,2:26,3:26}
    actions={s:action(s) for s in signs}
    def exponent(X,s,j):
        Y,r=actions[s][j];t=tuple(int(v<0) for v in s)
        assert r and all(types[k]==types[j] for k in r)
        return add(add(reflect(X,s),Y),t)
    supports=[]
    for j in range(N):
        closure={exponent(X,s,j) for X in E for s in signs}
        expected=set(product(*(range(-1,2) if i==types[j] else range(2) for i in range(4))))
        assert closure==expected;supports.append(closure)
    keys=[(X,j) for j in range(N) for X in sorted(supports[j])];ix={v:i for i,v in enumerate(keys)}
    assert len(keys)==4672
    # Each reflection acts on the enlarged evaluation vector, up to the same
    # unit-modulus scalar monomial for every coordinate. The exponent shift
    # t(s) is a cocycle: t(s*g)=t(s)+s*t(g).
    maps={}
    for s in signs:
        rr=[]
        for X,j in keys:
            Y=exponent(X,s,j);rr.append({ix[Y,k]:v for k,v in actions[s][j][1].items()})
        maps[s]=rr
    assert maps[identity]==[{i:1} for i in range(len(keys))]
    checks=0
    for s in signs:
        for axis in range(4):
            g=tuple(-1 if i==axis else 1 for i in range(4));h=tuple(a*b for a,b in zip(s,g))
            for i,r in enumerate(maps[s]):
                acc=defaultdict(int)
                for j,v in r.items():
                    for k,c in maps[g][j].items():inc(acc,k,v*c)
                assert dict(acc)==maps[h][i];checks+=1
    assert checks==16*4*4672
    print('LIFT|original_dimension=2640|internal_coordinates=136|crossing_coordinates=104|internal_monomials=16|crossing_monomials=24|closed_dimension=4672|PASS')
    print('GROUP|reflections=16|generator_products=64|exact_row_identities=%d|PASS'%checks)
    # Characters of the abelian group of reflections.  Exact traces give
    # dimensions of simultaneous eigenspaces, independently of orthogonality.
    traces={s:sum(r.get(i,0) for i,r in enumerate(maps[s])) for s in signs}
    chars=list(product((0,1),repeat=4))
    def character(c,s):return -1 if sum(c[i]*(s[i]<0) for i in range(4))%2 else 1
    ranks={}
    for c in chars:
        d=sum(character(c,s)*traces[s] for s in signs)
        assert d>=0 and d%16==0;ranks[c]=d//16
    assert sum(ranks.values())==len(keys)
    for s in signs:assert sum(character(c,s)*ranks[c] for c in chars)==traces[s]
    real_entries=sum(d*(d+1)//2 for d in ranks.values())
    print('CHARACTERS|ranks=%s|sum=%d|real_symmetric_entries=%d|full_entries=%d|PASS'%(','.join(str(ranks[c]) for c in chars),sum(ranks.values()),real_entries,len(keys)*(len(keys)+1)//2))
    for m,n in ((0,1),(0,2),(0,3),(1,2),(1,3),(2,3)):
        pairs=[]
        for c in chars:
            d=tuple(v^int(i in (m,n)) for i,v in enumerate(c))
            if c<d:pairs.append((ranks[c],ranks[d]))
        assert len(pairs)==8 and sum(a+b for a,b in pairs)==len(keys)
        print('CYCLIC_SECTORS|plane=%d%d|paired_blocks=%s|largest=%d|PASS'%(m,n,','.join(str(a+b) for a,b in pairs),max(a+b for a,b in pairs)))
    print('SCOPE|stable_evaluation_lift_and_character_dimensions|cyclic_only_symmetry|anchored_magnetic_symmetry_NOT_ESTABLISHED|global_C11_OPEN')
if __name__=='__main__':main()
