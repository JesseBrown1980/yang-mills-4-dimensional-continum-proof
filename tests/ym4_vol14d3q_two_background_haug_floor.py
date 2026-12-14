#!/usr/bin/env python3
"""VOL14-D3Q: one integer correction rule, two non-Abelian backgrounds.  The weighted square floor of H_aug at both
review 46 minimizers, gopt_v4 and nl_covrand7, each on its 6^4 torus (coarse torus 2^4, 16 blocks), with ONE set of
correction data.

Statement checked, for each of the two rational SU(2) fields (stereographic links, D = 2^40, exactly unitary), t = 21/20,
m = 1/300 and every centre y of the coarse torus:
    Re(W H W^-1) - m I >= 0 on Z,   W = t^dist(., y),
with H the augmented Hessian in D3K's transported block coordinates and I the identity of Z, exactly as in VOL14-D3P.
So ||W H^-1 W^-1|| <= 300 on Z at both fields.

Everything but the inputs is VOL14-D3P's checker (ym4_vol14d3p_nonabelian_haug_floor): square split with exact
gradient-attributed shares, the face checks (six-share sums against the independently assembled multiplier, face rows
disjoint from other faces' crossing links, columns tangent to all four faces), the share-driven corrections with exact
remainders, rounding to 2^Q with row radii, and the integer Rust certifier ym4_vol14d3p_cholesky.rs.  The difference is the
data: one rule fitted to all 32 blocks of both fields (review 49), used unchanged at both.  Self-test (cell 0): at the flat
field the square form of plane (0, 1) equals the Gram of D2S's integer plaquette rows, colour by colour.
Nothing here uses floating point.
usage: python3 ym4_vol14d3q_two_background_haug_floor.py <cholesky binary> [cell] [cells]"""
import gzip
import sys
from hashlib import sha256
from pathlib import Path
import ym4_vol14d2s_signed_square_floor as SQ
import ym4_vol14d3l_covariant_locality as L
import ym4_vol14d3p_exact as X
import ym4_vol14d3p_nonabelian_haug_floor as P

FIELDS = (
    ("gopt_v4", "FIXTURE-YM4-VOL14D3P-GOPT-V4-RATIONAL-20261208.txt",
     "1ec8f616970c5637f16c4942812c3c7dc47b4ce2af9a3686e8edf13d5ebfaf80"),
    ("nl_covrand7", "FIXTURE-YM4-VOL14D3Q-NL-COVRAND7-RATIONAL-20261211.txt", "4f5fce7f9d5fa471f32cef0ee3f580a615eed21332e69fd0e4953d483d291659"),
)
DATA = "DATA-YM4-VOL14D3Q-RULE-T21-20-20261211.txt.gz"
DATA_SHA = "30e2066b2329cf7d6fb8a04fef7ffe7a57dc0c13fb32d33560c09aaf0a2278f0"
NZ = P.NZ


def req(ok, what):
    if not ok:
        print("D3Q_FAIL|%s|json=0" % what, flush=True)
        sys.exit(1)


def read_field(path_, sha, name):
    raw = path_.read_bytes()
    req(sha256(raw).hexdigest() == sha, "field_source")
    lines = raw.decode().split("\n")
    head = lines[0].split("|")
    req(head[0] == "YM4_VOL14D3P_FIELD" and "name=" + name in head and "D=2^40" in head and "side=6" in head
        and "links=5184" in head, "field_header")
    rows = [ln for ln in lines[1:] if ln]
    req(len(rows) == 5184, "field_rows")
    nv = []
    for li, ln in enumerate(rows):
        t = ln.split()
        req(len(t) == 4 and int(t[0]) == li, "field_row")
        nv.append((int(t[1]), int(t[2]), int(t[3])))
    return nv


def read_rule(path_, G):
    """VOL14-D3P's rule format (integer basis, scale 2^30, remainders formed here) under its own pinned digest."""
    raw = path_.read_bytes()
    req(sha256(raw).hexdigest() == DATA_SHA, "data_source")
    with gzip.open(path_, "rt") as fh:
        head = fh.readline().strip().split("|")
        body = fh.read().split("\n")
    req(head[0] == "YM4_VOL14D3Q_RULE", "data_header")
    meta = dict(f.split("=", 1) for f in head[1:])
    req(meta.get("t") == "21/20" and meta.get("m") == "1/300" and meta.get("scale") == "2^30" and meta.get("sref") == "3/10"
        and meta.get("basis") == "D2S" and meta.get("nz") == "240" and meta.get("fields") == "gopt_v4,nl_covrand7", "data_meta")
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
        A[s] = P.tri(take(sym), NZ, False)
        tot = [a + b for a, b in zip(tot, A[s])]
    A[23] = [-mn * sc * g - t for g, t in zip(G, tot)]
    grouped = {}
    for name in ("B", "El"):
        M = [None] * 24
        for mu in range(4):
            g = P.EGROUP[mu]
            tot = [0] * full
            for s in g[:5]:
                M[s] = take(full)
                tot = [a + b for a, b in zip(tot, M[s])]
            M[g[5]] = [-t for t in tot]
        grouped[name] = M
    Ed = [take(full) for s in range(24)]
    Cd = [[P.tri(take(anti), NZ, True) for r in range(2)] for s in range(24)]
    Cl = [[None, None] for s in range(24)]
    for mu in range(4):
        g = P.EGROUP[mu]
        for r in range(2):
            tot = [0] * full
            for s in g[:5]:
                Cl[s][r] = P.tri(take(anti), NZ, True)
                tot = [a + b for a, b in zip(tot, Cl[s][r])]
            Cl[g[5]][r] = [-t for t in tot]
    req(pos[0] == len(body), "data_trailing")
    return dict(A=A, B=grouped["B"], El=grouped["El"], Ed=Ed, Cd=Cd, Cl=Cl, dden=md * sc), sha256(raw).hexdigest()


