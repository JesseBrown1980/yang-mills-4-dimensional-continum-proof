#!/usr/bin/env python3
"""VOL14-D3I: integer certificate of the charged inertia at the two D3F rational fixtures.

For each D3F fixture (delta = 1/36 and 1/30) and each of the 128 translation characters k of the primitive cell
(3, 6, 3, 3), the charged sector form 2 H_aug - H_ref (H_aug - c H_ref at c = 1/2, doubled) is assembled from D3F's
rational links and proved positive definite, with an explicit margin, on a space that contains the charged tangent space.

Arithmetic. Every quantity is a complex ball (x, y, r) of Python integers at scale 2^P: the value lies within r/2^P (in
modulus) of (x + I y)/2^P. Products, rescalings and the eight inverses carry explicit radius bounds; character phases
(+-1, +-I) and sums are exact. Nothing here uses floating point.

Assembly (D3H's conventions; the Bloch form of reviews 18 and 19). Link values are D3F's stereographic rationals
((D^2 - n^2) -+ 2 D n I)/(D^2 + n^2), D = 2^40, in the split representation of D3H (e+ = upper-right 1, e- = lower-left -4).
Every oriented positive plaquette contributes its curl pairing -s t/2 to H_ref and its mixed Wilson Hessian -(c + d)/2
to H_aug; every coarse face contributes -mu (a h - b g)/(2I) through its 10,473 ordered path pairs, with mu the face
gradient divided by |V|^2. Coefficients are accumulated with the cell offset d between the two covering links, and
M_k = sum_d T_d chi_k(d), chi_k(d) = I^(d0 k0 + 2 d1 k1 + d2 k2 + d3 k3).

Tangent space. Tree links are fixed by the gauge. For each face, the crossing link with the largest e- constraint
coefficient (at character -k) is a pivot: the checker verifies that no other face's e- row has that link in its support
and that the pivot coefficient ball excludes 0, and eliminates it, w_piv = X w_free. Only the e- family is used, so the
480-dimensional space described this way contains the tangent space cut out by both families, and positivity on it
implies positivity on the tangent space; no implication between the two families is claimed or needed.

Certificate. The Hermitian part of N^H (2 M_aug - M_ref) N is embedded as the real symmetric 960 x 960 matrix
[[Re, -Im], [Im, Re]], rounded to scale 2^Q with an entry radius, and factored by an integer fixed-point Cholesky of
A - sigma I (S = 2^CHOL). The residual A S - L L^T must be diagonally dominant with slack at least S (row radius sum + tau)
in every row; then every symmetric matrix in the enclosure is >= tau I, so 2 H_aug - H_ref >= tau 2^-Q I in the w_free
coordinates and H_aug - H_ref/2 is positive definite on the charged tangent space of that sector.
usage: python3 ym4_vol14d3i_charged_inertia.py [fixture] [cell] [cells]"""
import sys
from hashlib import sha256
from itertools import permutations
from math import isqrt
from operator import mul
from pathlib import Path
import ym4_vol14d3h_charged_replay as R3

SH, Z, OFF, LINKS, FACES, CHARS, FIX, CENTRES = R3.SH, R3.Z, R3.OFF, R3.LINKS, R3.FACES, R3.CHARS, R3.FIX, R3.CENTRES
add, step, wrap, word, walk, face, req = R3.add, R3.step, R3.wrap, R3.word, R3.walk, R3.face, R3.req
LIDX = {l: i for i, l in enumerate(LINKS)}
SW = (1, 2, 1, 1)
P = 80
Q = 48
CHOL = 32
SIGMA_DEN = 64
TAU_DEN = 128
ONE = 1 << P
ROUND = ONE - 1
BONE = (ONE, 0, 0)
BZERO = (0, 0, 0)


