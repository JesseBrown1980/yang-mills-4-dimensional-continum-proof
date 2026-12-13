#!/usr/bin/env python3
"""CIPC156: one-square signed relative-pencil pilot, not a uniform certificate."""
from hashlib import sha256
from pathlib import Path
import sys
import ym4_vol14d3p_nonabelian_haug_floor as A
from cipc143_ordered_wilson import prod, ordered_hessian
from cipc153_augmented import native

X = A.X
Z = (0, 0)


def derivative(q, slot, colour):
    # q contains the two forward links and the two inverse links.
    gap = (1, 2, 2, 3)[slot]
    out = prod(q[:gap] + [X.E3[colour]] + q[gap:])
    return out if slot < 2 else tuple(-v for v in out[:4]) + (out[4],)


def derivative_columns(q):
    return [derivative(q, slot, c) for slot in range(4) for c in range(3)]


def gram_entry(a, b):
    v = Z
    for c in range(4):
        v = X.sadd(v, X.smul(X.comp(a, c), X.comp(b, c)))
    return v


def flat_control():
    q = [X.QONE] * 4
    d = derivative_columns(q)
    h = ordered_hessian(q)
    for a in range(12):
        for b in range(12):
            expected = (1 if a // 3 < 2 else -1) * (1 if b // 3 < 2 else -1)
            expected = expected * X.ONE if a % 3 == b % 3 else 0
            g = gram_entry(d[a], d[b])
            A.req(abs(g[0] - expected) <= g[1], "flat Gram signed entry")
            A.req(abs(h[a][b][0] - expected) <= h[a][b][1], "flat Hessian signed entry")
    # Omitting the inverse-link sign changes a forward/backward cross term.
    wrong = gram_entry(d[0], tuple(-v for v in d[6][:4]) + (d[6][4],))
    A.req(abs(wrong[0] + X.ONE) > wrong[1], "inverse sign negative control")
    print("CIPC156_FLAT|entries=144|inverse_sign_control=REJECTED|PASS", flush=True)


def plaquette(s, i, j, qf):
    si = tuple(a+b for a,b in zip(s,X.unit(i)))
    sj = tuple(a+b for a,b in zip(s,X.unit(j)))
    ids = [X.sidx(s)*4+i, X.sidx(si)*4+j, X.sidx(sj)*4+i, X.sidx(s)*4+j]
    q = [qf(ids[0]), qf(ids[1]), X.qconj(qf(ids[2])), X.qconj(qf(ids[3]))]
    return ids,q


def domain_control(qf):
    # cos(1/30) <= 1-1/(2*30^2)+1/(24*30^4).
    # Exact lower bound on the real quaternion component suffices.
    den=24*30**4
    num=den-12*30**2+1
    inside=outside=0
    for s0 in range(X.SIDE**4):
        s=[]
        n=s0
        for _ in range(4):
            s.append(n%X.SIDE)
            n//=X.SIDE
        s=tuple(reversed(s))
        for i,j in X.PLANES:
            _,q=plaquette(s,i,j,qf)
            p=prod(q)
            if (p[0]-p[4])*den>=num*X.ONE:
                inside+=1
            else:
                outside+=1
    A.req(inside+outside==7776,"plaquette coverage")
    print("CIPC156_DOMAIN|angle_upper_certified=%d|not_certified=%d|total=7776"%(inside,outside),flush=True)


def reference_rows(sq, cols, qf):
    """First derivative of the full ordered unit quaternion, in R^4.
    Its squared norm equals the covariant-curl Gram by unit multiplication.
    """
    index={}
    for k,col in enumerate(cols):
        for li,vec in col.items():
            for c,x in enumerate(vec):
                if x!=Z:
                    index.setdefault((li,c),[]).append((k,x))
    n=len(cols)
    out=[]
    for z in X.LOC:
        s=tuple(a+b for a,b in zip(sq.cent[0],z))
        ids,q=plaquette(s,sq.i,sq.j,qf)
        ds=derivative_columns(q)
        rows=[[Z]*n for _ in range(4)]
        for a in range(12):
            li,c=ids[a//3],a%3
            for k,x in index.get((li,c),[]):
                for u in range(4):
                    rows[u][k]=X.sadd(rows[u][k], X.smul(X.comp(ds[a],u),x))
        out.extend(rows)
    A.req(len(out)==324 and all(len(v)==n for v in out),"reference row coverage")
    return out


def scale_rule(rule, p, q):
    # Form q*H_aug - p*H_ref. Original base A,B have exact
    # global remainder -m*G; share-dependent terms sum to zero.
    # Therefore scale A,B by q-p and share terms by q.
    out=dict(rule)
    for name in ("A","B"):
        out[name]=[[ (q-p)*v for v in mat] for mat in rule[name]]
    for name in ("El","Ed"):
        out[name]=[[q*v for v in mat] for mat in rule[name]]
    for name in ("Cl","Cd"):
        out[name]=[[[q*v for v in mat] for mat in pair] for pair in rule[name]]
    return out


def relative_controls(p,q,rule,gram):
    scaled=scale_rule(rule,p,q)
    for k in range(len(gram)):
        A.req(sum(mat[k] for mat in scaled["A"]) ==
              -(q-p)*(1<<30)*gram[k],"scaled diagonal remainder")
    for mu in range(4):
        group=A.EGROUP[mu]
        for k in range(len(gram)):
            A.req(sum(scaled["B"][s][k] for s in group)==0,"scaled base edge sum")
            A.req(sum(scaled["El"][s][k] for s in group)==0,"scaled share edge sum")
            for role in range(2):
                A.req(sum(scaled["Cl"][s][role][k] for s in group)==0,"scaled share corner sum")
    return scaled


def main():
    flat_control()
    binary=str(Path(sys.argv[1]).resolve())
    atlas=Path(__file__).resolve().parent.parent/"docs/certificate-atlas"
    nv=A.read_field(atlas/A.FIELD)
    cache={}
    def qf(li):
        if li not in cache:
            cache[li]=X.qrat(nv[li])
        return cache[li]
    domain_control(qf)
    cols0=A.SQ.z_basis()
    geo=dict(LINKS=A.L.LINKS,cols=cols0,LOC=X.LOC,path_of=X.path_of,
             sidx=X.sidx,unit=X.unit,side=X.SIDE,Mc=X.MC,planes=X.PLANES)
    gint=[sum(ci.get(k,0)*v for k,v in cj.items()) for ci in cols0 for cj in cols0]
    rule,dsha=A.read_rule(atlas/A.DATA,gint)
    A.req(dsha==A.DATA_SHA,"rule pin")
    center=(1,0,0,1)
    pi=0
    sh=A.Shares(qf,geo)
    sq,faces=sh.square(center,pi)
    cols=sq.columns(faces)
    A.structure(faces,cols)
    own,six,lam=[],[],[]
    for k,(u,w,ax) in enumerate(A.EDGES):
        mu=X.PLANES[pi][ax]
        sx=sh.six(sq.Xc[u],mu)
        A.req(sum(1 for slot,v in sx if slot==pi*4+k)==1,"own slot")
        lk=[A.ball_sum([v[e] for slot,v in sx]) for e in range(3)]
        tot=A.face_total(qf,geo,faces[A.FACE_OF_EDGE[k]])
        A.req(all(abs(lk[e][0]-tot[e][0])<=lk[e][1]+tot[e][1] for e in range(3)),"share sum")
        own.append(sh.share(center,pi,k))
        six.append(sx)
        lam.append(lk)
    _,_,g,gr=A.square_form(qf,geo,center,pi,sh)
    rows=reference_rows(sq,cols,qf)
    ref,rr=X.cross_fast(rows,rows)
    del rows,cols
    print("CIPC156_REFERENCE|rows=324|upper_entries=4148640|PASS",flush=True)
    # Use a common denominator 5 for all candidates, so entries and
    # correction rules interpolate affinely. Each candidate is independent.
    weights={0:(1,1),1:(1,1),2:(1,1)}
    for p in (0,1,2):
        q=5
        scaled=relative_controls(p,q,rule,gint)
        o,d,den=A.corrections(scaled,pi,own,six,lam)
        del scaled
        # Construct directly in integer ball units. No whitening, no
        # separately estimated norm bound, and no new fitted correction.
        mat=[[5*a-p*b for a,b in zip(ga,ra)] for ga,ra in zip(g,ref)]
        rad=[[5*a+p*b for a,b in zip(ga,ra)] for ga,ra in zip(gr,rr)]
        blob,ck=A.piece_chq(mat,rad,o,d,den,pi,(0,0),weights)
        slack=native(binary,blob,ck)
        print("CIPC156_PIECE|block=1,0,0,1|plane=0,1|rho=%d/5|sha256=%s|slack=%d|PASS"%
              (p,sha256(blob).hexdigest(),slack),flush=True)
        del mat,rad,blob,o,d
    print("CIPC156|pieces=3|target=2/5|squares=1/96|uniform=OPEN|PASS",flush=True)


if __name__=="__main__":
    main()
