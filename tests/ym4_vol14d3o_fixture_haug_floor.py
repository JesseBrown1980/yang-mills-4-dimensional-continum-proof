#!/usr/bin/env python3
"""VOL14-D3O: integer certificate of the weighted square floor of the augmented Hessian H_aug at the D3F fixtures.

Statement checked, for each D3F rational Abelian fixture (delta = 1/30, 1/36), t = 11/10, m = 1/150, every periodic coarse
torus with sides >= 2 and an even side in direction 1, and every centre y:
    Re(W H_aug W^-1) - m I >= 0 on Z,   W = t^dist(., y),
so ||W H_aug^-1 W^-1|| <= 150.  H_aug is D3I's augmented Hessian (plaquette Wilson Hessians plus the face multiplier term
with mu = face gradient / |V|^2) in D3K's coordinates z of the block space (x = T_U P z).

Square split (D3K for H_ref, review 44 for H_aug).  The plaquettes of plane p based in block X and the T_U P shifts they see
live on the 2x2 block square, as in D3K.  The multiplier term of a face reads only its two blocks; its multiplier is linear in
grad S, and every plaquette of square (X, p) touches only that square's four faces, so square (X, p) carries the multiplier
share lambda_e^(X,p) = (sum over the face's crossing links of grad S of the square's own 81 plaquettes) / (sum of the face's
neutral row over its crossing links).  The shares of the six squares containing a face sum to its multiplier, and
H_aug = sum_{X,p} (square form) exactly.

Closed forms at an Abelian background (U(1) split; neutral a real, charged x = xi j, w_k = sigma_k g_k^2 xi_k with g_k the
insertion prefix): every plaquette and every face path pair contributes
    neutral  Re(alpha) (sum_k sigma_k a_k)^2
    charged  Re(alpha) sum_k |w_k|^2 + 2 Re sum_{k<k'} alpha conj(w_k) w_k'
with alpha = conj(U_p) for a plaquette (cos(theta) |curl|^2 - 2 sin(theta) sum Im(w_k conj(w_k')), the magnetic moment), and
alpha = I lambda conj(conj(V) P) / (den |V|^2) for a face path pair (product P, weight 1/den).  Review 44 checks these forms
in floating point against an independent assembly and against central differences of the gradient.

Weighted pieces: A_{p,sigma} = c_sigma o G_p + blockdiag_u(Delta), with corrections indexed by the class of the block they
act on (two classes: the fixture's flux sign).  Neutral corrections are real symmetric, charged ones Hermitian D_c + I D_s;
per class, 23 corners come from a data file (scale 2^22, D2S's integer basis) and the 24th is the exact remainder
(-m G - sum for D_n, D_c; -sum for D_s), so the corner sums are exact and the torus identity holds for every centre.

Arithmetic: complex balls at 2^P (D3I/D3K rules).  The square form is assembled in link space (plaquettes and the four faces)
and composed with D3K's sparse transported columns plus the four rank-one face shifts.  Each piece is rounded to 2^Q and
proved by D3K's fixed-point Cholesky of A - sigma I with a diagonally dominant residual (slack >= S (row radius + tau)).
Self-tests: at the flat field the H_aug form equals the Gram of D2S's integer plaquette rows (all planes); at the delta = 1/30
fixture the link-space route reproduces D3K's row Gram of H_ref (one square).  Nothing here uses floating point.
usage: python3 ym4_vol14d3o_fixture_haug_floor.py [cell] [cells]"""
import gzip
import sys
from hashlib import sha256
from itertools import permutations
from math import isqrt
from operator import mul
from pathlib import Path
import ym4_vol14d2s_signed_square_floor as SQ
import ym4_vol14d3l_covariant_locality as L
import ym4_vol14d3k_fixture_square_floor as K
from ym4_vol14d3k_fixture_square_floor import (bmul, badd, bneg, bconj, bint, bfrac, bre, binv, has_zero, req, unit, add,
                                               scale, path, OFF, PLANES, PATTERNS, BLOCKS, N_Z, P, ONE, BONE, BZERO,
                                               fixtures, flat_field, digest)

DATA = "DATA-YM4-VOL14D3O-HAUG-CORRECTIONS-T11-10-20261206.txt.gz"
DATA_SHA = "ae017a8040ce62056dc9b0786e564f22208b9925e0378aaab980e9efbdb874e4"   # corrections, produced outside the proof tree from review 44's two-class fit
Q = 48
CHOL = 32
SHIFT_BITS = 15
TAU_BITS = 16
NAMES = ("Dn", "Dc", "Ds")


