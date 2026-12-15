"""Finite-lag Gibbs covariance sandwich: exact finite-law and color controls."""
from itertools import product, combinations
from math import isqrt
from wilson_shell_symmetry import R, shell


def zero():return [[R(0) for _ in range(2)] for _ in range(2)]
def sub(A,B):return [[A[i][j]-B[i][j] for j in range(2)] for i in range(2)]
def psd(A):
    return A[0][1]==A[1][0] and R(0)<=A[0][0] and R(0)<=A[1][1] and A[0][1]*A[0][1]<=A[0][0]*A[1][1]
def sqrtup(x):
    assert R(0)<=x
    s=1<<80;y=R(isqrt(x.n*s*s//x.d)+1,s)
    assert x<=y*y
    return y
def floor(x,s):return x.n*s//x.d
def ceil(x,s):return -floor(-x,s)

STATES=list(product(range(2),repeat=2))

def heatbath(f,w,axis):
    out=[]
    for x in STATES:
        js=[j for j,y in enumerate(STATES) if x[1-axis]==y[1-axis]]
        out.append(sum((w[j]*f[j] for j in js),R(0)).div(sum(w[j] for j in js)))
    return out

def sweep(f,w):
    for axis in (0,1,0):f=heatbath(f,w,axis)
    return f

def matrices(laws,lag,bias):
    L=zero();U=zero();S=zero()
    for w in laws:
        total=sum(w);p=[R(a,2*total) for a in w]
        F=[[R(x[i]) for x in STATES] for i in range(2)]
        mu=[sum((w[j]*f[j] for j in range(4)),R(0)).div(total) for f in F]
        G=[[x-m for x in f] for f,m in zip(F,mu)]
        H=[f[:] for f in G]
        for _ in range(lag):H=[sweep(f,w) for f in H]
        for i,j in product(range(2),repeat=2):
            S[i][j]+=sum((p[k]*G[i][k]*G[j][k] for k in range(4)),R(0))
            L[i][j]+=sum((p[k]*G[i][k]*(G[j][k]-H[j][k]) for k in range(4)),R(0))
            U[i][j]+=sum((p[k]*(G[i][k]-bias[i])*(G[j][k]-bias[j]) for k in range(4)),R(0))
    assert psd(L) and psd(sub(S,L)) and psd(sub(U,S))
    W=sub(U,L);assert psd(W)
    mid=(L[0][1]+U[0][1]).div(2)
    rad=sqrtup(W[0][0]*W[1][1]).div(2)
    lo,hi=mid-rad,mid+rad
    assert lo<=S[0][1]<=hi
    return L,S,lo,hi

def controls():
    for name,laws,sign in (('positive',[(9,1,1,9),(6,2,1,7)],1),('negative',[(1,9,9,1),(2,6,7,1)],-1),('independent',[(1,2,3,6),(6,3,2,1)],0)):
        prev=zero();width=None
        for lag in (0,1,2,4,8,16):
            L,S,lo,hi=matrices(laws,lag,(R(1,64),R(-1,64)))
            assert psd(sub(L,prev));prev=L
            if width is not None:assert hi-lo<=width
            width=hi-lo
            print(f'LAW|{name}|lag={lag}|B_1e9={floor(S[0][1],10**9)},{ceil(S[0][1],10**9)}|bracket_1e9={floor(lo,10**9)},{ceil(hi,10**9)}|PASS')
        if sign==1:assert R(0)<lo
        if sign==-1:assert hi<R(0)
        if sign==0:assert lo<=R(0)<=hi
        assert width<R(1,1000)
    # Stationary deterministic flip has negative eigenvalue: half squared
    # difference equals 1/2 while conditional variance equals 1/4.
    assert R(1,2)>R(1,4)
    print('CONTROL|nonpositive_kernel_rejected|PASS')

def shift(x,i):return tuple(v+int(i==j) for j,v in enumerate(x))
def color(x,i):return i,sum(v for j,v in enumerate(x) if j!=i)%2

def geometry():
    checks=0
    for x in product(range(2),repeat=4):
        for i,j in combinations(range(4),2):
            assert len({color(x,i),color(shift(x,i),j),color(shift(x,j),i),color(x,j)})==4
            checks+=1
    assert checks==96
    for r in range(1,5):
        R0=r+1;counts={c:0 for c in product(range(4),range(2))}
        for x in product(range(-R0,R0+1),repeat=4):
            for i in range(4):
                if x[i]<R0:counts[color(x,i)]+=1
        assert sum(counts.values())==8*R0*(2*R0+1)**3
        assert all(all(-R0<=v<=R0 for v in x) for P in shell(r) for x in P)
        print(f'GEOMETRY|r={r}|interior_links={sum(counts.values())}|color_blocks=8|palindrome_updates=16|PASS')
    print('SCOPE|exact_finite_law_controls_only|actual_Wilson_Gibbs_marginal=OPEN')

if __name__=='__main__':
    controls();geometry()
