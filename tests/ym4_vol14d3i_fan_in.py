#!/usr/bin/env python3
"""VOL14-D3I fan-in: every charged sector of both D3F fixtures certified exactly once, assembly rows consistent across
cells and equal to the frozen expectations, and the frozen matrix digests reproduced.
usage: python3 ym4_vol14d3i_fan_in.py ROWS.hbp EXPECTED.hbp"""
from itertools import product
from pathlib import Path
import sys

CHARS = tuple(product(range(4), range(2), range(4), range(4)))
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
    exp_asm = {}
    anchors = {}
    for line in expected:
        tag, f = fields(line)
        if tag == "D3I_ASSEMBLED":
            exp_asm[f["delta"]] = line
        elif tag == "D3I_ANCHOR":
            anchors[f["delta"], int(f["sector"])] = f["matrix_sha256"]
        else:
            require(tag == "D3I_EXPECTED", "expected_schema")
    require(set(exp_asm) == {"1/30", "1/36"} and len(anchors) >= 4, "expected_contents")
    seen = {}
    asm = {}
    least = None
    for line in rows:
        tag, f = fields(line)
        if tag == "D3I_ASSEMBLED":
            require(line == exp_asm.get(f["delta"]), "assembly_row_differs_from_expectation")
            asm[f["delta"]] = asm.get(f["delta"], 0) + 1
            continue
        require(tag == "D3I" and len(f) == 11, "row_schema")
        d, i = f["delta"], int(f["sector"])
        require(d in ("1/30", "1/36") and 0 <= i < 128, "source_key")
        require(tuple(map(int, f["key"].split(","))) == CHARS[i], "bloch_key")
        require(f["dim"] == "480" and f["real_dim"] == "960", "tangent_dimension")
        require(f["pencil"] == "2H_aug-H_ref" and f["psd"] == "PASS" and f["margin"] == "1/128", "certificate_fields")
        s = int(f["least_slack"])
        require(s >= 0 and int(f["max_row_radius"]) >= 0, "slack")
        h = f["matrix_sha256"]
        require(len(h) == 64 and set(h) <= HEX, "digest")
        require((d, i) not in seen, "duplicate_sector")
        seen[d, i] = h
        least = s if least is None else min(least, s)
    require(set(seen) == set(product(("1/30", "1/36"), range(128))), "incomplete_coverage")
    require(set(asm) == {"1/30", "1/36"}, "assembly_rows_missing")
    for key, h in anchors.items():
        require(seen[key] == h, "anchor_digest")
    selfconj = sum(1 for k in CHARS if tuple(-x % n for x, n in zip(k, (4, 2, 4, 4))) == k)
    print("D3I_FAN_IN|sectors=256/256|psd=256/256|fixtures=2|characters_per_fixture=128|self_conjugate_per_fixture="
          + str(selfconj) + "|conjugate_pairs_per_fixture=" + str((128 - selfconj) // 2) + "|anchors=" + str(len(anchors))
          + "/" + str(len(anchors)) + "|least_slack=" + str(least) + "|json=0")
    print("D3I_SCOPE|H_aug-H_ref/2_positive_definite_on_every_charged_tangent_sector|D3F_fixtures=both|c=1/2"
          "|neutral_sector=D3G|uniform_background_floor=OPEN|continuum=OPEN|json=0")


if __name__ == "__main__":
    main()
