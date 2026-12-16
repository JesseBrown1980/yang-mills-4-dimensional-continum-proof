"""Exact angular cube enclosure using a fixed six-plane inverse envelope.
All candidate arithmetic, including fixed-point factors and inverse checks, is integer-only.
"""
from ym4_harmonic_region import read_inputs,unit,phase,qmatrix,verify,U,P,norm,ceil
from ym4_region_inverse import N,S,matmul,adj,cholesky,tri_inv,herm_round
from ym4_plane_node_packed_verifier import OFFSETS,DEN
from ym4_region_cell_run import inverse_replay,CENTER


def add(a,b,f=1):
    return tuple([[x+f*y for x,y in zip(r,s)] for r,s in zip(a[c],b[c])] for c in (0,1))
def scale(a,m):return tuple([[m*x for x in r] for r in a[c]] for c in (0,1))
def bound(a,den):return ceil(norm(a),den)
def zero():return ([[0]*N for _ in range(N)],[[0]*N for _ in range(N)])


def evaluate_jet(rec,vertex,j=None):
    den=DEN*DEN
    for r,i,d in vertex:den*=d
    ph=[phase(a,vertex) for a in OFFSETS]
    if j is not None:ph=[(-a[j]*y,a[j]*x) for a,(x,y) in zip(OFFSETS,ph)]
    hr=[0]*(N*N);hi=[0]*(N*N);mr=[[0]*(N*N) for _ in range(6)];mi=[[0]*(N*N) for _ in range(6)]
    for p,o,i,j,v in rec[0]:a,b=ph[o];hr[i*N+j]+=a*v;hi[i*N+j]+=b*v
    for p,o,i,j,v in rec[1]:a,b=ph[o];mr[p][i*N+j]+=b*v;mi[p][i*N+j]-=a*v
    def h(r,i):
        a=[r[j*N:(j+1)*N] for j in range(N)];b=[i[j*N:(j+1)*N] for j in range(N)]
        for j in range(N):
            assert b[j][j]==0
            for l in range(j+1):assert a[j][l]==a[l][j] and b[j][l]==-b[l][j]
        return herm_round(scale((a,b),U),den)
    return h(hr,hi),[h(r,i) for r,i in zip(mr,mi)]


def second_bounds(rec):
    # Taylor remainder |exp(i a.theta)-1-i a.theta| <= (|a|_1 r)^2/2.
    # Sum absolute coefficients by row and column, with exact denominator 2 DEN^2.
    rows=[[0]*N for _ in range(7)];cols=[[0]*N for _ in range(7)]
    weights=[sum(abs(x) for x in a) for a in OFFSETS]
    for kind in (0,1):
        for p,o,i,j,v in rec[kind]:
            t=0 if kind==0 else p+1;z=abs(v)*weights[o]*weights[o]
            rows[t][i]+=z;cols[t][j]+=z
    return [ceil(max(max(r),max(c)),2*DEN*DEN) for r,c in zip(rows,cols)]


def main():
    rec,d,k=read_inputs();inverse_replay(d,k)
    center=[unit(a,b) for a,b in CENTER]
    q,err=qmatrix(rec,d,k,center)
    # Construct the same shifted factor and verify the Hermitian residual exactly.
    qs=add(q,zero());shift=U//(1<<19)
    for i in range(N):qs[0][i][i]-=shift
    l=cholesky(qs,U);g=matmul(l,adj(l))
    residual=add(scale(q,U),g,-1)
    sl=min(residual[0][i][i]-sum(abs(residual[0][i][j])+abs(residual[1][i][j]) for j in range(N) if i!=j) for i in range(N));assert sl>0
    v=tri_inv(l);vl=matmul(v,l)
    eye=zero()
    for i in range(N):eye[0][i][i]=U*U
    inv_err=norm(add(vl,eye,-1));assert 200*inv_err<U*U
    # V Q(center) V* >= V L L* V* >= (199/200)^2 I > 99/100 I.
    assert 199*199*100>99*200*200
    vn=bound(v,U);kn=[bound(x,U) for x in k]
    h0,m0=evaluate_jet(rec,center)
    A=[matmul(matmul(v,m),kp) for m,kp in zip(m0,k)] # scale U^3
    an=[bound(a,U*U*U)+1 for a in A]
    # Exact derivative rounding: epsilon <= 2N/U; round errors in A and B
    # are bounded by vn*kn*epsilon and vn*epsilon, respectively.
    eps=2*N
    assert all(vn*z*eps<U for z in kn)
    bs=[0]*6;linear=0
    for j in range(4):
        hj,mj=evaluate_jet(rec,center,j)
        total=scale(matmul(matmul(v,hj),adj(v)),22*U*U) # U^5
        error_num=22*vn*vn*eps*U
        for p in range(6):
            B=matmul(v,mj[p]) # U^2
            bn=bound(B,U*U);bs[p]+=bn+1
            cross=matmul(A[p],adj(B));total=add(total,add(cross,adj(cross)),-1)
            # in units U^-2: 2(||A_approx|| ||E_B|| + ||B_approx|| ||E_A|| + ||E_A|| ||E_B||)
            ea=vn*kn[p]*eps;eb=vn*eps
            error_num+=2*((an[p]*eb+bn*ea)*U+ea*eb)
        L=bound(total,U*U*U*U*U)+ceil(error_num,U*U)
        linear+=L
        print('DERIVATIVE|axis=%d|preconditioned_norm_upper=%d|PASS'%(j,L),flush=True)
    rem=second_bounds(rec);assert len(rem)==7
    c2=22*vn*vn*rem[0]+2*sum(an[p]*vn*rem[p+1] for p in range(6))
    # r=1/qden: L r + c2 r^2 + sum kn*(bs*r + vn*rem*r^2)^2 < 99/100.
    def budget(qden):
        q2=qden*qden;q4=q2*q2
        num=linear*q2*qden+c2*q2+sum(kn[p]*(bs[p]*qden+vn*rem[p+1])*(bs[p]*qden+vn*rem[p+1]) for p in range(6))
        return num,q4
    qden=1
    while True:
        num,den=budget(qden)
        if 100*num<99*den:break
        qden*=2
    print('CENTER|residual_slack=%d/%d|preconditioner_inverse_error=%d/%d|floor_gt=99/100|PASS'%(sl,U*U,inv_err,U*U),flush=True)
    print('ENVELOPE|V_norm=%d|K_norms=%s|A_norms=%s|linear=%d|B_norm_sums=%s|second=%s|c2=%d'%(vn,kn,an,linear,bs,rem,c2),flush=True)
    print('REGION|angular_sup_radius=1/%d|relative_loss_bound=%d/%d|all_six_planes=PASS|C=11|PASS'%(qden,num,den),flush=True)

if __name__=='__main__':main()
