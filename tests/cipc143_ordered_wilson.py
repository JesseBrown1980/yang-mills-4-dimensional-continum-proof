"""CIPC143: independent ordered plaquette derivatives and projected Wilson contraction.
Shared source fixture, transported columns, and scalar-ball primitives; face Hessian is not reconstructed here.
"""
from pathlib import Path
import sys
import ym4_vol14d3p_nonabelian_haug_floor as A

X=A.X
Z=(0,0)


def prod(items):
    q=X.QONE
    for item in items:
        q=X.qmul(q,item)
    return q


def ordered_hessian(links):
    # Right generators on forward links, left negative generators on backward links.
    gaps=(1,2,2,3)
    signs=(1,1,-1,-1)
    h=[[Z for _ in range(12)] for _ in range(12)]
    base=prod(links)
    for a in range(12):
        h[a][a]=(base[0],base[4])
        for b in range(a+1,12):
            u,c=divmod(a,3)
            v,d=divmod(b,3)
            if u==v:
                continue
            seq=[]
            for gap in range(5):
                if gaps[u]==gap:
                    seq.append(X.E3[c])
                if gaps[v]==gap:
                    seq.append(X.E3[d])
                if gap<4:
                    seq.append(links[gap])
            q=prod(seq)
            val=(-signs[u]*signs[v]*q[0],q[4])
            h[a][b]=h[b][a]=val
    return h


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
    sh=A.Shares(qf,geo)
    sq,faces=sh.square((1,0,0,1),0)
    cols=sq.columns(faces)
    A.structure(faces,cols)
    w,v=X.wilson_rows(sq,cols)
    g,gr=X.cross_fast(w,v)
    del w,v
    n=len(cols)
    # Independently gather columns by (link,colour); gather ordered derivative rows.
    index={}
    for k,col in enumerate(cols):
        for li,vec in col.items():
            for c,x in enumerate(vec):
                if x!=Z:
                    index.setdefault((li,c),[]).append((k,x))
    left=[[] for _ in cols]
    right=[]
    checks=0
    negative=0
    for z in geo["LOC"]:
        s=tuple(a+b for a,b in zip(sq.cent[0],z))
        si=tuple(a+b for a,b in zip(s,X.unit(sq.i)))
        sj=tuple(a+b for a,b in zip(s,X.unit(sq.j)))
        ids=[sq.li(s,sq.i),sq.li(si,sq.j),sq.li(sj,sq.i),sq.li(s,sq.j)]
        q=[qf(ids[0]),qf(ids[1]),X.qconj(qf(ids[2])),X.qconj(qf(ids[3]))]
        h=ordered_hessian(q)
        ref=X.plaquette_hessian(*q)
        for i in range(12):
            for j in range(12):
                a,b=h[i][j],ref[i][j]
                A.req(abs(a[0]-b[0])<=a[1]+b[1],"ordered Hessian")
                checks+=1
                if abs(a[0]+b[0])>a[1]+b[1]:
                    negative+=1
        support=[index.get((li,c),[]) for li in ids for c in range(3)]
        for i in range(12):
            row=len(right)
            out={}
            for j in range(12):
                if h[i][j]==Z:
                    continue
                for k,x in support[j]:
                    out[k]=X.sadd(out.get(k,Z),X.smul(h[i][j],x))
            right.append(out)
            for k,x in support[i]:
                left[k].append((row,x))
    count=0
    for a in range(n):
        for b in range(a,n):
            center=radius=0
            # Direct unsymmetrized bilinear contraction, exact product numerators.
            for row,(c,r) in left[a]:
                d,t=right[row].get(b,Z)
                center+=c*d
                radius+=abs(c)*t+abs(d)*r+r*t
            c=center>>X.P
            r=(radius>>X.P)+1
            A.req(abs(c-g[a][b])<=r+gr[a][b],"projected Wilson interval")
            count+=1
    A.req(count==4148640 and checks==11664 and negative>0,"coverage")
    print("CIPC143|plaquette_entries=%d|projected_entries=%d|sign_controls_detected=%d|face_Hessian=OPEN|PASS" %
          (checks,count,negative),flush=True)


if __name__=="__main__":
    main()
