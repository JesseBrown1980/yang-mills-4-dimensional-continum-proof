#!/usr/bin/env python3
"""Review 75: replay and independent checks, with two subjects kept apart.

SPECIAL PERIODIC MODEL (periodic75.py, physical75.py). In each 3^4 cell beta = 5/2 on 246 plaquettes and
gamma = 1/5000 on the other 240. It is not homogeneous Yang-Mills at any coupling, and nothing about it moves
the homogeneous record beta <= 17/50.
HOMOGENEOUS WILSON ACTION (transfer75.py, join75.py). A curvature quotient 2 - 16 beta at one explicit field, a
window for lambda_1/lambda_0 on one spatial 2^3 torus, and an isolated two-cube covariance at beta = 5/2.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe main 32a3e61d0fc999a15151b6106e45533282de2ecf (PR #27), where the
expected outputs were frozen before the import (post-exploration replication). The programs under tests/review75/
and all receipts are byte-identical to that source.

This test, integers only and importing none of the programs:
  1. pins and replays every program (normal and -O) against its receipt;
  2. counts closed cubes of strong plaquettes on 9^4 from the coordinate rule alone: 0 of 26,244 unit cubes and
     324 of 324 aligned side-three cubes. With gamma switched off an interacting coarse four-dimensional theory
     therefore remains;
  3. bounds the first character of that coarse theory, (317/625)^9 < 23/10000, which is below the first
     character at beta = 1/100 certified in YM4-FRAME-L2: the coarse theory is deep in strong coupling;
  4. recomputes the curvature identity on 2^4 and 4^4 in a second representation (signs and curls from lists of
     oriented plaquette corners) and, for three more transverse directions, the same constant 16;
  5. checks that the new window at beta = 1/10 lies inside the Wilson frame V1 window of YM4-FRAME-L2;
  6. rejects a changed receipt byte, a changed pin and the four changes of the original replay script.
Fixed lattice spacing throughout. The homogeneous theory at beta = 5/2 and the continuum mass gap are OPEN.
"""
import hashlib
import subprocess
import sys
import tempfile
from itertools import combinations, product
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review75"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "32a3e61d0fc999a15151b6106e45533282de2ecf"
PROGRAMS = {
    "periodic75.py": "ade0e755a0fea0042b316b9079932892dd8649ab3f2f02a71dac21553a1b5116",
    "physical75.py": "bbd792c5ce91cb780ee391876848edab7b1e78057f18f2be4a4652c5b515d98e",
    "transfer75.py": "0f1e2d000e462d00c4d50ca01083b5232ccf39f9d21595c09d1ad0b84e253509",
    "join75.py": "bd74c93b4024f5bf52f267c2d6ba876baec88fd27b541dc6aa8d1e9a731133f1",
}
RECEIPTS = {
    "periodic75": (ATLAS / "EXPECTED-YM4-R75-PERIODIC-MODEL-20261223.hbp", "ab5713e82827755f8869de15d97136af47547f6781accc92acfa49081b573d48"),
    "weights": (BOX / "periodic75-weights.hbp", "69db65f161c710da428148eb0e572cb5a631a6a32b988c6c10fe9471684bb54a"),
    "physical75": (ATLAS / "EXPECTED-YM4-R75-PERIODIC-MODEL-PHYSICAL-20261223.hbp", "cbbe49e2d55adfcbec1e2ed4ac16a1eb77e19e2d6c606820d4c0e4b0042dc8dc"),
    "transfer75": (ATLAS / "EXPECTED-YM4-R75-HOMOGENEOUS-SLICE-20261223.hbp", "5d365e382aa19832e8ecf7d34e760800af4310d51184d2b3ed82c18b805324e9"),
    "join75": (ATLAS / "EXPECTED-YM4-R75-HOMOGENEOUS-TWO-CUBES-20261223.hbp", "d647036cecba696c386818ac6b6e9e89fb5f31e7ba018e9c0bf5e7c30abcb590"),
}
RUNS = (("periodic75.py", (), "periodic75"), ("periodic75.py", ("--weights",), "weights"),
        ("physical75.py", (), "physical75"), ("transfer75.py", (), "transfer75"), ("join75.py", (), "join75"))
FRAME_V1 = ATLAS / "EXPECTED-YM4-WILSON-FRAME-L2-20261222.hbp"
SCALE = 1000000000000


def need(ok, label):
    if not ok:
        raise ValueError(label)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def run(script, args=(), optimize=False):
    # no environment and no user site; the script's folder stays importable because join75 imports transfer75
    cmd = [sys.executable, "-E", "-s", "-B"] + (["-O"] if optimize else []) + [str(script)] + list(args)
    out = subprocess.run(cmd, capture_output=True, timeout=600)
    return out.returncode, out.stdout, out.stderr


def fields(line):
    return dict(part.split("=", 1) for part in line.split("|")[1:] if "=" in part)


def tagged(text, tag):
    return [fields(x) for x in text.splitlines() if x.startswith(tag + "|")]


