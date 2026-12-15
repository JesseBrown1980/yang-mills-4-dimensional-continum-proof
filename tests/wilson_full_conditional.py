from math import gcd, comb, factorial, isqrt
from itertools import product

BETA=9**12

def q(n,d=1):
    assert d>0
    g=gcd(n,d)
    return n//g,d//g

def add(a,b):return q(a[0]*b[1]+b[0]*a[1],a[1]*b[1])
def neg(a):return -a[0],a[1]
def mul(a,b):return q(a[0]*b[0],a[1]*b[1])
def inv(a):
    assert a[0]>0
    return q(a[1],a[0])
def le(a,b):return a[0]*b[1]<=b[0]*a[1]
def ipow(x,n):
    assert n>=0
    v=1
    for _ in range(n):v*=x
    return v

def power(a,n):
    assert n>=0
    v=q(1)
    for _ in range(n):v=mul(v,a)
    return v

def pt(a):return a,a
def ia(a,b):return add(a[0],b[0]),add(a[1],b[1])
def scale(a,b):
    v=mul(a[0],b),mul(a[1],b)
    return v if b[0]>=0 else v[::-1]
def im(a,b):
    v=[mul(x,y) for x,y in product(a,b)]
    lo=hi=v[0]
    for x in v:
        if le(x,lo):lo=x
        if le(hi,x):hi=x
    return lo,hi
def contains(a,b):return le(a[0],b) and le(b,a[1])
def overlap(a,b):return le(a[0],b[1]) and le(b[0],a[1])
def width(a):return add(a[1],neg(a[0]))
def df(n):
    v=1
    for k in range(1,n+1,2):v*=k
    return v

