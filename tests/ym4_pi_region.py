"""New pi000-momentum envelope from untrusted dyadic candidate D; exact acceptance."""
import gzip,hashlib,struct
from pathlib import Path
from ym4_harmonic_region import read_inputs,qmatrix,verify,U,norm,ceil
from ym4_region_inverse import N,S,matmul,adj,cholesky,tri_inv,inverse_upper
from ym4_region_analytic import add,scale,bound,zero,evaluate_jet,second_bounds

P=Path(__file__).parent

def inputs():
    rec,_,_=read_inputs()
    raw=P.joinpath('candidate-1000.hbp.gz').read_bytes()
    assert hashlib.sha256(raw).hexdigest()=='eb12ddf0936902e41d3838f40d9f3d4600fb5876555b4fc23318100756612a40'
    vals=[x[0] for x in struct.iter_unpack('<q',gzip.decompress(raw))]
    assert len(vals)==6*N*N
    d=[];k=[]
    for p in range(6):
        a=[vals[(p*N+i)*N:(p*N+i+1)*N] for i in range(N)]
        assert all(a[i][j]==a[j][i] for i in range(N) for j in range(N))
        dp=(a,zero()[1]);x=scale(dp,U//S)
        for i in range(N):x[0][i][i]-=U//8192
        sl=verify(x)
        kp,e,c=inverse_upper(dp)
        # inverse_upper constructs a Hermitian approximation and adds a rigorously sufficient correction.
        assert c*S>=8192*e and c>=0
        d.append(dp);k.append(kp)
        print('NEW_INVERSE|plane=%d|D_slack=%d|correction=%d|PASS'%(p,sl,c),flush=True)
    return rec,d,k

def main():
    rec,d,k=inputs();center=[(-1,0,1),(1,0,1),(1,0,1),(1,0,1)]
    q,err=qmatrix(rec,d,k,center);sl=verify(q)
    qs=add(q,zero());shift=U//(1<<19)
    for i in range(N):qs[0][i][i]-=shift
    l=cholesky(qs,U);g=matmul(l,adj(l));residual=add(scale(q,U),g,-1)
    assert min(residual[0][i][i]-sum(abs(residual[0][i][j])+abs(residual[1][i][j]) for j in range(N) if i!=j) for i in range(N))>0
    v=tri_inv(l);vl=matmul(v,l);eye=zero()
    for i in range(N):eye[0][i][i]=U*U
    inv_err=norm(add(vl,eye,-1));assert 200*inv_err<U*U
    assert 199*199*100>99*200*200
    vn=bound(v,U);kn=[bound(x,U) for x in k]
    h0,m0=evaluate_jet(rec,center);A=[matmul(matmul(v,m),kp) for m,kp in zip(m0,k)]
    an=[bound(a,U*U*U)+1 for a in A];eps=2*N
    assert all(vn*z*eps<U for z in kn)
    bs=[0]*6;linear=0
    for j in range(4):
        hj,mj=evaluate_jet(rec,center,j);total=scale(matmul(matmul(v,hj),adj(v)),22*U*U)
        error_num=22*vn*vn*eps*U
        for p in range(6):
            B=matmul(v,mj[p]);bn=bound(B,U*U);bs[p]+=bn+1
            cross=matmul(A[p],adj(B));total=add(total,add(cross,adj(cross)),-1)
            ea=vn*kn[p]*eps;eb=vn*eps
            error_num+=2*((an[p]*eb+bn*ea)*U+ea*eb)
        L=bound(total,U*U*U*U*U)+ceil(error_num,U*U);linear+=L
        print('DERIVATIVE|axis=%d|bound=%d|PASS'%(j,L),flush=True)
    rem=second_bounds(rec);c2=22*vn*vn*rem[0]+2*sum(an[p]*vn*rem[p+1] for p in range(6))
    def budget(n):
        n2=n*n
        return linear*n2*n+c2*n2+sum(kn[p]*(bs[p]*n+vn*rem[p+1])*(bs[p]*n+vn*rem[p+1]) for p in range(6)),n2*n2
    def ok(n):
        a,b=budget(n);return 100*a<99*b
    lo,hi=1,1
    while not ok(hi):hi*=2
    while lo<hi:
        m=(lo+hi)//2
        if ok(m):hi=m
        else:lo=m+1
    assert ok(lo) and (lo==1 or not ok(lo-1));a,b=budget(lo)
    print('CENTER|k=pi,0,0,0|slack=%d|inverse_error=%d|floor_gt=99/100|PASS'%(sl,inv_err),flush=True)
    print('ENVELOPE|V_norm=%d|K_norms=%s|A_norms=%s|linear=%d|B_norm_sums=%s|second=%s|c2=%d'%(vn,kn,an,linear,bs,rem,c2),flush=True)
    print('REGION|center=pi000|angular_sup_radius=1/%d|loss=%d/%d|C=11|all_colours=PASS'%(lo,a,b),flush=True)
if __name__=='__main__':main()
