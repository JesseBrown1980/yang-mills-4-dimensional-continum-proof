"""Seed an exact global rational partition with a previously accepted arc cell.
Geometry and receipt coverage only; PSD acceptance must be independently replayed.
"""
from itertools import product
from math import gcd
from ym4_harmonic_cover import reduce,rotate,canonical
from pathlib import Path
import sys

def ratio(a,b):
    assert b>0
    g=gcd(a,b);return a//g,b//g

def lt(a,b):return a[0]*b[1]<b[0]*a[1]

def unit(t):
    a,b=t;return reduce(b*b-a*a,2*a*b,a*a+b*b)

def axis_vertices(axis):
    q,lo,hi=axis
    assert not lt(lo,(0,1)) and lt(lo,hi) and not lt((1,1),hi)
    a,b,c=rotate(unit(lo),q);x,y,z=rotate(unit(hi),q)
    assert a*a+b*b==c*c and x*x+y*y==z*z and a*y-b*x>0
    t=reduce(a*z+x*c,b*z+y*c,c*z+a*x+b*y)
    assert t[0]*a+t[1]*b==t[2]*c and t[0]*x+t[1]*y==t[2]*z
    return ((a,b,c),t,(x,y,z))

def split(cell,i,t):
    q,lo,hi=cell[i];assert lt(lo,t) and lt(t,hi)
    return cell[:i]+((q,lo,t),)+cell[i+1:],cell[:i]+((q,t,hi),)+cell[i+1:]

def quadrants():
    return [tuple((q,(0,1),(1,1)) for q in qs) for qs in product(range(4),repeat=4)]

def verify(tree,accepted):
    seen=set();passed=0;pending=0;required=set();used=set()
    def walk(c):
        nonlocal passed,pending
        assert c in tree and c not in seen;seen.add(c)
        op=tree[c]
        if op is None:
            pending+=1;required.update(canonical(v) for v in product(*(axis_vertices(a) for a in c)))
        elif op=='PASS':
            passed+=1
            for v in product(*(axis_vertices(a) for a in c)):
                key=canonical(v);assert key in accepted;used.add(key)
        else:
            i,t=op;assert 0<=i<4
            for child in split(c,i,t):walk(child)
    for c in quadrants():walk(c)
    assert seen==set(tree)
    return passed,pending,len(used),len(required-used)

def in_quadrant(v,q):
    a,b,d=rotate(v,(-q)%4)
    assert a>=0 and b>=0 and d+a>0
    return ratio(b,d+a)

CENTER=((5404,3839),(-6785,3664),(-1123,1805),(494,1405))
QUADRANTS=(1,2,3,0)

def seed(width):
    assert width>=2
    original=[];target=[]
    for (a,b),q in zip(CENTER,QUADRANTS):
        l=unit(ratio(a*width-b,b*width));r=unit(ratio(a*width+b,b*width))
        x,y,z=l;u,v,w=r
        t=reduce(x*w+u*z,y*w+v*z,z*w+x*u+y*v)
        original.append((l,t,r))
        lo=in_quadrant(l,q);hi=in_quadrant(r,q)
        axis=(q,lo,hi);assert axis_vertices(axis)==(l,t,r)
        target.append(axis)
    root=tuple((q,(0,1),(1,1)) for q in QUADRANTS)
    tree={c:None for c in quadrants()};c=root
    for i,(_,lo,hi) in enumerate(target):
        tree[c]=(i,lo);l,r=split(c,i,lo);tree[l]=None;tree[r]=None;c=r
        tree[c]=(i,hi);l,r=split(c,i,hi);tree[l]=None;tree[r]=None;c=l
    assert c==tuple(target);tree[c]='PASS'
    return tree,original,c

def main():
    width=int(sys.argv[1]);path=Path(sys.argv[2]);tree,arcs,cell=seed(width)
    lines=path.read_text().splitlines()
    expected='CELL|half_angle_radius=1/%d|arcs=%s'%(width,arcs)
    assert [x for x in lines if x.startswith('CELL|')]==[expected]
    ids=set()
    for line in lines:
        if not line.startswith(('VERTEX|','TRANSPORT|')):continue
        assert line.endswith('|PASS')
        d=dict(x.split('=') for x in line.split('|')[1:-1]);key=d['ids']
        assert len(key)==4 and all(c in '012' for c in key) and key not in ids
        assert int(d['slack'])>0 and int(d['rounding'])>=0;ids.add(key)
    assert len(ids)==81 and any(x.startswith('REGION|vertices=81/81|') and 'PASS' in x for x in lines)
    accepted={canonical(v) for v in product(*arcs)}
    result=verify(tree,accepted);assert result[:3]==(1,263,81)
    print('SEED|half_angle_radius=1/%d|certified_leaf=%d|pending_leaves=%d|accepted_keys=%d|pending_vertex_keys=%d|geometry=PASS'%((width,)+result))
    bad=accepted.copy();bad.pop()
    try:verify(tree,bad)
    except AssertionError:pass
    else:raise AssertionError('missing certified vertex accepted')
    print('CONTROL|missing_seed_vertex=REJECT|global_PSD=OPEN')
if __name__=='__main__':main()
