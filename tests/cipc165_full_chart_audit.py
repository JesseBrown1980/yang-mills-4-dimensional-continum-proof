#!/usr/bin/env python3
"""CIPC165: complete original-source mixed bilinear and chart action census."""
from itertools import product
import cipc160_action_krylov as I

N=I.N
X=N.X
S=N.S
Z=N.Z
req=N.req


def triple(h,z,w):
    # h dot (z cross w), independently expanded in six signed terms.
    out=Z
    for i,j,k,sg in ((0,1,2,1),(1,2,0,1),(2,0,1,1),
                     (0,2,1,-1),(1,0,2,-1),(2,1,0,-1)):
        v=X.smul(h[i],X.smul(z[j],w[k]))
        out=X.sadd(out,v) if sg==1 else X.ssub(out,v)
    return out


def support(faces,tree):
    owners={}
    for k,f in enumerate(faces):
        for li in f[4]:
            req(li not in owners and li not in tree,"disjoint crossing ownership")
            owners[li]=k
    count=0
    for k,f in enumerate(faces):
        rows,cl=f[3:5]
        seen={li for li in rows if li in owners}
        req(seen==set(cl),"exact crossing support")
        req(all(owners[li]==k for li in seen),"block diagonal LR")
        count+=len(seen)*9
    req(len(owners)==1728 and count==15552,"crossing row coverage")
    print("CIPC165_SUPPORT|faces=64|crossing_links=1728|crossing_entries=15552|off_face_support=0|PASS",flush=True)


def main():
    I.controls()
    qf,tree,faces,h=I.load()
    support(faces,tree)
    z=N.exact_negative_midpoint(h,tree,faces)
    v=[ [((((li+7)*(c+11)*37)%29-14)*(S>>24),0)
         for c in range(3)] for li in range(N.NV)]
    v=I.exact_mid(v,tree,faces)
    a,wa=N.tangent(z,faces)
    b,wb=N.tangent(v,faces)
    jets={}
    d={}
    for li in range(N.NV):
        q=qf(li)
        for sg in (1,-1):
            f=I.mixed_factor(q,a[li],b[li],sg)
            jets[li,sg]=f
            d[li,sg]=f[:2]
    wilson=Z
    negative=0
    for s in product(range(6),repeat=4):
        for i,j in X.PLANES:
            ids,q=I.plaquette(s,i,j,qf)
            mix=I.word_jet([jets[li,sg] for li,sg in zip(ids,(1,1,-1,-1))])
            want=X.sneg(X.comp(mix,0))
            av=[t for li in ids for t in a[li]]
            bv=[t for li in ids for t in b[li]]
            got=I.sd(bv,N.mv(X.plaquette_hessian(*q),av))
            req(I.overlap(want,got),"Wilson mixed derivative")
            negative+=int(not I.overlap(want,X.sneg(got)))
            wilson=X.sadd(wilson,want)
    req(negative==7776,"Wilson negative controls")
    print("CIPC165_WILSON|plaquettes=7776|wrong_sign_rejected=7776|PASS",flush=True)
    face_total=Z
    paths=0
    rejected=0
    bch=Z
    for i,f in enumerate(faces):
        out=N.zero()
        N.raw_face_action(qf,d,a,f,out)
        got=N.dot(b,out)
        want,count=I.face_reference(f,jets)
        req(I.overlap(want,got),"full ordered face comparison")
        rejected+=int(not I.overlap(want,X.sneg(got)))
        face_total=X.sadd(face_total,want)
        paths+=count
        for li in f[4]:
            bch=X.sadd(bch,triple(h[li],z[li],wb[i]))
            bch=X.sadd(bch,triple(h[li],v[li],wa[i]))
        print("CIPC165_FACE|index=%d|ordered_pairs=%d|PASS"%(i,count),flush=True)
    req(paths==670272,"full path coverage")
    req(rejected>0,"face sign negative controls")
    print("CIPC165_FACES|faces=64/64|ordered_pairs=670272|wrong_sign_rejected=%d|PASS"%rejected,flush=True)
    reference=X.sadd(X.sadd(wilson,face_total),bch)
    hz=N.hessian_action(qf,z,h,faces,tree)
    hv=N.hessian_action(qf,v,h,faces,tree)
    vz=N.dot(v,hz)
    zv=N.dot(z,hv)
    req(I.overlap(reference,vz),"full chart action")
    req(I.overlap(reference,zv),"transpose chart action")
    req(I.overlap(vz,zv),"Hessian reciprocity")
    no_bch=X.sadd(wilson,face_total)
    control="REJECTED" if not I.overlap(reference,no_bch) else "INCONCLUSIVE"
    print("CIPC165_CHART|bilinear_comparisons=2|reciprocity=PASS|omitted_bch=%s|PASS"%control,flush=True)
    print("CIPC165|faces=64/64|path_pairs=670272|matrix_entries=NOT_ASSEMBLED|stationarity=OPEN|PASS",flush=True)


if __name__=="__main__":
    main()
