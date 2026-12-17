"""Exact rational Hermitian factor-residual spectral lower floor."""
from math import gcd, lcm, isqrt


def ceil_abs(x,y):
    u=x*x+y*y
    r=isqrt(u)
    return r+int(r*r!=u)


def floor_from_product(ar,ai,ad,gr,gi,gd,sn,sd):
    """A/ad Hermitian; G/gd must be a separately verified Gram product."""
    n=len(ar)
    assert n>0 and all(len(a)==n for a in (ai,gr,gi))
    assert all(type(v) is int for v in (ad,gd,sn,sd)) and min(ad,gd,sd)>0
    assert all(len(row)==n and all(type(x) is int for x in row) for a in (ar,ai,gr,gi) for row in a)
    assert all(ar[i][j]==ar[j][i] and ai[i][j]==-ai[j][i] and gr[i][j]==gr[j][i] and gi[i][j]==-gi[j][i] for i in range(n) for j in range(i+1))
    d=lcm(ad,gd,sd);a=d//ad;g=d//gd;s=sn*(d//sd)
    diag=[0]*n;off=[0]*n
    for i in range(n):
        for j in range(i+1):
            x=a*ar[i][j]-g*gr[i][j];y=a*ai[i][j]-g*gi[i][j]
            if i==j:diag[i]=x+s
            else:
                v=ceil_abs(x,y);off[i]+=v;off[j]+=v
    f=min(x-y for x,y in zip(diag,off))-s
    h=gcd(f,d)
    return f//h,d//h


def gram(lr,li):
    n=len(lr)
    assert n>0 and len(li)==n
    assert all(len(row)==n and all(type(x) is int for x in row) for a in (lr,li) for row in a)
    assert all(lr[i][j]==li[i][j]==0 for i in range(n) for j in range(i+1,n))
    gr=[[0]*n for _ in range(n)];gi=[[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1):
            x=sum(lr[i][k]*lr[j][k]+li[i][k]*li[j][k] for k in range(j+1))
            y=sum(li[i][k]*lr[j][k]-lr[i][k]*li[j][k] for k in range(j+1))
            gr[i][j]=gr[j][i]=x;gi[i][j]=y;gi[j][i]=-y
    return gr,gi


def lower_bound(ar,ai,ad,lr,li,ld,sn,sd):
    assert type(ld) is int and ld>0
    gr,gi=gram(lr,li)
    return floor_from_product(ar,ai,ad,gr,gi,ld*ld,sn,sd)


def controls():
    factors=perturb=invalid=0
    for n in range(1,9):
        for ld in (1,3,17):
            lr=[[((i*7+j*3)%11-5) if j<=i<n-1 else 0 for j in range(n)] for i in range(n)]
            li=[[((i*3+j*5)%7-3) if j<i<n-1 else 0 for j in range(n)] for i in range(n)]
            # Independently expand all columns, not the triangular gram routine.
            ar=[[7*sum(lr[i][k]*lr[j][k]+li[i][k]*li[j][k] for k in range(n))-(5*ld*ld if i==j else 0) for j in range(n)] for i in range(n)]
            ai=[[7*sum(li[i][k]*lr[j][k]-lr[i][k]*li[j][k] for k in range(n)) for j in range(n)] for i in range(n)]
            ad=7*ld*ld
            assert lower_bound(ar,ai,ad,lr,li,ld,5,7)==(-5,7);factors+=1
            ar[-1][-1]-=3
            x=-5*ld*ld-3;d=gcd(x,ad)
            assert lower_bound(ar,ai,ad,lr,li,ld,5,7)==(x//d,ad//d);perturb+=1
            if n>=2:
                zero=[[0]*n for _ in range(n)];a=[row.copy() for row in zero];b=[row.copy() for row in zero]
                a[0][1]=a[1][0]=3;b[0][1]=4;b[1][0]=-4
                assert lower_bound(a,b,1,zero,zero,1,0,1)==(-5,1);perturb+=1
                a[0][1]=a[1][0]=1;b[0][1]=1;b[1][0]=-1
                assert lower_bound(a,b,1,zero,zero,1,0,1)==(-2,1);perturb+=1
    for args in (([[0]],[[1]],1,[[0]],[[0]],1,0,1),([[0]],[[0]],0,[[0]],[[0]],1,0,1),([[0]],[[0]],1,[[0]],[[0]],0,0,1)):
        try:lower_bound(*args)
        except AssertionError:invalid+=1
        else:raise AssertionError('invalid accepted')
    print('HERMITIAN_FLOOR|shifted_factors=%d|perturbations=%d|invalid_rejected=%d|PASS'%(factors,perturb,invalid))
    print('SCOPE|exact_complex_Hermitian_floor_only|production_joint_PSD_OPEN')


if __name__=='__main__':controls()
