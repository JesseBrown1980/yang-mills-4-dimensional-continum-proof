#!/usr/bin/env python3
"""Review 85: replay and independent checks. PROOF CANDIDATE for the homogeneous SU(2) Wilson action, continuing Review 82.

Claim: on every periodic cubic slice of even side >= 4, at fixed lattice spacing, the transfer matrix satisfies
lambda_1 <= (835/1000) lambda_0 for 1/2 <= beta <= 14/25 and lambda_1 <= (91/100) lambda_0 for 14/25 <= beta <= 57/100.
Written proof: docs/certificate-atlas/NOTE-YM4-BOX-R85-20261223.md. The checked homogeneous endpoint stays at
beta <= 17/50 (YM4-STRONG-R72).

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe main 5b3a080a45319c03999c75b39fa928c18cf34948
(PR #31), where the expected outputs were frozen before the import (post-exploration replication). Both receipts
are byte-identical to that source. The programs under tests/review85/ differ from it in form only, as the no-floating-point gate
requires: every power with a computed exponent is written ipow(x, n), which refuses a negative exponent; reach85.py
has its own copy of seed() with the box number as an argument, instead of storing it in the module half82; recon85.py
imports one function under another name.
They use the elementary series of the Review 82 programs under tests/review82/.

This test, integers only and importing none of the programs:
  1. pins and replays both programs (normal and -O) against their receipts;
  2. reads the 18 cells back from the receipt, checks the cover of [1/2, 57/100] and compares the largest values with
     1 + x + x^2/2 at x = 359/10000 and 408/10000, a lower bound of exp(x);
  3. checks the three new steps exactly in three-dimensional Z2 gauge theory, where every quantity is a finite integer
     sum: the lower bound of a long box from two free layers, the slab, and the improved flux-free weights together
     with the doubling step that subtracts them;
  4. rejects a changed receipt byte, a changed pin and eight changes to the programs.
"""
import hashlib
import subprocess
import sys
import tempfile
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review85"
BASE = ROOT / "tests" / "review82"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "5b3a080a45319c03999c75b39fa928c18cf34948"
PROGRAMS = {
    BOX / "reach85.py": "f61b9f38043b439d25d8025e8aacad98575550fe23e8f0d5de994db9f8bc595f",
    BOX / "recon85.py": "d84f7d3e59dd073d2b4e6ece016404594d634454137692ae36438c9a346b01db",
    BASE / "half82.py": "a487957cca42aa8bb0f0b5d76fde75334ae8ac0545efda978517c274cedc09e2",
    BASE / "recon82.py": "20efc4bfa11f2057921325d0987feecc7072582503fd571717e2b90fbe5beef9",
}
RECEIPTS = {
    "reach85": (ATLAS / "EXPECTED-YM4-R85-REACH-20261223.hbp", "253cfc954c517fb1b9fe4dfb18dd7f3c2da0c59212cce97f113b2f1fa7acbec8"),
    "recon85": (ATLAS / "EXPECTED-YM4-R85-RECON-20261223.hbp", "c413f6514ab84c960500cf9332add5318155908b455007e6ce8387fcc70aee00"),
}
LAUNCH = "import runpy, sys; sys.path[:0] = [sys.argv[2]]; runpy.run_path(sys.argv[1], run_name='__main__')"


def need(ok, label):
    if not ok:
        raise ValueError(label)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def run(script, optimize=False):
    """the programs import half82 or recon82 from tests/review82/"""
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + ["-c", LAUNCH, str(script), str(BASE)]
    out = subprocess.run(cmd, capture_output=True, timeout=900)
    return out.returncode, out.stdout, out.stderr


def power(x, n):
    out = 1
    for _ in range(n):
        out *= x
    return out


def surfaces(sides, flux, p, q):
    """3D Z2 gauge theory: sum over the closed surfaces of class `flux` of p^area q^(3V-area), counted as domain walls of
    Ising spins that are antiperiodic along k where flux[k] = 1."""
    a, b, t = sides
    n = a * b
    size = 1 << n

    def spin(s, x, y):
        return s >> ((x % a) * b + y % b) & 1

    layer = []
    for s in range(size):
        k = 0
        for x in range(a):
            for y in range(b):
                k += spin(s, x, y) ^ spin(s, x + 1, y) ^ (flux[0] and x == a - 1)
                k += spin(s, x, y) ^ spin(s, x, y + 1) ^ (flux[1] and y == b - 1)
        layer.append(power(p, k) * power(q, 2 * n - k))
    total = 0
    for start in range(size):
        row = [0] * size
        row[start] = 1
        for step in range(t):
            row = [d * v for d, v in zip(layer, row)]
            same, other = (p, q) if flux[2] and step == t - 1 else (q, p)
            for bit in range(n):
                m = 1 << bit
                row = [same * row[i] + other * row[i ^ m] for i in range(size)]
        total += row[start]
    need(total % 2 == 0, "global flip")
    return total // 2


