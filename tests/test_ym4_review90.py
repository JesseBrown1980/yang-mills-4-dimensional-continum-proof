#!/usr/bin/env python3
"""Reviews 89 and 90: replay and exact checks.

Review 90, PROOF CANDIDATE for the homogeneous SU(2) Wilson action, continuing Reviews 82, 85 and 88. Claim: on every periodic
cubic slice of even side >= 4, at fixed lattice spacing, the transfer matrix satisfies lambda_1 <= (835/1000) lambda_0 for
16/25 <= beta <= 13/20 and lambda_1 <= (91/100) lambda_0 for 13/20 <= beta <= 33/50.
Written proof: docs/certificate-atlas/NOTE-YM4-BOX-R90-20261223.md. The checked homogeneous endpoint stays at beta <= 17/50.

Review 89, CONDITIONAL: if one box of fixed physical size keeps its box number at most 1/25 at all small spacings, every continuum
limit has a unique vacuum and a mass gap. The hypothesis is OPEN. Written proof: NOTE-YM4-BRIDGE-R89-20261223.md.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe main b84a664fce326675b755efefd8dde88b3e03d368 (PR #33), where the
expected outputs were frozen before the import (post-exploration replication). Programs and receipts are byte-identical.

This test, integers only and importing none of the programs:
  1. pins and replays the four programs (normal and -O) against their receipts;
  2. reads the 8 cells back from the receipt, checks the cover of [16/25, 33/50] and compares the largest values with
     1 + x + x^2/2 at x = 359/10000 and 408/10000, a lower bound of exp(x);
  3. checks Lemma C exactly in Z2 gauge theory on the 4x2x2 lattice, for all eight centre twists;
  4. checks the trace estimates of Review 89 on 2000 integer examples, and its starting radius against the series of exp(1/25);
  5. rejects a changed receipt byte, a changed pin and eight changes to the programs.
"""
import hashlib
import itertools
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review90"
BRIDGE = ROOT / "tests" / "review89"
BASE = (ROOT / "tests" / "review82", ROOT / "tests" / "review85", ROOT / "tests" / "review88")
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "b84a664fce326675b755efefd8dde88b3e03d368"
PROGRAMS = {
    BRIDGE / "bridge89.py": "468842f7301f33f2b931fda90d8bcf673ae4d4d39339fcb8c5a293598d888b5a",
    BOX / "reach90.py": "57f6eb8f49b3a84a1cc3bc57b2069fcc1cf6097bd5ee6d2f920d18a052f311d0",
    BOX / "recon90.py": "9ecc1919db91fba8056ab51ab64af95808df9d30067e3a607b05064b826f5f90",
    BOX / "surfaces90.py": "55409c25a31e8bfb79f50fb0d6e1ff42a8eb5ccb08fefe6a400d6aad8c9e2a1c",
    BASE[0] / "half82.py": "a487957cca42aa8bb0f0b5d76fde75334ae8ac0545efda978517c274cedc09e2",
    BASE[0] / "recon82.py": "20efc4bfa11f2057921325d0987feecc7072582503fd571717e2b90fbe5beef9",
    BASE[1] / "reach85.py": "f61b9f38043b439d25d8025e8aacad98575550fe23e8f0d5de994db9f8bc595f",
    BASE[1] / "recon85.py": "d84f7d3e59dd073d2b4e6ece016404594d634454137692ae36438c9a346b01db",
    BASE[2] / "reach88.py": "dab2c1e53032ea21b03afc303b227e533c31a907b126c05932ece7de43eeda29",
    BASE[2] / "recon88.py": "b9ddd02fa96ce7a9a10468c6107a25159fa3f5e71f84be2a096a3b40e13d141d",
}
RECEIPTS = {
    BRIDGE / "bridge89.py": (ATLAS / "EXPECTED-YM4-R89-BRIDGE-20261223.hbp", "451f2d82562026e8549d03c04d59f6050d7c821a01ed05431db171b39644ebcd"),
    BOX / "reach90.py": (ATLAS / "EXPECTED-YM4-R90-REACH-20261223.hbp", "4ed1a9dd496332025e3cc7cb936559a3f5e80f329601d4213326b3fd33e044d0"),
    BOX / "recon90.py": (ATLAS / "EXPECTED-YM4-R90-RECON-20261223.hbp", "869e4440523bb253e5b139c909cc563773442ec5b8911004dc78ffe429cce935"),
    BOX / "surfaces90.py": (ATLAS / "EXPECTED-YM4-R90-SURFACES-20261223.hbp", "4ef6cbfad6d4322e1d5b58950365ec910624927fb084008eca0640839e9f6e5d"),
}
LAUNCH = "import runpy, sys; sys.path[:0] = sys.argv[2:]; runpy.run_path(sys.argv[1], run_name='__main__')"


