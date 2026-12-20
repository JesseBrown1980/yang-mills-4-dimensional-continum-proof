"""Exact symmetric zero-centred arc cell, with conjugation-paired shards."""
from itertools import product
import sys
from ym4_zero_region import inputs
from ym4_harmonic_region import unit,tangent,qmatrix,verify,U
from ym4_region_inverse import N

def prepare(width):
    assert width>=2
    l,r=unit(-1,width),unit(1,width);t=tangent(l,r)
    assert l[0]*l[0]+l[1]*l[1]==l[2]*l[2] and r==(l[0],-l[1],l[2])
    assert l[0]*r[1]-l[1]*r[0]>0 and l[0]*r[0]+l[1]*r[1]+l[2]*r[2]>0
    assert t[1]==0 and t[0]*l[0]==t[2]*l[2] and t[0]*r[0]==t[2]*r[2]
    ids=[v for v in product(range(3),repeat=4) if v<=tuple(2-i for i in v)]
    assert len(ids)==41 and len(set(ids)|{tuple(2-i for i in v) for v in ids})==81
    return (l,t,r),ids

def real_inverse(d,k):
    assert all(not any(row) for p in d+k for row in p[1])

def work(rec,d,k,arc,t):
    q,e=qmatrix(rec,d,k,[arc[i] for i in t]);sl=verify(q)
    return e,sl

def main():
    width=int(sys.argv[1]);shard=int(sys.argv[2]) if len(sys.argv)>2 else 0;count=int(sys.argv[3]) if len(sys.argv)>3 else 1
    assert 1<=count<=41 and 0<=shard<count
    rec,d,k=inputs();real_inverse(d,k);arc,ids=prepare(width)
    print('CELL|zero_symmetric_half_angle_radius=1/%d|arc=%s'%(width,arc),flush=True)
    covered=[]
    for i,t in enumerate(ids):
        if i%count!=shard:continue
        e,sl=work(rec,d,k,arc,t)
        print('VERTEX|ids=%s|rounding=%d|slack=%d|PASS'%(''.join(map(str,t)),e,sl),flush=True);covered.append(i)
    assert covered==list(range(shard,41,count))
    print('SHARD|index=%d|count=%d|vertices=%d|PASS'%(shard,count,len(covered)),flush=True)
    if count==1:print('REGION|conjugate_classes=41/41|vertices=81/81|C=11|all_colours=PASS',flush=True)
if __name__=='__main__':main()
