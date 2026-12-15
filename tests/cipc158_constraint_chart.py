#!/usr/bin/env python3
"""CIPC158: exact rational clearance and conditional chart constants."""
from itertools import product
from hashlib import sha256
from pathlib import Path


def req(ok,why):
    if not ok:
        raise ValueError(why)


def mul(a,b):
    x,y,z,w,d=a
    t,u,v,s,e=b
    return (x*t-y*u-z*v-w*s,x*u+y*t+z*s-w*v,
            x*v-y*s+z*t+w*u,x*s+y*v-z*u+w*t,d*e)


def conj(a):
    return a[0],-a[1],-a[2],-a[3],a[4]


def idx(s):
    n=0
    for v in s:
        n=6*n+v%6
    return n


def plus(s,i):
    return tuple(v+(j==i) for j,v in enumerate(s))


def clearance():
    p=Path(__file__).resolve().parent.parent/"docs/certificate-atlas/FIXTURE-YM4-VOL14D3P-GOPT-V4-RATIONAL-20261208.txt"
    raw=p.read_bytes()
    req(sha256(raw).hexdigest()=="1ec8f616970c5637f16c4942812c3c7dc47b4ce2af9a3686e8edf13d5ebfaf80","source")
    links=[]
    D=1<<40
    for row in raw.decode().splitlines()[1:]:
        i,x,y,z=map(int,row.split())
        req(i==len(links),"link index")
        nn=x*x+y*y+z*z
        q=(D*D-nn,2*D*x,2*D*y,2*D*z,D*D+nn)
        req(sum(t*t for t in q[:4])==q[4]*q[4],"unit link")
        links.append(q)
    req(len(links)==5184,"link count")
    # a=1/30-1/50000, exact rational cosine upper bound.
    a,b=50000-30,30*50000
    cnum=24*b**4-12*a*a*b*b+a**4
    cden=24*b**4
    count=0
    worst=None
    site=None
    for s in product(range(6),repeat=4):
        for i in range(4):
            for j in range(i+1,4):
                q=mul(mul(mul(links[4*idx(s)+i],links[4*idx(plus(s,i))+j]),
                          conj(links[4*idx(plus(s,j))+i])),conj(links[4*idx(s)+j]))
                req(sum(t*t for t in q[:4])==q[4]*q[4],"unit plaquette")
                req(q[0]*cden>=q[4]*cnum,"clearance")
                if worst is None or q[0]*worst[4]<worst[0]*q[4]:
                    worst=q
                    site=(*s,i,j)
                count+=1
    req(count==7776 and site==(0,1,4,3,1,2),"coverage")
    # More ambitious clearance 1/30000 fails this sufficient cosine test.
    a,b=30000-30,30*30000
    req(worst[0]*24*b**4<worst[4]*(24*b**4-12*a*a*b*b+a**4),"stronger clearance control")
    print("CIPC158_CLEARANCE|links=5184|plaquettes=7776|margin=1/50000|stronger_control=REJECTED|PASS")


def constants():
    kn,kd=2592,2303
    req(685<9*81,"Q<9")
    # kappa / (1-3*kappa/100) < 6/5
    den=100*kd-3*kn
    req(den>0 and 5*100*kn<6*den,"face inverse")
    req(2*3*kn<7*kd,"BCH factor")
    req(92<20*5,"plaquette change")
    req(11*23*32<31*5*100,"positive real mean")
    req(20*50000==1000000,"ball radius")
    h,s=17408968,1<<40
    # 1/300 - 7 h/s > 1/320
    req((320-300)*s>7*h*300*320,"chart Hessian")
    req(320*h*1000000>s,"coarse Newton bound does not fit radius")
    print("CIPC158_CHART|radius=1/1000000|face_inverse_le=6/5|curvature_change_le=20r|hessian_floor=1/320|newton_radius_gate=OPEN|CONDITIONAL_PASS")


if __name__=="__main__":
    clearance()
    constants()
