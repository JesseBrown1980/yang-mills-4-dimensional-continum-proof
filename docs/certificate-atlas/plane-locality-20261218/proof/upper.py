#!/usr/bin/env python3
"""Check explicit plane-local Y matrices with exact integer error bounds."""
import gzip
import hashlib
import itertools
import struct
import sys
import pathlib
import subprocess
from array import array
from collections import defaultdict

if not __debug__:
    raise SystemExit('Assertions required')
ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import verify

v = verify.v
N = 240
SIZE = N*N
UNIT = 1 << 34
CASES = {
    'polish256': (4,269,25,'3eb9356572e34c8f464fd3917e13420c856605631780bcfb59b84bb6b6278951'),
    'upper16': (2,85,8,'89a0a8bc282831e9fd074c5655eae485dffdf5727b876ad10f189fd6ed373072'),
}

def read_matrices(path, digest, count):
    compressed = path.read_bytes()
    assert hashlib.sha256(compressed).hexdigest() == digest
    raw = gzip.decompress(compressed)
    assert len(raw) == count*SIZE*8
    for a in range(count):
        values = iter(struct.unpack_from('<'+'q'*SIZE,raw,8*a*SIZE))
        re = array('q',[0])*SIZE
        im = array('q',[0])*SIZE
        for i in range(N):
            for j in range(i+1):
                re[i*N+j] = re[j*N+i] = next(values)
            for j in range(i):
                im[i*N+j] = next(values)
                im[j*N+i] = -im[i*N+j]
        assert next(values,None) is None
        assert v.hermitian(re,im)
        yield re, im

def forms(row, plane):
    """Original corner only. Build curl and ordered magnetic products."""
    h,m = [],[]
    for edges in verify.oriented_rows(row,plane):
        curl = defaultdict(int)
        for i,a in enumerate(edges):
            for (x,j),z in a.items():
                assert all(y==0 for d,y in enumerate(x) if d not in plane)
                curl[x,j] += z
            b = defaultdict(int)
            for k,u in enumerate(edges):
                if k!=i:
                    for key,z in u.items():
                        b[key] += z if k>i else -z
            m.append((a,{key:z for key,z in b.items() if z}))
        c = {key:z for key,z in curl.items() if z}
        h.append((c,c))
    return h,m

def fixed(A,num,den):
    """Nearest integer to UNIT*729*num*A/(10^12*den). Preserve exact tie symmetry."""
    scale = UNIT*729*num
    base = 10**12*den
    return tuple(array('q',(((abs(x)*scale+base//2)//base)*(1 if x>=0 else -1) for x in part)) for part in A)

def strict(a,b,cost,fast):
    """cost is the maximum absolute row error in the scaled matrix."""
    assert v.hermitian(a,b)
    for i in range(N):
        a[i*(N+1)] -= cost
    if fast:
        assert a.itemsize == b.itemsize == 8 and sys.byteorder == 'little'
        z = subprocess.run([str(ROOT/'positive')],input=a.tobytes()+b.tobytes(),stdout=subprocess.PIPE,check=True)
        assert z.stdout == b'PD\n'
    else:
        ok,info = v.positive_definite(a,b,24,1<<60)
        assert ok,info

def run(name,fast):
    G,tn,td,pin = CASES[name]
    n = G*G
    matrices = read_matrices(ROOT/(name+'.bin.gz'),pin,6*n)
    row = v.row_builder()
    phases,D = v.phase_numerators()
    turns = ((1,0),(0,1),(-1,0),(0,-1))
    diffs = []
    for p,(i,j) in enumerate(v.PLANES):
        hp,mp = forms(row,(i,j))
        for u,w in itertools.product(range(G),repeat=2):
            phase = {d:v.gaussian_mul(z,turns[(4//G*(u*d[i]+w*d[j]))%4]) for d,z in phases.items()}
            h = v.fold_symbol(hp,phase)
            ar,ai = v.fold_symbol(mp,phase)
            m = (ai,[-z for z in ar])
            assert v.hermitian(*h) and v.hermitian(*m)
            hf = fixed(h,tn,D*td)
            mf = fixed(m,1,D)
            Y = next(matrices)
            for sign in (-1,1):
                A = [array('q',(a+sign*b for a,b in zip(y,z))) for y,z in zip(Y,mf)]
                strict(*A,N,fast)
            diffs.append(tuple(array('q',(a-b for a,b in zip(t,y))) for t,y in zip(hf,Y)))
        print('PLANE|%d%d|both_sign_checks=%d|PASS'%(i,j,2*n),flush=True)
    assert next(matrices,None) is None and len(diffs)==6*n
    for k,t in enumerate(itertools.product(range(G),repeat=4)):
        ids = [p*n+t[i]*G+t[j] for p,(i,j) in enumerate(v.PLANES)]
        A = [array('q',map(sum,zip(*(diffs[idx][part] for idx in ids)))) for part in (0,1)]
        strict(*A,6*N,fast)
    print('UPPER|sha256=%s|grid=%d|plane_matrices=%d|sign_tests=%d|budget_tests=%d|C=%d/%d|PASS'%
          (pin,G**4,6*n,12*n,G**4,tn,td),flush=True)

if __name__ == '__main__':
    v.controls()
    fast = '--fast' in sys.argv[1:]
    for name in [x for x in sys.argv[1:] if x!='--fast'] or CASES:
        run(name,fast)
