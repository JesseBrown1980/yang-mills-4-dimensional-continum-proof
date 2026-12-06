#!/usr/bin/env python3
"""VOL14-D3K: exact weighted square floor of the covariant reference operator H_ref at the two D3F rational fixtures.

Claim checked. For each D3F fixture U (delta = 1/30 and 1/36, 648-link primitive cell (3, 6, 3, 3)) and t = 11/10,
m = 1/150: on every periodic coarse torus whose sides are at least 2 and whose side in direction 1 is even (so that the
fixture tiles it), and for every centre y,

    Re(W H_ref(U) W^-1) - m I  is positive semidefinite on Z,        W = t^dist(., y)  (l1 coarse torus distance),

hence ||W H_ref(U)^-1 W^-1|| <= 150 at rate ln(11/10) per coarse step. H_ref(U) is the covariant curl Gram on the
constrained tree-gauge slice (D3L), in the coordinates z of the fixed block space Z, x = T_U P z.

Method (reviews 35, 39 and 42; D2S's identity on a background). The plaquettes of plane p = (i, j) based in a block X
read only the 2 x 2 block square {X, X+e_i, X+e_j, X+e_i+e_j}: T_U P z differs from z only by uniform shifts on the
crossing links of faces, and the four faces whose crossing links these plaquettes touch, (X, i), (X, j), (X+e_i, j) and
(X+e_j, i), have constraint rows supported in the same square. So H_ref = sum_{X,p} k_{X,p}^T k_{X,p} exactly. Each
square's columns are transported, block by block, by the colour rotation Ad(qhat_{X,mu}^-1) on the crossing links of face
(X, mu), qhat the normalized mean of its 27 links. The transport is orthogonal, preserves Z and depends on the block only,
so with D2S's integer basis B of Z (Euclidean metric G = B^T B) and corrections Delta_{p,u} summing to -m G,

    sum_{X,p} tau_X(A_{p,sigma}) = (Rot B)^T (Re(W H_ref W^-1) - m) (Rot B),
    A_{p,sigma} = c_sigma o (ktil^T ktil) + blockdiag_u(I_3 (x) Delta_{p,u}),  ktil = k (Rot B),

with c_sigma[u, v] = cosh(ln t * sigma.(loc_v - loc_u)) for the five local patterns sigma of the l1 distance. Every
A_{p,sigma} >= 0 gives the claim. At the Abelian fixtures every operator commutes with the U(1) that fixes the
background, so each piece splits exactly into a neutral real 960 x 960 block and a charged complex Hermitian 960 x 960
block (embedded as a real 1920 x 1920 matrix); the neutral-charged cross terms vanish identically.

Arithmetic. Complex balls (x, y, r) of Python integers at scale 2^P (value within r/2^P of (x + I y)/2^P), as in D3I.
Link values are D3F's stereographic rationals (D^2 - n^2 + 2 D n I)/(D^2 + n^2), D = 2^40. Constraint rows are the
derivatives of the VOL14-C path average B = V/|V| over its 10,473 ordered path pairs: neutral coefficient
w Re(conj(V) pf sf)/|V|^2, charged coefficient w conj(V) pf conj(sf)/|V|^2 (x = xi j on the charged plane). The face
right inverse spreads a correction uniformly over the 27 crossing links. The transports conj(q)^2/|q|^2 and the
plaquette phases G^2 need no square roots. The Gram of the 81 plaquette rows is formed from integer midpoints with an
explicit radius bound; the corrections are read from a data file (23 corners, the 24th is the exact remainder -m G - sum).
Each piece is rounded to scale 2^Q with row radii and factored by D3I's integer fixed-point Cholesky of A - 2^-14 I
(S = 2^32): the residual must be diagonally dominant with slack at least S (row radius + 2^-15). Nothing here uses
floating point.

Self-checks: the same construction at the flat field reproduces D2S's integer plaquette rows exactly (inside the balls);
every constrained column satisfies the four face constraints (balls contain 0).
usage: python3 ym4_vol14d3k_fixture_square_floor.py [cell] [cells]   (24 squares split over the cells; default one cell)"""
import gzip
import sys
from hashlib import sha256
from itertools import permutations, product
from math import isqrt
from operator import mul
from pathlib import Path
import ym4_vol14d2s_signed_square_floor as SQ
import ym4_vol14d3l_covariant_locality as L

