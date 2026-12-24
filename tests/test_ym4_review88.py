#!/usr/bin/env python3
"""Review 88: replay and exact checks. PROOF CANDIDATE for the homogeneous SU(2) Wilson action, continuing Reviews 82 and 85.

Claim: on every periodic cubic slice of even side >= 4, at fixed lattice spacing, the transfer matrix satisfies
lambda_1 <= (835/1000) lambda_0 for 14/25 <= beta <= 16/25 and lambda_1 <= (91/100) lambda_0 for 16/25 <= beta <= 13/20.
Written proof: docs/certificate-atlas/NOTE-YM4-BOX-R88-20261223.md. The checked homogeneous endpoint stays at
beta <= 17/50 (YM4-STRONG-R72).

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe main f14c21408f7d9b3179e65aa80c999d4e17841b5f
(PR #32), where the expected outputs were frozen before the import (post-exploration replication). Both receipts
are byte-identical to that source. recon88.py is byte-identical too; in reach88.py two comments are worded
differently, because the no-floating-point gate reads a colon and an f inside braces as a number format.
The programs use the Review 82 and Review 85 programs under tests/review82/ and tests/review85/.

This test, integers only and importing none of the programs:
  1. pins and replays both programs (normal and -O) against their receipts;
  2. reads the 17 cells back from the receipt, checks the cover of [14/25, 13/20] and compares the largest values with
     1 + x + x^2/2 at x = 359/10000 and 408/10000, a lower bound of exp(x);
  3. checks both new lemmas exactly in Z2 gauge theory on the 2x2x2 slice, where every matrix element is a finite
     integer sum: Lemma A for 3932 elements at each of three activities, Lemma B for every charge vector;
  4. rejects a changed receipt byte, a changed pin and eight changes to the programs.
"""
import hashlib
import itertools
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review88"
BASE = (ROOT / "tests" / "review82", ROOT / "tests" / "review85")
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "f14c21408f7d9b3179e65aa80c999d4e17841b5f"
PROGRAMS = {
    BOX / "reach88.py": "dab2c1e53032ea21b03afc303b227e533c31a907b126c05932ece7de43eeda29",
    BOX / "recon88.py": "b9ddd02fa96ce7a9a10468c6107a25159fa3f5e71f84be2a096a3b40e13d141d",
    BASE[0] / "half82.py": "a487957cca42aa8bb0f0b5d76fde75334ae8ac0545efda978517c274cedc09e2",
    BASE[0] / "recon82.py": "20efc4bfa11f2057921325d0987feecc7072582503fd571717e2b90fbe5beef9",
    BASE[1] / "reach85.py": "f61b9f38043b439d25d8025e8aacad98575550fe23e8f0d5de994db9f8bc595f",
    BASE[1] / "recon85.py": "d84f7d3e59dd073d2b4e6ece016404594d634454137692ae36438c9a346b01db",
}
RECEIPTS = {
    "reach88": (ATLAS / "EXPECTED-YM4-R88-REACH-20261223.hbp", "5a515e78f28c8cecabb89a5b0da131db1f01072549250a08c4bd066a579779a1"),
    "recon88": (ATLAS / "EXPECTED-YM4-R88-RECON-20261223.hbp", "4502ec4336774105f730ce14814f5b6d4d94156630dcef0835b9fa197e31b902"),
}
LAUNCH = "import runpy, sys; sys.path[:0] = sys.argv[2:]; runpy.run_path(sys.argv[1], run_name='__main__')"


def need(ok, label):
    if not ok:
        raise ValueError(label)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def run(script, optimize=False):
    """the programs import the Review 82 and Review 85 programs"""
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
KINKS = sorted(c for c in LOW if parity(c) == (1, 0, 0))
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


def lemma_a(p, q):
    """<s|F|t> for the constant and the 42 neutral states of energy 4, and for 4 winding lines against lines and kinked loops, four twists"""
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

    lines = LINE[:4]
    pairs = [(s ^ u, sorted(set(FACTORS[s]) ^ set(FACTORS[u]))) for s, u in itertools.combinations(NEUTRAL, 2)]
    pairs += [(s ^ u, [s, u] if s != u else []) for s in lines for u in lines]
    rows = [(r, bound(f), bound(f, False)) for r, f in pairs]
    # a line and a kinked loop of the same plane differ by one plaquette; otherwise they lie on different slices, charged
    same = times(t[1] + t[3], D + t[4]) + times(norm, 2 * t[4] + times(t[2], k))
    other = times(norm, 2 * t[2] + times(t[2], k))
    for s in lines:
        for u in KINKS:
            v = same if s ^ u in PLAQ else other
            rows.append((s ^ u, v, v))
    count = above = only_main = 0
    for twist in (0, 1, 3, 7):
        exact = means(p, q, PLAQ, twist)
        for r, full, main in rows:
            e = abs(exact[r]) * D
            count += 1
            above += e > full * power(q, 24)
            only_main += e > main * power(q, 24) + power(10, 10)
    return count, above, only_main