def haar(r):return q(df(r-1),ipow(2,r//2)*factorial(r//2+1)) if r%2==0 else q(0)
def low(k):
    # k rational, 0 <= k <= 64. All nonzero terms are nonnegative.
    assert le(q(0),k) and le(k,q(64))
    terms=[q(1)]
    for n in range(1,258):terms.append(mul(terms[-1],mul(k,q(1,n))))
    tail=mul(terms[257],inv(add(q(1),neg(mul(k,q(1,258))))))
    A=[]
    for r in range(5):
        s=q(0)
        for n in range(257):s=add(s,mul(terms[n],haar(n+r)))
        A.append((s,add(s,tail)))
    return A

def radial(j,k):
    s=q(df(2*j+1),ipow(2,j))
    for m in range(1,7):
        c=comb(2*m-2,m-1)//m
        s=add(s,neg(mul(q(c*df(2*(j+m)+1),ipow(2,j+4*m-1)),power(inv(k),m))))
    e=mul(q(df(2*(j+7)+1),ipow(2,j+14)),power(inv(k),7))
    return add(s,neg(e)),add(s,e)

def normalize(a):
    assert a[0][0][0]>0
    return [pt(q(1))]+[(mul(x[0],inv(a[0][1])),mul(x[1],inv(a[0][0]))) for x in a[1:]]

def moments(kl,kh,branch):
    assert le(kl,kh)
    if branch=='low':
        a,b=low(kl),low(kh)
        return normalize([(x[0],y[1]) for x,y in zip(a,b)])
    assert le(q(64),kl)
    a=[(radial(j,kl)[0],radial(j,kh)[1]) for j in range(5)]
    z=normalize(a);r=(inv(kh),inv(kl));out=[]
    for j in range(5):
        s=pt(q(0))
        for m in range(j+1):
            p=pt(q(ipow(-1,m)*comb(j,m)))
            for _ in range(m):p=im(p,r)
            s=ia(s,im(p,z[m]))
        out.append(s)
    return out

def mono(t,p):
    r=p[0];a,b,c=p[1:]
    if a%2 or b%2 or c%2:return pt(q(0))
    d=(a+b+c)//2
    angular=q(df(a-1)*df(b-1)*df(c-1),df(2*d+1))
    s=pt(q(0))
    for j in range(d+1):s=ia(s,scale(t[r+2*j],q(ipow(-1,j)*comb(d,j))))
    return scale(s,angular)

def source(t,a,b):
    out=[]
    for r in range(5):
        s=pt(q(0))
        for j in range(r+1):
            coeff=mul(q(comb(r,j)),mul(power(a,r-j),power(b,j)))
            s=ia(s,scale(mono(t,(r-j,j,0,0)),coeff))
        out.append(s)
    return out

def pair(m):
    # Independent same-conditional-law draws, second and fourth differences.
    m1,m2,m3,m4=m[1:]
    return ia(scale(m2,q(2)),scale(im(m1,m1),q(-2))),ia(ia(scale(m4,q(2)),scale(im(m1,m3),q(-8))),scale(im(m2,m2),q(6)))

def diff(a,b,r):
    s=pt(q(0))
    for j in range(r+1):s=ia(s,scale(im(a[r-j],b[j]),q(ipow(-1,j)*comb(r,j))))
    return s

def var(a):return ia(a[2],scale(im(a[1],a[1]),q(-1)))
def central4(a):
    s=pt(q(0))
    for j in range(5):
        x=pt(q(1))
        for _ in range(j):x=im(x,a[1])
        s=ia(s,scale(im(a[4-j],x),q(ipow(-1,j)*comb(4,j))))
    return s

P=[p for p in product(range(5),repeat=4) if sum(p)<=4]
assert len(P)==70
checks=0
previous=None
cross=0
for k in (0,1,8,32,64,1024,BETA,6*BETA):
    t=moments(q(k),q(k),'low' if k<=64 else 'high')
    if k==64:
        alt=moments(q(k),q(k),'high')
        assert all(overlap(mono(t,p),mono(alt,p)) for p in P)
    for p in P:
        v=mono(t,p)
        if any(x%2 for x in p[1:]):assert v==pt(q(0))
        if sum(p)<=2:
            s=pt(q(0))
            for j in range(4):
                x=list(p);x[j]+=2;s=ia(s,mono(t,x))
            assert overlap(v,s);checks+=1
    for a,b in ((q(1),q(0)),(q(0),q(1)),(q(3,5),q(4,5))):
        m=source(t,a,b);v,w=pair(m)
        assert le(q(0),v[1]) and le(q(0),w[1])
        assert le(w[0],q(16)) and le(v[0],q(4))
        if k==0:
            assert contains(v,q(1,2)) and contains(w,q(5,8))
    current=source(t,q(3,5),q(4,5))
    if previous is not None:
        m=[diff(current,previous,j) for j in range(5)]
        assert overlap(var(m),ia(var(current),var(previous)))
        assert overlap(central4(m),ia(ia(central4(current),central4(previous)),scale(im(var(current),var(previous)),q(6))))
        cross+=1
    previous=current
    print(f'TENSOR|k={k}|monomials=70|source_directions=3|PASS')
# Noninteger concentration from staple H=(28,4,0,0)/5, norm^2=32.
S=1<<160
root=isqrt(32*S*S)
assert root*root<32*S*S<(root+1)*(root+1)
kl,kh=q(BETA*root,S),q(BETA*(root+1),S)
t=moments(kl,kh,'high')
assert all(overlap(mono(t,p),mono(moments(kl,kl,'high'),p)) for p in P)
# Zero-concentration exact counterexample: reflecting the same draw is not independence.
t=moments(q(0),q(0),'low')
long=pair(source(t,q(1),q(0)))[0]
trans=pair(source(t,q(0),q(1)))[0]
assert contains(long,q(1,2)) and contains(trans,q(1,2))
assert contains(scale(mono(t,(0,2,0,0)),q(4)),q(1))
print(f'COMPLETE|tensor_rows=560|trace_checks={checks}|overlap_at_64=70|irrational_staple=PASS|paired_source_controls=24|cross_complement={cross}|reflection_not_independence=PASS')
