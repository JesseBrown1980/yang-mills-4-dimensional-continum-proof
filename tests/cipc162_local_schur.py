#!/usr/bin/env python3
"""CIPC162: exact positive cubic majorant Hessian-vector rows."""
from itertools import product, permutations
from collections import Counter
from pathlib import Path
import sys

NV=5184
W=46656
D=625*W
DP=(1,D,D*D,D*D*D)
LOC=tuple(product((-1,0,1),repeat=4))
BLOCKS=tuple(product(range(2),repeat=4))
PLANES=tuple((i,j) for i in range(4) for j in range(i+1,4))


def req(ok,why):
    if not ok:
        raise ValueError(why)


def idx(s,mu):
    n=0
    for x in s:
        n=6*n+x%6
    return 4*n+mu


def step(s,mu):
    return tuple(x+(i==mu) for i,x in enumerate(s))


def path(steps):
    s=[0]*4
    ids=[]
    for mu,sg in steps:
        if sg<0:
            s[mu]-=1
        ids.append((*s,mu))
        if sg>0:
            s[mu]+=1
    return tuple(ids)


def template(mu):
    out=Counter()
    count=0
    for z in LOC:
        conns=tuple(permutations(tuple((i,x) for i,x in enumerate(z) if x)))
        den=81*len(conns)**2
        req(W%den==0,"weight denominator")
        for p in conns:
            for q in conns:
                steps=p+((mu,1),)*3+tuple((i,-s) for i,s in reversed(q))
                ids=path(steps)
                req(len(ids)<=11,"path length")
                out[tuple(sorted(ids))]+=W//den
                count+=1
    req(count==10473 and sum(out.values())==W,"path coverage")
    return tuple(out.items())


def translated(root,li):
    return idx(tuple(x+y for x,y in zip(root,li[:4])),li[4])


