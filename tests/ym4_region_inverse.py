"""Integer fixed-point inverse candidates, followed by exact residual enclosures."""
import gzip, struct, hashlib
from math import isqrt
from pathlib import Path
from ym4_plane_node_packed_verifier import N,S,T
P=Path(__file__).parent
U=1<<44
# complex matrices as (real rows,imag rows), scaled by caller

def matmul(a,b):
    ar,ai=a;br,bi=b;n=len(ar);m=len(br[0]);k=len(br)
    am=max(abs(x) for A in a for row in A for x in row);bm=max(abs(x) for A in b for row in A for x in row)
    width=((max(2, (2*k*am*bm).bit_length()+2)+7)//8)*8
    half=1<<(width-1);nb=width//8;bias=int.from_bytes(half.to_bytes(nb,'little')*m,'little')
    def enc(row):return sum(v<<(width*j) for j,v in enumerate(row))
    pr=[enc(row) for row in br];pi=[enc(row) for row in bi]
    def decode(x):
        x+=bias;assert 0<=x and x.bit_length()<=width*m
        b=x.to_bytes(nb*m,'little');return [int.from_bytes(b[j:j+nb],'little')-half for j in range(0,len(b),nb)]
    rr=[];ii=[]
    for r,i in zip(ar,ai):
        rr.append(decode(sum(x*y-z*w for x,y,z,w in zip(r,pr,i,pi))))
        ii.append(decode(sum(x*y+z*w for x,y,z,w in zip(r,pi,i,pr))))
    return rr,ii

def adj(a):return [list(x) for x in zip(*a[0])],[[-v for v in x] for x in zip(*a[1])]
def cholesky(a,scale):
    # a is Hermitian with integer entries / scale. Return L at scale U.
    ar,ai=a;n=len(ar);r=[[0]*n for _ in range(n)];im=[[0]*n for _ in range(n)]
    for j in range(n):
        x=ar[j][j]*U*U//scale-sum(v*v+w*w for v,w in zip(r[j][:j],im[j][:j]));assert x>0
        d=isqrt(x);assert d;r[j][j]=d
        for i in range(j+1,n):
            re=ar[i][j]*U*U//scale-sum(v*w+z*t for v,w,z,t in zip(r[i][:j],r[j][:j],im[i][:j],im[j][:j]))
            iv=ai[i][j]*U*U//scale-sum(z*w-v*t for v,w,z,t in zip(r[i][:j],r[j][:j],im[i][:j],im[j][:j]))
            r[i][j]=re//d;im[i][j]=iv//d
    return r,im

def tri_inv(l):
    a,b=l;n=len(a);r=[[0]*n for _ in range(n)];im=[[0]*n for _ in range(n)]
    for i in range(n):
        d=a[i][i];assert d>0 and b[i][i]==0
        r[i][i]=U*U//d
        for j in range(i):
            x=sum(a[i][k]*r[k][j]-b[i][k]*im[k][j] for k in range(j,i))
            y=sum(a[i][k]*im[k][j]+b[i][k]*r[k][j] for k in range(j,i))
            r[i][j]=-x//d;im[i][j]=-y//d
    return r,im

def herm_round(a,scale):
    n=len(a[0]);r=[[0]*n for _ in range(n)];im=[[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1):
            r[i][j]=r[j][i]=a[0][i][j]//scale
            if i!=j:im[i][j]=a[1][i][j]//scale;im[j][i]=-im[i][j]
    return r,im

def inverse_upper(d):
    # D >= 1/8192 I inherited from both old plane residual bounds.
    l=cholesky(d,S);v=tri_inv(l);k=herm_round(matmul(adj(v),v),U)
    re,im=matmul(d,k);su=S*U
    row=max(sum(abs((su if i==j else 0)-x)+abs(y) for j,(x,y) in enumerate(zip(re[i],im[i]))) for i in range(N))
    col=max(sum(abs((su if i==j else 0)-re[i][j])+abs(im[i][j]) for i in range(N)) for j in range(N))
    e=max(row,col);corr=-(-(8192*e)//S)
    for i in range(N):k[0][i][i]+=corr
    return k,e,corr

def main():
    path=P/'ym4_plane_factors.hbp.gz';raw=path.read_bytes();assert hashlib.sha256(raw).hexdigest()=='913fb8324723214853348fc54d7262dd6a83a943b2c58acbd72f40be7c38a910'
    a=[x[0] for x in struct.iter_unpack('<q',gzip.decompress(raw))]
    assert len(a)==38*N*N
    def mat(p):return [a[p*N*N+i*N:p*N*N+(i+1)*N] for i in range(N)]
    out=[]
    for p in range(6):
        d=mat(p),mat(p+6);k,e,c=inverse_upper(d)
        print('INVERSE|plane=%d|residual_max=%d/%d|diagonal_correction=%d/%d|PASS'%(p,e,S*U,c,U),flush=True)
        out.extend(x for m in k for row in m for x in row)
    data=b''.join(x.to_bytes(16,'little',signed=True) for x in out);(P/'ym4_region_inverse.hbp.gz').write_bytes(gzip.compress(data,mtime=0))
    print('DATA|sha256='+hashlib.sha256((P/'ym4_region_inverse.hbp.gz').read_bytes()).hexdigest(),flush=True)
if __name__=='__main__':main()
