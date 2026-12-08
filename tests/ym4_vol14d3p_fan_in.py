#!/usr/bin/env python3
"""VOL14-D3P fan-in: every weighted H_aug square piece at gopt_v4 (16 blocks x 6 planes x 5 weight patterns = 480 Cholesky
certificates by the integer Rust certifier) present exactly once and byte-identical to the frozen expectations (digest of the
integer piece handed to the certifier, least slack), every square's six-share check present exactly once, and the flat-field
self-test present exactly once.
usage: python3 ym4_vol14d3p_fan_in.py ROWS.hbp EXPECTED.hbp"""
from itertools import product
from pathlib import Path
import sys

PLANES = ("0,1", "0,2", "0,3", "1,2", "1,3", "2,3")
PATTERNS = ("1,1", "1,-1", "1,0", "0,1", "0,0")
BLOCKS = tuple(",".join(str(v) for v in c) for c in product(range(2), repeat=4))
FLAT = "D3P_FLAT_SELFTEST|block=0,0,0,0|plane=0,1|columns=2880|square_form_equals_D2S_plaquette_gram_per_colour=PASS|json=0"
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
        require(tag == "D3P_PIECE", "expected_schema")
        key = (f["block"], f["plane"], f["pattern"])
        require(key not in want, "expected_duplicate")
        want[key] = line
    keys = set(product(BLOCKS, PLANES, PATTERNS))
    require(set(want) == keys, "expected_coverage")
    squares = set(product(BLOCKS, PLANES))
    seen = set()
    seen_sq = set()
    flat = 0
    least = None
    for line in rows:
        if line == FLAT:
            flat += 1
            continue
        tag, f = fields(line)
        if tag == "D3P_SQUARE":
            require(len(f) == 5 and f["faces"] == "4" and f["six_share_sums"] == "PASS", "square_schema")
            key = (f["block"], f["plane"])
            require(key in squares and key not in seen_sq, "square_key")
            seen_sq.add(key)
            continue
        require(tag == "D3P_PIECE" and len(f) == 7, "row_schema")
        key = (f["block"], f["plane"], f["pattern"])
        require(key in keys and key not in seen, "row_key")
        require(f["n"] == "2880", "piece_dimension")
        h = f["chq_sha256"]
        require(len(h) == 64 and set(h) <= HEX, "digest")
        require(line == want[key], "row_differs_from_expectation")
        b = int(f["least_slack_bits"])
        require(b > 0, "slack")
        least = b if least is None else min(least, b)
        seen.add(key)
    require(seen == keys, "incomplete_coverage")
    require(seen_sq == squares, "square_coverage")
    require(flat == 1, "flat_selftest")
    print("D3P_FAN_IN|pieces=480/480|psd=480/480|squares=96/96|six_share_sums=96/96|blocks=16|planes=6|patterns=5"
          "|flat_selftest=PASS|least_slack_bits=" + str(least) + "|json=0")
    print("D3P_SCOPE|Re(W_H_W^-1)_ge=1/300_on_Z|t=21/20|every_centre|torus=6^4_coarse_2^4|weighted_inverse_le=300"
          "|field=gopt_v4_rational_stereographic_D=2^40|operator=H_aug_transported_D3K_coordinates|corrections=share_driven_rule"
          "|other_fields=OPEN|exact_stationary_point=OPEN|uniform_background_floor=OPEN|continuum=OPEN|json=0")


if __name__ == "__main__":
    main()
