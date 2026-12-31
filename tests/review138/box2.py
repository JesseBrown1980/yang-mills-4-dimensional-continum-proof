"""Upper bound of log Z(2;4,4,4) from the sums of sums2 and the suprema of sup2 (note, sections 3 and 4).  Integers only."""
import itertools
from coef import alpha, rows, shells
from graph2 import tail
from num import UN, V, W1, Weight, ln, root_k, total

PLANES = {(0, 1): 0, (0, 2): 1, (1, 2): 2}
TWISTS = list(itertools.product((0, 1), repeat=3))              # signs in the planes xy, xz, yz


def need(ok, text):
    if not ok:
        raise ValueError('REJECTED: '+text)


def unit(n):
    return V(n << (UN-54))


def seen(m, o):
    """twists seen when the directions o = (first, second, vertical) are used: (plane of the layer, first-vertical, second-vertical)"""
    f = [m[PLANES[tuple(sorted((o[i], o[j])))]] for i, j in ((0, 1), (0, 2), (1, 2))]
    return f[0], f[1]+2*f[2]


def flip(z):
    return (z >> 1) | ((z & 1) << 1)


class Sums:
    """the output of sums2; the missing kind (two vertical links that are neighbours in the second direction) is the mirror image of px"""
    def __init__(self, text):
        self.Z, self.C, self.B, self.L = {}, {}, {}, {}
        lines = text.strip().split('\n')
        need(lines[-1][:3] == 'END', 'output not complete')
        for l in lines[:-1]:
            t = l.split()
            v = t[1:] if t[0] in 'NT' else t[2:]
            if t[0] == 'Z':
                self.Z[int(t[1]), int(t[2])] = [int(x) for x in t[3:]]
            elif t[0] == 'N':
                self.n0, self.n2 = int(v[0]), int(v[1])
            elif t[0] == 'T':
                self.zt, self.zt2, self.w2 = [int(x) for x in v]
            elif t[0] == 'L':
                self.L[int(t[1]), int(t[2]), int(t[3])] = [int(x) for x in t[4:]]
            elif t[0] == 'C':
                v = [int(x) for x in v]
                w = [[v[4+16*a+4*z:8+16*a+4*z] for z in range(4)] for a in range(2)]
                self.put(self.C, tuple(v[:3]), v[3], w)
                if t[1] == 'px':
                    self.put(self.C, (v[1], v[0], v[2]), v[3], [[w[a][flip(z)] for z in range(4)] for a in range(2)])
            elif t[0] == 'B':
                v = [int(x) for x in v]
                w = [[v[7+8*a+2*z:9+8*a+2*z] for z in range(4)] for a in range(2)]
                self.put(self.B, tuple(v[:6]), v[6], w)
                if t[1] == 'px':
                    self.put(self.B, (v[1], v[0], v[3], v[2], v[4], flip(v[5])), v[6], [[w[a][flip(z)] for z in range(4)] for a in range(2)])
        self.mixed, self.other, self.near = 0, 0, {True: 0, False: 0}

    @staticmethod
    def put(d, k, n, w):
        if k in d:
            m, y = d[k]
            d[k] = (m+n, [[[p+q for p, q in zip(y[a][z], w[a][z])] for z in range(4)] for a in range(2)])
        else:
            d[k] = (n, w)

    def pick(self, found):
        """found: [(vertical axis, open, (number, sums), entry of the table)].  All admissible axes must give the same number of states, and intervals (sum - allowance, sum + allowance)
           that meet.  A comparison is counted only if the vertical axes and the entries differ: `mixed` if one of the two has vertical links and the other has none, `other` if not.
           This tests the factor of the vertical links, the products and the signs.  Returns the smallest upper bounds."""
        need(len({x[2][0] for x in found}) == 1, 'axes disagree on the number of states')
        h = len(found[0][2][1]) >> 1                     # h upper bounds, then the h sums themselves
        for i, (ax, op, (_, x), e1) in enumerate(found):
            for ax2, op2, (_, y), e2 in found[:i]:
                if ax == ax2 or e1 == e2:
                    continue
                for j in range(h):
                    (a, r), (b, s) = (x[j], x[h+j]), (y[j], y[h+j])
                    need(abs(r-s) <= a-r+b-s, 'axes disagree on a sum')
                    if op != op2:
                        self.mixed += 1
                    else:
                        self.other += 1
                    big = r > 1 << 34                    # 2^-20
                    if r > 0:
                        d = -(-abs(r-s)*10000000//r)
                        self.near[big] = max(self.near[big], d)
        return found[0][2][0], [min(x[2][1][i] for x in found) for i in range(h)]

    def column(self, m, e):
        n, s = 0, [0, 0]
        for c in itertools.product(range(0, e+1, 2), repeat=3):
            if sum(c) != e:
                continue
            found = []
            for o in itertools.permutations(range(3)):
                if c[o[2]] <= 2:
                    k = (c[o[0]], c[o[1]], c[o[2]])
                    if k in self.C:
                        a, z = seen(m, o)
                        found.append((o[2], c[o[2]] > 0, (self.C[k][0], self.C[k][1][a][z]), (k, a, z)))
            if found:
                k, lo = self.pick(found)
                n, s = n+k, [x+y for x, y in zip(s, lo)]
        return n, s

    def block(self, m, flux, es, et):
        """pairs of states with energies es, et in one flux sector: one of them has no link in a direction without flux, the other at most 2 units there"""
        n, s = 0, 0
        for a in itertools.product(range(0, es+1, 2), repeat=3):
            for b in itertools.product(range(0, et+1, 2), repeat=3):
                if sum(a) != es or sum(b) != et or any(flux[i] and not (a[i] and b[i]) for i in range(3)):
                    continue
                found, open_ = [], False
                for o in itertools.permutations(range(3)):
                    if flux[o[2]]:
                        continue
                    f = flux[o[0]]+2*flux[o[1]]
                    for x, y in ((a, b), (b, a)):
                        if x[o[2]] == 0 and y[o[2]] <= 2 and sum(x) <= 6 and sum(x)+sum(y) <= 10 and not (sum(x) == 6 and y[o[2]] == 0):
                            open_ = True
                            k = (x[o[0]], x[o[1]], y[o[0]], y[o[1]], y[o[2]], f)
                            if k in self.B:
                                t, z = seen(m, o)
                                found.append((o[2], y[o[2]] > 0, (self.B[k][0], self.B[k][1][t][z]), (k, t, z)))
                need(open_, 'a class of pairs is not covered')
                if found:
                    k, lo = self.pick(found)
                    n, s = n+k, s+lo[0]
        return n, s


FLUX = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (1, 1, 1)]


