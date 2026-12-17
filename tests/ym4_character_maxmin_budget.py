"""Exact grid max-min lower margin and least integer quadratic cost."""
from ym4_character_margin_budget import capacity


def caps_at(margins,imag,real,B,q,z,scale):
    return [capacity(a*scale-z*b,b*scale,*i,*real,*B,q) for (a,b),i in zip(margins,imag)]


def feasible(c,q):
    return min(c)>=0 and sum(c)>=q


def least_cost(c,weights,q):
    assert len(c)==len(weights)==7 and feasible(c,q) and min(weights)>0
    k=[0]*7
    # Marginal cost of increasing k by one is w*(2*k+1).
    for _ in range(q):
        j=min((i for i in range(7) if k[i]<c[i]),key=lambda i:(weights[i]*(2*k[i]+1),i))
        k[j]+=1
    return k


def solve(margins,imag,real,B,q,scale,lo,hi,weights):
    """Largest grid z/scale passing strict sufficient bounds in [lo,hi]."""
    assert len(margins)==len(imag)==len(weights)==7 and imag[-1][0]==0
    assert all(b>0 for a,b in margins) and scale>0 and q>0 and lo<=hi and min(weights)>0
    if not feasible(caps_at(margins,imag,real,B,q,lo,scale),q):return None
    a,b=lo,hi
    while a<b:
        z=(a+b+1)//2
        if feasible(caps_at(margins,imag,real,B,q,z,scale),q):a=z
        else:b=z-1
    c=caps_at(margins,imag,real,B,q,a,scale)
    return a,least_cost(c,weights,q)


def compositions(q,n):
    if n==1:
        yield (q,);return
    for k in range(q+1):
        for tail in compositions(q-k,n-1):yield (k,)+tail


def direct(m,im,re,B,q,z,scale,k):
    g,h=B;e,f=re
    for (a,b),(c,d),x in zip(m,im,k):
        t=a*scale-z*b;v=b*scale
        if t<=0 or t*t*h*h*d*f*q*q<=g*g*v*v*(c*f*q*q+e*d*x*x):return False
    return True


def main():
    cases=allocations=boundary=0
    for B in ((3,4),(80,1)):
        g,h=B
        for q in (2,4,6):
            ks=list(compositions(q,7))
            for seed in range(8):
                m=[(g*((i*3+seed)%7-2),h*3) for i in range(7)]
                im=[((i+seed)%3,16) for i in range(6)]+[(0,1)]
                re=(seed%3,4);weights=[1+(i*5+seed)%7 for i in range(7)]
                scale=7;lo=-8*g;hi=4*g
                # Independent exhaustive allocation and binary search on the scalar grid.
                def candidates(z):return [k for k in ks if direct(m,im,re,B,q,z,scale,k)]
                a,b=lo,hi
                if not candidates(lo):want=None
                else:
                    while a<b:
                        mid=(a+b+1)//2
                        if candidates(mid):a=mid
                        else:b=mid-1
                    good=candidates(a);want=(a,min(sum(w*x*x for w,x in zip(weights,k)) for k in good))
                ans=solve(m,im,re,B,q,scale,lo,hi,weights)
                if want is None:assert ans is None
                else:
                    z,k=ans;assert sum(k)==q and direct(m,im,re,B,q,z,scale,k)
                    assert (z,sum(w*x*x for w,x in zip(weights,k)))==want
                    if z<hi:assert not candidates(z+1);boundary+=1
                cases+=1;allocations+=len(ks)
    # Additional zero-budget and strict endpoint controls, including failed lower bound.
    m=[(1,1)]*7;im=[(0,1)]*7
    assert solve(m,im,(0,1),(1,1),7,10,0,10,[1]*7)==(9,[1]*7)
    assert solve(m,im,(0,1),(1,1),7,10,10,11,[1]*7) is None
    assert solve(m,im,(1,1),(7,1),7,10,0,10,[1]*7) is None
    print('MAXMIN|matched_cases=%d|composition_candidates=%d|next_grid_rejected=%d|edge_controls=3|PASS'%(cases,allocations,boundary))
    print('SCOPE|strict_sufficient_margin_grid_and_quadratic_tiebreak_only|production_PSD_OPEN')
if __name__=='__main__':main()
