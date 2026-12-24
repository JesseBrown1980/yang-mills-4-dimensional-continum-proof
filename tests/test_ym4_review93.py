#!/usr/bin/env python3
"""Review 93: replay and exact checks. PROOF CANDIDATE for the homogeneous SU(2) Wilson action, continuing Reviews 82, 85, 88, 90 and 91.

Claim: on every periodic cubic slice of even side >= 4, at fixed lattice spacing, the transfer matrix satisfies
lambda_1 <= (835/1000) lambda_0 for 17/25 <= beta <= 73/100 and lambda_1 <= (91/100) lambda_0 for 73/100 <= beta <= 59/80.
Written proof: docs/certificate-atlas/NOTE-YM4-BOX-R93-20261224.md. The checked homogeneous endpoint stays at beta <= 17/50.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe PR #36, where the expected outputs were frozen before the import
at d963a0715535bebf206e353f34e0ebf140fc01ef (post-exploration replication). The receipts are byte-identical to that source and so is
reach93.py. In recon93.py one power is written through the helper of recon88.py, as the integer gate asks.

This test, integers only and importing none of the programs:
  1. pins and replays both programs (normal and -O) against their receipts;
  2. reads the 59 cells back from the receipt, checks the cover of [17/25, 59/80] and compares the largest values with
     1 + x + x^2/2 at x = 359/10000 and 408/10000, a lower bound of exp(x);
  3. checks the remainder lemma (Lemma E) exactly in Z2 gauge theory, for all centre twists of the slice;
  4. rejects a changed receipt byte, a changed pin and six changes to the programs.
"""
import hashlib
import itertools
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review93"
BASE = tuple(ROOT / "tests" / ("review" + n) for n in ("82", "85", "88", "90", "91"))
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_FREEZE = "d963a0715535bebf206e353f34e0ebf140fc01ef"
PROGRAMS = {
    BOX / "reach93.py": "bada1350389922020bfecfcaa5b1988b1651d7a68131ffe88181f88c08ec72e0",
    BOX / "recon93.py": "f720a5ad92117a63221dd396629b99129eb2cf28a22ba8fdab526d9b36bb4b3a",
    BASE[0] / "half82.py": "a487957cca42aa8bb0f0b5d76fde75334ae8ac0545efda978517c274cedc09e2",
    BASE[0] / "recon82.py": "20efc4bfa11f2057921325d0987feecc7072582503fd571717e2b90fbe5beef9",
    BASE[1] / "reach85.py": "f61b9f38043b439d25d8025e8aacad98575550fe23e8f0d5de994db9f8bc595f",
    BASE[1] / "recon85.py": "d84f7d3e59dd073d2b4e6ece016404594d634454137692ae36438c9a346b01db",
    BASE[2] / "reach88.py": "dab2c1e53032ea21b03afc303b227e533c31a907b126c05932ece7de43eeda29",
    BASE[2] / "recon88.py": "b9ddd02fa96ce7a9a10468c6107a25159fa3f5e71f84be2a096a3b40e13d141d",
    BASE[3] / "reach90.py": "57f6eb8f49b3a84a1cc3bc57b2069fcc1cf6097bd5ee6d2f920d18a052f311d0",
    BASE[3] / "recon90.py": "9ecc1919db91fba8056ab51ab64af95808df9d30067e3a607b05064b826f5f90",
    BASE[4] / "reach91.py": "98d42b52b7f192f7c9e6dc67c2bb6b485108771a1c489d1b33ae1fbb8785103a",
    BASE[4] / "recon91.py": "254a90925269c3a4c9698b98c7d98fcb109fb92f725c920dd7302103ed70a747",
}
RECEIPTS = {
    "reach93": (ATLAS / "EXPECTED-YM4-R93-REACH-20261224.hbp", "1c42a8cc1bf8c6862756c6236840e45cecaa47a387acb2adbb1ee88bd99a183c"),
    "recon93": (ATLAS / "EXPECTED-YM4-R93-RECON-20261224.hbp", "ab477e36e81595e25a1705bc9d30c30b60e777a250cc84dbf50774479d138bed"),
}
LAUNCH = "import runpy, sys; sys.path[:0] = sys.argv[2:]; runpy.run_path(sys.argv[1], run_name='__main__')"


def need(ok, label):
    if not ok:
        raise ValueError(label)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def run(script, optimize=False):
    """the programs import those of Reviews 82, 85, 88, 90 and 91"""
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + ["-c", LAUNCH, str(script)] + [str(b) for b in BASE]
    out = subprocess.run(cmd, capture_output=True, timeout=1500)
    return out.returncode, out.stdout, out.stderr


def power(x, n):
    out = 1
    for _ in range(n):
        out *= x
    return out


# ---- Z2 gauge theory on the 2x2x2 slice with j open directions, plaquette weight q + p*sigma: exact integers ----
WEIGHTS = ((1, 20), (4, 25), (1, 4))
SITES = tuple(itertools.product((0, 1), repeat=3))
LINKS = tuple((x, k) for x in SITES for k in range(3))
BIT = {link: 1 << i for i, link in enumerate(LINKS)}


