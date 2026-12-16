"""Coverage audit of the complete zero-centred rational arc certificate.
The pinned receipts authenticate local replays, not substitute for PSD verification.
"""
from itertools import product
from pathlib import Path
import hashlib
import sys
from ym4_harmonic_cover_seed import seed, split, quadrants, axis_vertices, lt
from ym4_harmonic_cover import canonical

WIDTH=64
ARC=((4095,-128,4097),(4097,0,4095),(4095,128,4097))
ZERO_HASH='e75f6c7d3890b339566d2f47651f3c12d89f25cb2285c7585d0775fe5a2f877c'
CRITICAL_HASH='28d474b154f12aa4bb0757eea28be4b1f426b7027c2f0b98de5f5301ae137ea3'

def read(path,digest):
    raw=Path(path).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==digest
    return raw.decode().splitlines()

def audit(lines):
    assert [x for x in lines if x.startswith('CELL|')]==['CELL|zero_symmetric_half_angle_radius=1/64|arc=%s'%(ARC,)]
    inverse=[x for x in lines if x.startswith('NEW_INVERSE|')]
    assert len(inverse)==6 and all(x.endswith('|PASS') for x in inverse)
    assert {int(x.split('|')[1].split('=')[1]) for x in inverse}==set(range(6))
    keys=set();slacks=[]
    for x in lines:
        if not x.startswith('VERTEX|'):continue
        assert x.endswith('|PASS')
        d=dict(v.split('=') for v in x.split('|')[1:-1]);key=tuple(map(int,d['ids']))
        assert len(key)==4 and all(0<=j<=2 for j in key) and key not in keys
        assert int(d['rounding'])>=0 and int(d['slack'])>0
        keys.add(key);slacks.append(int(d['slack']))
    all_keys=set(product(range(3),repeat=4))
    assert keys=={t for t in all_keys if t<=tuple(2-j for j in t)}
    assert keys|{tuple(2-j for j in t) for t in keys}==all_keys
    assert 'REGION|conjugate_classes=41/41|vertices=81/81|C=11|all_colours=PASS' in lines
    return min(slacks)

def check_zero(c):
    for q,lo,hi in c:
        if q==0:assert not lt((1,WIDTH),hi)
        else:
            assert q==3
            a,b=lo;assert WIDTH*(b-a)<=b+a

def verify(tree,accepted):
    seen=set();used=set();pending=set();counts=[0,0,0]
    def walk(c):
        assert c in tree and c not in seen;seen.add(c);op=tree[c]
        if op is None:
            counts[0]+=1;pending.update(canonical(v) for v in product(*(axis_vertices(a) for a in c)))
        elif op=='PASS':
            counts[1]+=1
            for v in product(*(axis_vertices(a) for a in c)):
                k=canonical(v);assert k in accepted;used.add(k)
        elif op=='ZERO64':
            check_zero(c);counts[2]+=1
        else:
            i,t=op;assert 0<=i<4
            for child in split(c,i,t):walk(child)
    for c in quadrants():walk(c)
    assert seen==set(tree)
    return tuple(counts)+(len(used),len(pending-used))

def main():
    old=read(sys.argv[1],CRITICAL_HASH);fresh=read(sys.argv[2],ZERO_HASH)
    sl=audit(fresh)
    tree,arcs,_=seed(256)
    assert [x for x in old if x.startswith('CELL|')]==['CELL|half_angle_radius=1/256|arcs=%s'%arcs]
    oldkeys={x.split('|')[1].split('=')[1] for x in old if x.startswith('TRANSPORT|') and x.endswith('|PASS')}
    assert oldkeys=={''.join(map(str,t)) for t in product(range(3),repeat=4)}
    accepted={canonical(v) for v in product(*arcs)}
    for qs in product((0,3),repeat=4):
        c=tuple((q,(0,1),(1,1)) for q in qs);assert tree[c] is None
        for i,q in enumerate(qs):
            t=(1,WIDTH) if q==0 else (WIDTH-1,WIDTH+1)
            tree[c]=(i,t);left,right=split(c,i,t);tree[left]=None;tree[right]=None
            c=left if q==0 else right
        tree[c]='ZERO64'
    result=verify(tree,accepted);assert result[:4]==(311,1,16,81)
    # 2 atan(1/64) >= 128/4097 > 1/33.
    assert 128*33>4097
    print('ZERO64|representatives=41|vertices=81|min_slack=%d|angular_cube_radius=1/33|PASS'%sl)
    print('COVER|pending=%d|critical_vertex_leaf=%d|zero64_containment_leaves=%d|critical_keys=%d|pending_vertex_keys=%d|PASS'%result)
    bad=tree.copy();root=tuple((0,(0,1),(1,1)) for _ in range(4));bad[root]='ZERO64'
    try:verify(bad,accepted)
    except AssertionError:pass
    else:raise AssertionError('oversized zero cell accepted')
    missing=[x for x in fresh if not x.startswith('VERTEX|ids=1111|')]
    try:audit(missing)
    except AssertionError:pass
    else:raise AssertionError('missing representative accepted')
    print('CONTROL|oversized_leaf=REJECT|missing_representative=REJECT|global_PSD=OPEN')
if __name__=='__main__':main()