SH = (3, 6, 3, 3)
FIX = "305b5acbac5f7636908a2081754122fb79b4b7661fde44cb4fb5f4bfc028ec54"
DATA_SHA = "459231003fbc2a71a0842fd2a4275a9d25b8981c1d2cfc2000877db5ca89c5c6"  # corrections, produced outside the proof tree
OFF = tuple(product((-1, 0, 1), repeat=4))
PLANES = SQ.PLANES
PATTERNS = SQ.PATTERNS["torus"]
BLOCKS = ((0, 0, 0, 0), (0, 1, 0, 0))   # coarse positions of the two block classes of the fixture
N_Z = 240
P = 80
Q = 48
CHOL = 32
SHIFT_BITS = 14
TAU_BITS = 15
ONE = 1 << P
ROUND = ONE - 1
BONE = (ONE, 0, 0)
BZERO = (0, 0, 0)


def req(ok, why):
    if not ok:
        raise ValueError(why)


def unit(i):
    return tuple(1 if j == i else 0 for j in range(4))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def scale(a, k):
    return tuple(x * k for x in a)


def wrap(x):
    return tuple(v % n for v, n in zip(x, SH))


def path(z):
    out = []
    for i, v in enumerate(z):
        out += [(i, 1 if v > 0 else -1)] * abs(v)
    return out


# ---------------------------------------------------------------- complex balls (D3I's conventions)
def bmul(a, b):
    ax, ay, ar = a
    bx, by, br = b
    return ((ax * bx - ay * by) >> P, (ax * by + ay * bx) >> P,
            (((abs(ax) + abs(ay)) * br + (abs(bx) + abs(by)) * ar + ar * br + ROUND) >> P) + 2)


