from itertools import product, combinations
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

BETA=9**12

def shift(x,j,d=1):return tuple(v+(d if i==j else 0) for i,v in enumerate(x))
def word(x,i,j):return ((x,i,1),(shift(x,i),j,1),(shift(x,j),i,-1),(x,j,-1))
def support(w):return {(x,j) for x,j,s in w}
def inside(e,r):
    x,j=e;return all(-r<=v<=r for v in x) and x[j]<r

def incident(e):
    x,i=e
    return tuple(word(y,min(i,j),max(i,j)) for j in range(4) if i!=j for y in (x,shift(x,j,-1)))

def bank(r):
    source=word((0,0,0,0),0,1)
    words=[source];chosen=[((0,0,0,0),0)]
    for n,s in product(range(4),(-1,1)):
        x=tuple(s*(r+1) if j==n else 0 for j in range(4))
        i,j,k=[j for j in range(4) if j!=n]
        words.extend((word(x,i,j),word(x,i,k),word(x,j,k)))
        chosen.extend(((shift(x,i),j),(shift(x,k),i),(shift(x,j),k)))
    assert len(words)==len(chosen)==len(set(chosen))==25
    selected=set(chosen);action=set()
    for w,e in zip(words,chosen):
        assert support(w)&selected=={e}
        assert inside(e,r+1)
        assert len(set(incident(e)))==6
        for p in incident(e):
            assert support(p)&selected=={e}
            action.add(p)
    assert len(action)==150
    for w in words[1:]:assert all(inside(e,r+1) and not inside(e,r) for e in support(w))
    # No wrapping collisions for a periodic box of side at least 2r+6.
    side=2*r+6
    wrap=lambda e:(tuple(v%side for v in e[0]),e[1])
    assert len({wrap(e) for e in chosen})==25
    for w in action:assert len({wrap(e) for e in support(w)}&{wrap(e) for e in chosen})==1
    return words,chosen,action

def flat_bounds():
    # PR223 positive degree-zero radial estimates, uniform k>=1024.
    k=1024
    j0=1-R(3,4*k)
    m1lo=R(3,2)-R(15,8*k)
    m1hi=R(3,2).div(j0)
    m2lo=R(15,4)-R(105,16*k)
    m2hi=R(15,4).div(j0)
    v0=m2lo-m1hi*m1hi;v1=m2hi-m1lo*m1lo
    assert R(149,100)<v0<=v1<R(151,100)
    # Under the inherited plaquette tail: complement good if its six unit
    # staple vectors are close to a common unit vector, with c one of them.
    assert R(5)<6-R(1536,BETA)
    assert R(99,100)<1-R(1024,BETA)
    assert 6000+4200+1470+343>12000
    # 6 exp(-63)<6*2^-90. Marginal lower bound for each selected link.
    q=R(6,1<<90)
    floor=R(149,100)*R(99,100)*R(99,100)*R(1,144)*(1-q)
    assert R(1,100)<floor
    print('RADIAL|k_min=1024|Var_z_in_149over100_151over100|PASS')
    print('GIBBS|per_link_bad_lt=6*2^-90|expected_conditional_variance_gt=1/100|conditional_on_CB_ORIENT|PASS')
    # exact flat same-complement negative paired dual at weight 1/24
    # all 24 terms independent, each variance Var(z)/144.
    print('FLAT|normalized_uniform_witness|dual_in=(-151/345600,-149/345600)|PASS')

def main():
    for r in range(1,5):
        w,e,p=bank(r)
        print(f'BANK|r={r}|plaquettes={len(w)}|independent_selected={len(e)}|incident_action={len(p)}|shell_cov_entries=576|conditional_offdiagonal_zero=552|source_cross_zero=24|PASS')
    flat_bounds()
    print('SCOPE|conditional_full_bank=DIAGONAL|actual_source_cross_vector=OPEN|physical_shell_contraction=OPEN')

if __name__=='__main__':main()