def power(a, n):
    out = 1
    for _ in range(n):
        out *= a
    return out


def strong_rule(x, i, j):
    """Page 3 of the note: the plaquettes with coupling 5/2."""
    across = [k for k in range(4) if k not in (i, j) and x[k] % 3]
    if not across:
        return True
    k = across[0]
    return (i < k and x[i] % 3 != 1) or (j < k and x[i] % 3 == 1 and x[j] % 3 != 1)


def closed_cubes():
    side = 9

    def move(x, i, d):
        return x[:i] + ((x[i] + d) % side,) + x[i + 1:]

    sites = list(product(range(side), repeat=4))
    big = {(x, i, j) for x in sites for i, j in combinations(range(4), 2) if strong_rule(x, i, j)}
    need((len(big), 6 * len(sites) - len(big)) == (19926, 19440), "strong and weak counts")
    out = []
    for size, starts in ((1, sites), (3, [x for x in sites if all(v % 3 == 0 for v in x)])):
        good = total = 0
        for x in starts:
            for cube in combinations(range(4), 3):
                total += 1
                good += all((move(move(move(x, k, o), i, a), j, b), i, j) in big
                            for i, j in combinations(cube, 2)
                            for k in cube if k not in (i, j)
                            for o in (0, size) for a in range(size) for b in range(size))
        out.append((good, total))
    return out


def curvature(side, c):
    """Second representation: walk each plaquette's four corners in order and collect (link, direction) steps."""
    need(sum(c) == 0, "transverse direction")
    sign, amp = {}, {}
    for x in product(range(side), repeat=4):
        for mu in range(4):
            sign[x, mu] = -1 if sum(x[:mu]) % 2 else 1
            amp[x, mu] = -c[mu] if sum(x) % 2 else c[mu]

    def up(x, mu):
        return x[:mu] + ((x[mu] + 1) % side,) + x[mu + 1:]

    norm = sum(v * v for v in amp.values())
    curls = 0
    for x in product(range(side), repeat=4):
        for mu, nu in combinations(range(4), 2):
            corners = [x, up(x, mu), up(up(x, mu), nu), up(x, nu)]
            steps = [((corners[0], mu), 1), ((corners[1], nu), 1), ((corners[3], mu), -1), ((corners[0], nu), -1)]
            flux, curl = 1, 0
            for link, d in steps:
                flux *= sign[link]
                curl += d * amp[link]
            need(flux == -1, "every plaquette is minus one")
            curls += curl * curl
    need(curls == 16 * norm and norm > 0, "curl norm is 16 times the norm")
    return norm


