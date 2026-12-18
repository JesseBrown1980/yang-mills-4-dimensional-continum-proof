#!/usr/bin/env python3
"""Pointwise comparison. Six fresh plane matrices per full momentum."""
import itertools
from array import array
import pathlib
import sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from upper import ROOT, N, read_matrices, strict, fixed, forms, v

PIN = '0242bf38f9b5944b2d685cc5a86e4f7ca8ecb74a36a098b4d756d203e65e8ae0'

def main(fast):
    v.controls()
    Dnum,den = v.phase_numerators()
    row = v.row_builder()
    tables = {}
    for p,(i,j) in enumerate(v.PLANES):
        hp,mp = forms(row,(i,j))
        for s,t in itertools.product(range(2),repeat=2):
            num = {d:tuple(x*(1-2*((s*d[i]+t*d[j])%2)) for x in z) for d,z in Dnum.items()}
            h = v.fold_symbol(hp,num)
            a,b = v.fold_symbol(mp,num)
            m = (b,[-x for x in a])
            assert v.hermitian(*h) and v.hermitian(*m)
            tables[p,s,t] = (fixed(h,52,den*5),fixed(m,1,den))
    mats = read_matrices(ROOT/'point16.bin.gz',PIN,96)
    for k,x in enumerate(itertools.product(range(2),repeat=4)):
        ds = []
        for p,(i,j) in enumerate(v.PLANES):
            h,m = tables[p,x[i],x[j]]
            y = next(mats)
            for sg in (-1,1):
                mat = [[u+sg*w for u,w in zip(a,b)] for a,b in zip(y,m)]
                strict(array('q',mat[0]),array('q',mat[1]),N,fast)
            ds.append([[u-w for u,w in zip(a,b)] for a,b in zip(h,y)])
        parts = [array('q',map(sum,zip(*(d[l] for d in ds)))) for l in (0,1)]
        strict(*parts,6*N,fast)
        print('POINT|k=%d|sign_tests=12|budget_tests=1|PASS'%k,flush=True)
    assert next(mats,None) is None
    print('POINTWISE|sha256=%s|grid=16|plane_matrices=96|sign_tests=192|budget_tests=16|C=52/5|PASS'%PIN)

if __name__=='__main__':
    main('--fast' in sys.argv[1:])