def bI(a):
    """multiply by I."""
    return (-a[1], a[0], a[2])


def bsub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] + b[2])


# ---------------------------------------------------------------- link-space Hermitian forms
class Form:
    """neutral real symmetric and charged Hermitian forms on links, as nested dicts of balls."""

    def __init__(self):
        self.n = {}
        self.c = {}

    def acc(self, M, l1, l2, v):
        row = M.get(l1)
        if row is None:
            row = M[l1] = {}
        o = row.get(l2)
        row[l2] = v if o is None else badd(o, v)

    def add_word(self, links, sig, phases, alpha):
        """Re(alpha) (sum sigma a)^2 on the neutral side; Re(alpha) sum|w|^2 + 2 Re sum_{k<k'} alpha conj(w_k) w_k' on the
        charged side, w_k = phi_k xi_k with phi_k = sigma_k * phases[k]."""
        n = len(links)
        ra = bre(alpha)
        phi = [ph if s > 0 else bneg(ph) for ph, s in zip(phases, sig)]
        left = [bmul(alpha, bconj(f)) for f in phi]
        for a in range(n):
            la = links[a]
            for b in range(n):
                self.acc(self.n, la, links[b], ra if sig[a] * sig[b] > 0 else bneg(ra))
            self.acc(self.c, la, la, bmul(ra, bmul(bconj(phi[a]), phi[a])))
            for b in range(a + 1, n):
                v = bmul(left[a], phi[b])
                self.acc(self.c, la, links[b], v)
                self.acc(self.c, links[b], la, bconj(v))

    def scaled_into(self, other, lam):
        """other += lam * self (lam a real ball)."""
        for M, O in ((self.n, other.n), (self.c, other.c)):
            for l1, row in M.items():
                for l2, v in row.items():
                    other.acc(O, l1, l2, bmul(lam, v))