def geometry():
    templates=[template(mu) for mu in range(4)]
    faces=[]
    crossing={}
    for block in BLOCKS:
        root=tuple(3*x for x in block)
        for mu in range(4):
            p=tuple((tuple(translated(root,i) for i in ids),w) for ids,w in templates[mu])
            k=len(faces)
            for z in LOC:
                if z[mu]==1:
                    li=idx(tuple(x+y for x,y in zip(root,z)),mu)
                    req(li not in crossing,"crossing partition")
                    crossing[li]=k
            faces.append(p)
    req(len(faces)==64 and len(crossing)==1728,"faces")
    incidence=[0]*NV
    for p in faces:
        for ids,w in p:
            for i in ids:
                incidence[i]+=w*len(ids)
    req(max(incidence)==685*W//81,"original weighted incidence")
    plaquettes=[(idx(s,i),idx(step(s,i),j),idx(step(s,j),i),idx(s,j))
                for s in product(range(6),repeat=4) for i,j in PLANES]
    req(len(plaquettes)==7776,"plaquette count")
    return faces,crossing,plaquettes


class Tape:
    """Forward value and directional derivative; reverse adjoint and derivative."""
    def __init__(self):
        self.val=[]
        self.der=[]
        self.ops=[]

    def node(self,v,d,op):
        i=len(self.val)
        self.val.append(v)
        self.der.append(d)
        self.ops.append(op)
        return i

    def leaf(self,v,d):
        return self.node(v,d,(0,0,0))

    def add(self,i,j):
        return self.node(self.val[i]+self.val[j],self.der[i]+self.der[j],(1,i,j))

    def mul(self,i,j):
        return self.node(self.val[i]*self.val[j],self.der[i]*self.val[j]+self.val[i]*self.der[j],(2,i,j))

    def scale(self,i,k):
        return self.node(k*self.val[i],k*self.der[i],(3,i,k))

    def reverse(self,roots):
        adj=[0]*len(self.val)
        dadj=[0]*len(self.val)
        for i in roots:
            adj[i]+=1
        for k in range(len(self.val)-1,-1,-1):
            op,i,j=self.ops[k]
            a,b=adj[k],dadj[k]
            if op==1:
                adj[i]+=a
                adj[j]+=a
                dadj[i]+=b
                dadj[j]+=b
            elif op==2:
                adj[i]+=a*self.val[j]
                adj[j]+=a*self.val[i]
                dadj[i]+=b*self.val[j]+a*self.der[j]
                dadj[j]+=b*self.val[i]+a*self.der[i]
            elif op==3:
                adj[i]+=a*j
                dadj[i]+=b*j
        return adj,dadj


def control():
    # F=x^3+2*x*y^2 at x=y=1, v=(3,5).
    t=Tape()
    x,y=t.leaf(1,3),t.leaf(1,5)
    f=t.add(t.mul(t.mul(x,x),x),t.scale(t.mul(x,t.mul(y,y)),2))
    a,b=t.reverse([f])
    req((a[x],a[y])==(5,4) and (b[x],b[y])==(38,32),"reverse HVP control")
    req(b[x]!=18,"mixed negative control")


def moments(paths,v):
    val=[0]*3
    der=[0]*3
    g=[{} for _ in range(3)]
    hv=[{} for _ in range(3)]
    for ids,w in paths:
        l=len(ids)
        u=sum(v[i] for i in ids)
        val[0]+=w*l
        val[1]+=w*l*l
        val[2]+=w*l*l*l
        c=(w,2*w*l,3*w*l*l)
        h=(0,2*w*u,6*w*l*u)
        for k in range(3):
            der[k]+=c[k]*u
        for i in ids:
            for k in range(3):
                g[k][i]=g[k].get(i,0)+c[k]
            if u:
                for k in (1,2):
                    hv[k][i]=hv[k].get(i,0)+h[k]
    return val,der,g,hv


def series(t,a,b):
    return (t.add(a[0],b[0]),
            t.add(t.add(a[1],b[1]),t.mul(a[0],b[0])),
            t.add(t.add(a[2],b[2]),t.add(t.mul(a[0],b[1]),t.mul(a[1],b[0]))))


def row_bound(geo,v):
    req(len(v)==NV and min(v)>=0,"direction")
    faces,crossing,plaquettes=geo
    t=Tape()
    leaves=[t.leaf(1,n) for n in v]
    fm=[]
    data=[]
    for paths in faces:
        val,der,g,hv=moments(paths,v)
        m=[t.leaf(x,y) for x,y in zip(val,der)]
        data.append((m,g,hv))
        x=[]
        for n in range(1,4):
            req(777*DP[n]%(625*W)==0,"integer recurrence")
            a=t.scale(m[n-1],777*DP[n]//(625*W))
            for k in range(1,n):
                req(6*DP[k]%(5*W)==0,"integer mixed recurrence")
                a=t.add(a,t.scale(t.mul(m[k-1],x[n-k-1]),6*DP[k]//(5*W)))
            x.append(a)
        x1,x2,x3=x
        x11=t.mul(x1,x1)
        fm.append((x1,t.add(x2,x11),t.add(t.add(x3,t.scale(t.mul(x1,x2),2)),t.mul(x11,x1))))
    links=[]
    for i in range(NV):
        a=t.scale(leaves[i],D)
        aa=t.mul(a,a)
        s=(a,aa,t.mul(aa,a))
        links.append(series(t,s,fm[crossing[i]]) if i in crossing else s)
    roots=[]
    ad_roots=[]
    for ids in plaquettes:
        p=links[ids[0]]
        for i in ids[1:]:
            p=series(t,p,links[i])
        roots.append(p[2])
        ad_roots.append(t.add(t.scale(t.mul(p[0],p[1]),30),p[2]))
    def finish(rs):
        adj,dadj=t.reverse(rs)
        out=[dadj[i] for i in leaves]
        for m,g,hv in data:
            for k,i in enumerate(m):
                for li,c in g[k].items():
                    out[li]+=dadj[i]*c
                for li,c in hv[k].items():
                    out[li]+=adj[i]*c
        req(min(out)>=0,"positive row envelope")
        req(sum(out)==2*sum(t.der[i] for i in rs),"Euler HVP identity")
        return out
    return finish(roots),finish(ad_roots)


def ceil_ratio(n,d):
    return (n+d-1)//d


def report(tag,a,b,den):
    print("%s|analytic_num=%d|analytic_den=%d|admissible_num=%d|admissible_den=%d|analytic_upper_2p40=%d|admissible_upper_2p40=%d|PASS"%
          (tag,max(a),DP[3]*den,max(b),30*DP[3]*den,
           ceil_ratio(max(a)*(1<<40),DP[3]*den),
           ceil_ratio(max(b)*(1<<40),30*DP[3]*den)),flush=True)


def main():
    control()
    geo=geometry()
    print("CIPC162_GEOMETRY|faces=64|ordered_pairs=670272|plaquettes=7776|incidence=685/81|PASS",flush=True)
    if len(sys.argv)==2:
        rows=Path(sys.argv[1]).read_text(encoding="ascii").splitlines()
        req(len(rows)==NV+1,"direction rows")
        den=int(rows[0])
        req(den>0,"direction scale")
        v=[]
        for row in rows[1:]:
            i,n=map(int,row.split())
            req(i==len(v) and n>=0,"direction row")
            v.append(n)
        a,b=row_bound(geo,v)
        report("CIPC162_DIRECTION",a,b,den)
        return
    req(len(sys.argv)==1,"usage")
    v=[0]*NV
    v[24]=1
    a,b=row_bound(geo,v)
    report("CIPC162_LOCAL|link=24",a,b,1)
    shift=3*6**3*4
    w=[0]*NV
    w[24+shift]=1
    c,d=row_bound(geo,w)
    req(all(a[i]==c[(i+shift)%NV] and b[i]==d[(i+shift)%NV] for i in range(NV)),"coarse translation")
    req(max(a)>0 and max(b)>0,"nonzero local control")
    print("CIPC162_TRANSLATION|rows=5184|exact_match=5184|PASS",flush=True)
    print("CIPC162|controls=PASS|candidate=OPEN|CONDITIONAL_PASS",flush=True)


if __name__=="__main__":
    main()
