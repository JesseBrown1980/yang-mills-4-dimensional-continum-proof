"""Exact Hermitian triangular row accumulation and outward modulus controls."""
from math import isqrt


def modulus(x,y):
    z=x*x+y*y;r=isqrt(z)
    return r+int(r*r!=z)


def rows(ar,ai,tight):
    n=len(ar);assert n and len(ai)==n
    assert all(len(r)==n and all(type(x) is int for x in r) for a in (ar,ai) for r in a)
    off=[0]*n
    for i in range(n):
        assert ai[i][i]==0
        for j in range(i):
            x=ar[i][j];y=ai[i][j]
            assert x==ar[j][i] and y==-ai[j][i]
            v=modulus(x,y) if tight else abs(x)+abs(y)
            off[i]+=v;off[j]+=v
    return min(ar[i][i]-off[i] for i in range(n))


def full_fixture(n):
    # L numerator at denominator 8: unit diagonal and complex lower neighbor;
    # the last row is zero. A is independently assembled at denominator 64.
    assert n>=2
    ar=[[0]*n for _ in range(n)];ai=[[0]*n for _ in range(n)]
    l=[{} for _ in range(n)]
    for i in range(n-1):
        l[i][i]=(8,0);ar[i][i]=64 if i==0 else 66
        if i:
            l[i][i-1]=(1,1);ar[i][i-1]=ar[i-1][i]=8;ai[i][i-1]=8;ai[i-1][i]=-8
    ar[-1][0]=ar[0][-1]=3;ai[-1][0]=4;ai[0][-1]=-4
    for i in range(n):
        for j in range(n):
            for k,(x,y) in l[i].items():
                a,b=l[j].get(k,(0,0));ar[i][j]-=x*a+y*b;ai[i][j]-=y*a-x*b
    return ar,ai


def main():
    controls=0
    for x in (0,1,3,17,(1<<31)-1,(1<<63)-1):
        for y in (0,1,4,19,(1<<31)-1,(1<<63)-1):
            r=modulus(x,y);assert r*r>=x*x+y*y and (r==0 or (r-1)*(r-1)<x*x+y*y)
            assert r<=x+y and modulus(-x,-y)==r;controls+=1
    cases=0
    for n in range(1,17):
        ar=[[0]*n for _ in range(n)];ai=[[0]*n for _ in range(n)]
        for i in range(n):
            for j in range(i+1):
                ar[i][j]=ar[j][i]=(i*17+j*13)%31-15
                if i!=j:ai[i][j]=(i*11+j*7)%29-14;ai[j][i]=-ai[i][j]
        for tight in (False,True):
            # Independent full row calculation.
            want=min(ar[i][i]-sum(modulus(ar[i][j],ai[i][j]) if tight else abs(ar[i][j])+abs(ai[i][j]) for j in range(n) if j!=i) for i in range(n))
            assert rows(ar,ai,tight)==want;cases+=1
        assert rows(ar,ai,True)>=rows(ar,ai,False)
    ar,ai=full_fixture(266);assert rows(ar,ai,False)==-7 and rows(ar,ai,True)==-5
    legacy=(-7<<42)-512*266;tight=(-5<<42)-512*266
    print('TRIANGULAR|modulus_controls=%d|full_row_matches=%d|complex_dimension=266|legacy_num=%d|tight_num=%d|PASS'%(controls,cases,legacy,tight))
    print('SCOPE|integer_residual_floor_controls_only|production_joint_PSD_OPEN')
if __name__=='__main__':main()