# ---------------------------------------------------------------- one square
class Square(K.Square):
    def face(self, c, mu):
        """paths, V, 1/|V|^2, row coefficients and the lambda = 1 form of the face from centre c in direction mu."""
        y = add(c, scale(unit(mu), 3))
        paths = []
        for z in OFF:
            ps = sorted(set(permutations(path(z))))
            den = 81 * len(ps) * len(ps)
            for a0 in ps:
                for b0 in ps:
                    steps = []
                    x = c
                    for m, s in list(a0) + [(mu, 1)] * 3 + [(m, -s) for m, s in reversed(b0)]:
                        if s > 0:
                            steps.append(((x, m), 1))
                            x = add(x, unit(m))
                        else:
                            x = add(x, scale(unit(m), -1))
                            steps.append(((x, m), -1))
                    req(x == y, "path_end")
                    fac = [self.U(*l) if sg > 0 else bconj(self.U(*l)) for l, sg in steps]
                    paths.append((den, steps, fac))
        V = BZERO
        pres = []
        for den, steps, fac in paths:
            pre = [BONE]
            for f in fac:
                pre.append(bmul(pre[-1], f))
            pres.append(pre)
            V = badd(V, bfrac(pre[-1], 1, den))
        Vb = bconj(V)
        inv = binv(bre(bmul(V, Vb)))
        row = {}
        form = Form()
        for (den, steps, fac), pre in zip(paths, pres):
            n = len(fac)
            suf = [BONE] * (n + 1)
            for k in range(n - 1, -1, -1):
                suf[k] = bmul(fac[k], suf[k + 1])
            ins = []
            for k, (l, sg) in enumerate(steps):
                pf, sf = (pre[k + 1], suf[k + 1]) if sg > 0 else (pre[k], suf[k])
                left = bmul(Vb, pf)
                cn = bfrac(bre(bmul(left, sf)), sg, den)
                cc = bfrac(bmul(left, bconj(sf)), sg, den)
                o = row.get(l)
                row[l] = (cn, cc) if o is None else (badd(o[0], cn), badd(o[1], cc))
                ins.append(bmul(pf, pf))
            alpha = bfrac(bmul(bI(bconj(bmul(Vb, pre[-1]))), inv), 1, den)
            form.add_word([l for l, sg in steps], [sg for l, sg in steps], ins, alpha)
        row = {l: (bmul(a, inv), bmul(b, inv)) for l, (a, b) in row.items()}
        return row, form

    def assemble(self, cols, with_ref=False):
        """neutral and charged forms of the square on the 960 columns: (GN, GC[, GNref, GCref]) as lists of ball rows."""
        i, j = self.i, self.j
        rot = {}
        for u in range(4):
            for mu in range(4):
                qm = BZERO
                for x in self.cross[mu]:
                    qm = badd(qm, self.U(add(self.cent[u], x), mu))
                rot[u, mu] = bmul(bmul(bconj(qm), bconj(qm)), binv(bre(bmul(qm, bconj(qm)))))
        faces = []
        for u, mu in ((0, i), (0, j), (1, j), (2, i)):
            r, fform = self.face(self.cent[u], mu)
            cl = [(add(self.cent[u], x), mu) for x in self.cross[mu]]
            rn, rc = BZERO, BZERO
            for l in cl:
                a, b = r.get(l, (BZERO, BZERO))
                rn, rc = badd(rn, a), badd(rc, b)
            faces.append((r, cl, rn, binv(rn), binv(rc), fform))
        total = Form()
        ref = Form() if with_ref else None
        grad = {}
        for x in OFF:
            A0 = self.U(x, i)
            A01 = bmul(A0, self.U(add(x, unit(i)), j))
            A012 = bmul(A01, bconj(self.U(add(x, unit(j)), i)))
            Up = bmul(A012, bconj(self.U(x, j)))
            ks = [(x, i), (add(x, unit(i)), j), (add(x, unit(j)), i), (x, j)]
            sg = [1, 1, -1, -1]
            ph = [bmul(G, G) for G in (A0, A01, A01, A012)]
            total.add_word(ks, sg, ph, bconj(Up))
            if with_ref:
                ref.add_word(ks, sg, ph, BONE)
            sine = (Up[1], 0, Up[2])
            for l, s in zip(ks, sg):
                grad[l] = badd(grad.get(l, BZERO), sine if s > 0 else bneg(sine))
        shares = []
        for r, cl, rn, ivn, ivc, fform in faces:
            g = BZERO
            for l in cl:
                g = badd(g, grad.get(l, BZERO))
            lam = bre(bmul(g, ivn))
            shares.append(lam)
            fform.scaled_into(total, lam)
        self.shares = shares
        crossf = {l: f for f, (r, cl, *rest) in enumerate(faces) for l in cl}
        for f, (r, cl, *rest) in enumerate(faces):     # face corrections do not interact (T_U P is face by face)
            req(all(crossf.get(l, f) == f for l in r), "face_rows_disjoint")
        rsum = [(face[2], face_rc(face)) for face in faces]
        base_n, base_c, sh_n, sh_c = [], [], [], []
        for u in range(4):
            for jb, col in enumerate(cols):
                vn, vc = {}, {}
                for li, cf in col.items():
                    xl, m = L.LINKS[li]
                    l = (add(self.cent[u], xl), m)
                    vn[l] = (cf << P, 0, 0)
                    vc[l] = bint(rot[u, m], cf) if xl[m] == 1 else (cf << P, 0, 0)
                sn_, sc_ = [], []
                for r, cl, rn, ivn, ivc, fform in faces:
                    sn, sc = BZERO, BZERO
                    for l in vn:
                        if l in r:
                            sn = badd(sn, bmul(r[l][0], vn[l]))
                            sc = badd(sc, bmul(r[l][1], vc[l]))
                    sn_.append(bneg(bmul(sn, ivn)))
                    sc_.append(bneg(bmul(sc, ivc)))
                # the constrained column is tangent to all four faces (its row sees only its own crossing links)
                for f, (r, cl, rn, ivn, ivc, fform) in enumerate(faces):
                    tn = bmul(rsum[f][0], sn_[f])
                    tc = bmul(rsum[f][1], sc_[f])
                    for l in vn:
                        if l in r:
                            tn = badd(tn, bmul(r[l][0], vn[l]))
                            tc = badd(tc, bmul(r[l][1], vc[l]))
                    req(has_zero(tn) and has_zero(tc), "tangent")
                base_n.append(vn)
                base_c.append(vc)
                sh_n.append(sn_)
                sh_c.append(sc_)
        cls = [cl for r, cl, *rest in faces]
        out = [compose(total.n, base_n, sh_n, cls, False), compose(total.c, base_c, sh_c, cls, True)]
        if with_ref:
            out += [compose(ref.n, base_n, sh_n, cls, False), compose(ref.c, base_c, sh_c, cls, True)]
        return out


