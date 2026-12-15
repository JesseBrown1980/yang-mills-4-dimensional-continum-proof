#!/usr/bin/env python3
"""CIPC163: reconstruct the first exact Newton trial and its nonlinear residual."""
from hashlib import sha256
from itertools import product, permutations
from pathlib import Path
import sys
import cipc159_newton_action as N
from cipc157_stationarity import domain, gradient
from cipc156_signed_relative import plaquette
import cipc162_local_schur as L

X=N.X
S=N.S
Z=N.Z
QI=X.QONE
QZ=X.QZERO
req=N.req
ALPHA=158031349444263808001964


def qball(v):
    return tuple(t[0] for t in v)+(max(t[1] for t in v),)


def stereographic(z):
    r2=N.vsum(X.smul(t,t) for t in z)
    u=X.sscale(r2,1,4)
    num=qball([X.ssub((S,0),u)]+z)
    den=X.sadd((S,0),u)
    return X.qsmul(num,X.sinv(den))


def normalize(x):
    n=X.sadd((S,0),N.vsum(X.smul(t,t) for t in x))
    return X.qsmul(qball([(S,0)]+x),X.sinv(X.ssqrt(n)))


def qsum(seq):
    out=QZ
    for q in seq:
        out=X.qadd(out,q)
    return out


def word(qf,start,steps):
    p=QI
    for li,sg in N.path_indices(start,steps):
        q=qf(li)
        p=X.qmul(p,q if sg==1 else X.qconj(q))
    return p


def average(qf,start,paths):
    return X.qscale(qsum(word(qf,start,p) for p in paths),1,len(paths))


def face_linear(qf,face):
    block,mu,B,rows,cl,inv,lam,m=face
    root=tuple(3*v for v in block)
    cb=X.qconj(B)
    cross=set(cl)
    vals=[QZ]*4
    for z in X.LOC:
        paths=tuple(permutations(tuple((i,v) for i,v in enumerate(z) if v)))
        start=tuple(a+b for a,b in zip(root,z))
        end=tuple(a+b+3*(i==mu) for i,(a,b) in enumerate(zip(root,z)))
        left=average(qf,root,paths)
        right=average(qf,end,[tuple((i,-sg) for i,sg in reversed(p)) for p in paths])
        # The middle transporter contains exactly one crossing; both
        # connector groups stay within their respective blocks.
        ids=N.path_indices(start,((mu,1),)*3)
        slot=1-z[mu]
        req(ids[slot][0] in cross and sum(li in cross for li,sg in ids)==1,"unique crossing")
        p=left
        for li,sg in ids[:slot+1]:
            p=X.qmul(p,qf(li))
        q=QI
        for li,sg in ids[slot+1:]:
            q=X.qmul(q,qf(li))
        q=X.qmul(q,right)
        p=X.qmul(cb,p)
        for j,e in enumerate((QI,)+X.E3):
            vals[j]=X.qadd(vals[j],X.qscale(X.qmul(X.qmul(p,e),q),1,81))
    return vals


def correction(vals):
    b=[X.comp(vals[0],j+1) for j in range(3)]
    a=[[X.comp(vals[k+1],j+1) for k in range(3)] for j in range(3)]
    x=N.mv(X.inv3(a),[X.sneg(t) for t in b])
    v=normalize(x)
    # Enclose every component of the raw fixed-frame mean directly.
    mean=qsum(X.qsmul(q,X.comp(v,j)) for j,q in enumerate(vals))
    req(mean[0]>mean[4] and all(abs(t)<=mean[4] for t in mean[1:4]),
        "normalized face constraint")
    return v


def candidate(qf,z,faces,tree):
    exact=[]
    dx=[]
    den=S*S
    for li,u in enumerate(z):
        req(all(t[1]==0 for t in u),"exact seed")
        nums=[ALPHA*t[0] for t in u]
        if li in tree:
            req(all(n==0 for n in nums),"tree zero")
        exact.append(nums)
        dx.append([X.smul((ALPHA,0),t) for t in u])
    for f in faces:
        for j in range(3):
            req(sum(exact[li][j] for li in f[4])==0,"exact crossing sum")
    req(N.scaled_norm(dx)<=2275710,"CIPC159 trial norm")
    trial=[X.qmul(qf(li),stereographic(u)) for li,u in enumerate(dx)]
    def tf(li):
        return trial[li]
    out=trial[:]
    for i,f in enumerate(faces):
        vals=face_linear(tf,f)
        v=correction(vals)
        for li in f[4]:
            out[li]=X.qmul(trial[li],v)
        print("CIPC163_FACE|index=%d|positive_real=YES|imaginary_zero=ENCLOSED|PASS"%i,flush=True)
    for li in tree:
        req(all(abs(out[li][j]-QI[j])<=out[li][4] for j in range(4)),"tree gauge enclosure")
    return exact,den,dx,out


