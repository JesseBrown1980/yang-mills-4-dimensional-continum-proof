"""Normalization-free source covariance via stationary scalar inequalities."""
from itertools import product
from wilson_shell_symmetry import R
from wilson_annealed_bracket import ST, N, transition

def apply(M,f):
    return [sum((a*b for a,b in zip(row,f)),R(0)) for row in M]
def sweep(f,Ms):
    for M in Ms:f=apply(M,f)
    return f

def bounds(q,lag):
    # Only conditional normalizers enter here; global normalization is not used.
    Q=[transition(q,i) for i in range(3)]
    T=[Q[i] for i in (1,2,1)]
    L=[];U=[]
    for sign in (1,-1):
        f=[R(x[1]+sign*x[2]) for x in ST]
        g=[]
        for x in ST:
            I=[j for j,y in enumerate(ST) if x[0]==y[0]]
            # An exterior-only biased predictor (test fixture).
            g.append(sum((q[j]*f[j] for j in I),R(0)).div(sum((q[j] for j in I),R(0)))+R(1,64))
        h=f[:];h2=[x*x for x in f]
        for _ in range(lag):h=sweep(h,T);h2=sweep(h2,T)
        L.append([(a*a-2*a*b+c).div(2) for a,b,c in zip(f,h,h2)])
        U.append([(a-b)*(a-b) for a,b in zip(f,g)])
    lo=[(a-b).div(4) for a,b in zip(L[0],U[1])]
    hi=[(a-b).div(4) for a,b in zip(U[0],L[1])]
    return Q,lo,hi

def exact(q):
    # Independent verification only: evaluate the true finite-law covariance.
    out=R(0)
    for a in (0,1):
        I=[j for j,x in enumerate(ST) if x[0]==a]
        Z=sum((q[j] for j in I),R(0))
        m=sum((q[j]*ST[j][1] for j in I),R(0))
        n=sum((q[j]*ST[j][2] for j in I),R(0))
        h=sum((q[j]*ST[j][1]*ST[j][2] for j in I),R(0))
        out+=h-m*n.div(Z)
    return out.div(sum(q,R(0)))

def floor(x,s):return x.n*s//x.d
def ceil(x,s):return -floor(-x,s)

def controls():
    for name,w,sign in (('mixed_positive',(9,1,1,9,1,2,2,1),1),('mixed_negative',(1,9,9,1,2,1,1,2),-1),('zero',(1,2,3,6,6,3,2,1),0)):
        q=list(map(R,w)); Q,lo,hi=bounds(q,16)
        b=exact(q)
        assert sum((a*x for a,x in zip(q,lo)),R(0)).div(sum(q,R(0)))<=b<=sum((a*x for a,x in zip(q,hi)),R(0)).div(sum(q,R(0)))
        # Invariance under common rescaling, not an estimate of the normalizer.
        _,lo2,hi2=bounds([a*(1<<100) for a in q],16)
        assert lo==lo2 and hi==hi2
        # Interior-only stationarity cannot resolve mixed boundary signs.
        l0,u0=lo[:],hi[:]
        for _ in range(16):l0=sweep(l0,Q[1:]);u0=sweep(u0,Q[1:])
        if sign:assert min(l0)<R(0)<max(u0)
        oldlo,oldhi=min(lo),max(hi)
        for steps in (0,1,2,4,8,16):
            l,h=lo[:],hi[:]
            for _ in range(steps):l=sweep(l,Q);h=sweep(h,Q)
            low,high=min(l),max(h)
            assert oldlo<=low<=b<=high<=oldhi
            oldlo,oldhi=low,high
            if steps==16:
                if sign==1:assert R(0)<low
                if sign==-1:assert high<R(0)
                if sign==0:assert low<=R(0)<=high
            print(f'LAW|{name}|sweeps={steps}|lower_1e9={floor(low,10**9)}|upper_1e9={ceil(high,10**9)}|PASS')
        print(f'CONTROL|{name}|global_B={b.n}/{b.d}|normalizer_free=PASS|interior_only_not_sufficient_for_mixed_sign=PASS')

def rarity():
    # Raw scalar lower/upper integrands for F in [0,128], g in [0,128].
    # |F_+ difference|<=256, |F_- difference|<=256.
    # Each scalar l/4-u/4 is in [-16384,8192].
    # An invariant Markov kernel preserves that range; no correction norm needed.
    T=128;M=T*T
    for r in range(1,5):
        side=2*r+6;P=6*side**4
        delta=R(P,1<<90)
        # If certify scalar lower >= ell on all good configs, actual loss <= (ell+M) delta.
        # For ell<=M, loss<=2M delta. This is a budget, NOT a lower bound found.
        loss=2*M*delta
        assert loss<R(1,1<<57)
        print(f'WILSON_BUDGET|r={r}|plaquettes={P}|all_good_bad_lt={P}/2^90|scalar_loss_lt_2^-57|PASS')
    print('SCOPE|six_production_residual_inequalities=OPEN|no_normalizer_required_for_valid_certificate')

if __name__=='__main__':
    controls();rarity()