def cube_root(x):
    lo, hi = 0, 1 << (x.bit_length() + 1)
    while hi - lo > 1:
        c = (lo + hi) // 2
        lo, hi = (lo, c) if c * c * c >= x * D * D else (c, hi)
    return hi


def lemma_b(p, q):
    """diagonal kernel: neutral part, largest charged part, bound of one sector, bound of all sectors"""
    part = {}
    for c in CHAINS:
        e = bin(c).count("1")
        part[parity(c)] = part.get(parity(c), 0) + up(power(p, e) * D, power(q, e))
    # cosh(2 beta m) with exp(2 beta) = (q+p)/(q-p); the mean over sums of j signs of its cube
    a, b = q + p, q - p
    cosh = [up((power(a, 2 * m) + power(b, 2 * m)) * D, 2 * power(a * b, m)) for m in range(4)]
    cube = [times(times(x, x), x) for x in cosh]
    h = [D, cube[1], up(cube[2] + D, 2), up(cube[3] + 3 * cube[1], 4)]
    h = [times(x, cube_root(x)) for x in h]
    scale, one = power(q * q - p * p, 12), power(q, 24)
    return (part[0, 0, 0], max(v for c, v in part.items() if any(c)), up((h[3] + 3 * h[2] + 3 * h[1] + h[0]) * scale, 8 * one), up(h[3] * scale, one))


