"""Exact sparse projector controls on inherited character geometry."""
from collections import defaultdict
from itertools import product
from ym4_anchor_character_assembly import make_basis
from ym4_character_fold import fold
from ym4_character_right_inverse import right_inverse

def project(v, mask, sign, basis, rows, cache):
    keys = basis[0]
    f = fold(rows, keys, [(a,b,w) for (a,b),w in v.items()])
    rr = right_inverse(f, mask, basis, cache)
    out = defaultdict(int, {k:512*w for k,w in v.items()})
    for (a,b),w in rr.items():
        out[a,b] -= w
        out[b,a] -= sign*w
    return {k:w for k,w in out.items() if w}

def main():
    basis = make_basis()
    chars,piv = basis[-2:]
    rows = [r for p in piv for _,r in sorted(p.items())]
    labels = [c for c,p in zip(chars,piv) for _ in p]
    groups = defaultdict(list)
    for i,c in enumerate(labels):
        groups[c].append(i)
    cache = {}
    checks = nonzero = 0
    for mask in product(range(2), repeat=4):
        aa = groups[(0,)*4]
        bb = groups[mask]
        for sign in (1,-1):
            v = defaultdict(int)
            for k in range(3):
                a,b = aa[k],bb[k+3]
                v[a,b] += k+1
                v[b,a] += sign*(k+1)
            w = project(v,mask,sign,basis,rows,cache)
            assert not fold(rows,basis[0],[(a,b,x) for (a,b),x in w.items()])
            assert all(w.get((b,a),0)==sign*x for (a,b),x in w.items())
            assert all(labels[a]==tuple(x^y for x,y in zip(labels[b],mask)) for a,b in w)
            assert project(w,mask,sign,basis,rows,cache)=={k:512*x for k,x in w.items()}
            nonzero += int(bool(w))
            checks += 1
    assert checks == 32
    print("PROJECTOR|checks=%d|nonzero=%d|scale=512|PASS"%(checks,nonzero))
if __name__ == "__main__":
    main()
