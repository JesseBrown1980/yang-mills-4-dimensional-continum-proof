#!/usr/bin/env python3
"""Review 130: replay of the certificate that carries the uniform floor of Review 129 from angles 1/100 to 1/90.

Proposed by the operator's AI on 28 December 2026 in its second reading of Review 129, read and recomputed here by
the AI that wrote Review 129.  window130.py is the program of Review 129 with retraced links cancelled first.
full130.py rebuilds the matrices of both reviews another way and tests them without reflection symmetry.

YM4-27S asks for this at 1/30 and stays OPEN.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATLAS = ROOT / "docs" / "certificate-atlas"
BOX = ROOT / "tests" / "review130"
PAIRS = (
    ("window130.py", "fa75f09b38ad93304fe9fade6c2a11eca17a352476a4ac9adb662c9c42552b2e", "EXPECTED-YM4-R130-WINDOW-20261228.hbp", "a93ee8372ec8f1c1b13b5cfb9e91f9265bbc5cd8266729e41f294a1e2de9c14b"),
    ("full130.py", "485c6bf1ab9fb83299d10ae2749d332a8617f70983b325a67673c71b5366b980", "EXPECTED-YM4-R130-FULL-20261228.hbp", "530b174ee0df9890aa1d210222fed743a148a87fdd3cd460f61e9359412dd848"),
)
# Digests of the rounded arrays that the second reader's own program carries.
SEALS = (
    ("full130.py", "f33faedffc38e4d7d2c41df970ac22da73f0c2bcd92b1ea4df56366025e2880e | review129 full form 1/100"),
    ("full130.py", "7d5b48142e97e99426171f51fae398daeae92f19e9f1647a441752a9b2a8d0ab | review129 floor 1/100"),
    ("full130.py", "e9309d8c57d315657e1838313550ec9cb1c8c2e98cef1c6198f1af2471be9403 | review130 full form 1/90"),
    ("window130.py", "e9309d8c57d315657e1838313550ec9cb1c8c2e98cef1c6198f1af2471be9403"),
)
# Each change makes a stated claim false.
MUTATIONS = (
    ("window130.py", "out[-1] == (l, -s)", "out[-1][0] == l + 1", "cancellation changed the mean or the pair form"),
    ("window130.py", "STRETCH = (101, 100)", "STRETCH = (126, 125)", "frame stretch"),
    ("window130.py", "DELTA = (1, 90)", "DELTA = (1, 89)", "link shares"),
    ("window130.py", "(3, (0, 1, 1)): (1294, 20),", "(3, (0, 1, 1)): (1284, 20),", "square shares"),
    ("window130.py", "return (top, low), (6", "return (2 * top, low), (6", "pivot not positive"),
    ("window130.py", '"mean": 744', '"mean": 74', "pivot not positive"),
    ("full130.py", "kept[-1] == (i, -s)", "kept[-1] == (i, s)", "shortened words"),
    ("full130.py", "AT_90, short, 90, (101, 100)", "AT_90, short, 89, (101, 100)", "shares"),
    ("full130.py", "AT_90, short, 90, (101, 100)", "AT_90, kept, 90, (101, 100)", "pivot not positive"),
    ("full130.py", "sine = 16 * whole", "sine = 4 * whole", "additive Wilson bound"),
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
    print("R130_PINS|programs=2|receipts=2|solver_in_the_check=NONE|table_found_by=THE_PROPOSER_NUMERICAL_SEARCH|json=0")
    for prog, _, rec, _ in PAIRS:
        for optimize in (False, True):
            code, out, _ = run(BOX / prog, optimize)
            need(code == 0 and out == (ATLAS / rec).read_bytes(), "replay %s %s" % (prog, optimize))
    print("R130_REPLAY|outputs=4|programs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")
    text = {prog: (ATLAS / rec).read_text() for prog, _, rec, _ in PAIRS}
    for prog, seal in SEALS:
        need(text[prog].count("ARRAYS sha256=" + seal) == 1, "seal " + seal)
    print("R130_AGREEMENT|arrays=3|digests_as_recorded_by_the_proposer=YES|shared_code=NONE|json=0")
    rejected = 0
    for name, old, new, expected in MUTATIONS:
        source = (BOX / name).read_text()
        need(source.count(old) == 1, "mutation site " + name + " " + old)
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "bad.py"
            bad.write_text(source.replace(old, new))
            code, _, err = run(bad)
            need(code != 0 and err.decode().rstrip().endswith("ValueError: " + expected),
                 "mutation " + name + " " + new + " " + err.decode()[-200:])
            rejected += 1
    raw = bytearray((ATLAS / PAIRS[0][2]).read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != PAIRS[0][3]
    need(rejected == 11, "control count")
    print("R130_CONTROLS|mutations=10|tampers=1|rejected=%d|json=0" % rejected)
    print("R130_THEOREM|U90=HAUG_AT_LEAST_2/5_HREF_PLUS_1/9000_|T.|^2|angles_at_most=1/90|slice=BLOCK_LOCAL_COULOMB"
          "|form=FOUR_CORNER_AVERAGE|backgrounds=EVERY_CONSTRAINED_STATIONARY|WPLUS=D2S_AT_LEAST_F2_MINUS_(6d+12d^2)|a|^2"
          "|floor_1/5_STAYS_AT_1/100|evidence=WRITTEN_PROOF_WITH_INTEGER_CERTIFICATE|read_by=TWO_AIS|human_review=NONE"
          "|external_review=NONE|json=0")
    print("R130_SCOPE|no_status_change=YES|node_added=NO|YM4-27S=OPEN_AT_1/30|YM4-27=OPEN|YM4-Q10=OPEN|R94=CONDITIONAL"
          "|R89=CONDITIONAL|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
