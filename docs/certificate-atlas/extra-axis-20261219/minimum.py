#!/usr/bin/env python3
"""Certify the location and value of the minimum of the original curl Gram symbol.
See README for the rank-one argument and the exact perturbation to stationarity.
No sampled momentum assumption, eigenvalue solver, or floating-point arithmetic.
"""
import gzip
import hashlib
import pathlib
import sys
from math import isqrt
ROOT=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from curl import rows,v,total
if not __debug__:raise SystemExit('Use assertions')
D=v.DEN
S=1<<112
U=S*D*D
N=v.N
GAP=10**5
PREC=10**24
TOL=10**12

def positive(a):
    n=len(a)
    assert all(len(row)==n for row in a)
    assert all(a[i][j]==a[j][i] for i in range(n) for j in range(i))
    l=[[] for _ in a]
    tau=1<<306
    for i in range(n):
        p=a[i][i]-tau-v.dot(l[i],l[i])
        assert p>0,('nonpositive pivot',i)
        x=isqrt(p)
        for j in range(i+1,n):
            t=a[j][i]-v.dot(l[i],l[j])
            l[j].append((2*t+x)//(2*x))
        l[i].append(x)
    residual=[0]*n
    for i in range(n):
        for j in range(i+1):
            e=abs(a[i][j]-int(i==j)*tau-v.dot(l[i],l[j]))
            residual[i]+=e
            if i!=j:residual[j]+=e
    assert max(residual)<tau
    return max(residual),tau

def lift():
    # C(z) = C0 + sum z^d C_d. A two-coordinate offset is a cascade of two shifts.
    Z=[]
    terms=[]
    for k,(_,a) in enumerate(rows()):
        Z.append({j:t for (d,j),t in a.items() if d==v.ZERO})
        for d in sorted({x for x,j in a if x!=v.ZERO}):
            axes=[i for i,t in enumerate(d) if t==1]
            assert all(t in (0,1) for t in d) and len(axes) in (1,2)
            terms.append((k,axes,{j:t for (x,j),t in a.items() if x==d}))
    B=[dict(e) for k,axes,e in terms]
    E=[{j:-t for j,t in e.items()} for k,a,e in terms]
    P=[[] for _ in range(4)]
    for i,(k,axes,_) in enumerate(terms):
        P[axes[0]].append(i)
        if len(axes)==1:
            Z[k][N+i]=D
        else:
            j,=[t for t,(row,a,_) in enumerate(terms) if row==k and a==axes[1:]]
            assert N+i not in B[j]
            B[j][N+i]=D
            for h,t in E[i].items():E[j][h]=E[j].get(h,0)-t
    assert len(Z)==486 and len(B)==310
    # The auxiliary-to-auxiliary map must be a partial permutation with square zero.
    links=[(i,j-N,t) for i,row in enumerate(B) for j,t in row.items() if j>=N]
    left={i for i,j,t in links}
    right={j for i,j,t in links}
    assert len(left)==len(right)==len(links)==54 and not left&right
    assert all(t==D for i,j,t in links)
    assert sum(t*t for a in B for t in a.values())<400*D*D
    assert sum(t*t for a in E for t in a.values())<399*D*D
    # Check the elimination identities at pi component by component.
    for i,a in enumerate(B):
        c={j:t for j,t in a.items() if j<N}
        for j,t in a.items():
            if j>=N:
                for h,f in E[j-N].items():c[h]=c.get(h,0)+f
        assert all(c.get(j,0)+E[i].get(j,0)==0 for j in range(N))
    return Z,B,E,P

def outer(A,a,b,f):
    for i,x in a.items():
        for j,y in b.items():A[i][j]+=f*x*y

def main():
    Z,B,E,P=lift()
    cert=(ROOT / 'stationary.txt.gz').read_bytes()
    assert hashlib.sha256(cert).hexdigest()=='e8582ecf4a124698a3a49a7352db2f4e67b3cdfe58b2665a75ff9effa6aae144'
    nums=iter(map(int,gzip.decompress(cert).split()))
    x=[next(nums) for i in range(N)]
    q=v.dot(x,x)
    assert q>0
    y=[total(a,x) for a in E]
    z=[D*a for a in x]+y
    assert all(sum(y[j]**2 for j in group)*100>16*q*D*D for group in P)
    h=[total(a,z)//D for a in Z]
    direct=[sum(t*x[j]*(1-2*(sum(d)%2)) for (d,j),t in a.items()) for _,a in rows()]
    assert h==direct and all(total(a,z)%D==0 for a in Z)
    n=len(z)
    # mu = m/U is a rounded-up Rayleigh quotient of the unscaled H(pi).
    m=(v.dot(h,h)*S+q-1)//q
    A=[[0]*n for i in range(n)]
    for a in Z:outer(A,a,a,S)
    for group in P:
        for r,i in enumerate(group):
            for j in group[:r+1]:
                t=next(nums)
                outer(A,B[i],B[j],t)
                A[N+i][N+j]-=D*D*t
                if i!=j:
                    outer(A,B[j],B[i],t)
                    A[N+j][N+i]-=D*D*t
    assert next(nums,None) is None
    for i in range(N):A[i][i]-=m
    # A / U is the uncorrected normalized lift G(mu).
    assert sum(v.dot(a,a) for a in A)<10000**2*U*U
    err=sum(v.dot(a,z)**2 for a in A)
    assert err*PREC**2 < q*D*D*U*U
    print('LIFT|all_plaquettes=486|auxiliary=310|cascades=54|residual_lt=1/10^24|PASS',flush=True)
    for i in range(n):
        for j in range(n):
            A[i][j]=GAP*(A[i][j]*q+(U*x[i]*x[j] if i<N and j<N else 0))-int(i==j)*U*q
    worst,tau=positive(A)
    print('RANK_ONE|dimension=550|complement_floor=1/100000|residual=%d|limit=%d|PASS'%(worst,tau))
    # Integer checks for the inequalities in the accompanying perturbation proof.
    dist=40*GAP
    assert 20*dist*10 < PREC
    residual=1+10000*20*dist
    assert 401*3*2*residual*10*GAP < 3*PREC
    # mu - 40/10^24 < lambda_min(H0(pi)) <= mu. Restore the search normalization.
    scale=729*D*D
    assert (m*PREC-40*U)*scale > 54471800523*U*PREC
    assert m*scale < 54471800524*U
    print('RAYLEIGH|normalized_numerator=%d|normalized_denominator=%d'%(m*scale,U*TOL))
    print('MINIMUM|attained_at=pi,pi,pi,pi|0.054471800523<min_lambda<0.054471800524|all_momenta|PASS')
if __name__=='__main__':main()
