#!/usr/bin/env python3
"""CIPC168: monotone certified residual descent on the accepted CIPC164 field."""
from pathlib import Path
from hashlib import sha256
import sys
import cipc167_recentered_newton as K

N=K.N
P=K.P
C=K.C
F=K.F
X=K.X
A=K.A
S=K.S
req=K.req


def enclosure(qf, tree, faces):
    gg=K.gradient(qf)
    ff=N.face_data(qf,gg)
    for f,g in zip(faces,ff):
        req(all(abs(a-b)<=f[2][4]+g[2][4] for a,b in zip(f[2][:4],g[2][:4])),"fixed means")
    return N.ambient_gradient(gg,ff,tree)


def exact_scaled(z,alpha,tree,faces):
    return K.midpoint([[X.smul(alpha,t) for t in u] for u in z],tree,faces)


def descent(qf,h,tree,faces):
    # Use the negative residual, not an assumed exact CG recurrence.
    x=N.zero()
    residual=h
    lo,hi=C.residual_bounds(h)
    for i in range(4):
        z=N.exact_negative_midpoint(residual,tree,faces)
        hz=N.hessian_action(qf,z,h,faces,tree)
        num=X.sneg(N.dot(residual,hz))
        den=N.dot(hz,hz)
        req(den[0]>den[1] and num[0]>num[1],"positive residual descent")
        alpha=((num[0]<<X.P)//den[0],0)
        req(alpha[0]>0,"nonzero step")
        candidate=K.midpoint(K.axpy(x,alpha,z),tree,faces)
        fresh=[N.vadd(a,b) for a,b in zip(h,N.hessian_action(qf,candidate,h,faces,tree))]
        lower,upper=C.residual_bounds(fresh)
        accepted=upper<lo
        print("CIPC168_LINEAR|step=%d|previous_lower=%d|candidate_upper=%d|accepted=%s|PASS"%
              (i+1,lo,upper,"YES" if accepted else "NO"),flush=True)
        if not accepted:
            break
        x,residual,lo,hi=candidate,fresh,lower,upper
    req(hi<1586808,"strict linear residual reduction")
    return x,hi


def main():
    path=Path(sys.argv[2])
    path.mkdir(parents=True,exist_ok=True)
    atlas=Path(__file__).resolve().parent.parent.joinpath("docs/certificate-atlas")
    tree=K.domain(A.read_field(atlas.joinpath(A.FIELD)))
    links=F.read_field(Path(sys.argv[1]))
    def qf(li):
        return links[li]
    C.measure(qf)
    g=K.gradient(qf)
    faces=N.face_data(qf,g)
    h=N.ambient_gradient(g,faces,tree)
    req(C.residual_bounds(h)==(1586808,1586809),"CIPC164 residual")
    K.certify_geometry(qf,faces,tree)
    x,linear=descent(qf,h,tree,faces)
    # Check the largest segment before reconstructing it. Smaller positive
    # fractions inherit its conservative per-link clearance estimate.
    K.check_clearance(x,faces)
    best=None
    best_upper=1586808
    for k in range(3):
        dx=exact_scaled(x,(S>>k,0),tree,faces)
        K.check_clearance(dx,faces)
        new=P.reconstruct(qf,dx,faces,tree)
        def cf(li):
            return new[li]
        C.measure(cf)
        lo,hi=C.residual_bounds(enclosure(cf,tree,faces))
        ok=hi<1586808
        print("CIPC168_NONLINEAR|fraction=1/%d|lower_2p40=%d|upper_2p40=%d|accepted=%s|PASS"%
              (1<<k,lo,hi,"YES" if ok else "NO"),flush=True)
        if hi<best_upper:
            best=(dx,new,k,lo)
            best_upper=hi
    req(best is not None,"no certified improving nonlinear candidate; retain CIPC164")
    dx,new,k,lo=best
    exact=[[t[0] for t in u] for u in dx]
    req(all(t[1]==0 for u in dx for t in u),"exact candidate")
    for li in tree:
        req(all(n==0 for n in exact[li]),"tree zero")
    for f in faces:
        req(all(sum(exact[li][c] for li in f[4])==0 for c in range(3)),"crossing sum")
    C.freeze(path,exact,S,[N.norm_upper([u]) for u in dx])
    raw=(str(S)+"\n"+"\n".join(str(i)+" "+" ".join(str(t) for t in q) for i,q in enumerate(new))+"\n").encode("ascii")
    path.joinpath("FIELD-BALLS.hbp").write_bytes(raw)
    print("CIPC168_SELECTED|fraction=1/%d|lower_2p40=%d|upper_2p40=%d|linear_full_upper_2p40=%d|sha256=%s|PASS"%
          (1<<k,lo,best_upper,linear,sha256(raw).hexdigest()),flush=True)
    print("CIPC168|strict_nonlinear_improvement=YES|stationarity=OPEN|uniform=OPEN|continuum=OPEN|PASS",flush=True)


if __name__=="__main__":
    main()
