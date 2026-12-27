#!/usr/bin/env python3
"""Review 129: replay of the window certificate behind the uniform floor at fine angles up to 1/100.

Theorem U: on the block-local Coulomb slice, at every constrained stationary background whose fine plaquette
angles are at most 1/100, H_aug >= (2/5) H_ref.  The certificate is one exact matrix inequality on two
neighbouring blocks.  The programs prove the matrix inequality and its inputs; the note proves that it is enough.

YM4-27S asks for this at 1/30 and stays OPEN.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATLAS = ROOT / "docs" / "certificate-atlas"
BOX = ROOT / "tests" / "review129"
PAIRS = (
    ("window129.py", "3f06e2df04a80e61c1d400460f602c1b500708f961cfabcb101c0a23365cee74", "EXPECTED-YM4-R129-WINDOW-20261227.hbp", "8db2db64723b145350e3efe51bf28d9fdc39c654d85e4da891334c3928e1253c"),
    ("inputs129.py", "926f924d214eb0e878487bce2c479ac13a4c8fe9ac03fa11d826b731fca070a7", "EXPECTED-YM4-R129-INPUTS-20261227.hbp", "e322d9bf802f713196961a2ed91ba5108153af4a4436a99a3340e10e2f765281"),
)
# Lines that both programs must print, from different computations.
SHARED = ("FRAME deviations:", "PROBE 0", "PROBE 1", "PROBE 2")
# Each change makes a stated claim false.
MUTATIONS = (
    ("window129.py", "return (top, low), (6 * p * q + 18 * p * p, q * q)", "return (3 * top, low), (6 * p * q + 18 * p * p, q * q)", "pivot not positive"),
    ("window129.py", "return (top, low), (6 * p * q + 18 * p * p, q * q)", "return (top, low), (12 * p * q + 18 * p * p, q * q)", "link shares"),
    ("window129.py", "STRETCH = (126, 125)", "STRETCH = (201, 200)", "frame stretch"),
    ("window129.py", "DELTA = (1, 100)", "DELTA = (1, 30)", "small chord"),
    ("window129.py", "(3, (0, 1, 1)): (1294, 20),", "(3, (0, 1, 1)): (1194, 20),", "square shares"),
    ("window129.py", "(3 * area + 20)", "(300 * area + 2000)", "pivot not positive"),
    ("window129.py", "w * (160 + min(3 * whole", "w * (160 + 40 * min(3 * whole", "pivot not positive"),
    ("window129.py", "need(outer == 54 and worst == 180", "need(outer == 54 and worst == 72", "face counts"),
    ("window129.py", "error[l] += total * v", "error[l] += 90 * total * v", "pivot not positive"),
    ("inputs129.py", "b2 = 144 * size", "b2 = 0 * size", "Wilson bound"),
    ("inputs129.py", "need(worst == 12", "need(worst == 9", "swap bound"),
    ("inputs129.py", "a2 = 16 * whole * whole * size * size * sine", "a2 = 4 * whole * whole * size * size * sine", "Wilson bound"),
)


def need(ok, label):
    if not ok:
        raise ValueError(label)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    out = subprocess.run(cmd, capture_output=True, timeout=1800)
    return out.returncode, out.stdout, out.stderr


def main():
    need(sys.argv[1:] == [], "no arguments")
    for prog, pw, rec, rw in PAIRS:
        need(digest((BOX / prog).read_bytes()) == pw, "pin " + prog)
        need(digest((ATLAS / rec).read_bytes()) == rw, "pin " + rec)
    print("R129_PINS|programs=2|receipts=2|solver_in_the_check=NONE|table_found_by=FLOATING_POINT_SEARCH_OUTSIDE|json=0")
    for prog, _, rec, _ in PAIRS:
        for optimize in (False, True):
            code, out, _ = run(BOX / prog, optimize)
            need(code == 0 and out == (ATLAS / rec).read_bytes(), "replay %s %s" % (prog, optimize))
    print("R129_REPLAY|outputs=4|programs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")
    left, right = [(ATLAS / rec).read_text().splitlines() for _, _, rec, _ in PAIRS]
    for head in SHARED:
        a = [line for line in left if line.startswith(head)]
        need(len(a) == 1 and a == [line for line in right if line.startswith(head)], "agreement " + head)
    print("R129_AGREEMENT|lines=%d|shared_code=NONE|json=0" % len(SHARED))
    rejected = 0
    for name, old, new, expected in MUTATIONS:
        source = (BOX / name).read_text()
        need(source.count(old) == 1, "mutation site " + name + " " + old)
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "bad.py"
            bad.write_text(source.replace(old, new))
            code, _, err = run(bad)
            need(code != 0 and expected.encode() in err, "mutation " + name + " " + new + " " + err.decode()[-200:])
            rejected += 1
    raw = bytearray((ATLAS / PAIRS[0][2]).read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != PAIRS[0][3]
    need(rejected == 13, "control count")
    print("R129_CONTROLS|mutations=12|tampers=1|rejected=%d|json=0" % rejected)
    print("R129_THEOREM|U=HAUG_AT_LEAST_2/5_HREF|angles_at_most=1/100|slice=BLOCK_LOCAL_COULOMB|form=FOUR_CORNER_AVERAGE"
          "|backgrounds=EVERY_CONSTRAINED_STATIONARY|W=WILSON_LOSS_AT_MOST_(6d+18d^2)|a|^2_AT_ANY_ANGLE"
          "|floor=HREF_AT_LEAST_1/5_|Tz|^2_AT_1/100|evidence=WRITTEN_PROOF_WITH_INTEGER_CERTIFICATE"
          "|second_reader=NONE|human_review=NONE|external_review=NONE|json=0")
    print("R129_SCOPE|no_status_change=YES|node_added=NO|YM4-27S=OPEN_AT_1/30|YM4-27=OPEN|YM4-Q10=OPEN|R94=CONDITIONAL"
          "|R89=CONDITIONAL|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
