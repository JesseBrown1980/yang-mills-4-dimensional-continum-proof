#!/usr/bin/env python3
"""CIPC167: recentered exact dyadic Newton pilot and isolated BCH test."""
from hashlib import sha256
from pathlib import Path
import sys
import cipc166_recentered_full_floor as F
import cipc164_recentered_krylov as P
import cipc163_nonlinear_candidate as C
import cipc159_newton_action as N
from cipc157_stationarity import gradient,domain

X=N.X
A=N.A
S=N.S
Z=N.Z
req=N.req


def midpoint(v,tree,faces):
    return N.exact_negative_midpoint([[X.sneg(t) for t in u] for u in v],tree,faces)


def axpy(x,a,y):
    return [N.vadd(u,[X.smul(a,t) for t in w]) for u,w in zip(x,y)]


def overlap(a,b):
    return abs(a[0]-b[0])<=a[1]+b[1]


def certify_geometry(qf,faces,tree):
    ownership={}
    for i,f in enumerate(faces):
        for li in f[4]:
            req(li not in ownership and li not in tree,"disjoint crossing")
            ownership[li]=i
    req(len(ownership)==1728,"crossing census")
    max_prod=0
    for i,f in enumerate(faces):
        block,mu,b,rows,cl,inv,lam,m=f
        req({li for li in rows if li in ownership}==set(cl),"block diagonal crossing")
        bb,nv,_=X.face_row(qf,block,mu,X.LOC,X.path_of,X.sidx,X.unit)
        req((nv[0]-nv[1])*32>=31*S,"mean length")
        req(all(abs(t-u)<=b[4]+bb[4] for t,u in zip(b[:4],bb[:4])),"mean overlap")
        scale=X.sinv(nv)
        raw=[[X.smul(scale,t) for t in row] for row in inv]
        ub=[[abs(c)+r for c,r in row] for row in raw]
        rowmax=max(sum(row) for row in ub)
        colmax=max(sum(row) for row in zip(*ub))
        prod=rowmax*colmax
        max_prod=max(max_prod,prod)
        req(prod*2303*2303<=S*S*2592*2592,"raw inverse norm")
    print("CIPC167_GEOMETRY|faces=64|crossings=1728|raw_inverse_norm_le=2592/2303|mean_length_ge=31/32|max_row_col_product_num=%d|den=%d|PASS"%(max_prod,S*S),flush=True)


def determinant(h,z,w):
    out=Z
    for i,j,k,sg in ((0,1,2,1),(1,2,0,1),(2,0,1,1),
                     (0,2,1,-1),(1,0,2,-1),(2,1,0,-1)):
        t=X.smul(h[i],X.smul(z[j],w[k]))
        out=X.sadd(out,t) if sg==1 else X.ssub(out,t)
    return out


