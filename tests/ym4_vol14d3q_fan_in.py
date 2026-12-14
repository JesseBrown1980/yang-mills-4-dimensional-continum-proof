#!/usr/bin/env python3
"""VOL14-D3Q fan-in: every weighted H_aug square piece at both non-Abelian backgrounds (2 fields x 16 blocks x 6 planes x
5 weight patterns = 960 Cholesky certificates by the integer Rust certifier, one rule) present exactly once and
byte-identical to the frozen expectations, every square's six-share check present exactly once, and the flat-field
self-test present exactly once.
usage: python3 ym4_vol14d3q_fan_in.py ROWS.hbp EXPECTED.hbp"""
from itertools import product
from pathlib import Path
import sys

FIELDS = ("gopt_v4", "nl_covrand7")
PLANES = ("0,1", "0,2", "0,3", "1,2", "1,3", "2,3")
PATTERNS = ("1,1", "1,-1", "1,0", "0,1", "0,0")
BLOCKS = tuple(",".join(str(v) for v in c) for c in product(range(2), repeat=4))
FLAT = "D3Q_FLAT_SELFTEST|block=0,0,0,0|plane=0,1|columns=2880|square_form_equals_D2S_plaquette_gram_per_colour=PASS|json=0"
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
        require(tag == "D3Q_PIECE", "expected_schema")
        key = (f["field"], f["block"], f["plane"], f["pattern"])
        require(key not in want, "expected_duplicate")
        want[key] = line
    keys = set(product(FIELDS, BLOCKS, PLANES, PATTERNS))
    require(set(want) == keys, "expected_coverage")
    squares = set(product(FIELDS, BLOCKS, PLANES))
    seen = set()
    seen_sq = set()
    flat = 0
    least = None
    for line in rows:
        if line == FLAT:
            flat += 1
            continue
        tag, f = fields(line)
        if tag == "D3Q_SQUARE":
            require(len(f) == 6 and f["faces"] == "4" and f["six_share_sums"] == "PASS", "square_schema")
            key = (f["field"], f["block"], f["plane"])
            require(key in squares and key not in seen_sq, "square_key")
            seen_sq.add(key)
            continue
        require(tag == "D3Q_PIECE" and len(f) == 8, "row_schema")
        key = (f["field"], f["block"], f["plane"], f["pattern"])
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
    print("D3Q_FAN_IN|pieces=960/960|psd=960/960|squares=192/192|six_share_sums=192/192|fields=gopt_v4,nl_covrand7|blocks=16"
          "|planes=6|patterns=5|one_rule=YES|flat_selftest=PASS|least_slack_bits=" + str(least) + "|json=0")
    print("D3Q_SCOPE|Re(W_H_W^-1)_ge=1/300_on_Z|t=21/20|every_centre|torus=6^4_coarse_2^4|weighted_inverse_le=300"
          "|fields=gopt_v4,nl_covrand7_rational_stereographic_D=2^40|operator=H_aug_transported_D3K_coordinates"
          "|corrections=one_share_driven_rule_for_both|other_fields=OPEN|exact_stationary_point=OPEN|uniform_background_floor=OPEN"
          "|continuum=OPEN|json=0")


if __name__ == "__main__":
    main()