def face_rc(face):
    r, cl = face[0], face[1]
    rc = BZERO
    for l in cl:
        if l in r:
            rc = badd(rc, r[l][1])
    return rc


def compose(M, base, sh, cls, charged):
    """G_ab = sum conj(v_a[l]) M[l,l'] v_b[l'] with v = base + sum_f s_f 1_f (1_f the indicator of face f's crossing links)."""
    n = len(base)
    rf = []
    for cl in cls:
        r = {}
        for l1, row in M.items():
            acc = BZERO
            hit = False
            for l2 in cl:
                v = row.get(l2)
                if v is not None:
                    acc = badd(acc, v)
                    hit = True
            if hit:
                r[l1] = acc
        rf.append(r)
    C = [[BZERO] * 4 for unused in range(4)]
    for f in range(4):
        for g in range(4):
            acc = BZERO
            for l1 in cls[f]:
                v = rf[g].get(l1)
                if v is not None:
                    acc = badd(acc, v)
            C[f][g] = acc
    cj = bconj if charged else (lambda z: z)
    X = []
    Wv = []
    for a in range(n):
        xa = []
        for f in range(4):
            acc = BZERO
            for l, v in base[a].items():
                w = rf[f].get(l)
                if w is not None:
                    acc = badd(acc, bmul(cj(v), w))
            xa.append(acc)
        X.append(xa)
        za = []
        for f in range(4):
            acc = BZERO
            for g in range(4):
                acc = badd(acc, bmul(C[f][g], sh[a][g]))
            za.append(badd(cj(xa[f]), acc))
        Wv.append(za)
    G = [[None] * n for unused in range(n)]
    for a in range(n):
        ba = [(M.get(l), cj(v)) for l, v in base[a].items()]
        ca = [cj(s) for s in sh[a]]
        for b in range(a, n):
            acc = BZERO
            for row, va in ba:
                if row is None:
                    continue
                for l2, vb in base[b].items():
                    w = row.get(l2)
                    if w is not None:
                        acc = badd(acc, bmul(bmul(va, w), vb))
            for f in range(4):
                acc = badd(acc, bmul(X[a][f], sh[b][f]))
                acc = badd(acc, bmul(ca[f], Wv[b][f]))
            G[a][b] = acc
            G[b][a] = cj(acc)
    return G