def flat_selftest(geo):
    """VOL14-D3P's flat-field test: the square form (plane (0, 1), block 0) equals D2S's plaquette Gram, colour by colour."""
    qf = lambda li: X.QONE
    sh = P.Shares(qf, geo)
    sq, F, G, Gr = P.square_form(qf, geo, (0, 0, 0, 0), 0, sh)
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
    print("D3Q_FLAT_SELFTEST|block=0,0,0,0|plane=0,1|columns=2880|square_form_equals_D2S_plaquette_gram_per_colour=PASS|json=0",
          flush=True)


def main():
    here = Path(__file__).resolve().parent
    binary = sys.argv[1]
    cell = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    cells = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    req(0 <= cell < cells <= 32, "cell")
    atlas = here.parent / "docs/certificate-atlas"
    cols = SQ.z_basis()
    geo = dict(LINKS=L.LINKS, cols=cols, LOC=X.LOC, path_of=X.path_of, sidx=X.sidx, unit=X.unit, side=X.SIDE, Mc=X.MC,
               planes=X.PLANES)
    Gint = [sum(ci.get(k, 0) * v for k, v in cj.items()) for ci in cols for cj in cols]
    rule, dsha = read_rule(atlas / DATA, Gint)
    tn, td = 21, 20
    cn_cd = {0: (1, 1), 1: (tn * tn + td * td, 2 * tn * td), 2: (tn ** 4 + td ** 4, 2 * tn * tn * td * td)}
    if cell == 0:
        flat_selftest(geo)
    units = [(f, base) for f in range(len(FIELDS)) for base in range(16)]
    fsha = []
    for fi, (name, fname, sha) in enumerate(FIELDS):
        fsha.append(sha)
        mine = [base for (f, base) in units[cell::cells] if f == fi]
        if not mine:
            continue
        nv = read_field(atlas / fname, sha, name)
        cache = {}

        def qf(li, nv=nv, cache=cache):
            if li not in cache:
                cache[li] = X.qrat(nv[li])
            return cache[li]

        sh = P.Shares(qf, geo)
        for base in mine:
            X0c = X.COARSE[base]
            uses = {}
            for pi in range(6):
                sq, F = sh.square(X0c, pi)
                for (fu, mu, cl, rows, LRi, Bq, nV) in F:
                    uses[sq.Xc[fu], mu] = uses.get((sq.Xc[fu], mu), 0) + 1
            hcache = {}
            for pi in range(6):
                sq, F = sh.square(X0c, pi)
                own, six, lam = [], [], []
                for k, (u, w, ax) in enumerate(P.EDGES):
                    mu = X.PLANES[pi][ax]
                    sx = sh.six(sq.Xc[u], mu)
                    req(sum(1 for s_, v in sx if s_ == pi * 4 + k) == 1, "own_slot")
                    lk = [P.ball_sum([v[e] for s_, v in sx]) for e in range(3)]
                    tot = P.face_total(qf, geo, F[P.FACE_OF_EDGE[k]])
                    req(all(abs(lk[e][0] - tot[e][0]) <= lk[e][1] + tot[e][1] for e in range(3)),
                        "six_shares_sum_to_face_multiplier")
                    own.append(sh.share(X0c, pi, k))
                    six.append(sx)
                    lam.append(lk)
                O, D, den = P.corrections(rule, pi, own, six, lam)
                sq, F, G, Gr = P.square_form(qf, geo, X0c, pi, sh, hcache, uses)
                for sg in P.PATTERNS:
                    blob, ck = P.piece_chq(G, Gr, O, D, den, pi, sg, cn_cd)
                    bits = P.certify(binary, blob, ck)
                    print("D3Q_PIECE|field=%s|block=%s|plane=%d,%d|pattern=%d,%d|n=2880|chq_sha256=%s|least_slack_bits=%d|json=0"
                          % (name, ",".join(map(str, X0c)), X.PLANES[pi][0], X.PLANES[pi][1], sg[0], sg[1],
                             sha256(blob).hexdigest(), bits), flush=True)
                print("D3Q_SQUARE|field=%s|block=%s|plane=%d,%d|faces=4|six_share_sums=PASS|json=0"
                      % (name, ",".join(map(str, X0c)), X.PLANES[pi][0], X.PLANES[pi][1]), flush=True)
                del G, Gr, O, D
    print("D3Q_CELL|cell=%d|cells=%d|t=21/20|m=1/300|patterns=5|cholesky_shift=2^-%d|fields=gopt_v4,nl_covrand7"
          "|field_sha256=%s|data_sha256=%s|json=0" % (cell, cells, P.SHIFT_BITS, ",".join(fsha), dsha), flush=True)


if __name__ == "__main__":
    main()
