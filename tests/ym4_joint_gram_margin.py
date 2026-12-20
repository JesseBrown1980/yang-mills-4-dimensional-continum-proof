"""Exact sufficient PSD acceptance after joint affine correction.
The factor-based controls are synthetic, not a production harmonic certificate.
"""
from collections import defaultdict
from ym4_joint_gram_affine import SCALE, group, put
from ym4_gram_redistribution import E, N, DEN, rows, matrices, sub
from ym4_circle_gram_lift import packed


def geometry():
    # Preserve the source plane ordering and local block coordinates.
    local=[group(bs) for _,bs,_ in rows()]
    common=group(E)
    combined={d:[(p,ij) for p,g in enumerate(local+[common]) for ij in g.get(d,[])] for d in common}
    return local,common,combined


def gram(factors,slack,n):
    """Sparse integer complex row factors; Gram entries in a common scale.
    Each factor row is (real sparse dictionary, imaginary sparse dictionary).
    """
    a={};b={}
    assert len(slack)==n and all(v>=0 for v in slack)
    for i,v in enumerate(slack):put(a,(i,i),v)
    for x,y in factors:
        keys=set(x)|set(y)
        assert all(0<=i<n for i in keys)
        for i in keys:
            r=x.get(i,0);s=y.get(i,0)
            for j in keys:
                u=x.get(j,0);v=y.get(j,0)
                put(a,(i,j),r*u+s*v);put(b,(i,j),r*v-s*u)
    return a,b


def fold_part(mat,slots,n):
    out={}
    for bi,bj in slots:
        for (i,j),v in mat.get((bi,bj),{}).items():put(out,(i,j),v)
    return out


