#!/usr/bin/env python3
"""Signed square-patch certificates for the flat b=3 operator H on Z: a sharper floor and a faster weighted rate.

For the flat operator H = K^T K on Z (D1/D2, rebuilt from D3L's integer stencil), the plaquettes of coordinate plane
p = (i, j) based in one block touch exactly the 2 x 2 block square {0, e_i, e_j, e_i + e_j}. Their Gram Q_p^K is a
positive semidefinite piece, and sum_p sum_X tau_X(Q_p^K) = H exactly (the plaquette split). This checker verifies, for
each data file given on the command line, an identity of translation-invariant block operators

  H_t - m G = sum_p sum_X tau_X(Q_p),   Q_p = c o Q_p^K + diag(Delta_p0, Delta_p1, Delta_p2, Delta_p3),

and Q_p >= 0 for all six planes. Here:
  G = B^T B is the Euclidean metric of Z in the integer basis B (unit vectors on interior non-tree links, e_k - e_27 on
  each direction's crossing links), so H_B >= m G is the Euclidean floor H|_Z >= m;
  H_t is the Hermitian part of W H W^-1 for W = t^(s.x), with block weights c = (t^k + t^-k)/2, k = s.(offset);
  the diagonal corrections Delta are read from the data file for 23 of the 24 corners, and the last one is the exact
  remainder -m G - (sum of the others), so the identity holds by construction;
  each Q_p is proved positive semidefinite by an integer fixed-point Cholesky L (isqrt, floor division) and a
  diagonally dominant remainder E = Q_p - L L^T with nonnegative slack.
Every step uses Python integers. The data files are produced outside the proof tree; nothing here trusts them beyond the
exact checks."""
import gzip
import hashlib
import sys
from math import gcd, isqrt
import ym4_vol14d3l_covariant_locality as L

N_Z = 240
PLANES = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
CHOL_BITS = 24
# local weight patterns (sigma_i, sigma_j) on the square of plane (i, j): the l1 torus distance changes by sigma = +-1
# (or 0 across the antipode of an odd torus) along each axis, independently of the other coordinates; sigma and -sigma
# give the same Hermitian-part weights.
PATTERNS = {"flat": [(0, 0)], "torus": [(1, 1), (1, -1), (1, 0), (0, 1), (0, 0)]}


def require(ok, why):
    if not ok:
        raise ValueError(why)


