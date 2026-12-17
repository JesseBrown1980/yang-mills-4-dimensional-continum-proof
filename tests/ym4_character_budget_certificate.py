"""Independently verify a grid max-min margin and quadratic tie-break certificate."""


def valid(m,im,re,B,q,scale,lo,hi,w):
    if len(m)!=7 or len(im)!=7 or len(w)!=7:return False
    if any(len(v)!=2 for v in [*m,*im,re,B]):return False
    if any(type(x) is not int for x in [q,scale,lo,hi,*w,*(x for v in [*m,*im,re,B] for x in v)]):return False
    return q>0 and scale>0 and lo<=hi and min(w)>0 and all(b>0 for a,b in [*m,*im,re,B]) and all(a>=0 for a,b in [*im,re]) and B[0]>0 and im[-1][0]==0


def passes(m,im,re,B,q,z,scale,k):
    a,b=m;c,d=im;e,f=re;g,h=B
    t=a*scale-z*b;v=b*scale
    return t>0 and t*t*h*h*d*f*q*q>g*g*v*v*(c*f*q*q+e*d*k*k)


def cap_ok(m,im,re,B,q,z,scale,caps):
    if len(caps)!=7:return False
    for a,b,c in zip(m,im,caps):
        if type(c) is not int or not -1<=c<=q:return False
        if c==-1:
            if passes(a,b,re,B,q,z,scale,0):return False
        else:
            if not passes(a,b,re,B,q,z,scale,c):return False
            if c<q and passes(a,b,re,B,q,z,scale,c+1):return False
    return True


def verify(m,im,re,B,q,scale,lo,hi,w,z,k,caps,nxt,t):
    if not valid(m,im,re,B,q,scale,lo,hi,w):return False
    if type(z) is not int or not lo<=z<=hi:return False
    if not cap_ok(m,im,re,B,q,z,scale,caps):return False
    if min(caps)<0 or len(k)!=7 or any(type(x) is not int or not 0<=x<=c for x,c in zip(k,caps)) or sum(k)!=q:return False
    if z<hi:
        if nxt is None or not cap_ok(m,im,re,B,q,z+1,scale,nxt):return False
        if min(nxt)>=0 and sum(nxt)>=q:return False
    elif nxt is not None:return False
    # Check chosen and unchosen marginal costs independently of threshold search.
    # The largest selected cost is exactly the witness threshold.
    if type(t) is not int or t<=0:return False
    if max(a*(2*x-1) for a,x in zip(w,k) if x)!=t:return False
    return all(x==c or a*(2*x+1)>=t for a,x,c in zip(w,k,caps))


def verify_empty(m,im,re,B,q,scale,lo,hi,w,caps):
    return valid(m,im,re,B,q,scale,lo,hi,w) and cap_ok(m,im,re,B,q,lo,scale,caps) and (min(caps)<0 or sum(caps)<q)


def main():
    from ym4_character_maxmin_budget import solve,caps_at
    from ym4_character_budget_threshold import allocate
    cases=bad=empty=endpoint=large=0
    def check(m,im,re,B,q,scale,lo,hi,w):
        nonlocal cases,bad,empty,endpoint
        a=solve(m,im,re,B,q,scale,lo,hi,w)
        if a is None:
            caps=caps_at(m,im,re,B,q,lo,scale)
            assert verify_empty(m,im,re,B,q,scale,lo,hi,w,caps)
            c=caps.copy();c[0]=q+1
            assert not verify_empty(m,im,re,B,q,scale,lo,hi,w,c);bad+=1;empty+=1;return
        z,k=a;c=caps_at(m,im,re,B,q,z,scale);n=caps_at(m,im,re,B,q,z+1,scale) if z<hi else None
        _,t,_=allocate(c,w,q)
        args=(m,im,re,B,q,scale,lo,hi,w)
        assert verify(*args,z,k,c,n,t);cases+=1
        v=k.copy();v[0]+=1;assert not verify(*args,z,v,c,n,t);bad+=1
        cc=c.copy();cc[0]=q+1;assert not verify(*args,z,k,cc,n,t);bad+=1
        assert not verify(*args,z,k,c,n,t+1);bad+=1
        assert not verify(*args,hi+1,k,c,n,t);bad+=1
        if n is not None:
            assert not verify(*args,z,k,c,None,t);bad+=1
            nn=n.copy();nn[0]=-2;assert not verify(*args,z,k,c,nn,t);bad+=1
        else:
            assert not verify(*args,z,k,c,c,t);bad+=1;endpoint+=1
    for B in ((3,4),(80,1)):
        g,h=B
        for q in (2,4,6):
            for seed in range(8):
                m=[(g*((i*3+seed)%7-2),h*3) for i in range(7)]
                im=[((i+seed)%3,16) for i in range(6)]+[(0,1)]
                check(m,im,(seed%3,4),B,q,7,-8*g,4*g,[1+(i*5+seed)%7 for i in range(7)])
    for bits in (16,32,64,128,256,512,1024,4096):
        check([(2,1)]*7,[(0,1)]*7,(1,1),(1,1),1<<bits,100,0,200,[1,2,3,5,7,11,13]);large+=1
    check([(2,1)]*7,[(0,1)]*7,(0,1),(1,1),7,10,0,10,[1]*7)
    check([(0,1)]*7,[(0,1)]*7,(1,1),(1,1),7,10,0,10,[1]*7)
    # Feasible but nonoptimal allocation: move one share from a cheap to expensive block.
    m=[(2,1)]*7;im=[(0,1)]*7;w=[1,100,100,100,100,100,100];q=7
    z,k=solve(m,im,(0,1),(1,1),q,10,0,10,w);c=[q]*7;_,t,_=allocate(c,w,q)
    assert k==[7,0,0,0,0,0,0] and verify(m,im,(0,1),(1,1),q,10,0,10,w,z,k,c,None,t)
    assert not verify(m,im,(0,1),(1,1),q,10,0,10,w,z,[6,1,0,0,0,0,0],c,None,100);bad+=1
    print('BUDGET_CERT|verified=%d|empty=%d|endpoint=%d|large_grids=%d|corruptions_rejected=%d|PASS'%(cases,empty,endpoint,large,bad))
    print('SCOPE|independent_grid_bound_and_cost_certificate|production_PSD_OPEN')
if __name__=='__main__':main()
