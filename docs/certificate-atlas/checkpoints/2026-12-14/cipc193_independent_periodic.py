#!/usr/bin/env python3
"""Independent full torus plaquette census with Boolean link membership.
Integer only. No Gibbs integration."""
from itertools import product, combinations
from collections import Counter

def run(r):
    L=2*(2*r+3); N=L**4
    # Shift centered cube to [1,2r+1] to avoid any wrap at inner/outer cut.
    # Positive interior link needs both vertices in the cube.
    stride=[L**3,L**2,L,1]
    def nextsite(i,mu):
        s=stride[mu];return i+s if i//s%L!=L-1 else i-(L-1)*s
    def membership(lo,hi):
        flag=bytearray(4*N)
        for x in product(range(lo,hi+1),repeat=4):
            i=sum(a*b for a,b in zip(x,stride))
            for mu in range(4):
                if x[mu]<hi:flag[4*i+mu]=1
        return flag
    T=membership(1,2*r+1);W=membership(0,2*r+2)
    R=bytearray(4*N); C=0
    planes=list(combinations(range(4),2))
    for s in range(N):
        for i,j in planes:
            p=(4*s+i,4*nextsite(s,i)+j,4*nextsite(s,j)+i,4*s+j)
            a=T[p[0]]+T[p[1]]+T[p[2]]+T[p[3]]
            c=W[p[0]]+W[p[1]]+W[p[2]]+W[p[3]]
            if 0<a<4:
                for e in p:
                    if not T[e]:R[e]=1
            if 0<c<4:C+=1
    H=Counter()
    for s in range(N):
        for i,j in planes:
            m=R[4*s+i]+R[4*nextsite(s,i)+j]+R[4*nextsite(s,j)+i]+R[4*s+j]
            H[m]+=1
    expected={1:(648,1656,2400,288),2:(3400,7320,7056,1920),3:(9800,19320,15552,6048),4:(21384,39960,29040,13824)}
    out=(sum(R),sum(H[k] for k in (1,2,3)),C,H[4])
    if out!=expected[r] or sum(H.values())!=6*N:raise ValueError((r,out,H))
    print(f'CIPC193_INDEPENDENT|r={r}|L={L}|plaquettes={6*N}|shell={out[0]}|mixed_shell={out[1]}|mixed_outer={out[2]}|pure_shell={out[3]}|PASS',flush=True)
for r in range(1,5):run(r)
