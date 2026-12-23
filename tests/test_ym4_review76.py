#!/usr/bin/env python3
"""Review 76: replay and independent checks, with two subjects kept apart.

SPECIAL PERIODIC MODELS A and B (cells76.py, physical76.py). Period 6; beta = 5/2 on 4,096 (A) or 4,256 (B) of
the 7,776 plaquettes per 6^4 period and gamma = 1/1600 (A) or 1/3500 (B) on the rest. They are not homogeneous
Yang-Mills at any coupling, and nothing about them moves the homogeneous record beta <= 17/50.
LOCAL DIAGNOSTIC (wall76.py). One wall between two 3x3 panels, 27 links integrated, prescribed exteriors.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe main 9c661ac85f139beb17f45b5f845e495e1c0c4985
(PR #28), where the expected outputs were frozen before the import (post-exploration replication). The programs
under tests/review76/ and all receipts are byte-identical to that source. The 2.1 MB weight table is regenerated
and compared by hash; it is not stored.

This test, integers only and importing none of the programs:
  1. pins and replays every program (normal and -O) against its receipt;
  2. counts, from the coordinate rules alone, the strong plaquettes and the closed cells of the Review 75 pattern
     and of A and B on one 6^4 period, and checks that every strong plaquette of Review 75 stays strong;
  3. checks that the strong and weak plaquettes of A and B are invariant under reflecting any axis, which the
     transfer argument needs;
  4. checks the wall table for consistency: the contrast does not decrease with the coupling, the plane with a
     fully coupled path agrees with uniform beta = 5/2, and the aligned exterior exceeds the cancelling one;
  5. rejects a changed receipt byte, a changed pin and four changes to the programs or weights.
Fixed lattice spacing throughout. The homogeneous theory at beta = 5/2 and the continuum mass gap are OPEN.
"""
import hashlib
import subprocess
import sys
import tempfile
from itertools import combinations, product
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review76"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "9c661ac85f139beb17f45b5f845e495e1c0c4985"
PROGRAMS = {
    "cells76.py": "8df71b0c3e8ebb04eb373be94a611c31f3644917335753061e9383c0f3a81859",
    "physical76.py": "dec72f13097e338bc89f4141044e65aef874b6e60807f6c1bce2e37b56bd6504",
    "wall76.py": "cf7b887575aa4c83bbe106751fca0b3df77172a2a8be0d678071b3e0c4563bef",
}
RECEIPTS = {
    "cells76": (ATLAS / "EXPECTED-YM4-R76-PERIODIC-MODELS-20261223.hbp", "ab78a749fcfba5de43735b94964a5c22afb39bd0566a3b2f109325b0cf3175ab"),
    "physical76": (ATLAS / "EXPECTED-YM4-R76-PERIODIC-MODELS-PHYSICAL-20261223.hbp", "4bcacdfd98e96fdbb36e5e381cf9b66520665dbd98b3aab40456c3af4aeffa42"),
    "wall76": (ATLAS / "EXPECTED-YM4-R76-WALL-DIAGNOSTIC-20261223.hbp", "3a54628eac7f24a8de83b0d49558363e833241b0a46c8b400511b21da7151447"),
}
WEIGHTS = "10587d7074adadb7f47e6dd4d05f97fb1de2c5e26dce5055d68738abf11b50eb"
SCALE = 1000000000000
SIDE = 6
PLANES = tuple(combinations(range(4), 2))
MARKED = {"R75": (), "A": ((0, 0, 0, 0), (1, 1, 1, 1)), "B": ((0, 0, 0, 0), (1, 1, 0, 0), (0, 1, 1, 1), (1, 0, 1, 1))}


def need(ok, label):
    if not ok:
        raise ValueError(label)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def run(script, args=(), optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)] + list(args)
    out = subprocess.run(cmd, capture_output=True, timeout=900)
    return out.returncode, out.stdout, out.stderr


def fields(line):
    return dict(part.split("=", 1) for part in line.split("|")[1:] if "=" in part)


def tagged(text, tag):
    return [fields(x) for x in text.splitlines() if x.startswith(tag + "|")]


def move(x, i, d):
    return x[:i] + ((x[i] + d) % SIDE,) + x[i + 1:]


