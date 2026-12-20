"""One Schur-complement acceptance inequality for all six planes at rational vertices."""
import gzip,struct,hashlib,itertools
from pathlib import Path
from math import gcd
from ym4_region_inverse import U,N,S,matmul,adj,cholesky,herm_round,tri_inv
from ym4_plane_node_packed_verifier import OFFSETS,DEN
P=Path(__file__).parent

def matrix(vals,p):return [vals[p*N*N+i*N:p*N*N+(i+1)*N] for i in range(N)]
def norm(a):
    return max(max(sum(abs(x)+abs(y) for x,y in zip(r,i)) for r,i in zip(*a)),max(sum(abs(a[0][i][j])+abs(a[1][i][j]) for i in range(N)) for j in range(N)))
def ceil(a,b):return -(-a//b)
def cmul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def read(name,h):
    data=P.joinpath(name).read_bytes();assert hashlib.sha256(data).hexdigest()==h;return gzip.decompress(data)
def read_inputs():
    raw=read('ym4_plane_stencil.hbp.gz','0059c116bab265a941b7bc43e75879839476311facff28ffc5fd3b9947f8625e')
    data=read('ym4_plane_factors.hbp.gz','913fb8324723214853348fc54d7262dd6a83a943b2c58acbd72f40be7c38a910')
    inv=read('ym4_region_inverse.hbp.gz','c35236b63c63c82c927300c1cb98d4e498f3261d2395e222ab06a12ee3db8b68')
    v=[x[0] for x in struct.iter_unpack('<q',data)];d=[(matrix(v,p),matrix(v,p+6)) for p in range(6)]
    w=[int.from_bytes(inv[i:i+16],'little',signed=True) for i in range(0,len(inv),16)];assert len(w)==12*N*N
    k=[(matrix(w,2*p),matrix(w,2*p+1)) for p in range(6)]
    off=0;rec=[]
    for kind in (0,1):
        count=struct.unpack_from('<I',raw,off)[0];off+=4
        rec.append(list(struct.iter_unpack('<BBBBq',raw[off:off+12*count])));off+=12*count
    assert off==len(raw)
    return rec,d,k

def reduce(v):
    a,b,c=v;g=gcd(gcd(a,b),c);return a//g,b//g,c//g

def unit(a,b):return reduce((b*b-a*a,2*a*b,a*a+b*b))
def tangent(u,v):
    a,b,c=u;x,y,z=v;return reduce((a*z+x*c,b*z+y*c,c*z+a*x+b*y))
def phase(a,vertex):
    p=(1,0)
    for x,(r,i,d) in zip(a,vertex):p=cmul(p,(r,x*i) if x else (d,0))
    return p

def evaluate(rec,vertex):
    den=DEN*DEN
    for r,i,d in vertex:den*=d
    ph=[phase(a,vertex) for a in OFFSETS]
    hr=[0]*(N*N);hi=[0]*(N*N);mr=[[0]*(N*N) for _ in range(6)];mi=[[0]*(N*N) for _ in range(6)]
    for p,o,i,j,v in rec[0]:a,b=ph[o];hr[i*N+j]+=a*v;hi[i*N+j]+=b*v
    for p,o,i,j,v in rec[1]:a,b=ph[o];mr[p][i*N+j]+=b*v;mi[p][i*N+j]-=a*v
    def h(r,i):
        a=[r[j*N:(j+1)*N] for j in range(N)];b=[i[j*N:(j+1)*N] for j in range(N)]
        for j in range(N):
            assert b[j][j]==0
            for l in range(j+1):
                assert a[j][l]==a[l][j] and b[j][l]==-b[l][j]
        return herm_round(([ [x*U for x in row] for row in a],[[x*U for x in row] for row in b]),den)
    return h(hr,hi),[h(r,i) for r,i in zip(mr,mi)]

def qmatrix(rec,d,k,vertex):
    h,m=evaluate(rec,vertex);q=tuple([[22*x*U*U for x in row] for row in a] for a in h)
    # M and H floors have per component error <1/U, so norm <= 2N/U.
    # Products of exact dyadic approximations at scale U^3.
    err=44*N # at scale U, error for 22 H
    for p in range(6):
        prod=matmul(matmul(m[p],k[p]),m[p]);kn=norm(k[p]);mn=norm(m[p]);e=2*N
        err+=ceil(kn*(2*mn*e+e*e),U*U)
        for c in (0,1):
            for i in range(N):
                for j in range(N):q[c][i][j]-=d[p][c][i][j]*(U//S)*U*U+prod[c][i][j]
    # round exact matrix to U, subtract sufficient diagonal bound for that rounding.
    q=herm_round(q,U*U);err+=2*N
    for i in range(N):q[0][i][i]-=err
    return q,err

def verify(q):
    # Candidate factor with a fixed reserved positive margin. Check actual exact residual.
    shift=U//(1<<19)
    a=([r.copy() for r in q[0]],[r.copy() for r in q[1]])
    for i in range(N):a[0][i][i]-=shift
    l=cholesky(a,U);g=matmul(l,adj(l));
    sl=min(q[0][i][i]*U-g[0][i][i]-sum(abs(q[0][i][j]*U-g[0][i][j])+abs(q[1][i][j]*U-g[1][i][j]) for j in range(N) if i!=j) for i in range(N))
    assert sl>0
    return sl

if __name__=='__main__':
    rec,d,k=read_inputs();center=[unit(a,b) for a,b in ((5404,3839),(-6785,3664),(-1123,1805),(494,1405))]
    q,e=qmatrix(rec,d,k,center);sl=verify(q);print('CENTER|err=%d/%d|slack=%d/%d|PASS'%(e,U,sl,U*U),flush=True)
