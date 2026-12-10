"""CIPC148: independently ordered Wilson and face bases on one original square.
Shared transported basis, shares, geometry, ball primitives; no claim of independent corrections.
"""
from pathlib import Path
import sys
import ym4_vol14d3p_nonabelian_haug_floor as A
from cipc144_face_ordered import ordered_bases
X=A.X
Z=(0,0)


def contract_face(h,share,cols,active):
    # Direct sparse transpose contraction. No source face_part dependency.
    rows={}
    for (r,s),vals in h.items():
        v=Z
        for x,y in zip(share,vals):
            v=X.sadd(v,X.smul(x,y))
        rows.setdefault(s,[]).append((r,v))
    left={}
    right={}
    for a in active:
        d={}
        for li,vec in cols[a].items():
            for c,x in enumerate(vec):
                if x!=Z and li*3+c in rows:
                    d[li*3+c]=x
        left[a]=d
        out={}
        for s,x in d.items():
            for r,hv in rows[s]:
                out[r]=X.sadd(out.get(r,Z),X.smul(hv,x))
        right[a]=out
    return left,right


def main():
    atlas=Path(__file__).resolve().parent.parent/"docs/certificate-atlas"
    nv=A.read_field(atlas/A.FIELD)
    cache={}
    def qf(li):
        if li not in cache:
            cache[li]=X.qrat(nv[li])
        return cache[li]
    geo=dict(LINKS=A.L.LINKS,cols=A.SQ.z_basis(),LOC=X.LOC,path_of=X.path_of,
             sidx=X.sidx,unit=X.unit,side=X.SIDE,Mc=X.MC,planes=X.PLANES)
    center=(1,0,0,1)
    sh=A.Shares(qf,geo)
    sq,faces=sh.square(center,0)
    cols=sq.columns(faces)
    A.structure(faces,cols)
    # Compare independent projected face part to the original projected face part.
    # The Wilson part was independently compared in CIPC143.
    n=len(cols)
    ref=[]
    contractions=[]
    for f,(fu,mu,cl,rows,lri,bq,nv_) in enumerate(faces):
        block=sq.Xc[fu]
        norm=X.qconj(bq)
        h=ordered_bases(qf,tuple(3*v for v in block),mu,norm)
        ref.append(X.face_hessian_bases(qf,block,mu,norm,X.LOC,X.path_of,X.sidx,X.unit))
        active=[k for k in range(n) if k//720 in X.FACE_CORNERS[f]]
        contractions.append(contract_face(h,sh.sh[center,0][f],cols,active))
    g,gr=X.face_part(faces,sh.sh[center,0],ref,cols,list(range(n)))
    del ref
    count=0
    sign=0
    for a in range(n):
        for b in range(a,n):
            v=Z
            for left,right in contractions:
                if a not in left or b not in right:
                    continue
                c=r=0
                for k,(x,e) in left[a].items():
                    y,t=right[b].get(k,Z)
                    c+=x*y
                    r+=abs(x)*t+abs(y)*e+e*t
                v=X.sadd(v,(-(c>>X.P),(r>>X.P)+1))
            A.req(abs(v[0]-g[a][b])<=v[1]+gr[a][b],"projected face interval")
            if abs(v[0]+g[a][b])>v[1]+gr[a][b]:
                sign+=1
            count+=1
    A.req(count==4148640 and sign>0,"coverage")
    print("CIPC148|projected_face_entries=%d|sign_controls=%d|shares_and_basis=SHARED|PASS"%(count,sign),flush=True)


if __name__=="__main__":
    main()
