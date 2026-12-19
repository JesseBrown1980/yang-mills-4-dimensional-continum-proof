#!/usr/bin/env python3
"""Integer comparison of the filter error to H. The grid feasibility hypothesis is separate."""
import pathlib
import sys
from collections import defaultdict
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from curl import base_lift,positive,S,N,v

def add_gram(A,vec,m):
    for i,x in vec.items():
        for j,y in vec.items():A[i][j]+=m*x*y

def compute():
    H=[[0]*N for _ in range(N)]
    M=[[0]*N for _ in range(N)]
    row=v.row_builder()
    pairs=0
    for i,j in v.PLANES:
        for x in v.LOC:
            p=row(x,i),row(v.add(x,v.unit(i)),j),row(v.add(x,v.unit(j)),i),row(x,j)
            z=sorted({d for a in p for d,k in a})
            assert all(all(t in (0,1) and (not t or b in (i,j)) for b,t in enumerate(d)) for d in z)
            for d in z:
                # Sum Hamming distance over all other offsets. Each unordered pair
                # contributes once to each endpoint's diagonal Gram term.
                m=sum(sum(a!=b for a,b in zip(d,f)) for f in z)
                pairs+=m
                c=defaultdict(int)
                for a,s in zip(p,v.SIGNS):
                    e={k:s*y for (t,k),y in a.items() if t==d}
                    add_gram(M,e,3*m)
                    for k,y in e.items():c[k]+=y
                add_gram(H,c,m)
    assert pairs>0
    return H,M,pairs

def main():
    A=base_lift()
    H,M,pairs=compute()
    # A is the 388-dimensional lift scaled by S, with source rows divided by v.DEN.
    # On a lifted vector, A/S equals the retained H divided by v.DEN^2.
    for num,den,K in [(1051,100,3418),(11,1,3540)]:
        scale=K*den*v.DEN**2
        B=[[z*scale for z in a] for a in A]
        for i in range(N):
            for j in range(N):B[i][j]-=S*(num*H[i][j]+den*M[i][j])
        # Same exact residual test with an larger reserve for the higher integer scale.
        worst=positive(B,1<<134)
        print('FILTER|C=%d/%d|constant=%d|weighted_ordered_pairs=%d|residual=%d|PASS'%(num,den,K,pairs,worst))
    for num,den,K,g in [(1051,100,3418,187),(106,10,3540,211),(109,10,3540,421)]:
        assert 5*K*den < (11*den-num)*g*g
        print('CONDITIONAL|regular_grid_per_axis=%d|input_C=%d/%d|degree_per_kept_axis=%d|output_C<11'%(g,num,den,g-2))
    print('SCOPE|filter_constants_proved|dense_grid_premise_open')
if __name__=='__main__':main()
