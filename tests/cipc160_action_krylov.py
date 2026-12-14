#!/usr/bin/env python3
"""CIPC160: independent ordered mixed derivative audit and four-step Krylov pilot."""
from itertools import product, permutations
from pathlib import Path
import sys
import cipc159_newton_action as N
from cipc157_stationarity import domain, gradient
from cipc156_signed_relative import plaquette

X=N.X
S=N.S
Z=N.Z
QZ=X.QZERO
QI=X.QONE
req=N.req


def qneg(q):
    return tuple(-v for v in q[:4])+(q[4],)


def qsum(seq):
    out=QZ
    for q in seq:
        out=X.qadd(out,q)
    return out


def vecq(v):
    return (0,v[0][0],v[1][0],v[2][0],max(t[1] for t in v))


def sd(a,b):
    v=Z
    for x,y in zip(a,b):
        v=X.sadd(v,X.smul(x,y))
    return v


def mixed_factor(q,a,b,sign):
    # Coefficients of 1,s,t,st in q exp(s a+t b), or its inverse.
    u,v=vecq(a),vecq(b)
    if sign==1:
        f=q
        fa,fb=X.qmul(f,u),X.qmul(f,v)
    else:
        f=X.qconj(q)
        fa,fb=qneg(X.qmul(u,f)),qneg(X.qmul(v,f))
    return f,fa,fb,X.qsmul(f,X.sneg(sd(a,b)))


def jet_mul(a,b):
    # Independent two-variable truncated polynomial multiplication.
    return (X.qmul(a[0],b[0]),
            qsum((X.qmul(a[1],b[0]),X.qmul(a[0],b[1]))),
            qsum((X.qmul(a[2],b[0]),X.qmul(a[0],b[2]))),
            qsum((X.qmul(a[3],b[0]),X.qmul(a[1],b[2]),
                  X.qmul(a[2],b[1]),X.qmul(a[0],b[3]))))


def word_jet(factors):
    v=(QI,QZ,QZ,QZ)
    for f in factors:
        v=jet_mul(v,f)
    return v[3]


def explicit_word(factors):
    # Explicit occurrence-pair expansion. Both orders, same-occurrence term.
    n=len(factors)
    terms=[]
    for i in range(n):
        q=QI
        for k,f in enumerate(factors):
            q=X.qmul(q,f[3 if k==i else 0])
        terms.append(q)
        for j in range(n):
            if i==j:
                continue
            q=QI
            for k,f in enumerate(factors):
                q=X.qmul(q,f[1 if k==i else 2 if k==j else 0])
            terms.append(q)
    return qsum(terms)


def overlap(a,b):
    return abs(a[0]-b[0])<=a[1]+b[1]


def qoverlap(a,b):
    return all(overlap(X.comp(a,i),X.comp(b,i)) for i in range(4))


def controls():
    u=(S,0)
    v=(2*S,0)
    q=[X.qrat(t) for t in ((1<<38,0,0),(0,1<<38,0),(0,0,1<<38))]
    a=[[u,v,Z],[Z,u,v],[v,Z,u]]
    b=[[v,Z,u],[u,v,Z],[Z,u,v]]
    checks=negative=0
    for n in range(2,6):
        for k in range(27):
            word=[((k+j*j)%3,1 if (k+j)%2 else -1) for j in range(n)]
            f=[mixed_factor(q[i],a[i],b[i],s) for i,s in word]
            want=explicit_word(f)
            got=word_jet(f)
            req(qoverlap(want,got),"mixed occurrence control")
            wrong=word_jet([t[:3]+(QZ,) for t in f])
            negative+=int(not qoverlap(wrong,want))
            checks+=1
    req(checks==108 and negative>0,"control coverage")
    print("CIPC160_CONTROLS|words=108|omitted_same_occurrence_rejected=%d|PASS"%negative,flush=True)


def load():
    atlas=Path(__file__).resolve().parent.parent/"docs/certificate-atlas"
    nv=N.A.read_field(atlas/N.A.FIELD)
    tree=domain(nv)
    cache={}
    def qf(li):
        if li not in cache:
            cache[li]=X.qrat(nv[li])
        return cache[li]
    g=gradient(qf)
    faces=N.face_data(qf,g)
    h=N.ambient_gradient(g,faces,tree)
    req(17408967<=N.scaled_norm(h)<=17408969,"original residual")
    return qf,tree,faces,h


def exact_mid(v,tree,faces):
    return N.exact_negative_midpoint([[X.sneg(t) for t in u] for u in v],tree,faces)


def ref_word(start,steps,fac):
    # Direct traversal, independent of CIPC159's path_data/group.
    x=list(start)
    factors=[]
    for axis,sign in steps:
        if sign<0:
            x[axis]-=1
        li=4*X.sidx(x)+axis
        factors.append(fac[li,sign])
        if sign>0:
            x[axis]+=1
    return word_jet(factors)


def face_reference(f,fac):
    block,mu,B,rows,cl,inv,lam,m=f
    root=tuple(3*v for v in block)
    total=Z
    paths=0
    for z in product((-1,0,1),repeat=4):
        seq=tuple((i,v) for i,v in enumerate(z) if v)
        conns=tuple(permutations(seq))
        den=81*len(conns)**2
        for p in conns:
            for q in conns:
                word=p+((mu,1),)*3+tuple((i,-sg) for i,sg in reversed(q))
                mix=ref_word(root,word,fac)
                value=X.qmul(X.qconj(B),mix)
                val=sd(m,[X.comp(value,i) for i in range(1,4)])
                total=X.ssub(total,X.sscale(val,1,den))
                paths+=1
    req(paths==10473,"full ordered pair coverage")
    return total,paths


