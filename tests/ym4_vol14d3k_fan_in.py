#!/usr/bin/env python3
"""VOL14-D3K fan-in: every square piece of both D3F fixtures (2 block classes x 6 planes x 5 weight patterns x
neutral/charged = 240 Cholesky certificates) present exactly once, byte-identical to the frozen expectations (integer
matrix digest and least slack), and the flat self-test reproduced.
usage: python3 ym4_vol14d3k_fan_in.py ROWS.hbp EXPECTED.hbp"""
from itertools import product
from pathlib import Path
import sys

PLANES = ("0,1", "0,2", "0,3", "1,2", "1,3", "2,3")
PATTERNS = ("1,1", "1,-1", "1,0", "0,1", "0,0")
BLOCKS = ("0,0,0,0", "0,1,0,0")
DELTAS = ("1/30", "1/36")
FLAT = "D3K_FLAT_SELFTEST|planes=6|rows=81|columns=960|reproduces_D2S_plaquette_rows=PASS|json=0"
HEX = set("0123456789abcdef")


def require(b, msg):
    if not b:
        raise ValueError(msg)


def fields(line):
    parts = line.split("|")
    return parts[0], dict(p.split("=", 1) for p in parts[1:])


def main():
    require(len(sys.argv) == 3, "usage")
    rows = [l for l in Path(sys.argv[1]).read_text(encoding="ascii").splitlines() if l]
    expected = [l for l in Path(sys.argv[2]).read_text(encoding="ascii").splitlines() if l]
    want = {}
    for line in expected:
        tag, f = fields(line)
        require(tag == "D3K_PIECE", "expected_schema")
        key = (f["delta"], f["block"], f["plane"], f["pattern"], f["sector"])
        require(key not in want, "expected_duplicate")
        want[key] = line
    keys = set(product(DELTAS, BLOCKS, PLANES, PATTERNS, ("neutral", "charged")))
    require(set(want) == keys, "expected_coverage")
    seen = set()
    flat = 0
    least = None
    for line in rows:
        if line == FLAT:
            flat += 1
            continue
        tag, f = fields(line)
        require(tag == "D3K_PIECE" and len(f) == 9, "row_schema")
        key = (f["delta"], f["block"], f["plane"], f["pattern"], f["sector"])
        require(key in keys and key not in seen, "row_key")
        require(f["n"] == ("960" if f["sector"] == "neutral" else "1920"), "piece_dimension")
        h = f["matrix_sha256"]
        require(len(h) == 64 and set(h) <= HEX, "digest")
        require(line == want[key], "row_differs_from_expectation")
        b = int(f["least_slack_bits"])
        least = b if least is None else min(least, b)
        seen.add(key)
    require(seen == keys, "incomplete_coverage")
    require(flat == 1, "flat_selftest")
    print("D3K_FAN_IN|pieces=240/240|psd=240/240|fixtures=2|block_classes=2|planes=6|patterns=5|sectors=neutral,charged"
          "|flat_selftest=PASS|least_slack_bits=" + str(least) + "|json=0")
    print("D3K_SCOPE|Re(W_H_ref_W^-1)_ge=1/150_on_Z|t=11/10|every_centre|every_torus_sides_ge2_even_in_direction_1"
          "|weighted_inverse_le=150|D3F_fixtures=both|operator=H_ref|H_aug_locality_at_fixtures=NOT_CLAIMED"
          "|uniform_background_floor=OPEN|continuum=OPEN|json=0")


if __name__ == "__main__":
    main()
