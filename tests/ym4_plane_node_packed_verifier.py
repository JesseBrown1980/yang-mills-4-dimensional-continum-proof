"""Integer-only local certificate replay on the frozen 33-offset production stencil.
The stencil is a pinned input; independent reconstruction is a separate check.
Usage: python3 ym4_plane_node_integer_verifier.py [directory containing .hbp.gz files]
"""
import gzip
import hashlib
import itertools
import pathlib
import struct
import sys
from ym4_packed_stencil_replay import packed

N=240
S=1<<30
T=1<<24
DEN=46656
# (real numerator, imaginary numerator, common denominator)
VERTEX=((-679394,1898777,2014234),(-1975439,-3295822,3837871),(508723,-1075598,1188403),(412056,305603,512396))
OFFSETS=[a for a in itertools.product((-1,0,1),repeat=4) if sum(abs(x) for x in a)<=2]

def read(path,expected):
    raw=path.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==expected
    return gzip.decompress(raw)

def cmul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]

def phase(a):
    p=(1,0)
    for x,(r,i,d) in zip(a,VERTEX):
        p=cmul(p,(r,x*i) if x else (d,0))
    return p

def main():
    root=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else pathlib.Path(__file__).parent
    raw=read(root.joinpath('ym4_plane_stencil.hbp.gz'),'0059c116bab265a941b7bc43e75879839476311facff28ffc5fd3b9947f8625e')
    data=read(root.joinpath('ym4_plane_factors.hbp.gz'),'913fb8324723214853348fc54d7262dd6a83a943b2c58acbd72f40be7c38a910')
    assert len(OFFSETS)==33
    ph=[phase(a) for a in OFFSETS];den=DEN*DEN
    for r,i,d in VERTEX:den*=d
    opp=[OFFSETS.index(tuple(-x for x in a)) for a in OFFSETS]
    ref_r=[0]*(N*N);ref_i=[0]*(N*N)
    mag_r=[[0]*(N*N) for _ in range(6)];mag_i=[[0]*(N*N) for _ in range(6)]
    off=0
    for kind in (0,1):
        count=struct.unpack_from('<I',raw,off)[0];off+=4
        records={}
        for p,o,i,j,v in struct.iter_unpack('<BBBBq',raw[off:off+12*count]):
            assert p<6 and o<33 and i<N and j<N and v and (p,o,i,j) not in records
            records[p,o,i,j]=v
            a,b=ph[o];idx=i*N+j
            if kind==0:ref_r[idx]+=a*v;ref_i[idx]+=b*v
            else:mag_r[p][idx]+=b*v;mag_i[p][idx]-=a*v
        assert len(records)==count
        for (p,o,i,j),v in records.items():assert records[p,opp[o],j,i]==(v if kind==0 else -v)
        print('STENCIL|kind=%d|nonzero=%d|transpose=PASS'%(kind,count),flush=True)
        off+=12*count
    assert off==len(raw)
    def fixed(a):return [x*S//den for x in a]
    ref_r,ref_i=fixed(ref_r),fixed(ref_i)
    mag_r,mag_i=[fixed(x) for x in mag_r],[fixed(x) for x in mag_i]
    vals=[a[0] for a in struct.iter_unpack('<q',data)]
    assert len(vals)==38*N*N
    def mat(start,n):return [vals[(start+j)*N*N:(start+j+1)*N*N] for j in range(n)]
    yr,yi,lr,li=mat(0,6),mat(6,6),mat(12,13),mat(25,13)
    for p in range(6):
        for i in range(N):
            for j in range(N):
                assert yr[p][i*N+j]==yr[p][j*N+i] and yi[p][i*N+j]==-yi[p][j*N+i]
    scale=T*T//S;assert scale*S==T*T
    for t in range(13):
        if t<12:
            p=t//2;s=2*(t%2)-1;e=1
            r=[a+s*b for a,b in zip(yr[p],mag_r[p])];im=[a+s*b for a,b in zip(yi[p],mag_i[p])]
        else:
            e=11;r=[11*a-sum(b) for a,b in zip(ref_r,zip(*yr))];im=[11*a-sum(b) for a,b in zip(ref_i,zip(*yi))]
        a=[lr[t][i*N:(i+1)*N] for i in range(N)];b=[li[t][i*N:(i+1)*N] for i in range(N)]
        for i in range(N):assert not any(a[i][i+1:]) and not any(b[i][i+1:])
        ac=[{i:a[i][j] for i in range(j,N) if a[i][j]} for j in range(N)]
        bc=[{i:b[i][j] for i in range(j,N) if b[i][j]} for j in range(N)]
        gr={(i,j):v for i,j,v in packed(list(zip(ac,ac))+list(zip(bc,bc)),N)}
        gi={(i,j):v for i,j,v in packed(list(zip(bc,ac))+[(x,{i:-v for i,v in y.items()}) for x,y in zip(ac,bc)],N)}
        diag=[r[i*N+i]*scale-gr.get((i,i),0)-e*scale for i in range(N)]
        loss=[0]*N
        for i in range(N):
            for j in range(i):
                bound=abs(r[i*N+j]*scale-gr.get((i,j),0))+abs(im[i*N+j]*scale-gi.get((i,j),0))+2*e*scale
                loss[i]+=bound;loss[j]+=bound
        slack=min(x-y for x,y in zip(diag,loss));assert slack>0
        print('PSD|piece=%d|slack=%d/%d|PASS'%(t,slack,T*T),flush=True)
    print('CERTIFICATE|rational_vertex=1|six_planes=6|inequalities=13/13|C=11|PASS')
    print('SCOPE|frozen_production_stencil|one_rational_outer_vertex_only|global_harmonic_bound=OPEN')
if __name__=='__main__':main()
