"""CIPC153: recombine separately reconstructed derivatives and recertify five pieces.
Shared fixture, transported coordinates, ball primitives, gradient shares, fitted corrections
and CHQ packing; alternative Wilson and face Hessian derivative/contraction routes.
"""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
import tempfile
import ym4_vol14d3p_nonabelian_haug_floor as A
from cipc143_ordered_wilson import ordered_hessian
from cipc144_face_ordered import ordered_bases
from cipc148_projected_face import contract_face

X=A.X
Z=(0,0)


def wilson_sparse(sq,cols,qf):
    idx={}
    for k,col in enumerate(cols):
        for li,vec in col.items():
            for c,x in enumerate(vec):
                if x!=Z:
                    idx.setdefault((li,c),[]).append((k,x))
    left=[[] for _ in cols]
    right=[]
    for z in X.LOC:
        s=tuple(a+b for a,b in zip(sq.cent[0],z))
        si=tuple(a+b for a,b in zip(s,X.unit(sq.i)))
        sj=tuple(a+b for a,b in zip(s,X.unit(sq.j)))
        ids=[sq.li(s,sq.i),sq.li(si,sq.j),sq.li(sj,sq.i),sq.li(s,sq.j)]
        q=[qf(ids[0]),qf(ids[1]),X.qconj(qf(ids[2])),X.qconj(qf(ids[3]))]
        h=ordered_hessian(q)
        support=[idx.get((li,c),[]) for li in ids for c in range(3)]
        for i in range(12):
            out={}
            row=len(right)
            for j in range(12):
                if h[i][j]==Z:
                    continue
                for k,x in support[j]:
                    out[k]=X.sadd(out.get(k,Z),X.smul(h[i][j],x))
            right.append(out)
            for k,x in support[i]:
                left[k].append((row,x))
    return left,right


def dot(left,right):
    c=r=0
    for k,(x,e) in left:
        y,t=right.get(k,Z)
        c+=x*y
        r+=abs(x)*t+abs(y)*e+e*t
    return c>>X.P,(r>>X.P)+1


def wilson_dot(left,right,b):
    # left contains derivative-row indices; right is indexed by derivative
    # row, then by projected column. It is not a column-major array.
    c=r=0
    for row,(x,e) in left:
        y,t=right[row].get(b,Z)
        c+=x*y
        r+=abs(x)*t+abs(y)*e+e*t
    return c>>X.P,(r>>X.P)+1


def indexing_control():
    s=1<<X.P
    # Three derivative rows, two projected columns. Column 1 takes the
    # entries of rows 0 and 2, not a lookup inside row 1.
    l=[(0,(2*s,0)),(2,(3*s,0))]
    rr=[{1:(5*s,0)},{0:(7*s,0)},{1:(11*s,0)}]
    expected=43*s
    A.req(wilson_dot(l,rr,1)[0]==expected,"Wilson row/column regression")
    A.req(dot(l,rr[1])[0]!=expected,"legacy indexing negative control")
    print("CIPC153_INDEX_CONTROL|correct=PASS|legacy=REJECTED",flush=True)


def native(binary,blob,ck):
    with tempfile.TemporaryDirectory() as td:
        p=Path(td)/"piece.chq"
        p.write_bytes(blob)
        out=subprocess.run([binary,str(p)],check=True,capture_output=True,text=True)
    ls=out.stdout.splitlines()
    A.req(len(ls)==2 and ls[0].startswith("CHOL|") and
          ls[1].startswith("CIPC141_RESIDUAL|least_slack="),"native schema")
    f=dict(t.split("=",1) for t in ls[0].split("|")[1:])
    slack=int(ls[1].split("=",1)[1])
    A.req(f==dict(n="2880",sigma=str(1<<31),tau=str(1<<30),chol_bits="32",
                  checksum=str(ck),certified="1",least_slack_bits=str(slack.bit_length()))
          and slack>=1<<61,"native binding")
    return slack


def main():
    indexing_control()
    binary=str(Path(sys.argv[1]).resolve())
    atlas=Path(__file__).resolve().parent.parent/"docs/certificate-atlas"
    nv=A.read_field(atlas/A.FIELD)
    cache={}
    def qf(li):
        if li not in cache:
            cache[li]=X.qrat(nv[li])
        return cache[li]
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
    o,d,den=A.corrections(rule,pi,own,six,lam)
    sq,faces,g,gr=A.square_form(qf,geo,center,pi,sh)
    left,right=wilson_sparse(sq,cols,qf)
    contractions=[]
    n=len(cols)
    for f,(fu,mu,cl,rows,lri,bq,nv_) in enumerate(faces):
        h=ordered_bases(qf,tuple(3*v for v in sq.Xc[fu]),mu,X.qconj(bq))
        active=[k for k in range(n) if k//720 in X.FACE_CORNERS[f]]
        contractions.append(contract_face(h,sh.sh[center,pi][f],cols,active))
        del h
    count=0
    for a in range(n):
        for b in range(a,n):
            v=wilson_dot(left[a],right,b)
            for l,r in contractions:
                if a in l and b in r:
                    c,e=dot(l[a].items(),r[b])
                    v=X.sadd(v,(-c,e))
            A.req(abs(v[0]-g[a][b])<=v[1]+gr[a][b],
                  "augmented interval a=%d b=%d delta=%d radius=%d" %
                  (a,b,abs(v[0]-g[a][b]),v[1]+gr[a][b]))
            g[a][b]=g[b][a]=v[0]
            gr[a][b]=gr[b][a]=v[1]
            count+=1
    A.req(count==4148640,"coverage")
    print("CIPC153_AUGMENTED|entries=%d|PASS"%count,flush=True)
    del left,right,contractions
    weights={0:(1,1),1:(841,840),2:(354481,352800)}
    seen=set()
    for sg in A.PATTERNS:
        blob,ck=A.piece_chq(g,gr,o,d,den,pi,sg,weights)
        slack=native(binary,blob,ck)
        A.req(sg not in seen,"duplicate")
        seen.add(sg)
        print("CIPC153_PIECE|pattern=%d,%d|sha256=%s|slack=%d|PASS"%
              (sg[0],sg[1],sha256(blob).hexdigest(),slack),flush=True)
        del blob
    A.req(seen==set(A.PATTERNS),"patterns")
    print("CIPC153|entries=4148640|pieces=5|corrections_and_basis=SHARED|PASS",flush=True)


if __name__=="__main__":
    main()