def step(x, k):
    return tuple(v ^ (i == k) for i, v in enumerate(x))


def size(chain):
    return bin(chain).count("1")


def lives(chain, j):
    """the chain uses no link that wraps around one of the directions 0..j-1"""
    return not any(chain & b for (x, k), b in BIT.items() if k < j and x[k] == 1)


FACES = tuple((BIT[x, a] | BIT[step(x, a), b] | BIT[step(x, b), a] | BIT[x, b], a, b, x) for x in SITES for a, b in ((0, 1), (0, 2), (1, 2)))
LINES = tuple((BIT[x, k] | BIT[step(x, k), k], k) for k in range(3) for x in SITES if x[k] == 0)


def remainder(p, q, j):
    """for every centre twist of the slice: the remainder of Lemma D and the bound of Lemma E, both times q^(2 faces + 2 links)"""
    faces = [f for f in FACES if lives(f[0], j)]
    links = sum(1 for b in BIT.values() if lives(b, j))
    group = {0}
    for m in [f[0] for f in faces] + [a | b for (a, k), (b, i) in itertools.combinations(LINES, 2) if k == i and lives(a | b, j)]:
        if m not in group:
            group |= {c ^ m for c in group}
    cost = {c: power(p, size(c)) * power(q, links - size(c)) for c in group if c}
    low = [c for c in cost if size(c) == 4]
    need(min(size(c) for c in cost) == 4 and all(size(c) % 2 == 0 for c in cost), "energies")
    high = sum(v * v for c, v in cost.items() if size(c) >= 6)
    planes = [(a, b) for a, b in ((0, 1), (0, 2), (1, 2)) if a >= j]
    out = []
    pairs = {}
    for r in range(len(planes) + 1):
        for twist in itertools.combinations(planes, r):
            weight = {0: 1}
            for m, a, b, x in faces:
                s = -p if (a, b) in twist and x[a] == x[b] == 0 else p
                new = {}
                for c, v in weight.items():
                    new[c] = new.get(c, 0) + q * v
                    new[c ^ m] = new.get(c ^ m, 0) + s * v
                weight = new
            exact = 0
            for d, v in weight.items():
                if d not in pairs:
                    pairs[d] = sum(k * cost[c ^ d] for c, k in cost.items() if c != d)
                exact += v * v * pairs[d]
            square = sum(v * v for v in weight.values())
            four = cost[low[0]]
            bound = sum(four * four * weight.get(a ^ b, 0) * weight.get(a ^ b, 0) for a in low for b in low)
            bound += 2 * len(low) * four * power(p, 6) * power(q, links - 6) * square + square * high
            out.append((exact, bound))
    return len(faces), len(low), out


