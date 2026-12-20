from pathlib import Path
# Reduced signed rational pair; explicit division and integer arithmetic.
from math import gcd
class F:
    def __init__(self,n=0,d=1):
        if isinstance(n,F):
            if d!=1: raise ValueError('pair copy')
            n,d=n.numerator,n.denominator
        if not isinstance(n,int) or not isinstance(d,int) or d==0: raise ValueError('integer pair')
        if d<0: n,d=-n,-d
        g=gcd(n,d)
        self.numerator=n//g
        self.denominator=d//g
    def __add__(self,b):
        b=F(b);return F(self.numerator*b.denominator+b.numerator*self.denominator,self.denominator*b.denominator)
    __radd__=__add__
    def __neg__(self): return F(-self.numerator,self.denominator)
    def __sub__(self,b): return self+(-F(b))
    def __rsub__(self,b): return F(b)+(-self)
    def __mul__(self,b):
        b=F(b);return F(self.numerator*b.numerator,self.denominator*b.denominator)
    __rmul__=__mul__
    def __eq__(self,b):
        if not isinstance(b,(F,int)): return False
        b=F(b);return (self.numerator,self.denominator)==(b.numerator,b.denominator)
    def __lt__(self,b):
        b=F(b);return self.numerator*b.denominator<b.numerator*self.denominator
    def __le__(self,b): return self==b or self<b
    def __gt__(self,b): return not self<=b
    def __ge__(self,b): return not self<b
    def __str__(self): return str(self.numerator) if self.denominator==1 else str(self.numerator)+'/'+str(self.denominator)

def ratio(a,b):
    a,b=F(a),F(b)
    return F(a.numerator*b.denominator,a.denominator*b.numerator)

from hashlib import sha256
from itertools import product, combinations
from math import isqrt
import sys
D=1<<40; LO=152301; HI=152302; M=301

def req(b,s):
    if not b: raise ValueError(s)
def radial(e,d,l): return d>=M*l and (d-M*l)*D>e*M*d*d
req(not radial(LO,1000000,0),'old radius')
req(4*20*M*M*LO>=D and 4*19*M*M*HI<D,'L threshold')
req(radial(HI,12000,19) and not radial(HI,12000,20),'new target')
req(LO*M*23000<D<LO*M*24000,'radius threshold')
req(4*2700000*M*M*LO>D,'old L')
margin=(12000-M*19)*D-HI*M*12000**2
print(f'CIPC173_LOCAL|arithmetic=PASS|strict_margin_num={margin}|radius=1/12000|L_le=19|conditional=YES|rust=NOT_RUN|json=0',flush=True)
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
lines=raw.splitlines();S=int(lines[0]); req(S==1<<80 and len(lines)==5185,'field schema')
Q=[]
for i,line in enumerate(lines[1:]):
    j,*q=map(int,line.split());req(i==j and len(q)==5 and q[-1]>=0,'link row');Q.append(q)
print('CIPC174_FIELD|links=5184|internal_hashes=7|archive_and_field=PASS|residual=SOURCE_BOUND_NOT_RECOMPUTED|json=0',flush=True)
def idx(s,mu):
    n=0
    for x in s:n=6*n+x%6
    return 4*n+mu
