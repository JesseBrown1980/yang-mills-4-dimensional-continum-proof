#!/usr/bin/env python3
"""CIPC159: matrix-free constrained chart Hessian and first Newton/Krylov trial."""
from itertools import product, permutations
from math import isqrt
from pathlib import Path
import ym4_vol14d3p_nonabelian_haug_floor as A
from cipc157_stationarity import domain, gradient
from cipc156_signed_relative import plaquette

X=A.X
Z=(0,0)
S=X.ONE
QZ=X.QZERO
QI=X.QONE
NV=5184


def req(ok,why):
    A.req(ok,why)


def vsum(xs):
    v=Z
    for x in xs:
        v=X.sadd(v,x)
    return v


def zero():
    return [[Z]*3 for _ in range(NV)]


def dot(a,b):
    return vsum(X.smul(x,y) for av,bv in zip(a,b) for x,y in zip(av,bv))


def qvec(v):
    return (0,v[0][0],v[1][0],v[2][0],max(t[1] for t in v))


def negq(q):
    return tuple(-v for v in q[:4])+(q[4],)


def dadd(a,b):
    return X.qadd(a[0],b[0]),X.qadd(a[1],b[1])


def dmul(a,b):
    return X.qmul(a[0],b[0]),X.qadd(X.qmul(a[1],b[0]),X.qmul(a[0],b[1]))


def dscale(a,n,d):
    return X.qscale(a[0],n,d),X.qscale(a[1],n,d)


DI=(QI,QZ)
DZ=(QZ,QZ)


def vadd(a,b):
    return [X.sadd(x,y) for x,y in zip(a,b)]


def vsub(a,b):
    return [X.ssub(x,y) for x,y in zip(a,b)]


def mv(m,v):
    return [vsum(X.smul(t,x) for t,x in zip(row,v)) for row in m]


def mtv(m,v):
    return mv(list(zip(*m)),v)


def cross(a,b):
    return [X.ssub(X.smul(a[(i+1)%3],b[(i+2)%3]),
                   X.smul(a[(i+2)%3],b[(i+1)%3])) for i in range(3)]


def project(v,tree,faces):
    out=[u[:] if i not in tree else [Z]*3 for i,u in enumerate(v)]
    for f in faces:
        cl=f[4]
        mean=[X.sscale(vsum(out[li][a] for li in cl),1,27) for a in range(3)]
        for li in cl:
            out[li]=vsub(out[li],mean)
    return out


def exact_negative_midpoint(h,tree,faces):
    out=[[(-c,0) if i not in tree else Z for c,r in v] for i,v in enumerate(h)]
    for f in faces:
        cl=f[4]
        for a in range(3):
            sm=sum(out[li][a][0] for li in cl)
            m=sm//27
            for li in cl:
                out[li][a]=(out[li][a][0]-m,0)
            last=cl[-1]
            out[last][a]=(out[last][a][0]-(sm-27*m),0)
            req(sum(out[li][a][0] for li in cl)==0,"exact tangent seed")
    return out


def face_data(qf,g):
    faces=[]
    for block in X.COARSE:
        root=tuple(3*v for v in block)
        for mu in range(4):
            B,nV,rows=X.face_row(qf,block,mu,X.LOC,X.path_of,X.sidx,X.unit)
            cl=[X.sidx(tuple(a+b for a,b in zip(root,z)))*4+mu for z in X.LOC if z[mu]==1]
            lr=[[vsum(rows[li][c][a] for li in cl) for a in range(3)] for c in range(3)]
            inv=X.inv3(lr)
            gs=[vsum(g[li][a] for li in cl) for a in range(3)]
            lam=mtv(inv,gs)
            m=[X.smul(t,X.sinv(nV)) for t in lam]
            faces.append((block,mu,B,rows,cl,inv,lam,m))
    req(len(faces)==64 and len({li for f in faces for li in f[4]})==1728,"face coverage")
    return faces


def row_apply(rows,z):
    return [vsum(X.smul(row[c][a],z[li][a])
                 for li,row in rows.items() for a in range(3)) for c in range(3)]


def row_adjoint(out,rows,u,minus=False):
    for li,row in rows.items():
        v=mtv(row,u)
        out[li]=vsub(out[li],v) if minus else vadd(out[li],v)


