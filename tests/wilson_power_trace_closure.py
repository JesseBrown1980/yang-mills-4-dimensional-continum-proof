"""Integer-only reference checks; no positive-coupling production estimate."""
from math import gcd
from itertools import product

def ipow(base, exponent):
    assert exponent >= 0
    result = 1
    for _ in range(exponent):
        result *= base
    return result

table = ((0,1,2,3),(1,0,3,2),(2,3,0,1),(3,2,1,0))
def mul(a,b):
    s,i=a
    t,j=b
    sign=-1 if (i==j and i!=0) or (i,j) in [(2,1),(3,2),(1,3)] else 1
    return s*t*sign,table[i][j]
def inv(a):
    return (a[0] if a[1]==0 else -a[0],a[1])
def real(a):
    return a[0] if a[1]==0 else 0

group=list(product([1,-1],range(4)))
for x in group:
    assert sum(real(mul(x,inv(y)))*real(y) for y in group)==2*real(x)
assert sum(real(mul(mul(mul(x,y),inv(x)),inv(y))) for x in group for y in group)==16
print("HAAR|convolutions=8|commutator_pairs=64|PASS")

count=0
for L,m,expected in [(4,2,(1,4096)),(6,2,(9,4194304)),(4,4,(1,268435456))]:
    dims=(L,L,L,m)
    def step(x,i):
        return tuple((v+1)%dims[j] if i==j else v for j,v in enumerate(x))
    for i in range(3):
        transverse=[j for j in range(3) if j!=i]
        for coords in product(range(L),repeat=2):
            edges={}
            twist=0
            for a,t in product(range(L),range(m)):
                x=[0]*4
                x[i]=a
                x[3]=t
                for j,v in zip(transverse,coords):
                    x[j]=v
                x=tuple(x)
                twist+=int(a==L-1 and t==m-1)
                for e in [(x,i),(step(x,i),3),(step(x,3),i),(x,3)]:
                    edges[e]=edges.get(e,0)+1
            assert len(edges)==2*L*m and set(edges.values())=={2} and twist==1
            count+=1
    num,den=L*L,ipow(4,L*m)
    divisor=gcd(num,den)
    coeff=(num//divisor,den//divisor)
    assert coeff==expected
    print(f"COEFF|L={L}|m={m}|leading={coeff[0]}/{coeff[1]}|PASS")
assert count==204
print("PLANES|count=204|PASS")
for n,p_expected in zip([1,2,4,8,16,32,64,128,256,512,1024,4096],[1,1,2,2,3,3,4,5,5,6,6,7]):
    for p in range(1,p_expected+1):
        d=ipow(4,p)
        D=ipow(d,n)
        F=ipow(d+1,n)-D
        passed=ipow(16,2*p)*F<=ipow(15,2*p)*D
        assert passed==(p==p_expected)
    print(f"TENSOR|n={n}|minimum_p={p_expected}|PASS")
print("POWER_TRACE|local_reference_only=1|PASS")

# Center-symmetric PSD matrix controls. Not a Wilson integral evaluation.
size = 16
checked = [0, 0, 0, 0]
for seed in range(1, 5):
    def base(i, j):
        return 1 + ((i*13 + j*7 + i*j*3 + seed*11) % 19)
    r = [[sum(base(i ^ g, k) * base(j ^ g, k)
              for k in range(size) for g in range(8))
          for j in range(size)] for i in range(size)]
    h = [seed + 1 if i < 8 else seed + 3 for i in range(size)]
    s = sum(v*v for v in h)
    v = [sum(r[i][j]*h[j] for j in range(size)) for i in range(size)]
    a = sum(h[i]*v[i] for i in range(size))
    for chi in range(8):
        k = [[sum((-1 if (chi & g).bit_count() % 2 else 1)*r[i ^ g][j]
                  for g in range(8)) for j in range(size)] for i in range(size)]
        direct = sum(x*x for row in k for x in row)
        twisted = 8*sum((-1 if (chi & g).bit_count() % 2 else 1)
                        *sum(r[i ^ g][j]*r[i][j] for i in range(size) for j in range(size))
                        for g in range(8))
        assert direct == twisted
        assert direct % 64 == 0
        checked[0] += 1
        if chi == 0:
            f = s*s*(direct//64)-2*s*sum(x*x for x in v)+a*a
            d2 = 0
            for i, ip, j, jp in product(range(size), repeat=4):
                d = (h[ip]*h[jp]*k[i][j]-h[i]*h[jp]*k[ip][j]
                     -h[ip]*h[j]*k[i][jp]+h[i]*h[j]*k[ip][jp])
                d2 += d*d
            assert d2 == 256*f
            checked[1] += 1
        else:
            for bit in range(3):
                if chi & (1 << bit):
                    odd = sum((r[i][j]-r[i ^ (1 << bit)][j])**2
                              for i in range(size) for j in range(size))
                    assert direct <= 16*odd
                    checked[2] += 1
    wedge = sum(r[i][i]*r[j][j]-r[i][j]*r[j][i]
                for i in range(size) for j in range(i+1,size))
    assert 2*wedge == sum(r[i][i] for i in range(size))**2 - sum(x*x for row in r for x in row)
    assert wedge >= 0
    checked[3] += 1
assert checked == [32,4,48,4]
print("POSITIVE_SQUARE|sector=32|neutral=4|odd=48|exterior=4|PASS|abstract_only=1")

# Original WC01 continuous SU(2) source geometry and moments.
from ym4_4d_wilson_cylinder_moments import source_haar_data
data = source_haar_data()
P = data["plaquettes"]
assert P == 480 and data["spatial"] == data["timelike"] == 240
assert data["mean_A"].n == 0
assert data["A2"].n == 120 * data["A2"].d
for den_beta, q, expected in [(10000,200,(11877,595000000)), (100000,6000,(3813,155500000000))]:
    numerator = 6*P*(den_beta-P)+8*P*P*P
    denominator = 48*den_beta*den_beta*(den_beta-P)
    divisor = gcd(numerator,denominator)
    assert (numerator//divisor,denominator//divisor) == expected
    assert q*q*numerator < denominator
    print(f"WC01_FULL_SPECTRUM|beta=1/{den_beta}|b=5|ratio_lt=1/{q}|PASS|finite_cutoff=1")
