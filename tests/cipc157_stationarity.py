#!/usr/bin/env python3
"""CIPC157: exact fixture admissibility and constrained first-variation audit."""
from itertools import product
from math import isqrt
from pathlib import Path
import ym4_vol14d3p_nonabelian_haug_floor as A
from cipc156_signed_relative import plaquette, derivative_columns

X=A.X
Z=(0,0)


def qexact(n):
    d=1<<40
    a,b,c=n
    nn=a*a+b*b+c*c
    return d*d-nn,2*d*a,2*d*b,2*d*c,d*d+nn


def mul(a,b):
    x,y,z,w,d=a
    t,u,v,s,e=b
    return (x*t-y*u-z*v-w*s,x*u+y*t+z*s-w*v,
            x*v-y*s+z*t+w*u,x*s+y*v-z*u+w*t,d*e)


def conj(q):
    return q[0],-q[1],-q[2],-q[3],q[4]


def plus(s,m):
    return tuple(v+(i==m) for i,v in enumerate(s))


def ids(s,i,j):
    return (X.sidx(s)*4+i,X.sidx(plus(s,i))*4+j,
            X.sidx(plus(s,j))*4+i,X.sidx(s)*4+j)


def domain(nv):
    links=[qexact(n) for n in nv]
    A.req(len(links)==5184,"links")
    A.req(all(sum(t*t for t in q[:4])==q[4]*q[4] for q in links),"unit links")
    tree=set()
    for block in X.COARSE:
        root=tuple(3*v for v in block)
        for offset in X.LOC:
            pos=list(root)
            for axis,sg in X.path_of(offset):
                if sg<0:
                    pos[axis]-=1
                tree.add(X.sidx(pos)*4+axis)
                if sg>0:
                    pos[axis]+=1
    A.req(len(tree)==1280 and all(nv[i]==(0,0,0) for i in tree),"tree gauge")
    lower_num=24*30**4-12*30**2+1
    lower_den=24*30**4
    worst=None
    key=None
    count=0
    for s in product(range(6),repeat=4):
        for i,j in X.PLANES:
            a,b,c,d=ids(s,i,j)
            q=mul(mul(mul(links[a],links[b]),conj(links[c])),conj(links[d]))
            A.req(sum(t*t for t in q[:4])==q[4]*q[4],"unit plaquette")
            A.req(q[0]*lower_den>=q[4]*lower_num,"outside or inconclusive angle")
            if worst is None or q[0]*worst[4]<worst[0]*q[4]:
                worst,key=q,(*s,i,j)
            count+=1
    A.req(count==7776 and key==(0,1,4,3,1,2),"exact minimum")
    # Negative control: replace the real component by zero at the minimum.
    A.req(0*lower_den<worst[4]*lower_num,"angle negative control")
    print("CIPC157_DOMAIN|unit_links=5184|tree_links=1280|plaquettes=7776|worst=0,1,4,3,1,2|PASS",flush=True)
    return tree


def gradient(qf):
    g=[[Z for _ in range(3)] for _ in range(5184)]
    checked=0
    for s in product(range(6),repeat=4):
        for i,j in X.PLANES:
            li,q=plaquette(s,i,j,qf)
            ds=derivative_columns(q)
            ref=X.plaquette_grad(*q)
            for k in range(4):
                for a in range(3):
                    t=ds[3*k+a]
                    v=(-t[0],t[4])
                    rr=ref[k][a]
                    A.req(abs(v[0]-rr[0])<=v[1]+rr[1],"independent gradient comparison")
                    g[li[k]][a]=X.sadd(g[li[k]][a],v)
                    checked+=1
    A.req(checked==93312,"gradient entries")
    print("CIPC157_GRADIENT|ordered_entries=93312|links=5184|PASS",flush=True)
    return g


def residual(qf,g,tree):
    # Normalized derivative L. Compute lambda=L R inverse transpose R* g.
    # h=g-L*lambda is orthogonal to the uniform crossing lift, by construction.
    h=[v[:] for v in g]
    face_count=0
    crossings=[]
    for block in X.COARSE:
        root=tuple(3*v for v in block)
        for mu in range(4):
            _,nV,rows=X.face_row(qf,block,mu,X.LOC,X.path_of,X.sidx,X.unit)
            A.req((nV[0]-nV[1])*32>=31*X.ONE,"mean length")
            cl=[X.sidx(tuple(a+b for a,b in zip(root,z)))*4+mu for z in X.LOC if z[mu]==1]
            crossings.extend(cl)
            lr=[[Z for _ in range(3)] for _ in range(3)]
            gs=[Z for _ in range(3)]
            for li in cl:
                for a in range(3):
                    gs[a]=X.sadd(gs[a],g[li][a])
                    for c in range(3):
                        lr[c][a]=X.sadd(lr[c][a],rows[li][c][a])
            inv=X.inv3(lr)
            lam=[]
            for c in range(3):
                v=Z
                for a in range(3):
                    v=X.sadd(v,X.smul(inv[a][c],gs[a]))
                lam.append(v)
            for li,row in rows.items():
                for a in range(3):
                    v=Z
                    for c in range(3):
                        v=X.sadd(v,X.smul(row[c][a],lam[c]))
                    h[li][a]=X.ssub(h[li][a],v)
            face_count+=1
            print("CIPC157_FACE|block=%s|mu=%d|inverse=ENCLOSED"%(",".join(map(str,block)),mu),flush=True)
    A.req(face_count==64 and len(crossings)==len(set(crossings))==1728,"face partition")
    for i in range(0,len(crossings),27):
        for a in range(3):
            v=Z
            for li in crossings[i:i+27]:
                v=X.sadd(v,h[li][a])
            A.req(abs(v[0])<=v[1],"R transpose residual enclosure")
    # On tree-zero links h is exactly in ker R*. Thus its Euclidean norm
    # equals the norm of T*grad S on the Z coordinate space.
    lo=hi=mx=0
    components=0
    for li,vec in enumerate(h):
        if li in tree:
            continue
        for c,r in vec:
            a=max(0,abs(c)-r)
            b=abs(c)+r
            lo+=a*a
            hi+=b*b
            mx=max(mx,b)
            components+=1
    A.req(components==11712 and lo<=hi,"residual coverage")
    scale=1<<40
    # Return exact enclosing integers for norm times 2^40.
    lower=isqrt(lo*scale*scale)//X.ONE
    upper=(isqrt(hi*scale*scale)+X.ONE)//X.ONE
    max_upper=(mx*scale+X.ONE-1)//X.ONE
    print("CIPC157_RESIDUAL|faces=64|components=11712|zero_crossing_sums=192|norm_lower_2p40=%d|norm_upper_2p40=%d|max_component_upper_2p40=%d|stationarity=%s|PASS"%
          (lower,upper,max_upper,"EXCLUDED" if lo>0 else "UNRESOLVED"),flush=True)


def main():
    atlas=Path(__file__).resolve().parent.parent/"docs/certificate-atlas"
    nv=A.read_field(atlas/A.FIELD)
    tree=domain(nv)
    cache={}
    def qf(li):
        if li not in cache:
            cache[li]=X.qrat(nv[li])
        return cache[li]
    residual(qf,gradient(qf),tree)


if __name__=="__main__":
    main()