def badd(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def bneg(a):
    return (-a[0], -a[1], a[2])


def bconj(a):
    return (a[0], -a[1], a[2])


def bint(a, k):
    return (a[0] * k, a[1] * k, a[2] * abs(k))


def bfrac(a, num, den):
    return ((a[0] * num) // den, (a[1] * num) // den, (a[2] * abs(num) + den - 1) // den + 2)


def bre(a):
    return (a[0], 0, a[2])


def binv(b):
    bx, by, br = b
    n2 = bx * bx + by * by
    m = isqrt(n2)
    req(m > br + 2, "inverse_ball")
    return ((bx << 2 * P) // n2, (-by << 2 * P) // n2, (br << 2 * P) // ((m - br) * m) + 3)


def has_zero(a):
    return a[0] * a[0] + a[1] * a[1] <= a[2] * a[2]


# ---------------------------------------------------------------- fixtures
def fixtures(path_):
    data = path_.read_bytes()
    req(sha256(data).hexdigest() == FIX, "fixture_source")
    out = {}
    links = tuple((x, m) for x in product(*(range(n) for n in SH)) for m in range(4))
    D2 = 1 << 80
    for line in data.decode("ascii").splitlines():
        d, vs, w = line.split("|")
        vals = tuple(map(int, vs.split(",")))
        req(len(w) == 648 and len(vals) == 33, "fixture_shape")
        q = {}
        for l, ch in zip(links, w):
            n = vals[int(ch, 36)]
            den = D2 + n * n
            q[l] = (((D2 - n * n) << P) // den, ((n << 41) << P) // den, 2)
        out[int(d)] = q
    req(sorted(out) == [30, 36], "fixture_deltas")
    return out


def flat_field():
    links = tuple((x, m) for x in product(*(range(n) for n in SH)) for m in range(4))
    return {l: BONE for l in links}


# ---------------------------------------------------------------- one square
class Square:
    """Plaquette rows of plane PLANES[pi] based in the block at coarse position X0c of field q, in the transported
    integer basis, neutral (real) and charged (complex)."""

    def __init__(self, q, X0c, pi):
        self.q = q
        self.g0 = scale(X0c, 3)
        i, j = PLANES[pi]
        self.i, self.j = i, j
        self.loc = [(0, 0, 0, 0), unit(i), unit(j), add(unit(i), unit(j))]
        self.cent = [scale(l, 3) for l in self.loc]
        self.cross = {mu: [x for x in OFF if x[mu] == 1] for mu in range(4)}

    def U(self, s, m):
        return self.q[wrap(add(self.g0, s)), m]

    def row(self, c, mu):
        """constraint row of the face from centre c in direction mu: {link: (neutral ball, charged ball)}."""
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
        for den, steps, fac in paths:
            p = BONE
            for f in fac:
                p = bmul(p, f)
            V = badd(V, bfrac(p, 1, den))
        Vb = bconj(V)
        inv = binv(bre(bmul(V, Vb)))
        out = {}
        for den, steps, fac in paths:
            n = len(fac)
            suf = [BONE] * (n + 1)
            for k in range(n - 1, -1, -1):
                suf[k] = bmul(fac[k], suf[k + 1])
            pre = Vb
            for k, (l, sg) in enumerate(steps):
                if sg > 0:
                    pre = bmul(pre, fac[k])
                    sf = suf[k + 1]
                    left = pre
                else:
                    left = pre
                    sf = suf[k]
                    pre = bmul(pre, fac[k])
                cn = bfrac(bre(bmul(left, sf)), sg, den)
                cc = bfrac(bmul(left, bconj(sf)), sg, den)
                o = out.get(l)
                out[l] = (cn, cc) if o is None else (badd(o[0], cn), badd(o[1], cc))
        return {l: (bmul(a, inv), bmul(b, inv)) for l, (a, b) in out.items()}

    def build(self, cols):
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
            r = self.row(self.cent[u], mu)
            cl = [(add(self.cent[u], x), mu) for x in self.cross[mu]]
            rn, rc = BZERO, BZERO
            for l in cl:
                a, b = r.get(l, (BZERO, BZERO))
                rn, rc = badd(rn, a), badd(rc, b)
            faces.append((r, cl, binv(rn), binv(rc)))
        plaq = []
        for x in OFF:
            A0 = self.U(x, i)
            A01 = bmul(A0, self.U(add(x, unit(i)), j))
            A012 = bmul(A01, bconj(self.U(add(x, unit(j)), i)))
            ks = ((x, i), (add(x, unit(i)), j), (add(x, unit(j)), i), (x, j))
            plaq.append(tuple(zip(ks, (1, 1, -1, -1), (bmul(G, G) for G in (A0, A01, A01, A012)))))
        Kn = [[None] * 960 for unused in range(81)]
        Kc = [[None] * 960 for unused in range(81)]
        for u in range(4):
            for jb, col in enumerate(cols):
                vn, vc = {}, {}
                for li, cf in col.items():
                    xl, m = L.LINKS[li]
                    l = (add(self.cent[u], xl), m)
                    vn[l] = (cf << P, 0, 0)
                    vc[l] = bint(rot[u, m], cf) if xl[m] == 1 else (cf << P, 0, 0)
                shifts = []                     # T_U P v = v - R_U L_U v, every face from the unconstrained v
                for r, cl, ivn, ivc in faces:
                    sn, sc = BZERO, BZERO
                    for l in vn:
                        if l in r:
                            sn = badd(sn, bmul(r[l][0], vn[l]))
                            sc = badd(sc, bmul(r[l][1], vc[l]))
                    shifts.append((cl, bneg(bmul(sn, ivn)), bneg(bmul(sc, ivc))))
                for cl, dn, dc in shifts:
                    for l in cl:
                        vn[l] = badd(vn[l], dn) if l in vn else dn
                        vc[l] = badd(vc[l], dc) if l in vc else dc
                for r, cl, ivn, ivc in faces:   # the constrained column is tangent
                    sn, sc = BZERO, BZERO
                    for l, v in vn.items():
                        if l in r:
                            sn = badd(sn, bmul(r[l][0], v))
                            sc = badd(sc, bmul(r[l][1], vc[l]))
                    req(has_zero(sn) and has_zero(sc), "tangent")
                c = u * N_Z + jb
                for p, pl in enumerate(plaq):
                    an, ac = BZERO, BZERO
                    for l, sg, ph in pl:
                        if l in vn:
                            an = badd(an, bint(vn[l], sg))
                            ac = badd(ac, bint(bmul(ph, vc[l]), sg))
                    Kn[p][c] = an
                    Kc[p][c] = ac
        return Kn, Kc


# ---------------------------------------------------------------- Gram, pieces, certificate
def gram(K, charged):
    """sum_r conj(K_ra) K_rb with integer midpoints at scale 2^(2P) and an entrywise radius bound."""
    n = len(K[0])
    X = [[K[r][a][0] for r in range(81)] for a in range(n)]
    Y = [[K[r][a][1] for r in range(81)] for a in range(n)]
    R = [max(K[r][a][2] for r in range(81)) for a in range(n)]
    A = [sum(abs(K[r][a][0]) + abs(K[r][a][1]) for r in range(81)) for a in range(n)]
    if not charged:
        req(all(v == 0 for row in Y for v in row), "neutral_real")
    GR = [[0] * n for unused in range(n)]
    GI = [[0] * n for unused in range(n)]
    GE = [[0] * n for unused in range(n)]
    for a in range(n):
        Xa, Ya = X[a], Y[a]
        for b in range(a, n):
            Xb, Yb = X[b], Y[b]
            re = sum(map(mul, Xa, Xb))
            if charged:
                re += sum(map(mul, Ya, Yb))
                im = sum(map(mul, Xa, Yb)) - sum(map(mul, Ya, Xb))
            else:
                im = 0
            er = R[b] * A[a] + R[a] * A[b] + 81 * R[a] * R[b] + 81 * ONE
            GR[a][b] = GR[b][a] = re
            GI[a][b], GI[b][a] = im, -im
            GE[a][b] = GE[b][a] = er
    return GR, GI, GE


def read_data(path_):
    raw = path_.read_bytes()
    with gzip.open(path_, "rt") as fh:
        head = fh.readline().strip().split("|")
        meta = dict(f.split("=", 1) for f in head[1:])
        deltas = [[int(x) for x in fh.readline().split()] for unused in range(23)]
        req(fh.readline() == "", "data_trailing")
    req(sha256(raw).hexdigest() == DATA_SHA, "data_source")
    req(head[0] == "YM4_VOL14D3K_DATA", "data_header")
    req(all(len(d) == N_Z * (N_Z + 1) // 2 for d in deltas), "data_triangles")
    return meta, deltas, sha256(raw).hexdigest()


def corrections(meta, deltas, G):
    mn, md = (int(x) for x in meta["m"].split("/"))
    sc = int(meta["scale"])
    req(mn > 0 and md > 0 and sc > 0, "meta")
    members = [(p, u) for p in range(6) for u in range(4)]
    out = {}
    tot = [[0] * N_Z for unused in range(N_Z)]
    for key, tri in zip(members[:23], deltas):
        M = [[0] * N_Z for unused in range(N_Z)]
        k = 0
        for r in range(N_Z):
            for c in range(r, N_Z):
                M[r][c] = M[c][r] = tri[k]
                k += 1
        for r in range(N_Z):
            for c in range(N_Z):
                tot[r][c] += M[r][c]
        out[key] = [[md * v for v in row] for row in M]
    out[members[23]] = [[-mn * sc * G[r][c] - md * tot[r][c] for c in range(N_Z)] for r in range(N_Z)]
    return out, sc * md, (mn, md)


def piece(GR, GI, GE, pi, sg, delta, dden, charged, cnum, cden):
    """integer matrix of the piece at scale 2^Q and row radii; real embedding for the charged block."""
    i, j = PLANES[pi]
    loc = [(0, 0, 0, 0), unit(i), unit(j), add(unit(i), unit(j))]
    n = 4 * N_Z
    big = cden << (2 * P)
    den = big * dden
    sh = 1 << Q
    Are = [[0] * n for unused in range(n)]
    Aim = [[0] * n for unused in range(n)]
    rad = [[0] * n for unused in range(n)]
    for u in range(4):
        for v in range(4):
            k = abs(sg[0] * (loc[v][i] - loc[u][i]) + sg[1] * (loc[v][j] - loc[u][j]))
            w = cnum[k]
            Du = delta[pi, u] if u == v else None
            for r in range(N_Z):
                a = u * N_Z + r
                GRa, GIa, GEa = GR[a], GI[a], GE[a]
                Ar, Ai, Rr = Are[a], Aim[a], rad[a]
                for c in range(N_Z):
                    b = v * N_Z + c
                    num = w * GRa[b] * dden
                    if Du is not None:
                        num += Du[r][c] * big
                    Ar[b] = (num * sh) // den
                    Ai[b] = (w * GIa[b] * sh) // big
                    Rr[b] = (w * GEa[b] * sh + big - 1) // big + 2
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


def digest(A):
    return sha256("\n".join(",".join(map(str, row)) for row in A).encode("ascii")).hexdigest()


def flat_selftest(cols):
    """at the flat field the construction must reproduce D2S's integer plaquette rows (units 1/D) for every plane."""
    rows = SQ.plaquette_split(cols)
    q = flat_field()
    for pi, p in enumerate(PLANES):
        Kn, Kc = Square(q, (0, 0, 0, 0), pi).build(cols)
        for r in range(81):
            for c in range(960):
                exact = (rows[p][r][c] << P) // L.D, (rows[p][r][c] << P) % L.D
                for v in (Kn[r][c], Kc[r][c]):
                    req(abs(v[1]) <= v[2] and abs(v[0] - exact[0]) <= v[2] + 1, "flat_selftest")
    print("D3K_FLAT_SELFTEST|planes=6|rows=81|columns=960|reproduces_D2S_plaquette_rows=PASS|json=0", flush=True)


def main():
    here = Path(__file__).resolve().parent
    cell = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    cells = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    req(0 <= cell < cells, "cell")
    data_path = here.parent / "docs/certificate-atlas/DATA-YM4-VOL14D3K-CORRECTIONS-T11-10-20261206.txt.gz"
    fx = fixtures(here.parent / "docs/certificate-atlas/FIXTURE-YM4-VOL14D3F-RATIONAL-STAGGERED-20261126.txt")
    cols = SQ.z_basis()
    G = [[sum(ci.get(k, 0) * v for k, v in cj.items()) for cj in cols] for ci in cols]
    meta, deltas, dsha = read_data(data_path)
    req(meta.get("t") == "11/10" and meta.get("patterns") == "torus" and meta.get("m") == "1/150", "data_meta")
    delta, dden, (mn, md) = corrections(meta, deltas, G)
    tn, td = 11, 10
    cden = 2 * tn * tn * td * td
    cnum = {0: cden, 1: tn * td * (tn * tn + td * td), 2: tn ** 4 + td ** 4}
    if cell == 0:
        flat_selftest(cols)
    squares = [(d, X0, pi) for d in (30, 36) for X0 in BLOCKS for pi in range(6)]
    for idx, (d, X0, pi) in enumerate(squares):
        if idx % cells != cell:
            continue
        Kn, Kc = Square(fx[d], X0, pi).build(cols)
        for charged, K in ((False, Kn), (True, Kc)):
            GR, GI, GE = gram(K, charged)
            for sg in PATTERNS:
                A, rr = piece(GR, GI, GE, pi, sg, delta, dden, charged, cnum, cden)
                h = digest(A)
                least = certify(A, rr)
                print("D3K_PIECE|delta=1/%d|block=%s|plane=%d,%d|pattern=%d,%d|sector=%s|n=%d|matrix_sha256=%s|least_slack_bits=%d|json=0"
                      % (d, ",".join(map(str, X0)), PLANES[pi][0], PLANES[pi][1], sg[0], sg[1],
                         "charged" if charged else "neutral", len(A), h, least.bit_length()), flush=True)
    print("D3K_CELL|cell=%d|cells=%d|squares=24|patterns=5|t=11/10|m=%d/%d|cholesky_shift=2^-%d|data_sha256=%s|json=0"
          % (cell, cells, mn, md, SHIFT_BITS, dsha), flush=True)


if __name__ == "__main__":
    main()
