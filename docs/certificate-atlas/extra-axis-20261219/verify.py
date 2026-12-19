#!/usr/bin/env python3
"""Exact dual check for original-anchor plane-local majorants. Python integers throughout."""
import gzip
import hashlib
import itertools
import struct
import operator
import pathlib
import sys
from collections import defaultdict

if not __debug__:
    raise SystemExit("Run with assertions enabled.")
ROOT = pathlib.Path(__file__).resolve().parent
SRC = "7d1dc52054dcb845921edeceac1ddb1bc6ba8f742f35f6c899e041171fead078"
assert hashlib.sha256((ROOT / "vol14c.py").read_bytes()).hexdigest() == SRC
sys.path.insert(0, str(ROOT))
import vol14c as v

MODE='111011'
def extra(p):
    return [j for j in range(4) if j not in v.PLANES[p]][int(MODE[p])]

def check_array(x, dims):
    if not dims:
        assert type(x) is int and abs(x) < 1 << 60
        return
    assert type(x) is list and len(x) == dims[0]
    for a in x:
        check_array(a, dims[1:])

def contraction(J, scale):
    """Bound max absolute row sum of J J* by scale^2, counting both parts."""
    A, B = J
    worst = 0
    for i,(a,b) in enumerate(zip(A,B)):
        row = 0
        for j,(c,d) in enumerate(zip(A,B)):
            assert a[j] == c[i] and b[j] == -d[i], 'non-Hermitian contraction'
            row += abs(v.dot(a,c) + v.dot(b,d)) + abs(v.dot(b,c) - v.dot(a,d))
        worst = max(worst, row)
    assert worst <= scale*scale, 'contraction bound failed'
    return scale*scale-worst

def phases(plane, u, G):
    """Common denominator D for every offset. Only the two plane indices vary."""
    turns = ((1,0),(0,1),(-1,0),(0,-1))
    z = []
    den = 1
    for j,(a,b) in enumerate(v.TAN_HALF):
        d = a*a+b*b
        w = (b*b-a*a,2*a*b)
        if j in plane:
            w = v.gaussian_mul(w, turns[(4//G)*u[plane.index(j)]])
        assert v.dot(w,w) == d*d
        z.append(((d,0),w))
        den *= d
    ans = {}
    for x in itertools.product((0,1), repeat=4):
        if any(x[j] and j not in plane for j in range(4)):
            continue
        fac = (1,0)
        for j,t in enumerate(x):
            fac = v.gaussian_mul(fac,z[j][t])
        assert v.dot(fac,fac) == den*den
        ans[x] = fac
    return ans

def oriented_rows(row,plane):
    m,n = plane
    for x in v.LOC:
        rr = (row(x,m),row(v.add(x,v.unit(m)),n),row(v.add(x,v.unit(n)),m),row(x,n))
        yield tuple({key:sgn*val for key,val in a.items()} for a,sgn in zip(rr,v.SIGNS))

def on_columns(a, phase, br, bi):
    """The row a(k) times the concatenated integer columns, scaled by D."""
    re,im = defaultdict(int),defaultdict(int)
    for (x,j),z in a.items():
        pr,pi = phase[x]  # rejects any dependence on the two omitted coordinates
        re[j] += z*pr
        im[j] += z*pi
    idx = list(re)
    cr = [re[j] for j in idx]
    ci = [im[j] for j in idx]
    rr,ii = [],[]
    for r,i in zip(br,bi):
        ar = [r[j] for j in idx]
        ai = [i[j] for j in idx]
        rr.append(v.dot(cr,ar)-v.dot(ci,ai))
        ii.append(v.dot(cr,ai)+v.dot(ci,ar))
    return rr,ii

def pairing(a,b,J):
    """Twice Im(b J a*) for complex rows a, b."""
    ar,ai = a
    br,bi = b
    jr,ji = J
    return 2*sum(y*(v.dot(c,ar)+v.dot(d,ai))+x*(v.dot(d,ar)-v.dot(c,ai))
                 for x,y,c,d in zip(br,bi,jr,ji))

def controls():
    assert contraction([[[0,0],[0,0]],[[0,1],[-1,0]]],1)==0
    for bad in [ [[[2]],[[0]]], [[[0,1],[0,0]],[[0,0],[0,0]]] ]:
        try:
            contraction(bad,1)
        except AssertionError:
            continue
        raise AssertionError("invalid matrix accepted")
    assert pairing(([1],[0]),([0],[1]),[[[1]],[[0]]]) == 2
    assert pairing(([1,0],[0,0]),([0,1],[0,0]),[[[0,0],[0,0]],[[0,1],[-1,0]]]) == -2

def run():
    payload=(ROOT / 'dual.i64.gz').read_bytes()
    pin=hashlib.sha256(payload).hexdigest()
    assert pin=='36842a72d0ad65398d26fd97d5e14d8b18cfe792333fc2a1657e78b50d2cdcd7'
    it=struct.iter_unpack('<q',gzip.decompress(payload))
    def block(*dims):
        if not dims:return next(it)[0]
        return [block(*dims[1:]) for _ in range(dims[0])]
    B=block(2,256,4,240)
    check_array(B,(2,256,4,240))
    K=list(itertools.product(range(4),repeat=4))
    row=v.row_builder()
    num=den=nq=0
    scale=1<<40
    slack=scale*scale
    for p,plane in enumerate(v.PLANES):
        seen=[]
        rows=list(oriented_rows(row,plane))
        m,n=plane
        for s,t in itertools.product(range(4),repeat=2):
            phase=phases(plane,(s,t),4)
            for a in range(4):
                ids=[j for j,k in enumerate(K) if (k[m],k[n],k[extra(p)])==(s,t,a)]
                assert len(ids)==4
                seen.extend(ids)
                br,bi=([col for i in ids for col in z[i]] for z in B)
                J=block(2,16,16)
                slack=min(slack,contraction(J,scale))
                for edges in rows:
                    z=on_columns(edges[0],phase,br,bi)
                    for edge in edges[1:]:
                        b=on_columns(edge,phase,br,bi)
                        num+=pairing(z,b,J)
                        z=tuple(list(map(operator.add,x,y)) for x,y in zip(z,b))
                    den+=v.dot(z[0],z[0])+v.dot(z[1],z[1])
                nq+=1
        assert sorted(seen)==list(range(256))
        print('DUAL|plane=%d|axis=%d|fibres=64|PASS'%(p,extra(p)),flush=True)
    assert next(it,None) is None and nq==384 and den>0
    den*=scale
    assert num*10**6>10388898*den
    print('QUOTIENT|V=%d|Q=%d|slack=%d|floor_12dp=%d'%(num,den,slack,num*10**12//den))
    print('LOWER|mode=111011|sites=256|C>10.388898|PASS')
if __name__=='__main__':
    controls()
    run()