def need(ok, label):
    if not ok:
        raise ValueError(label)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def run(script, optimize=False):
    """the box programs import those of Reviews 82, 85 and 88"""
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + ["-c", LAUNCH, str(script)] + [str(b) for b in BASE]
    out = subprocess.run(cmd, capture_output=True, timeout=900)
    return out.returncode, out.stdout, out.stderr


def power(x, n):
    out = 1
    for _ in range(n):
        out *= x
    return out


# ---- Z2 gauge theory on the periodic 4x2x2 lattice, plaquette weight q + p*sigma. States of the 2x2 slice are its closed chains (32); a matrix
# element <s|F2|t> depends on s xor t, a link carries p or q. Traces of four steps are exact integers over q^48. ----
D = power(10, 40)
WEIGHTS = ((1, 20), (4, 25), (1, 4))
SITES = tuple(itertools.product((0, 1), repeat=2))
LINKS = tuple((x, k) for x in SITES for k in range(2))
BIT = {link: 1 << i for i, link in enumerate(LINKS)}


def up(a, b):
    return -(-a // b)


def times(*v):
    out = D
    for x in v:
        out = up(out * x, D)
    return out


def root(x):
    lo, hi = 0, 1 << (x.bit_length() // 2 + 70)
    while hi - lo > 1:
        c = (lo + hi) // 2
        lo, hi = (lo, c) if c * c >= x * D else (c, hi)
    return hi


def step(x, k):
    return tuple(v ^ (i == k) for i, v in enumerate(x))


FACES = [BIT[x, 0] | BIT[step(x, 0), 1] | BIT[step(x, 1), 0] | BIT[x, 1] for x in SITES]
WINDING = [BIT[x, k] | BIT[step(x, k), k] for k in range(2) for x in SITES if x[k] == 0]


def closed(masks):
    out = {0}
    for m in masks:
        if m not in out:
            out |= {c ^ m for c in out}
    return sorted(out)


CHAINS = closed(FACES + WINDING)
CHARGE = {c: tuple(sum(1 for x in SITES if x[k] == 0 and c & BIT[x, k]) % 2 for k in range(2)) for c in CHAINS}
SIZE = {c: bin(c).count("1") for c in CHAINS}


def product(a, b):
    return {(i, j): sum(a[i, k] * b[k, j] for k in CHAINS) for i in CHAINS for j in CHAINS}


def slice_weight(p, q, sign):
    """chain -> coefficient of the slice weight over q^4; `sign` is the centre twist of the slice plane, carried by the first plaquette"""
    out = {0: 1}
    for i, m in enumerate(FACES):
        new = {}
        for c, v in out.items():
            new[c] = new.get(c, 0) + q * v
            new[c ^ m] = new.get(c ^ m, 0) + (sign if i == 0 else 1) * p * v
        out = new
    return {c: out.get(c, 0) for c in CHAINS}


def insertions(p, q):
    """exact |E F chi(p)| for all eight twists, every short plaquette of one layer and every plaquette over one time step, against the bounds"""
    t = up(p * D, q)
    low = p * D // q
    e1 = times(t, t, t, t)
    square = up((power(q * q + p * p, 4) + power(2 * p * q, 4)) * D, power(q, 8))
    k = sum(up(power(p, SIZE[c]) * D, power(q, SIZE[c])) for c in CHAINS if c)
    t2 = times(t, t)
    mu, mu_low, nu = D + e1, D - e1, t + times(t, t2)
    c = root(times(t2, t2, square - mu_low * mu_low // D))
    d = root(times(t2, t2, square))
    e = root(times(t2, k, square))
    f = ((mu, c), (c, e))
    g = ((nu, d), (d, e))
    other = sum(times(g[w][x], f[x][y], f[y][z], f[z][w]) for w, x, y, z in itertools.product((0, 1), repeat=4) if w or x or y or z)
    main = low - times(t, t2)
    for _ in range(3):
        main = main * mu_low // D
    long = low
    for _ in range(4):
        long = long * mu_low // D
    bounds = {"short": main - other, "long": long - times(t, k, square, e, e)}
    count = below = untwisted = 0
    total = {}
    for sign in (1, -1):
        w = slice_weight(p, q, sign)
        cost = {c: power(p, SIZE[c]) * power(q, 8 - SIZE[c]) for c in CHAINS}
        one = {(i, j): w[i ^ j] * cost[j] for i in CHAINS for j in CHAINS}
        two = product(one, one)
        three = product(two, one)
        for a, b in itertools.product((1, -1), repeat=2):
            turn = {c: (a if CHARGE[c][0] else 1) * (b if CHARGE[c][1] else 1) for c in CHAINS}
            total[sign, a, b] = sum(turn[i] * two[i, j] * two[j, i] for i in CHAINS for j in CHAINS)
            values = [("short", sum(w[i ^ j ^ m] * cost[j] * turn[j] * three[j, i] for i in CHAINS for j in CHAINS)) for m in FACES]
            # F K F K F K F without the last kernel, then the kernel with one more character on one link
            inner = {c: sum(three[c, j] * w[j ^ c] for j in CHAINS) for c in CHAINS}
            for l in BIT.values():
                values.append(("long", sum(turn[c] * inner[c] * power(p, bin(c ^ l).count("1")) * power(q, 8 - bin(c ^ l).count("1")) for c in CHAINS)))
            for kind, v in values:
                count += 1
                below += abs(v) * D < bounds[kind] * power(q, 48)
                untwisted += abs(v) * D < low * power(q, 48)
    # partition functions: the mean over the twists is the flux-free weight, the largest is the one without twist
    whole = power(q, 48)
    per = D + 4 * (low * low // D) * (low * low // D) // D * (low * low // D) // (D + e1)
    start = D
    for _ in range(4):
        start = start * per // D
    half = {}
    w = slice_weight(p, q, 1)
    for i in CHAINS:
        for j in CHAINS:
            half[CHARGE[i]] = half.get(CHARGE[i], 0) + w[i ^ j] * w[i ^ j] * power(p, SIZE[i] + SIZE[j]) * power(q, 16 - SIZE[i] - SIZE[j])
    cap = sum(v * v for v in half.values())
    return dict(count=count, below=below, untwisted=untwisted, mean=sum(total.values()) * D >= 8 * start * whole, largest=max(total.values()) <= cap)


# ---- trace estimates of the bridge theorem, on small integer examples ----

def trace_examples(cases):
    """T = diag(1, x_1/8, ...), A an integer matrix, torus of N steps. The three estimates of the proof as exact integer inequalities; returns the failures.
    Powers of T are kept as integers over 8^N."""
    state = 89
    bad = tested = 0

    def draw(n):
        nonlocal state
        state = (state * 1103515245 + 12345) % 2147483648
        return state // 65536 % n
    for _ in range(cases):
        dim = 3 + draw(3)
        mu = [8] + [1 + draw(7) for _ in range(dim - 1)]
        A = [[draw(19) - 9 for _ in range(dim)] for _ in range(dim)]
        n = 5 + draw(3)
        N, w, g = 2 * n, 1, 1
        j = 1 + draw(n - 2 * w - g - 1)
        M, p = N - 2 * w, n - 2 * w - j
        one = power(8, N)
        at = lambda i, k: power(mu[i], k)
        R = sum(at(i, N) for i in range(1, dim))                                               # over 8^N
        zero = sum(A[a][b] * A[a][b] * at(b, M) * 64 for a in range(dim) for b in range(dim))    # Z <theta A A>, over 8^N
        mean = sum(A[b][b] * at(b, N - w) * 8 for b in range(dim))
        C = [[sum(A[c][a] * at(c, j) * A[c][b] for c in range(dim)) for b in range(dim)] for a in range(dim)]                     # over 8^j
        four = sum(C[a][b] * C[a][b] * at(a, g) * at(b, 2 * p - g) for a in range(dim) for b in range(dim))                    # over 8^(2j+2p)
        last = sum(at(a, j) * at(b, M - j) * A[a][b] * A[a][b] for a in range(1, dim) for b in range(1, dim))                    # over 8^M
        top = max(mu[1:])
        first = sum(at(a, j) * A[a][0] * A[a][0] for a in range(1, dim))                                                         # over 8^j
        tests = ((A[0][0] * one - mean) * (A[0][0] * one - mean) <= R * zero,
                 last * last * power(8, 2 * N + 2 * j + 2 * p) <= R * four * power(8, N + 2 * M),
                 first * one <= power(top, j) * (zero - A[0][0] * A[0][0] * one))
        tested += 3
        bad += tests.count(False)
    return tested, bad


def main():
    need(sys.argv[1:] == [], "no arguments")
    for path, want in PROGRAMS.items():
        need(digest(path.read_bytes()) == want, "pin " + path.name)
    for path, want in RECEIPTS.values():
        need(digest(path.read_bytes()) == want, "pin " + path.name)
    print("R90_PINS|source=Metatagging-data-for-a-Quantum-universe@%s|programs=4|base_programs=6|receipts=4"
          "|programs_and_receipts_byte_identical_to_source=YES|json=0" % SOURCE_COMMIT[:12])

    for script, (path, _) in RECEIPTS.items():
        for optimize in (False, True):
            code, out, _ = run(script, optimize)
            need(code == 0 and out == path.read_bytes(), "replay %s optimize=%s" % (script.name, optimize))
    print("R90_REPLAY|outputs=8|modes=normal,optimized|receipts_byte_identical=YES|json=0")

    # ---- the box number
    lines = RECEIPTS[BOX / "reach90.py"][0].read_text().splitlines()
    cells = [x.split("|") for x in lines if x.startswith("CELL|")]
    ends = [[int(v.split("/")[0]) for v in c[1][len("beta=["):-1].split(",")] for c in cells]
    values = [int(c[7].split("<=")[1]) for c in cells]
    need(len(cells) == 8 and ends[0][0] * 25 == 16 * 3200 and ends[-1][1] * 50 == 33 * 3200, "cells")
    need(all(a[1] == b[0] for a, b in zip(ends, ends[1:])) and 2080 * 20 == 13 * 3200, "cover")
    top = []
    for number, low, high in ((359, 2048, 2080), (408, 2080, 2112)):
        top.append(max(v for v, e in zip(values, ends) if low <= e[0] and e[1] <= high))
        need(top[-1] * 200000000 <= 1000000 * (2 * number * 10000 + number * number), "exponential")
    other = RECEIPTS[BOX / "recon90.py"][0].read_text()
    second = [int(x.split("|")[0]) for x in other.split("largest_exp(e2)-1_1e9<=")[1:]]
    need(len(second) == 2 and "plaquettes=48|with_long_side=32|cubes=16|(4,4,2,2)|cubes=256|found_by=ENUMERATION" in other, "reconstruction")
    for number, value in zip((359, 408), second):
        need(value * 200000000 <= 1000000000 * (2 * number * 10000 + number * number), "exponential, reconstruction")
    print("R90_BOX|class=PROOF_CANDIDATE|action=HOMOGENEOUS_WILSON|beta=16/25..13/20:e(2)<=359/10000,13/20..33/50:e(2)<=408/10000"
          "|cells=8,10|largest_exp_minus_1_1e6=%d,%d|reconstruction_1e9=%d,%d|json=0" % (top[0], top[1], second[0], second[1]))

    # ---- Lemma C in an exact model
    tested = untwisted = 0
    for p, q in WEIGHTS:
        r = insertions(p, q)
        need(r["count"] == 96 and r["below"] == 0 and r["untwisted"] > 0 and r["mean"] and r["largest"], "lemma C")
        tested += r["count"]
        untwisted += r["untwisted"]
    print("R90_MODEL|model=Z2_GAUGE_4x2x2_EXACT|activities=1/20,4/25,1/4|twists=8|insertions=%d|violations=0"
          "|violations_without_twist_factors=%d|bounds_w_and_v=HOLD|json=0" % (tested, untwisted))

    lam = [x for x in lines if x.startswith("GAP|")]
    need(len(lam) == 2 and "lambda1/lambda0<=835/1000 on every cubic slice of side 2n, n>=2|single_steps_to_n=63" in lam[0]
         and "lambda1/lambda0<=91/100 on every cubic slice of side 2n, n>=2|single_steps_to_n=124" in lam[1], "gap lines")
    print("R90_GAP|beta<=13/20:lambda1/lambda0<=835/1000|beta<=33/50:lambda1/lambda0<=91/100|slices=CUBIC_EVEN_SIDE_GE_4"
          "|single_rounds_to=63,124|then=DOUBLINGS|spacing=FIXED|json=0")

    # ---- surfaces
    surfaces = RECEIPTS[BOX / "surfaces90.py"][0].read_text()
    need("c(6)=4|c(10)=60|c(12)=320|" in surfaces and "product=16*u^16|true=32*u^16|PRODUCT_RULE_FAILS" in surfaces, "surfaces")
    print("R90_SURFACES|closed_surfaces_through_a_plaquette=6:4,10:60,12:320|product_rule_without_common_plaquette=FAILS_FOR_SU2"
          "|outside_claim_0.79=NOT_SUPPORTED_AS_IT_STANDS|used_here=NO|json=0")

    # ---- the conditional bridge
    tested, bad = trace_examples(2000)
    need((tested, bad) == (6000, 0), "trace estimates")
    num, den = 0, 1
    for k in range(12, 0, -1):
        num, den = den + num, 25 * k * den
    whole = den + num                                                         # whole/den = sum of x^k/k! up to 12 at x = 1/25
    r, s, fine = 2042, 100000, power(10, 12)
    need((s + r) * (s + r) * den * fine > (s * s + r * r) * (whole * fine + den), "starting radius")
    bridge = RECEIPTS[BRIDGE / "bridge89.py"][0].read_text()
    need("HYPOTHESIS_AT_SMALL_SPACING=OPEN" in bridge and "claimed=1/5" in bridge, "bridge")
    print("R89_BRIDGE|class=CONDITIONAL|if=box_number_le_1/25_at_one_physical_size_l_for_all_small_spacings|then=unique_vacuum_and_gap_ge_1/(5l)"
          "|trace_inequalities=6000|violations=0|hypothesis=OPEN|json=0")

    # ---- controls
    rejected = 0
    raw = bytearray(RECEIPTS[BOX / "reach90.py"][0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPTS[BOX / "reach90.py"][1]
    rejected += digest((BOX / "reach90.py").read_bytes() + b" ") != PROGRAMS[BOX / "reach90.py"]
    changes = (
        (BOX / "reach90.py", "two = lo_free4(c1, lo, t.Flat(p, q, n), d1)", "two = old", b"ArithmeticError: cell"),
        (BOX / "reach90.py", "(408, 91, 100,", "(400, 91, 100,", b"ArithmeticError: cell"),
        (BOX / "reach90.py", "[2048, 2060,", "[2050, 2060,", b"ArithmeticError: cover"),
        (BOX / "reach90.py", "(408, 91, 100,", "(408, 87, 100,", b"ArithmeticError: rate at n = 99"),
        (BOX / "recon90.py", "(16, 32, 48, 16, 256)", "(32, 32, 64, 16, 256)", b"ArithmeticError: counts"),
        (BOX / "surfaces90.py", "haar = {2: 1, 4: 2}", "haar = {2: 1, 4: 1}", b"ArithmeticError: Haar integral"),
        (BRIDGE / "bridge89.py", "TAU, SEED = (29, 25), 2042", "TAU, SEED = (23, 20), 2042", b"ArithmeticError: tau"),
        (BRIDGE / "bridge89.py", "TAU, SEED = (29, 25), 2042", "TAU, SEED = (29, 25), 2041", b"ArithmeticError: seed"),
    )
    for path, before, after, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            source = path.read_text()
            need(source.count(before) == 1, "mutation anchor")
            Path(tmp, path.name).write_text(source.replace(before, after))
            code, _, err = run(Path(tmp, path.name), True)
            rejected += code != 0 and err.strip().endswith(reason)
    need(rejected == 10, "tamper controls")
    print("R90_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|old_torus_bound=REJECTED|smaller_box_number=REJECTED|missing_start=REJECTED"
          "|rate_87/100=REJECTED|wrong_plaquette_count=REJECTED|wrong_haar_integral=REJECTED|smaller_tau=REJECTED|smaller_radius=REJECTED"
          "|rejected=10/10|json=0")
    print("R90_SCOPE|checked_endpoint=17/50_UNCHANGED|class=PROOF_CANDIDATE|builds_on=REVIEW82,REVIEW85,REVIEW88"
          "|review89=CONDITIONAL|analysis=WRITTEN_PROOF_SELF_CHECKED_BY_ITS_AI_AUTHOR|second_reviewer=NONE|owner_read=NOT_RECORDED"
          "|external_review=NONE|other_boundary_conditions=NOT_CLAIMED|homogeneous_5/2=OPEN|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