def bch_test(qf,h,tree,faces):
    # v has internal support only; the second scalar-triple term vanishes.
    crossing={li for f in faces for li in f[4]}
    v=[[(0,0) if li in tree or li in crossing else
         ((((li+7)*(c+11)*37)%29-14)*(S>>16),0)
         for c in range(3)] for li in range(N.NV)]
    _,wv=N.tangent(v,faces)
    z=N.zero()
    for i,f in enumerate(faces):
        for li in f[4]:
            z[li]=N.cross(wv[i],h[li])
    z=midpoint(z,tree,faces)
    n=N.norm_upper(z)
    req(n>0,"targeted chart direction")
    factor=max(1,(S>>7)//n)
    z=midpoint([[X.sscale(t,factor,1) for t in u] for u in z],tree,faces)
    ref=Z
    for i,f in enumerate(faces):
        for li in f[4]:
            ref=X.sadd(ref,determinant(h[li],z[li],wv[i]))
    req(ref[0]>ref[1],"nonzero targeted BCH")
    hz=N.hessian_action(qf,z,h,faces,tree)
    pz=N.hessian_action(qf,z,N.zero(),faces,tree)
    full=N.dot(v,hz)
    proxy=N.dot(v,pz)
    diff=X.ssub(full,proxy)
    req(overlap(ref,diff),"isolated BCH action")
    omission=not overlap(full,proxy)
    print("CIPC167_BCH|reference_lower=%d|difference_center=%d|difference_radius=%d|omitted_bch=%s|PASS"%
          (ref[0]-ref[1],diff[0],diff[1],"REJECTED" if omission else "INCONCLUSIVE"),flush=True)


def check_clearance(x,faces):
    # Bound the entire t*x segment, including nonlinear face corrections.
    norm=N.norm_upper(x)
    req(100*norm<S,"chart domain")
    per=[N.norm_upper([u]) for u in x]
    remainder=(9*norm*norm+S-1)//S
    extra={}
    for f in faces:
        lv=N.norm_upper([N.row_apply(f[3],x)])
        w=(6*(lv+remainder)+4)//5
        for li in f[4]:
            extra[li]=w
    worst=0
    from itertools import product
    for s in product(range(6),repeat=4):
        for i,j in X.PLANES:
            si=tuple(v+(k==i) for k,v in enumerate(s))
            sj=tuple(v+(k==j) for k,v in enumerate(s))
            ids=[4*X.sidx(s)+i,4*X.sidx(si)+j,4*X.sidx(sj)+i,4*X.sidx(s)+j]
            worst=max(worst,sum(per[li]+extra.get(li,0) for li in ids))
    req(50000*worst<=S,"directional clearance")
    print("CIPC167_CLEARANCE|plaquettes=7776|certified=7776|max_change_upper_2p40=%d|candidate_norm_upper_2p40=%d|PASS"%
          ((worst*(1<<40)+S-1)//S,N.scaled_norm(x)),flush=True)


def krylov(qf,h,tree,faces):
    x=N.zero()
    r=N.exact_negative_midpoint(h,tree,faces)
    p=r
    rr=N.dot(r,r)
    best=None
    best_upper=None
    best_step=0
    for i in range(8):
        hp=N.hessian_action(qf,p,h,faces,tree)
        den=N.dot(p,hp)
        req(rr[0]>rr[1] and den[0]>den[1],"positive signed curvature")
        alpha=((rr[0]<<X.P)//den[0],0)
        req(alpha[0]>0,"positive step")
        x=midpoint(axpy(x,alpha,p),tree,faces)
        nr=midpoint(axpy(r,X.sneg(alpha),hp),tree,faces)
        nr2=N.dot(nr,nr)
        print("CIPC167_ITER|step=%d|curvature_lower=%d|recursive_upper_2p40=%d|PASS"%
              (i+1,den[0]-den[1],N.scaled_norm(nr)),flush=True)
        if i in (3,7):
            hx=N.hessian_action(qf,x,h,faces,tree)
            fresh=[N.vadd(u,v) for u,v in zip(h,hx)]
            lo,hi=C.residual_bounds(fresh)
            print("CIPC167_FRESH|step=%d|lower_2p40=%d|upper_2p40=%d|PASS"%(i+1,lo,hi),flush=True)
            if best_upper is None or hi<best_upper:
                best=x
                best_upper=hi
                best_step=i+1
        if i<7:
            req(nr2[0]>nr2[1],"nonzero recursive residual")
            beta=((nr2[0]<<X.P)//rr[0],0)
            p=midpoint(axpy(nr,beta,p),tree,faces)
        r,rr=nr,nr2
    req(best is not None and best_upper is not None,"fresh candidate")
    print("CIPC167_KRYLOV|steps=8|selected_step=%d|fresh_upper_2p40=%d|conditional_linear_error_upper_2p40=%d|improved=%s|PASS"%
          (best_step,best_upper,301*best_upper,"YES" if best_upper<1586808 else "NOT_CERTIFIED"),flush=True)
    return best,best_upper


def main():
    path=Path(sys.argv[2])
    path.mkdir(parents=True,exist_ok=True)
    atlas=Path(__file__).resolve().parent.parent/"docs/certificate-atlas"
    tree=domain(A.read_field(atlas/A.FIELD))
    links=F.read_field(Path(sys.argv[1]))
    def qf(li):
        return links[li]
    C.measure(qf)
    g=gradient(qf)
    faces=N.face_data(qf,g)
    h=N.ambient_gradient(g,faces,tree)
    lo,hi=C.residual_bounds(h)
    req((lo,hi)==(1586808,1586809),"CIPC164 residual binding")
    certify_geometry(qf,faces,tree)
    # CIPC158's correction norm is at most 7||h||. Exact conditional floor.
    gap=(1<<40)-7*hi*300*301
    req(gap==96489658876 and gap>0,"conditional chart floor")
    print("CIPC167_FLOOR|proxy=1/300|chart_gt=1/301|numerator_margin=%d|conditional_on_CIPC166=YES|PASS"%gap,flush=True)
    bch_test(qf,h,tree,faces)
    dx,linear=krylov(qf,h,tree,faces)
    check_clearance(dx,faces)
    exact=[[t[0] for t in u] for u in dx]
    req(all(t[1]==0 for u in dx for t in u),"exact vector")
    for li in tree:
        req(all(n==0 for n in exact[li]),"tree zero")
    for f in faces:
        req(all(sum(exact[li][c] for li in f[4])==0 for c in range(3)),"exact crossing sums")
    C.freeze(path,exact,S,[N.norm_upper([u]) for u in dx])
    new=P.reconstruct(qf,dx,faces,tree)
    def cf(li):
        return new[li]
    C.measure(cf)
    ng=gradient(cf)
    nf=N.face_data(cf,ng)
    for f,ff in zip(faces,nf):
        req(all(abs(a-b)<=f[2][4]+ff[2][4] for a,b in zip(f[2][:4],ff[2][:4])),"fixed mean enclosure")
    hh=N.ambient_gradient(ng,nf,tree)
    lo,hi=C.residual_bounds(hh)
    print("CIPC167_NONLINEAR|faces=64|lower_2p40=%d|upper_2p40=%d|linearized_upper_2p40=%d|improved=%s|stationarity=%s|PASS"%
          (lo,hi,linear,"YES" if hi<1586808 else "NOT_CERTIFIED","EXCLUDED" if lo>0 else "OPEN"),flush=True)
    raw=(str(S)+"\n"+"\n".join(str(i)+" "+" ".join(str(t) for t in q) for i,q in enumerate(new))+"\n").encode("ascii")
    (path/"FIELD-BALLS.hbp").write_bytes(raw)
    print("CIPC167_FIELD|links=5184|sha256=%s|PASS"%sha256(raw).hexdigest(),flush=True)
    print("CIPC167|neighborhood=OPEN|stationarity=OPEN|uniform=OPEN|continuum=OPEN|PASS",flush=True)


if __name__=="__main__":
    main()
