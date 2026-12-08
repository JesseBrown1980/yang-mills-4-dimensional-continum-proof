#!/usr/bin/env python3
"""VOL14-D3P: integer certificate of the weighted square floor of the augmented Hessian H_aug at the non-Abelian minimizer
gopt_v4 (review 46), on its 6^4 torus (coarse torus 2^4, 16 blocks).

Statement checked, for the rational SU(2) field of the fixture (stereographic links, D = 2^40, exactly unitary), t = 21/20,
m = 1/300 and every centre y of the coarse torus:
    Re(W H W^-1) - m I >= 0 on Z,   W = t^dist(., y),
with H = (T_U P)^T H_aug (T_U P) the augmented Hessian (plaquette Wilson Hessians plus the face multiplier term with the
gradient multipliers) in D3K's block coordinates z, transported along the coarse links (ym4_vol14d3p_exact), and I the
identity of Z (D2S's integer Gram in the integer basis).  So ||W H^-1 W^-1|| <= 300 on Z for every centre.

Square split (D3K, D3O).  The 81 plaquettes of plane p based in block X and the shares of the four faces they touch live on
the 2x2 block square (X, p); the shares of the six squares containing a face sum to its multiplier (checked below, face by
face), so H = sum over the 96 squares of the square forms G_(X,p), exactly.  For the weight W, D3K's expansion writes
Re(W H W^-1) - m I as a sum over squares and the five patterns sigma of c_sigma o G_(X,p) with c_sigma(u, w) =
cosh(eta sigma . (w - u)), eta = log t, up to the corrections below, whose sums vanish identically.

Corrections (review 47's share-driven rule, retrained in review 48 on all 16 blocks of the fixture).  For square (X, p),
slot s = 4 p + k for its edge k (blocks u -> w along direction mu), with its own share s_k, the face total l_k (the sum of the
six squares' shares) and d = s - l/6 (shares in units of 3/10):
    edge k:    O = kron(I3, B[s]) + T_k(Ed) + kron([l_k]_x, El[s])
    corner u:  D = kron(I3, A[4 p + u]) + sum over the two edges k at u, role r: T_k(Cd[., r]) + kron([l_k]_x, Cl[s, r])
    T_k(X) = kron([d_own]_x, X[s]) - (1/6) sum over the six squares s' containing the face of kron([d_s']_x, X[slot of s'])
The six T_k of a face sum to zero for any shares; B, El and Cl sum to zero over the six slots of each direction (and role);
A sums to -m G over the 24 (plane, corner) slots; so the corrections cancel in the torus sum for every centre.  The data file
holds the integer-basis matrices at scale 2^30 (rounded outside the proof tree from the floating-point fit); the remainders
(the sixth slot of every direction group, the 24th corner) are formed here exactly.

Arithmetic: balls at 2^P (ym4_vol14d3p_exact).  Each weighted piece A = c_sigma o (G + edge corrections) + blockdiag(corner
corrections) is rounded to 2^Q with row radii and handed to the integer Rust certifier ym4_vol14d3p_cholesky.rs (D3K/D3O's
fixed-point Cholesky of A - sigma I with a diagonally dominant residual, in i128 with checked bounds), which echoes a
checksum of its input.  Self-tests: at the flat field the square form of plane (0, 1) equals the Gram of D2S's integer
plaquette rows; at the fixture every face's six shares sum to its independently assembled multiplier.
Nothing here uses floating point.
usage: python3 ym4_vol14d3p_nonabelian_haug_floor.py <cholesky binary> [cell] [cells]"""
import gzip
import os
import subprocess
import sys
import tempfile
from hashlib import sha256
from pathlib import Path
import ym4_vol14d2s_signed_square_floor as SQ
import ym4_vol14d3l_covariant_locality as L
import ym4_vol14d3p_exact as X