def pattern(name):
    """The plaquettes with coupling 5/2: the Review 75 rule, or both directions inside one marked 3^4 block."""
    out = set()
    for x in product(range(SIDE), repeat=4):
        inside = tuple((v + 1) // 3 % 2 for v in x) in MARKED[name]
        for i, j in PLANES:
            across = [k for k in range(4) if k not in (i, j) and x[k] % 3]
            if not across:
                old = True
            else:
                k = across[0]
                old = (i < k and x[i] % 3 != 1) or (j < k and x[i] % 3 == 1 and x[j] % 3 != 1)
            if old or (inside and x[i] % 3 != 1 and x[j] % 3 != 1):
                out.add((x, i, j))
    return out


def closed(strong, dims, size, starts):
    count = 0
    for x in starts:
        for cube in combinations(range(4), dims):
            good = True
            for i, j in combinations(cube, 2):
                rest = [k for k in cube if k not in (i, j)]
                for off in product((0, size), repeat=len(rest)):
                    y = x
                    for k, o in zip(rest, off):
                        y = move(y, k, o)
                    good = good and all((move(move(y, i, a), j, b), i, j) in strong
                                        for a in range(size) for b in range(size))
            count += good
    return count


def reflected(strong, axis):
    """x_axis -> -x_axis; a plaquette using that axis is relabelled by its other end."""
    out = set()
    for x, i, j in strong:
        y = x[:axis] + ((-x[axis] - (axis in (i, j))) % SIDE,) + x[axis + 1:]
        out.add((y, i, j))
    return out


def main():
    need(sys.argv[1:] == [], "no arguments")
    for name, want in PROGRAMS.items():
        need(digest((BOX / name).read_bytes()) == want, "pin " + name)
    for path, want in RECEIPTS.values():
        need(digest(path.read_bytes()) == want, "pin " + path.name)
    print("R76_PINS|source=Metatagging-data-for-a-Quantum-universe@%s|programs=3|receipts=3|weights=BY_HASH"
          "|byte_identical_to_source=YES|json=0" % SOURCE_COMMIT[:12])

    code, weights, _ = run(BOX / "cells76.py", ("--weights",))
    need(code == 0 and digest(weights) == WEIGHTS, "weights")
    need(b"".join(x for x in weights.splitlines(keepends=True) if not x.startswith(b"W|"))
         == RECEIPTS["cells76"][0].read_bytes(), "weights summary")
    code, again, _ = run(BOX / "cells76.py", ("--weights",), True)
    need(code == 0 and again == weights, "weights optimized")

    def folder(tmp):
        for name in PROGRAMS:
            (Path(tmp) / name).write_bytes((BOX / name).read_bytes())
        (Path(tmp) / "cells76-weights.hbp").write_bytes(weights)
        return Path(tmp)

    with tempfile.TemporaryDirectory() as tmp:
        box = folder(tmp)
        for key in ("physical76", "wall76"):
            for optimize in (False, True):
                code, out, _ = run(Path(box, key + ".py"), (), optimize)
                need(code == 0 and out == RECEIPTS[key][0].read_bytes(), "replay %s optimize=%s" % (key, optimize))
    print("R76_REPLAY|outputs=4|modes=normal,optimized|receipts_byte_identical=YES|json=0")

    # ---- special periodic models
    rows = tagged(RECEIPTS["cells76"][0].read_text(), "ROW")
    physical = RECEIPTS["physical76"][0].read_text()
    for name, case, cap, gamma, count in (("A", "1", 97, "1/1600", 433440), ("B", "2", 99, "1/3500", 401472)):
        mine = [r for r in rows if r["case"] == case]
        need(len(mine) == 9 and {r["axis"] for r in mine if r["p"] != r["q"]} == set("0123"), "nine rows on four axes")
        need(all(r["d"] == gamma[2:] for r in mine), "weak coupling")
        peak = max(int(r["max_ceil_1e12"]) for r in mine)
        need(100 * peak < cap * SCALE, "row cap")
        need("PASS|case=%s|physical_rows=%d|ceil_1e12=%d|mismatches=0" % (case, count, peak) in physical, "physical rows")
        print("R76_PERIODIC_MODEL|class=SPECIAL_PERIODIC_MODEL|homogeneous_yang_mills=NO|model=%s|large=5/2|small=%s"
              "|peak_ceil_1e12=%d|time_weight=3/2|physical_rows=%d|json=0" % (name, gamma, peak, count))
    strong = {name: pattern(name) for name in MARKED}
    sites = list(product(range(SIDE), repeat=4))
    aligned = [x for x in sites if all(v % 3 == 0 for v in x)]
    expected = {"R75": (3936, 0, 0, 64), "A": (4096, 192, 32, 64), "B": (4256, 384, 64, 64)}
    for name, big in strong.items():
        got = (len(big), closed(big, 3, 1, sites), closed(big, 4, 1, sites), closed(big, 3, 3, aligned))
        need(got == expected[name], "closed cells " + name)
        need(all(reflected(big, axis) == big for axis in range(4)), "reflections " + name)
    need(strong["R75"] < strong["A"] and strong["R75"] < strong["B"], "Review 75 plaquettes kept")
    print("R76_PERIODIC_CELLS|per_period=6^4|plaquettes=7776|strong_R75,A,B=3936,4096,4256|unit_cubes=0,192,384"
          "|unit_4cubes=0,32,64|side3_cubes=64,64,64|keeps_R75=YES|reflections=4_axes|json=0")

    # ---- local diagnostic
    wall = tagged(RECEIPTS["wall76"][0].read_text(), "WALL")

    def low(row, key):
        a, b = (int(v) for v in row[key].split(","))
        need(b == a + 1, "display width")
        return a

    table = {}
    for m, label in (("4", "middle"), ("2", "junction")):
        path = [r for r in wall if r["m"] == m and r["case"] == "plane01"]
        need([r["gamma"] for r in path] == ["1/5000", "1/4000", "1/100", "1/10", "1/4", "1/2", "7/10", "1/1", "3/2", "2/1", "5/2"], "grid")
        for key in ("contrast_1e12", "sign_test_1e12"):
            values = [low(r, key) for r in path]
            need(values == sorted(values), "monotone in the coupling")
            full = next(r for r in wall if r["m"] == m and r["case"] == "plane23")
            off = next(r for r in wall if r["m"] == m and r["case"] == "off")
            need(low(full, key) == values[-1] and low(off, key) * 1000 < values[-1], "exteriors")
            table[label, key] = values[-1]
    print("R76_WALL_DIAGNOSTIC|class=LOCAL_DIAGNOSTIC|beta=5/2|exterior=ALIGNED_PRESCRIBED|middle_contrast_floor_1e12=%d"
          "|junction_contrast_floor_1e12=%d|middle_tv_floor_1e12=%d|junction_tv_floor_1e12=%d|bound_over_exteriors=NO|json=0"
          % (table["middle", "contrast_1e12"], table["junction", "contrast_1e12"],
             table["middle", "sign_test_1e12"], table["junction", "sign_test_1e12"]))

    # ---- controls
    rejected = 0
    raw = bytearray(RECEIPTS["cells76"][0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPTS["cells76"][1]
    rejected += digest((BOX / "cells76.py").read_bytes()) != "0" + PROGRAMS["cells76.py"][1:]
    first = next(x for x in weights.decode().splitlines() if x.startswith("W|1|3|1|1|"))
    changes = (
        ("wall76.py", "1027 if w==4", "1028 if w==4", "wall76.py", b"ValueError: endpoint"),
        ("cells76.py", "enumerate((9,18,35))", "enumerate((8,18,35))", "cells76.py", b"ArithmeticError: panel budget"),
        ("cells76.py", "damp=up(T*power(317,n),power(625,n))", "damp=T", "cells76.py", b"ArithmeticError: tilted comparison"),
        ("cells76-weights.hbp", first, first.rsplit("|", 1)[0] + "|1", "physical76.py", b"ValueError: physical price"),
    )
    for name, before, after, program, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            box = folder(tmp)
            source = Path(box, name).read_text()
            need(source.count(before) == 1, "mutation anchor")
            Path(box, name).write_text(source.replace(before, after))
            code, _, err = run(Path(box, program), (), True)
            rejected += code != 0 and err.strip().endswith(reason)
    need(rejected == 6, "tamper controls")
    print("R76_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|wall_endpoint=REJECTED|panel_budget=REJECTED"
          "|no_averaging=REJECTED|physical_price=REJECTED|rejected=6/6|json=0")
    print("R76_SCOPE|homogeneous_record=17/50_UNCHANGED|periodic_models=SEPARATE_CLASS|wall=LOCAL_DIAGNOSTIC"
          "|analysis=WRITTEN_PROOF_AI_AUDITED|owner_read=NOT_RECORDED|external_review=NONE|homogeneous_5/2=OPEN"
          "|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
