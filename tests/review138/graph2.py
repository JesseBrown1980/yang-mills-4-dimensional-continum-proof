"""Sums over label sets with an even number of odd labels at every site, by the characters of the cycle space (no list of subgraphs).
   sum over the sets of prod f(n) t^(sum n) = 2^(-V) sum over signs s of prod_links F(s_a s_b), F(+) = sum f(n) t^n, F(-) = sum (-1)^n f(n) t^n;
   a flux sector is selected by one more sign for every direction."""
import itertools
from num import V, W1, total


def lattice(sides, free=()):
    """links (a, b, wraps in direction d or None) of a periodic lattice; directions in `free` are not closed"""
    pts = list(itertools.product(*[range(n) for n in sides]))
    num, out = {p: i for i, p in enumerate(pts)}, []
    for p in pts:
        for d, n in enumerate(sides):
            if p[d]+1 < n or d not in free:
                r = list(p)
                r[d] = (p[d]+1) % n
                out.append((num[p], num[tuple(r)], d if p[d]+1 == n else None))
    return len(pts), out


COUNT = {}


def minus(sides, free=(), flux=None):
    """{m: weight}: 2^(-V) times the number of sign patterns with m links of sign -1 (with the flux projector if asked), as exact pairs (n, 2^k)"""
    key = (sides, free, flux)
    if key in COUNT:
        return COUNT[key]
    nv, links = lattice(sides, free)
    dirs = [d for d in range(len(sides)) if d not in free] if flux is not None else []
    out = {}
    for eta in itertools.product((0, 1), repeat=len(dirs)):
        sign = 1
        for e, d in zip(eta, dirs):
            if e and flux[d]:
                sign = -sign
        turn = {d: e for d, e in zip(dirs, eta)}
        mask = [(1 << a, 1 << b, turn.get(w, 0)) for a, b, w in links]
        for s in range(1 << (nv-1)):                    # the last site has sign +, factor 2
            m = 0
            for a, b, w in mask:
                m += (1 if s & a else 0) ^ (1 if s & b else 0) ^ w
            out[m] = out.get(m, 0)+2*sign
    COUNT[key] = (out, nv+len(dirs), len(links))
    return COUNT[key]


def poly(f, start):
    """truncated polynomials of F(+), F(-) below t^start"""
    p = [f[n] if n < len(f) else V(0) for n in range(start)]
    return p, [-x if n % 2 else x for n, x in enumerate(p)]


def times(x, y):
    z = [V(0)]*len(x)
    for i, a in enumerate(x):
        if a.lo or a.hi:
            for j in range(len(x)-i):
                if y[j].lo or y[j].hi:
                    z[i+j] = z[i+j]+a*y[j]
    return z


def tail(f, start, sides, free=(), flux=None, rest=None):
    """upper bound of the sum over the sets of total label >= start; f = list of weights, rest = interval covering the labels beyond the list"""
    counts, power, links = minus(sides, free, flux)
    rest = V(0, W1 >> 80) if rest is None else rest
    ev, od = total(f[0::2])+rest, total(f[1::2])+rest
    plus, dif = ev+od, ev-od
    a, b = poly(f, start)
    one = [V(W1)]+[V(0)]*(start-1)
    pa, pb = [one], [one]
    for _ in range(links):
        pa.append(times(pa[-1], a))
        pb.append(times(pb[-1], b))
    s = V(0)
    for m, c in counts.items():
        if c:
            low = times(pa[links-m], pb[m])
            s = s+(plus.pw(links-m)*dif.pw(m)-total(low))*c
    s = V(s.lo >> power, -(-s.hi >> power))
    if s.hi < 0:
        raise ValueError('tail')
    return s.top()


def loops(sides, free, k):
    """number of even subgraphs with k links"""
    counts, power, links = minus(sides, free)
    s = 0
    for m, c in counts.items():
        s += c*krawtchouk(links, k, m)
    if s % (1 << power):
        raise ValueError('count')
    return s >> power


def krawtchouk(n, k, m):
    """coefficient of x^k in (1+x)^(n-m) (1-x)^m"""
    from math import comb
    return sum((-1 if j % 2 else 1)*comb(m, j)*comb(n-m, k-j) for j in range(0, min(k, m)+1) if k-j <= n-m)
