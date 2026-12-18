"""Rational upper bound for the maximum minimum eigenvalue along a pencil.
Lines are independently certified Rayleigh quotients, not eigenvalue floors.
"""
from math import gcd
from itertools import combinations


def rat(a,b=1):
    assert type(a) is int and type(b) is int and b!=0
    if b<0:a,b=-a,-b
    g=gcd(a,b);return a//g,b//g


def add(x,y):return rat(x[0]*y[1]+y[0]*x[1],x[1]*y[1])
def neg(x):return -x[0],x[1]
def mul(x,y):return rat(x[0]*y[0],x[1]*y[1])
def div(x,y):return rat(x[0]*y[1],x[1]*y[0])
def le(x,y):return x[0]*y[1]<=y[0]*x[1]


def value(line,t):return add(line[0],mul(line[1],t))


def valid(x):
    return len(x)==2 and all(type(v) is int for v in x) and x[1]>0 and gcd(*x)==1


def envelope(lines,lo,hi):
    assert lines and valid(lo) and valid(hi) and le(lo,hi)
    assert all(len(l)==2 and all(valid(x) for x in l) for l in lines)
    candidates=[lo,hi]
    for a,b in combinations(lines,2):
        if a[1]==b[1]:continue
        t=div(add(b[0],neg(a[0])),add(a[1],neg(b[1])))
        if le(lo,t) and le(t,hi):candidates.append(t)
    best=None
    for t in candidates:
        v=value(lines[0],t)
        for l in lines[1:]:
            x=value(l,t)
            if le(x,v):v=x
        if best is None or le(best[1],v):best=t,v
    return best


def verify_upper(lines,lo,hi,weights,upper):
    # Convex combination of independently valid lines bounds their minimum.
    if len(lines)!=len(weights) or not lines or not valid(lo) or not valid(hi) or not valid(upper) or not le(lo,hi):return False
    if any(len(l)!=2 or not all(valid(x) for x in l) for l in lines):return False
    if any(not valid(w) or w[0]<0 for w in weights):return False
    s=(0,1);a=(0,1);b=(0,1)
    for w,l in zip(weights,lines):
        s=add(s,w);a=add(a,mul(w,l[0]));b=add(b,mul(w,l[1]))
    return s==(1,1) and le(value((a,b),lo),upper) and le(value((a,b),hi),upper)


def controls():
    cases=grid=reject=0
    for seed in range(64):
        # Two lines with crossing at an exact interior rational point.
        b=rat(seed%9+1,5);c=rat(seed%7+1,3)
        t=rat(seed%13+1,15);z=rat(seed-50,11)
        l=[(add(z,neg(mul(b,t))),b),(add(z,mul(c,t)),neg(c))]
        w=[div(c,add(b,c)),div(b,add(b,c))]
        assert envelope(l,(0,1),(1,1))==(t,z)
        assert verify_upper(l,(0,1),(1,1),w,z)
        assert not verify_upper(l,(0,1),(1,1),w,add(z,(-1,10000)));reject+=1
        assert not verify_upper(l,(0,1),(1,1),[(0,1),(0,1)],z);reject+=1
        # Direct exhaustive rational sample points lie below certificate.
        for k in range(101):
            x=rat(k,100);v=[value(q,x) for q in l]
            assert any(le(y,z) for y in v);grid+=1
        cases+=1
    # Endpoints, duplicate slopes and a constant active line.
    for l,w,z in [([((0,1),(1,1))],[(1,1)],(1,1)),([((0,1),(-1,1))],[(1,1)],(0,1)),([((2,1),(0,1)),((3,1),(0,1))],[(1,1),(0,1)],(2,1))]:
        assert envelope(l,(0,1),(1,1))[1]==z
        assert verify_upper(l,(0,1),(1,1),w,z)
    print('JUMP_LINE|interior=%d|rational_grid=%d|invalid_rejected=%d|endpoint_controls=3|PASS'%(cases,grid,reject))
    # Actual dyadic Rayleigh lines from authenticated reduced sweep 5/6.
    # This small fixture verifies their scalar envelope, not source binding.
    actual=[
        ((-3769386555008010069384146724064969743,9452287791223790507077435926639542272),(690540783998899843849235182530570607,28356863373671371521232307779918626816)),
        ((-32804722427908238920857144365523170787,85070593931271756207771235589908594688),(1629407191249410728804639017522532199,85070593931271756207771235589908594688)),
        ((-195439232901082539122013020851031413,2658455972047814268681610028692537344),(11805819631237094756540093778756751,3544607962730419024908813371590049792))]
    z=(-26287093662910596005638588295433041991,85070593931271756207771235589908594688)
    assert envelope(actual,(1,1),(4,1))==((4,1),z)
    assert verify_upper(actual,(1,1),(4,1),[(0,1),(1,1),(0,1)],z)
    assert not verify_upper(actual,(1,1),(4,1),[(0,1),(1,1),(0,1)],add(z,(-1,10**15)))
    assert not verify_upper(actual,(1,0),(4,1),[(0,1),(1,1),(0,1)],z)
    print('JUMP_LINE_ACTUAL_TABLE|lines=3|endpoint=4|negative_upper=PASS|invalid_rejected=2')
    print('SCOPE|upper_envelope_of_certified_Rayleigh_lines_only|production_PSD_OPEN')
if __name__=='__main__':controls()
