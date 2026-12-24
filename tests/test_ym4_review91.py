#!/usr/bin/env python3
"""Review 91: replay and exact checks. PROOF CANDIDATE for the homogeneous SU(2) Wilson action, continuing Reviews 82, 85, 88 and 90.

Claim: on every periodic cubic slice of even side >= 4, at fixed lattice spacing, the transfer matrix satisfies
lambda_1 <= (835/1000) lambda_0 for 13/20 <= beta <= 27/40 and lambda_1 <= (91/100) lambda_0 for 27/40 <= beta <= 17/25.
Written proof: docs/certificate-atlas/NOTE-YM4-BOX-R91-20261224.md. The checked homogeneous endpoint stays at beta <= 17/50.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe main 59dfecbba8bab5eccd9362b66c87e01dd3982269 (PR #35), where the
expected outputs were frozen before the import (post-exploration replication). The receipts are byte-identical to that
source and so is recon91.py. In reach91.py one helper is defined in the file instead of being imported, as the integer gate asks.

This test, integers only and importing none of the programs:
  1. pins and replays both programs (normal and -O) against their receipts;
  2. reads the 15 cells back from the receipt, checks the cover of [13/20, 17/25] and compares the largest values with
     1 + x + x^2/2 at x = 359/10000 and 408/10000, a lower bound of exp(x);
  3. checks Lemma D and the bounds of its remainders exactly in Z2 gauge theory, at four levels and for all centre twists;
  4. rejects a changed receipt byte, a changed pin and six changes to the programs.
"""
import hashlib
import itertools
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review91"
BASE = (ROOT / "tests" / "review82", ROOT / "tests" / "review85", ROOT / "tests" / "review88", ROOT / "tests" / "review90")
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "59dfecbba8bab5eccd9362b66c87e01dd3982269"
PROGRAMS = {
    BOX / "reach91.py": "98d42b52b7f192f7c9e6dc67c2bb6b485108771a1c489d1b33ae1fbb8785103a",
    BOX / "recon91.py": "254a90925269c3a4c9698b98c7d98fcb109fb92f725c920dd7302103ed70a747",
    BASE[0] / "half82.py": "a487957cca42aa8bb0f0b5d76fde75334ae8ac0545efda978517c274cedc09e2",
    BASE[0] / "recon82.py": "20efc4bfa11f2057921325d0987feecc7072582503fd571717e2b90fbe5beef9",
    BASE[1] / "reach85.py": "f61b9f38043b439d25d8025e8aacad98575550fe23e8f0d5de994db9f8bc595f",
    BASE[1] / "recon85.py": "d84f7d3e59dd073d2b4e6ece016404594d634454137692ae36438c9a346b01db",
    BASE[2] / "reach88.py": "dab2c1e53032ea21b03afc303b227e533c31a907b126c05932ece7de43eeda29",
    BASE[2] / "recon88.py": "b9ddd02fa96ce7a9a10468c6107a25159fa3f5e71f84be2a096a3b40e13d141d",
    BASE[3] / "reach90.py": "57f6eb8f49b3a84a1cc3bc57b2069fcc1cf6097bd5ee6d2f920d18a052f311d0",
    BASE[3] / "recon90.py": "9ecc1919db91fba8056ab51ab64af95808df9d30067e3a607b05064b826f5f90",
}
RECEIPTS = {
    "reach91": (ATLAS / "EXPECTED-YM4-R91-REACH-20261224.hbp", "f14c77a5c04660892ab3a6d7f15545e2f2184516101c60a314b7297063bfb560"),
    "recon91": (ATLAS / "EXPECTED-YM4-R91-RECON-20261224.hbp", "0232f726fd123fc5f63c0b790abddd8ca6539331ae48c8217a0c025fe3af6487"),
}
LAUNCH = "import runpy, sys; sys.path[:0] = sys.argv[2:]; runpy.run_path(sys.argv[1], run_name='__main__')"


def need(ok, label):
    if not ok:
        raise ValueError(label)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def run(script, optimize=False):
    """the programs import those of Reviews 82, 85, 88 and 90"""
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + ["-c", LAUNCH, str(script)] + [str(b) for b in BASE]
    out = subprocess.run(cmd, capture_output=True, timeout=900)
    return out.returncode, out.stdout, out.stderr


def power(x, n):
    out = 1
    for _ in range(n):
        out *= x
    return out


# ---- Z2 gauge theory on the 2x2x2 slice, plaquette weight q + p*sigma: every matrix element is an exact integer over q^24 ----
D = power(10, 40)
WEIGHTS = ((1, 20), (4, 25), (1, 4))
SITES = tuple(itertools.product((0, 1), repeat=3))
LINKS = tuple((x, k) for x in SITES for k in range(3))
BIT = {link: 1 << i for i, link in enumerate(LINKS)}


