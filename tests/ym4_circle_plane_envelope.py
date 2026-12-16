"""Exact local Hermitian block domination and a necessary-budget negative control."""
from collections import defaultdict
from itertools import permutations
from pathlib import Path
import hashlib, sys
from ym4_circle_gram_lift import rows, matrices, cmul, N

def det(a):
    n=len(a);re=im=0
    for p in permutations(range(n)):
        s=(-1 if sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))%2 else 1,0)
        for i,j in enumerate(p):s=cmul(s,a[i][j])
        re+=s[0];im+=s[1]
    assert im==0
    return re

def main():
    # M=-i A* K A, with K strictly upper triangular +1, lower -1.
    for sign in (-1,1):
        a=[[(5,0) if i==j else (0,sign*(2 if i<j else -2)) for j in range(4)] for i in range(4)]
        minors=[det([row[:k] for row in a[:k]]) for k in range(1,5)]
        assert minors==[5,21,65,41]
        print('PLANE|sign=%d|leading_minors=%s|positive=PASS'%(sign,minors))
    # Diagonal budget check at zero momentum: use the real unit-vector trials.
    # A rows and C rows carry the same DEN factor, which cancels.
    raw=Path(sys.argv[1]).read_bytes()
    assert hashlib.sha256(raw).hexdigest()=='11b5425014b09fada7545a0868f11b24aec7f74eb57d279ffe771a006cc52fc3'
    w=list(map(int,raw.decode().split()));assert len(w)==N
    h=[0]*N;g=[0]*N;hw=gw=0
    def folded(r):
        a=defaultdict(int)
        for j,x in r.items():a[j%N]+=x
        return a
    for plane,blocks,signed in rows():
        _,curls=matrices(signed)
        for r in curls:
            a=folded(r)
            hw+=sum(w[j]*x for j,x in a.items())**2
            for j,x in a.items():h[j]+=x*x
        for four in signed:
            for r in four:
                a=folded(r)
                gw+=sum(w[j]*x for j,x in a.items())**2
                for j,x in a.items():g[j]+=x*x
    assert all(x>0 for x in h)
    j=0
    for k in range(1,N):
        if g[k]*h[j]>g[j]*h[k]:j=k
    print('ZERO_DIAG|coordinate=%d|majorant_numerator=%d|reference_denominator=%d|budget_C11=%s'%(j,5*g[j],2*h[j],'PASS' if 5*g[j]<=22*h[j] else 'REJECT'))
    assert all(5*g[k]<=22*h[k] for k in range(N))
    assert hw>0 and 5*gw>22*hw
    print('ZERO_TRIAL|majorant_numerator=%d|reference_denominator=%d|budget_C11=REJECT'%(5*gw,2*hw))
    print('SCOPE|global_plane_sign_domination|simple_sum_budget_rejected|target_C11_OPEN')
if __name__=='__main__':main()