FIELD = "FIXTURE-YM4-VOL14D3P-GOPT-V4-RATIONAL-20261208.txt"
FIELD_SHA = "1ec8f616970c5637f16c4942812c3c7dc47b4ce2af9a3686e8edf13d5ebfaf80"
DATA = "DATA-YM4-VOL14D3P-RULE-T21-20-20261208.txt.gz"
DATA_SHA = "d81d13cb6c66a555dddd091ac7cbc034cf84b07512cfd9b0701786bfa043f545"
Q = 48
CHOL = 32
SHIFT_BITS = 17
TAU_BITS = 18
NZ = 240
EDGES = [(0, 1, 0), (2, 3, 0), (0, 2, 1), (1, 3, 1)]
FACE_OF_EDGE = {0: 0, 1: 3, 2: 1, 3: 2}            # EDGES index -> index in SquareExact.faces()
ROLE = {(k, u): (0 if u == EDGES[k][0] else 1) for k in range(4) for u in EDGES[k][:2]}
FACES_AT = {u: [k for k in range(4) if u in EDGES[k][:2]] for u in range(4)}
PATTERNS = [(1, 1), (1, -1), (1, 0), (0, 1), (0, 0)]
EGROUP = {mu: [p * 4 + k for p in range(6) for k in range(4) if X.PLANES[p][EDGES[k][2]] == mu] for mu in range(4)}
MP = (1 << 61) - 1


def req(ok, what):
    if not ok:
        print("D3P_FAIL|%s|json=0" % what, flush=True)
        sys.exit(1)


# ---------------------------------------------------------------- inputs
def read_field(path_):
    raw = path_.read_bytes()
    req(sha256(raw).hexdigest() == FIELD_SHA, "field_source")
    lines = raw.decode().split("\n")
    head = lines[0].split("|")
    req(head[0] == "YM4_VOL14D3P_FIELD" and "D=2^40" in head and "side=6" in head and "links=5184" in head, "field_header")
    rows = [ln for ln in lines[1:] if ln]
    req(len(rows) == 5184, "field_rows")
    nv = []
    for li, ln in enumerate(rows):
        t = ln.split()
        req(len(t) == 4 and int(t[0]) == li, "field_row")
        nv.append((int(t[1]), int(t[2]), int(t[3])))
    return nv


def tri(vals, n, anti):
    """symmetric (anti=False, upper triangle with diagonal) or antisymmetric (strict upper) n x n matrix, flat row-major."""
    M = [0] * (n * n)
    t = 0
    for r in range(n):
        for c in range(r + 1 if anti else r, n):
            M[r * n + c] = vals[t]
            M[c * n + r] = -vals[t] if anti else vals[t]
            t += 1
    return M


