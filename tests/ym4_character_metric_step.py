"""Exact two-direction affine least-squares correction controls.
Production character geometry, sparse synthetic residuals only.
"""
from collections import defaultdict
from itertools import product
from ym4_character_fold import geometry,fold,adjoint_entry


def dot(a,b):return sum(v*b.get(k,0) for k,v in a.items())

def main():
    keys,P,labels,_,_=geometry()
    groups=defaultdict(list)
    for a,c in enumerate(labels):groups[c].append(a)
    groups={c:sorted(a,key=lambda i:(len(P[i]),i)) for c,a in groups.items()}
    checks=0;cross=0;best=0;worst=1000000
    for mask in product(range(2),repeat=4):
        for sign in (1,-1):
            aa=groups[(0,)*4];bb=groups[mask]
            # Two distinct permitted transpose-paired directions.
            a,b=aa[0],bb[1];assert a!=b
            e=[(a,b,1),(b,a,sign)];u=fold(P,keys,e);assert u
            A=dot(u,u);chosen=None
            for c in aa[:8]:
                for d in bb[:8]:
                    if c==d or {a,b}=={c,d}:continue
                    ee=[(c,d,1),(d,c,sign)];v=fold(P,keys,ee)
                    B,C=dot(u,v),dot(v,v);det=A*C-B*B
                    if det>0:
                        chosen=(ee,v,B,C,det);break
                if chosen is not None:break
            assert chosen is not None
            ee,v,B,C,det=chosen
            # Mix the independent directions to test a genuinely coupled metric.
            # If the cross term would vanish, use a coefficient of two instead.
            mix=1 if A+B else 2
            D=[e,ee+[(i,j,mix*w) for i,j,w in e]]
            v=fold(P,keys,D[1]);B,C=dot(u,v),dot(v,v);det=A*C-B*B
            assert B!=0 and det>0
            # Build a compatible synthetic residual from a nontrivial mixture.
            r={k:3*u.get(k,0)-2*v.get(k,0) for k in u.keys()|v.keys()}
            p,q=dot(u,r),dot(v,r)
            assert p==sum(w*adjoint_entry(P,keys,i,j,r) for i,j,w in D[0])
            assert q==sum(w*adjoint_entry(P,keys,i,j,r) for i,j,w in D[1])
            x,y=C*p-B*q,A*q-B*p
            assert A*x+B*y==det*p and B*x+C*y==det*q
            assert x==3*det and y==-2*det
            old=dot(r,r);assert old>0
            res={k:det*r.get(k,0)-x*u.get(k,0)-y*v.get(k,0) for k in r.keys()|u.keys()|v.keys()}
            assert not any(res.values())
            # A single-direction best correction cannot remove both modes.
            single=A*old-p*p;assert single>0
            reduction=1000000*p*p//(A*old)
            best=max(best,reduction);worst=min(worst,reduction)
            cross+=int(B!=0);checks+=1
    assert checks==32
    print('METRIC|masks=16|parities=2|exact_two_direction_solves=%d|coupled=%d|single_step_min_micro=%d|single_step_max_micro=%d|PASS'%(checks,cross,worst,best))
    print('SCOPE|synthetic_affine_subspace_controls_only|production_PSD_OPEN')
if __name__=='__main__':main()