def measure(qf):
    count=0
    margins={50000:0,100000:0,200000:0}
    den=24*30**4
    num=den-12*30**2+1
    for s in product(range(6),repeat=4):
        for i,j in X.PLANES:
            _,qs=plaquette(s,i,j,qf)
            p=QI
            for q in qs:
                p=X.qmul(p,q)
            lo=p[0]-p[4]
            req(lo*den>=S*num,"actual corrected plaquette tolerance")
            for k in margins:
                a,b=k-30,30*k
                cnum=24*b**4-12*a*a*b*b+a**4
                cden=24*b**4
                margins[k]+=int(lo*cden>=S*cnum)
            count+=1
    req(count==7776,"actual plaquettes")
    print("CIPC163_CURVATURE|plaquettes=7776|admissible=7776|margin_1_50000=%d|margin_1_100000=%d|margin_1_200000=%d|PASS"%
          (margins[50000],margins[100000],margins[200000]),flush=True)


def residual_bounds(h):
    from math import isqrt
    lo=sum(max(0,abs(c)-r)**2 for u in h for c,r in u)
    hi=sum((abs(c)+r)**2 for u in h for c,r in u)
    s=1<<40
    lower=isqrt(lo*s*s)//S
    upper=(isqrt(hi*s*s)+S)//S
    return lower,upper


def freeze(path,exact,den,v):
    rows=[str(den)]
    rows.extend(str(li)+" "+" ".join(str(n) for n in u) for li,u in enumerate(exact))
    raw=("\n".join(rows)+"\n").encode("ascii")
    (path/"CANDIDATE.hbp").write_bytes(raw)
    mags=(str(S)+"\n"+"\n".join(str(i)+" "+str(n) for i,n in enumerate(v))+"\n").encode("ascii")
    (path/"MAGNITUDES.hbp").write_bytes(mags)
    print("CIPC163_CANDIDATE|links=5184|sha256=%s|magnitudes_sha256=%s|PASS"%
          (sha256(raw).hexdigest(),sha256(mags).hexdigest()),flush=True)


def main():
    path=Path(sys.argv[1])
    path.mkdir(parents=True,exist_ok=True)
    atlas=Path(__file__).resolve().parent.parent/"docs/certificate-atlas"
    nv=N.A.read_field(atlas/N.A.FIELD)
    tree=domain(nv)
    old=[X.qrat(t) for t in nv]
    def qf(li):
        return old[li]
    g=gradient(qf)
    faces=N.face_data(qf,g)
    h=N.ambient_gradient(g,faces,tree)
    req(17408967<=N.scaled_norm(h)<=17408969,"CIPC157 binding")
    z=N.exact_negative_midpoint(h,tree,faces)
    exact,den,dx,links=candidate(qf,z,faces,tree)
    def cf(li):
        return links[li]
    v=[N.norm_upper([u]) for u in dx]
    freeze(path,exact,den,v)
    measure(cf)
    ng=gradient(cf)
    nf=N.face_data(cf,ng)
    for f,ff in zip(faces,nf):
        req(all(abs(a-b)<=f[2][4]+ff[2][4] for a,b in zip(f[2][:4],ff[2][:4])),
            "recomputed normalized mean agrees")
    hh=N.ambient_gradient(ng,nf,tree)
    lo,hi=residual_bounds(hh)
    print("CIPC163_NONLINEAR|faces=64|gradient_lower_2p40=%d|gradient_upper_2p40=%d|linearized_upper_2p40=5490540|improved=%s|stationarity=%s|PASS"%
          (lo,hi,"YES" if hi<17408967 else "NOT_CERTIFIED","EXCLUDED" if lo>0 else "OPEN"),flush=True)
    geo=L.geometry()
    a,b=L.row_bound(geo,v)
    L.report("CIPC163_SCHUR",a,b,S)
    req(L.DP[3]>0,"denominator")
    print("CIPC163_GATE|origin_floor=1/320|directional_loss_below_floor=%s|neighborhood=OPEN|stationarity=OPEN|PASS"%
          ("YES" if 320*max(b)<30*L.DP[3]*S else "NOT_CERTIFIED"),flush=True)


if __name__=="__main__":
    main()
