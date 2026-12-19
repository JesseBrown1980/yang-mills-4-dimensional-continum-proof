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
PINS=['318381a6f94517b6af70a6ea0a7a5f41be00fe1694d7d28de86f4c9d5b0eff7e', 'eb8a6e8e0f1ac342a6e54e200d5340fe451b0c7a9500c0ec4775a11fa03c6d3e', 'c447da609c61b4dc207ff818e2c0a1f702d86b133e882771a4ff1018353e60eb', '2dba8e7cecc70474ae8c1e9da89efdd3a04616f6836b29f2047dc4379144b9b3', '8fce784a7083e4ff4c4cea4d1032306e47eb00a4c34aee1a5a907638f4c98408', 'f20d343eddb1c30a914859421153d937bdd3088518fdfa0b48316e7938859b3e']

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

def run(fast):
    row=v.row_builder()
    phases,D=v.phase_numerators()
    turns=((1,0),(0,1),(-1,0),(0,-1))
    diffs=[]
    for p,(i,j) in enumerate(v.PLANES):
        matrices=read_matrices(ROOT.joinpath('table%d.i64.gz'%p),PINS[p],64)
        hp,mp=forms(row,(i,j))
        for u,w in itertools.product(range(4),repeat=2):
            phase={d:v.gaussian_mul(z,turns[(u*d[i]+w*d[j])%4]) for d,z in phases.items()}
            h=v.fold_symbol(hp,phase)
            ar,ai=v.fold_symbol(mp,phase)
            m=(ai,[-z for z in ar])
            assert v.hermitian(*h) and v.hermitian(*m)
            hf=fixed(h,1051,D*100)
            mf=fixed(m,1,D)
            for e in range(4):
                Y=next(matrices)
                for sign in (-1,1):
                    A=[array('q',(a+sign*b for a,b in zip(y,z))) for y,z in zip(Y,mf)]
                    strict(*A,N,fast)
                diffs.append(tuple(array('q',(a-b for a,b in zip(t,y))) for t,y in zip(hf,Y)))
        assert next(matrices,None) is None
        print('PLANE|%d%d|axis=%d|both_sign_checks=128|PASS'%(i,j,verify.extra(p)),flush=True)
    assert len(diffs)==384
    hits=[0]*384
    for t in itertools.product(range(4),repeat=4):
        ids=[p*64+16*t[i]+4*t[j]+t[verify.extra(p)] for p,(i,j) in enumerate(v.PLANES)]
        for q in ids:hits[q]+=1
        A=[array('q',map(sum,zip(*(diffs[idx][part] for idx in ids)))) for part in (0,1)]
        strict(*A,6*N,fast)
    assert hits==[4]*384
    print('UPPER|mode=111011|grid=256|matrices=384|sign_tests=768|budget_tests=256|C=1051/100|PASS')
if __name__=='__main__':
    v.controls()
    run('--fast' in sys.argv[1:])
