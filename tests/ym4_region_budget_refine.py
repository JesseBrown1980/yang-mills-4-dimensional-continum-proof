"""Exact radius optimization of Review 57's inherited regional envelope."""
L=1678
C2=12186356
K=(162,196,255,184,253,541)
B=(216,213,132,209,132,122)
R=(41,40,36,40,36,35)
V=91

def budget(n):
    n2=n*n
    return L*n2*n+C2*n2+sum(k*(b*n+V*r)*(b*n+V*r) for k,b,r in zip(K,B,R)),n2*n2

def passes(n):
    a,b=budget(n)
    return 100*a<99*b

def main():
    lo,hi=1,16384
    assert not passes(lo) and passes(hi)
    while lo<hi:
        m=(lo+hi)//2
        if passes(m):hi=m
        else:lo=m+1
    assert lo==8267 and passes(lo) and not passes(lo-1)
    a,b=budget(lo)
    print('RADIUS|den=%d|loss=%d/%d|floor=99/100|PASS'%(lo,a,b))
    print('SCOPE|inherited_Review57_constants|all_colour_local_only|global_OPEN')
if __name__=='__main__':main()
