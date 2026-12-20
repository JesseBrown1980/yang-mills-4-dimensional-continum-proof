"""Exact cover geometry for a third momentum location, not a new PSD replay."""
from itertools import product
import sys
from ym4_cover_known_vertices import read, audit_zero, inside, known, CRITICAL_HASH, ZERO_HASHES
from ym4_harmonic_cover_seed import seed, split, quadrants, axis_vertices, lt
from ym4_harmonic_cover import canonical
PI_HASH='0cb617a91ff6e84ba11a0eb2e9e166abb2238e9b7a30064f3530463b5e056330'
WIDTH=32

def audit_pi(lines):
    a=WIDTH*WIDTH-1;b=2*WIDTH;d=WIDTH*WIDTH+1
    arc=((a,-b,d),(d,0,a),(a,b,d))
    arcs=[tuple((-x,-y,z) for x,y,z in arc)]+[arc]*3
    header='CELL|pi000_symmetric_half_angle_radius=1/%d|arcs=%s'%(WIDTH,arcs)
    assert [s for s in lines if s.startswith('CELL|')]==[header]
    # Reuse the existing exact symmetric receipt audit after verifying rotation.
    adapted=[('CELL|zero_symmetric_half_angle_radius=1/%d|arc=%s'%(WIDTH,arc)) if s==header else s for s in lines]
    audit_zero(adapted,WIDTH)
    return arcs

ALLPI_HASH='a5e5413067ee6aa9b3d60fcade4cc8ad641ad54f54bbf81366d4351a92b5e6d0'

def audit_allpi(lines):
    width=64
    a=width*width-1;b=2*width;d=width*width+1
    arc=((a,-b,d),(d,0,a),(a,b,d))
    arcs=[tuple((-x,-y,z) for x,y,z in arc)]*4
    header='CELL|allpi_symmetric_half_angle_radius=1/%d|arcs=%s'%(width,arcs)
    assert [s for s in lines if s.startswith('CELL|')]==[header]
    adapted=[('CELL|zero_symmetric_half_angle_radius=1/%d|arc=%s'%(width,arc)) if s==header else s for s in lines]
    audit_zero(adapted,width)
    return arcs

def main():
    old=read(sys.argv[1],CRITICAL_HASH);fresh=read(sys.argv[2],ZERO_HASHES[32]);pi=read(sys.argv[3],PI_HASH)
    pi_arcs=audit_pi(pi)
    tree,critical,_=seed(256)
    assert [s for s in old if s.startswith('CELL|')]==['CELL|half_angle_radius=1/256|arcs=%s'%critical]
    assert {s.split('|')[1].split('=')[1] for s in old if s.startswith('TRANSPORT|') and s.endswith('|PASS')}=={''.join(map(str,v)) for v in product(range(3),repeat=4)}
    zero=audit_zero(fresh,32);regions=(critical,zero,pi_arcs,audit_allpi(read(sys.argv[4],ALLPI_HASH)))
    for tag,width in [('ZERO',32),('PI',WIDTH)]:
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
        if op in (None,'PASS','ZERO','PI'):
            vertices=list(product(*(axis_vertices(a) for a in c)))
            if op=='PASS':assert all(inside(v,critical) for v in vertices);counts[0]+=1
            elif op=='ZERO':assert all(inside(v,zero) for v in vertices);counts[1]+=1
            elif op=='PI':assert all(inside(v,pi_arcs) for v in vertices);counts[2]+=1
            elif all(known(v,regions) for v in vertices):counts[3]+=1
            else:counts[4]+=1;pending.update(canonical(v) for v in vertices)
        else:
            i,t=op
            for child in split(c,i,t):walk(child)
    for c in quadrants():walk(c)
    assert seen==set(tree)
    remaining={v for v in pending if not known(v,regions)}
    print('COVER|critical=%d|zero=%d|pi_polygon=%d|new_contained=%d|pending=%d|pending_keys=%d|PASS'%(tuple(counts)+(len(remaining),)))
    assert not inside(((1,0,1),)*4,pi_arcs)
    assert not inside(((-2,0,1),(1,0,1),(1,0,1),(1,0,1)),pi_arcs)
    assert 2*WIDTH*(WIDTH//2+1)>WIDTH*WIDTH+1
    print('CONTROL|remote_and_outer_pi_points=REJECT|allpi_radius=1/33|global_PSD=OPEN')
if __name__=='__main__':main()
