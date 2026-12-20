"""Audit reusable rational vertices from authenticated regional receipts.
This is exact convex containment and geometry, not a fresh matrix PSD replay.
"""
from itertools import product
from pathlib import Path
import hashlib
import sys
from ym4_harmonic_cover_seed import seed, split, quadrants, axis_vertices
from ym4_harmonic_cover import canonical, conjugate

CRITICAL_HASH='28d474b154f12aa4bb0757eea28be4b1f426b7027c2f0b98de5f5301ae137ea3'
ZERO_HASHES={32:'29db9285311fee521ee93d6d57caf757d3a682ccc1a8f2f4405aede3763e0969',64:'e75f6c7d3890b339566d2f47651f3c12d89f25cb2285c7585d0775fe5a2f877c'}

def read(path,digest):
    raw=Path(path).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==digest
    return raw.decode().splitlines()

def orientation(a,b,p):
    # Homogeneous rational determinant with positive denominators.
    x,y,d=a;u,v,e=b;s,t,f=p
    assert d>0 and e>0 and f>0
    return x*(v*f-e*t)-y*(u*f-e*s)+d*(u*t-v*s)

def inside_triangle(tri,p):
    a,b,c=tri;sgn=orientation(a,b,c);assert sgn!=0
    return all(sgn*orientation(x,y,p)>=0 for x,y in ((a,b),(b,c),(c,a)))

def inside(v,arcs):
    return all(inside_triangle(t,p) for t,p in zip(arcs,v))

def known(v,regions):
    return any(inside(w,arcs) for w in (v,conjugate(v)) for arcs in regions)

def audit_zero(lines,width):
    a=width*width-1;b=2*width;d=width*width+1
    arc=((a,-b,d),(d,0,a),(a,b,d))
    assert [s for s in lines if s.startswith('CELL|')]==['CELL|zero_symmetric_half_angle_radius=1/%d|arc=%s'%(width,arc)]
    inv=[s for s in lines if s.startswith('NEW_INVERSE|')]
    assert len(inv)==6 and all(s.endswith('|PASS') for s in inv)
    assert {int(s.split('|')[1].split('=')[1]) for s in inv}==set(range(6))
    keys=set()
    for s in lines:
        if not s.startswith('VERTEX|'):continue
        assert s.endswith('|PASS')
        fields=dict(t.split('=') for t in s.split('|')[1:-1]);v=tuple(map(int,fields['ids']))
        assert len(v)==4 and all(0<=j<=2 for j in v) and v not in keys
        assert int(fields['rounding'])>=0 and int(fields['slack'])>0;keys.add(v)
    reps={v for v in product(range(3),repeat=4) if v<=tuple(2-j for j in v)}
    assert keys==reps and len(keys)==41
    assert 'REGION|conjugate_classes=41/41|vertices=81/81|C=11|all_colours=PASS' in lines
    return [arc]*4

def cover(width,old,fresh):
    tree,critical,_=seed(256)
    assert [s for s in old if s.startswith('CELL|')]==['CELL|half_angle_radius=1/256|arcs=%s'%critical]
    keys={s.split('|')[1].split('=')[1] for s in old if s.startswith('TRANSPORT|') and s.endswith('|PASS')}
    assert keys=={''.join(map(str,v)) for v in product(range(3),repeat=4)}
    zero=audit_zero(fresh,width);regions=(critical,zero)
    for qs in product((0,3),repeat=4):
        c=tuple((q,(0,1),(1,1)) for q in qs);assert tree[c] is None
        for i,q in enumerate(qs):
            t=(1,width) if q==0 else (width-1,width+1)
            tree[c]=(i,t);l,r=split(c,i,t);tree[l]=None;tree[r]=None;c=l if q==0 else r
        tree[c]='ZERO'
    seen=set();pending=set();oldused=set();counts=[0,0,0,0]
    def walk(c):
        assert c in tree and c not in seen;seen.add(c);op=tree[c]
        if op in (None,'PASS','ZERO'):
            vertices=list(product(*(axis_vertices(a) for a in c)))
            if op=='PASS':
                assert all(inside(v,critical) for v in vertices);counts[0]+=1;oldused.update(canonical(v) for v in vertices)
            elif op=='ZERO':
                assert all(inside(v,zero) for v in vertices);counts[1]+=1
            elif all(known(v,regions) for v in vertices):counts[2]+=1
            else:
                counts[3]+=1;pending.update(canonical(v) for v in vertices)
        else:
            i,t=op
            for child in split(c,i,t):walk(child)
    for c in quadrants():walk(c)
    assert seen==set(tree)
    remaining={v for v in pending if not known(v,regions)}
    print('COVER|width=%d|critical=%d|zero=%d|new_contained_leaves=%d|pending=%d|old_pending_keys=%d|reusable_keys=%d|remaining_keys=%d|PASS'%((width,)+tuple(counts)+(len(pending-oldused),len((pending-oldused)-remaining),len(remaining))))
    assert all(inside(v,zero) for v in product(*zero))
    assert not inside(((0,1,1),)*4,zero)
    assert not inside(((2,0,1),)*4,zero)
    print('CONTROL|zero_vertices=PASS|remote_and_outer_points=REJECT|global_PSD=OPEN')

if __name__=='__main__':
    width=int(sys.argv[1]);assert width in ZERO_HASHES
    cover(width,read(sys.argv[2],CRITICAL_HASH),read(sys.argv[3],ZERO_HASHES[width]))
    # 2 atan(1/width) >= 2*width/(width^2+1) > 1/(width//2+1).
    assert 2*width*(width//2+1)>width*width+1
    print('ANGULAR|radius=1/%d|PASS'%(width//2+1))
