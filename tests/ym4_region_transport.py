"""Candidate local triangular congruence; exact transported all-colour envelope."""
from itertools import product
from ym4_harmonic_region import read_inputs,evaluate,verify,ceil,norm,U
from ym4_region_inverse import N,S,matmul,adj,cholesky,tri_inv,herm_round
from ym4_region_cell_run import prepare,inverse_replay
from ym4_plane_node_packed_verifier import VERTEX
import sys

def transform(a,w):
    return herm_round(matmul(matmul(w,a),adj(w)),U*U)

def transported(rec,d,k,vertex,l0):
    h,m=evaluate(rec,vertex)
    # W=L0 V is an exact dyadic lower triangular matrix after rounding.
    l=cholesky(h,U);v=tri_inv(l)
    wr,wi=matmul(l0,v)
    w=tuple([[x//U for x in row] for row in a] for a in (wr,wi))
    assert all(w[0][i][i]>0 and w[1][i][i]==0 for i in range(N))
    assert all(not any(a[i][i+1:]) for a in w for i in range(N))
    wn=ceil(norm(w),U);e=2*N*(wn*wn+1)
    h=transform(h,w);m=[transform(x,w) for x in m]
    q=tuple([[22*x*U*U for x in row] for row in a] for a in h)
    err=22*e
    for p in range(6):
        prod=matmul(matmul(m[p],k[p]),m[p]);kn=norm(k[p]);mn=norm(m[p])
        err+=ceil(kn*(2*mn*e+e*e),U*U)
        for c in (0,1):
            for i in range(N):
                for j in range(N):q[c][i][j]-=d[p][c][i][j]*(U//S)*U*U+prod[c][i][j]
    q=herm_round(q,U*U);err+=2*N
    for i in range(N):q[0][i][i]-=err
    return q,err,wn

if __name__=='__main__':
    rec,d,k=read_inputs();inverse_replay(d,k)
    h0,_=evaluate(rec,VERTEX);l0=cholesky(h0,U)
    width=int(sys.argv[1]);arcs=prepare(width)
    ids=[tuple(map(int,t)) for t in sys.argv[2:]]
    assert ids and all(len(t)==4 and all(0<=i<=2 for i in t) for t in ids)
    for t in ids:
        vert=[arcs[i][j] for i,j in enumerate(t)]
        try:
            q,e,w=transported(rec,d,k,vert,l0);sl=verify(q)
            print('TRANSPORT|width=%d|ids=%s|W_norm=%d|rounding=%d|slack=%d|PASS'%(width,''.join(map(str,t)),w,e,sl),flush=True)
        except AssertionError:
            print('TRANSPORT|width=%d|ids=%s|REJECT'%(width,''.join(map(str,t))),flush=True)
    print('SCOPE|point_checks_only|global_OPEN',flush=True)
