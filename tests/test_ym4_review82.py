#!/usr/bin/env python3
"""Review 82: replay and independent checks. PROOF CANDIDATE for the homogeneous SU(2) Wilson action.

Claim: for 0 < beta <= 1/2 the transfer matrix satisfies lambda_1 <= (835/1000) lambda_0 on every periodic cubic slice
of even side >= 4, at fixed lattice spacing. Written proof: docs/certificate-atlas/NOTE-YM4-BOX-R82-20261223.md.
The checked homogeneous endpoint stays at beta <= 17/50 (YM4-STRONG-R72).

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe main 5177f0750e1908bffd3c163b58f61fdd78f802bf
(PR #30), where the expected outputs were frozen before the import (post-exploration replication). Both receipts
are byte-identical to that source. The programs under tests/review82/ differ from it in one respect: every power with a
computed exponent is written ipow(x, n), which refuses a negative exponent, as the no-floating-point gate requires.

This test, integers only and importing none of the programs:
  1. pins and replays both programs (normal and -O) against their receipts;
  2. reads the 23 cells and the 30 cells back from the receipts, checks the cover of (0, 1/2] and compares the largest
     values with 1 + x + x^2/2 at x = 359/10000, a lower bound of exp(x);
  3. checks the flux-resolved doubling step exactly in three-dimensional Z2 gauge theory, where the partition function
     is a finite integer sum, and shows that the step fails without its flux term;
  4. checks the last inequality of the volume argument, (1+r)^4 (1+s^2) <= (1+s)^2 for s = 11r/5 and r <= 1/24, on a
     grid of integers;
  5. rejects a changed receipt byte, a changed pin and five changes to the programs.
"""
import hashlib
import subprocess
import sys
import tempfile
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review82"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "5177f0750e1908bffd3c163b58f61fdd78f802bf"
PROGRAMS = {
    "half82.py": "a487957cca42aa8bb0f0b5d76fde75334ae8ac0545efda978517c274cedc09e2",
    "recon82.py": "20efc4bfa11f2057921325d0987feecc7072582503fd571717e2b90fbe5beef9",
}
RECEIPTS = {
    "half82": (ATLAS / "EXPECTED-YM4-R82-HALF-20261223.hbp", "0735c531e5cfb85314ac049589afbb6c0927c2b3d6c49ae3bc2c72076c360ddb"),
    "recon82": (ATLAS / "EXPECTED-YM4-R82-RECON-20261223.hbp", "ed30187e8ffe914d7a57956e96fb673b71e7f18715f6e47f8708424a91e2b1c2"),
}
GIGA = 1000000000


def need(ok, label):
    if not ok:
        raise ValueError(label)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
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


