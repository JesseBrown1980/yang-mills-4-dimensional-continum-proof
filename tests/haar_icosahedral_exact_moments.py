#!/usr/bin/env python3
"""Exact 600-cell Haar moment certificate over Z[phi], phi^2=phi+1."""
from itertools import permutations, product
from math import prod

def req(ok,why):
    if not ok:
        raise ValueError(why)

def mul(x,y):
    a,b=x
    c,d=y
    return a*c+b*d,a*d+b*c+b*d

def scale(x,n):
    return n*x[0],n*x[1]

def nodes():
    z=(0,0)
    u=(1,0)
    p=(0,1)
    q=(-1,1)
    pts=set()
    for i in range(4):
        for s in (-1,1):
            pts.add(tuple((2*s,0) if i==j else z for j in range(4)))
    for ss in product((-1,1),repeat=4):
        pts.add(tuple((s,0) for s in ss))
    for perm in permutations(range(4)):
        if sum(perm[i]>perm[j] for i in range(4) for j in range(i+1,4))%2:
            continue
        for ss in product((-1,1),repeat=3):
            base=(z,scale(u,ss[0]),scale(p,ss[1]),scale(q,ss[2]))
            pts.add(tuple(base[i] for i in perm))
    req(len(pts)==120,"nodes")
    for v in pts:
        t=[mul(x,x) for x in v]
        req((sum(x[0] for x in t),sum(x[1] for x in t))==(4,0),"unit norm")
    return sorted(pts)

def powers(pts):
    out=[]
    for v in pts:
        row=[]
        for x in v:
            ps=[(1,0)]
            for _ in range(12):
                ps.append(mul(ps[-1],x))
            row.append(ps)
        out.append(row)
    return out

def moment(pp,e):
    a=b=0
    for v in pp:
        t=(1,0)
        for j,k in enumerate(e):
            t=mul(t,v[j][k])
        a+=t[0]
        b+=t[1]
    return a,b

def verify(pp,e):
    a,b=moment(pp,e)
    d=sum(e)
    den=120*(1<<d)
    if any(k%2 for k in e):
        return a==b==0
    k=d//2
    hn=prod(prod(range(1,n,2)) for n in e)
    hd=prod(range(4,4+2*k,2))
    return b==0 and a*hd==den*hn

def main():
    pts=nodes()
    pp=powers(pts)
    count=0
    for e in product(range(12),repeat=4):
        if sum(e)<=11:
            req(verify(pp,e),"Haar moment "+str(e))
            count+=1
    bad=[e for e in product(range(13),repeat=4) if sum(e)==12 and not verify(pp,e)]
    req(count==1365 and len(bad)==84,"exact cutoff")
    req(bad[0]==(0,0,0,12) and moment(pp,bad[0])==(15960,0),"negative control")
    print("HAAR_2I|nodes=120|unit_nodes=120|degree_le_11_moments=1365/1365|degree12_mismatches=84|PASS")

if __name__=="__main__":
    main()