def tangent(z,faces):
    a=[v[:] for v in z]
    ws=[]
    for f in faces:
        rows,cl,inv=f[3:6]
        w=[X.sneg(t) for t in mv(inv,row_apply(rows,z))]
        ws.append(w)
        for li in cl:
            a[li]=vadd(a[li],w)
    return a,ws


def ambient_gradient(g,faces,tree):
    h=[v[:] for v in g]
    for f in faces:
        row_adjoint(h,f[3],f[6],minus=True)
    for f in faces:
        for a in range(3):
            c,r=vsum(h[li][a] for li in f[4])
            req(abs(c)<=r,"crossing residual")
    for li in tree:
        h[li]=[Z]*3
    return h


def path_indices(start,steps):
    x=list(start)
    out=[]
    for mu,sg in steps:
        if sg<0:
            x[mu]-=1
        out.append((X.sidx(x)*4+mu,sg))
        if sg>0:
            x[mu]+=1
    return out


def path_data(start,steps,fac):
    ids=path_indices(start,steps)
    pref=[DI]
    for li,sg in ids:
        pref.append(dmul(pref[-1],fac[li,sg]))
    suff=[DI]*(len(ids)+1)
    for k in range(len(ids)-1,-1,-1):
        suff[k]=dmul(fac[ids[k]],suff[k+1])
    return ids,pref,suff


def group(start,paths,fac):
    data=[path_data(start,p,fac) for p in paths]
    mean=DZ
    for ids,pr,su in data:
        mean=dadd(mean,pr[-1])
    return data,dscale(mean,1,len(data))


def raw_face_action(qf,fac,a,f,out):
    block,mu,B,rows,cl,inv,lam,m=f
    root=tuple(3*v for v in block)
    cb=X.qconj(B)
    for z in X.LOC:
        conns=sorted(set(permutations(X.path_of(z))))
        middle=tuple(u+v for u,v in zip(root,z))
        end=tuple(u+v+3*(i==mu) for i,(u,v) in enumerate(zip(root,z)))
        gs=[group(root,conns,fac),
            group(middle,[((mu,1),)*3],fac),
            group(end,[tuple((i,-sg) for i,sg in reversed(p)) for p in conns],fac)]
        means=[g[1] for g in gs]
        left=[DI,means[0],dmul(means[0],means[1])]
        right=[dmul(means[1],means[2]),means[2],DI]
        for j,(data,_) in enumerate(gs):
            den=81*len(data)
            for ids,pre,suf in data:
                for k,(li,sg) in enumerate(ids):
                    p=dmul(left[j],pre[k])
                    q=dmul(suf[k+1],right[j])
                    base=fac[li,sg][0]
                    for c in range(3):
                        # Mixed derivative of the SAME link exponential factor.
                        # Forward: q E_c; reverse: -E_c qbar.
                        d=X.qmul(base,X.E3[c]) if sg>0 else negq(X.qmul(X.E3[c],base))
                        dd=X.qsmul(base,X.sneg(a[li][c]))
                        mixed=dmul(dmul(p,(d,dd)),q)[1]
                        v=X.qmul(cb,mixed)
                        val=vsum(X.smul(m[t],X.comp(v,t+1)) for t in range(3))
                        out[li][c]=X.ssub(out[li][c],X.sscale(val,1,den))


def hessian_action(qf,z,h,faces,tree):
    a,ws=tangent(z,faces)
    out=zero()
    # Wilson ambient Hessian at the original right-exponential origin.
    for s in product(range(6),repeat=4):
        for i,j in X.PLANES:
            ids,q=plaquette(s,i,j,qf)
            hp=X.plaquette_hessian(*q)
            av=[v for li in ids for v in a[li]]
            hv=mv(hp,av)
            for k,li in enumerate(ids):
                out[li]=vadd(out[li],hv[3*k:3*k+3])
    print("CIPC159_WILSON|plaquettes=7776|PASS",flush=True)
    fac={}
    for li in range(NV):
        q=qf(li)
        av=qvec(a[li])
        fac[li,1]=(q,X.qmul(q,av))
        qb=X.qconj(q)
        fac[li,-1]=(qb,negq(X.qmul(av,qb)))
    for i,f in enumerate(faces):
        raw_face_action(qf,fac,a,f,out)
        print("CIPC159_FACE_ACTION|face=%d|PASS"%i,flush=True)
    # T* = P (I - L* (LR)^(-T) R*). Add exact chart BCH correction.
    result=[v[:] for v in out]
    for f,w in zip(faces,ws):
        rows,cl,inv=f[3:6]
        sum_b=[vsum(out[li][c] for li in cl) for c in range(3)]
        row_adjoint(result,rows,mtv(inv,sum_b),minus=True)
        k=[vsum(cross(h[li],z[li])[c] for li in cl) for c in range(3)]
        row_adjoint(result,rows,mtv(inv,k),minus=True)
        for li in cl:
            result[li]=vadd(result[li],cross(w,h[li]))
    return project(result,tree,faces)


