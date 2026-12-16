"""Insert the authenticated zero-momentum analytic cube into the adaptive cover.
Coverage bookkeeping only; the numerical proofs must be independently replayed.
"""
from itertools import product
from pathlib import Path
import hashlib
from ym4_harmonic_cover_seed import seed,split,quadrants,axis_vertices,ratio,lt
from ym4_harmonic_cover import canonical
P=Path(__file__).parent
DEN=1491

def check_zero(c):
    for q,lo,hi in c:
        if q==0:
            assert not lt((1,2*DEN),hi)
        else:
            assert q==3
            a,b=lo
            assert 2*DEN*(b-a)<=b+a
    # 2 atan(t) <= 2t and the half-angle to zero is bounded on each interval.

def verify(tree,accepted):
    seen=set();used=set();pending_keys=set();counts=[0,0,0]
    def walk(c):
        assert c in tree and c not in seen;seen.add(c);op=tree[c]
        if op is None:
            counts[0]+=1;pending_keys.update(canonical(v) for v in product(*(axis_vertices(a) for a in c)))
        elif op=='PASS':
            counts[1]+=1
            for v in product(*(axis_vertices(a) for a in c)):
                k=canonical(v);assert k in accepted;used.add(k)
        elif op=='ZERO':
            check_zero(c);counts[2]+=1
        else:
            i,t=op;assert 0<=i<4
            for child in split(c,i,t):walk(child)
    for c in quadrants():walk(c)
    assert seen==set(tree)
    return tuple(counts)+(len(used),len(pending_keys-used))

def main():
    # Pinned receipts are evidence of previous replay, not replacement for replay.
    old=P.joinpath('gmp256-sorted.hbp').read_bytes();assert hashlib.sha256(old).hexdigest()=='28d474b154f12aa4bb0757eea28be4b1f426b7027c2f0b98de5f5301ae137ea3'
    fresh=P.joinpath('zero-region.hbp').read_bytes();assert hashlib.sha256(fresh).hexdigest()==ZERO_HASH
    lines=fresh.decode().splitlines()
    assert len([s for s in lines if s.startswith('NEW_INVERSE|') and s.endswith('|PASS')])==6
    assert len([s for s in lines if s.startswith('DERIVATIVE|') and s.endswith('|PASS')])==4
    assert 'REGION|center=zero|angular_sup_radius=1/1491|loss=4891966413408/4942089132561|C=11|all_colours=PASS' in lines
    assert 100*4891966413408<99*4942089132561
    tree,arcs,_=seed(256);accepted={canonical(v) for v in product(*arcs)}
    assert verify(tree,accepted)[:3]==(263,1,0)
    for qs in product((0,3),repeat=4):
        c=tuple((q,(0,1),(1,1)) for q in qs);assert tree[c] is None
        for i,q in enumerate(qs):
            t=(1,2*DEN) if q==0 else (2*DEN-1,2*DEN+1)
            tree[c]=(i,t);left,right=split(c,i,t);tree[left]=None;tree[right]=None
            c=left if q==0 else right
        tree[c]='ZERO'
    result=verify(tree,accepted);assert result[:4]==(311,1,16,81)
    print('COVER|pending=%d|vertex_certified=%d|analytic_certified=%d|accepted_vertex_keys=%d|pending_vertex_keys=%d|PASS'%result)
    bad=tree.copy();root=tuple((0,(0,1),(1,1)) for _ in range(4));bad[root]='ZERO'
    try:verify(bad,accepted)
    except AssertionError:pass
    else:raise AssertionError('oversized analytic leaf accepted')
    print('CONTROL|oversized_analytic_leaf=REJECT|global_PSD=OPEN')

ZERO_HASH='af15bf98d08f8e82df319acada55d00127b2a8bce9d24f6e54d8f5e52a99c5a9'
if __name__=='__main__':main()
