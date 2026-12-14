"""Outward-rounded integer Taylor jets for a constrained crossing pair.
Certifies directional, not mixed/operator, curvature over a closed segment.
"""
from itertools import product, permutations, combinations
from math import isqrt
from pathlib import Path
from hashlib import sha256
import sys
S=1<<80
Z=(0,0); O=(S,S)
def req(ok,msg):
    if not ok: raise ValueError(msg)
def ceildiv(a,b): return -((-a)//b)
def add(a,b): return a[0]+b[0],a[1]+b[1]
def neg(a): return -a[1],-a[0]
def sub(a,b): return add(a,neg(b))
def mul(a,b):
    if a==Z or b==Z:return Z
    if a==O:return b
    if b==O:return a
    v=[x*y for x in a for y in b];return min(v)//S,ceildiv(max(v),S)
def div(a,b):
    req(b[0]>0 or b[1]<0,'division excludes zero')
    return mul(a,(S*S//b[1],ceildiv(S*S,b[0])))
def sqrt(a):
    req(a[0]>0,'positive sqrt');h=isqrt(a[1]*S);return isqrt(a[0]*S),h+(h*h<a[1]*S)
def rat(a,b=1):return a*S//b,ceildiv(a*S,b)
def isum(xs):
    out=Z
    for x in xs:out=add(out,x)
    return out
def js(a):return (a,Z,Z,Z)
def ja(a,b):return tuple(add(x,y) for x,y in zip(a,b))
def jn(a):return tuple(neg(x) for x in a)
def jb(a,b):return ja(a,jn(b))
def jm(a,b):
    if a[1:]==(Z,Z,Z):return tuple(mul(a[0],x) for x in b)
    if b[1:]==(Z,Z,Z):return tuple(mul(b[0],x) for x in a)
    return tuple(isum(mul(a[i],b[k-i]) for i in range(k+1)) for k in range(4))
def jd(a,b):
    q=[]
    for k in range(4):q.append(div(sub(a[k],isum(mul(b[i],q[k-i]) for i in range(1,k+1))),b[0]))
    return tuple(q)
def jr(a):
    q=[sqrt(a[0])]
    for k in range(1,4):q.append(div(sub(a[k],isum(mul(q[i],q[k-i]) for i in range(1,k))),add(q[0],q[0])))
    return tuple(q)
def jscale(a,n,d=1):return jm(a,js(rat(n,d)))
def qmul(a,b):
    w,x,y,z=a;v,i,j,k=b
    return (jb(jb(jb(jm(w,v),jm(x,i)),jm(y,j)),jm(z,k)),ja(ja(jm(w,i),jm(x,v)),jb(jm(y,k),jm(z,j))),ja(ja(jm(w,j),jm(y,v)),jb(jm(z,i),jm(x,k))),ja(ja(jm(w,k),jm(z,v)),jb(jm(x,j),jm(y,i))))
def qc(a):return (a[0],jn(a[1]),jn(a[2]),jn(a[3]))
def qa(a,b):return tuple(ja(x,y) for x,y in zip(a,b))
def qavg(qs):
    n=len(qs);out=tuple(js(Z) for _ in range(4))
    for q in qs:out=qa(out,q)
    return tuple(jscale(x,1,n) for x in out)
E=[tuple(js(O if i==j else Z) for i in range(4)) for j in range(4)]
def det(a):
    v=js(Z)
    for p in permutations(range(3)):
        term=jm(jm(a[0][p[0]],a[1][p[1]]),a[2][p[2]])
        v=jb(v,term) if sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))%2 else ja(v,term)
    return v
def idx(s,m):
    n=0
    for x in s:n=6*n+x%6
    return 4*n+m
def step(s,m):return tuple(x+(i==m) for i,x in enumerate(s))
def cross(i):return ((i//4//((216,36,6,1)[i%4]))%6)%3==1
# Original ZIP authenticated as bytes; extracted input independently hash-checked.
def read_input(directory, archive):
    req(sha256(Path(archive).read_bytes()).hexdigest()=='bb9af6c67220f3758377e43d4d6d3a9f215ab69e096e06cb07959d5a83d99e7f','original archive')
    p=Path(directory)
    manifest=p.joinpath('SHA256SUMS').read_bytes()
    req(sha256(manifest).hexdigest()=='52c0ab34bb54b716cf24f62c2ed00eaf53e8aacd4980acf385607c1cc8270bb2','manifest pin')
    names=set()
    for row in manifest.decode('ascii').splitlines():
        h,name=row.split()
        req(name not in names and sha256(p.joinpath(name).read_bytes()).hexdigest()==h,'input member')
        names.add(name)
    req(names=={'COMMIT.hbp','SOURCES.sha256','INPUT.sha256','ROWS.hbp','CANDIDATE.hbp','MAGNITUDES.hbp','FIELD-BALLS.hbp'},'coverage')
    raw=p.joinpath('FIELD-BALLS.hbp').read_bytes()
    req(sha256(raw).hexdigest()=='47505e47ae3391469f406e5cdc2f612478c92df28668d402dec14c7a598a90c1','field pin')
    req(p.joinpath('COMMIT.hbp').read_bytes().strip()==b'fa47bd51b383ce263e3d9b10ce950a242c590b01','commit')
    req(b'CIPC170_SELECTED|fraction=1/1|lower_2p40=152301|upper_2p40=152302|linear_full_upper_2p40=152301|sha256=47505e47ae3391469f406e5cdc2f612478c92df28668d402dec14c7a598a90c1|PASS' in p.joinpath('ROWS.hbp').read_bytes().splitlines(),'residual binding')
    return raw

raw=read_input(sys.argv[1],sys.argv[2])
rows=raw.splitlines();req(int(rows[0])==S and len(rows)==5185,'schema');U=[]
for i,row in enumerate(rows[1:]):
    j,*v,r=map(int,row.split());req(j==i and len(v)==4 and r>=0,'row');U.append(tuple(js((x-r,x+r)) for x in v))
axes=Path(sys.argv[3]).read_bytes();req(sha256(axes).hexdigest()=='889ac1f54654295df2235eaeb1160da766812de2b6f29fc97ff822466b351eb9','graded axis pin');a=axes.splitlines();G=int(a[0]);ax=[int(r.split()[1]) for r in a[1:]]
P,Q=253,257;den=300000;req(G*G*(ax[P]**2+ax[Q]**2)<=den*den*ax[P]**2*ax[Q]**2,'ellipse')
root=(0,0,3,3);mu=1;loc=list(product((-1,0,1),repeat=4));cl={idx(tuple(x+y for x,y in zip(root,z)),mu) for z in loc if z[mu]==1};req(len(cl)==27 and P in cl and Q in cl and all(cross(i) for i in cl),'crossing pair')
def word(start,steps):
    pos=list(start);q=E[0]
    for m,sg in steps:
        if sg<0:pos[m]-=1
        i=idx(pos,m);req(not cross(i),'connector crosses');q=qmul(q,U[i] if sg>0 else qc(U[i]))
        if sg>0:pos[m]+=1
    return q
# Verify all 64 face crossing ownership and every connector path stays internal.
# This proves only the selected face sees the changed crossing links.
owners={};other_cross=0;connector_paths=0
for block in product(range(2),repeat=4):
    rr=tuple(3*x for x in block)
    for mm in range(4):
        cc={idx(tuple(x+y for x,y in zip(rr,z)),mm) for z in loc if z[mm]==1}
        req(len(cc)==27 and not (set(owners)&cc),'face partition')
        for i in cc:owners[i]=(block,mm)
        for z in loc:
            start=tuple(x+y for x,y in zip(rr,z));end=tuple(x+3*(i==mm) for i,x in enumerate(start));mid=[idx(tuple(x+k*(i==mm) for i,x in enumerate(start)),mm) for k in range(3)]
            req(sum(cross(i) for i in mid)==1 and mid[1-z[mm]] in cc,'global middle geometry')
            for path in permutations(tuple((i,x) for i,x in enumerate(z) if x)):
                for pos0,pp in ((rr,path),(end,tuple((i,-sg) for i,sg in reversed(path)))):
                    pos=list(pos0);connector_paths+=1
                    for i,sg in pp:
                        if sg<0:pos[i]-=1
                        req(not cross(idx(pos,i)),'global connector crossing')
                        if sg>0:pos[i]+=1
        if (block,mm)!=((0,0,1,1),1):other_cross+=len(cc&cl)
req(len(owners)==1728 and other_cross==0,'isolated face ownership')
print(f'CIPC175_ISOLATION|faces=64|crossings=1728|connector_paths={connector_paths}|other_faces_with_selected_crossing=0|PASS|json=0',flush=True)

terms=[];pairs=0
for z in loc:
    paths=list(permutations(tuple((i,x) for i,x in enumerate(z) if x)));start=tuple(x+y for x,y in zip(root,z));end=tuple(x+3*(i==mu) for i,x in enumerate(start));p=qavg([word(root,k) for k in paths]);q=qavg([word(end,tuple((i,-sg) for i,sg in reversed(k))) for k in paths]);mid=[idx(tuple(x+k*(i==mu) for i,x in enumerate(start)),mu) for k in range(3)];slot=1-z[mu];req(mid[slot] in cl and sum(cross(i) for i in mid)==1,'single crossing')
    for i in mid[:slot+1]:p=qmul(p,U[i])
    for i in reversed(mid[slot+1:]):q=qmul(U[i],q)
    terms.append((p,mid[slot],q));pairs+=len(paths)**2
req(pairs==10473,'paths')
M0=qavg([qmul(p,q) for p,i,q in terms]);frame=qc(M0)
plaq=[]
for s in product(range(6),repeat=4):
    for i,j in combinations(range(4),2):
        ids=(idx(s,i),idx(step(s,i),j),idx(step(s,j),i),idx(s,j))
        if any(k in cl for k in ids):plaq.append(ids)
req(len(plaq)>0,'affected plaquettes')
print(f'CIPC175_SOURCE|field=47505e47ae3391469f406e5cdc2f612478c92df28668d402dec14c7a598a90c1|face=0,0,1,1,1|pair={P},{Q}|paths={pairs}|affected_plaquettes={len(plaq)}|radius=1/{den}|ellipse=PASS|json=0',flush=True)
def compute_vector(direction, box):
    tj=[(a,rat(b),Z,Z) for a,b in zip(box,direction)]
    u=js(Z)
    for v in tj:u=ja(u,jm(v,v))
    d=ja(js(O),jscale(u,1,4));e=tuple([jd(jb(js(O),jscale(u,1,4)),d)]+[jd(v,d) for v in tj]);en=qc(e)
    def motion(i):return e if i==P else en if i==Q else E[0]
    vals=[]
    for ej in E:
        vals.append(qmul(frame,qavg([qmul(qmul(p,qmul(motion(i),ej)),q) for p,i,q in terms])))
    A=[[vals[j+1][i+1] for j in range(3)] for i in range(3)];b=[jn(vals[0][i+1]) for i in range(3)];detA=det(A);req(detA[0][0]>0,'positive determinant')
    x=[jd(det([[b[i] if j==k else A[i][j] for j in range(3)] for i in range(3)]),detA) for k in range(3)]
    norm=jr(ja(js(O),ja(ja(jm(x[0],x[0]),jm(x[1],x[1])),jm(x[2],x[2]))));v=tuple(jd(y,norm) for y in [js(O)]+x)
    corrected={i:qmul(qmul(U[i],motion(i)),v) for i in cl}
    total=js(Z)
    for ids in plaq:
        q=E[0]
        for k,i in enumerate(ids):
            w=corrected.get(i,U[i]);q=qmul(q,w if k<2 else qc(w))
        total=jb(total,q[0])
    return total,detA[0]
def compute(axis,t):
    return compute_vector(tuple(int(j==axis) for j in range(1,4)),tuple(t if j==axis else Z for j in range(1,4)))
t=(Z,O,Z,Z);d=ja(js(O),t);req(jd(js(O),d)==(O,neg(O),O,neg(O)),'reciprocal control');req(jr(jm(d,d))==(O,O,Z,Z),'sqrt control');req(qmul(E[1],E[2])==E[3] and qmul(E[2],E[1])==qc(E[3]),'quaternion sign')
r=rat(1,den);scale=1<<40
def report(a):return str(a[0]*scale//S)+','+str(ceildiv(a[1]*scale,S))
for axis in range(1,4):
    whole,detA=compute(axis,(-r[1],r[1]));center,_=compute(axis,Z)
    h=tuple(2*x for x in whole[2]);third=tuple(6*x for x in whole[3]);bound=max(abs(x) for x in third)
    lipceil=ceildiv(bound,2*S)
    req(h[0]>0,'positive directional curvature')
    left,_=compute(axis,neg(r));right,_=compute(axis,r)
    print(f'CIPC175_SIGNED_SLICE|axis={axis}|center_gradient_2p40={report(center[1])}|hessian_2p40={report(h)}|third_2p40={report(third)}|normalized_directional_L_le={lipceil}|det_lower_2p40={report(detA).split(",")[0]}|left_gradient_2p40={report(left[1])}|right_gradient_2p40={report(right[1])}|slice_minimum={"CERTIFIED" if left[1][1]<0<right[1][0] else "HOLD"}|scope=one_direction_only|PASS|json=0',flush=True)

# Uniform three-component coordinate box, not a union of axial slices.
B=600000
req(3*G*G*(ax[P]**2+ax[Q]**2)<=B*B*ax[P]**2*ax[Q]**2,'3D box ellipse')
r=rat(1,B);box=[(-r[1],r[1])]*3
unit=[tuple(int(i==j) for j in range(3)) for i in range(3)]
def vector(i,j,sg):return tuple(a+sg*b for a,b in zip(unit[i],unit[j]))
def deriv(v,k,at=box):
    coeff,_=compute_vector(v,at);return tuple((1 if k==1 else 2 if k==2 else 6)*x for x in coeff[k])
def idiv(a,n):return a[0]//n,ceildiv(a[1],n)
def absmax(a):return max(abs(a[0]),abs(a[1]))
H={};T={};grad=[]
for i,v in enumerate(unit):
    H[i,i]=deriv(v,2);T[i,i,i]=deriv(v,3);grad.append(deriv(v,1,[Z]*3))
for i,j in combinations(range(3),2):
    plus,_=compute_vector(vector(i,j,1),box);minus,_=compute_vector(vector(i,j,-1),box)
    hp=tuple(2*x for x in plus[2]);tp=tuple(6*x for x in plus[3]);tm=tuple(6*x for x in minus[3])
    H[i,j]=H[j,i]=idiv(sub(sub(hp,H[i,i]),H[j,j]),2)
    T[i,i,j]=idiv(sub(sub(tp,tm),add(T[j,j,j],T[j,j,j])),6)
    T[i,j,j]=idiv(sub(add(tp,tm),add(T[i,i,i],T[i,i,i])),6)
T[0,1,2]=idiv(sub(sub(deriv((1,1,1),3),isum(T[i,i,i] for i in range(3))),isum(tuple(3*x for x in v) for k,v in T.items() if len(set(k))==2)),6)
# Gershgorin for the full symmetric 3x3 Hessian; Frobenius upper for third tensor.
m=min(H[i,i][0]-sum(absmax(H[i,j]) for j in range(3) if j!=i) for i in range(3))
tnorm2=sum(absmax(T[tuple(sorted(k))])**2 for k in product(range(3),repeat=3));tu=isqrt(tnorm2);tu+=tu*tu<tnorm2
# Euclidean physical norm of pair displacement is sqrt(2)*coordinate norm.
# Hessian floor divide by 2; normalized third-operator bound <= tu/(2*S).
g2=sum(absmax(v)**2 for v in grad);gu=isqrt(g2);gu+=gu*gu<g2
req(m>0,'block Gershgorin floor');req(gu*B<m,'strict boundary criterion')
for i in range(3):
    for j in range(i,3):print(f'CIPC175_BLOCK_H|i={i}|j={j}|interval_2p40={report(H[i,j])}|json=0')
for k,v in sorted(T.items()):print(f'CIPC175_BLOCK_T|ijk={k[0]},{k[1]},{k[2]}|interval_2p40={report(v)}|json=0')
print(f'CIPC175_BLOCK|dimension=3|box_axis=1/{B}|physical_hessian_lower_2p40={m*scale//(2*S)}|normalized_mixed_L_le={ceildiv(tu,2*S)}|gradient_upper_2p40={ceildiv(gu*scale,S)}|strict_radial=PASS|unique_block_minimum=CERTIFIED|full_stationarity=OPEN|json=0')

# Strong convexity bounds distance of the restricted minimizer from origin.
# A conservative physical distance uses sqrt(2)<3/2.
coord_bound=ceildiv(gu*(1<<60),m)
physical_bound=ceildiv(3*gu*(1<<60),2*m)
req(coord_bound*B<1<<60,'distance inside box')
print(f'CIPC175_MINIMIZER|coordinate_distance_upper_2p60={coord_bound}|physical_distance_upper_2p60={physical_bound}|restricted_only=YES|PASS|json=0')
