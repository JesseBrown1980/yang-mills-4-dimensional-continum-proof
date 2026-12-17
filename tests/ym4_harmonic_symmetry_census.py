"""Exact source-row reflection census and cyclic-anchor defect identity.
The cyclic average is a different magnetic form; no physical C11 promotion.
"""
from itertools import product,permutations
from collections import defaultdict,Counter
from ym4_circle_gram_lift import rows,matrices,N,LOC,PLANES,basis,block,local,add,sub,unit,inc
from ym4_harmonic_grid32_counter import tree
from ym4_gram_redistribution import E
Z=(0,)*4
B=basis(); T=tree(); piv={}
for (x,i),r in B.items():
    if len(r)==1 and next(iter(r.values()))==1:
        j=next(iter(r));piv[j]=(x,i)
assert len(piv)==N

def reflect(x,s):return tuple(a*b for a,b in zip(s,x))
def link(x,i,s):return reflect(add(x,unit(i)) if s[i]<0 else x,s),i

def action(s):
    out=[]
    for j in range(N):
        x,i=piv[j];y,_=link(x,i,s);X=block(y)
        assert X==Z or (s[i]<0 and X==tuple(-v for v in unit(i)))
        out.append((X,{k:s[i]*v for k,v in B.get((local(y),i),{}).items()}))
    # Validate all chart rows, including tree zeros and dependent face entries.
    for x in LOC:
        for i in range(4):
            a=defaultdict(int)
            for j,c in B.get((x,i),{}).items():
                Y,r=out[j]
                for k,v in r.items():inc(a,(Y,k),c*v)
            y,_=link(x,i,s)
            assert dict(a)=={(block(y),k):s[i]*v for k,v in B.get((local(y),i),{}).items()}
    # Laurent action composed twice is the identity, with z -> z^s.
    for j,(X,r) in enumerate(out):
        a=defaultdict(int)
        for k,v in r.items():
            Y,t=out[k]
            for l,c in t.items():inc(a,(add(reflect(X,s),Y),l),v*c)
        assert dict(a)=={(Z,j):1}
    return out