def main():
    need(sys.argv[1:] == [], "no arguments")
    for path, want in PROGRAMS.items():
        need(digest(path.read_bytes()) == want, "pin " + path.name)
    for path, want in RECEIPTS.values():
        need(digest(path.read_bytes()) == want, "pin " + path.name)
    print("R88_PINS|source=Metatagging-data-for-a-Quantum-universe@%s|programs=2|base_programs=4|receipts=2"
          "|receipts_byte_identical_to_source=YES|program_change=TWO_COMMENTS_ONLY|json=0" % SOURCE_COMMIT[:12])

    for key, (path, _) in RECEIPTS.items():
        for optimize in (False, True):
            code, out, _ = run(Path(BOX, key + ".py"), optimize)
            need(code == 0 and out == path.read_bytes(), "replay %s optimize=%s" % (key, optimize))
    print("R88_REPLAY|outputs=4|modes=normal,optimized|receipts_byte_identical=YES|json=0")

    # ---- the box number
    lines = RECEIPTS["reach88"][0].read_text().splitlines()
    cells = [x.split("|") for x in lines if x.startswith("CELL|")]
    ends = [[int(v.split("/")[0]) for v in c[1][len("beta=["):-1].split(",")] for c in cells]
    values = [int(c[9].split("<=")[1]) for c in cells]
    need(len(cells) == 17 and ends[0][0] * 25 == 14 * 3200 and ends[-1][1] * 20 == 13 * 3200, "cells")
    need(all(a[1] == b[0] for a, b in zip(ends, ends[1:])) and 2048 * 25 == 16 * 3200, "cover")
    top = []
    for number, low, high in ((359, 1792, 2048), (408, 2048, 2080)):
        top.append(max(v for v, e in zip(values, ends) if low <= e[0] and e[1] <= high))
        need(top[-1] * 200000000 <= 1000000 * (2 * number * 10000 + number * number), "exponential")
    other = RECEIPTS["recon88"][0].read_text()
    second = [int(x.split("|")[0]) for x in other.split("largest_exp(e2)-1_1e9<=")[1:]]
    for number, value in zip((359, 408), second):
        need(value * 200000000 <= 1000000000 * (2 * number * 10000 + number * number), "exponential, reconstruction")
    need("neutral=54|lines_per_direction=4|kinked_loops_per_direction=16|found_by=ENUMERATION" in other and len(second) == 2, "states")
    print("R88_BOX|class=PROOF_CANDIDATE|action=HOMOGENEOUS_WILSON|beta=14/25..16/25:e(2)<=359/10000,16/25..13/20:e(2)<=408/10000"
          "|cells=17,18|largest_exp_minus_1_1e6=%d,%d|reconstruction_1e9=%d,%d|json=0" % (top[0], top[1], second[0], second[1]))

    # ---- both lemmas in an exact model
    tested = broken = 0
    for p, q in WEIGHTS:
        elements, above, only_main = lemma_a(p, q)
        need(elements == 3932 and above == 0 and only_main > 0, "lemma A")
        tested += elements
        broken += only_main
        neutral, charged, bound, whole = lemma_b(p, q)
        need(neutral <= bound and charged <= bound and bound < whole, "lemma B")
    print("R88_MODEL|model=Z2_GAUGE_SLICE_2x2x2_EXACT|activities=1/20,4/25,1/4|lemma_A_elements=%d|violations=0"
          "|violations_without_remainder=%d|lemma_B_charges=8|violations=0|json=0" % (tested, broken))

    lam = [x for x in lines if x.startswith("GAP|")]
    need(len(lam) == 2 and "lambda1/lambda0<=835/1000 on every cubic slice of side 2n, n>=2|single_steps_to_n=63" in lam[0]
         and "lambda1/lambda0<=91/100 on every cubic slice of side 2n, n>=2|single_steps_to_n=124" in lam[1], "gap lines")
    print("R88_GAP|beta<=16/25:lambda1/lambda0<=835/1000|beta<=13/20:lambda1/lambda0<=91/100|slices=CUBIC_EVEN_SIDE_GE_4"
          "|single_rounds_to=63,124|then=DOUBLINGS|spacing=FIXED|json=0")

    # ---- controls
    rejected = 0
    raw = bytearray(RECEIPTS["reach88"][0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPTS["reach88"][1]
    want = PROGRAMS[BOX / "reach88.py"]
    rejected += digest((BOX / "reach88.py").read_bytes() + b" ") != want
    changes = (
        ("reach88.py", "(408, 91, 100,", "(407, 91, 100,", b"ArithmeticError: cell"),
        ("reach88.py", "(408, 91, 100,", "(408, 87, 100,", b"ArithmeticError: rate at n = 99"),
        ("reach88.py", "[1792, 1870,", "[1800, 1870,", b"ArithmeticError: cover"),
        ("reach88.py", "min(mul(u8, low), 492*mul(u8, m))", "492*mul(u8, m)", b"ArithmeticError: cell"),
        ("reach88.py", "k0, ke = min(full, free-S), min(full, free)", "k0, ke = full, full", b"ArithmeticError: cell"),
        ("reach88.py", "2*mul(u6, lk)", "32*mul(u6, m)", b"ArithmeticError: cell"),
        ("reach88.py", "min(mul(self.u2, self.k, norm), mul(self.u4+2*self.u6, root_up(mul(*low)))+mul(self.u4, self.k, norm))",
         "mul(self.u2, self.k, norm)", b"ArithmeticError: cell"),
        ("recon88.py", "[True, 54, 16]", "[True, 54, 15]", b"ArithmeticError: states"),
    )
    for name, before, after, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            source = (BOX / name).read_text()
            need(source.count(before) == 1, "mutation anchor")
            Path(tmp, name).write_text(source.replace(before, after))
            code, _, err = run(Path(tmp, name), True)
            rejected += code != 0 and err.strip().endswith(reason)
    need(rejected == 10, "tamper controls")
    print("R88_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|smaller_box_number=REJECTED|rate_87/100=REJECTED"
          "|missing_start=REJECTED|old_block_bound=REJECTED|kernel_all_charges=REJECTED|kinked_by_supremum=REJECTED"
          "|coarse_remainder=REJECTED|missing_state=REJECTED|rejected=10/10|json=0")
    print("R88_SCOPE|checked_endpoint=17/50_UNCHANGED|class=PROOF_CANDIDATE|builds_on=REVIEW82,REVIEW85"
          "|analysis=WRITTEN_PROOF_SELF_CHECKED_BY_ITS_AI_AUTHOR|second_reviewer=NONE|owner_read=NOT_RECORDED"
          "|external_review=NONE|other_boundary_conditions=NOT_CLAIMED|homogeneous_5/2=OPEN|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
