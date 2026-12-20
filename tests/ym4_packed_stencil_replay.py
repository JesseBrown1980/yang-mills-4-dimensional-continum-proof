"""Exact packed integer reconstruction of all six production stencil planes.
Each row vector is encoded in base 2^64, with balanced signed decoding.
No matrix library, approximate arithmetic or modulo-only acceptance.
"""
from collections import defaultdict
from itertools import product, combinations
import gzip
import hashlib
import pathlib
import struct
import sys
from ym4_harmonic_grid32_counter import DEN, LOC, PLANES, basis, stencils, inc, block, local, add, sub, unit

BITS=64
BASE=1<<BITS
HALF=BASE//2
N=240
OFFSETS=[a for a in product((-1,0,1),repeat=4) if sum(abs(x) for x in a)<=2]
OI={a:i for i,a in enumerate(OFFSETS)}

def packed(rows,n):
    """Compute sum X^T Y, given pairs of sparse row dictionaries."""
    bias=int.from_bytes(struct.pack('<Q',HALF)*n,'little')
    out=[0]*n
    budget=0
    for x,y in rows:
        if not x or not y:continue
        budget+=max(abs(v) for v in x.values())*max(abs(v) for v in y.values())
        p=sum(v<<(BITS*j) for j,v in y.items())
        for i,v in x.items():out[i]+=v*p
    assert budget<HALF
    for i,a in enumerate(out):
        b=a+bias
        assert 0<=b and b.bit_length()<=BITS*n
        for j,v in enumerate(struct.unpack('<'+'Q'*n,b.to_bytes(8*n,'little'))):
            v-=HALF
            if v:yield i,j,v

def controls():
    pairs=[({0:-4,1:3},{0:7,1:-9,2:2}),({0:5,2:-8},{0:-7,2:9})]
    got={(i,j):v for i,j,v in packed(pairs,3)}
    for i,j in product(range(3),repeat=2):
        assert got.get((i,j),0)==sum(x.get(i,0)*y.get(j,0) for x,y in pairs)
    try:list(packed([({0:HALF},{0:1})],1))
    except AssertionError:pass
    else:raise AssertionError('overflow guard failed')
    print('PACKED_CONTROLS|signed_entries=9|overflow_rejected=PASS',flush=True)

def main():
    controls()
    root=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else pathlib.Path(__file__).parent
    path=root.joinpath('ym4_plane_stencil.hbp.gz')
    expected_hash='0059c116bab265a941b7bc43e75879839476311facff28ffc5fd3b9947f8625e'
    if path.exists():
        archived=path.read_bytes();assert hashlib.sha256(archived).hexdigest()==expected_hash
    else:archived=None
    produced=[bytearray(),bytearray()]
    b=basis();L=stencils();face=[]
    for mu in range(4):
        f=defaultdict(int)
        for (x,i),v in L[mu].items():
            for j,c in b[local(x),i].items():inc(f,(block(x),j),v*c)
        assert sum(v for (x,i),v in L[mu].items() if i==mu and x[mu]==1)==DEN
        face.append(f)
    def row(x,i):
        X=block(x);r=defaultdict(int)
        for j,c in b[local(x),i].items():r[X,j]=DEN*c
        if local(x)[i]==1:
            for (Y,j),c in face[i].items():inc(r,(add(X,Y),j),-c)
        return r
    total=[0,0]
    for p,(m,n) in enumerate(PLANES):
        rows=[[row(x,m),row(add(x,unit(m)),n),row(add(x,unit(n)),m),row(x,n)] for x in LOC]
        blocks=sorted({X for rr in rows for r in rr for X,j in r});bi={X:i for i,X in enumerate(blocks)}
        assert len(blocks)==4
        grams=[];mags=[]
        for rr in rows:
            a=[{N*bi[X]+j:s*v for (X,j),v in r.items()} for s,r in zip((1,1,-1,-1),rr)]
            curl=defaultdict(int)
            for r in a:
                for j,v in r.items():inc(curl,j,v)
            grams.append((curl,curl))
            # Each ordered pair contributes +A_i^T A_j or -A_j^T A_i.
            # Collect signed partners before taking the packed product.
            for i in range(4):
                y=defaultdict(int)
                for j,r in enumerate(a):
                    if j==i:continue
                    for k,v in r.items():inc(y,k,v if j>i else -v)
                mags.append((a[i],y))
        for kind,pairs in enumerate((grams,mags)):
            folded=defaultdict(int)
            for i,j,v in packed(pairs,N*len(blocks)):
                d=sub(blocks[j//N],blocks[i//N]);assert d in OI
                inc(folded,(OI[d],i%N,j%N),v)
            for (o,i,j),v in sorted(folded.items()):
                produced[kind].extend(struct.pack('<BBBBq',p,o,i,j,v))
            total[kind]+=len(folded)
            print('SOURCE|plane=%d%d|kind=%d|entries=%d|reconstructed=PASS'%(m,n,kind,len(folded)),flush=True)
    assert total==[430640,640000]
    raw=b''.join(struct.pack('<I',n)+data for n,data in zip(total,produced))
    if archived is not None:assert raw==gzip.decompress(archived)
    import io
    buf=io.BytesIO()
    with gzip.GzipFile(filename=path.name,mode='wb',fileobj=buf,mtime=0) as z:z.write(raw)
    compressed=buf.getvalue()
    assert hashlib.sha256(compressed).hexdigest()==expected_hash
    if archived is None:path.write_bytes(compressed)
    print('SOURCE|entries=%d|all_six_planes=PASS|full_integer_reconstruction=PASS'%sum(total),flush=True)
    print('CANONICAL|sha256='+expected_hash+'|PASS',flush=True)
if __name__=='__main__':main()