def two_layers(a, b, p, q):
    """the same model on two layers of an a x b torus with free ends: weights (even, odd) of the flux through the layers,
    p^area q^(4ab-area). A closed surface is a set A of plaquettes in one layer, A or its complement in the other, and
    the vertical plaquettes over the boundary of A."""
    n = a * b
    even = odd = 0
    for s in range(1 << n):
        def spin(x, y):
            return s >> ((x % a) * b + y % b) & 1
        size = bin(s).count("1")
        edge = sum((spin(x, y) ^ spin(x + 1, y)) + (spin(x, y) ^ spin(x, y + 1)) for x in range(a) for y in range(b))
        even += power(p, 2 * size + edge) * power(q, 4 * n - 2 * size - edge)
        odd += power(p, n + edge) * power(q, 3 * n - edge)
    return even, odd


def main():
    need(sys.argv[1:] == [], "no arguments")
    for path, want in PROGRAMS.items():
        need(digest(path.read_bytes()) == want, "pin " + path.name)
    for path, want in RECEIPTS.values():
        need(digest(path.read_bytes()) == want, "pin " + path.name)
    print("R85_PINS|source=Metatagging-data-for-a-Quantum-universe@%s|programs=2|base_programs=2|receipts=2"
          "|receipts_byte_identical_to_source=YES|program_change=FORM_ONLY_FOR_THE_GATE|json=0" % SOURCE_COMMIT[:12])

    for key, (path, _) in RECEIPTS.items():
        for optimize in (False, True):
            code, out, _ = run(Path(BOX, key + ".py"), optimize)
            need(code == 0 and out == path.read_bytes(), "replay %s optimize=%s" % (key, optimize))
    print("R85_REPLAY|outputs=4|modes=normal,optimized|receipts_byte_identical=YES|json=0")

    # ---- the box number
    lines = RECEIPTS["reach85"][0].read_text().splitlines()
    cells = [x.split("|") for x in lines if x.startswith("CELL|")]
    ends = [[int(v.split("/")[0]) for v in c[1][len("beta=["):-1].split(",")] for c in cells]
    values = [int(c[8].split("<=")[1]) for c in cells]
    need(len(cells) == 18 and ends[0][0] * 2 == 1600 and ends[-1][1] * 100 == 57 * 1600, "cells")
    need(all(a[1] == b[0] for a, b in zip(ends, ends[1:])) and 896 * 25 == 14 * 1600, "cover")
    top = []
    for number, low, high in ((359, 800, 896), (408, 896, 912)):
        top.append(max(v for v, e in zip(values, ends) if low <= e[0] and e[1] <= high))
        need(top[-1] * 200000000 <= 1000000 * (2 * number * 10000 + number * number), "exponential")
    other = RECEIPTS["recon85"][0].read_text()
    second = [int(x.split("|")[0]) for x in other.split("largest_exp(e2)-1_1e9<=")[1:]]
    for number, value in zip((359, 408), second):
        need(value * 200000000 <= 1000000000 * (2 * number * 10000 + number * number), "exponential, reconstruction")
    need("slice=2x2|0:10/84,1:4/16,2:12/80|slice=2x2x2|0:54/492,1:16/64,2:32/288,3:0/0" in other and len(second) == 2, "census")
    print("R85_BOX|class=PROOF_CANDIDATE|action=HOMOGENEOUS_WILSON|beta=1/2..14/25:e(2)<=359/10000,14/25..57/100:e(2)<=408/10000"
          "|cells=18,20|largest_exp_minus_1_1e6=%d,%d|reconstruction_1e9=%d,%d|json=0" % (top[0], top[1], second[0], second[1]))

    # ---- the three new steps in an exact model
    checked = controls = 0
    for p, q in ((1, 5), (1, 2), (4, 5)):
        torus = {s: {f: surfaces(s, f, p, q) for f in product((0, 1), repeat=3)} for s in ((2, 2, 2), (2, 2, 4), (2, 4, 4))}
        for a, b in ((2, 2), (2, 4)):
            flat = power(p, a * b) + power(q, a * b)
            need(sum(torus[a, b, 4].values()) * power(flat, 4) >= power(sum(two_layers(a, b, p, q)), 4), "lower half")
            checked += 1
        small, large = two_layers(2, 2, p, q), sum(two_layers(4, 4, p, q))
        need(large <= power(small[0], 4) + power(small[1], 4), "slab")
        free = (0, 0, 0)
        need(torus[2, 2, 2][free] * power(q, 6) >= power(q, 24) * (power(q, 6) + 8 * power(p, 6)), "flux-free weight 222")
        den = power(q, 6) * (power(q, 4) + power(p, 4))
        num = den + 4 * power(p, 6) * power(q, 4)
        need(torus[2, 2, 4][free] * power(den, 4) >= power(q, 48) * power(num, 4), "flux-free weight 224")
        square = power(torus[2, 2, 2][free] + torus[2, 2, 2][0, 0, 1], 2)
        sheet = torus[2, 2, 4][0, 0, 1]
        need(sheet * power(den, 4) <= square * power(den, 4) - power(q, 48) * power(num, 4), "doubling with it")
        checked += 4
        # control: subtracting the square of the improved weight is too much at weak activity
        controls += sheet * power(den, 8) > square * power(den, 8) - power(q, 48) * power(num, 8)
    need(checked == 18 and controls == 2, "exact model")
    print("R85_MODEL|model=Z2_GAUGE_3D_EXACT|steps=LOWER_HALF,SLAB,FLUX_FREE_WEIGHTS|cases=%d|violations=0"
          "|over_subtraction_detected=%d|json=0" % (checked, controls))

    lam = [x for x in lines if x.startswith("GAP|")]
    need(len(lam) == 2 and "lambda1/lambda0<=835/1000 on every cubic slice of side 2n, n>=2|single_steps_to_n=63" in lam[0]
         and "lambda1/lambda0<=91/100 on every cubic slice of side 2n, n>=2|single_steps_to_n=124" in lam[1], "gap lines")
    print("R85_GAP|beta<=14/25:lambda1/lambda0<=835/1000|beta<=57/100:lambda1/lambda0<=91/100|slices=CUBIC_EVEN_SIDE_GE_4"
          "|single_rounds_to=63,124|then=DOUBLINGS|spacing=FIXED|json=0")

    # ---- controls
    rejected = 0
    raw = bytearray(RECEIPTS["reach85"][0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPTS["reach85"][1]
    rejected += digest((BOX / "reach85.py").read_bytes()) != "1" + PROGRAMS[BOX / "reach85.py"][1:]
    changes = (
        ("reach85.py", (("(408, 91, 100,", "(407, 91, 100,"),), b"ArithmeticError: cell"),
        ("reach85.py", (("range(907, 912)", "range(907, 913)"), ("== 912", "== 913")), b"ArithmeticError: cell"),
        ("reach85.py", (("(408, 91, 100,", "(408, 87, 100,"),), b"ArithmeticError: rate at n = 99"),
        ("reach85.py", (("(862, 872), ", ""),), b"ArithmeticError: cover inside"),
        ("reach85.py", (("+6*lo_mul(lo_pw(lo.u, 4), lo_c1, lo_c1)", ""),), b"ArithmeticError: cell"),
        ("reach85.py", (("return one, two", "return S, S"),), b"ArithmeticError: cell"),
        ("reach85.py", (("[25, 110, 121,", "[25, 100, 121,"),), b"ArithmeticError: factor 11/5"),
        ("recon85.py", (("== {2} else 16", "== {2} else 15"),), b"ArithmeticError: neutral states, 2x2"),
    )
    for name, swaps, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            source = (BOX / name).read_text()
            for before, after in swaps:
                need(source.count(before) == 1, "mutation anchor")
                source = source.replace(before, after)
            Path(tmp, name).write_text(source)
            code, _, err = run(Path(tmp, name), True)
            rejected += code != 0 and err.strip().endswith(reason)
    need(rejected == 10, "tamper controls")
    print("R85_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|smaller_box_number=REJECTED|beta_913/1600=REJECTED"
          "|rate_87/100=REJECTED|hole_in_cover=REJECTED|hypercube_without_sides=REJECTED|trivial_flux_free=REJECTED"
          "|wrong_factor=REJECTED|wrong_supremum=REJECTED|rejected=10/10|json=0")
    print("R85_SCOPE|checked_endpoint=17/50_UNCHANGED|class=PROOF_CANDIDATE|builds_on=REVIEW82|analysis=WRITTEN_PROOF_AI_REVIEWED"
          "|owner_read=RECORDED_20261223|external_review=NONE|other_boundary_conditions=NOT_CLAIMED|homogeneous_5/2=OPEN"
          "|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
