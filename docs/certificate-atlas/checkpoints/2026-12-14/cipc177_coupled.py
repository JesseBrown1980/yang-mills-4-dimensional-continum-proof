"""Two orthogonal spherical groups on one corrected face; exact signed jets.
Same input arguments as signed_slice.py (which replays CIPC175 on import).
"""
from itertools import combinations
from math import isqrt
import signed_slice as M

P,Q,R=253,257,201
S=M.S; Z=M.Z; O=M.O
B=2400000
M.req({P,Q,R}<=M.cl,'same crossing face')
a,b,c=(M.ax[i] for i in (P,Q,R));G=M.G
M.req(12*G*G*(a*a*b*b+a*a*c*c+b*b*c*c)<=B*B*a*a*b*b*c*c,'six-dimensional box ellipse')
r=M.rat(2,B);box=(-r[1],r[1]);unit=[tuple(int(i==j) for j in range(6)) for i in range(6)]

def compute(v):
    def stereo(d):
        t=[(box,M.rat(x),Z,Z) for x in d];n=M.js(Z)
        for a in t:n=M.ja(n,M.jm(a,a))
        d=M.ja(M.js(O),M.jscale(n,1,4))
        return tuple([M.jd(M.jb(M.js(O),M.jscale(n,1,4)),d)]+[M.jd(a,d) for a in t])
    motions={P:stereo(tuple(v[i]+v[i+3] for i in range(3))),Q:stereo(tuple(-v[i]+v[i+3] for i in range(3))),R:stereo(tuple(-2*v[i+3] for i in range(3)))}
    def motion(i):return motions.get(i,M.E[0])
    vals=[M.qmul(M.frame,M.qavg([M.qmul(M.qmul(p,M.qmul(motion(i),ej)),q) for p,i,q in M.terms])) for ej in M.E]
    A=[[vals[j+1][i+1] for j in range(3)] for i in range(3)];b=[M.jn(vals[0][i+1]) for i in range(3)];d=M.det(A)
    M.req(d[0][0]>0,'positive crossing determinant')
    x=[M.jd(M.det([[b[i] if j==k else A[i][j] for j in range(3)] for i in range(3)]),d) for k in range(3)]
    n=M.jr(M.ja(M.js(O),M.ja(M.ja(M.jm(x[0],x[0]),M.jm(x[1],x[1])),M.jm(x[2],x[2]))));w=tuple(M.jd(y,n) for y in [M.js(O)]+x)
    links={i:M.qmul(M.qmul(M.U[i],motion(i)),w) for i in M.cl}
    total=M.js(Z)
    for ids in M.plaq:
        q=M.E[0]
        for k,i in enumerate(ids):
            u=links.get(i,M.U[i]);q=M.qmul(q,u if k<2 else M.qc(u))
        total=M.jb(total,q[0])
    return tuple(2*x for x in total[2])

H={}
for i in range(6):H[i,i]=compute(unit[i])
for i,j in combinations(range(6),2):
    v=tuple(a+b for a,b in zip(unit[i],unit[j]));h=compute(v)
    H[i,j]=H[j,i]=M.idiv(M.sub(M.sub(h,H[i,i]),H[j,j]),2)
m=min((H[i,i][0]-sum(M.absmax(H[i,j]) for j in range(6) if j!=i))//(2 if i<3 else 6) for i in range(6))
M.req(m>0,'six-dimensional physical Hessian floor')
for i in range(6):
    for j in range(i,6):print(f'CIPC177_COUPLED_H|i={i}|j={j}|interval_2p40={M.report(H[i,j])}|json=0')
t=sum(M.absmax(H[i,j])**2 for i in range(3) for j in range(3,6));cap=isqrt(t//12);cap+=12*cap*cap<t
print(f'CIPC177_COUPLED|groups=338,339|dimension=6|box_axis=1/{B}|metric=2I,6I|hessian_entries=21|cross_entries=9|physical_floor_2p40={m*(1<<40)//S}|cross_norm_upper_2p40={M.ceildiv(cap*(1<<40),S)}|full_stationarity=OPEN|PASS|json=0')
