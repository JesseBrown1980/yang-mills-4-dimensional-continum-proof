"""Exact Gaussian adjoint sign twists; fixed flat backgrounds, not Wilson Gibbs."""
from itertools import product, combinations
from wilson_radius1_gaussian import (R,L,S,AX,shift,wrap,word,solve,local,periodic,
                                     interval,mul,sub,scale,floor,ceil)
from concurrent.futures import ProcessPoolExecutor
import sys

GROUPS=((1,2,7,8),(3,9),(4,5,10,11),(6,12),(13,16,19,22),(14,15,17,18,20,21,23,24))
BANK=[(tuple(s*2 if k==n else 0 for k in AX),i,j)
      for n,s in product(AX,(-1,1)) for i,j in combinations([k for k in AX if k!=n],2)]
TARGETS=[BANK[j-1] for J in GROUPS for j in J]

def twisted(mask):
    V=list(product(range(-3,5),repeat=4));idx={x:i for i,x in enumerate(V)}
    assert mask>0
    adj=[];sign=[]
    for i in AX:
        for d in (-1,1):
            ys=[shift(x,i,d) for x in V]
            adj.append([idx[wrap(y)] for y in ys])
            sign.append([-1 if (mask>>i)&1 and y[i] not in range(-3,5) else 1 for y in ys])
    def mat(x):
        out=[8*v for v in x]
        for a,s in zip(adj,sign):
            out=[v-t*x[j] for v,t,j in zip(out,s,a)]
        return out
    # Twisted spectrum: at least 2-2cos(pi/8)>1/8.
    # cos(pi/8)^2=(2+sqrt(2))/4 < (2+3/2)/4=7/8 < (15/16)^2.
    assert R(7,8)<R(225,256)
    b=[0]*len(V);b[idx[(0,0,0,0)]]=1
    g,rr,k=solve(mat,b)
    # Translate delta source to the two link components. No seam in these target curls.
    def u(x,i):
        if i==0:return g[idx[x]]-g[idx[shift(x,1,-1)]]
        if i==1:return g[idx[shift(x,0,-1)]]-g[idx[x]]
        return 0
    out={p:R(sum(s*u(y,j) for (y,j),s in word(*p)),S) for p in TARGETS}
    err=R(64*rr,S);assert err<R(1,1<<44)
    return mask,out,err,k

def main():
    C,ec=local();P,ep=periodic()
    masks=list(range(1,16)) if len(sys.argv)==1 else [int(x) for x in sys.argv[1:]]
    assert all(0<m<16 for m in masks) and len(masks)==len(set(masks))
    with ProcessPoolExecutor(max_workers=min(4,len(masks))) as pool:
        rows=list(pool.map(twisted,masks))
    allrows=[(0,P,ep,0)]+rows
    extrema=[[] for _ in GROUPS]
    for mask,A,ea,k in allrows:
        for idx,J in enumerate(GROUPS):
            vals=[]
            for j in J:
                p=BANK[j-1];c=interval(C[p],ec);g=interval(P[p],ep);t=interval(A[p],ea)
                if idx in (1,3):
                    # Exact zero of local C by swapping transverse axes 2,3.
                    x,i,k0=p;assert (i,k0)==(2,3) and x[2]==x[3]==0
                    assert c[0]<=R(0)<=c[1]
                    c=(R(0),R(0))
                # One neutral and two adjoint sign-twisted real colors.
                mix=(g[0]+2*t[0],g[1]+2*t[1])
                vals.append(scale(mul(c,sub(scale(mix,R(2)),scale(c,R(3)))),R(1,8)))
            lo=sum(v[0] for v in vals).div(len(J));hi=sum(v[1] for v in vals).div(len(J))
            extrema[idx].append((lo,hi))
            print(f'TWIST|mask={mask:02d}|class={idx+1}|B_1e12={floor(lo,10**12)},{ceil(hi,10**12)}|iterations={k}|PASS')
    for idx,vals in enumerate(extrema):
        lo=min(a for a,b in vals);hi=max(b for a,b in vals)
        assert len(vals)==16
        if idx in (1,3):assert lo==hi==R(0)
        print(f'RANGE|class={idx+1}|sectors={len(vals)}|B_1e12={floor(lo,10**12)},{ceil(hi,10**12)}|positive={R(0)<lo}')
    print('SCOPE|discrete_flat_background_Gaussian_only|continuous_holonomies_and_nonlinear_Gibbs_OPEN')

if __name__=='__main__':main()