class Slice:
    """suprema of the states of the slice, sector by sector; one flux sector of each kind stands for the three equivalent ones"""
    def __init__(self, path):
        self.t, self.n = {}, {}
        with open(path) as h:
            for l in h:
                x = l.split()
                if x and x[0] == 'R':
                    e, f = int(x[1]), int(x[2])
                    lab = tuple(tuple(int(z) for z in y.split('^')) for y in x[3].strip(',').split(','))
                    self.t.setdefault((e, f), []).append((lab, int(x[6])))
                    self.n[e, f] = self.n.get((e, f), 0)+int(x[5])
        self.top = max(e for e, _ in self.t)
        need([sum(self.n.get((e, f), 0) for f in range(4)) for e in range(4, self.top+1, 2)] == [198, 3364, 47127, 605772, 6946688, 71592708][:self.top//2-1], 'number of states')

    def states(self, e, f):
        """number in one sector with f fluxes"""
        n = 4 if (e, f) == (2, 1) else self.n[e, f]
        return n if (e, f) == (2, 1) or f in (0, 3) else n//3

    def sup(self, w, f, e):
        """sum over the states of energy e of K^2 sup |s|^2"""
        s = V(0)
        for lab, v in self.t[e, f]:
            k = V(v << (UN-20))
            for n, m in lab:
                k = k*w.a[n].pw(2*m)
            s = s+k
        return s.by(3) if f in (1, 2) else s

    def supk(self, w, f, e):
        """the same with K in place of K^2"""
        s = V(0)
        for lab, v in self.t[e, f]:
            k = V(v << (UN-20))
            for n, m in lab:
                k = k*w.a[n].pw(m)
            s = s+k
        return s.by(3) if f in (1, 2) else s


def six(n):
    """integral of chi_n^6"""
    r = {0: 1}
    for _ in range(6):
        t = {}
        for a, c in r.items():
            for k in range(abs(a-n), a+n+1, 2):
                t[k] = t.get(k, 0)+c
        r = t
    return r[0]


SIX = []


def upper(p, q, S, states, layer, show=None):
    """upper bound of log Z(2;4,4,4), plaquette weights normalised to mean 1"""
    if not SIX:
        SIX.extend(root_k(six(n), 1, 6) for n in range(46))
    w, d = Weight(p, q), Weight(2*p, q)
    u, u12, bi = w.u, w.u.pw(12), V.frac(q, p)
    al = V(alpha(w) << (UN-54))
    # integral of W^2: weight at 2b, closed pairs to energy 10, the rest by completeness
    r = d.c0.by(w.c0.sq())
    G = (r.pw(24)*(unit(S.w2)+d.u.pw(12)*(unit(S.zt2)*2+shells(d, layer, 12, 0)*unit(S.n2)))).top()
    # pairs with a layer state above energy 10 in the integral of W, with none, one and two insertions of S = sum of the 24 half traces
    near, n0, k = unit(S.zt)*2*u12, unit(S.n0)*u12, bi*22+u*16
    t = [shells(w, layer, 12, i) for i in range(3)]
    ka = bi*12+u*8
    miss = [near+n0*t[0], near*(k+8)+n0*(t[0]*(ka+8)+t[1]), near*(k.sq()+k*16+80)+n0*(t[0]*(ka.sq()+ka*16+80)+t[1]*(ka*2+16)+t[2])]
    H = []
    f = [w.a[n].sq()*(n+1)*SIX[n] for n in range(w.TOP)]
    for i in range(4):
        H.append((G*(total(states.sup(w, i, e) for e in range(6, states.top+1, 2))+tail(f, states.top+2, (2, 2, 2), (), FLUX[i]))).top())
    far4 = [(u.pw(8)*states.supk(w, i, 4)*G).top() for i in range(3)]
    far2 = (u12*16*G).top()
    out = {}
    for m in TWISTS:
        z = S.Z[m[0], m[1]+2*m[2]]
        s0, s1, s2 = [V(((z[2*i]-z[2*i+1]) << (UN-54))-miss[i].hi, ((z[2*i]+z[2*i+1]) << (UN-54))+miss[i].hi) for i in range(3)]
        col = [V(0), V(0)]
        for e in (4, 6, 8, 10):
            n, v = S.column(m, e)
            need(n == states.states(e, 0), 'number of states in the first column')
            col = [col[0]+unit(v[0]), col[1]+unit(v[1])]

        def blk(f, x, y):
            n, v = S.block(m, f, x, y)
            c = states.states(x, sum(f))*states.states(y, sum(f))
            need(n == c, 'number of pairs in a block')
            return unit(v)
        j2 = (blk(FLUX[0], 4, 4)+blk(FLUX[0], 4, 6)*2+far4[0]*2+H[0]).top()
        # Temple's inequality with v = 1 + al sum chi_1(p)
        mu = j2.rt().top()
        norm = 1+(al.sq()*24).by(u.pw(4))
        ray = (s0+al*s1*4+al.sq()*s2*4).by(norm).bot()
        sec = ((s0+al*s1*2).sq()+col[1]+u12*(1+al*48).sq()*G).by(norm).top()
        need(mu < ray, 'trial vector')
        lam = (sec-mu*ray).by(ray-mu).top()
        # T >= 0, so T^2 <= lam T and lam >= (a^2+c^2)/a, a = <1,T1>, c^2 = the rest of |T1|^2: the other eigenvalues have sum of squares a^2+2c^2+|J|^2-lam^2 <= |J|^2
        tr = lam.pw(4)+j2.sq()
        for f in range(3):
            o = [f]+[i for i in range(3) if i != f]
            a, zz = seen(m, o)
            A = [[None]*4 for _ in range(4)]
            for y in range(2):
                for l in range(2):
                    for y2 in range(2):
                        x = S.L[a, y, 2*l+y2]
                        e = unit(x[4])
                        v = (unit(x[zz])+V(-e.hi, e.hi))*u.sq()
                        A[y][2*l+y2] = v
                        A[2+y][2*(1-l)+y2] = v
            sq = [[total(A[i][k]*A[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
            size = [V(max(abs(x.lo), abs(x.hi))) for row in sq for x in row]
            hs = total(x.sq() for x in size).top().rt()
            op = V(max(sum(max(abs(x.lo), abs(x.hi)) for x in row) for row in A))
            e1 = tuple(int(i == f) for i in range(3))
            e2 = tuple(int(i != f) for i in range(3))
            b = (blk(e1, 2, 4)+blk(e1, 2, 6)+blk(e1, 2, 8)+far2).top()
            c = (blk(e1, 4, 4)+blk(e1, 4, 6)*2+far4[1]*2+H[1]).top()
            tr = tr+(hs+b).sq()+(b+c).sq()+b*2*(op+c.rt()).sq()
            tr = tr+(blk(e2, 4, 4)+blk(e2, 4, 6)*2+far4[2]*2+H[2]).sq()
        out[m] = (tr+H[3].sq()).top()
    y = [total(out[a, b, k].sq() for a in (0, 1) for b in (0, 1)).by(4) for k in (0, 1)]
    if show is not None:
        show.update(G=G, H=H, z=[max((out[m] for m in TWISTS if sum(m) == k), key=lambda x: x.hi) for k in range(4)], mixed=S.mixed, other=S.other, near=S.near)
    return ln((y[0].sq()+y[1].sq()).by(2).top()).top()

