"""Independent ordered products for the three face-Hessian components.
Shares source geometry, quaternion-ball arithmetic and reference face normalizer.
Does not share the prefix-conjugate middle-product identity under test.
"""
from itertools import permutations
from pathlib import Path
import sys
import ym4_vol14d3p_nonabelian_haug_floor as A

X = A.X


def prod(factors):
    q = X.QONE
    for f in factors:
        q = X.qmul(q, f)
    return q


def ordered_bases(qf, start, mu, normalizer):
    out = {}
    def add(key, vals):
        old = out.get(key)
        out[key] = vals if old is None else [X.sadd(a,b) for a,b in zip(old,vals)]
    for z in X.LOC:
        conns = sorted(set(permutations(X.path_of(z))))
        den = 81*len(conns)**2
        for p in conns:
            for q in conns:
                steps = list(p)+[(mu,1)]*3+[(m,-s) for m,s in reversed(q)]
                pos = start
                links,signs,factors,gaps = [],[],[],[]
                for m,s in steps:
                    if s == -1:
                        pos = tuple(a-b for a,b in zip(pos,X.unit(m)))
                    li = X.sidx(pos)*4+m
                    gaps.append(len(factors)+(1 if s==1 else 0))
                    links.append(li)
                    signs.append(s)
                    factors.append(qf(li) if s==1 else X.qconj(qf(li)))
                    if s == 1:
                        pos = tuple(a+b for a,b in zip(pos,X.unit(m)))
                n = len(links)
                cp = prod([normalizer]+factors)
                diag = [(-cp[c+1]//den,cp[4]//den+1) for c in range(3)]
                for i in range(n):
                    for a in range(3):
                        k = links[i]*3+a
                        add((k,k),diag)
                for i in range(n):
                    gi = gaps[i]
                    left = prod([normalizer]+factors[:gi])
                    for j in range(i+1,n):
                        gj = gaps[j]
                        middle = prod(factors[gi:gj])
                        tail = prod(factors[gj:])
                        for a in range(3):
                            v = X.qmul(X.qmul(left,X.E3[a]),middle)
                            for b in range(3):
                                w = X.qmul(X.qmul(v,X.E3[b]),tail)
                                val = [(w[c+1]*signs[i]*signs[j]//den,w[4]//den+1) for c in range(3)]
                                k,l = links[i]*3+a,links[j]*3+b
                                add((k,l),val)
                                add((l,k),val)
    return out


def main():
    f = int(sys.argv[1])
    A.req(0<=f<4,"face")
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
    fu,mu,cl,rows,lri,bq,nv_=faces[f]
    block=sq.Xc[fu]
    norm=X.qconj(bq)
    actual=ordered_bases(qf,tuple(3*v for v in block),mu,norm)
    ref=X.face_hessian_bases(qf,block,mu,norm,X.LOC,X.path_of,X.sidx,X.unit)
    A.req(set(actual)==set(ref),"support mismatch")
    checked=0
    neg=0
    for key,a in actual.items():
        b=ref[key]
        for u,v in zip(a,b):
            A.req(abs(u[0]-v[0])<=u[1]+v[1],"face Hessian interval mismatch")
            checked+=1
            if abs(u[0]+v[0])>u[1]+v[1]:
                neg+=1
    A.req(checked>0 and neg>0,"coverage")
    print("CIPC144|face=%d|support=%d|components=%d|sign_controls=%d|projected_face=OPEN|PASS" %
          (f,len(actual),checked,neg),flush=True)


if __name__=="__main__":
    main()
