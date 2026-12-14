"""CIPC176: spherical directional jets of the authenticated CIPC175 block.
Run with the same three input arguments as signed_slice.py. That source
replays CIPC175 before the new tests. All enclosures are signed integers.
"""
from itertools import product, combinations
from math import isqrt
import signed_slice as M

S=M.S
Z=M.Z
req=M.req
unit=M.unit
zero=(0,0,0)

def jets(v, box):
    coeff,det=M.compute_vector(v,box)
    req(det[0]>0,'positive crossing determinant')
    return tuple(tuple(k*x for x in coeff[i]) for i,k in ((1,1),(2,2),(3,6)))

def overlap(a,b):
    return max(a[0],b[0])<=min(a[1],b[1])

def scale(a,c):
    return min(a[0]*c,a[1]*c),max(a[0]*c,a[1]*c)

def contraction(t,d,v):
    terms=[]
    for k in product(range(3),repeat=d):
        c=1
        for i in k:
            c*=v[i]
        terms.append(scale(t[tuple(sorted(k))],c))
    return M.isum(terms)

# 27 ternary states; all nonzero rays normalize to the unit sphere.
# Homogeneity permits use of raw integer rays (no square roots needed).
values={v:jets(v,[Z]*3) for v in product((-1,0,1),repeat=3)}
req(values[zero]==(Z,Z,Z),'center zero carries no directional value')
for v,a in values.items():
    b=values[tuple(-x for x in v)]
    req(all(overlap(x,scale(y,sg)) for x,y,sg in zip(a,b,(-1,1,-1))), 'antipodal parity')
print('CIPC176_SPHERE|states=27|nonzero_rays=26|antipodal_pairs=13|zero_derivatives=EXACT|parity=PASS|json=0',flush=True)

# Reconstruction from a strict stencil, independently check every ray.
g={(i,):values[v][0] for i,v in enumerate(unit)}
h={(i,i):values[v][1] for i,v in enumerate(unit)}
t={(i,i,i):values[v][2] for i,v in enumerate(unit)}
for i,j in combinations(range(3),2):
    p=values[M.vector(i,j,1)]
    n=values[M.vector(i,j,-1)]
    h[i,j]=M.idiv(M.sub(M.sub(p[1],h[i,i]),h[j,j]),2)
    t[i,i,j]=M.idiv(M.sub(M.sub(p[2],n[2]),scale(t[j,j,j],2)),6)
    t[i,j,j]=M.idiv(M.sub(M.add(p[2],n[2]),scale(t[i,i,i],2)),6)
t[0,1,2]=M.idiv(M.sub(M.sub(values[(1,1,1)][2],M.isum(t[i,i,i] for i in range(3))),M.isum(scale(a,3) for k,a in t.items() if len(set(k))==2)),6)
req((len(g),len(h),len(t))==(3,6,10),'complete degree-one/two/three tensors')
checks=0
for v,a in values.items():
    for d,b,u in ((1,a[0],g),(2,a[1],h),(3,a[2],t)):
        req(overlap(b,contraction(u,d,v)),'stencil reconstruction')
        checks+=1
print(f'CIPC176_RECONSTRUCTION|linear=3|quadratic=6|cubic=10|comparisons={checks}|PASS|json=0',flush=True)

# Held-out rational unit sphere rays: first six have norms 5 or 7.
# Last two are extra ternary controls. Check both center and whole box.
whole_h={k:v for k,v in M.H.items() if k[0]<=k[1]}
whole_t=M.T
checks=0
for v in ((3,4,0),(0,3,4),(4,0,-3),(2,3,6),(2,-3,6),(-2,3,6),(1,-1,1),(1,1,-1)):
    n2=sum(x*x for x in v);n=isqrt(n2)
    center=jets(v,[Z]*3);whole=jets(v,M.box)
    for d,b,u in ((1,center[0],g),(2,center[1],h),(3,center[2],t),(2,whole[1],whole_h),(3,whole[2],whole_t)):
        req(overlap(b,contraction(u,d,v)),'held-out contraction')
        checks+=1
    print('CIPC176_DIRECTION|ray='+','.join(map(str,v))+f'|norm_squared={n2}|rational_unit={int(n*n==n2)}|gradient_2p40={M.report(center[0])}|hessian_2p40={M.report(whole[1])}|third_2p40={M.report(whole[2])}|PASS|json=0',flush=True)
print(f'CIPC176_HELD_OUT|rays=8|rational_unit=6|comparisons={checks}|PASS|json=0',flush=True)

# Quadratic split: 3 H[n,n] = (3H-tr(H)I)[n,n]+tr(H)|n|^2.
htrace=M.isum(h[i,i] for i in range(3))
hq={(i,j):M.sub(scale(a,3),htrace if i==j else Z) for (i,j),a in h.items()}
a=M.isum(hq[i,i] for i in range(3))
req(a[0]<=0<=a[1],'quadratic trace enclosure')
for v in values:
    n2=sum(x*x for x in v)
    req(overlap(scale(contraction(h,2,v),3),M.add(contraction(hq,2,v),scale(htrace,n2))),'quadratic recombination')

# Spherical harmonic splitting: homogeneous cubic T[n,n,n] = harmonic
# cubic + (3/5)|n|^2 trace(T).n. Scale harmonic tensor by five.
# This is an identity of homogeneous polynomials, including radial degree.
trace=[M.isum(t[tuple(sorted((i,j,j)))] for j in range(3)) for i in range(3)]
ht={}
for i,j,k in t:
    part=M.isum([trace[i] if j==k else Z,trace[j] if i==k else Z,trace[k] if i==j else Z])
    ht[i,j,k]=M.sub(scale(t[i,j,k],5),part)
for i in range(3):
    a=M.isum(ht[tuple(sorted((i,j,j)))] for j in range(3))
    req(a[0]<=0<=a[1],'harmonic trace enclosure')
for v in values:
    n2=sum(x*x for x in v)
    rhs=M.add(contraction(ht,3,v),scale(M.isum(scale(trace[i],v[i]) for i in range(3)),3*n2))
    req(overlap(scale(contraction(t,3,v),5),rhs),'harmonic recombination')
print('CIPC176_HARMONIC|quadratic_degrees=0,2|cubic_degrees=1,3|cubic_tracefree=ENCLOSED|recombination=27/27|PASS|json=0',flush=True)

# Physical metric 2I: trilinear norm scales by 1/(2 sqrt(2)).
# Use the full-box interval Frobenius norm, with multiplicities.
f2=sum(M.absmax(whole_t[tuple(sorted(k))])**2 for k in product(range(3),repeat=3))
req(1000000*f2<=8*S*S*73*73,'strict rational physical variation bound')
# Adversarial checks: the same bound fails with wrong metric I,
# and a specified nonzero mixed derivative cannot be discarded.
req(1000000*f2>S*S*73*73,'unscaled metric negative control')
req(whole_t[1,1,2][1]<0,'mixed derivative cannot be zero')
print('CIPC176_VARIATION|metric=2I|normalized_mixed_L_le=73/1000|previous_integer_L_le=1|scope=restricted_3D|PASS|json=0',flush=True)
print('CIPC176|full_field_stationarity=OPEN|cross_block_couplings=OPEN|continuum=OPEN|PASS|json=0',flush=True)