def main():
    need(sys.argv[1:] == [], "no arguments")
    for path, want in PROGRAMS.items():
        need(digest(path.read_bytes()) == want, "pin " + path.name)
    for path, want in RECEIPTS.values():
        need(digest(path.read_bytes()) == want, "pin " + path.name)
    print("R93_PINS|source=Metatagging-data-for-a-Quantum-universe#36,freeze=%s|programs=2|base_programs=10|receipts=2"
          "|receipts_byte_identical_to_source=YES|program_change=ONE_POWER_WRITTEN_THROUGH_A_HELPER|json=0" % SOURCE_FREEZE[:12])

    for key, (path, _) in RECEIPTS.items():
        for optimize in (False, True):
            code, out, _ = run(Path(BOX, key + ".py"), optimize)
            need(code == 0 and out == path.read_bytes(), "replay %s optimize=%s" % (key, optimize))
    print("R93_REPLAY|outputs=4|modes=normal,optimized|receipts_byte_identical=YES|json=0")

    # ---- the box number
    lines = RECEIPTS["reach93"][0].read_text().splitlines()
    cells = [x for x in lines if x.startswith("CELL|")]
    ends = [[int(v.split("/")[0]) for v in c.split("|")[1][len("beta=["):-1].split(",")] for c in cells]
    values = [int(c.split("exp(e2)-1_1e6<=")[1].split("|")[0]) for c in cells]
    need(len(cells) == 59 and ends[0][0] * 25 == 17 * 12800 and ends[-1][1] * 80 == 59 * 12800, "cells")
    need(all(a[1] == b[0] for a, b in zip(ends, ends[1:])) and 9344 * 100 == 73 * 12800, "cover")
    top = []
    for number, low, high, count in ((359, 8704, 9344, 39), (408, 9344, 9440, 20)):
        part = [v for v, e in zip(values, ends) if low <= e[0] and e[1] <= high]
        top.append(max(part))
        need(len(part) == count and top[-1] * 200000000 <= 1000000 * (2 * number * 10000 + number * number), "exponential")
    other = RECEIPTS["recon93"][0].read_text()
    second = [int(x.split("|")[0]) for x in other.split("largest_exp(e2)-1_1e9<=")[1:]]
    need(len(second) == 2 and "ENERGY6|states=3364|agree_with=recon82|" in other and "count=29|cover=[13600/20000,14600/20000]|" in other
         and "count=17|cover=[14600/20000,14750/20000]|" in other, "reconstruction")
    for number, value in zip((359, 408), second):
        need(value * 200000000 <= 1000000000 * (2 * number * 10000 + number * number), "exponential, reconstruction")
    print("R93_BOX|class=PROOF_CANDIDATE|action=HOMOGENEOUS_WILSON|beta=17/25..73/100:e(2)<=359/10000,73/100..59/80:e(2)<=408/10000"
          "|cells=59,46|largest_exp_minus_1_1e6=%d,%d|reconstruction_1e9=%d,%d|states_of_energy_6=3364|json=0" % (top[0], top[1], second[0], second[1]))

    # ---- Lemma E in an exact model
    shape = {0: (24, 42, 8), 1: (16, 28, 2), 2: (10, 16, 1), 3: (6, 6, 1)}
    cases = 0
    for p, q in WEIGHTS:
        for j in (0, 1, 2, 3) if (p, q) == (4, 25) else (1, 2, 3):
            faces, low, rows = remainder(p, q, j)
            need((faces, low, len(rows)) == shape[j], "slices")
            need(all(0 < exact <= bound and 100 * bound < (126 if q == 4 else 109) * exact for exact, bound in rows), "remainders")
            cases += len(rows)
    print("R93_MODEL|model=Z2_GAUGE_2x2x2_EXACT|activities=1/20,4/25,1/4|open_directions=1..3,and_0_at_4/25|centre_twists=ALL|cases=%d"
          "|remainders=POSITIVE_AND_BELOW_THEIR_BOUNDS|bound/exact<=126/100|violations=0|json=0" % cases)

    lam = [x for x in lines if x.startswith("GAP|")]
    need(len(lam) == 2 and "lambda1/lambda0<=835/1000 on every cubic slice of side 2n, n>=2|single_steps_to_n=63" in lam[0]
         and "lambda1/lambda0<=91/100 on every cubic slice of side 2n, n>=2|single_steps_to_n=124" in lam[1], "gap lines")
    print("R93_GAP|17/25<=beta<=73/100:lambda1/lambda0<=835/1000|73/100<=beta<=59/80:lambda1/lambda0<=91/100|slices=CUBIC_EVEN_SIDE_GE_4"
          "|single_rounds_to=63,124|then=DOUBLINGS|spacing=FIXED|json=0")

    # ---- controls
    rejected = 0
    raw = bytearray(RECEIPTS["reach93"][0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPTS["reach93"][1]
    rejected += digest((BOX / "reach93.py").read_bytes() + b" ") != PROGRAMS[BOX / "reach93.py"]
    changes = (
        ("reach93.py", "+rest[0]+2*rest[1]+4*rest[2]+8*rest[3]-S", "+old['rest'][0]+2*old['rest'][1]+4*old['rest'][2]+8*old['rest'][3]-S", b"ArithmeticError: cell 8704"),
        ("reach93.py", "PARTS = [(359, 835, 1000,", "PARTS = [(320, 835, 1000,", b"ArithmeticError: cell 8704"),
        ("reach93.py", "[8704, 8768,", "[8706, 8768,", b"ArithmeticError: cover"),
        ("reach93.py", "NEUTRAL6 = [{(I6, 0, 1): 128,", "NEUTRAL6 = [{(I6, 0, 1): 127,", b"ArithmeticError: neutral, energy 6"),
        ("recon93.py", "PARTS = (((359,", "PARTS = (((320,", b"ArithmeticError: cell 13600"),
        ("recon93.py", '"theta": (1, 1, 1, 1, 2)', '"theta": (1, 1, 1, 2, 2)', b"ArithmeticError: the lists of states of energy 6 agree"),
    )
    for name, before, after, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            source = (BOX / name).read_text()
            need(source.count(before) == 1, "mutation anchor")
            Path(tmp, name).write_text(source.replace(before, after))
            code, _, err = run(Path(tmp, name), True)
            rejected += code != 0 and err.strip().endswith(reason)
    need(rejected == 8, "tamper controls")
    print("R93_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|old_remainders=REJECTED|smaller_box_number=REJECTED|missing_start=REJECTED"
          "|missing_state=REJECTED|reconstruction_box_number=REJECTED|reconstruction_labels=REJECTED|rejected=8/8|json=0")
    print("R93_SCOPE|checked_endpoint=17/50_UNCHANGED|class=PROOF_CANDIDATE|builds_on=REVIEW82,REVIEW85,REVIEW88,REVIEW90,REVIEW91"
          "|analysis=WRITTEN_PROOF_SELF_CHECKED_BY_ITS_AI_AUTHOR|second_reviewer=NONE|owner_review=REPORTED_2026-12-24|external_review=NONE"
          "|other_boundary_conditions=NOT_CLAIMED|homogeneous_5/2=OPEN|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