def main():
    need(sys.argv[1:] == [], "no arguments")
    for name, want in PROGRAMS.items():
        need(digest((BOX / name).read_bytes()) == want, "pin " + name)
    for path, want in RECEIPTS.values():
        need(digest(path.read_bytes()) == want, "pin " + path.name)
    print("R75_PINS|source=Metatagging-data-for-a-Quantum-universe@%s|programs=4|receipts=5|byte_identical_to_source=YES|json=0"
          % SOURCE_COMMIT[:12])
    for program, args, key in RUNS:
        for optimize in (False, True):
            code, out, _ = run(BOX / program, args, optimize)
            need(code == 0 and out == RECEIPTS[key][0].read_bytes(), "replay %s optimize=%s" % (key, optimize))
    print("R75_REPLAY|outputs=5|modes=normal,optimized|receipts_byte_identical=YES|json=0")

    # ---- special periodic model
    text = RECEIPTS["periodic75"][0].read_text()
    rows = tagged(text, "ROW")
    good = [r for r in rows if r["gamma"] == "1/5000" and r["z"] != "2/1"]
    need(len(good) == 9 and {r["axis"] for r in good} == set("0123"), "nine rows on four axes")
    for r in good:
        need(1000 * int(r["max_ceil_1e12"]) < (965 if r["z"] == "1/1" else 985) * SCALE, "row cap")
    peak = max(int(r["max_ceil_1e12"]) for r in good)
    bad = [r for r in rows if r not in good]
    need(len(bad) == 2 and all(int(r["min_floor_1e12"]) > SCALE for r in bad), "two failing comparisons")
    need("physical_rows=147258|peak_ceil_1e12=%d|mismatches=0" % peak in RECEIPTS["physical75"][0].read_text(), "physical rows")
    print("R75_PERIODIC_MODEL|class=SPECIAL_PERIODIC_MODEL|homogeneous_yang_mills=NO|large=5/2_on_246|small=1/5000_on_240"
          "|peak_ceil_1e12=%d|time_weight=3/2|physical_rows=147258|fails_at=gamma_1/4000,z_2|json=0" % peak)
    unit, coarse = closed_cubes()
    need(unit == (0, 26244) and coarse == (324, 324), "closed cubes")
    need(power(317, 9) * 10000 < 23 * power(625, 9), "coarse first character")
    frame = {f["beta"]: f for f in tagged(FRAME_V1.read_text(), "FRAME")}["1/100"]
    need(int(frame["kappa1_floor_1e15"]) * 10000 > 23 * 1000 * SCALE, "first character at 1/100 exceeds 23/10000")
    print("R75_PERIODIC_CUBES|unit_closed=%d/%d|side3_closed=%d/%d|gamma_zero=INTERACTING_COARSE_4D_THEORY"
          "|coarse_first_character_lt=23/10000|below_character_at_beta=1/100|json=0" % (unit + coarse))

    # ---- homogeneous Wilson action
    norms = [curvature(2, (1, -1, 0, 0)), curvature(4, (1, -1, 0, 0))]
    for c in ((1, 1, -1, -1), (3, -1, -1, -1), (0, 2, -1, -1)):
        curvature(4, c)
    homog = RECEIPTS["transfer75"][0].read_text()
    flux = {f["L"]: f for f in tagged(homog, "FLUX")}
    need([int(flux["2"]["norm"]), int(flux["4"]["norm"])] == norms, "receipt norms")
    print("R75_HOMOGENEOUS_CURVATURE|quotient=2-16beta|zero_at=1/8|tori=2^4,4^4|directions=4|second_representation=corners"
          "|excludes=everywhere_positive_only|json=0")
    ratio = {r["beta"]: r for r in tagged(homog, "RATIO")}
    r = ratio["17/50"]
    need((r["lower_floor_1e12"], r["upper_ceil_1e12"]) == ("5369071267", "37443282659"), "window at 17/50")
    need([b for b, v in ratio.items() if int(v["upper_ceil_1e12"]) >= SCALE] == ["3/5"], "informative through 11/20")
    old = {f["beta"]: f for f in tagged(FRAME_V1.read_text(), "TORUS2")}["1/10"]
    new = ratio["1/10"]
    need(int(old["ratio_floor_1e15"]) < 1000 * int(new["lower_floor_1e12"])
         and 1000 * int(new["upper_ceil_1e12"]) < int(old["ratio_ceil_1e15"]), "inside the frame V1 window")
    print("R75_HOMOGENEOUS_WINDOW|torus=spatial_2^3|beta=17/50|floor_1e12=%s|ceil_1e12=%s|informative_through=11/20"
          "|inside_frame_V1_window_at=1/10|volume_uniform=NO|json=0" % (r["lower_floor_1e12"], r["upper_ceil_1e12"]))
    join = tagged(RECEIPTS["join75"][0].read_text(), "JOIN")[-1]
    need((join["side"], join["cov_floor_1e18"], join["cov_ceil_1e18"]) == ("3", "2626218513", "2626218514"), "two cubes")
    print("R75_HOMOGENEOUS_TWO_CUBES|beta=5/2|side=3|cov_floor_1e18=2626218513|cov_ceil_1e18=2626218514"
          "|isolated_geometry_only=YES|json=0")

    # ---- controls
    rejected = 0
    raw = bytearray(RECEIPTS["periodic75"][0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPTS["periodic75"][1]
    rejected += digest((BOX / "periodic75.py").read_bytes()) != "0" + PROGRAMS["periodic75.py"][1:]
    first = next(x for x in RECEIPTS["weights"][0].read_text().splitlines() if x.startswith("WEIGHT|"))
    changes = (
        ("transfer75.py", "14,2,8,3,9,22", "14,14,8,3,9,22", "transfer75.py", b"ValueError: fresh integration link"),
        ("transfer75.py", "(1,-1,0,0)", "(1,1,0,0)", "transfer75.py", b"ValueError: horizontal"),
        ("periodic75.py", "1000*top<9*bot", "1000*top<8*bot", "periodic75.py", b"ValueError: disk upper"),
        ("periodic75-weights.hbp", first, first.rsplit("|", 1)[0] + "|1", "physical75.py",
         b"ArithmeticError: physical row threshold"),
    )
    for name, before, after, program, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            for item in ("periodic75.py", "physical75.py", "transfer75.py", "periodic75-weights.hbp"):
                (Path(tmp) / item).write_bytes((BOX / item).read_bytes())
            source = (BOX / name).read_text()
            need(source.count(before) == 1, "mutation anchor")
            (Path(tmp) / name).write_text(source.replace(before, after))
            code, _, err = run(Path(tmp) / program, (), True)
            rejected += code != 0 and err.strip().endswith(reason)
    need(rejected == 6, "tamper controls")
    print("R75_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|fresh_link=REJECTED|horizontal=REJECTED|disk_upper=REJECTED"
          "|physical_row=REJECTED|rejected=6/6|json=0")
    print("R75_SCOPE|homogeneous_record=17/50_UNCHANGED|periodic_model=SEPARATE_CLASS|analysis=WRITTEN_PROOF_AI_AUDITED"
          "|owner_read=NOT_RECORDED|external_review=NONE|homogeneous_5/2=OPEN|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
