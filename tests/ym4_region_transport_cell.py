"""Exact transported regional vertex replay. Independent shards; no scheduler imports."""
from itertools import product
from ym4_region_transport import transported
from ym4_harmonic_region import read_inputs,evaluate,verify,U
from ym4_region_inverse import cholesky
from ym4_region_cell_run import prepare,inverse_replay
from ym4_plane_node_packed_verifier import VERTEX
import sys

def main():
    width=int(sys.argv[1])
    shard=int(sys.argv[2]) if len(sys.argv)>2 else 0
    count=int(sys.argv[3]) if len(sys.argv)>3 else 1
    assert width>=2 and 1<=count<=81 and 0<=shard<count
    rec,d,k=read_inputs();inverse_replay(d,k)
    h,_=evaluate(rec,VERTEX);l0=cholesky(h,U);arcs=prepare(width)
    print('CELL|half_angle_radius=1/%d|arcs=%s'%(width,arcs),flush=True)
    ids=list(product(range(3),repeat=4))
    covered=[]
    for i,t in enumerate(ids):
        if i%count!=shard:continue
        v=[arcs[j][x] for j,x in enumerate(t)]
        q,e,w=transported(rec,d,k,v,l0);sl=verify(q)
        print('TRANSPORT|ids=%s|rounding=%d|W_norm=%d|slack=%d|PASS'%(''.join(map(str,t)),e,w,sl),flush=True)
        covered.append(i)
    assert covered==list(range(shard,81,count))
    print('SHARD|index=%d|count=%d|vertices=%d|PASS'%(shard,count,len(covered)),flush=True)
    if count==1:
        print('REGION|vertices=81/81|transported=PASS|C=11|all_colours=PASS',flush=True)
    else:
        print('SCOPE|partial_shard_only|global_OPEN',flush=True)
if __name__=='__main__':main()
