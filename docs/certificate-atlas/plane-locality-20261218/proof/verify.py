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

CASES = {
    'fine4': (4, 4, 10751733, 'ede287a05245e761bc4b2ecb79b58975c359fd4236e451221793911227d1abb0'),
    'gitram16': (2, 6, 10428475, '3fe60edfdfacc5edadeb597d64a75b5feba5fec1f1a7204ca0ef93ae2e0576a6'),
    'refined16': (2, 8, 10621082, '8754fabbda8103d1293a986643eef8385175c193e74abbbaa6893113ec2af1b0'),
    'refined256': (4, 2, 10749745, '7f938d940e00f4a98bbfbc67e50f550733e3e63188a83d6e558dec1320d09e2e'),
}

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

def check(obj,G,r):
    assert set(obj) == {'G','r','scale','B','J'}
    assert (obj['G'],obj['r']) == (G,r) and G in (2,4)
    scale = obj['scale']
    assert type(scale) is int and scale > 0
    N = G**4
    L = r*G*G
    check_array(obj['B'], (2,N,r,v.N))
    check_array(obj['J'], (6*G*G,2,L,L))
    slack = min(contraction(j, scale) for j in obj['J'])
    K = list(itertools.product(range(G),repeat=4))
    row = v.row_builder()
    num = den = nq = 0
    for plane in v.PLANES:
        rows = list(oriented_rows(row,plane))
        m,n = plane
        seen = []
        for u in itertools.product(range(G),repeat=2):
            fiber = [i for i,t in enumerate(K) if (t[m],t[n]) == u]
            assert len(fiber) == G*G
            seen.extend(fiber)
            br,bi = ([col for i in fiber for col in z[i]] for z in obj['B'])
            J = obj['J'][nq]
            phase = phases(plane,u,G)
            for edges in rows:
                a = on_columns(edges[0],phase,br,bi)
                for edge in edges[1:]:
                    b = on_columns(edge,phase,br,bi)
                    num += pairing(a,b,J)
                    a = tuple(list(map(operator.add,x,y)) for x,y in zip(a,b))
                den += v.dot(a[0],a[0])+v.dot(a[1],a[1])
            nq += 1
        assert sorted(seen) == list(range(N))
    assert den > 0 and nq == 6*G*G
    return num,scale*den,slack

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

def run(name):
    G,r,target,pin = CASES[name]
    data = (ROOT / (name+'.i64.gz')).read_bytes()
    assert hashlib.sha256(data).hexdigest()==pin, 'certificate digest'
    raw = gzip.decompress(data)
    length = r*G*G
    assert len(raw) == 8*(3 + 2*(G**4)*r*v.N + 12*G*G*length*length)
    it = struct.iter_unpack('<q', raw)
    def block(*dims):
        if not dims:
            return next(it)[0]
        return [block(*dims[1:]) for _ in range(dims[0])]
    g,rank,scale = block(3)
    obj = dict(G=g, r=rank, scale=scale, B=block(2,G**4,r,v.N), J=block(6*G*G,2,length,length))
    assert next(it,None) is None
    num,den,slack = check(obj,G,r)
    print('INPUT|case=%s|sha256=%s|grid=%d|columns_per_site=%d|plane_points=%d|contraction_slack=%d' %
          (name,pin,G**4,r,6*G*G,slack))
    print('QUOTIENT|numerator=%d|denominator=%d|floor_12dp=%d.%012d' %
          (num,den,num//den,(num%den)*10**12//den))
    margin = num*10**6-target*den
    assert margin>0, 'claimed threshold not attained'
    print('VERDICT|PASS|C_plane>%d/1000000|integer_surplus=%d|original_anchor_only'% (target,margin),flush=True)

if __name__ == '__main__':
    controls()
    for name in sys.argv[1:] or CASES:
        run(name)
