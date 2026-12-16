"""Rational arc-product proof using one inverse envelope per plane."""
from itertools import product
from multiprocessing import Pool
from ym4_harmonic_region import read_inputs,unit,tangent,qmatrix,verify,U,P,norm
from ym4_region_inverse import N,S,matmul
import sys
CENTER=((5404,3839),(-6785,3664),(-1123,1805),(494,1405))
CORRECTIONS=(558130884,427143709,366183419,206081789,234287050,247085792)

def prepare(width):
    out=[]
    for a,b in CENTER:
        l=unit(a*width-b,b*width);r=unit(a*width+b,b*width);t=tangent(l,r)
        assert l[0]*l[0]+l[1]*l[1]==l[2]*l[2] and r[0]*r[0]+r[1]*r[1]==r[2]*r[2]
        assert l[0]*r[1]-l[1]*r[0]>0 and l[0]*r[0]+l[1]*r[1]+l[2]*r[2]>0
        assert t[0]*l[0]+t[1]*l[1]==t[2]*l[2] and t[0]*r[0]+t[1]*r[1]==t[2]*r[2]
        out.append((l,t,r))
    return out

def inverse_replay(d,k):
    for p in range(6):
        for x in (d[p],k[p]):
            for i in range(N):
                for j in range(N):
                    assert x[0][i][j]==x[0][j][i] and x[1][i][j]==-x[1][j][i]
        # Independently verify D >= 1/8192 I by a shifted factor and exact residual.
        a=([[x*(U//S) for x in row] for row in d[p][0]],[[x*(U//S) for x in row] for row in d[p][1]])
        for i in range(N):a[0][i][i]-=U//8192
        sl=verify(a)
        base=([row.copy() for row in k[p][0]],[row.copy() for row in k[p][1]])
        for i in range(N):base[0][i][i]-=CORRECTIONS[p]
        e=matmul(d[p],base)
        for c in (0,1):
            for i in range(N):
                for j in range(N):e[c][i][j]=(S*U if c==0 and i==j else 0)-e[c][i][j]
        # ||D^-1-K0|| <= 8192 ||I-D K0||; K=K0+c I.
        assert CORRECTIONS[p]*S>=8192*norm(e)
        print('INVERSE_REPLAY|plane=%d|D_floor=1/8192|inverse_error_bounded=PASS'%p,flush=True)

def work(ids):
    v=[ARCS[i][j] for i,j in enumerate(ids)]
    q,e=qmatrix(REC,D,K,v)
    try:sl=verify(q)
    except AssertionError:return ids,False,e,0
    return ids,True,e,sl

if __name__=='__main__':
    width=int(sys.argv[1]) if len(sys.argv)>1 else 256
    assert width>=2
    REC,D,K=read_inputs();ARCS=prepare(width)
    inverse_replay(D,K)
    print('CELL|half_angle_radius=1/%d|arcs=%s'%(width,ARCS),flush=True)
    ids=list(product(range(3),repeat=4))
    ids.sort(key=lambda t:(sum(j==1 for j in t),t))
    rows=[]
    with Pool(4) as pool:
        for ids,ok,e,sl in pool.imap_unordered(work,ids):
            print('VERTEX|ids=%s|rounding=%d|slack=%d|%s'%(''.join(map(str,ids)),e,sl,'PASS' if ok else 'REJECT'),flush=True)
            rows.append((ids,ok,e,sl))
            if not ok:
                pool.terminate();break
    assert len(rows)==81 and all(row[1] for row in rows)
    assert len({row[0] for row in rows})==81
    print('REGION|vertices=81/81|six_planes=6|inequalities_per_vertex=1|C=11|PASS',flush=True)