def audit(qf,tree,faces,h):
    z=N.exact_negative_midpoint(h,tree,faces)
    # Deterministic independent test direction, distinct from h.
    v=[[((((li+7)*(c+11)*37)%29-14)*(S>>24),0)
        for c in range(3)] for li in range(N.NV)]
    v=exact_mid(v,tree,faces)
    a,_=N.tangent(z,faces)
    b,_=N.tangent(v,faces)
    jets={}
    d={}
    for li in range(N.NV):
        q=qf(li)
        for sg in (1,-1):
            jet=mixed_factor(q,a[li],b[li],sg)
            jets[li,sg]=jet
            d[li,sg]=jet[:2]
    # Every original Wilson plaquette, compare independent mixed
    # polynomial coefficient with the assembled 12-slot Hessian.
    negative=0
    for s in product(range(6),repeat=4):
        for i,j in X.PLANES:
            ids,q=plaquette(s,i,j,qf)
            mix=word_jet([jets[li,sg] for li,sg in zip(ids,(1,1,-1,-1))])
            want=X.sneg(X.comp(mix,0))
            av=[t for li in ids for t in a[li]]
            bv=[t for li in ids for t in b[li]]
            got=sd(bv,N.mv(X.plaquette_hessian(*q),av))
            req(overlap(want,got),"Wilson mixed derivative")
            negative+=int(not overlap(want,X.sneg(got)))
    req(negative>0,"Wilson sign control")
    print("CIPC160_WILSON|plaquettes=7776|wrong_sign_rejected=%d|PASS"%negative,flush=True)
    paths=0
    negative=0
    # Four independent full-pair references, one in every direction.
    for i in (0,17,34,51):
        f=faces[i]
        out=N.zero()
        N.raw_face_action(qf,d,a,f,out)
        got=N.dot(b,out)
        want,count=face_reference(f,jets)
        req(overlap(want,got),"independent full-pair face action")
        negative+=int(not overlap(want,X.sneg(got)))
        paths+=count
        print("CIPC160_FACE|index=%d|ordered_pairs=%d|PASS"%(i,count),flush=True)
    req(paths==41892 and negative>0,"face controls")
    print("CIPC160_AUDIT|faces=4/64|ordered_pairs=41892|wrong_sign_rejected=%d|PASS"%negative,flush=True)


def axpy(x,alpha,y):
    return [N.vadd(a,[X.smul(alpha,t) for t in b]) for a,b in zip(x,y)]


def krylov(qf,tree,faces,h):
    r= N.exact_negative_midpoint(h,tree,faces)
    p=r
    x=N.zero()
    rr=N.dot(r,r)
    req(rr[0]>rr[1],"initial residual")
    initial=N.scaled_norm(h)
    for i in range(4):
        hp=N.hessian_action(qf,p,h,faces,tree)
        den=N.dot(p,hp)
        req(den[0]>den[1] and rr[0]>rr[1],"Krylov curvature")
        alpha=((rr[0]<<X.P)//den[0],0)
        req(alpha[0]>0,"positive step")
        x=exact_mid(axpy(x,alpha,p),tree,faces)
        new_r=exact_mid(axpy(r,X.sneg(alpha),hp),tree,faces)
        new_rr=N.dot(new_r,new_r)
        print("CIPC160_ITER|step=%d|curvature_lower=%d|recursive_residual_upper_2p40=%d|PASS"%
              (i+1,den[0]-den[1],N.scaled_norm(new_r)),flush=True)
        if i<3:
            req(new_rr[0]>new_rr[1],"nonzero recursive residual")
            beta=((new_rr[0]<<X.P)//rr[0],0)
            p=exact_mid(axpy(new_r,beta,p),tree,faces)
        r,rr=new_r,new_rr
    # Rounding in the recurrence is not assumed harmless. Independently
    # reapply the enclosed Hessian to the exact final grid vector.
    hx=N.hessian_action(qf,x,h,faces,tree)
    residual=[N.vadd(a,b) for a,b in zip(h,hx)]
    bound=N.scaled_norm(residual)
    print("CIPC160_FINAL|steps=4|initial_upper_2p40=%d|recomputed_upper_2p40=%d|conditional_linear_error_upper_2p40=%d|improved=%s|PASS"%
          (initial,bound,320*bound,"YES" if bound<17408967 else "NOT_CERTIFIED"),flush=True)
    N.clearance(x,(S,0),faces)
    # Freeze the exact dyadic candidate; downstream checks bind this file.
    if len(sys.argv)==3:
        rows=[str(S)]
        for li,u in enumerate(x):
            req(all(t[1]==0 for t in u),"exact candidate")
            rows.append(str(li)+" "+" ".join(str(t[0]) for t in u))
        Path(sys.argv[2]).write_text("\n".join(rows)+"\n",encoding="ascii")


def main():
    controls()
    qf,tree,faces,h=load()
    if sys.argv[1]=="audit":
        audit(qf,tree,faces,h)
    elif sys.argv[1]=="krylov":
        krylov(qf,tree,faces,h)
    else:
        raise ValueError("mode")


if __name__=="__main__":
    main()