def up(a, b):
    return -(-a // b)


def times(a, b):
    return up(a * b, D)


def step(x, k):
    return tuple(v ^ (i == k) for i, v in enumerate(x))


PLAQ = {}
for _x in SITES:
    for _a, _b in ((0, 1), (0, 2), (1, 2)):
        PLAQ[BIT[_x, _a] | BIT[step(_x, _a), _b] | BIT[step(_x, _b), _a] | BIT[_x, _b]] = (_a, _b, _x)
LINE = tuple(BIT[x, k] | BIT[step(x, k), k] for k in range(3) for x in SITES if x[k] == 0)


def parity(chain):
    """number of links crossing each direction, modulo 2"""
    return tuple(sum(1 for x in SITES if x[k] == 0 and chain & BIT[x, k]) % 2 for k in range(3))


def closed(masks):
    """all sums modulo 2 of the given chains"""
    out = {0}
    for m in masks:
        if m not in out:
            out |= {c ^ m for c in out}
    return out


CHAINS = closed(tuple(PLAQ) + LINE)
LOW = [c for c in CHAINS if bin(c).count("1") == 4]
NEUTRAL = [0] + sorted(c for c in LOW if parity(c) == (0, 0, 0))
FACTORS = {c: [c] if c in PLAQ else [m for m in LINE if m & c == m] for c in NEUTRAL}


def means(p, q, plaquettes, twist=0):
    """{chain: sum over plaquette sets with this boundary of sign p^area q^(n-area)}, exact"""
    table = {0: 1}
    for m in plaquettes:
        a, b, x = PLAQ[m]
        s = -p if twist >> (a + b - 1) & 1 and x[a] == x[b] == 0 else p
        new = {}
        for r, v in table.items():
            new[r] = new.get(r, 0) + q * v
            new[r ^ m] = new.get(r ^ m, 0) + s * v
        table = new
    return table


def element_bound(p, q):
    """Lemma A of Review 88 for a product of plaquettes and winding lines, as a function of the list of factors"""
    flat = {(d, h): means(p, q, [m for m, (a, b, x) in PLAQ.items() if 3 - a - b == d and x[d] == h]) for d in range(3) for h in (0, 1)}
    norm = up((power(q * q + p * p, 4) + power(2 * p * q, 4)) * D, power(q, 8))
    small = closed([m for m, (a, b, x) in PLAQ.items() if a + b == 1 and x[2] == 0] + [m for m in LINE if m & sum(BIT[x, k] for x in SITES if x[2] == 0 for k in (0, 1)) == m])
    k = sum(up(power(p, bin(c).count("1")) * D, power(q, bin(c).count("1"))) for c in small if c)
    t = [up(power(p, n) * D, power(q, n)) for n in range(8)]

    def bound(parts, rest=True):
        best = None
        for d in range(3):
            along = [m for m in parts if any(m & BIT[x, d] for x in SITES)]
            if len(along) > 1 or any(m not in PLAQ for m in along):
                continue
            half = [0, 0]
            for m in parts:
                if m not in along:
                    for (x, _), b in BIT.items():
                        half[x[d]] ^= m & b
            ch = [parity(h) for h in half]
            if ch[0] != ch[1]:
                return 0
            c = sum(ch[0])
            main = 0 if c else times(*(up(flat[d, h].get(half[h], 0) * D, power(q, 4)) for h in (0, 1)))
            if along:
                v = times(t[1], main) + rest * times(norm, (t[1] + t[3] if c == 1 else t[3] + t[5]) + times(t[1], k))
            elif c:
                v = rest * times(norm, 2 * t[2 if c == 1 else 4] + times(t[2], k))
            else:
                v = main + rest * times(norm, 2 * t[4] + min(times(t[2], k), 4 * (t[4] + 2 * t[6]) + times(t[4], k)))
            best = v if best is None else min(best, v)
        return best

    return bound


def lives(chain, j):
    """the chain uses no link that wraps around one of the directions 0..j-1"""
    return not any(chain & b for (x, k), b in BIT.items() if k < j and x[k] == 1)


def walsh(v):
    v = list(v)
    h = 1
    while h < len(v):
        for i in range(0, len(v), 2 * h):
            for k in range(i, i + h):
                v[k], v[k + h] = v[k] + v[k + h], v[k] - v[k + h]
        h *= 2
    return v


def peel(p, q):
    """2^4 torus with 0 to 4 open directions, exact. Level j: the slice with j open directions, all its centre twists.
    Returns for j = 0..3 the flux-free weight, the same with the time direction open, the mean of (E F)^2, each as (numerator, denominator),
    the remainder R_j over the first denominator, and whether R_j lies below the bound of Review 91."""
    out = []
    bound = element_bound(p, q)
    t = [up(power(p, n) * D, power(q, n)) for n in range(11)]
    for j in range(4):
        faces = [m for m in PLAQ if lives(m, j)]
        edges = sum(1 for (x, k) in BIT if not (k < j and x[k] == 1))
        pairs = [a ^ b for a, b in itertools.combinations(LINE, 2) if parity(a ^ b) == (0, 0, 0) and lives(a | b, j)]
        order = [0]
        for m in faces + pairs:
            if m not in order[:1] and m not in set(order):
                order += [c ^ m for c in order]
        place = {c: i for i, c in enumerate(order)}
        cost = [power(p, bin(c).count("1")) * power(q, edges - bin(c).count("1")) for c in order]
        both = [x // len(order) for x in walsh([x * x for x in walsh(cost)])]
        planes = [(a, b) for a, b in ((0, 1), (0, 2), (1, 2)) if a >= j]
        closed_time = open_time = square = twists = 0
        for r in range(len(planes) + 1):
            for chosen in itertools.combinations(planes, r):
                weight = means(p, q, faces, sum(1 << (a + b - 1) for a, b in chosen))
                closed_time += sum(v * v * both[place[c]] for c, v in weight.items())
                open_time += sum(v * v * cost[place[c]] for c, v in weight.items())
                square += weight.get(0, 0) * weight.get(0, 0)
                twists += 1
        n = len(faces)
        whole = twists * power(q, 2 * n + 2 * edges)
        rest = closed_time - 2 * open_time * power(q, edges) + square * power(q, 2 * edges)
        # the bound: pairs of states of energy 4 one by one, then everything with a state of energy >= 6
        states = [s for s in NEUTRAL if s and lives(s, j)]
        block = sum(times(v, v) for s in states for u in states for v in [bound(sorted(set(FACTORS[s]) ^ set(FACTORS[u])))])
        second = up(means(2 * p * q, p * p + q * q, faces).get(0, 0) * D, power(q, 2 * n))
        kernel = up((sum(cost) - cost[0]) * D, power(q, edges))
        tail = times(times(t[6], second), kernel)
        limit = times(t[8], block) + min(2 * tail, 2 * len(states) * times(t[10], second) + tail)
        out.append(dict(states=len(states), faces=n, closed=(closed_time, whole), open=(open_time, twists * power(q, 2 * n + edges)), square=(square, twists * power(q, 2 * n)),
                        rest=rest, below=0 <= rest * D <= limit * whole))
    return out


def same(a, b):
    return a[0] * b[1] == b[0] * a[1]


def main():
    need(sys.argv[1:] == [], "no arguments")
    for path, want in PROGRAMS.items():
        need(digest(path.read_bytes()) == want, "pin " + path.name)
    for path, want in RECEIPTS.values():
        need(digest(path.read_bytes()) == want, "pin " + path.name)
    print("R91_PINS|source=Metatagging-data-for-a-Quantum-universe@%s|programs=2|base_programs=8|receipts=2"
          "|receipts_byte_identical_to_source=YES|program_change=ONE_HELPER_NAME_ONLY|json=0" % SOURCE_COMMIT[:12])

    for key, (path, _) in RECEIPTS.items():
        for optimize in (False, True):
            code, out, _ = run(Path(BOX, key + ".py"), optimize)
            need(code == 0 and out == path.read_bytes(), "replay %s optimize=%s" % (key, optimize))
    print("R91_REPLAY|outputs=4|modes=normal,optimized|receipts_byte_identical=YES|json=0")

    # ---- the box number
    lines = RECEIPTS["reach91"][0].read_text().splitlines()
    cells = [x.split("|") for x in lines if x.startswith("CELL|")]
    ends = [[int(v.split("/")[0]) for v in c[1][len("beta=["):-1].split(",")] for c in cells]
    values = [int(c[6].split("<=")[1]) for c in cells]
    need(len(cells) == 15 and ends[0][0] * 20 == 13 * 6400 and ends[-1][1] * 25 == 17 * 6400, "cells")
    need(all(a[1] == b[0] for a, b in zip(ends, ends[1:])) and 4320 * 40 == 27 * 6400, "cover")
    top = []
    for number, low, high in ((359, 4160, 4320), (408, 4320, 4352)):
        top.append(max(v for v, e in zip(values, ends) if low <= e[0] and e[1] <= high))
        need(top[-1] * 200000000 <= 1000000 * (2 * number * 10000 + number * number), "exponential")
    other = RECEIPTS["recon91"][0].read_text()
    second = [int(x.split("|")[0]) for x in other.split("largest_exp(e2)-1_1e9<=")[1:]]
    need(len(second) == 2 and "states=54,36,20,6|plaquettes=24,16,10,6|links=24,20,16,12|sup=492,328,172,24|found_by=ENUMERATION" in other, "reconstruction")
    for number, value in zip((359, 408), second):
        need(value * 200000000 <= 1000000000 * (2 * number * 10000 + number * number), "exponential, reconstruction")
    print("R91_BOX|class=PROOF_CANDIDATE|action=HOMOGENEOUS_WILSON|beta=13/20..27/40:e(2)<=359/10000,27/40..17/25:e(2)<=408/10000"
          "|cells=15,15|largest_exp_minus_1_1e6=%d,%d|reconstruction_1e9=%d,%d|json=0" % (top[0], top[1], second[0], second[1]))

    # ---- Lemma D in an exact model
    for p, q in WEIGHTS:
        level = peel(p, q)
        need([(v["states"], v["faces"]) for v in level] == [(42, 24), (28, 16), (16, 10), (6, 6)], "slices")
        need(all(same(level[j]["open"], level[j + 1]["closed"]) for j in range(3)), "levels")
        need(not any(same(level[j]["open"], level[j]["closed"]) for j in range(4)), "levels differ")
        need(all(v["below"] and v["rest"] > 0 for v in level), "remainders")
    print("R91_MODEL|model=Z2_GAUGE_2x2x2x2_EXACT|activities=1/20,4/25,1/4|open_directions=0..4|level_identities=9_EXACT"
          "|remainders=12_POSITIVE_AND_BELOW_THEIR_BOUNDS|violations=0|json=0")

    lam = [x for x in lines if x.startswith("GAP|")]
    need(len(lam) == 2 and "lambda1/lambda0<=835/1000 on every cubic slice of side 2n, n>=2|single_steps_to_n=63" in lam[0]
         and "lambda1/lambda0<=91/100 on every cubic slice of side 2n, n>=2|single_steps_to_n=124" in lam[1], "gap lines")
    print("R91_GAP|beta<=27/40:lambda1/lambda0<=835/1000|beta<=17/25:lambda1/lambda0<=91/100|slices=CUBIC_EVEN_SIDE_GE_4"
          "|single_rounds_to=63,124|then=DOUBLINGS|spacing=FIXED|json=0")

    # ---- controls
    rejected = 0
    raw = bytearray(RECEIPTS["reach91"][0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPTS["reach91"][1]
    rejected += digest((BOX / "reach91.py").read_bytes() + b" ") != PROGRAMS[BOX / "reach91.py"]
    changes = (
        ("reach91.py", "up = r.upper((x,)+tuple(ys[1:]), one, two)", "up = r.upper(ys, one, two)", b"ArithmeticError: cell 4160"),
        ("reach91.py", "(408, 91, 100,", "(400, 91, 100,", b"ArithmeticError: cell 4320"),
        ("reach91.py", "[4160, 4178,", "[4162, 4178,", b"ArithmeticError: cover"),
        ("reach91.py", "(408, 91, 100,", "(408, 87, 100,", b"ArithmeticError: rate at n = 99"),
        ("reach91.py", "if d != normal)", "if d == normal)", b"ArithmeticError: states"),
        ("recon91.py", "for j, weight in enumerate((1, 2, 4, 8)):", "for j, weight in enumerate((8, 8, 8, 8)):", b"ArithmeticError: cell 5200"),
    )
    for name, before, after, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            source = (BOX / name).read_text()
            need(source.count(before) == 1, "mutation anchor")
            Path(tmp, name).write_text(source.replace(before, after))
            code, _, err = run(Path(tmp, name), True)
            rejected += code != 0 and err.strip().endswith(reason)
    need(rejected == 8, "tamper controls")
    print("R91_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|old_bound_of_x=REJECTED|smaller_box_number=REJECTED|missing_start=REJECTED"
          "|rate_87/100=REJECTED|wrong_open_plaquettes=REJECTED|wrong_level_weights=REJECTED|rejected=8/8|json=0")
    print("R91_SCOPE|checked_endpoint=17/50_UNCHANGED|class=PROOF_CANDIDATE|builds_on=REVIEW82,REVIEW85,REVIEW88,REVIEW90"
          "|analysis=WRITTEN_PROOF_SELF_CHECKED_BY_ITS_AI_AUTHOR|second_reviewer=NONE|owner_read=NOT_RECORDED|external_review=NONE"
          "|other_boundary_conditions=NOT_CLAIMED|homogeneous_5/2=OPEN|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
