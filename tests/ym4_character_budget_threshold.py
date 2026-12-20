"""Exact threshold allocation; independent of the size of the share grid."""
from ym4_character_maxmin_budget import compositions


def least_cost(caps,weights,q):
    k=[0]*7
    for _ in range(q):
        i=min((i for i in range(7) if k[i]<caps[i]),key=lambda i:(weights[i]*(2*k[i]+1),i))
        k[i]+=1
    return k


def count_le(cap,w,t):
    if t<w:return 0
    return min(cap,(t+w)//(2*w))


def allocate(caps,weights,q):
    assert len(caps)==len(weights)==7
    assert all(type(x) is int and x>=0 for x in caps)
    assert all(type(x) is int and x>0 for x in weights)
    assert type(q) is int and 0<=q<=sum(caps)
    if q==0:return [0]*7,0,0
    lo,hi=0,max(w*(2*c-1) for c,w in zip(caps,weights) if c)
    rounds=0
    while lo<hi:
        t=(lo+hi)//2
        if sum(count_le(c,w,t) for c,w in zip(caps,weights))>=q:hi=t
        else:lo=t+1
        rounds+=1
    t=lo
    k=[count_le(c,w,t-1) for c,w in zip(caps,weights)]
    remaining=q-sum(k)
    for i,(c,w) in enumerate(zip(caps,weights)):
        if remaining and k[i]<c and w*(2*k[i]+1)==t:
            k[i]+=1;remaining-=1
    assert remaining==0
    return k,t,rounds


def verify(c,w,q,k,t):
    if len(c)!=7 or len(w)!=7 or len(k)!=7:return False
    if any(type(x) is not int for x in [*c,*w,*k,q,t]):return False
    if min(c)<0 or min(w)<=0 or not 0<=q<=sum(c):return False
    if sum(k)!=q or any(not 0<=x<=y for x,y in zip(k,c)):return False
    if q==0:return t==0
    if t<=0:return False
    # All chosen marginal costs <= t, all unchosen >= t.
    if any(x and a*(2*x-1)>t for x,a in zip(k,w)):return False
    if any(x<y and a*(2*x+1)<t for x,y,a in zip(k,c,w)):return False
    # Authenticate t as the q-th cost, not just a separating number.
    return sum(count_le(y,a,t-1) for y,a in zip(c,w))<q<=sum(count_le(y,a,t) for y,a in zip(c,w))


def main():
    matched=exhaustive=large=bad=0;max_rounds=0
    for seed in range(64):
        c=[(i*5+seed*3)%11 for i in range(7)]
        w=[1+(i*7+seed)%13 for i in range(7)]
        for q in (0,1,sum(c)//2,sum(c)):
            k,t,r=allocate(c,w,q)
            assert k==least_cost(c,w,q) and verify(c,w,q,k,t)
            matched+=1
    for seed in range(16):
        c=[(i+seed)%5 for i in range(7)];w=[1+(i+seed)%4 for i in range(7)]
        for q in (2,4,6):
            k,t,r=allocate(c,w,q)
            ks=[v for v in compositions(q,7) if all(a<=b for a,b in zip(v,c))]
            assert sum(a*x*x for a,x in zip(w,k))==min(sum(a*x*x for a,x in zip(w,v)) for v in ks)
            exhaustive+=len(ks)
    for bits in (16,32,64,128,256,512,1024,4096):
        q=1<<bits;c=[q]*7;w=[1,2,3,5,7,11,13]
        k,t,r=allocate(c,w,q);assert verify(c,w,q,k,t)
        assert r<=bits+6;max_rounds=max(max_rounds,r);large+=1
        assert not verify(c,w,q,k,t+1);bad+=1
        v=k.copy();v[0]+=1;assert not verify(c,w,q,v,t);bad+=1
        v=k.copy();v[0]=q;v[1:]=[0]*6;assert not verify(c,w,q,v,t);bad+=1
    # Full max-min integration, including a nontrivial spectral grid boundary.
    from ym4_character_maxmin_budget import solve, caps_at, feasible
    integrated=0
    for bits in (16,32,64,128,256,512,1024,4096):
        q=1<<bits; m=[(2,1)]*7; im=[(0,1)]*7; w=[1,2,3,5,7,11,13]
        z,k=solve(m,im,(1,1),(1,1),q,100,0,200,w)
        assert z==185 and sum(k)==q
        caps=caps_at(m,im,(1,1),(1,1),q,z,100)
        assert feasible(caps,q) and not feasible(caps_at(m,im,(1,1),(1,1),q,z+1,100),q)
        _,t,_=allocate(caps,w,q);assert verify(caps,w,q,k,t)
        integrated+=1
    print('INTEGRATED|large_grid_maxmin=%d|next_margin_rejected=%d|PASS'%(integrated,integrated))
    print('THRESHOLD|matched=%d|exhaustive_compositions=%d|large_grids=%d|max_grid_bits=4097|max_bisections=%d|negative_controls=%d|PASS'%(matched,exhaustive,large,max_rounds,bad))
    print('SCOPE|exact_quadratic_tiebreak_on_fixed_caps_only|production_PSD_OPEN')
if __name__=='__main__':main()
