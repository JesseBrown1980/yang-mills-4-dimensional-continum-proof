#!/usr/bin/env python3
"""VOL14-D3P helpers: exact (integer ball) non-Abelian building blocks of the H_aug square piece at a rational SU(2) field.

Balls.  A quaternion ball (a, b, c, d, r) is the set of quaternions whose components differ from (a, b, c, d)/2^P by at most
r/2^P each; a scalar ball (c, r) likewise.  Every product is rounded by floor division and the rounding is absorbed into r.
Links are D3F-style stereographic rationals q = ((D^2 - |n|^2) + 2 D (n1 i + n2 j + n3 k)) / (D^2 + |n|^2), n an integer
3-vector and D = 2^40, so every link is exactly unitary.

Geometry (coarse torus side MC = 2, fine side 6): fine site s, link index sidx(s) * 4 + m; block X has centre 3 X and the 81
sites 3 X + LOC; block index = lexicographic order of the coarse coordinates.

Square (X0, p), p = (i, j): corners X0, X0 + e_i, X0 + e_j, X0 + e_i + e_j; faces (corner 0, i), (0, j), (1, j), (2, i).
Columns: D2S's integer z-basis (240 per block and colour, D3L link coordinates), colour-major per corner (index
u * 720 + c * 240 + jb).  Crossing links of block u in direction m are rotated by Rt = Ad(qbar)/|q|^2 with q the sum of the
block's 27 crossing links in direction m (the coarse-link transport of reviews 44-47), and T_U P subtracts LR^-1 (row . v)
on each face's 27 crossing links.  The square form is the Wilson Hessian of the 81 plaquettes of plane p based in X0 plus,
for each of the four faces, minus the face Hessian weighted by the square's gradient-attributed multiplier share.
Integer arithmetic only."""
from itertools import permutations, product
from math import isqrt
from operator import mul

MC = 2
SIDE = 3 * MC
LOC = list(product((-1, 0, 1), repeat=4))
PLANES = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
COARSE = list(product(range(MC), repeat=4))


def sidx(s):
    s = [v % SIDE for v in s]
    return ((s[0] * SIDE + s[1]) * SIDE + s[2]) * SIDE + s[3]


def unit(m):
    return tuple(1 if k == m else 0 for k in range(4))


def path_of(z):
    out = []
    for i, v in enumerate(z):
        out += [(i, 1 if v > 0 else -1)] * abs(v)
    return out


def bidx(X):
    X = [v % MC for v in X]
    return ((X[0] * MC + X[1]) * MC + X[2]) * MC + X[3]

P = 80
ONE = 1 << P
DST = 1 << 40