def step(s,mu):return tuple(x+(k==mu) for k,x in enumerate(s))
def crossing(li):return ((li//4//((216,36,6,1)[li%4]))%6)%3==1
def qm(a,b):
    w,x,y,z=a;v,i,j,k=b
    return (w*v-x*i-y*j-z*k,w*i+x*v+y*k-z*j,w*j-x*k+y*v+z*i,w*k+x*j-y*i+z*v)
def conj(a):return (a[0],-a[1],-a[2],-a[3])
def ceildiv(n,d):return (n+d-1)//d
# exact product centers; each true link is unit and Euclidean error <= 2*component radius.
# telescoping ||product(center)-product(true)|| <= product(1+2r/S)-1.
T=S**4; G=1<<48
# cos(theta) >= 1-theta^2/2+theta^4/24 used as original sufficient curvature test.
# at theta=1/30, original rational threshold C is (24*30^4-12*30^2+1)/(24*30^4).
cd=24*30**4;cn=cd-12*30**2+1
# chord threshold sqrt(2*(1-C)); round down for safe bound.
chord_cut=isqrt((2*(cd-cn)*G*G)//cd)
min_margin=G; worst=None; rows=[];maxrad=0
for s in product(range(6),repeat=4):
    for i,j in combinations(range(4),2):
        ids=[idx(s,i),idx(step(s,i),j),idx(step(s,j),i),idx(s,j)]
        q=(1,0,0,0);errprod=1
        for k,li in enumerate(ids):
            u=Q[li];q=qm(q,u[:4] if k<2 else conj(u[:4]));errprod*=S+2*u[4]
        err=errprod-T
        lo=q[0]-err;req(lo*cd>=T*cn,'plaquette admissibility')
        # true unit product: squared chord = 2-2*Re; exact outward rounding.
        n=ceildiv(2*(T-lo)*G*G,T); h=isqrt(n);h+=h*h<n
        margin=chord_cut-h
        req(margin>=0,'chord clearance')
        cross=sum(crossing(li) for li in ids)
        rows.append((s,i,j,margin,cross))
        if margin<min_margin: min_margin=margin;worst=(s,i,j,ids,cross)
print(f'CIPC174_PLAQUETTE|count={len(rows)}|admissible={len(rows)}|chord_margin_lower={min_margin}/{G}|worst={worst}|PASS|json=0',flush=True)
from collections import Counter
print('CIPC174_CROSSING_CENSUS|'+','.join(f'{k}:{v}' for k,v in sorted(Counter(x[-1] for x in rows).items()))+'|json=0',flush=True)
for k in sorted(set(x[-1] for x in rows)):
    v=min(x[-2] for x in rows if x[-1]==k)
    print(f'CIPC174_CLASS|crossings={k}|min_chord_margin={v}/{G}|json=0',flush=True)
# Independent fixed-frame face correction: base M_j = avg p e_j q, A'=imag(conj(M0)*M_j).
# Euclidean balls, with integer centers and radii at S=2^80.
from itertools import permutations
from collections import defaultdict
I=((S,0,0,0),0)
E=[I]+[(tuple(S if i==j else 0 for i in range(4)),0) for j in range(1,4)]
links=[(tuple(q[:4]),2*q[4]) for q in Q]
def bc(a): return (conj(a[0]),a[1])
def bm(a,b):
    # True operands have norm <=1 (unit products or convex means); centers can be larger.
    c=qm(a[0],b[0]);return (tuple(v//S for v in c),a[1]+b[1]+ceildiv(a[1]*b[1],S)+2)
def avg(v):
    n=len(v);return (tuple(sum(x[0][k] for x in v)//n for k in range(4)),ceildiv(sum(x[1] for x in v),n)+2)
def word(start,steps):
    s=list(start);p=I;ids=[]
    for mu,sg in steps:
        if sg<0:s[mu]-=1
        li=idx(s,mu);ids.append(li)
        p=bm(p,links[li] if sg>0 else bc(links[li]))
        if sg>0:s[mu]+=1
    return p,ids
LOC=list(product((-1,0,1),repeat=4));W=46656
face_bounds={};owner={};frows=[];face_counts={};face_second={};path_norm2=0
for block in product(range(2),repeat=4):
    root=tuple(3*x for x in block)
    for mu in range(4):
        accum=[[] for _ in range(4)];counts=Counter();second=Counter();pc=0
        for z in LOC:
            paths=list(permutations(tuple((i,t) for i,t in enumerate(z) if t)))
            start=tuple(a+b for a,b in zip(root,z));end=tuple(a+3*(i==mu) for i,a in enumerate(start))
            lp=[word(root,p) for p in paths];rp=[word(end,tuple((i,-sg) for i,sg in reversed(p))) for p in paths]
            left=avg([v for v,_ in lp]);right=avg([v for v,_ in rp]);mid=[idx(tuple(a+k*(i==mu) for i,a in enumerate(start)),mu) for k in range(3)]
            slot=1-z[mu];p=left
            req(crossing(mid[slot]) and sum(crossing(li) for li in mid)==1,"unique middle crossing")
            req(not any(crossing(li) for _,ii in lp+rp for li in ii),"no connector crossing")
            for li in mid[:slot+1]:p=bm(p,links[li])
            q=I
            for li in mid[slot+1:]:q=bm(q,links[li])
            q=bm(q,right)
            for j,e in enumerate(E):accum[j].append(bm(bm(p,e),q))
            # Weighted expected link multiplicity, exactly equivalent to ordered path pairs.
            w=W//(81*len(paths));req(w*81*len(paths)==W,'weight')
            ell=3+2*len(paths[0])
            for _,ids in lp+rp:
                for li in ids:counts[li]+=w;second[li]+=w*ell
            for li in mid:counts[li]+=W//81;second[li]+=(W//81)*ell
            if block==(0,0,0,0):
                for _,ll in lp:
                    for _,rr in rp:
                        cc=Counter(ll+mid+rr);path_norm2=max(path_norm2,sum(t*t for t in cc.values()))
            pc+=len(paths)**2
            if z[mu]==1:
                li=idx(start,mu);req(li not in owner,'ownership');owner[li]=(block,mu)
        req(pc==10473,'path census')
        vals=[avg(v) for v in accum]
        raw=[bm(bc(vals[0]),v) for v in vals[1:]]
        # 2*S times lower bound of lambda_min(sym(A')).
        mins=[]
        for i in range(3):
            d=2*(raw[i][0][i+1]-raw[i][1])
            for j in range(3):
                if i!=j:d-=abs(raw[j][0][i+1]+raw[i][0][j+1])+raw[j][1]+raw[i][1]
            mins.append(d)
        m=min(mins);req(m>0,'face raw inverse')
        # |M0|<=1, so A=A'/|M0| has inverse norm <=2S/m.
        inv=F(2*S,m)
        ss=sum(v*v for v in counts.values());c=isqrt(ss);c+=c*c<ss
        cost=F(c,W)
        face_bounds[(block,mu)]=(inv,cost)
        face_counts[(block,mu)]=dict(counts)
        face_second[(block,mu)]=dict(second)
        frows.append((block,mu,inv,cost,m))
req(len(face_bounds)==64 and len(owner)==1728,'face coverage')
K=max(x[2] for x in frows);C=max(x[3] for x in frows)
print(f'CIPC174_FACE|faces=64|crossings=1728|ordered_pairs=670272|inverse_upper={K}|path_l2_upper={C}|inverse_le_2592_2303={K<=F(2592,2303)}|PASS|json=0',flush=True)
# Whole-ball domain proof for z in the original chart (including its constraints).
# ||raw mean perturbation||, ||raw crossing matrix perturbation|| <= cost*r.
# Normalize (1,x); chord <= |x|; corrections on each crossing face disjoint.
# All exact base frames use B=M0/|M0| and base imaginary mean zero.
# For a plaquette, direct perturbations have norm sum <=2r by Cauchy.
# Every corrected link belongs to just one crossing face.
def clearance(r):
    correction={}
    for f,(k,c) in face_bounds.items():
        t=k*c*r
        if t>=1:return -1,F(-1)
        correction[f]=ratio(t,1-t)
    worst=None;passed=0
    for s,i,j,m,cross in rows:
        ids=[idx(s,i),idx(step(s,i),j),idx(step(s,j),i),idx(s,j)]
        loss=2*r+sum((correction[owner[li]] for li in ids if li in owner),F(0))
        remain=F(m,G)-loss
        passed+=remain>=0
        if worst is None or remain<worst:worst=remain
    return passed,worst
for d in [1000000,500000,250000,200000,160000,120000,100000,24000,12000]:
    passed,worst=clearance(F(1,d));print(f'CIPC174_BALL|radius=1/{d}|plaquettes_certified={passed}/7776|min_margin_scaled_2p48_floor={worst.numerator*G//worst.denominator}|domain={"PASS" if passed==7776 else "HOLD"}|json=0',flush=True)
lo,hi=1,1000000
while lo<hi:
    mid=(lo+hi)//2
    if clearance(F(1,mid))[0]==7776:hi=mid
    else:lo=mid+1
print(f'CIPC174_RADIUS|denominator={lo}|all_plaquettes=7776|previous_denominator_pass={clearance(F(1,lo-1))[0] if lo>1 else 0}|radial_at_L0={radial(HI,lo,0)}|scope=conservative_chart_ball|json=0',flush=True)
# Anisotropic chart region: sum_i ||z_i||^2 / r_i^2 <=1.
# All coefficients positive; lower the axes of initially unresolved plaquette supports,
# including every link of each associated face, not just the crossing link.
from math import prod
R=600000
large,small=R//12000,R//200000
req((large,small)==(50,3),'axis scales')
def sqrt_up_fraction(n,d):
    v=ceildiv(n*G*G,d*d);h=isqrt(v);h+=h*h<v
    return F(h,G)
def ellipse(axes):
    corrections={};minreal=None
    for f,counts in face_counts.items():
        k,_=face_bounds[f];delta=sqrt_up_fraction(sum((w*axes[i])**2 for i,w in counts.items()),W*R)
        t=k*delta
        req(t<1,'crossing correction solvability')
        corrections[f]=ratio(t,1-t)
        # |M0| >= 1/K because ||A'|| <= |M0| (every M_e is a mean of unit products).
        # The raw fixed-frame mean stays positive real after correction by a
        # loss of at most delta + chord of correction.
        margin=ratio(1,k)-delta-corrections[f]
        req(margin>0,'positive face branch')
        minreal=margin if minreal is None else min(minreal,margin)
    bad=[];mmin=None
    for s,i,j,m,cross in rows:
        ids=[idx(s,i),idx(step(s,i),j),idx(step(s,j),i),idx(s,j)]
        direct=sqrt_up_fraction(sum(axes[li]**2 for li in ids),R)
        loss=direct+sum((corrections[owner[li]] for li in ids if li in owner),F(0))
        remaining=F(m,G)-loss
        if remaining<0:bad.append(ids)
        mmin=remaining if mmin is None else min(mmin,remaining)
    return bad,mmin,minreal
axes=[large]*len(Q)
bad,_,_=ellipse(axes)
smallset=set()
for ids in bad:
    smallset.update(ids)
    for li in ids:
        if li in owner:smallset.update(face_counts[owner[li]])
for li in smallset:axes[li]=small
bad2,remaining,real=ellipse(axes)
req(not bad2,'full anisotropic clearance')
print(f'CIPC174_ELLIPSOID|large_axis=1/12000|small_axis=1/200000|large_links={axes.count(large)}|small_links={axes.count(small)}|initial_hold={len(bad)}|plaquettes=7776/7776|positive_faces=64/64|min_chord_margin_2p48_floor={remaining.numerator*G//remaining.denominator}|min_face_real_2p48_floor={real.numerator*G//real.denominator}|scope=admissibility_not_stationarity|PASS|json=0',flush=True)
# Persist per-link axes and exact per-face bounds; can be independently replayed.
out=Path(sys.argv[3])
axis_bytes=(str(R)+'\n'+'\n'.join(f'{i} {a}' for i,a in enumerate(axes))+'\n').encode()
(out/'AXES.hbp').write_bytes(axis_bytes)
fr='\n'.join(f'CIPC174_FACE_BOUND|block={",".join(map(str,b))}|mu={mu}|inverse_upper={k}|path_l2_upper={c}|sym_lower_num={m}|json=0' for b,mu,k,c,m in frows)+'\n'
(out/'FACE-BOUNDS.hbp').write_text(fr)
print(f'CIPC174_AXIS_HASH|sha256={sha256(axis_bytes).hexdigest()}|faces_sha256={sha256(fr.encode()).hexdigest()}|json=0',flush=True)
# For any sufficient radial proof with L>=0, e<r/301 is necessary.
# This is arithmetic only; no lower bound on the actual maximum chart radius.
r=F(1,198744);e=F(HI,D);goal=ratio(r,301)
print(f'CIPC174_NEXT|residual_goal_strict_lt={goal}|current_upper={e}|required_reduction_gt={ratio(e,goal)}|L_bound=OPEN|stationarity=OPEN|json=0',flush=True)
# Graded axes: impose only the per-plaquette caps needed by each local constraint.
# For r <= rmax, inverse correction <= k*C_f*r with k=101/100.
Kstar=F(101,100);rmax=F(1,12000)
req(ratio(K,1-K*C*rmax)<Kstar,'uniform inverse')
# positive branch on whole rmax ball, prior to curvature restriction.
xmax=F(1,10000)
req(Kstar*C*rmax<xmax,'normalization size')
# integer axes in units 1/(2^48), use sqrt_up_fraction in ellipse via a separate R.
R=G; max_axis=R//12000; min_axis=R//200000
axes=[max_axis]*len(Q)
for s,i,j,m,cross in rows:
    ids=[idx(s,i),idx(step(s,i),j),idx(step(s,j),i),idx(s,j)]
    coef=2+sum((Kstar*face_bounds[owner[li]][1] for li in ids if li in owner),F(0))
    cap=min(max_axis,(m*coef.denominator)//coef.numerator)
    req(cap>=min_axis,'graded lower axis')
    for li in ids:axes[li]=min(axes[li],cap)
    for li in ids:
        if li in owner:
            for l in face_counts[owner[li]]:axes[l]=min(axes[l],cap)
bad,remaining,real=ellipse(axes)
# Rounding in the direct and face square roots is outward; a few integer units of slack
# are supplied by the strict Kstar bound; if not, shrink all axes by one unit.
if bad:
    axes=[a-8 for a in axes];bad,remaining,real=ellipse(axes)
req(not bad,'graded clearance')
raw_axes=(str(R)+'\n'+'\n'.join(f'{i} {a}' for i,a in enumerate(axes))+'\n').encode()
(out/'GRADED-AXES.hbp').write_bytes(raw_axes)
print(f'CIPC174_GRADED|axis_scale={R}|smallest_axis={min(axes)}|largest_axis={max(axes)}|axes_ge_1_24000={sum(a*24000>=R for a in axes)}|axes_ge_1_50000={sum(a*50000>=R for a in axes)}|plaquettes=7776/7776|faces=64/64|min_chord_margin_2p48_floor={remaining.numerator*G//remaining.denominator}|sha256={sha256(raw_axes).hexdigest()}|PASS|json=0',flush=True)
# CIPC161 diagonal third-derivative envelope with independently reconstructed
# incidence bounds.  This uses the source's analytic mixed-derivative inequalities,
# not a fresh interval reconstruction of the Hessian itself.
combined=Counter()
for c in face_second.values():combined.update(c)
Q2=F(max(combined.values()),W);Qf=F(max(max(c.values()) for c in face_second.values()),W)
req(Q2==F(685,81),'source incidence')
P=sqrt_up_fraction(path_norm2,1)
# For unit u, m1^2<=m2, m1*m2<=m3, m1^3<=m3. Also m1<=C;
# sum m2<=Q2, m2<=Qf, sum m3<=P*Q2.
c1=Kstar*(1+xmax)
c2=Kstar*(2*(1+xmax)+2*c1)
c3=Kstar*(6*(1+xmax)+6*c1+3*c2)
v1=c1;v2=c2+2*c1*c1;v3=c3+6*c1*c2+4*c1*c1*c1
s1=sqrt_up_fraction(27*Q2.numerator*Q2.denominator,Q2.denominator)
fq=27*Qf*Q2;s2=sqrt_up_fraction(fq.numerator*fq.denominator,fq.denominator)
Anorm=1+v1*s1
Bsum=2+2*v1*s1+27*v2*Q2
Csum=6+6*v1*C+3*v2*s2+27*v3*P*Q2
# Each plaquette has four distinct links; direct sum <=2 and at most four corrections.
Amax=2+4*v1*C
AB=6*Amax*Bsum;AAA=24*Amax*Anorm*Anorm;CS=6*Csum
analytic=CS+3*AB+AAA
admissible=3*(AB+AAA)+ratio(analytic,30)
L=ratio(5*admissible,3);Lup=ceildiv(L.numerator,L.denominator)
print(f'CIPC174_VARIATION_GEOMETRY|sum_m2_le={Q2}|face_m2_le={Qf}|path_occurrence_l2_squared={path_norm2}|inverse_le={Kstar}|x_le={xmax}|json=0',flush=True)
print(f'CIPC174_VARIATION|L_admissible_le={Lup}|old_L=2700000|source_derivative_envelopes=CONDITIONAL|scope=admissible_convex_chart_region|radial_gate_at_current_residual={4*Lup*M*M*LO<D}|stationarity=OPEN|json=0',flush=True)
print(f'CIPC174_VARIATION_BUDGET|residual_needed_strict_lt=1/{4*Lup*M*M}|optimal_radius=1/{2*Lup*M}|conditional_floor=1/301|json=0',flush=True)