def read_rule(path_, G):
    """integer-basis rule matrices over the common denominator dden = md * 2^scale (flat row-major 240 x 240)."""
    raw = path_.read_bytes()
    req(sha256(raw).hexdigest() == DATA_SHA, "data_source")
    with gzip.open(path_, "rt") as fh:
        head = fh.readline().strip().split("|")
        body = fh.read().split("\n")
    req(head[0] == "YM4_VOL14D3P_RULE", "data_header")
    meta = dict(f.split("=", 1) for f in head[1:])
    req(meta.get("t") == "21/20" and meta.get("m") == "1/300" and meta.get("scale") == "2^30" and meta.get("sref") == "3/10"
        and meta.get("basis") == "D2S" and meta.get("nz") == "240", "data_meta")
    body = [ln for ln in body if ln]
    full, sym, anti = NZ * NZ, NZ * (NZ + 1) // 2, NZ * (NZ - 1) // 2
    mn, md = 1, 300
    sc = 1 << 30
    pos = [0]

    def take(count):
        v = [int(x) for x in body[pos[0]].split()]
        req(len(v) == count, "data_length")
        pos[0] += 1
        return [md * x for x in v]

    A = [None] * 24
    tot = [0] * full
    for s in range(23):
        A[s] = tri(take(sym), NZ, False)
        tot = [a + b for a, b in zip(tot, A[s])]
    A[23] = [-mn * sc * g - t for g, t in zip(G, tot)]
    grouped = {}
    for name, count, anti_ in (("B", full, None), ("El", full, None)):
        M = [None] * 24
        for mu in range(4):
            g = EGROUP[mu]
            tot = [0] * full
            for s in g[:5]:
                M[s] = take(count)
                tot = [a + b for a, b in zip(tot, M[s])]
            M[g[5]] = [-t for t in tot]
        grouped[name] = M
    Ed = [take(full) for s in range(24)]
    Cd = [[tri(take(anti), NZ, True) for r in range(2)] for s in range(24)]
    Cl = [[None, None] for s in range(24)]
    for mu in range(4):
        g = EGROUP[mu]
        for r in range(2):
            tot = [0] * full
            for s in g[:5]:
                Cl[s][r] = tri(take(anti), NZ, True)
                tot = [a + b for a, b in zip(tot, Cl[s][r])]
            Cl[g[5]][r] = [-t for t in tot]
    req(pos[0] == len(body), "data_trailing")
    return dict(A=A, B=grouped["B"], El=grouped["El"], Ed=Ed, Cd=Cd, Cl=Cl, dden=md * sc), sha256(raw).hexdigest()


# ---------------------------------------------------------------- shares
class Shares:
    """exact gradient-attributed shares of every square (cached), the six squares of a face and the face totals."""

    def __init__(self, qf, geo):
        self.qf, self.geo, self.sq, self.sh = qf, geo, {}, {}

    def square(self, Xc, pi):
        key = (Xc, pi)
        if key not in self.sq:
            sq = X.SquareExact(self.qf, Xc, pi, self.geo)
            F = sq.faces()
            self.sq[key] = (sq, F)
            self.sh[key] = X.square_shares(sq, F)
        return self.sq[key]

    def share(self, Xc, pi, k):
        self.square(Xc, pi)
        return self.sh[Xc, pi][FACE_OF_EDGE[k]]

    def six(self, Yc, mu):
        """the six squares containing face (Yc, mu): [(slot, share)], D3K order (sharesprep2)."""
        out = []
        for nu in range(4):
            if nu == mu:
                continue
            pl = tuple(sorted((mu, nu)))
            pi2 = X.PLANES.index(pl)
            ax2 = 0 if pl[0] == mu else 1
            for pos, Xb in enumerate((Yc, tuple((a - b) % X.MC for a, b in zip(Yc, X.unit(nu))))):
                k2 = 2 * ax2 + pos
                out.append((pi2 * 4 + k2, self.share(Xb, pi2, k2)))
        return out


def face_total(qf, geo, entry):
    """independent multiplier of a face: LR^-T (sum over its crossing links of the full gradient of S) / |V|."""
    fu, mu, cl, rows, LRi, Bq, nV = entry
    acc = {}
    clset = set(cl)
    side = geo["side"]
    for l in cl:
        s = [0, 0, 0, 0]
        site = l // 4
        for k in range(3, -1, -1):
            s[k] = site % side
            site //= side
        for nu in range(4):
            if nu == mu:
                continue
            i, j = (mu, nu) if mu < nu else (nu, mu)
            for base in (tuple(s), tuple((a - b) for a, b in zip(s, X.unit(nu)))):
                si = tuple(a + b for a, b in zip(base, X.unit(i)))
                sj = tuple(a + b for a, b in zip(base, X.unit(j)))
                L4 = [X.sidx(base) * 4 + i, X.sidx(si) * 4 + j, X.sidx(sj) * 4 + i, X.sidx(base) * 4 + j]
                if l not in L4:
                    continue
                grads = X.plaquette_grad(qf(L4[0]), qf(L4[1]), X.qconj(qf(L4[2])), X.qconj(qf(L4[3])))
                for li, gv in zip(L4, grads):
                    if li == l:
                        cur = acc.get(li)
                        acc[li] = gv if cur is None else [X.sadd(cur[a], gv[a]) for a in range(3)]
    gs = [(0, 0)] * 3
    for l in cl:
        if l in acc:
            gs = [X.sadd(gs[a], acc[l][a]) for a in range(3)]
    lam = [X.sadd(X.sadd(X.smul(LRi[0][c], gs[0]), X.smul(LRi[1][c], gs[1])), X.smul(LRi[2][c], gs[2])) for c in range(3)]
    inv = X.sinv(nV)
    return [X.smul(lam[c], inv) for c in range(3)]


