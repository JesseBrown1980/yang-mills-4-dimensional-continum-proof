from itertools import product, combinations
from math import gcd, comb

def shift(x,j):return tuple(v+int(i==j) for i,v in enumerate(x))
def word(x,i,j):return ((x,i,1),(shift(x,i),j,1),(shift(x,j),i,-1),(x,j,-1))
def color(e):
    x,i=e
    return i,sum(v for j,v in enumerate(x) if j!=i)%2
def inside(e,r):
    x,i=e
    return all(-r<=v<=r for v in x) and x[i]<r

def qc(a):return a[0],-a[1],-a[2],-a[3]
def qm(a,b):
    w,x,y,z=a;v,p,q,r=b
    return w*v-x*p-y*q-z*r,w*p+x*v+y*r-z*q,w*q-x*r+y*v+z*p,w*r+x*q-y*p+z*v
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def prod(xs):
    a=(1,0,0,0)
    for b in xs:a=qm(a,b)
    return a
units=((5,0,0,0),(3,4,0,0),(3,0,4,0),(3,0,0,4),(3,-4,0,0),(0,0,0,5))
def link(e,seed):
    x,i=e
    return units[(sum((j+1)*v for j,v in enumerate(x))+i+seed)%6] if seed else units[0]
def coeff(w,e,seed):
    p=next(i for i,(x,j,s) in enumerate(w) if (x,j)==e)
    h=prod(link((x,j),seed) if s==1 else qc(link((x,j),seed)) for x,j,s in w[p+1:]+w[:p])
    return qc(h) if w[p][2]==1 else h

def q(n,d=1):
    assert d>0
    a=gcd(n,d);return n//a,d//a
def add(a,b):return q(a[0]*b[1]+b[0]*a[1],a[1]*b[1])
def neg(a):return -a[0],a[1]
def mul(a,b):return q(a[0]*b[0],a[1]*b[1])
def sq(a):return mul(a,a)
def ipow(a,n):
    assert n>=0
    v=1
    for _ in range(n):v*=a
    return v
def df(n):
    a=1
    for j in range(1,n+1,2):a*=j
    return a
def radial(j,k):
    # PR223 exact degree-six Wilson radial interval, normalized by Gamma(3/2).
    a=q(df(2*j+1),ipow(2,j))
    for m in range(1,7):
        a=add(a,neg(q((comb(2*m-2,m-1)//m)*df(2*(j+m)+1),ipow(2,j+4*m-1)*ipow(k,m))))
    e=q(df(2*(j+7)+1),ipow(2,j+14)*ipow(k,7))
    return add(a,neg(e)),add(a,e)
def div(a,b):return q(a[0]*b[1],a[1]*b[0])
def lt(a,b):return a[0]*b[1]<b[0]*a[1]
k=6*9**12
A=radial(0,k)
assert A[0][0]>0
M=[]
for j in (1,2):
    z=radial(j,k)
    assert z[0][0]>0
    M.append((div(z[0],A[1]),div(z[1],A[0])))
V=(add(M[1][0],neg(sq(M[0][1]))),add(M[1][1],neg(sq(M[0][0]))))
assert lt(q(149,100),V[0]) and lt(V[1],q(151,100))
def sumq(xs):
    a=q(0)
    for b in xs:a=add(a,b)
    return a

# One source plus the exact CIPC191 bank, in an even periodic embedding.
checks=blocks=0
for r in range(1,5):
    source=word((0,0,0,0),0,1)
    bank=[]
    for n,s in product(range(4),(-1,1)):
        x=tuple(s*(r+1) if i==n else 0 for i in range(4))
        for i,j in combinations([i for i in range(4) if i!=n],2):bank.append(word(x,i,j))
    assert len(bank)==24
    W=[source]+bank
    supports=[{(x,i) for x,i,s in w} for w in W]
    assert all(inside(e,r) for e in supports[0])
    assert all(inside(e,r+1) and not inside(e,r) for S in supports[1:] for e in S)
    assert all(not supports[0]&S for S in supports[1:])
    selected=[tuple(e for e in S if color(e)==(0,0)) for S in supports]
    assert all(len(e)<=1 for e in selected) and len(selected[0])==1
    # All four plaquette colors are distinct, including periodic seams, since side length is even.
    for w in W:assert len({color((x,i)) for x,i,s in w})==4
    for seed in (0,1,2):
        C=[coeff(w,e[0],seed) if e else (0,0,0,0) for w,e in zip(W,selected)]
        assert all(dot(c,c)==15625 for c,e in zip(C,selected) if e)
        for i,j in product(range(25),repeat=2):
            exact=dot(C[i],C[j]) if selected[i] and selected[i]==selected[j] else 0
            # independent Haar degree-two cubature +/- coordinate axes, scaled numerator
            if selected[i] and selected[i]==selected[j]:
                direct=sum((s*C[i][k])*(s*C[j][k]) for k,s in product(range(4),(-1,1)))
                assert direct==2*exact
            else:assert exact==0
            if (i==0)!=(j==0):assert exact==0
            checks+=1
        # Fixed shell witness g=sum_j j W_j. At Haar, covariance of its sum is
        # the norm square of the grouped coefficients divided by 4*125^2.
        groups={}
        for j,e in enumerate(selected[1:],1):
            if e:
                a=groups.setdefault(e[0],[0]*4)
                for k in range(4):a[k]+=j*C[j][k]
        variance=q(sum(dot(a,a) for a in groups.values()),62500)
        dense=q(sum(i*j*dot(C[i],C[j]) for i,j in product(range(1,25),repeat=2) if selected[i] and selected[i]==selected[j]),62500)
        assert variance==dense
        # Two iid conditional draws on the SAME complement: mean delta terms zero,
        # expected paired dual = -Var(g), not zero and not a positive shell bound.
        assert variance[0]>0
        if seed==0:
            # Flat fixed complement: source and shell independent, k=6 beta.
            # g=sum_j j beta(1-W_j)/2, each selected W_j=t_e.
            w2=sum((a[0]//125)*(a[0]//125) for a in groups.values())
            lo,hi=mul(q(w2,144),V[0]),mul(q(w2,144),V[1])
            assert lt(q(0),lo) and lt(lo,hi)
            print(f'FLAT|r={r}|sum_group_weight_squares={w2}|negative_dual=PASS')
        blocks+=1
    print(f'COLOR|r={r}|shell_selected={sum(bool(e) for e in selected[1:])}|distinct_shell_links={len({e[0] for e in selected[1:] if e})}|PASS')
assert checks==7500 and blocks==12
print(f'PAIRED_COLOR|geometry=4|covariance_entries={checks}|grouped_variance={blocks}|source_shell_covariance=ZERO|same_complement_penalty=PASS')