def cell(x):
    return tuple(v // n for v, n in zip(x, SH))


def cexp(k, d):
    return sum(a * b * s for a, b, s in zip(d, k, SW)) % 4


def bmul(a, b):
    ax, ay, ar = a
    bx, by, br = b
    return ((ax * bx - ay * by) >> P, (ax * by + ay * bx) >> P,
            (((abs(ax) + abs(ay)) * br + (abs(bx) + abs(by)) * ar + ar * br + ROUND) >> P) + 2)


def badd(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def bsub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] + b[2])


def bneg(a):
    return (-a[0], -a[1], a[2])


def bint(a, k):
    return (a[0] * k, a[1] * k, a[2] * abs(k))


def bfrac(a, num, den):
    return ((a[0] * num) // den, (a[1] * num) // den, (a[2] * abs(num) + den - 1) // den + 2)


def bi(a):
    return (-a[1], a[0], a[2])


def binv(b):
    bx, by, br = b
    n2 = bx * bx + by * by
    m = isqrt(n2)
    req(m > br + 2, "inverse_ball")
    return ((bx << 2 * P) // n2, (-by << 2 * P) // n2, (br << 2 * P) // ((m - br) * m) + 3)


def acc(T, key, v):
    e = T.get(key)
    if e is None:
        T[key] = [v[0], v[1], v[2]]
    else:
        e[0] += v[0]
        e[1] += v[1]
        e[2] += v[2]


class Ball:
    def __init__(self, ns):
        D2 = 1 << 80
        self.q = {}
        for k, n in ns.items():
            den = D2 + n * n
            a = ((D2 - n * n) << P) // den
            b = ((n << 41) << P) // den
            self.q[k] = ((a, -b, 2), (a, b, 2))
        self.tree = {(wrap(x), m) for c in CENTRES for z in OFF for x, m, s in walk(c, word(z))}
        req(len(self.tree) == 160 and all(ns[k] == 0 for k in self.tree), "tree")
        self.cross = {(wrap(x), m) for c, m in FACES for x, m in face(c, m)}
        req(len(self.cross) == 216 and not self.tree & self.cross, "faces")
        self.rows = {fm: self.mean(*fm) for fm in FACES}
        for fm in FACES:
            f = {(wrap(x), m) for x, m in face(*fm)}
            for row in self.rows[fm][2:]:
                req(all((wrap(k[0]), k[1]) in f or (wrap(k[0]), k[1]) not in self.cross for k in row), "face_support")
        self.mu = self.multipliers()

    @staticmethod
    def inc(d, k, v):
        d[k] = badd(d[k], v) if k in d else v

    def radd(self, a, c):
        r = dict(a[2])
        s = dict(a[3])
        for k, v in c[2].items():
            self.inc(r, k, v)
        for k, v in c[3].items():
            self.inc(s, k, v)
        return (badd(a[0], c[0]), badd(a[1], c[1]), r, s)

    def rfrac(self, a, num, den):
        return (bfrac(a[0], num, den), bfrac(a[1], num, den), {k: bfrac(v, num, den) for k, v in a[2].items()},
                {k: bfrac(v, num, den) for k, v in a[3].items()})

    def rmul(self, a, c):
        r = {}
        s = {}
        for k, v in a[2].items():
            self.inc(r, k, bmul(v, c[1]))
        for k, v in c[2].items():
            self.inc(r, k, bmul(a[0], v))
        for k, v in a[3].items():
            self.inc(s, k, bmul(v, c[0]))
        for k, v in c[3].items():
            self.inc(s, k, bmul(a[1], v))
        return (bmul(a[0], c[0]), bmul(a[1], c[1]), r, s)

    def rconj(self, a):
        return (a[1], a[0], {k: bneg(v) for k, v in a[2].items()}, {k: bneg(v) for k, v in a[3].items()})

    def redge(self, x, m, s):
        a, c = self.q[wrap(x), m]
        return (a, c, {(x, m): a}, {(x, m): c}) if s == 1 else (c, a, {(x, m): bneg(a)}, {(x, m): bneg(c)})

    def mean(self, c, m):
        one = (BONE, BONE, {}, {})
        zero = (BZERO, BZERO, {}, {})
        y = step(c, m, 3)

        def path(x, w):
            a = one
            for l in walk(x, w):
                a = self.rmul(a, self.redge(*l))
            return a

        def cache(c0):
            a = {Z: one}
            for z in sorted(OFF, key=lambda z: len(word(z)))[1:]:
                t = zero
                for j, s in word(z):
                    z0 = step(z, j, -s)
                    x = add(c0, z0)
                    t = self.radd(t, self.rmul(a[z0], self.redge(x if s == 1 else step(x, j, -1), j, s)))
                a[z] = self.rfrac(t, 1, len(word(z)))
            return a

        a, bc = cache(c), cache(y)
        out = zero
        for z in OFF:
            mid = ((m, 1),) * 3
            out = self.radd(out, self.rfrac(self.rmul(self.rmul(a[z], path(add(c, z), mid)), self.rconj(bc[z])), 1, 81))
        return out

    def plaquettes(self):
        for x, m in LINKS:
            for n in range(m + 1, 4):
                yield walk(x, ((m, 1), (n, 1), (m, -1), (n, -1)))

    def multipliers(self):
        grad = {l: BZERO for l in LINKS}
        for ls in self.plaquettes():
            a = c = BONE
            for x, m, s in ls:
                v, w = self.q[wrap(x), m]
                a = bmul(a, v if s == 1 else w)
                c = bmul(c, w if s == 1 else v)
            sine = bfrac(bi(bsub(a, c)), 1, 2)
            for x, m, s in ls:
                grad[wrap(x), m] = badd(grad[wrap(x), m], sine if s == 1 else bneg(sine))
        mu = {}
        for fm in FACES:
            g = BZERO
            for x, j in face(*fm):
                g = badd(g, grad[wrap(x), j])
            mu[fm] = bmul(g, binv(bmul(self.rows[fm][0], self.rows[fm][1])))
        return mu

    def jets(self, steps):
        A = []
        B = []
        up = []
        lo = []
        for x, m, s in steps:
            a, c = self.q[wrap(x), m]
            if s == 1:
                A.append(a)
                B.append(c)
                up.append(a)
                lo.append(bint(c, -4))
            else:
                A.append(c)
                B.append(a)
                up.append(bneg(a))
                lo.append(bint(c, 4))
        n = len(steps)
        pa = [BONE]
        pb = [BONE]
        for i in range(n):
            pa.append(bmul(pa[-1], A[i]))
            pb.append(bmul(pb[-1], B[i]))
        sa = [BONE] * (n + 1)
        sb = [BONE] * (n + 1)
        for i in range(n - 1, -1, -1):
            sa[i] = bmul(A[i], sa[i + 1])
            sb[i] = bmul(B[i], sb[i + 1])
        return A, B, up, lo, pa, pb, sa, sb

    @staticmethod
    def mixed(A, B, up, lo, pa, pb, sa, sb):
        n = len(A)
        C = {}
        Dm = {}
        At2 = bint(pa[n], -2)
        Bt2 = bint(pb[n], -2)
        for i in range(n):
            C[i, i] = At2
            Dm[i, i] = Bt2
            lc = bmul(pa[i], up[i])
            ld = bmul(pb[i], lo[i])
            midB = BONE
            midA = BONE
            for j in range(i + 1, n):
                C[i, j] = bmul(bmul(bmul(lc, midB), lo[j]), sa[j + 1])
                Dm[j, i] = bmul(bmul(bmul(ld, midA), up[j]), sb[j + 1])
                midB = bmul(midB, B[j])
                midA = bmul(midA, A[j])
        return C, Dm

    def assemble(self):
        Tref = {}
        Taug = {}

        def keys_of(steps):
            return [(LIDX[wrap(x), m], cell(x)) for x, m, s in steps]

        def key(ks, i, j):
            a, ci = ks[i]
            b, cj = ks[j]
            return (tuple(p - q for p, q in zip(ci, cj)), a, b)

        for ls in self.plaquettes():
            A, B, up, lo, pa, pb, sa, sb = self.jets(ls)
            ks = keys_of(ls)
            n = len(ls)
            U = [bmul(bmul(pa[i], up[i]), sb[i + 1]) for i in range(n)]
            L = [bmul(bmul(pb[i], lo[i]), sa[i + 1]) for i in range(n)]
            for i in range(n):
                for j in range(n):
                    acc(Tref, key(ks, i, j), bfrac(bmul(U[i], L[j]), -1, 2))
            C, Dm = self.mixed(A, B, up, lo, pa, pb, sa, sb)
            for ij in set(C) | set(Dm):
                acc(Taug, key(ks, *ij), bfrac(badd(C.get(ij, BZERO), Dm.get(ij, BZERO)), -1, 2))
        for fm in FACES:
            c, m = fm
            fac = bfrac(bi(self.mu[fm]), 1, 2)
            fA0 = bmul(fac, self.rows[fm][0])
            fB0 = bmul(fac, self.rows[fm][1])
            mid = ((m, 1),) * 3
            for z in OFF:
                ps = tuple(permutations(word(z)))
                wd = 81 * len(ps) * len(ps)
                fA = bfrac(fA0, 1, wd)
                fB = bfrac(fB0, 1, wd)
                for a0 in ps:
                    for b0 in ps:
                        steps = walk(c, a0 + mid + tuple((j, -s) for j, s in reversed(b0)))
                        C, Dm = self.mixed(*self.jets(steps))
                        ks = keys_of(steps)
                        for ij in set(C) | set(Dm):
                            v = bmul(fA, Dm[ij]) if ij in Dm else BZERO
                            if ij in C:
                                v = bsub(v, bmul(fB, C[ij]))
                            acc(Taug, key(ks, *ij), v)
        return Tref, Taug


def prepare(T, nt):
    by = {}
    for (d, a, b), v in T.items():
        i, j = nt[a], nt[b]
        if i >= 0 and j >= 0:
            by.setdefault(d, []).append((i, j, v[0], v[1], v[2]))
    return by


def sector_matrix(byA, byR, k, n):
    MX = [[0] * n for unused in range(n)]
    MY = [[0] * n for unused in range(n)]
    MR = [[0] * n for unused in range(n)]
    for by, w in ((byA, 2), (byR, -1)):
        aw = abs(w)
        for d, ents in by.items():
            e = cexp(k, d)
            for i, j, x, y, r in ents:
                if e == 1:
                    x, y = -y, x
                elif e == 2:
                    x, y = -x, -y
                elif e == 3:
                    x, y = y, -x
                MX[i][j] += w * x
                MY[i][j] += w * y
                MR[i][j] += aw * r
    return MX, MY, MR


def erows(rep, mk, nt):
    rows = []
    for fm in FACES:
        row = {}
        for (x, m), v in rep.rows[fm][3].items():
            j = nt[LIDX[wrap(x), m]]
            if j < 0:
                continue
            e = cexp(mk, cell(x))
            vx, vy = v[0], v[1]
            if e == 1:
                vx, vy = -vy, vx
            elif e == 2:
                vx, vy = -vx, -vy
            elif e == 3:
                vx, vy = vy, -vx
            row[j] = badd(row[j], (vx, vy, v[2])) if j in row else (vx, vy, v[2])
        rows.append(row)
    return rows


def reduce_sector(MX, MY, MR, piv, X, F):
    n = len(F)
    fp = {j: i for i, j in enumerate(F)}
    HX = [[MX[a][b] for b in F] for a in F]
    HY = [[MY[a][b] for b in F] for a in F]
    HR = [[MR[a][b] for b in F] for a in F]
    Xf = [{fp[j]: v for j, v in X[e].items()} for e in range(len(piv))]
    for e, p in enumerate(piv):
        colx = [MX[a][p] for a in F]
        coly = [MY[a][p] for a in F]
        colr = [MR[a][p] for a in F]
        rowx = [MX[p][b] for b in F]
        rowy = [MY[p][b] for b in F]
        rowr = [MR[p][b] for b in F]
        for j, (xx, xy, xr) in Xf[e].items():
            xa = abs(xx) + abs(xy)
            for i in range(n):
                cx, cy, cr = colx[i], coly[i], colr[i]
                HXi, HYi, HRi = HX[i], HY[i], HR[i]
                HXi[j] += (cx * xx - cy * xy) >> P
                HYi[j] += (cx * xy + cy * xx) >> P
                HRi[j] += (((abs(cx) + abs(cy)) * xr + xa * cr + cr * xr + ROUND) >> P) + 2
            HXj, HYj, HRj = HX[j], HY[j], HR[j]
            for i in range(n):
                cx, cy, cr = rowx[i], rowy[i], rowr[i]
                HXj[i] += (cx * xx + cy * xy) >> P
                HYj[i] += (cy * xx - cx * xy) >> P
                HRj[i] += (((abs(cx) + abs(cy)) * xr + xa * cr + cr * xr + ROUND) >> P) + 2
    for e, p in enumerate(piv):
        Y = {}
        for f, pf in enumerate(piv):
            m = (MX[p][pf], MY[p][pf], MR[p][pf])
            for j, v in Xf[f].items():
                t = bmul(m, v)
                Y[j] = badd(Y[j], t) if j in Y else t
        for i, (xx, xy, xr) in Xf[e].items():
            xc = (xx, -xy, xr)
            HXi, HYi, HRi = HX[i], HY[i], HR[i]
            for j, v in Y.items():
                t = bmul(xc, v)
                HXi[j] += t[0]
                HYi[j] += t[1]
                HRi[j] += t[2]
    return HX, HY, HR


def embed(HX, HY, HR):
    n = len(HX)
    sh = P - Q + 1
    up = (1 << sh) - 1
    A = [[0] * (2 * n) for unused in range(2 * n)]
    rowrad = [0] * (2 * n)
    for i in range(n):
        for j in range(i, n):
            re = (HX[i][j] + HX[j][i]) >> sh
            im = (HY[i][j] - HY[j][i]) >> sh if j != i else 0
            rad = ((HR[i][j] + HR[j][i] + up) >> sh) + 1
            A[i][j] = A[j][i] = A[i + n][j + n] = A[j + n][i + n] = re
            A[i][j + n] = A[j + n][i] = -im
            A[i + n][j] = A[j][i + n] = im
            rowrad[i] += 2 * rad
            rowrad[i + n] += 2 * rad
            if j != i:
                rowrad[j] += 2 * rad
                rowrad[j + n] += 2 * rad
    return A, rowrad


def certify(A, rowrad):
    n = len(A)
    S = 1 << CHOL
    sigma = (1 << Q) // SIGMA_DEN
    tau = (1 << Q) // TAU_DEN
    # row i of L has length i + 1 and its entries beyond the current column are still 0, so map() over two rows
    # stops at the shorter one and every partial sum below is exactly sum_{k <= min} L[i][k] L[j][k].
    L = [[0] * (i + 1) for i in range(n)]
    for j in range(n):
        Lj = L[j]
        d = (A[j][j] - sigma) * S - sum(map(mul, Lj, Lj))
        req(d > 0, "cholesky_pivot")
        Lj[j] = isqrt(d)
        piv = Lj[j]
        for i in range(j + 1, n):
            Li = L[i]
            Li[j] = (A[i][j] * S - sum(map(mul, Li, Lj))) // piv
    off = [0] * n
    least = None
    for i in range(n):
        Li = L[i]
        Ai = A[i]
        for j in range(i):
            v = abs(Ai[j] * S - sum(map(mul, Li, L[j])))
            off[i] += v
            off[j] += v
    for i in range(n):
        slack = A[i][i] * S - sum(map(mul, L[i], L[i])) - off[i] - S * (rowrad[i] + tau)
        req(slack >= 0, "diagonal_dominance")
        least = slack if least is None else min(least, slack)
    return least


def sector(rep, byA, byR, nt_list, nt, k):
    mk = tuple(-x for x in k)
    rows = erows(rep, mk, nt)
    piv = []
    for e, fm in enumerate(FACES):
        cand = sorted({nt[LIDX[wrap(x), m]] for x, m in face(*fm)} & set(rows[e]))
        req(cand, "pivot_candidates")
        p = max(cand, key=lambda j: rows[e][j][0] * rows[e][j][0] + rows[e][j][1] * rows[e][j][1])
        v = rows[e][p]
        req(v[0] * v[0] + v[1] * v[1] > (v[2] + 1) * (v[2] + 1), "pivot_excludes_zero")
        req(all(p not in rows[f] for f in range(len(FACES)) if f != e), "pivot_structural_zero")
        piv.append(p)
    pset = set(piv)
    X = []
    for e, p in enumerate(piv):
        inv = bneg(binv(rows[e][p]))
        X.append({j: bmul(v, inv) for j, v in rows[e].items() if j != p})
        req(not (set(X[-1]) & pset), "pivot_block_diagonal")
    F = [j for j in range(len(nt_list)) if j not in pset]
    MX, MY, MR = sector_matrix(byA, byR, k, len(nt_list))
    HX, HY, HR = reduce_sector(MX, MY, MR, piv, X, F)
    A, rowrad = embed(HX, HY, HR)
    digest = sha256(("\n".join(",".join(map(str, row)) for row in A)).encode("ascii")).hexdigest()
    least = certify(A, rowrad)
    return len(F), max(rowrad), least, digest


def main():
    here = Path(__file__).resolve().parent
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else here.parent / "docs/certificate-atlas/FIXTURE-YM4-VOL14D3F-RATIONAL-STAGGERED-20261126.txt"
    cell_ = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    cells = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    req(0 <= cell_ < cells, "cell")
    data = path.read_bytes()
    req(sha256(data).hexdigest() == FIX, "source")
    for line in data.decode("ascii").splitlines():
        d, vs, w = line.split("|")
        vals = tuple(map(int, vs.split(",")))
        req(len(w) == 648 and len(vals) == 33, "shape")
        mine = [i for i in range(len(CHARS)) if (i + (0 if d == "36" else 1)) % cells == cell_]
        if not mine:
            continue
        ns = dict(zip(LINKS, (vals[int(ch, 36)] for ch in w)))
        rep = Ball(ns)
        Tref, Taug = rep.assemble()
        nt_list = [i for i, l in enumerate(LINKS) if l not in rep.tree]
        req(len(nt_list) == 488, "non_tree")
        nt = [-1] * len(LINKS)
        for pos, i in enumerate(nt_list):
            nt[i] = pos
        byA = prepare(Taug, nt)
        byR = prepare(Tref, nt)
        print("D3I_ASSEMBLED|delta=1/" + d + "|ref_entries=" + str(len(Tref)) + "|aug_entries=" + str(len(Taug))
              + "|max_radius_ulps=" + str(max(v[2] for v in list(Tref.values()) + list(Taug.values()))) + "|P=" + str(P), flush=True)
        for i in mine:
            k = CHARS[i]
            dim, rad, least, digest = sector(rep, byA, byR, nt_list, nt, k)
            print("D3I|delta=1/" + d + "|sector=" + str(i) + "|key=" + ",".join(map(str, k)) + "|dim=" + str(dim)
                  + "|real_dim=" + str(2 * dim) + "|pencil=2H_aug-H_ref|psd=PASS|margin=1/" + str(TAU_DEN)
                  + "|max_row_radius=" + str(rad) + "|least_slack=" + str(least) + "|matrix_sha256=" + digest, flush=True)
    print("D3I_CELL_PASS|cell=" + str(cell_) + "|cells=" + str(cells) + "|c=1/2|scope=CHARGED_SECTORS_AT_D3F_FIXTURES")


if __name__ == "__main__":
    main()
