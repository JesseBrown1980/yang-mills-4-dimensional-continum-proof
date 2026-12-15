"""Exact source-stabilizer reduction and cross-vector acceptance budgets."""
from itertools import permutations, product, combinations
from math import gcd

class R:
    def __init__(self,n,d=1):
        assert type(n) is int and type(d) is int and d>0
        g=gcd(n,d);self.n=n//g;self.d=d//g
    @staticmethod
    def of(x):return x if isinstance(x,R) else R(x)
    def __add__(self,x):
        x=R.of(x);return R(self.n*x.d+x.n*self.d,self.d*x.d)
    __radd__=__add__
    def __neg__(self):return R(-self.n,self.d)
    def __sub__(self,x):return self+-R.of(x)
    def __rsub__(self,x):return R.of(x)+-self
    def __mul__(self,x):
        x=R.of(x);return R(self.n*x.n,self.d*x.d)
    __rmul__=__mul__
    def div(self,x):
        x=R.of(x);assert x.n>0;return R(self.n*x.d,self.d*x.n)
    def __lt__(self,x):
        x=R.of(x);return self.n*x.d<x.n*self.d
    def __le__(self,x):
        x=R.of(x);return self.n*x.d<=x.n*self.d
    def __eq__(self,x):
        x=R.of(x);return self.n==x.n and self.d==x.d

def plaq(x,i,j):
    return frozenset(tuple(v+int(k==i)*a+int(k==j)*b for k,v in enumerate(x)) for a,b in product(range(2),repeat=2))

def transform(P,p,s):
    return frozenset(tuple(s[i]*x[p[i]] for i in range(4)) for x in P)

def shell(r):
    return [plaq(tuple(s*(r+1) if k==n else 0 for k in range(4)),i,j) for n,s in product(range(4),(-1,1)) for i,j in combinations([k for k in range(4) if k!=n],2)]

def partition(items,images):
    left=set(items);parts=[]
    while left:
        i=min(left);J=set(images(i)) & set(items)
        assert i in J and J<=left
        parts.append(tuple(sorted(J)));left-=J
    return parts

def geometry(r):
    source=plaq((0,0,0,0),0,1);bank=shell(r)
    G=[(p,s) for p in permutations(range(4)) for s in product((-1,1),repeat=4) if transform(source,p,s)==source]
    assert len(G)==16
    def im(i):return {transform(bank[i],p,s) for p,s in G}
    closure=set().union(*(im(i) for i in range(24)))
    B=partition(range(24),lambda i:[j for j in range(24) if bank[j] in im(i)])
    H=[(p,s) for p,s in G if {transform(x,p,s) for x in bank}==set(bank)]
    assert len(H)==4 and len(closure)==52
    maps=[tuple(bank.index(transform(x,p,s)) for x in bank) for p,s in H]
    C=partition(range(24),lambda i:[g[i] for g in maps])
    K=partition([(i,j) for i in range(24) for j in range(i,24)],lambda ij:[tuple(sorted((g[ij[0]],g[ij[1]]))) for g in maps])
    assert list(map(len,B))==[4,2,4,2,4,8]
    assert list(map(len,C))==[4,2,4,2,2,4,2,4] and len(K)==88
    assert all(any(set(c)<=set(b) for b in B) for c in C)
    # Even periodic boxes of side >= 2r+6 keep all relevant vertices distinct.
    side=2*r+6
    pts=set().union(source,*closure)
    assert len({tuple(v%side for v in x) for x in pts})==len(pts)
    # Every symmetry preserves the inner vertex cube and hence its link set.
    cube=set(product(range(-r-1,r+2),repeat=4))
    for p,s in G:assert transform(cube,p,s)==cube
    print(f'GEOMETRY|r={r}|source_group=16|bank_group=4|closure=52|B_classes=6|K_classes=88|optimization_dim=8|PASS')
    print('B_ORBITS|'+','.join(':'.join(str(i+1) for i in J) for J in B))
    return B,C

def matvec(K,v):return [sum((a*b for a,b in zip(row,v)),R(0)) for row in K]
def dot(a,b):return sum((x*y for x,y in zip(a,b)),R(0))

def compression_control(B,C):
    # Abstract SPD invariant metric: diagonal + positive rank-one term.
    b=[R(0)]*24;d=[R(0)]*24;u=[R(0)]*24
    for i,J in enumerate(B):
        for j in J:b[j]=R((i+1)*(-1 if i%2 else 1))
    for i,J in enumerate(C):
        for j in J:d[j]=R(i+2);u[j]=R(i+1,8)
    K=[[int(i==j)*d[i]+u[i]*u[j] for j in range(24)] for i in range(24)]
    alpha=sum((u[i]*b[i].div(d[i]) for i in range(24)),R(0)).div(1+sum((u[i]*u[i].div(d[i]) for i in range(24)),R(0)))
    c=[(b[i]-alpha*u[i]).div(d[i]) for i in range(24)]
    assert matvec(K,c)==b
    # Coefficients a of orbit averages, not coefficients of orbit sums.
    a=[len(J)*c[J[0]] for J in C]
    assert all(c[j]==c[J[0]] for J in C for j in J)
    b8=[b[J[0]] for J in C]
    K8=[[sum((K[i][j] for i in J for j in L),R(0)).div(len(J)*len(L)) for L in C] for J in C]
    assert matvec(K8,a)==b8 and dot(b,c)==dot(b8,a)
    # Same six B values need not imply the same eight optimal coefficients.
    assert any(c[i]!=c[j] for J in B for i,j in combinations(J,2))
    print('CONTROL|synthetic_SPD=PASS|exact_24_to_8_dual=PASS|six_B_not_six_optimum=PASS')

def budgets():
    # The original Gibbs rarity bound P(2Y>193+t)<=exp(-t) is inherited.
    # For a=193/4 and U=(Y-2a)_+, E U<=1/2 and E U^2<=1/2.
    a=R(193,4);V=a*a+a+R(1,2)
    assert V==R(38029,16) and V<R(37637,4)
    # Cross estimator U=delta Y delta h/2; clip each plaquette to 128.
    T=128;assert 10*(2*T-193)//7==90
    err=R(T+1,1<<90);assert err<R(1,1<<82)
    span=T*T
    assert span==1<<14
    # Equal raw component B within each source orbit; bounded linear
    # averaging and scalar projection preserve the same uniform budget.
    # Example certified coefficient interval B_i >= 1, TV<=2^-30.
    e=R(span,1<<30)+err
    b=1-e;assert R(0)<b<=V
    dual=b*b.div(V)
    assert dual>R(1,2400)
    print(f'BUDGET|variance_cap={V.n}/{V.d}|clip_tail_lt_2^-82|TV_span={span}|example_only_dual_gt_1over2400|PASS')
    print('SCOPE|actual_B_values=OPEN|conditional_on_inherited_rarity|no_Gibbs_samples_claimed')

def main():
    for r in range(1,5):
        B,C=geometry(r)
        if r==1:compression_control(B,C)
    budgets()

if __name__=='__main__':main()
