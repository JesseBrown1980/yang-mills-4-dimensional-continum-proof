"""Integer-only reference checks; no positive-coupling production estimate."""
from math import gcd
from itertools import product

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
    num,den=L*L,4**(L*m)
    divisor=gcd(num,den)
    coeff=(num//divisor,den//divisor)
    assert coeff==expected
    print(f"COEFF|L={L}|m={m}|leading={coeff[0]}/{coeff[1]}|PASS")
assert count==204
print("PLANES|count=204|PASS")
for n,p_expected in zip([1,2,4,8,16,32,64,128,256,512,1024,4096],[1,1,2,2,3,3,4,5,5,6,6,7]):
    for p in range(1,p_expected+1):
        d=4**p
        D=d**n
        F=(d+1)**n-D
        passed=16**(2*p)*F<=15**(2*p)*D
        assert passed==(p==p_expected)
    print(f"TENSOR|n={n}|minimum_p={p_expected}|PASS")
print("POWER_TRACE|local_reference_only=1|PASS")
