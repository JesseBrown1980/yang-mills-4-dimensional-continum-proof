from itertools import product
from math import gcd, comb, isqrt
from ym4_4d_wilson_cylinder_moments import geometry, positive_links

BETA=9**12
PRIMES=(65521,65519,65497,65479)
def ipow(x,n):
    assert n>=0
    y=1
    for _ in range(n): y*=x
    return y

def rat(n,d=1):
    assert d>0
    g=gcd(n,d)
    return n//g,d//g

def add(a,b): return rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1])
def neg(a): return -a[0],a[1]
def div(a,b): return rat(a[0]*b[1],a[1]*b[0])
def df(j):
    v=1
    for t in range(1,2*j+2,2):v*=t
    return v
def cat(j):return comb(2*j,j)//(j+1)
def gamma(j):return rat(df(j),ipow(2,j))
def interval(j,k):
    s=gamma(j)
    for m in range(1,7):
        s=add(s,neg(rat(cat(m-1)*df(j+m),ipow(2,j+4*m-1)*ipow(k,m))))
    e=rat(df(j+7),ipow(2,j+7)*ipow(2*k,7))
    return add(s,neg(e)),add(s,e)

def width_bits(a):
    n,d=a;assert 0<n<d
    b=0
    while (n<<(b+1))<=d:b+=1
    return b

for p in PRIMES:assert all(p%i for i in range(2,isqrt(p)+1))
M=1
for p in PRIMES:M*=p
C=ipow(2,24)*df(10)
assert M>2*C
for j,m in product(range(5),range(7)):
    c=ipow(2,24)*df(j) if m==0 else -ipow(2,4*(6-m)+1)*cat(m-1)*df(j+m)
    assert abs(c)<=C
    a,d=0,1
    for p in PRIMES:
        f=1
        for t in range(1,2*(j+m)+2,2):f=f*t%p
        ca=1
        for t in range(m-1):ca=ca*(4*t+2)*pow(t+2,p-2,p)%p
        v=ipow(2,24)*f if m==0 else -ipow(2,4*(6-m)+1)*ca*f
        a+=d*((v-a)*pow(d%p,p-2,p)%p);d*=p
    if 2*a>M:a-=M
    assert a==c
print('CRT|coefficients=35|residues=140|bound_bits=58|modulus_bits=64|PASS')
for k in (64,1024,BETA,6*BETA):
    a=interval(0,k);assert a[0][0]>0
    bits=[]
    for j in range(1,5):
        b=interval(j,k);lo=div(b[0],a[1]);hi=div(b[1],a[0]);bits.append(width_bits(add(hi,neg(lo))))
    print('RADIAL|k='+str(k)+'|ratio_width_bits='+','.join(map(str,bits)))

# Import the original WC01 geometry, not a substitute finite group.
links=positive_links()
words=[p[3] for p in geometry()[0]]
assert len(links)==320 and len(words)==480

def qc(a):return a[0],-a[1],-a[2],-a[3]
def qm(a,b):
    w,x,y,z=a;v,p,q,r=b
    return w*v-x*p-y*q-z*r,w*p+x*v+y*r-z*q,w*q-x*r+y*v+z*p,w*r+x*q-y*p+z*v
def qn(a):return sum(x*x for x in a)
def qs(a,k):return tuple(x*k for x in a)
def prod(xs):
    q=(1,0,0,0)
    for a in xs:q=qm(q,a)
    return q

units=[(5,0,0,0),(3,4,0,0),(3,0,4,0),(3,0,0,4),(3,-4,0,0),(0,0,0,5)]
checks=0
for field_id in range(3):
    field={e:units[(i*(field_id+1)+field_id)%len(units)] if field_id else units[0] for i,e in enumerate(links)}
    assert all(qn(u)==25 for u in field.values())
    for e in links:
        staples=[];incident=[]
        for word in words:
            for pos,(x,i,s) in enumerate(word):
                if (x,i)!=e:continue
                rest=word[pos+1:]+word[:pos]
                v=prod(field[x,i] if t==1 else qc(field[x,i]) for x,i,t in rest)
                staples.append(v if s==1 else qc(v));incident.append(word)
        assert len(staples)==6
        h=tuple(sum(a[j] for a in staples) for j in range(4));v=field[e];d=qn(h)
        if d==0:continue
        reflected=qm(qm(qc(h),qc(v)),qc(h))
        assert qn(reflected)==25*d*d
        assert qm(reflected,h)[0]==d*qm(v,h)[0]
        assert qm(qm(qc(h),qc(reflected)),qc(h))==qs(v,d*d)
        def scalar(word,change):
            return prod((reflected if (x,i)==e and change else field[x,i]) if s==1 else qc(reflected if (x,i)==e and change else field[x,i]) for x,i,s in word)[0]
        assert sum(scalar(w,True) for w in incident)==d*sum(scalar(w,False) for w in incident)
        checks+=1
assert checks==960
print(f'REFLECTION|fields=3|links_checked={checks}|action=PASS|norm=PASS|involution=PASS')
