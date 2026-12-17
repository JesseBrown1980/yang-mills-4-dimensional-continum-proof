"""Exact covariance of all four anchored magnetic variants and Walsh decomposition."""
from itertools import product
from collections import Counter
from ym4_harmonic_symmetry_census import action,pull,original,normalize_rows,rows,N
BITS=((0,0),(1,0),(1,1),(0,1))
CHARS=tuple(product(range(2),repeat=2))
K=lambda i,j:int(j>i)-int(j<i)
def walsh(c,k):return (-1 if sum(a*b for a,b in zip(c,BITS[k]))%2 else 1)
def main():
    Ks=[[[K((i-k)%4,(j-k)%4) for j in range(4)] for i in range(4)] for k in range(4)]
    Q=[[[sum(walsh(c,k)*Ks[k][i][j] for k in range(4)) for j in range(4)] for i in range(4)] for c in CHARS]
    for k,i,j in product(range(4),repeat=3):assert sum(walsh(c,k)*q[i][j] for c,q in zip(CHARS,Q))==4*Ks[k][i][j]
    for c,q in zip(CHARS,Q):
        assert all(q[i][j]==-q[j][i] for i,j in product(range(4),repeat=2))
        if c!=(0,0):
            a=[sum(r) for r in q];assert all(v%4==0 for v in a);a=[v//4 for v in a]
            assert sum(a)==0 and all(q[i][j]==a[i]-a[j] for i,j in product(range(4),repeat=2))
            print('WALSH_DEFECT|character=%s|a=%s|norm_squared=%d|PASS'%(c,a,sum(v*v for v in a)),flush=True)
    data=[]
    for plane,bs,rs in rows():
        orig=[[original(r,bs) for r in a] for a in rs]
        refs=[Counter(normalize_rows(a[k:]+a[:k]) for a in orig) for k in range(4)]
        assert len({tuple(sorted(c.items())) for c in refs})==4
        data.append((plane,bs,rs,refs))
    total=0;mapping={}
    for s in product((1,-1),repeat=4):
        A=action(s)
        for (m,n),bs,rs,refs in data:
            orient=s[m]*s[n];trans=[[pull(r,bs,s,A) for r in a] for a in rs]
            perm=[]
            for k in range(4):
                seq=[a[k:]+a[:k] for a in trans]
                if orient<0:seq=[a[::-1] for a in seq]
                got=Counter(normalize_rows(a) for a in seq)
                matches=[j for j,r in enumerate(refs) if r==got];assert len(matches)==1
                perm.append(matches[0]);total+=1
            expected=[BITS.index((u^int(s[m]<0),v^int(s[n]<0))) for u,v in BITS]
            assert perm==expected,(s,m,n,perm,expected)
            mapping[(s[m],s[n])]=tuple(perm)
    assert total==384
    print('ANCHOR_FAMILY|reflections=16|planes=6|anchors=4|exact_multiset_identities=%d|PASS'%total)
    for s,p in sorted(mapping.items()):print('ANCHOR_PERMUTATION|signs=%s|permutation=%s|PASS'%(s,p))
    for c in CHARS:
        print('COVARIANCE|walsh=%s|orientation_adjusted_character=%s|PASS'%(c,(c[0]^1,c[1]^1)))
    print('SCOPE|all_anchor_covariance_only|joint_C11_OPEN')
if __name__=='__main__':main()
