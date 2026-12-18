"""Integer-only row bound replay: reference full rows and one-pair accumulation."""
from pathlib import Path
import sys


def trunc40(bits):
    e=(bits>>52)&2047
    assert e<=1034
    m=(bits&((1<<52)-1))|((1<<52) if e else 0)
    q=m>>(1035-e if e else 1034)
    return -q if bits>>63 else q


def bound(n,br,bi,lr,li,pair):
    assert n>0 and all(len(v)==n*n for v in (br,bi,lr,li))
    assert all(lr[i*n+j]==li[i*n+j]==0 for i in range(n) for j in range(i+1,n))
    r=[trunc40(x) for x in br];s=[trunc40(x) for x in bi]
    diag=[0]*n;off=[0]*n;products=0
    for i in range(n):
        for j in range(i+1 if pair else n):
            g=h=0
            for k in range(min(i,j)+1):
                a,b,c,d=lr[i*n+k],li[i*n+k],lr[j*n+k],li[j*n+k]
                g+=a*c+b*d;h+=b*c-a*d;products+=1
            x=128*(r[i*n+j]+r[j*n+i])-g
            y=128*(s[i*n+j]-s[j*n+i])-h
            if i==j:
                assert y==0;diag[i]=x
            else:
                v=abs(x)+abs(y);off[i]+=v
                if pair:off[j]+=v
    return min(x-y for x,y in zip(diag,off))-512*n,products


def controls():
    cases=full=half=0
    for n in range(1,9):
        for seed in range(4):
            # Stored bits deliberately asymmetric; the checker uses Hermitian parts.
            values=(0,0x3ff0000000000000,0xbff0000000000000,0x3fe0000000000000)
            br=[values[(i*3+seed)%4] for i in range(n*n)]
            bi=[values[(i+seed*3)%4] for i in range(n*n)]
            lr=[((i*7+j*3+seed)%11-5)*(1<<20) if j<=i else 0 for i in range(n) for j in range(n)]
            li=[((i*3+j*5+seed)%7-3)*(1<<19) if j<=i else 0 for i in range(n) for j in range(n)]
            a,f=bound(n,br,bi,lr,li,False);b,h=bound(n,br,bi,lr,li,True)
            assert a==b and f==n*(n+1)*(2*n+1)//6 and h==n*(n+1)*(n+2)//6
            cases+=1;full+=f;half+=h
    print('PAIR_FLOOR|matched=%d|full_terms=%d|pair_terms=%d|PASS'%(cases,full,half))
    print('SCOPE|integer_row_bound_equivalence_only|production_PSD_OPEN')


def actual(path):
    b=Path(path).read_bytes();assert b[:8]==b'YM4FLR95';n=int.from_bytes(b[8:16],'little');assert 0<n<=1272 and len(b)==32+32*n*n
    ar=[[int.from_bytes(b[16+8*(i*n*n+j):24+8*(i*n*n+j)],'little',signed=i>=2) for j in range(n*n)] for i in range(4)]
    want=int.from_bytes(b[-16:],'little',signed=True)
    a,f=bound(n,*ar,False);v,h=bound(n,*ar,True);assert a==v==want
    print('ACTUAL_PAIR_FLOOR|n=%d|numerator=%d|full_terms=%d|pair_terms=%d|PASS'%(n,v,f,h))

if __name__=='__main__':
    controls()
    if len(sys.argv)>1:actual(sys.argv[1])