def qrat(n):
    n1, n2, n3 = n
    nn = n1 * n1 + n2 * n2 + n3 * n3
    den = DST * DST + nn
    num = (DST * DST - nn, 2 * DST * n1, 2 * DST * n2, 2 * DST * n3)
    return tuple((v << P) // den for v in num) + (1,)


QONE = (ONE, 0, 0, 0, 0)
QZERO = (0, 0, 0, 0, 0)
E3 = ((0, ONE, 0, 0, 0), (0, 0, ONE, 0, 0), (0, 0, 0, ONE, 0))


def qmul(x, y):
    a1, b1, c1, d1, r1 = x
    a2, b2, c2, d2, r2 = y
    a = (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2) >> P
    b = (a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2) >> P
    c = (a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2) >> P
    d = (a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2) >> P
    n1 = abs(a1) + abs(b1) + abs(c1) + abs(d1)
    n2 = abs(a2) + abs(b2) + abs(c2) + abs(d2)
    r = ((n1 * r2 + n2 * r1 + 4 * r1 * r2) >> P) + 2
    return (a, b, c, d, r)


def qconj(x):
    return (x[0], -x[1], -x[2], -x[3], x[4])


def qadd(x, y):
    return tuple(u + v for u, v in zip(x, y))


def qscale(x, num, den):
    """x * num/den (exact rational factor)."""
    return tuple((v * num) // den for v in x[:4]) + (((x[4] * abs(num)) // abs(den)) + 2,)


def comp(x, i):
    return (x[i], x[4])


def sadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def sscale(x, num, den):
    return ((x[0] * num) // den, (x[1] * abs(num)) // abs(den) + 2)


def plaquette_hessian(A0, A1, A2c, A3c):
    """12 x 12 scalar balls of the Hessian of 1 - Re tr/2 U_p (bgH.wilson_hessian), U_p = A0 A1 A2c A3c with A2c, A3c the
    conjugated backward links; slot order (A0, A1, A2c, A3c), colours a = 0..2 inside each slot."""
    s = (1, 1, -1, -1)
    A01 = qmul(A0, A1)
    A012 = qmul(A01, A2c)
    A23 = qmul(A2c, A3c)
    Up = qmul(A012, A3c)
    g = (A0, A01, A01, A012)
    h = (qmul(A1, A23), A23, A23, A3c)
    mm = {(0, 1): A1, (0, 2): A1, (0, 3): qmul(A1, A2c), (1, 2): QONE, (1, 3): A2c, (2, 3): A2c}
    Hp = [[(0, 0)] * 12 for _ in range(12)]
    for i in range(4):
        for a in range(3):
            Hp[3 * i + a][3 * i + a] = comp(Up, 0)
    for (i, j), mij in mm.items():
        G = qmul(h[j], g[i])
        sg = s[i] * s[j]
        for a in range(3):
            v = qmul(qmul(G, E3[a]), mij)
            for bb in range(3):
                c = comp(v, 1 + bb)
                c = (c[0] * sg, c[1])
                Hp[3 * i + a][3 * j + bb] = c
                Hp[3 * j + bb][3 * i + a] = c
    return Hp


# ---------------------------------------------------------------- scalar ball helpers
def smul(x, y, shift=P):
    return ((x[0] * y[0]) >> shift, ((abs(x[0]) * y[1] + abs(y[0]) * x[1] + x[1] * y[1]) >> shift) + 2)


def ssub(x, y):
    return (x[0] - y[0], x[1] + y[1])


def sneg(x):
    return (-x[0], x[1])


def ssqrt(x):
    c, r = x
    if c - r <= 0:
        raise ValueError("ssqrt: ball touches 0")
    lo = isqrt((c - r) << P)
    return (isqrt(c << P), ((r << P) // (2 * lo)) + 2)


def sinv(x):
    c, r = x
    if abs(c) - r <= 0:
        raise ValueError("sinv: ball touches 0")
    return ((ONE << P) // c, ((r << (2 * P)) // ((abs(c) - r) * abs(c))) + 2)


def qsmul(x, s, shift=P):
    """quaternion ball times scalar ball."""
    c, r = s
    n = max(abs(v) for v in x[:4])
    return tuple((v * c) >> shift for v in x[:4]) + (((n * r + abs(c) * x[4] + x[4] * r) >> shift) + 2,)


def inv3(M):
    """inverse of a 3x3 matrix of scalar balls via the adjugate."""
    def cof(i, j):
        r = [k for k in range(3) if k != i]
        c = [k for k in range(3) if k != j]
        v = ssub(smul(M[r[0]][c[0]], M[r[1]][c[1]]), smul(M[r[0]][c[1]], M[r[1]][c[0]]))
        return v if (i + j) % 2 == 0 else sneg(v)
    C = [[cof(i, j) for j in range(3)] for i in range(3)]
    det = sadd(sadd(smul(M[0][0], C[0][0]), smul(M[0][1], C[0][1])), smul(M[0][2], C[0][2]))
    di = sinv(det)
    return [[smul(C[j][i], di) for j in range(3)] for i in range(3)]


def steps_product(qf, start, steps, sidx, unit):
    """path from fine site `start` along steps [(m, +-1)]: product ball and insertions (link, sign, prefix, suffix)."""
    facs, links = [], []
    r = tuple(start)
    for m, sg in steps:
        if sg > 0:
            li = sidx(r) * 4 + m
            facs.append(qf(li))
            links.append((li, 1))
            r = tuple(a + b for a, b in zip(r, unit(m)))
        else:
            r = tuple(a - b for a, b in zip(r, unit(m)))
            li = sidx(r) * 4 + m
            facs.append(qconj(qf(li)))
            links.append((li, -1))
    n = len(facs)
    pre = [QONE]
    for f in facs:
        pre.append(qmul(pre[-1], f))
    suf = [QONE] * (n + 1)
    for i in range(n - 1, -1, -1):
        suf[i] = qmul(facs[i], suf[i + 1])
    ins = []
    for i, (li, sg) in enumerate(links):
        ins.append((li, sg, pre[i + 1], suf[i + 1]) if sg > 0 else (li, sg, pre[i], suf[i]))
    return pre[-1], ins


def face_row(qf, Xc, mu, LOC, path_of, sidx, unit):
    """bgH.vol14c_map for one face (coarse site Xc, direction mu): returns (B, |V|, rows) with rows {link: 3x3 [c][a]}."""
    y = tuple(3 * v for v in Xc)
    y0 = tuple(3 * v for v in unit(mu))
    V = QZERO
    terms = []
    for z in LOC:
        conns = sorted(set(permutations(path_of(z))))
        nc = len(conns)
        Abar, Cbar, Ains, Cins = QZERO, QZERO, [], []
        for c in conns:
            pr, ins = steps_product(qf, tuple(a + b for a, b in zip(y, (0, 0, 0, 0))), list(c), sidx, unit)
            Abar = qadd(Abar, qscale(pr, 1, nc))
            Ains += [(i, nc) for i in ins]
            rev = [(m, -sg) for m, sg in reversed(c)]
            pr, ins = steps_product(qf, tuple(a + b + d for a, b, d in zip(y, y0, z)), rev, sidx, unit)
            Cbar = qadd(Cbar, qscale(pr, 1, nc))
            Cins += [(i, nc) for i in ins]
        M, Mins = steps_product(qf, tuple(a + b for a, b in zip(y, z)), [(mu, 1)] * 3, sidx, unit)
        V = qadd(V, qscale(qmul(qmul(Abar, M), Cbar), 1, 81))
        terms.append((Abar, Ains, M, Mins, Cbar, Cins))
    nV2 = comp(qmul(V, qconj(V)), 0)
    nV = ssqrt(nV2)
    inv_nV = sinv(nV)
    B = qsmul(V, inv_nV)
    Bbar = qconj(B)
    rows = {}
    for Abar, Ains, M, Mins, Cbar, Cins in terms:
        MC = qmul(M, Cbar)
        AM = qmul(Abar, M)
        groups = [(Ains, None, MC), ([(i, 1) for i in Mins], Abar, Cbar), (Cins, AM, None)]
        for ins, left, right in groups:
            for (li, sg, pre, suf), wden in ins:
                pf = pre if left is None else qmul(left, pre)
                sf = suf if right is None else qmul(suf, right)
                Lq = qmul(Bbar, pf)
                blk = rows.setdefault(li, [[(0, 0)] * 3 for _ in range(3)])
                for a in range(3):
                    v = qmul(qmul(Lq, E3[a]), sf)
                    for c in range(3):
                        t = sscale(smul(comp(v, 1 + c), inv_nV), sg, 81 * wden)
                        blk[c][a] = sadd(blk[c][a], t)
    return B, nV, rows


# ---------------------------------------------------------------- gradient, multipliers, shares
def plaquette_grad(A0, A1, A2c, A3c):
    """gradient of 1 - Re tr/2 U_p in the 4 slots: list of 3 scalar balls per slot ((h_i g_i)_a * s_i, common.grad_S)."""
    s = (1, 1, -1, -1)
    A01 = qmul(A0, A1)
    A012 = qmul(A01, A2c)
    A23 = qmul(A2c, A3c)
    g = (A0, A01, A01, A012)
    h = (qmul(A1, A23), A23, A23, A3c)
    out = []
    for i in range(4):
        hg = qmul(h[i], g[i])
        out.append([(hg[1 + a] * s[i], hg[4]) for a in range(3)])
    return out


def add_grad(acc, links, grads):
    for li, gv in zip(links, grads):
        cur = acc.get(li)
        acc[li] = gv if cur is None else [sadd(cur[a], gv[a]) for a in range(3)]


# ---------------------------------------------------------------- face Hessian bases (haug_sq.face_hessian, exact)
def face_hessian_bases(qf, Xc, mu, Cbar, LOC, path_of, sidx, unit):
    """Hessian of h_c(x) = Im(Cbar V_e(U e^x))_c for c = 0, 1, 2 (unit multipliers), face (Xc, mu); returns
    {(row, col): [ball_c0, ball_c1, ball_c2]} with row/col = link * 3 + colour, symmetric (both orders stored).
    Weights 1/(81 nc^2) per ordered connector pair (haug_sq.face_paths)."""
    start = tuple(3 * v for v in Xc)
    H = {}

    def addto(key, vals):
        cur = H.get(key)
        H[key] = list(vals) if cur is None else [sadd(cur[c], vals[c]) for c in range(3)]

    for z in LOC:
        conns = sorted(set(permutations(path_of(z))))
        nc = len(conns)
        wden = 81 * nc * nc
        for a0 in conns:
            for b0 in conns:
                steps = list(a0) + [(mu, 1)] * 3 + [(m, -s) for m, s in reversed(b0)]
                x = start
                LI, SG, F = [], [], []
                for m, s in steps:
                    if s > 0:
                        li = sidx(x) * 4 + m
                        x = tuple(p + q for p, q in zip(x, unit(m)))
                        F.append(qf(li))
                    else:
                        x = tuple(p - q for p, q in zip(x, unit(m)))
                        li = sidx(x) * 4 + m
                        F.append(qconj(qf(li)))
                    LI.append(li)
                    SG.append(s)
                n = len(F)
                pre = [QONE]
                for f in F:
                    pre.append(qmul(pre[-1], f))
                suf = [QONE] * (n + 1)
                for k in range(n - 1, -1, -1):
                    suf[k] = qmul(F[k], suf[k + 1])
                A = [pre[k + 1] if SG[k] > 0 else pre[k] for k in range(n)]
                Bq = [suf[k + 1] if SG[k] > 0 else suf[k] for k in range(n)]
                CP = qmul(Cbar, pre[n])
                hv = [(-CP[1 + c] // wden, CP[4] // wden + 2) for c in range(3)]      # -w Im(Cbar P)_c
                for k in range(n):
                    for a in range(3):
                        addto((LI[k] * 3 + a, LI[k] * 3 + a), hv)
                CA = [qmul(Cbar, A[k]) for k in range(n)]
                Sb = [[qmul(E3[bb], Bq[k2]) for bb in range(3)] for k2 in range(n)]
                for k in range(n):
                    Ta = [qmul(CA[k], E3[a]) for a in range(3)]
                    Akc = qconj(A[k])
                    for k2 in range(k + 1, n):
                        Mkk = qmul(Akc, A[k2])
                        sg = SG[k] * SG[k2]
                        for a in range(3):
                            TM = qmul(Ta[a], Mkk)
                            for bb in range(3):
                                Q = qmul(TM, Sb[k2][bb])
                                vals = [((Q[1 + c] * sg) // wden, Q[4] // wden + 2) for c in range(3)]
                                addto((LI[k] * 3 + a, LI[k2] * 3 + bb), vals)
                                addto((LI[k2] * 3 + bb, LI[k] * 3 + a), vals)
    return H


# ---------------------------------------------------------------- squares


def rot_bar(q):
    """3x3 scalar balls: column a = (qbar e_a q)_{1..3} / |q|^2."""
    n2i = sinv(comp(qmul(q, qconj(q)), 0))
    R = [[None] * 3 for _ in range(3)]
    for a in range(3):
        v = qmul(qmul(qconj(q), E3[a]), q)
        for c in range(3):
            R[c][a] = smul(comp(v, 1 + c), n2i)
    return R


def mv3(M, v):
    return [sadd(sadd(smul(M[c][0], v[0]), smul(M[c][1], v[1])), smul(M[c][2], v[2])) for c in range(3)]


class SquareExact:
    def __init__(self, qf, X0c, pi, geo):
        """geo: dict with LINKS, cols (z_basis), LOC, path_of, sidx(site tuple), unit(m), side (fine torus side), planes."""
        self.qf, self.geo = qf, geo
        self.planes = geo["planes"]
        i, j = self.planes[pi]
        self.i, self.j = i, j
        u_ = geo["unit"]
        self.loc = [(0, 0, 0, 0), u_(i), u_(j), tuple(a + b for a, b in zip(u_(i), u_(j)))]
        self.Xc = [tuple((a + b) % geo["Mc"] for a, b in zip(X0c, l)) for l in self.loc]
        self.cent = [tuple(3 * a for a in xc) for xc in self.Xc]

    def li(self, site, m):
        side = self.geo["side"]
        return self.geo["sidx"](tuple(a % side for a in site)) * 4 + m

    def faces(self):
        """the square's four faces: (corner u, direction mu) -> (link list, rows, LR^-1)."""
        out = []
        for u, mu in ((0, self.i), (0, self.j), (1, self.j), (2, self.i)):
            B, nV, rows = face_row(self.qf, self.Xc[u], mu, self.geo["LOC"], self.geo["path_of"], self.geo["sidx"], self.geo["unit"])
            cl = [self.li(tuple(a + b for a, b in zip(self.cent[u], x)), mu) for x in self.geo["LOC"] if x[mu] == 1]
            LR = [[(0, 0)] * 3 for _ in range(3)]
            for l in cl:
                for c in range(3):
                    for a in range(3):
                        LR[c][a] = sadd(LR[c][a], rows[l][c][a])
            out.append((u, mu, cl, rows, inv3(LR), B, nV))
        return out

    def columns(self, faces):
        """2880 constrained, transported columns: list of dicts {link: [3 scalar balls]}; index u*720 + a*240 + jb."""
        g = self.geo
        rot = {}
        for u in range(4):
            for m in range(4):
                q = QZERO
                for x in g["LOC"]:
                    if x[m] == 1:
                        q = qadd(q, self.qf(self.li(tuple(a + b for a, b in zip(self.cent[u], x)), m)))
                rot[u, m] = rot_bar(q)
        cols = [None] * 2880
        Z = (0, 0)
        for u in range(4):
            for jb, col in enumerate(g["cols"]):
                for a in range(3):
                    v = {}
                    for lt, cf in col.items():
                        x, m = g["LINKS"][lt]
                        l = self.li(tuple(p + q for p, q in zip(self.cent[u], x)), m)
                        if x[m] == 1:
                            vec = [(rot[u, m][c][a][0] * cf, rot[u, m][c][a][1] * abs(cf)) for c in range(3)]
                        else:
                            vec = [(cf << P, 0) if c == a else Z for c in range(3)]
                        v[l] = vec
                    shifts = []
                    for (fu, mu, cl, rows, LRi, B, nV) in faces:
                        acc = [Z, Z, Z]
                        hit = False
                        for l, vec in v.items():
                            r = rows.get(l)
                            if r is not None:
                                hit = True
                                acc = [sadd(acc[c], sadd(sadd(smul(r[c][0], vec[0]), smul(r[c][1], vec[1])), smul(r[c][2], vec[2]))) for c in range(3)]
                        if hit:
                            shifts.append((cl, mv3(LRi, acc)))
                    for cl, s in shifts:
                        for l in cl:
                            cur = v.get(l, [Z, Z, Z])
                            v[l] = [(cur[c][0] - s[c][0], cur[c][1] + s[c][1]) for c in range(3)]
                    cols[u * 720 + a * 240 + jb] = v
        return cols


def wilson_rows(sq, cols):
    """(W, V): for each plaquette of the square's plane based in block X0 and slot-colour alpha (12 per plaquette),
    W[alpha] = column values on that (link, colour) and V = Hp W (the exact plaquette Hessian), both over the 2880 columns."""
    g = sq.geo
    i, j = sq.i, sq.j
    u_ = g["unit"]
    W, V = [], []
    Z = (0, 0)
    for x in g["LOC"]:
        s0 = tuple(a + b for a, b in zip(sq.cent[0], x))
        si = tuple(a + b for a, b in zip(s0, u_(i)))
        sj = tuple(a + b for a, b in zip(s0, u_(j)))
        L4 = [sq.li(s0, i), sq.li(si, j), sq.li(sj, i), sq.li(s0, j)]
        Hp = plaquette_hessian(sq.qf(L4[0]), sq.qf(L4[1]), qconj(sq.qf(L4[2])), qconj(sq.qf(L4[3])))
        Wp = []
        for k in range(4):
            for a in range(3):
                Wp.append([(col[L4[k]][a] if L4[k] in col else Z) for col in cols])
        nc = len(cols)
        for r in range(12):
            vr = [Z] * nc
            for s_ in range(12):
                h = Hp[r][s_]
                if h[0] == 0 and h[1] == 0:
                    continue
                ws = Wp[s_]
                vr = [sadd(vr[c], smul(h, ws[c])) if ws[c] is not Z else vr[c] for c in range(nc)]
            V.append(vr)
        W.extend(Wp)
    return W, V


def square_shares(sq, faces):
    """gradient-attributed shares m^(X0,p)_e (m units: lambda / |V|) of the square's four faces."""
    g = sq.geo
    i, j = sq.i, sq.j
    u_ = g["unit"]
    acc = {}
    for x in g["LOC"]:
        s0 = tuple(a + b for a, b in zip(sq.cent[0], x))
        si = tuple(a + b for a, b in zip(s0, u_(i)))
        sj = tuple(a + b for a, b in zip(s0, u_(j)))
        L4 = [sq.li(s0, i), sq.li(si, j), sq.li(sj, i), sq.li(s0, j)]
        grads = plaquette_grad(sq.qf(L4[0]), sq.qf(L4[1]), qconj(sq.qf(L4[2])), qconj(sq.qf(L4[3])))
        add_grad(acc, L4, grads)
    out = []
    for (fu, mu, cl, rows, LRi, B, nV) in faces:
        gs = [(0, 0)] * 3
        for l in cl:
            if l in acc:
                gs = [sadd(gs[a], acc[l][a]) for a in range(3)]
        lam = [sadd(sadd(smul(LRi[0][c], gs[0]), smul(LRi[1][c], gs[1])), smul(LRi[2][c], gs[2])) for c in range(3)]
        inv = sinv(nV)
        out.append([smul(lam[c], inv) for c in range(3)])
    return out


FACE_CORNERS = ((0, 1), (0, 2), (1, 3), (2, 3))


def face_part(faces, shares, Hb_list, cols, colidx):
    """- sum over the square's faces of M_f^T (sum_c m_c H_c) M_f on the columns `cols` (global indices colidx, used to
    keep only the face's two corners).  Returns (centre matrix, radius matrix) at scale 2^P."""
    n = len(cols)
    Gc = [[0] * n for _ in range(n)]
    Gr = [[0] * n for _ in range(n)]
    for f, (fu, mu, cl, rows, LRi, B, nV) in enumerate(faces):
        u1, u2 = FACE_CORNERS[f]
        act = [k for k in range(n) if colidx[k] // 720 in (u1, u2)]
        Hb = Hb_list[f]
        m = shares[f]
        Hf = {}
        for (r, c), vals in Hb.items():
            v = sadd(sadd(smul(m[0], vals[0]), smul(m[1], vals[1])), smul(m[2], vals[2]))
            Hf.setdefault(c, []).append((r, v))
        # sparse columns on face rows: col -> {row: ball}
        Mf = {}
        for k in act:
            d = {}
            for l, vec in cols[k].items():
                for a in range(3):
                    key = l * 3 + a
                    if key in Hf and (vec[a][0] or vec[a][1]):
                        d[key] = vec[a]
            Mf[k] = d
        HM = {}
        for k in act:
            out = {}
            for s, ms in Mf[k].items():
                for r, h in Hf[s]:
                    out[r] = sadd(out.get(r, (0, 0)), smul(h, ms))
            HM[k] = out
        for ia, a in enumerate(act):
            da = Mf[a]
            for b in act[ia:]:
                hb = HM[b]
                c = 0
                rad = 0
                for s, ms in da.items():
                    hv = hb.get(s)
                    if hv is not None:
                        c += ms[0] * hv[0]
                        rad += abs(ms[0]) * hv[1] + abs(hv[0]) * ms[1] + ms[1] * hv[1]
                c >>= P
                rad = (rad >> P) + 2
                Gc[a][b] -= c
                Gr[a][b] += rad
                if b != a:
                    Gc[b][a] -= c
                    Gr[b][a] += rad
    return Gc, Gr


def cross_fast(W, V):
    """G = (W^T V + V^T W)/2 with a cheap rigorous radius bound: r_ab <= |W_a|_1 rV + |V_b|_1 rW + |W_b|_1 rV + |V_a|_1 rW
    + 2 n rW rV (all at scale 2^P, max radii rW, rV over entries), plus the asymmetry |c1 - c2|/2 and rounding."""
    n = len(W[0])
    m = len(W)
    Wc = [[r[k][0] for r in W] for k in range(n)]
    Vc = [[r[k][0] for r in V] for k in range(n)]
    rW = max(t[1] for r in W for t in r)
    rV = max(t[1] for r in V for t in r)
    w1 = [sum(abs(t) for t in c) for c in Wc]
    v1 = [sum(abs(t) for t in c) for c in Vc]
    G = [[0] * n for _ in range(n)]
    Gr = [[0] * n for _ in range(n)]
    for a in range(n):
        wa, va = Wc[a], Vc[a]
        for b in range(a, n):
            c1 = sum(map(mul, wa, Vc[b]))
            c2 = sum(map(mul, Wc[b], va))
            rad = w1[a] * rV + v1[b] * rW + w1[b] * rV + v1[a] * rW + 2 * m * rW * rV + abs(c1 - c2)
            G[a][b] = G[b][a] = (c1 + c2) >> (P + 1)
            Gr[a][b] = Gr[b][a] = (rad >> (P + 1)) + 2
    return G, Gr
