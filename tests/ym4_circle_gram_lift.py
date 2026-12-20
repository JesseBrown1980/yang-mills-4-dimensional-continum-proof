"""Exact bivariate plaquette Gram lift, matching the original unit-torus stencil."""
from collections import defaultdict
from pathlib import Path
import gzip, hashlib, struct, sys
from ym4_harmonic_grid32_counter import DEN, LOC, PLANES, basis, stencils, inc, block, local, add, sub, unit
from ym4_packed_stencil_replay import packed, N, OI, OFFSETS
from ym4_harmonic_cover import roots,vertices,canonical

STENCIL_HASH='0059c116bab265a941b7bc43e75879839476311facff28ffc5fd3b9947f8625e'
WITNESS_HASH='04cd17daa4aa86d3e5c6fcc214ee8d481c6b714e2642d9d1f16533e5c7a947b7'

def cmul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def rows():
    b=basis();L=stencils();face=[]
    for mu in range(4):
        f=defaultdict(int)
        for (x,i),v in L[mu].items():
            for j,c in b[local(x),i].items():inc(f,(block(x),j),v*c)
        face.append(f)
    def row(x,i):
        X=block(x);r=defaultdict(int)
        for j,c in b[local(x),i].items():r[X,j]=DEN*c
        if local(x)[i]==1:
            for (Y,j),c in face[i].items():inc(r,(add(X,Y),j),-c)
        return r
    for m,n in PLANES:
        rr=[[row(x,m),row(add(x,unit(m)),n),row(add(x,unit(n)),m),row(x,n)] for x in LOC]
        blocks=sorted({X for four in rr for r in four for X,j in r})
        assert blocks==sorted((tuple(0 for _ in range(4)),unit(m),unit(n),add(unit(m),unit(n))))
        bi={X:i for i,X in enumerate(blocks)}
        signed=[[{N*bi[X]+j:s*v for (X,j),v in r.items()} for s,r in zip((1,1,-1,-1),four)] for four in rr]
        yield (m,n),blocks,signed

def matrices(signed):
    grams=[];mags=[];curls=[]
    for a in signed:
        curl=defaultdict(int)
        for r in a:
            for j,v in r.items():inc(curl,j,v)
        grams.append((curl,curl));curls.append(curl)
        for i in range(4):
            y=defaultdict(int)
            for j,r in enumerate(a):
                if j!=i:
                    for k,v in r.items():inc(y,k,v if j>i else -v)
            mags.append((a[i],y))
    return (grams,mags),curls

def mask(X,Y):return sum(1<<i for i,(x,y) in enumerate(zip(X,Y)) if x==y==1)

def load_witnesses(path):
    raw=Path(path).read_bytes();assert hashlib.sha256(raw).hexdigest()==WITNESS_HASH
    expected={canonical(tuple(vertices(a)[1] for a in c)) for c in roots()}
    seen=set();out=[]
    for line in raw.decode().splitlines():
        z,w=line.split('|');a=list(map(int,z.split()));assert len(a)==12
        v=tuple(tuple(a[i:i+3]) for i in range(0,12,3));assert v in expected and v not in seen
        seen.add(v);vec={}
        for term in w.split(';'):
            i,x,y=map(int,term.split(','));assert 0<=i<N and i not in vec and (x or y)
            vec[i]=(x,y)
        assert all(d==1 for _,_,d in v)
        out.append((v,vec))
    assert seen==expected and len(out)==128
    return out

def rayleigh(curls,blocks,v,vec):
    phases=[]
    for X in blocks:
        p=(1,0)
        for x,(a,b,d) in zip(X,v):
            assert d==1
            if x:p=cmul(p,(a,b))
        phases.append(p)
    zv=[cmul(p,vec.get(j,(0,0))) for p in phases for j in range(N)]
    total=0
    for row in curls:
        re=sum(c*zv[j][0] for j,c in row.items());im=sum(c*zv[j][1] for j,c in row.items())
        total+=re*re+im*im
    return total

def main():
    raw=Path(sys.argv[1]).read_bytes();assert hashlib.sha256(raw).hexdigest()==STENCIL_HASH
    raw=gzip.decompress(raw);expected=[];pos=0
    for kind in range(2):
        count=struct.unpack_from('<I',raw,pos)[0];pos+=4
        table=[{} for _ in range(6)]
        for p,o,i,j,c in struct.iter_unpack('<BBBBq',raw[pos:pos+12*count]):
            assert (o,i,j) not in table[p];table[p][o,i,j]=c
        pos+=12*count;expected.append(table)
    assert pos==len(raw)
    witnesses=load_witnesses(sys.argv[2]);totals=[0]*len(witnesses)
    total=[0,0];lift_count=[0,0];nonzero_masks=[0,0]
    for p,((m,n),blocks,signed) in enumerate(rows()):
        pairs,curls=matrices(signed)
        assert len(curls)==81
        for kind,rs in enumerate(pairs):
            lift=defaultdict(int);fold=defaultdict(int)
            for i,j,c in packed(rs,N*len(blocks)):
                X,Y=blocks[i//N],blocks[j//N];off=sub(Y,X);o=OI[off];s=mask(X,Y)
                assert all(x==0 for a,x in enumerate(off) if a not in (m,n))
                assert s & ~((1<<m)|(1<<n))==0
                assert all(not (s & (1<<a)) for a,x in enumerate(off) if x)
                inc(lift,(o,s,i%N,j%N),c);inc(fold,(o,i%N,j%N),c)
            assert fold==expected[kind][p]
            for (o,s,i,j),c in lift.items():
                oo=OI[tuple(-x for x in OFFSETS[o])]
                assert lift[oo,s,j,i]==(c if kind==0 else -c)
            total[kind]+=len(fold);lift_count[kind]+=len(lift);nonzero_masks[kind]+=sum(s!=0 for o,s,i,j in lift)
            print('LIFT|plane=%d%d|kind=%d|folded=%d|lifted=%d|radial_terms=%d|PASS'%(m,n,kind,len(fold),len(lift),sum(s!=0 for o,s,i,j in lift)),flush=True)
        for i,(v,w) in enumerate(witnesses):totals[i]+=rayleigh(curls,blocks,v,w)
    assert total==[430640,640000] and min(totals)>0
    print('IDENTITY|folded=%s|lifted=%s|radial_terms=%s|planes=6|PASS'%(total,lift_count,nonzero_masks))
    print('ROOT_LIFT|previous_negative_witnesses=%d|strictly_positive=%d|min_numerator=%d|max_numerator=%d|denominator=%d|PASS'%(len(totals),sum(x>0 for x in totals),min(totals),max(totals),DEN*DEN))
    print('SCOPE|global_reference_Gram_lift_only|magnetic_C11_OPEN')
if __name__=='__main__':main()
