"""Exact negative reference witnesses at all coarse root tangent vertices.
Witness selection is untrusted; only signed integer quadratic forms are accepted.
"""
from pathlib import Path
from collections import defaultdict
from itertools import product
import gzip
import hashlib
import struct
import sys
from ym4_harmonic_cover import roots,vertices,canonical
from ym4_plane_node_packed_verifier import OFFSETS,N,DEN

STENCIL_HASH='0059c116bab265a941b7bc43e75879839476311facff28ffc5fd3b9947f8625e'
WITNESS_HASH='04cd17daa4aa86d3e5c6fcc214ee8d481c6b714e2642d9d1f16533e5c7a947b7'

def cmul(x,y):return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]

def main():
    raw=Path(sys.argv[1]).read_bytes();assert hashlib.sha256(raw).hexdigest()==STENCIL_HASH
    data=gzip.decompress(raw);count=struct.unpack_from('<I',data)[0];assert count==430640
    table=defaultdict(int)
    for p,o,i,j,x in struct.iter_unpack('<BBBBq',data[4:4+12*count]):
        assert p<6 and o<33 and i<N and j<N
        table[o,i,j]+=x
    opp=[OFFSETS.index(tuple(-x for x in a)) for a in OFFSETS]
    for (o,i,j),x in table.items():assert x==table[opp[o],j,i]
    rows=[[] for _ in range(N)]
    for (o,i,j),x in table.items():
        if x:rows[i].append((o,j,x))
    raw=Path(sys.argv[2]).read_bytes();assert hashlib.sha256(raw).hexdigest()==WITNESS_HASH
    expected={canonical(tuple(vertices(a)[1] for a in c)) for c in roots()};assert len(expected)==128
    seen=set();maximum=None;minimum=None
    for line in raw.decode().splitlines():
        z,w=line.split('|');a=list(map(int,z.split()));assert len(a)==12
        v=tuple(tuple(a[i:i+3]) for i in range(0,12,3));assert v in expected and v not in seen
        assert all(d==1 for _,_,d in v)
        vec={}
        for term in w.split(';'):
            i,x,y=map(int,term.split(','));assert 0<=i<N and i not in vec and (x or y)
            vec[i]=(x,y)
        phase=[]
        for off in OFFSETS:
            p=(1,0)
            for j,(r,i,d) in zip(off,v):p=cmul(p,(r,j*i) if j else (1,0))
            phase.append(p)
        re=im=0
        for i,(a,b) in vec.items():
            for o,j,x in rows[i]:
                if j not in vec:continue
                c,d=vec[j];u,t=cmul((a,-b),cmul(phase[o],(c,d)))
                re+=x*u;im+=x*t
        assert im==0 and re<0
        seen.add(v);maximum=re if maximum is None else max(maximum,re);minimum=re if minimum is None else min(minimum,re)
        print('NEGATIVE|vertex=%s|support=%d|numerator=%d|denominator=%d|PASS'%(v,len(vec),re,DEN*DEN))
    assert seen==expected
    cells=sum(canonical(tuple(vertices(a)[1] for a in c)) in seen for c in roots());assert cells==256
    print('ROOT|negative_conjugate_classes=%d|affected_root_cells=%d|min_numerator=%d|max_numerator=%d|PASS'%(len(seen),cells,minimum,maximum))
    print('SCOPE|off_circle_reference_Gram_obstruction_only|original_torus_bound_OPEN')
if __name__=='__main__':main()