def blockify(a,n):
    out=defaultdict(dict)
    for (i,j),v in a.items():put(out[i//n,j//n],(i%n,j%n),v)
    return out


def targets(re,im,geo,n):
    local,common,combined=geo
    h={};b=[]
    for d,slots in combined.items():
        t={}
        for p,ij in slots:
            for xy,v in re[p].get(ij,{}).items():put(t,xy,v)
        h[d]=t
    for p,g in enumerate(local):b.append({d:fold_part(im[p],s,n) for d,s in g.items()})
    return h,b


def source_targets(den,geo):
    """Production target at denominator den^2; den must be multiple of DEN."""
    assert den>0 and den%DEN==0
    f=(den//DEN)*(den//DEN);re=[];im=[]
    for _,bs,signed in rows():
        a,b=matrices(signed)[0]
        re.append(blockify({(i,j):11*f*v for i,j,v in packed(a,4*N)},N))
        im.append(blockify({(i,j):-f*v for i,j,v in packed(b,4*N)},N))
    re.append({});im.append({})
    return targets(re,im,geo,N)


def margin(slack,weight,dr,di):
    # Certify diag(weight) (SCALE diag(slack)+Delta) diag(weight) >= 0.
    n=len(slack);assert len(weight)==n and min(weight)>0
    reserve=[SCALE*v*weight[i] for i,v in enumerate(slack)]
    for (i,j),v in dr.items():
        assert dr.get((j,i),0)==v
        reserve[i]+=(v if i==j else -abs(v))*weight[j]
    for (i,j),v in di.items():
        assert i!=j and di.get((j,i),0)==-v
        reserve[i]-=abs(v)*weight[j]
    return min(reserve)


def certify(factors,slacks,weights,target,geo,n):
    local,common,combined=geo;dims=[4*n]*6+[len(E)*n]
    assert len(factors)==len(slacks)==len(weights)==len(dims)
    re=[];im=[]
    for f,s,m in zip(factors,slacks,dims):
        a,b=gram(f,s,m);re.append(blockify(a,n));im.append(blockify(b,n))
    assert not im[-1] or not any(im[-1].values())
    h,b=target;assert set(h)==set(common) and len(b)==6
    assert all(set(t)==set(g) for t,g in zip(b,local))
    cr=[{} for _ in dims];ci=[{} for _ in dims]
    current=targets(re,im,geo,n)
    def correction(t,old,slots,dest,parts):
        m=len(slots);assert SCALE%m==0
        delta=t.copy()
        for xy,v in old.items():put(delta,xy,-v)
        delta={xy:v*(SCALE//m) for xy,v in delta.items()}
        # Independently reconstruct the corrected fold from original slots.
        total={}
        for p,(bi,bj) in slots:
            out={xy:SCALE*v for xy,v in parts[p].get((bi,bj),{}).items()}
            for (i,j),v in delta.items():
                put(dest[p],(bi*n+i,bj*n+j),v);put(out,(i,j),v)
            for xy,v in out.items():put(total,xy,v)
        assert total=={xy:SCALE*v for xy,v in t.items()}
    for d,slots in combined.items():correction(h[d],current[0][d],slots,cr,re)
    for p,g in enumerate(local):
        for d,slots in g.items():correction(b[p][d],current[1][p][d],[(p,s) for s in slots],ci,im)
    margins=[margin(s,w,a,b) for s,w,a,b in zip(slacks,weights,cr,ci)]
    return margins,sum(map(len,cr)),sum(map(len,ci))


def accept_production(factors,slacks,weights,den):
    """Return certified nonnegative margins, or reject this sufficient rule."""
    geo=geometry()
    margins,rc,ic=certify(factors,slacks,weights,source_targets(den,geo),geo,N)
    assert min(margins)>=0
    return margins,rc,ic


def controls():
    geo=geometry();dims=[4*N]*6+[len(E)*N]
    # A weighted diagonal residual can be positive even when the ordinary
    # diagonal dominance test fails. Exact 2x2 residual [[1,2],[2,5]].
    a={(0,0):1-SCALE,(1,1):5-SCALE,(0,1):2,(1,0):2}
    assert margin([1,1],[1,1],a,{})<0
    assert margin([1,1],[2,1],a,{})==0
    print('WEIGHTED|ordinary=REJECT|weighted_PSD=PASS')
    # Full production dimensions and offset topology, synthetic target.
    factors=[[({0:3,N+1:-2},{2:1,N+3:4})] for _ in range(6)]+[[({0:2,N+1:3},{})]]
    slacks=[[100]*n for n in dims];weights=[[1]*n for n in dims]
    mats=[gram(f,s,n) for f,s,n in zip(factors,slacks,dims)]
    h,b=targets([blockify(a,N) for a,_ in mats],[blockify(z,N) for _,z in mats],geo,N)
    # Change both a skew target and an off-support real target by small integers.
    d=next(k for k in h if sum(abs(x) for x in k)>2)
    nd=tuple(-x for x in d);put(h[d],(0,1),7);put(h[nd],(1,0),7)
    zero=(0,)*4;put(b[0][zero],(0,1),3);put(b[0][zero],(1,0),-3)
    margins,rc,ic=certify(factors,slacks,weights,(h,b),geo,N)
    assert min(margins)>0 and rc>0 and ic>0
    print('SYNTHETIC|dimensions=%s|offsets=63|real_corrections=%d|imag_corrections=%d|minimum_margin=%d|seven_PSD=PASS'%(dims,rc,ic,min(margins)))
    # Same factors, corrupted target. Rejection is of this sufficient margin
    # rule, not a claim of infeasibility of the target.
    put(h[zero],(0,0),-1000000)
    bad,_,_=certify(factors,slacks,weights,(h,b),geo,N);assert min(bad)<0
    print('CONTROL|large_budget_corruption=REJECT|production_PSD=OPEN')
    # Independently rebuild production source targets, including zero offsets.
    h,b=source_targets(DEN,geo)
    assert len(h)==63 and sum(map(len,h.values()))==383056
    assert sum(len(v) for p in b for v in p.values())==640000
    print('SOURCE|reference_keys=383056|magnetic_keys=640000|offsets=63|PASS')
    print('SCOPE|factor_margin_acceptance_rule_only|global_C11_OPEN')
if __name__=='__main__':controls()