def main():
    need(sys.argv[1:] == [], "no arguments")
    for name, want in PROGRAMS.items():
        need(digest((BOX / name).read_bytes()) == want, "pin " + name)
    for path, want in RECEIPTS.values():
        need(digest(path.read_bytes()) == want, "pin " + path.name)
    print("R82_PINS|source=Metatagging-data-for-a-Quantum-universe@%s|programs=2|receipts=2"
          "|receipts_byte_identical_to_source=YES|program_change=GUARDED_POWERS_ONLY|json=0" % SOURCE_COMMIT[:12])

    for key, (path, _) in RECEIPTS.items():
        for optimize in (False, True):
            code, out, _ = run(Path(BOX, key + ".py"), optimize)
            need(code == 0 and out == path.read_bytes(), "replay %s optimize=%s" % (key, optimize))
    print("R82_REPLAY|outputs=4|modes=normal,optimized|receipts_byte_identical=YES|json=0")

    # ---- the box number
    lines = RECEIPTS["half82"][0].read_text().splitlines()
    cells = [x.split("|") for x in lines if x.startswith("CELL|")]
    ends = [[int(v.split("/")[0]) for v in c[1][len("beta=["):-1].split(",")] for c in cells]
    need(len(cells) == 23 and ends[0][0] == 0 and ends[-1][1] == 400, "cells")
    need(all(a[1] == b[0] for a, b in zip(ends, ends[1:])), "cover")
    largest = max(int(c[6].split("<=")[1]) for c in cells)
    other = RECEIPTS["recon82"][0].read_text()
    second = int(other.split("largest_exp(e2)-1_1e9<=")[1].split("|")[0])
    for value in (largest, second):
        need(value * 200000000 <= GIGA * (2 * 359 * 10000 + 359 * 359), "exponential")
    need("count=30|cover=(0,1/2]|" in other and "E2_one_charge=12|E4_neutral=54|" in other, "reconstruction")
    print("R82_BOX|class=PROOF_CANDIDATE|action=HOMOGENEOUS_WILSON|beta=0<beta<=1/2|e(2)<=359/10000|cells=23,30"
          "|largest_exp_minus_1_1e9=%d,%d|json=0" % (largest, second))

    # ---- the doubling step in an exact model
    checked = without_flux = 0
    for p, q in ((1, 5), (1, 2), (4, 5)):
        table = {}
        for sides in ((2, 2, 2), (2, 2, 4), (2, 4, 2), (2, 4, 4)):
            table[sides] = {f: surfaces(sides, f, p, q) for f in product((0, 1), repeat=3)}
        for small, d, big in (((2, 2, 2), 2, (2, 2, 4)), ((2, 2, 2), 1, (2, 4, 2)), ((2, 2, 4), 1, (2, 4, 4)),
                              ((2, 4, 2), 2, (2, 4, 4))):
            keep = [k for k in range(3) if k != d]
            for e in product((0, 1), repeat=2):
                pair = []
                for b in (0, 1):
                    f = [b] * 3
                    for k, v in zip(keep, e):
                        f[k] = v
                    pair.append(tuple(f))
                u, n = [table[small][f] for f in pair], [table[big][f] for f in pair]
                need(n[0] <= u[0] * u[0] + u[1] * u[1], "doubling, trivial subgroup")
                need(n[0] + n[1] <= (u[0] + u[1]) * (u[0] + u[1]), "doubling, full subgroup")
                checked += 2
                without_flux += n[0] > u[0] * u[0]
    need(checked == 96 and without_flux > 0, "exact model")
    print("R82_DOUBLING|model=Z2_GAUGE_3D_EXACT|cases=%d|violations=0|violations_without_flux_term=%d|json=0"
          % (checked, without_flux))

    # ---- the round with ratio at most 2: r = i/2400, s = 11r/5 = 11i/12000
    for i in range(101):
        r, s = 5 * i, 11 * i
        need(power(12000 + r, 4) * (12000 * 12000 + s * s) <= power(12000 + s, 2) * power(12000, 4), "factor 11/5")
    lam = [x for x in lines if x.startswith("GAP|")]
    need(len(lam) == 1 and "single_steps_to_n=63" in lam[0]
         and "lambda1/lambda0<=835/1000 on every cubic slice of side 2n, n>=2" in lam[0], "gap line")
    print("R82_GAP|lambda1/lambda0<=835/1000|slices=CUBIC_EVEN_SIDE_GE_4|single_rounds_to=63|then=DOUBLINGS"
          "|spacing=FIXED|json=0")

    # ---- controls
    rejected = 0
    raw = bytearray(RECEIPTS["half82"][0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPTS["half82"][1]
    rejected += digest((BOX / "half82.py").read_bytes()) != "0" + PROGRAMS["half82.py"][1:]
    changes = (
        ("half82.py", (("E2 = 359 ", "E2 = 350 "),), b"ArithmeticError: cell"),
        ("half82.py", (("range(366, 400, 2)", "range(366, 424, 2)"), ("CELLS[-1][1] == 400", "CELLS[-1][1] == 424")),
         b"ArithmeticError: cell"),
        ("half82.py", (("seed(), 2, 835, 1000", "seed(), 2, 800, 1000"),), b"ArithmeticError: rate at n = 211"),
        ("half82.py", ((", (350, 366)]", ", (351, 366)]"),), b"ArithmeticError: cover"),
        ("recon82.py", (("(4, 0): 54", "(4, 0): 53"),), b"ArithmeticError: states"),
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
    need(rejected == 7, "tamper controls")
    print("R82_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|smaller_box_number=REJECTED|beta_53/100=REJECTED"
          "|rate_800/1000=REJECTED|hole_in_cover=REJECTED|missing_state=REJECTED|rejected=7/7|json=0")
    print("R82_SCOPE|checked_endpoint=17/50_UNCHANGED|class=PROOF_CANDIDATE|analysis=WRITTEN_PROOF_AI_REVIEWED"
          "|owner_read=NOT_RECORDED|external_review=NONE|other_boundary_conditions=NOT_CLAIMED|homogeneous_5/2=OPEN"
          "|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
