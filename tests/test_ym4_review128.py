#!/usr/bin/env python3
"""Review 128: replay of the finite checks behind the block-local Coulomb locality note.

Result A: for every background with all fine plaquette angles at most 1/30 the four-corner reference form in the
block-local Coulomb slice has floor 1/106, and floor 1/400 with exponential weights at t = 201/200.
Result B is conditional on H_aug >= rho * H_ref, which is not established.

ym4_coulomb_locality.py was supplied by the operator with the note and is byte-identical to what he sent.
review128/own128.py was written afterwards, from the note's definitions, and shares no code with it.
Neither program checks the analytic steps.  Those were read line by line; the note records by whom.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATLAS = ROOT / "docs" / "certificate-atlas"
PAIRS = (
    ("ym4_coulomb_locality.py", "76691d9c38b8429d2818be628bedb5bb2ea67680f2428b0e90660078b7f71ab3",
     "EXPECTED-YM4-COULOMB-LOCALITY-20261227.hbp", "1e3738ff807670b145e1586105b0de43c5a99ec28260b554c1937635c4019c89"),
    ("review128/own128.py", "2bb8969c31dde95c4bc3bc48926d335ea4c80d943c3e3a457e441e11f5e1c5a9",
     "EXPECTED-YM4-R128-OWN-20261227.hbp", "c03c8a71aa878602255ed7393fa1901fec8c85870e728c080a5f56f8d32707c5"),
)
# The same quantity as printed by each program.  They were computed in different ways.
AGREE = (
    ("pivots=80", "pivots=80"),
    ("gram_diag=2809728 gram_off=2529792", "gram=2809728/2529792 over 1944^2"),
    ("max_incidence=1992/1944", "largest=1992/1944"),
    ("faces=216,216,54 offsets=33 max_distance=2", "216/216/54 on 1/2/4 blocks | offsets=33 | range=2"),
    ("transverse_floor=2", "curl*curl+2*grad*grad^*-2 is semidefinite on 216 links"),
    ("D3M_moments=matched", "whole=2556288 suffix=496512/359424/249984/168192 over 46656"),
    ("uniform_augmented_floor=OPEN YM4-27S=OPEN", "YM4-27S OPEN | the comparison Haug >= rho*Href is not established"),
)
# Each change makes a stated claim false.
MUTATIONS = (
    ("ym4_coulomb_locality.py", "(4, 0): 1623}", "(4, 0): 1323}", "rooted witness"),
    ("ym4_coulomb_locality.py", "need(len(word) <= 11,", "need(len(word) <= 10,", "path length"),
    ("ym4_coulomb_locality.py", "need(8*85**2 <= den,", "need(9*85**2 <= den,", "raw inverse <=8/7"),
    ("ym4_coulomb_locality.py", "need(4*14*16 < d*d", "need(9*14*16 < d*d", "total error <31/100"),
    ("review128/own128.py", "out[p][q] += level * u * v", "out[p][q] += 0 * u * v", "indefinite at a zero pivot"),
    ("review128/own128.py", "abs(3 + h[b] - height(left, b))", "abs(4 + h[b] - height(left, b))", "whole-path area"),
    ("review128/own128.py", "row[base, a] += 2 * share", "row[base, a] += 3 * share", "occurrence Gram"),
    ("review128/own128.py", "lift < 75 * 1944 * 1944", "lift < 74 * 1944 * 1944", "internal lift below 75"),
    ("review128/own128.py", "up(36 * ONE, 2 * d * d)", "up(49 * ONE, 2 * d * d)", "frame length 49/50"),
    ("review128/own128.py", "up(root_up(120), 4 * d)", "up(root_up(120), 2 * d)", "inner floor 9/10"),
    ("review128/own128.py", "2 * root_up(14) + root_up(3)", "3 * root_up(14) + root_up(3)", "crossing slope 31/100"),
    ("review128/own128.py", "up(27 * 6 * 11 * 1992 * kappa", "up(27 * 12 * 11 * 1992 * kappa", "augmented cap 400"),
)


def need(ok, label):
    if not ok:
        raise ValueError(label)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    out = subprocess.run(cmd, capture_output=True, timeout=900)
    return out.returncode, out.stdout, out.stderr


def main():
    need(sys.argv[1:] == [], "no arguments")
    for prog, pw, rec, rw in PAIRS:
        need(digest((ROOT / "tests" / prog).read_bytes()) == pw, "pin " + prog)
        need(digest((ATLAS / rec).read_bytes()) == rw, "pin " + rec)
    print("R128_PINS|programs=2|receipts=2|supplied_program_byte_identical_to_upload=YES|solver=NONE|json=0")
    for prog, _, rec, _ in PAIRS:
        for optimize in (False, True):
            code, out, _ = run(ROOT / "tests" / prog, optimize)
            need(code == 0 and out == (ATLAS / rec).read_bytes(), "replay %s %s" % (prog, optimize))
    print("R128_REPLAY|outputs=4|programs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")
    supplied, own = [(ATLAS / rec).read_text() for _, _, rec, _ in PAIRS]
    for left, right in AGREE:
        need(left in supplied and right in own, "agreement " + left)
    print("R128_AGREEMENT|quantities=%d|shared_code=NONE|json=0" % len(AGREE))
    rejected = 0
    for name, old, new, expected in MUTATIONS:
        source = (ROOT / "tests" / name).read_text()
        need(source.count(old) == 1, "mutation site " + name + " " + old)
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "bad.py"
            bad.write_text(source.replace(old, new))
            code, _, err = run(bad)
            need(code != 0 and expected.encode() in err, "mutation " + name + " " + old)
            rejected += 1
    raw = bytearray((ATLAS / PAIRS[1][2]).read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != PAIRS[1][3]
    need(rejected == 13, "control count")
    print("R128_CONTROLS|mutations=12|tampers=1|rejected=%d|json=0" % rejected)
    print("R128_THEOREM|A=REFERENCE_FLOOR_1/106_AND_WEIGHTED_FLOOR_1/400_AT_T_201/200|angles_at_most=1/30"
          "|slice=BLOCK_LOCAL_COULOMB|form=FOUR_CORNER_AVERAGE|coarse_side=EVEN_AND_AT_LEAST_4"
          "|B=CONDITIONAL_ON_HAUG_AT_LEAST_RHO_HREF|evidence=WRITTEN_PROOF_WITH_CERTIFIED_ARITHMETIC"
          "|human_review=NONE|external_review=NONE|json=0")
    print("R128_SCOPE|no_status_change=YES|node_added=NO|YM4-27S=OPEN|YM4-27=OPEN|YM4-Q10=OPEN|R94=CONDITIONAL"
          "|R89=CONDITIONAL|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
