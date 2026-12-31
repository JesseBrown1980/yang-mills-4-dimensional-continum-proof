"""Input of sums2 at the coupling p/q: coefficients, bounds for the pairs that are left out, suprema of the small label sets (unit 2^-54).
usage: coef.py p q layer.txt rho.txt out.txt        layer.txt: sup2 2 e for e = 2..12;  rho.txt: sup2 2 6 list"""
import itertools
import sys
from graph2 import tail
from num import UN, V, W1, Weight, whole_power, root_k, shift

NC = 30
KINDS = [((0, 0, 0, 0), 10, 8), ((1, 1, 0, 0), 9, 7), ((1, 0, 0, 1), 10, 8), ((2, 0, 0, 0), 10, 8)]   # outer spins, cut of the pairs, first energy above 6


def dims(t):
    r = {0: 1}
    for n in t:
        w = {}
        for a, c in r.items():
            for k in range(abs(a-n), a+n+1, 2):
                w[k] = w.get(k, 0)+c
        r = w
    return r.get(0, 0)


def open_sum(p, top):
    """sum over the label sets of energy <= top with outer spins p of prod(n+1) min(prod dim (p+1) over one class of sites, over the other)/prod(p+1)"""
    legs = [(v, 4+v, v ^ 1, 4+(v ^ 2)) for v in range(4)]
    q, s, d = [0]*8, [V(0)], (p[0]+1)*(p[1]+1)*(p[2]+1)*(p[3]+1)

    def go(i, left):
        if i == 8:
            m = [dims([q[l] for l in legs[v]]+[p[v]])*(p[v]+1) for v in range(4)]
            c = min(m[0]*m[3], m[1]*m[2])
            if c and m[0]*m[1]*m[2]*m[3]:
                for n in q:
                    c *= n+1
                s[0] = s[0]+V.frac(c, d)
            return
        for n in range(left+1):
            q[i] = n
            go(i+1, left-n)
        q[i] = 0
    go(0, top)
    return s[0]


OPEN = {}


def rows(path):
    """{energy: [(labels, bound of the sum of suprema)]}"""
    t = {}
    with open(path) as h:
        for l in h:
            if l[0] == 'R':
                x = l.split()
                t.setdefault(int(x[1]), []).append((tuple(tuple(int(z) for z in y.split('^')) for y in x[3].strip(',').split(',')), int(x[6])))
    return t


def shells(w, layer, start, power):
    """sum over the closed label sets of energy >= start of K rho (E/b + 8u)^power, K = prod a_n"""
    s = V(0)

    def line(e):
        return V.frac(e*w.q, w.p)+w.u*8
    for e in range(start, 13, 2):
        for lab, v in layer[e]:
            k = V(v << (UN-20))
            for n, m in lab:
                k = k*w.a[n].pw(m)
            s = s+k*line(e).pw(power)
    # from 14 on: rho <= prod (n+1)^(5/4); E^power <= power! th^-power exp(th E), th E covered by a factor t^E
    f = [w.a[n]*(n+1)*root_k(n+1, 1, 4) for n in range(w.TOP)]
    if power == 0:
        return s+tail(f, 14, (2, 2))
    # (E/b + 8u) <= (14/b + 8u) (1 + (E-14)/14) and 1 + x/14 <= (15/14)^x
    g = [f[n]*V.frac(whole_power(15, n*power), whole_power(14, n*power)) for n in range(w.TOP)]
    return s+tail(g, 14, (2, 2), rest=V(0, W1 >> 40))*line(14).pw(power)*V.frac(whole_power(14, 14*power), whole_power(15, 14*power))


def left_out(w, layer):
    """for the four kinds: bounds of the sums over the missing pairs of K K' x^2 and K K' (E/b + 16u) x^2, per unit of int V^2 |a|^2"""
    closed = V(W1)
    for e in (2, 4, 6):
        for _, v in layer[e]:
            closed = closed+V(v << (UN-20))
    t0, t1, out = shells(w, layer, 8, 0), shells(w, layer, 8, 1), []
    for p, e, m in KINDS:
        if p not in OPEN:
            OPEN[p] = open_sum(p, 6)
        r = closed+(closed if not any(p) else OPEN[p])
        x = w.u.pw(e+2)*r
        out.append((x+w.u.pw(m)*t0, x*(V.frac((e+2)*w.q, w.p)+w.u*16)+w.u.pw(m)*(t0*(V.frac(m*w.q, w.p)+w.u*8)+t1)))
    return out


def ints(v):
    return [x.lo >> (UN-54) for x in v]


def up54(x):
    return -(-x.hi >> (UN-54))


def alpha(w):
    """coefficient of the trial vector 1 + al sum chi_1: near 23/10 u^5"""
    return (w.u.pw(5)*23).lo//10 >> (UN-54)


def main(p, q, layer, rho, path):
    w, d, f = Weight(p, q), Weight(2*p, q), Weight(4*p, q)
    r, r2 = d.c0.by(w.c0.sq()), f.c0.by(d.c0.sq())        # w^2 = r (weight at 2b)
    lines = []

    def put(a, fac=None):
        lines.append(ints([(a[n]*(n+1) if fac is None else a[n]*(n+1)*fac) for n in range(NC)]))
    for a in (w.a, w.a1, w.a2):
        put(a)
    a = d.a
    for m in range(5):
        put(a, r)
        a = shift(a)
    put(d.a)
    put(f.a, r2)
    # the table at 4b is only used for one bound; its plaquettes are halved to stay far from the end of the number format, and r2^4 is multiplied by 16
    g = Weight(8*p, q)
    put(f.a, V.frac(1, 2))
    put(g.a, g.c0.by(f.c0.sq())*V.frac(1, 4))
    for a in (w.a, w.a1, w.a2, d.a):
        lines.append(ints(a[:NC]))
    lines.append([up54(r.pw(4)), up54(r2.pw(4)*16), alpha(w)])
    for x, y in left_out(w, rows(layer)):
        lines.append([up54(x), up54(y)])
    with open(rho) as h:
        z = [int(l.split()[3]) for l in h]
    lines.append([len(z)]+z)
    with open(path, 'w') as h:
        for v in lines:
            h.write(' '.join(str(x) for x in v)+'\n')


if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), *sys.argv[3:6])