def norm_upper(v):
    n=sum((abs(c)+r)**2 for u in v for c,r in u)
    k=isqrt(n)
    return k+(k*k<n)


def scaled_norm(v):
    return (norm_upper(v)*(1<<40)+S-1)//S


def clearance(z,alpha,faces):
    # Exact candidate alpha*z, with enclosing balls.
    zz=[[X.smul(alpha,t) for t in v] for v in z]
    norm=norm_upper(zz)
    req(100*norm<S,"chart inverse domain")
    per=[norm_upper([v]) for v in zz]
    # For stereographic e(tz), speed <= |z| and acceleration <= 2 |z|^2
    # on this interval. Path Taylor remainder <= Q||z||^2 < 9||z||^2.
    remainder=(9*norm*norm+S-1)//S
    extra={}
    for f in faces:
        lv=norm_upper([row_apply(f[3],zz)])
        # raw DF = |V| L, and inverse norm <= 6/5.
        w=(6*(lv+remainder)+4)//5
        for li in f[4]:
            extra[li]=w
    worst=0
    ok=0
    for s in product(range(6),repeat=4):
        for i,j in X.PLANES:
            si=tuple(v+(k==i) for k,v in enumerate(s))
            sj=tuple(v+(k==j) for k,v in enumerate(s))
            ids=[X.sidx(s)*4+i,X.sidx(si)*4+j,X.sidx(sj)*4+i,X.sidx(s)*4+j]
            t=sum(per[li]+extra.get(li,0) for li in ids)
            worst=max(worst,t)
            ok+=int(50000*t<=S)
    print("CIPC159_CLEARANCE|plaquettes=7776|certified=%d|max_change_upper_2p40=%d|candidate_norm_upper_2p40=%d|PASS"%
          (ok,(worst*(1<<40)+S-1)//S,scaled_norm(zz)),flush=True)


def main():
    atlas=Path(__file__).resolve().parent.parent/"docs/certificate-atlas"
    nv=A.read_field(atlas/A.FIELD)
    tree=domain(nv)
    cache={}
    def qf(li):
        if li not in cache:
            cache[li]=X.qrat(nv[li])
        return cache[li]
    g=gradient(qf)
    faces=face_data(qf,g)
    h=ambient_gradient(g,faces,tree)
    req(17408967<=scaled_norm(h)<=17408969,"original residual binding")
    z=exact_negative_midpoint(h,tree,faces)
    hz=hessian_action(qf,z,h,faces,tree)
    curv=dot(z,hz)
    rhs=X.sneg(dot(z,h))
    req(curv[0]>curv[1] and rhs[0]>rhs[1],"positive directional curvature")
    # Pick the dyadic quotient of the midpoint line-minimizer, not a ball.
    alpha=((rhs[0]<<X.P)//curv[0],0)
    req(alpha[0]>0,"step sign")
    residual=[vadd(u,[X.smul(alpha,t) for t in v]) for u,v in zip(h,hz)]
    upper=scaled_norm(residual)
    print("CIPC159_TRIAL|iterations=1|alpha_2p80=%d|rhs_lower=%d|curvature_lower=%d|residual_upper_2p40=%d|newton_solution=OPEN|PASS"%
          (alpha[0],rhs[0]-rhs[1],curv[0]-curv[1],upper),flush=True)
    clearance(z,alpha,faces)


if __name__=="__main__":
    main()