def fraction(a, b):
    g = gcd(a, b)
    return str(a//g)+"/"+str(b//g)


def emit(s):
    print("YM4_VOL14D2S|"+s+"|json=0")


def unit(i):
    return tuple(1 if j == i else 0 for j in range(4))


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def z_basis():
    """integer basis of Z in D3L link coordinates: list of columns, each a dict link_index -> coefficient."""
    tree = set()
    for z in L.B:
        tree.update(L.walk2({}, L.Z, L.path2(z), 1, False))
    require(len(tree) == 80, "tree")
    cross = {m: [i for i, (x, mm) in enumerate(L.LINKS) if mm == m and x[m] == 1] for m in range(4)}
    require(all(len(v) == 27 for v in cross.values()), "crossing_links")
    interior = [i for i, l in enumerate(L.LINKS) if l not in tree and l[0][l[1]] != 1]
    require(len(interior) == 136, "interior_links")
    cols = [{i: 1} for i in interior]
    for m in range(4):
        last = cross[m][-1]
        cols.extend({k: 1, last: -1} for k in cross[m][:-1])
    require(len(cols) == N_Z, "dim_Z")
    return cols


def to_basis(row_links, cols):
    """coefficients of a link-space covector in the basis: (row . B)_c = sum_i row_i B_ic."""
    return [sum(row_links.get(i, 0)*v for i, v in c.items()) for c in cols]


def plaquette_split(cols):
    """per plane: list of the integer plaquette rows (length 4*240, units 1/D) of the plaquettes based in block 0."""
    K = L.stencil(False)
    rows = {p: [] for p in PLANES}
    for r, (x, m, n) in zip(K, L.PLAQ):
        p = (m, n)
        loc = [L.Z, unit(m), unit(n), add(unit(m), unit(n))]
        per = [{} for unused in range(4)]
        for (st, j), v in r.items():
            a, lc = L.canon(st)
            k = L.LIDX[lc, j]
            per[loc.index(a)][k] = per[loc.index(a)].get(k, 0)+v
        rows[p].append([c for u in range(4) for c in to_basis(per[u], cols)])
    require(all(len(v) == 81 for v in rows.values()), "plaquettes_per_plane")
    return rows


def gram(rows):
    """sum of k k^T over the rows (sparse), 960 x 960 integer, units 1/D^2."""
    n = 4*N_Z
    Q = [[0]*n for unused in range(n)]
    for k in rows:
        nz = [(i, v) for i, v in enumerate(k) if v]
        for i, a in nz:
            Qi = Q[i]
            for j, b in nz:
                Qi[j] += a*b
    return Q


def flat_blocks_B(cols):
    """D3L's flat H in the basis, per offset (units 1/D^2), for the exact cross-check of the plaquette split."""
    Hf = L.hessian(L.stencil(False), False)
    link_off = {}
    for (a, i, j), v in Hf.items():
        link_off.setdefault(a, {}).setdefault(i, {})[j] = v
    out = {}
    for a, M in link_off.items():
        MB = [to_basis(M.get(i, {}), cols) for i in range(len(L.LINKS))]
        out[a] = [[sum(c_i*MB[i][q] for i, c_i in cp.items()) for q in range(N_Z)] for cp in cols]
    return out


def psd_certify(A, shift):
    """A integer symmetric, shift > 0 integer: factor A - shift I ~ L L^T in fixed point, then require
    A*S - L L^T to be diagonally dominant with nonnegative diagonal (S = 2^CHOL_BITS). Returns the least slack."""
    n = len(A)
    S = 1 << CHOL_BITS
    Lr = [[0]*(i+1) for i in range(n)]
    for j in range(n):
        Lj = Lr[j]
        d = (A[j][j]-shift)*S-sum(x*x for x in Lj[:j])
        require(d > 0, "cholesky_pivot")
        Lj[j] = isqrt(d)
        for i in range(j+1, n):
            Li = Lr[i]
            Li[j] = (A[i][j]*S-sum(a*b for a, b in zip(Li[:j], Lj[:j])))//Lj[j]
    worst = None
    for i in range(n):
        Li = Lr[i]
        row = [A[i][j]*S-sum(a*b for a, b in zip(Li[:min(i, j)+1], Lr[j][:min(i, j)+1])) for j in range(n)]
        slack = row[i]-sum(abs(v) for j, v in enumerate(row) if j != i)
        require(slack >= 0, "diagonal_dominance")
        worst = slack if worst is None else min(worst, slack)
    return worst


def read_data(path):
    with gzip.open(path, "rt") as fh:
        head = fh.readline().strip().split("|")
        meta = dict(f.split("=", 1) for f in head[1:])
        deltas = [[int(x) for x in fh.readline().split()] for unused in range(23)]
        require(fh.readline() == "", "data_trailing")
    require(head[0] == "YM4_VOL14D2S_DATA", "data_header")
    require(all(len(d) == N_Z*(N_Z+1)//2 for d in deltas), "data_triangles")
    return meta, deltas


def main():
    require(len(sys.argv) > 1, "usage: data files")
    cols = z_basis()
    G = [[sum(ci.get(k, 0)*v for k, v in cj.items()) for cj in cols] for ci in cols]
    rows = plaquette_split(cols)
    QK = {p: gram(rows[p]) for p in PLANES}
    # exact cross-check: the plaquette split reproduces D3L's flat H in the basis, offset by offset
    HB = flat_blocks_B(cols)
    D2 = L.D*L.D
    acc = {}
    for p in PLANES:
        loc = [L.Z, unit(p[0]), unit(p[1]), add(unit(p[0]), unit(p[1]))]
        for u in range(4):
            for v in range(4):
                a = tuple(y-x for x, y in zip(loc[u], loc[v]))
                M = acc.setdefault(a, [[0]*N_Z for unused in range(N_Z)])
                for r in range(N_Z):
                    Qr = QK[p][u*N_Z+r]
                    Mr = M[r]
                    for c in range(N_Z):
                        Mr[c] += Qr[v*N_Z+c]
    require(set(acc) == set(HB), "split_offsets")
    require(all(acc[a] == HB[a] for a in HB), "plaquette_split_reproduces_H")
    emit("Z_dim=240|plaquettes_per_plane=81|planes=6|plaquette_split_reproduces_D3L_flat_H=PASS|offsets=33")
    for path in sys.argv[1:]:
        meta, deltas = read_data(path)
        tn, td = (int(x) for x in meta["t"].split("/"))
        mn, md = (int(x) for x in meta["m"].split("/"))
        sc = int(meta["scale"])
        shn, shd = (int(x) for x in meta["shift"].split("/"))
        mode = meta["patterns"]
        require(tn >= td > 0 and mn > 0 and md > 0 and sc > 0 and mode in PATTERNS, "meta")
        require(mode == "torus" or tn == td, "flat_mode_is_unweighted")
        # block weight c_k = (t^k + t^-k)/2 for k = |sigma.a| in {0,1,2}, over the common denominator 2 tn^2 td^2
        cden = 2*tn*tn*td*td
        cnum = {0: cden, 1: tn*td*(tn*tn+td*td), 2: tn**4+td**4}
        # common denominator of every entry of Q_p: D^2 (H, G scaled) * sc (data) * md (m) * cden (weights)
        DEN = D2*sc*md*cden
        members = [(p, u) for p in PLANES for u in range(4)]
        delta = {}
        tot = [[0]*N_Z for unused in range(N_Z)]
        for (p, u), tri in zip(members[:23], deltas):
            M = [[0]*N_Z for unused in range(N_Z)]
            idx = 0
            for r in range(N_Z):
                for c in range(r, N_Z):
                    M[r][c] = M[c][r] = tri[idx]
                    idx += 1
            delta[p, u] = M
            for r in range(N_Z):
                for c in range(N_Z):
                    tot[r][c] += M[r][c]
        # remainder (in units 1/(sc*md)): Delta_last = -m G - sum(others)  ->  integer -mn*sc*G - md*tot
        delta[members[23]] = [[-mn*sc*G[r][c]-md*tot[r][c] for c in range(N_Z)] for r in range(N_Z)]
        for key in members[:23]:
            delta[key] = [[md*x for x in row] for row in delta[key]]
        least = None
        count = 0
        for p, sg in ((p, sg) for p in PLANES for sg in PATTERNS[mode]):
            count += 1
            loc = [L.Z, unit(p[0]), unit(p[1]), add(unit(p[0]), unit(p[1]))]
            A = [[0]*(4*N_Z) for unused in range(4*N_Z)]
            for u in range(4):
                for v in range(4):
                    k = abs(sg[0]*(loc[v][p[0]]-loc[u][p[0]])+sg[1]*(loc[v][p[1]]-loc[u][p[1]]))
                    w = cnum[k]*sc*md
                    for r in range(N_Z):
                        Qr = QK[p][u*N_Z+r]
                        Ar = A[u*N_Z+r]
                        for c in range(N_Z):
                            Ar[v*N_Z+c] = Qr[v*N_Z+c]*w
                Du = delta[p, u]
                for r in range(N_Z):
                    Ar = A[u*N_Z+r]
                    for c in range(N_Z):
                        Ar[u*N_Z+c] += Du[r][c]*D2*cden
            # A = DEN * Q_p exactly; certify A >= 0 keeping the margin shift = (shn/shd) * DEN
            shift = shn*DEN//shd
            slack = psd_certify(A, shift)
            least = slack if least is None else min(least, slack)
        with open(path, "rb") as fh:
            digest = hashlib.sha256(fh.read()).hexdigest()
        if mode == "flat":
            claim = "H_on_Z_ge="+fraction(mn, md)+"|every_periodic_torus_and_infinite_volume"
        else:
            claim = "Re(W_H_W^-1)_ge="+fraction(mn, md)+"|W=t^dist(.,y)|every_periodic_torus_every_y|weighted_inverse_le="+fraction(md, mn)
        emit("t="+fraction(tn, td)+"|patterns="+mode+"|m="+fraction(mn, md)+"|pieces_psd="+str(count)+"/"+str(count)
             + "|cholesky_shift="+fraction(shn, shd)+"|"+claim+"|data_sha256="+digest)
    emit("flat_only=YES|background=OPEN|D3_relative_floor=OPEN|continuum=OPEN")


if __name__ == "__main__":
    main()
