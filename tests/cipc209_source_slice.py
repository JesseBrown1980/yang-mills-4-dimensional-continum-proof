"""Original CIPC170 field, spatial-deficit interval classification; integer only."""
from hashlib import sha256
from itertools import product, combinations
from pathlib import Path
from zipfile import ZipFile
from io import BytesIO
import sys
S=1<<80
BETA=9**12
L=6
N=3*L**3

def mul(a,b):
    t=[x*y for x in a for y in b]
    return min(t)//S,-(-max(t)//S)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[1],-a[0]
def conj(q):return q[0],neg(q[1]),neg(q[2]),neg(q[3])
def sum_i(seq):
    r=(0,0)
    for a in seq:r=add(r,a)
    return r
def qm(a,b):
    w,x,y,z=a;c,i,j,k=b
    return (sum_i((mul(w,c),neg(mul(x,i)),neg(mul(y,j)),neg(mul(z,k)))),sum_i((mul(w,i),mul(x,c),mul(y,k),neg(mul(z,j)))),sum_i((mul(w,j),neg(mul(x,k)),mul(y,c),mul(z,i))),sum_i((mul(w,k),mul(x,j),neg(mul(y,i)),mul(z,c))))
def idx(x,i):return (((x[0]*L+x[1])*L+x[2])*L+x[3])*4+i
def shift(x,i):return tuple((a+(i==j))%L for j,a in enumerate(x))
def main():
    raw=Path(sys.argv[1]).read_bytes()
    assert sha256(raw).hexdigest()=='8e253733d2547dbbca542298c5c2570112ad8a3cba102281b2c30e66dbca69ee'
    with ZipFile(BytesIO(raw)) as z:
        nested=z.read('INPUT-CIPC170.zip')
    with ZipFile(BytesIO(nested)) as z:
        field=z.read('FIELD-BALLS.hbp')
    assert sha256(field).hexdigest()=='47505e47ae3391469f406e5cdc2f612478c92df28668d402dec14c7a598a90c1'
    lines=field.decode().splitlines();assert int(lines[0])==S and len(lines)==4*L**4+1
    U=[]
    for i,line in enumerate(lines[1:]):
        k,*v,r=map(int,line.split());assert k==i and len(v)==4 and r>=0
        U.append(tuple((x-r,x+r) for x in v))
    good=bad=uncertain=0
    total=0
    # All four time directions, each six slices. Use the original oriented plaquette paths.
    for time in range(4):
        axes=[i for i in range(4) if i!=time]
        for t in range(L):
            deficits=[]
            for xyz in product(range(L),repeat=3):
                x=list(xyz);x.insert(time,t);x=tuple(x)
                for i,j in combinations(axes,2):
                    p=qm(qm(qm(U[idx(x,i)],U[idx(shift(x,i),j)]),conj(U[idx(shift(x,j),i)])),conj(U[idx(x,j)]))
                    lo,hi=p[0];assert lo<=S and hi>=-S
                    deficits.append((max(0,S-hi),min(2*S,S-lo)))
            assert len(deficits)==N
            lo,hi=sum_i(deficits);lo*=BETA;hi*=BETA;total+=N
            label='B' if lo>=15*N*S else 'G' if hi<15*N*S else 'UNRESOLVED'
            bad+=label=='B';good+=label=='G';uncertain+=label=='UNRESOLVED'
            print(f'CIPC209|time_axis={time}|slice={t}|plaquettes={N}|beta_D_lower={lo//S}|beta_D_upper={-(-hi//S)}|threshold={15*N}|class={label}|PASS')
    assert total==15552
    print(f'CIPC209|source_plaquettes_with_slice_multiplicity={total}|G={good}|B={bad}|unresolved={uncertain}|scope=FIXED_FIELD_ONLY|PASS')
if __name__=='__main__':main()
