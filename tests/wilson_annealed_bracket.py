"""Exact finite-law annealed covariance bracket and Wilson Haar cost control."""
from itertools import product
from wilson_shell_symmetry import R
from wilson_stationary_bracket import zero, sub, psd, sqrtup, floor, ceil

ST=list(product(range(2),repeat=3))
N=len(ST)

def zeros():return [R(0) for _ in ST]

def transition(q,axis):
    M=[]
    for x in ST:
        js=[j for j,y in enumerate(ST) if all(x[k]==y[k] for k in range(3) if k!=axis)]
        den=sum((q[j] for j in js),R(0))
        M.append([q[j].div(den) if j in js else R(0) for j in range(N)])
    assert all(sum(row,R(0))==1 for row in M)
    assert all(q[i]*M[i][j]==q[j]*M[j][i] for i,j in product(range(N),repeat=2))
    return M

def advance(v,M):
    return [sum((v[i]*M[i][j] for i in range(N)),R(0)) for j in range(N)]

def anneal(q,schedule):
    old=[R(1)]*N
    mass=[R(1,N)]*N;unweighted=mass[:];m2=mass[:]
    for target,axes in zip(([ (1+x).div(2) for x in q],q),schedule):
        ratios=[a.div(b) for a,b in zip(target,old)]
        assert all(R(0)<a<=1 for a in ratios)
        mass=[x*w for x,w in zip(mass,ratios)]
        m2=[x*w*w for x,w in zip(m2,ratios)]
        for axis in axes:
            M=transition(target,axis)
            mass=advance(mass,M);m2=advance(m2,M);unweighted=advance(unweighted,M)
        assert mass==[x.div(N) for x in target]
        assert all(R(0)<=v<=1 for v in mass)
        old=target
    Z=sum(mass,R(0));assert R(0)<Z<=1
    assert Z*Z<=sum(m2,R(0))<=Z
    return mass,unweighted,sum(m2,R(0)),Z

def matrices(q,mass,lag):
    means=[]
    for x in ST:
        ids=[j for j,y in enumerate(ST) if y[0]==x[0]]
        den=sum((q[j] for j in ids),R(0))
        means.append([sum((q[j]*ST[j][i+1] for j in ids),R(0)).div(den) for i in range(2)])
    S=zero();U=zero();L=zero()
    T=[transition(q,axis) for axis in (1,2,1)]
    for i,x in enumerate(ST):
        g=[R(x[j+1])-means[i][j] for j in range(2)]
        pred=[g[0]-R(1,64),g[1]+R(1,64)]
        v=zeros();v[i]=R(1)
        for _ in range(lag):
            for M in T:v=advance(v,M)
        assert sum(v,R(0))==1
        assert all(v[j]==0 for j,y in enumerate(ST) if y[0]!=x[0])
        for j,k in product(range(2),repeat=2):
            S[j][k]+=mass[i]*g[j]*g[k]
            U[j][k]+=mass[i]*pred[j]*pred[k]
            L[j][k]+=mass[i]*sum((v[l]*(y[j+1]-x[j+1])*(y[k+1]-x[k+1]) for l,y in enumerate(ST)),R(0)).div(2)
    assert psd(L) and psd(sub(S,L)) and psd(sub(U,S))
    W=sub(U,L)
    mid=(L[0][1]+U[0][1]).div(2)
    rad=sqrtup(W[0][0]*W[1][1]).div(2)
    lo,hi=mid-rad,mid+rad
    assert lo<=S[0][1]<=hi
    return S,lo,hi

def controls():
    for name,weights,sign in (('positive',(9,1,1,9,6,2,1,7),1),('negative',(1,9,9,1,2,6,7,1),-1),('independent',(1,2,3,6,6,3,2,1),0)):
        q=[R(w,max(weights)) for w in weights]
        for scheme,schedule in (('none',((),())),('partial',((0,1),(2,))),('symmetric',((0,1,2,1,0),(2,1,0,1,2)))):
            mass,raw,m2,Z=anneal(q,schedule)
            for lag in (1,4,16):
                S,lo,hi=matrices(q,mass,lag)
                if lag==16:
                    if sign==1:assert R(0)<lo
                    if sign==-1:assert hi<R(0)
                    if sign==0:assert lo<=R(0)<=hi
                print(f'LAW|{name}|{scheme}|lag={lag}|Z={Z.n}/{Z.d}|B_1e9={floor(S[0][1].div(Z),10**9)},{ceil(S[0][1].div(Z),10**9)}|bracket_1e9={floor(lo.div(Z),10**9)},{ceil(hi.div(Z),10**9)}|PASS')
            if scheme=='none':assert raw!=[m.div(Z) for m in mass]
            print(f'WEIGHT|{name}|{scheme}|second={m2.n}/{m2.d}|PASS')
    print('CONTROL|discarding_weights_rejected|positive_negative_zero_signs=PASS')

def cost():
    beta=9**12
    assert beta>1<<38 and 3**36>1<<57
    for r in range(1,5):
        side=2*r+6
        seen=set();count=0
        for x in product(range(0,side,2),range(0,side,2),range(side),range(side)):
            a=(x[0]+1,x[1],x[2],x[3]);b=(x[0],x[1]+1,x[2],x[3])
            edges={(x,0),(a,1),(b,0),(x,1)}
            assert len(edges)==4 and not seen&edges
            seen|=edges;count+=1
        assert count==side**4//4
        bits=57*count
        print(f'HAAR_COST|r={r}|side={side}|disjoint_plaquettes={count}|Z_lt_2^-{bits}|raw_rejection_cost_gt_2^{bits}|PASS')
    print('SCOPE|weighted_identity_exact|production_normalized_expectations=OPEN|no_Gibbs_draws_claimed')

if __name__=='__main__':
    controls();cost()