def pull(r,bs,s,A):
    out=defaultdict(int)
    for j,v in r.items():
        X=reflect(bs[j//N],s);Y,t=A[j%N]
        for k,c in t.items():inc(out,(add(X,Y),k),v*c)
    return dict(out)

def original(r,bs):return {(bs[j//N],j%N):v for j,v in r.items()}

def normalize_rows(rs):
    keys=[x for r in rs for x,j in r]
    if not keys:return tuple(() for _ in rs)
    a=min(keys);u=tuple(tuple(sorted((sub(x,a),j,v) for (x,j),v in r.items())) for r in rs)
    v=tuple(tuple((x,j,-t) for x,j,t in r) for r in u)
    return min(u,v)

def cyclic(rs):
    keys=[x for r in rs for x,j in r]
    if not keys:return ((),)*4
    a=min(keys);u=tuple(tuple(sorted((sub(x,a),j,v) for (x,j),v in r.items())) for r in rs)
    v=tuple(tuple((x,j,-t) for x,j,t in r) for r in u)
    return min(t[k:]+t[:k] for t in (u,v) for k in range(4))
def real_eval(r,w):return sum(v*w[j] for (x,j),v in r.items())
def skew_eval(a,u,v):
    p=[real_eval(r,u) for r in a];q=[real_eval(r,v) for r in a]
    return sum(p[i]*q[j]-p[j]*q[i] for i in range(4) for j in range(i+1,4))

def main():
    signs=list(product((1,-1),repeat=4));data=list(rows());stabilizers=[]
    # Signed permutations acting directly on the chosen rooted tree, not gauge-refixed.
    for p in permutations(range(4)):
        for s in signs:
            def pt(x):
                a=[0]*4
                for i in range(4):a[p[i]]=s[i]*x[i]
                return tuple(a)
            tt={(pt(add(x,unit(i)) if s[i]<0 else x),p[i]) for x,i in T}
            if tt==T:stabilizers.append((p,s))
    assert len(stabilizers)==16 and all(p==tuple(range(4)) for p,s in stabilizers)
    print('TREE|signed_permutations=384|direct_stabilizer=16|axis_permutations_nonidentity=23|PASS',flush=True)
    u=[(j*17)%23-11 for j in range(N)];v=[(j*j*7)%19-9 for j in range(N)]
    cached=[]
    for p,bs,rs in data:
        _,curls=matrices(rs)
        orig=[[original(r,bs) for r in a] for a in rs]
        cached.append((p,bs,rs,curls,orig,Counter(normalize_rows([original(r,bs)]) for r in curls),Counter(cyclic(a) for a in orig),Counter(normalize_rows(a) for a in orig),sum(skew_eval(a,u,v) for a in orig)))
    htotal=0;transverse=0;cytotal=0;reject=0;full=0
    for s in signs:
        A=action(s);h=0;exact=0;cy=0;bad=0
        for p,bs,rs,curls,orig,a,cyc,anch,x in cached:
            b=Counter(normalize_rows([pull(r,bs,s,A)]) for r in curls)
            assert a==b;h+=1
            trans=[[pull(r,bs,s,A) for r in a] for a in rs]
            # Both signs of a magnetic plane may be exchanged; reverse row order
            # when the spatial plane orientation reverses.
            orient=s[p[0]]*s[p[1]]
            assert cyc==Counter(cyclic(a if orient==1 else a[::-1]) for a in trans)
            cy+=1
            if s[p[0]]==s[p[1]]==1:
                assert anch==Counter(normalize_rows(a) for a in trans)
                exact+=1
            else:
                y=sum(skew_eval(a,u,v) for a in trans)
                # Reject both possible sign choices, not just expected orientation.
                assert y!=x and y!=-x
                bad+=1
                print('ANCHOR_REJECT|signs=%s|plane=%d%d|original=%d|pulled=%d|both_signs=REJECT'%(s,p[0],p[1],x,y),flush=True)
        htotal+=h;transverse+=exact;cytotal+=cy;reject+=bad;full+=int(exact==6)
        print('REFLECTION|signs=%s|chart_rows=324|involution=240|curl_planes=%d|anchored_planes=%d|cyclic_planes=%d|rejected=%d|PASS'%(s,h,exact,cy,bad),flush=True)
    assert (htotal,transverse,cytotal,reject,full)==(96,24,96,72,1)
    # Four cyclic re-rootings: K_ij=sign(j-i). Verify exact 4*(K-Kavg)
    # = a 1^T - 1 a^T with a=(3,1,-1,-3).
    K=[[int(j>i)-int(j<i) for j in range(4)] for i in range(4)];a=[3,1,-1,-3]
    for i,j in product(range(4),repeat=2):
        assert 4*K[i][j]-sum(K[(i+k)%4][(j+k)%4] for k in range(4))==a[i]-a[j]
    offsets={sub(y,x) for x in E for y in E}
    orbits={frozenset(reflect(d,s) for s in signs) for d in offsets};conj={frozenset((d,reflect(d,(-1,)*4))) for d in offsets}
    closure=set().union(*orbits);stabilizer=sum({reflect(d,s) for d in offsets}==offsets for s in signs)
    physical={d for d in offsets if sum(map(abs,d))<=2}
    assert len(physical)==33 and all({reflect(d,s) for d in physical}==physical for s in signs)
    assert len(offsets)==63 and len(orbits)==16 and len(conj)==32 and len(closure)==81 and stabilizer==2
    print('CENSUS|curl=96/96|anchored=24/96|both_signs_rejected=72|full_anchored_reflections=1/16|cyclic=96/96|PASS')
    print('DEFECT|four_times_K_minus_cyclic_average=a_oneT_minus_one_aT|a=3,1,-1,-3|16_entries=PASS')
    print('OFFSETS|total=63|reflection_orbits_in_closure=16|conjugation_orbits=32|reflection_closure=81|support_stabilizer=2/16|physical_33_closed=PASS')
    print('SCOPE|original_joint_symmetry_reduction_NOT_ESTABLISHED|cyclic_defect_budget_OPEN|global_C11_OPEN')
if __name__=='__main__':main()
