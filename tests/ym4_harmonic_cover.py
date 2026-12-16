"""Exact adaptive rational arc-product cover; geometry/ledger only, not PSD replay."""
from itertools import product
from math import gcd

def reduce(a,b,d):
    assert d>0
    g=gcd(gcd(a,b),d)
    return a//g,b//g,d//g

def rotate(v,q):
    a,b,d=v
    for _ in range(q):a,b=-b,a
    return a,b,d

def endpoint(q,j,level):
    b=1<<level
    return rotate(reduce(b*b-j*j,2*b*j,b*b+j*j),q)

def vertices(axis):
    q,j,l=axis
    a,b,c=endpoint(q,j,l);x,y,z=endpoint(q,j+1,l)
    assert a*a+b*b==c*c and x*x+y*y==z*z
    assert a*y-b*x>0 and c*z+a*x+b*y>0
    t=reduce(a*z+x*c,b*z+y*c,c*z+a*x+b*y)
    assert t[0]*a+t[1]*b==t[2]*c and t[0]*x+t[1]*y==t[2]*z
    return ((a,b,c),t,(x,y,z))

def split(cell,axis):
    q,j,l=cell[axis]
    return tuple(cell[:axis]+((q,2*j+s,l+1),)+cell[axis+1:] for s in (0,1))

def roots():
    return [tuple((q,0,0) for q in qs) for qs in product(range(4),repeat=4)]

def conjugate(v):
    return tuple((a,-b,d) for a,b,d in v)

def canonical(v):
    return min(v,conjugate(v))

def verify_cover(tree,verified,paired=False):
    """tree[cell] is -1 for leaf, or split axis 0..3. verified = PSD-accepted vertex keys."""
    visited=set();used=set();leaves=0
    def walk(cell):
        nonlocal leaves
        assert cell in tree and cell not in visited
        visited.add(cell);axis=tree[cell]
        if axis==-1:
            leaves+=1
            for v in product(*(vertices(a) for a in cell)):
                key=canonical(v) if paired else v
                assert key in verified
                used.add(key)
        else:
            assert 0<=axis<4
            for child in split(cell,axis):walk(child)
    for root in roots():walk(root)
    assert visited==set(tree)
    return leaves,len(used)

def controls():
    r=roots();tree={c:-1 for c in r}
    accepted={v for c in r for v in product(*(vertices(a) for a in c))}
    assert verify_cover(tree,accepted)==(256,4096)
    assert sum(v==conjugate(v) for v in accepted)==16
    assert verify_cover(tree,{canonical(v) for v in accepted},True)==(256,2056)
    tree[r[0]]=2
    for c in split(r[0],2):
        tree[c]=-1;accepted.update(product(*(vertices(a) for a in c)))
    a,b=verify_cover(tree,accepted);assert a==257
    def reject(t,v):
        try:verify_cover(t,v)
        except AssertionError:return
        raise AssertionError('invalid ledger accepted')
    missing=tree.copy();del missing[split(r[0],2)[0]];reject(missing,accepted)
    missing=accepted.copy();missing.remove(next(iter(product(*(vertices(a) for a in split(r[0],2)[0])))));reject(tree,missing)
    orphan=tree.copy();orphan[split(r[1],0)[0]]=-1;reject(orphan,accepted)
    print('COVER|root_cells=256|root_vertex_references=20736|unique_vertices=4096|geometry=PASS')
    print('CONJUGATE|root_fixed=16|root_orbits=2056|PASS')
    print('ADAPTIVE|leaves=%d|unique_vertices=%d|missing_child=REJECT|missing_vertex=REJECT|orphan=REJECT|PASS'%(a,b))
    print('SCOPE|synthetic_accepted_vertex_set|no_production_global_PSD_claim')
if __name__=='__main__':controls()
