#!/usr/bin/env python3
"""CIPC170: strict residual descent from authenticated CIPC169 field."""
from hashlib import sha256
from pathlib import Path
import sys
import cipc168_residual_descent as M

K=M.K
N=M.N
P=M.P
C=M.C
X=M.X
A=M.A
S=M.S
req=M.req
FIELD_SHA="0def38062459cf4a9b897c4fd71a12f4f8b84854c28d799c98cfa197ae19da9a"
OLD_LO=670349
OLD_HI=670350

def read_field(path):
    raw=path.read_bytes()
    req(sha256(raw).hexdigest()==FIELD_SHA,"CIPC169 field pin")
    rows=raw.decode("ascii").splitlines()
    req(len(rows)==5185 and int(rows[0])==S,"field schema")
    out=[]
    for row in rows[1:]:
        li,*v=map(int,row.split())
        req(li==len(out) and len(v)==5 and v[4]>=0,"field row")
        out.append(tuple(v))
    return out

def search(qf,h,tree,faces):
    # Orthogonalize proposed Hessian images against earlier accepted images.
    # All projected vectors are exact dyadics; interval recurrence is a proposal
    # only. Reapply the Hessian after projection and again at the full candidate.
    x=N.zero()
    residual=h
    lo,hi=OLD_LO,OLD_HI
    history=[]
    for i in range(12):
        z=N.exact_negative_midpoint(residual,tree,faces)
        hz=N.hessian_action(qf,z,h,faces,tree)
        for p,hp,norm in history:
            req(norm[0]>norm[1],"positive history norm")
            cross=N.dot(hz,hp)
            beta=((cross[0]<<X.P)//norm[0],0)
            z=K.midpoint(K.axpy(z,X.sneg(beta),p),tree,faces)
            hz=K.axpy(hz,X.sneg(beta),hp)
        if history:
            hz=N.hessian_action(qf,z,h,faces,tree)
        num=X.sneg(N.dot(residual,hz))
        den=N.dot(hz,hz)
        if den[0]<=den[1] or abs(num[0])<=num[1]:
            print("CIPC170_STOP|step=%d|reason=direction_not_certified"%(i+1),flush=True)
            break
        alpha=((num[0]<<X.P)//den[0],0)
        req(alpha[0]!=0,"nonzero dyadic proposal")
        candidate=K.midpoint(K.axpy(x,alpha,z),tree,faces)
        fresh=[N.vadd(a,b) for a,b in zip(h,N.hessian_action(qf,candidate,h,faces,tree))]
        lower,upper=C.residual_bounds(fresh)
        accepted=upper<lo
        print("CIPC170_LINEAR|step=%d|history=%d|previous_lower=%d|candidate_upper=%d|accepted=%s|PASS"%
              (i+1,len(history),lo,upper,"YES" if accepted else "NO"),flush=True)
        if not accepted:
            break
        history.append((z,hz,den))
        x,residual,lo,hi=candidate,fresh,lower,upper
    req(hi<OLD_LO,"strict linear improvement")
    return x,hi

def main():
    path=Path(sys.argv[2])
    path.mkdir(parents=True,exist_ok=True)
    atlas=Path(__file__).resolve().parent.parent.joinpath("docs/certificate-atlas")
    tree=K.domain(A.read_field(atlas.joinpath(A.FIELD)))
    links=read_field(Path(sys.argv[1]))
    def qf(li):
        return links[li]
    C.measure(qf)
    g=K.gradient(qf)
    faces=N.face_data(qf,g)
    h=N.ambient_gradient(g,faces,tree)
    req(C.residual_bounds(h)==(OLD_LO,OLD_HI),"CIPC169 residual binding")
    K.certify_geometry(qf,faces,tree)
    x,linear=search(qf,h,tree,faces)
    K.check_clearance(x,faces)
    best=None
    best_upper=OLD_LO
    for k in range(3):
        dx=M.exact_scaled(x,(S>>k,0),tree,faces)
        K.check_clearance(dx,faces)
        new=P.reconstruct(qf,dx,faces,tree)
        def cf(li):
            return new[li]
        C.measure(cf)
        lo,hi=C.residual_bounds(M.enclosure(cf,tree,faces))
        print("CIPC170_NONLINEAR|fraction=1/%d|lower_2p40=%d|upper_2p40=%d|accepted=%s|PASS"%
              (1<<k,lo,hi,"YES" if hi<OLD_LO else "NO"),flush=True)
        if hi<best_upper:
            best=(dx,new,k,lo)
            best_upper=hi
    req(best is not None,"no certified improvement; retain CIPC169")
    dx,new,k,lo=best
    exact=[[t[0] for t in u] for u in dx]
    req(all(t[1]==0 for u in dx for t in u),"exact displacement")
    req(all(all(n==0 for n in exact[li]) for li in tree),"tree zeros")
    req(all(sum(exact[li][c] for li in f[4])==0 for f in faces for c in range(3)),"crossing sums")
    C.freeze(path,exact,S,[N.norm_upper([u]) for u in dx])
    raw=(str(S)+"\n"+"\n".join(str(i)+" "+" ".join(str(t) for t in q) for i,q in enumerate(new))+"\n").encode("ascii")
    path.joinpath("FIELD-BALLS.hbp").write_bytes(raw)
    print("CIPC170_SELECTED|fraction=1/%d|lower_2p40=%d|upper_2p40=%d|linear_full_upper_2p40=%d|sha256=%s|PASS"%
          (1<<k,lo,best_upper,linear,sha256(raw).hexdigest()),flush=True)
    print("CIPC170|strict_nonlinear_improvement=YES|stationarity=OPEN|uniform=OPEN|continuum=OPEN|PASS",flush=True)

if __name__=="__main__":
    main()
