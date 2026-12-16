"""Exact cover geometry for a third momentum location, not a new PSD replay."""
from itertools import product
import sys
from ym4_cover_known_vertices import read, audit_zero, inside, known, CRITICAL_HASH, ZERO_HASHES
from ym4_harmonic_cover_seed import seed, split, quadrants, axis_vertices, lt
from ym4_harmonic_cover import canonical
PI_HASH='531eed136a700be0efefbf6f431adf548c61e9d6112fa546862d6a87121c7c12'
DEN=1687

def contained(c):
    for i,(q,lo,hi) in enumerate(c):
        q=(q-2)%4 if i==0 else q
        if q==0:assert not lt((1,2*DEN),hi)
        else:
            assert q==3
            a,b=lo;assert 2*DEN*(b-a)<=b+a

def main():
    old=read(sys.argv[1],CRITICAL_HASH);fresh=read(sys.argv[2],ZERO_HASHES[32]);pi=read(sys.argv[3],PI_HASH)
    assert len([s for s in pi if s.startswith('NEW_INVERSE|') and s.endswith('|PASS')])==6
    assert len([s for s in pi if s.startswith('DERIVATIVE|') and s.endswith('|PASS')])==4
    assert 'REGION|center=pi000|angular_sup_radius=1/1687|loss=8011766261541/8099539548961|C=11|all_colours=PASS' in pi
    assert 100*8011766261541<99*8099539548961
    tree,critical,_=seed(256)
    assert [s for s in old if s.startswith('CELL|')]==['CELL|half_angle_radius=1/256|arcs=%s'%critical]
    assert {s.split('|')[1].split('=')[1] for s in old if s.startswith('TRANSPORT|') and s.endswith('|PASS')}=={''.join(map(str,v)) for v in product(range(3),repeat=4)}
    zero=audit_zero(fresh,32);regions=(critical,zero)
    for tag,width in [('ZERO',32),('PI',2*DEN)]:
        for local in product((0,3),repeat=4):
            qs=tuple((q+2)%4 if tag=='PI' and i==0 else q for i,q in enumerate(local))
            c=tuple((q,(0,1),(1,1)) for q in qs);assert tree[c] is None
            for i,q in enumerate(local):
                t=(1,width) if q==0 else (width-1,width+1)
                tree[c]=(i,t);l,r=split(c,i,t);tree[l]=None;tree[r]=None;c=l if q==0 else r
            tree[c]=tag
    seen=set();pending=set();counts=[0,0,0,0,0]
    def walk(c):
        assert c in tree and c not in seen;seen.add(c);op=tree[c]
        if op=='PI':contained(c);counts[2]+=1;return
        if op in (None,'PASS','ZERO'):
            vertices=list(product(*(axis_vertices(a) for a in c)))
            if op=='PASS':assert all(inside(v,critical) for v in vertices);counts[0]+=1
            elif op=='ZERO':assert all(inside(v,zero) for v in vertices);counts[1]+=1
            elif all(known(v,regions) for v in vertices):counts[3]+=1
            else:counts[4]+=1;pending.update(canonical(v) for v in vertices)
        else:
            i,t=op
            for child in split(c,i,t):walk(child)
    for c in quadrants():walk(c)
    assert seen==set(tree)
    remaining={v for v in pending if not known(v,regions)}
    print('COVER|critical=%d|zero=%d|pi_analytic=%d|new_contained=%d|pending=%d|pending_keys=%d|PASS'%(tuple(counts)+(len(remaining),)))
    try:contained(tuple((q,(0,1),(1,1)) for q in (2,0,0,0)))
    except AssertionError:pass
    else:raise AssertionError('oversized analytic leaf accepted')
    print('CONTROL|oversized_pi_leaf=REJECT|global_PSD=OPEN')
if __name__=='__main__':main()