# ---------------------------------------------------------------- data, pieces, certificate
def read_data(path_):
    raw = path_.read_bytes()
    req(sha256(raw).hexdigest() == DATA_SHA, "data_source")
    with gzip.open(path_, "rt") as fh:
        head = fh.readline().strip().split("|")
        meta = dict(f.split("=", 1) for f in head[1:])
        body = [[int(x) for x in fh.readline().split()] for unused in range(2 * 3 * 23)]
        req(fh.readline() == "", "data_trailing")
    req(head[0] == "YM4_VOL14D3O_DATA", "data_header")
    tri = N_Z * (N_Z + 1) // 2
    stri = N_Z * (N_Z - 1) // 2
    for k, d in enumerate(body):
        req(len(d) == (stri if (k // 23) % 3 == 2 else tri), "data_triangles")
    return meta, body, sha256(raw).hexdigest()


def corrections(meta, body, G):
    """{(class, name, (plane, corner)): integer matrix} with common denominator dden; the 24th corner of every class and
    sector is the exact remainder."""
    mn, md = (int(x) for x in meta["m"].split("/"))
    sc = int(meta["scale"])
    req(mn > 0 and md > 0 and sc > 0 and meta.get("classes") == "2", "meta")
    members = [(p, u) for p in range(6) for u in range(4)]
    out = {}
    k = 0
    for c in range(2):
        for name in NAMES:
            tot = [[0] * N_Z for unused in range(N_Z)]
            for key in members[:23]:
                vals = body[k]
                k += 1
                M = [[0] * N_Z for unused in range(N_Z)]
                t = 0
                for r in range(N_Z):
                    for q in range(r if name != "Ds" else r + 1, N_Z):
                        M[r][q] = vals[t]
                        M[q][r] = vals[t] if name != "Ds" else -vals[t]
                        t += 1
                for r in range(N_Z):
                    for q in range(N_Z):
                        tot[r][q] += M[r][q]
                out[c, name, key] = [[md * v for v in row] for row in M]
            if name == "Ds":
                out[c, name, members[23]] = [[-md * tot[r][q] for q in range(N_Z)] for r in range(N_Z)]
            else:
                out[c, name, members[23]] = [[-mn * sc * G[r][q] - md * tot[r][q] for q in range(N_Z)] for r in range(N_Z)]
    return out, sc * md, (mn, md)


def piece(Gm, pi, sg, base, corr, dden, charged, cnum, cden):
    """integer matrix of the piece at scale 2^Q and row radii; real embedding for the charged block."""
    i, j = PLANES[pi]
    loc = [(0, 0, 0, 0), unit(i), unit(j), add(unit(i), unit(j))]
    n = 4 * N_Z
    big = cden << P
    den = big * dden
    sh = 1 << Q
    Are = [[0] * n for unused in range(n)]
    Aim = [[0] * n for unused in range(n)]
    rad = [[0] * n for unused in range(n)]
    members = [(p, u) for p in range(6) for u in range(4)]
    for u in range(4):
        cl = (base + loc[u][1]) % 2
        for v in range(4):
            k = abs(sg[0] * (loc[v][i] - loc[u][i]) + sg[1] * (loc[v][j] - loc[u][j]))
            w = cnum[k]
            if u == v:
                Dr = corr[cl, "Dc" if charged else "Dn", members.index((pi, u))]
                Di = corr[cl, "Ds", members.index((pi, u))] if charged else None
            for r in range(N_Z):
                a = u * N_Z + r
                Ga = Gm[a]
                Ar, Ai, Rr = Are[a], Aim[a], rad[a]
                for c in range(N_Z):
                    b = v * N_Z + c
                    gx, gy, gr = Ga[b]
                    num = w * gx * dden
                    numi = w * gy * dden
                    if u == v:
                        num += Dr[r][c] * big
                        if Di is not None:
                            numi += Di[r][c] * big
                    Ar[b] = (num * sh) // den
                    Ai[b] = (numi * sh) // den
                    Rr[b] = (w * gr * sh + big - 1) // big + 2
    if not charged:
        return Are, [sum(row) for row in rad]
    m2 = 2 * n
    A = [[0] * m2 for unused in range(m2)]
    rr = [0] * m2
    for a in range(n):
        Aa, Ab = A[a], A[a + n]
        for b in range(n):
            re, im = Are[a][b], Aim[a][b]
            Aa[b] = re
            Ab[b + n] = re
            Aa[b + n] = -im
            Ab[b] = im
        s = 2 * sum(rad[a])
        rr[a] = s
        rr[a + n] = s
    return A, rr


def certify(A, rowrad):
    n = len(A)
    S = 1 << CHOL
    sigma = (1 << Q) >> SHIFT_BITS
    tau = (1 << Q) >> TAU_BITS
    Lr = [[0] * (i + 1) for i in range(n)]
    for j in range(n):
        Lj = Lr[j]
        d = (A[j][j] - sigma) * S - sum(map(mul, Lj, Lj))
        req(d > 0, "cholesky_pivot")
        Lj[j] = isqrt(d)
        piv = Lj[j]
        for i in range(j + 1, n):
            Li = Lr[i]
            Li[j] = (A[i][j] * S - sum(map(mul, Li, Lj))) // piv
    off = [0] * n
    for i in range(n):
        Li = Lr[i]
        Ai = A[i]
        for j in range(i):
            v = abs(Ai[j] * S - sum(map(mul, Li, Lr[j])))
            off[i] += v
            off[j] += v
    least = None
    for i in range(n):
        slack = A[i][i] * S - sum(map(mul, Lr[i], Lr[i])) - off[i] - S * (rowrad[i] + tau)
        req(slack >= 0, "diagonal_dominance")
        least = slack if least is None else min(least, slack)
    return least


# ---------------------------------------------------------------- self-tests
def within(g, exact_num, exact_den):
    """the ball g (scale 2^P) contains exact_num/exact_den (real)."""
    lo = (exact_num << P) // exact_den
    return abs(g[1]) <= g[2] and abs(g[0] - lo) <= g[2] + 1


def flat_selftest(cols):
    """at the flat field H_aug equals the Gram of D2S's integer plaquette rows (units 1/D), every plane and sector."""
    rows = SQ.plaquette_split(cols)
    q = flat_field()
    for pi, p in enumerate(PLANES):
        GN, GC = Square(q, (0, 0, 0, 0), pi).assemble(cols)
        RT = [[rows[p][r][a] for r in range(81)] for a in range(960)]
        for a in range(960):
            for b in range(a, 960):
                ex = sum(map(mul, RT[a], RT[b]))
                req(within(GN[a][b], ex, L.D * L.D) and within(GC[a][b], ex, L.D * L.D), "flat_selftest")
    print("D3O_FLAT_SELFTEST|planes=6|columns=960|H_aug_equals_D2S_plaquette_gram=PASS|json=0", flush=True)


def ref_selftest(fx, cols):
    """at the delta = 1/30 fixture the link-space route for H_ref reproduces D3K's row Gram (one square, plane (0,1))."""
    sq = Square(fx[30], (0, 0, 0, 0), 0)
    GN, GC, RN, RC = sq.assemble(cols, with_ref=True)
    Kn, Kc = K.Square(fx[30], (0, 0, 0, 0), 0).build(cols)
    for charged, Km, Rm in ((False, Kn, RN), (True, Kc, RC)):
        GR, GI, GE = K.gram(Km, charged)
        for a in range(960):
            for b in range(960):
                g = Rm[a][b]
                # D3K's Gram is at scale 2^(2P) with radius GE; ours is at 2^P with radius g[2]
                dx = abs((g[0] << P) - GR[a][b])
                dy = abs((g[1] << P) - GI[a][b])
                tol = (g[2] << P) + GE[a][b] + (2 << P)
                req(dx <= tol and dy <= tol, "ref_selftest")
    print("D3O_REF_SELFTEST|delta=1/30|block=0,0,0,0|plane=0,1|link_space_route_equals_D3K_row_gram=PASS"
          "|multiplier_shares_times_2^40=%s|json=0" % ",".join(str(s[0] >> (P - 40)) for s in sq.shares), flush=True)


def main():
    here = Path(__file__).resolve().parent
    cell = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    cells = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    req(0 <= cell < cells, "cell")
    fx = fixtures(here.parent / "docs/certificate-atlas/FIXTURE-YM4-VOL14D3F-RATIONAL-STAGGERED-20261126.txt")
    cols = SQ.z_basis()
    G = [[sum(ci.get(k, 0) * v for k, v in cj.items()) for cj in cols] for ci in cols]
    meta, body, dsha = read_data(here.parent / "docs/certificate-atlas" / DATA)
    req(meta.get("t") == "11/10" and meta.get("patterns") == "torus" and meta.get("m") == "1/150", "data_meta")
    corr, dden, (mn, md) = corrections(meta, body, G)
    tn, td = 11, 10
    cden = 2 * tn * tn * td * td
    cnum = {0: cden, 1: tn * td * (tn * tn + td * td), 2: tn ** 4 + td ** 4}
    if cell == 0:
        flat_selftest(cols)
        ref_selftest(fx, cols)
    squares = [(d, X0, pi) for d in (30, 36) for X0 in BLOCKS for pi in range(6)]
    for idx, (d, X0, pi) in enumerate(squares):
        if idx % cells != cell:
            continue
        base = BLOCKS.index(X0)
        GN, GC = Square(fx[d], X0, pi).assemble(cols)
        for charged, Gm in ((False, GN), (True, GC)):
            if not charged:
                req(all(v[1] == 0 for row in Gm for v in row), "neutral_real")
            for sg in PATTERNS:
                A, rr = piece(Gm, pi, sg, base, corr, dden, charged, cnum, cden)
                h = digest(A)
                least = certify(A, rr)
                print("D3O_PIECE|delta=1/%d|block=%s|plane=%d,%d|pattern=%d,%d|sector=%s|n=%d|matrix_sha256=%s|least_slack_bits=%d|json=0"
                      % (d, ",".join(map(str, X0)), PLANES[pi][0], PLANES[pi][1], sg[0], sg[1],
                         "charged" if charged else "neutral", len(A), h, least.bit_length()), flush=True)
    print("D3O_CELL|cell=%d|cells=%d|squares=24|patterns=5|t=11/10|m=%d/%d|classes=2|cholesky_shift=2^-%d|data_sha256=%s|json=0"
          % (cell, cells, mn, md, SHIFT_BITS, dsha), flush=True)


if __name__ == "__main__":
    main()