def ball_sum(vs):
    c = sum(v[0] for v in vs)
    r = sum(v[1] for v in vs)
    return (c, r)


# ---------------------------------------------------------------- corrections
CROSS = {0: ((1, 2, -1), (2, 1, 1)), 1: ((0, 2, 1), (2, 0, -1)), 2: ((0, 1, -1), (1, 0, 1))}   # [v]_x = sum_e sign v_e at (c, c')


def combo(terms, consts, den):
    """entry balls at 2^P of (sum_t w_t s_t M_t + sum_k w_k K_k) / den for flat integer matrices; s_t scalar balls at 2^P.
    Returns (numerator list at scale 2^P * den, radius list at 2^P)."""
    n = NZ * NZ
    num = [0] * n
    rad = [0] * n
    for w, s, M in terms:
        c = w * s[0]
        r = abs(w) * s[1]
        if c:
            num = [a + c * m for a, m in zip(num, M)]
        if r:
            rad = [a + r * abs(m) for a, m in zip(rad, M)]
    for w, K in consts:
        c = w << X.P
        num = [a + c * m for a, m in zip(num, K)]
    return num, [(a + den - 1) // den + 2 for a in rad]


def corrections(rule, pi, own, six, lam):
    """edge blocks O[k] and corner blocks D[u] as {(c, c'): (numerator, radius)} 240 x 240 flat, over den = 54 dden.
    own[k], six[k] = [(slot, share)], lam[k]: share balls at 2^P (m units)."""
    den = 54 * rule["dden"]

    def v6(s, l):                      # 6 s - l  (d = (5/9)(6 s - l) in units of sref)
        return (6 * s[0] - l[0], 6 * s[1] + l[1])

    def cross_terms(k, Xown, Xsix, Xlam):
        """per colour component e: weighted terms of T_k(X) (weights /54) and of kron([l]_x, Xlam)."""
        out = {0: [], 1: [], 2: []}
        for e in range(3):
            out[e].append((30, v6(own[k][e], lam[k][e]), Xown))
            for slot, sh in six[k]:
                out[e].append((-5, v6(sh[e], lam[k][e]), Xsix(slot)))
            out[e].append((180, lam[k][e], Xlam))
        return out

    O = []
    for k in range(4):
        s = pi * 4 + k
        terms = cross_terms(k, rule["Ed"][s], lambda j: rule["Ed"][j], rule["El"][s])
        blocks = {}
        diag = combo([], [(54, rule["B"][s])], den)
        for c in range(3):
            blocks[c, c] = diag
        for e in range(3):
            num, rad = combo(terms[e], [], den)
            for (c, c2, sg) in CROSS[e]:
                blocks[c, c2] = ([sg * v for v in num], rad)
        O.append(blocks)
    D = []
    for u in range(4):
        blocks = {}
        diag = combo([], [(54, rule["A"][pi * 4 + u])], den)
        for c in range(3):
            blocks[c, c] = diag
        allterms = {0: [], 1: [], 2: []}
        for k in FACES_AT[u]:
            r = ROLE[k, u]
            s = pi * 4 + k
            t = cross_terms(k, rule["Cd"][s][r], lambda j, r=r: rule["Cd"][j][r], rule["Cl"][s][r])
            for e in range(3):
                allterms[e] += t[e]
        for e in range(3):
            num, rad = combo(allterms[e], [], den)
            for (c, c2, sg) in CROSS[e]:
                blocks[c, c2] = ([sg * v for v in num], rad)
        D.append(blocks)
    return O, D, den


# ---------------------------------------------------------------- pieces
def piece_chq(G, Gr, O, D, den, pi, sg, cn_cd):
    """the weighted piece rounded to 2^Q (upper triangle mirrored), row radii, CHQ1 bytes and checksum."""
    i, j = X.PLANES[pi]
    loc = [(0, 0, 0, 0), X.unit(i), X.unit(j), tuple(a + b for a, b in zip(X.unit(i), X.unit(j)))]
    n = 4 * 720
    dsh = X.P - Q
    AQ = [[0] * n for unused in range(n)]
    RR = [[0] * n for unused in range(n)]
    edge_at = {}
    for k, (u, w, ax) in enumerate(EDGES):
        edge_at[u, w] = (k, False)
        edge_at[w, u] = (k, True)
    for u in range(4):
        for w in range(u, 4):
            kk = abs(sg[0] * (loc[w][i] - loc[u][i]) + sg[1] * (loc[w][j] - loc[u][j]))
            cn, cd = cn_cd[kk]
            ed = edge_at.get((u, w))
            for c in range(3):
                for c2 in range(3):
                    if ed is not None:
                        k, tr = ed
                        bl = O[k].get((c2, c) if tr else (c, c2))
                    elif u == w:
                        bl = D[u].get((c, c2))
                    else:
                        bl = None
                    for r in range(NZ):
                        a = u * 720 + c * NZ + r
                        b0 = w * 720 + c2 * NZ
                        Ga, Gra, Aa, Ra = G[a], Gr[a], AQ[a], RR[a]
                        for q in range(NZ):
                            b = b0 + q
                            if b < a:
                                continue
                            gc, gr = Ga[b], Gra[b]
                            if bl is not None:
                                idx = (q * NZ + r) if (ed is not None and ed[1]) else (r * NZ + q)
                                oc = bl[0][idx] // den
                                orr = bl[1][idx]
                            else:
                                oc = orr = 0
                            if u == w:
                                vc = gc + oc
                                vr = gr + orr
                            else:
                                vc = ((gc + oc) * cn) // cd
                                vr = ((gr + orr) * cn + cd - 1) // cd + 1
                            Aa[b] = vc >> dsh
                            Ra[b] = (vr >> dsh) + 2
    for a in range(n):
        for b in range(a):
            AQ[a][b] = AQ[b][a]
            RR[a][b] = RR[b][a]
    rr = [sum(row) for row in RR]
    sigma = (1 << Q) >> SHIFT_BITS
    tau = (1 << Q) >> TAU_BITS
    lim = 1 << 62
    req(all(-lim < v < lim for row in AQ for v in row) and all(v < lim for v in rr), "int64_range")
    words = [v for row in AQ for v in row] + rr
    ck = 0
    pw = 1
    for w_ in words:
        ck = (ck + (w_ % MP) * pw) % MP
        pw = pw * 3 % MP
    blob = (b"CHQ1" + n.to_bytes(8, "little") + sigma.to_bytes(8, "little", signed=True)
            + tau.to_bytes(8, "little", signed=True) + CHOL.to_bytes(8, "little")
            + b"".join(v.to_bytes(8, "little", signed=True) for v in words))
    return blob, ck


def certify(binary, blob, ck):
    fd, path_ = tempfile.mkstemp(suffix=".chq")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(blob)
        res = subprocess.run([binary, path_], capture_output=True, text=True)
    finally:
        os.unlink(path_)
    line = res.stdout.strip()
    req(line.startswith("CHOL|"), "cholesky_output")
    f = dict(t.split("=", 1) for t in line.split("|")[1:])
    req(res.returncode == 0 and f.get("certified") == "1", "cholesky_certificate")
    req(int(f["checksum"]) == ck, "cholesky_checksum")
    req(f["n"] == "2880" and f["chol_bits"] == str(CHOL) and int(f["sigma"]) == (1 << Q) >> SHIFT_BITS
        and int(f["tau"]) == (1 << Q) >> TAU_BITS, "cholesky_parameters")
    return int(f["least_slack_bits"])


# ---------------------------------------------------------------- square form
def structure(F, cols):
    """no face's row touches another face's crossing links, and every constrained column is tangent to all four faces
    (row . v = 0 inside the balls)."""
    for f, ef in enumerate(F):
        for g, eg in enumerate(F):
            if f != g:
                req(not (set(ef[3]) & set(eg[2])), "face_rows_disjoint")
    for v in cols:
        for (fu, mu, cl, rows, LRi, Bq, nV) in F:
            acc = [(0, 0)] * 3
            for l, vec in v.items():
                r = rows.get(l)
                if r is not None:
                    acc = [X.sadd(acc[c], X.sadd(X.sadd(X.smul(r[c][0], vec[0]), X.smul(r[c][1], vec[1])), X.smul(r[c][2], vec[2])))
                           for c in range(3)]
            req(all(abs(a[0]) <= a[1] for a in acc), "column_tangent_to_faces")


def square_form(qf, geo, Xc, pi, shares_obj, hcache=None, uses=None):
    """the square form G_(X,p) (balls at 2^P, 2880 x 2880 lists).  Face Hessians are kept in hcache while uses[face] > 0."""
    sq, F = shares_obj.square(Xc, pi)
    cols = sq.columns(F)
    structure(F, cols)
    W, V = X.wilson_rows(sq, cols)
    Gw, Gwr = X.cross_fast(W, V)
    del W, V
    sh = shares_obj.sh[Xc, pi]
    if hcache is None:
        hcache, uses = {}, {}
    Hb = []
    for (fu, mu, cl, rows, LRi, Bq, nV) in F:
        key = (sq.Xc[fu], mu)
        if key not in hcache:
            hcache[key] = X.face_hessian_bases(qf, sq.Xc[fu], mu, X.qconj(Bq), geo["LOC"], geo["path_of"], geo["sidx"], geo["unit"])
        Hb.append(hcache[key])
        uses[key] = uses.get(key, 1) - 1
        if uses[key] <= 0:
            del hcache[key]
    Gf, Gfr = X.face_part(F, sh, Hb, cols, list(range(2880)))
    del Hb
    for a in range(2880):
        Ga, Gfa, Gra, Gfra = Gw[a], Gf[a], Gwr[a], Gfr[a]
        for b in range(2880):
            Ga[b] += Gfa[b]
            Gra[b] += Gfra[b]
    return sq, F, Gw, Gwr


# ---------------------------------------------------------------- self-tests
def flat_selftest(geo):
    """at the flat field the square form (plane (0, 1), block 0) equals D2S's plaquette Gram (units 1/D^2), colour by colour."""
    qf = lambda li: X.QONE
    sh = Shares(qf, geo)
    sq, F, G, Gr = square_form(qf, geo, (0, 0, 0, 0), 0, sh)
    rows = SQ.plaquette_split(geo["cols"])[(0, 1)]
    RT = [[rows[r][a] for r in range(81)] for a in range(960)]
    D2 = L.D * L.D
    for a in range(2880):
        ua, ca, ja = a // 720, (a // NZ) % 3, a % NZ
        for b in range(a, 2880):
            ub, cb, jb = b // 720, (b // NZ) % 3, b % NZ
            ex = sum(x * y for x, y in zip(RT[ua * NZ + ja], RT[ub * NZ + jb])) if ca == cb else 0
            lo = (ex << X.P) // D2
            req(abs(G[a][b] - lo) <= Gr[a][b] + 1, "flat_selftest")
    print("D3P_FLAT_SELFTEST|block=0,0,0,0|plane=0,1|columns=2880|square_form_equals_D2S_plaquette_gram_per_colour=PASS|json=0",
          flush=True)


def main():
    here = Path(__file__).resolve().parent
    binary = sys.argv[1]
    cell = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    cells = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    req(0 <= cell < cells <= 16, "cell")
    atlas = here.parent / "docs/certificate-atlas"
    nv = read_field(atlas / FIELD)
    cache = {}

    def qf(li):
        if li not in cache:
            cache[li] = X.qrat(nv[li])
        return cache[li]

    cols = SQ.z_basis()
    geo = dict(LINKS=L.LINKS, cols=cols, LOC=X.LOC, path_of=X.path_of, sidx=X.sidx, unit=X.unit, side=X.SIDE, Mc=X.MC,
               planes=X.PLANES)
    Gint = [sum(ci.get(k, 0) * v for k, v in cj.items()) for ci in cols for cj in cols]
    rule, dsha = read_rule(atlas / DATA, Gint)
    tn, td = 21, 20
    cn_cd = {0: (1, 1), 1: (tn * tn + td * td, 2 * tn * td), 2: (tn ** 4 + td ** 4, 2 * tn * tn * td * td)}
    if cell == 0:
        flat_selftest(geo)
    sh = Shares(qf, geo)
    for base in range(16):
        if base % cells != cell:
            continue
        X0c = X.COARSE[base]
        uses = {}                              # face Hessians are shared by the base's squares: count their uses
        for pi in range(6):
            sq, F = sh.square(X0c, pi)
            for (fu, mu, cl, rows, LRi, Bq, nV) in F:
                uses[sq.Xc[fu], mu] = uses.get((sq.Xc[fu], mu), 0) + 1
        hcache = {}
        for pi in range(6):
            sq, F = sh.square(X0c, pi)
            own, six, lam = [], [], []
            for k, (u, w, ax) in enumerate(EDGES):
                mu = X.PLANES[pi][ax]
                Yc = sq.Xc[u]
                sx = sh.six(Yc, mu)
                req(sum(1 for s_, v in sx if s_ == pi * 4 + k) == 1, "own_slot")
                lk = [ball_sum([v[e] for s_, v in sx]) for e in range(3)]
                tot = face_total(qf, geo, F[FACE_OF_EDGE[k]])
                req(all(abs(lk[e][0] - tot[e][0]) <= lk[e][1] + tot[e][1] for e in range(3)), "six_shares_sum_to_face_multiplier")
                own.append(sh.share(X0c, pi, k))
                six.append(sx)
                lam.append(lk)
            O, D, den = corrections(rule, pi, own, six, lam)
            sq, F, G, Gr = square_form(qf, geo, X0c, pi, sh, hcache, uses)
            for sg in PATTERNS:
                blob, ck = piece_chq(G, Gr, O, D, den, pi, sg, cn_cd)
                bits = certify(binary, blob, ck)
                print("D3P_PIECE|block=%s|plane=%d,%d|pattern=%d,%d|n=2880|chq_sha256=%s|least_slack_bits=%d|json=0"
                      % (",".join(map(str, X0c)), X.PLANES[pi][0], X.PLANES[pi][1], sg[0], sg[1], sha256(blob).hexdigest(), bits),
                      flush=True)
            print("D3P_SQUARE|block=%s|plane=%d,%d|faces=4|six_share_sums=PASS|json=0"
                  % (",".join(map(str, X0c)), X.PLANES[pi][0], X.PLANES[pi][1]), flush=True)
            del G, Gr, O, D
    print("D3P_CELL|cell=%d|cells=%d|t=21/20|m=1/300|patterns=5|cholesky_shift=2^-%d|field_sha256=%s|data_sha256=%s|json=0"
          % (cell, cells, SHIFT_BITS, FIELD_SHA, dsha), flush=True)


if __name__ == "__main__":
    main()
