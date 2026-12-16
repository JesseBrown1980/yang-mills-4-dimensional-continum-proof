"""Joint 7x7 raw conditional color covariance, original periodic radius-one SU(2)."""
from wilson_radius1_local_tensor import *
from ym4_integer_ratio import F, div, integer_power
from functools import lru_cache
from hashlib import sha256

SCALE=integer_power(10, 30)
ZERO=(F(0),F(0))
ZV=(F(0),)*4

def outward(v):
    return (F(v[0]*SCALE//1,SCALE),F(-(-v[1]*SCALE//1),SCALE))
def fmt(v,s=integer_power(10, 18)):return f'{v[0]*s//1},{-(-v[1]*s//1)}'
def color(e):
    x,i=e;return 2*i+sum(x[j] for j in AX if j!=i)%2

def qform(M,c):
    return sum_intervals(iscale(M[i][j],a*b) for i,a in enumerate(c) for j,b in enumerate(c))
def sum_intervals(v):
    a,b=ZERO
    for l,h in v:a+=l;b+=h
    return a,b
def overlap(a,b):return max(a[0],b[0])<=min(a[1],b[1])

@lru_cache(None)
def mom(n2):
    if not n2:return None
    l,h=sqrt_bounds(n2);return bracket(BETA*l,BETA*h,2)

def build():
    inner={(x,i) for x in product(range(-2,3),repeat=4) for i in AX if x[i]<2}
    inc=defaultdict(list)
    for x in V:
        for i,j in combinations(AX,2):
            w=word(x,i,j); es=edges(w);assert len(set(map(color,es)))==4
            for e in es:inc[e].append(w)
    assert len(inc)==16384 and len(inner)==2000 and all(len(w)==6 for w in inc.values())
    groups=[[SOURCE]]+[[BANK[j-1] for j in J] for J in GROUPS]
    support=[set().union(*(edges(w) for w in g)) for g in groups]
    active=set().union(*support);assert len(active)==76 and active<=inner
    adj={e:set().union(*(edges(w) for w in inc[e])) for e in inner}
    return inner,inc,groups,support,active,adj

def joint(field,inc,groups,active):
    M=[[[ZERO for j in range(7)] for i in range(7)] for k in range(8)]
    direct=[ZERO for k in range(8)]; c=[F(0)]+C; checks=0
    for e in sorted(active):
        axis=tuple(sum(a[j] for a in [coeff(w,e,field) for w in inc[e]]) for j in AX);n2=dot(axis,axis);assert 0<=n2<=36
        m=mom(n2); v=[]
        for g in groups:
            a=ZV
            for w in g:
                if e in edges(w):a=add(a,scale(coeff(w,e,field),F(-BETA,len(g))))
            v.append(a)
        k=color(e)
        for i in range(7):
            for j in range(i,7):
                a=outward(covlin(v[i],v[j],axis,n2,m));M[k][i][j]=isum(M[k][i][j],a)
                if i!=j:M[k][j][i]=M[k][i][j]
                checks+=1
        a=ZV
        for t,b in zip(c,v):a=add(a,scale(b,t))
        direct[k]=isum(direct[k],outward(covlin(a,a,axis,n2,m)))
    for k in range(8):
        assert overlap(qform(M[k],c),direct[k])
        assert all(M[k][0][j]==ZERO for j in range(1,7))
    return M,direct,checks

def main():
    inner,inc,groups,support,active,adj=build()
    counts=Counter(map(color,inner));print('GEOMETRY|color_counts='+','.join(str(counts[k]) for k in range(8))+'|all_24576_plaquettes_color_independent=PASS',flush=True)
    # Support propagation for Q0...Q7 followed by reverse; operator application order to g.
    order=list(range(8))+list(reversed(range(8)))
    first=[]
    for b in support[1:]:
        reach=b.copy(); hit=0
        for step,k in enumerate(order,1):
            update={e for e in reach&inner if color(e)==k}
            if update:reach|=set().union(*(adj[e] for e in update))
            if not hit and reach&support[0]:hit=step
        first.append(hit)
    assert all(first);print('PALINDROME|first_possible_source_support_steps='+','.join(map(str,first))+'|all_six_reachable=PASS',flush=True)
    unit=[tuple(map(F,I)),(F(3,5),F(4,5),0,0),(F(3,5),0,F(4,5),0),(F(3,5),0,0,F(4,5))]
    flat={e:unit[0] for e in inc}; gauge={x:unit[sum((j+1)*v for j,v in enumerate(x))%4] for x in V}
    pure={(x,i):qm(gauge[x],qc(gauge[shift(x,i)])) for x,i in inc}
    fields=[('flat',flat),('pure_gauge',pure)]
    # Noncommuting rational near-flat deterministic fields; no stochastic equilibrium claim.
    for seed in (1,2,3):
        field={}
        for x,i in inc:
            d=sha256(bytes([seed,i]+[v+3 for v in x])).digest();axis=d[0]%3; t=F((d[1]%5)-2,1<<20)
            q=[div(1 - t * t, 1 + t * t),F(0),F(0),F(0)];q[axis+1]=div(2 * t, 1 + t * t);assert dot(q,q)==1;field[x,i]=tuple(q)
        fields.append(('near_flat_'+str(seed),field))
    ref=None;total=0
    for name,field in fields:
        M,D,n=joint(field,inc,groups,active);total+=n
        if ref is None:ref=M
        elif name=='pure_gauge':assert M==ref
        # Uniform random color: E over conditional variance given complement of color.
        A=[[iscale(sum_intervals(M[k][i][j] for k in range(8)),F(1,8)) for j in range(7)] for i in range(7)]
        c=[F(0)]+C; v=qform(A,c); direct=iscale(sum_intervals(D),F(1,8));assert overlap(v,direct)
        diag=sum_intervals(iscale(A[i][i],integer_power(c[i], 2)) for i in range(1,7));cross=sum_intervals(iscale(A[i][j],2*c[i]*c[j]) for i in range(1,7) for j in range(i+1,7))
        assert overlap(v,isum(diag,cross)) and v[0]>0
        nz=[(i,j) for i,j in combinations(range(1,7),2) if A[i][j][0]>0 or A[i][j][1]<0]
        print(f'FIELD|{name}|joint_1e18={fmt(v)}|diagonal_1e18={fmt(diag)}|cross_1e18={fmt(cross)}|nonzero_cross={len(nz)}|pairs={nz}|PASS',flush=True)
        for i in range(7):print('MATRIX|'+name+'|'+str(i)+'|'+';'.join(fmt(A[i][j]) for j in range(7)),flush=True)
    print(f'CHECKS|local_tensor_entries={total}|color_matrices={len(fields)*8}|direct_joint_color_checks={len(fields)*8}|gauge_exact_matrix_entries={8*49}|PASS')
    print('SCOPE|all_six_joint_raw_conditional_covariance|fixed_fields_only|full_palindrome_support_not_numeric_transition|global_Gibbs_OPEN')
if __name__=='__main__':main()
