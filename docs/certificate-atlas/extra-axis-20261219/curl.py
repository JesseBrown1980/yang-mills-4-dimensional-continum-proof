#!/usr/bin/env python3
"""One integer Gram inequality for the entire momentum torus. No grid limit."""
import pathlib
import hashlib
import sys
from math import isqrt
from collections import defaultdict

if not __debug__:
    raise SystemExit("Assertions required")
ROOT=pathlib.Path(__file__).resolve().parent
assert hashlib.sha256((ROOT / 'vol14c.py').read_bytes()).hexdigest()=='7d1dc52054dcb845921edeceac1ddb1bc6ba8f742f35f6c899e041171fead078'
sys.path.insert(0,str(ROOT))
import vol14c as v
S=1<<50
N=v.N
DEN=10**12
NUM=729
LOW=54439335058
HIGH=54471800524
DIV=10**12

def vector(name):
    t=list(map(int,ROOT.joinpath(name).read_text().split()))
    assert len(t)==N and any(t)
    return t

def total(row,u):
    return sum(x*u[j] for j,x in row.items())

def rows():
    build=v.row_builder()
    for m,n in v.PLANES:
        for x in v.LOC:
            z=defaultdict(int)
            path=(build(x,m),build(v.add(x,v.unit(m)),n),build(v.add(x,v.unit(n)),m),build(x,n))
            for a,b in zip(v.SIGNS,path):
                for k,t in b.items():z[k]+=a*t
            yield x[m]==x[n]==1,{k:t for k,t in z.items() if t}

def weights(group,u):
    # Rounded rational symmetric matrix. Only the final integer inequality matters.
    a=[total(c,u) for c,e in group]
    b=[total(e,u) for c,e in group]
    d=[500*x-529*y for x,y in zip(a,b)]
    h=v.dot(b,b)
    assert h>0
    t=v.dot(d,b)
    base=500*h*h
    W=[]
    for i,x in enumerate(b):
        w=[]
        for j,y in enumerate(b):
            f=529*h*h*int(i==j)+(d[i]*y+x*d[j])*h-t*x*y
            w.append((S*f+base//2)//base)
        W.append(w)
    return W

def gram(A,c):
    for i,t in c.items():
        for j,z in c.items(): A[i][j]+=S*t*z

def positive(A,tau=1<<106):
    # Integer triangular factor for (2^100 A - 2^106 I), followed by a full row-sum test.
    n=len(A)
    assert all(len(row)==n for row in A)
    assert all(A[i][j]==A[j][i] for i in range(n) for j in range(i))
    L=[[] for _ in range(n)]
    sums=[0]*n
    for j in range(n):
        y=(A[j][j]<<100)-tau-v.dot(L[j],L[j])
        assert y>0,('pivot',j)
        a=isqrt(y)
        L[j].append(a)
        sums[j]+=y-a*a
        for i in range(j+1,n):
            z=(A[i][j]<<100)-v.dot(L[i],L[j])
            b=(2*z+a)//(2*a)
            L[i].append(b)
            e=abs(z-a*b)
            sums[i]+=e
            sums[j]+=e
    # Recompute residuals from the final factor, including the diagonal.
    direct=[0]*n
    for i in range(n):
        for j in range(i+1):
            e=abs((A[i][j]<<100)-tau*int(i==j)-v.dot(L[i],L[j]))
            direct[i]+=e
            if i!=j:direct[j]+=e
    assert sums==direct and max(direct)<tau
    return max(direct)

def base_lift():
    u=vector("minor.txt")
    pi=vector("pi.txt")
    constant=[]
    groups=[[] for _ in range(4)]
    num=drop=0
    for skip,row in rows():
        # All 486 rows are used at the corner k=(pi,pi,pi,pi).
        b=sum(t*pi[j]*(1-2*(sum(d)%2)) for (d,j),t in row.items())
        num+=b*b
        if skip:
            drop+=1
            continue
        # Rebuild the 432 retained rows. They have at most one shifted block.
        dset={d for d,j in row if d!=v.ZERO}
        assert len(dset)<=1 and all(t%v.DEN==0 for t in row.values())
        c={j:t//v.DEN for (d,j),t in row.items() if d==v.ZERO}
        if not dset:
            constant.append(c)
        else:
            d=dset.pop()
            axis=d.index(1)
            assert d==v.unit(axis)
            e={j:t//v.DEN for (offset,j),t in row.items() if offset==d}
            groups[axis].append((c,e))
    D=DEN*v.dot(pi,pi)
    V=NUM*num
    assert 54471800523*D < DIV*V < HIGH*D < 57000000000*D
    assert drop==54 and len(constant)==284 and list(map(len,groups))==[28,30,36,54]
    print('PI|all_rows=486|rayleigh_num=%d|rayleigh_den=%d|floor_12dp=%d|reject_0.057=PASS'%(V,D,V*10**12//D))
    n=N+sum(map(len,groups))
    A=[[0]*n for _ in range(n)]
    for c in constant:gram(A,c)
    r=N
    for group in groups:
        W=weights(group,u)
        for i,(c,e) in enumerate(group):
            gram(A,c)
            gram(A,e)
            for j,t in c.items():
                A[r+i][j]=A[j][r+i]=S*t
            for j,(_,f) in enumerate(group):
                z=W[i][j]
                A[r+i][r+j]=z
                for p,x in e.items():
                    for q,y in f.items():A[p][q]-=x*y*z
        r+=len(group)
    assert r==n==388
    return A

def main():
    A=base_lift()
    # Subtract a rounded-up floor only on the first 240 coordinates.
    den=DIV*NUM*v.DEN*v.DEN
    shift=(S*LOW*DEN+den-1)//den
    for i in range(N): A[i][i]-=shift
    worst=positive(A)
    print('LIFT|constant=284|shifted=148|omitted_nonnegative=54|dimension=388|residual=%d|limit=%d|PASS'%(worst,1<<106))
    print('UNIFORM|0.054439335058<inf_lambda_min_H<0.054471800524|scale=729/10^12|PASS')

if __name__=='__main__':main()
