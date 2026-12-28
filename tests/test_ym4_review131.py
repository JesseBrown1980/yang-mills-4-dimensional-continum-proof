#!/usr/bin/env python3
"""Review 131: replay of the certificate for H_aug >= H_ref / 10 at fine angles up to 1/40 on the block-local Coulomb slice.

window131.py checks the table: every splitting and the final window matrix.  recon131.py repeats all of it without shared
code and derives the first-order forms another way.  The table came from a floating-point search on which nothing depends.

YM4-27S asks for this at 1/30 and stays OPEN.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATLAS = ROOT / "docs" / "certificate-atlas"
BOX = ROOT / "tests" / "review131"
TABLE = ("table131.txt", "d8d6f903c4c7fd277d5e09d5b25a714647314c218094807983d5bc5bb89b9581")
PAIRS = (
    ("window131.py", "e408e5fbcd8f37d8c035c23c5323084d29573fcc6b3d6a11932baa5a23b7438a", "EXPECTED-YM4-R131-WINDOW-20261228.hbp", "0f8ba3ca7f01d31fd72b44e0656239004e96451d845d9d1d8a085bfa87c915c7"),
    ("recon131.py", "beb22b8ea3ff01cf7f22365ec9c5d194877d53e64665606367d3380758d725d7", "EXPECTED-YM4-R131-RECON-20261228.hbp", "8a00a642da2332040495c134298f61fc811c6493906536dd2efaf3a7ed0ddd8a"),
)
# Each change makes a claim or a bound wrong.  The last entry tells whether the fast path without the splitting tests is enough.
MUTATIONS = (
    ("window131.py", "v = SIGN[i] * SIGN[j] * s.sq[r] * (UNIT", "v = -SIGN[i] * SIGN[j] * s.sq[r] * (UNIT", "plaquette splitting 0", False),
    ("window131.py", "k: 2 if tgt[k] == o else -2}", "k: 1 if tgt[k] == o else -1}", "plaquette splitting 0", False),
    ("window131.py", "rat(54 * INV + 72, INV * INV)", "rat(57 * INV + 72, INV * INV)", "pair splitting 0", False),
    ("window131.py", "[[8 * v for v in r] for r in base]", "[[7 * v for v in r] for r in base]", "lending adds up to zero", True),
    ("window131.py", "INV = 40 ", "INV = 39 ", "return constant", True),
    ("window131.py", "goal = rat(1, 10)", "goal = rat(3, 20)", "reference share", True),
    ("window131.py", "SIGN = (1, 1, -1, -1)", "SIGN = (1, 1, 1, -1)", "oriented square", True),
    ("window131.py", "word[-1] == (e, -s)", "word[-1] == (e, s)", "second moment", True),
    ("window131.py", "t = acc[i][i] if i == j else acc[i][j] + acc[j][i]", "t = 2 * acc[i][i] if i == j else 2 * acc[i][j] + 2 * acc[j][i]", "window", True),
    ("window131.py", "rat(s.taylor[i], 32 * WHOLE)", "rat(9 * s.taylor[i], 32 * WHOLE)", "window", True),
    ("recon131.py", "return k, s * t * (1 if i < j else -1), g", "return k, s * t, g", "link strips", False),
    ("recon131.py", "r[f] += t * w0\n                        e +=", "r[f] -= t * w0\n                        e +=", "site strips", False),
)
# Damage to the table itself.
SPOILS = (
    ("surplus|2000000000", "surplus|3000000000", "window", True),
    ("squares|1000000 ", "squares|1000001 ", "face share", True),
)


def need(ok, label):
    if not ok:
        raise ValueError(label)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def run(script, table, optimize=False, fast=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script), str(table)] + (["--window-only"] if fast else [])
    out = subprocess.run(cmd, capture_output=True, timeout=5400)
    return out.returncode, out.stdout, out.stderr


def main():
    need(sys.argv[1:] == [], "no arguments")
    table = BOX / TABLE[0]
    need(digest(table.read_bytes()) == TABLE[1], "pin " + TABLE[0])
    for prog, pw, rec, rw in PAIRS:
        need(digest((BOX / prog).read_bytes()) == pw, "pin " + prog)
        need(digest((ATLAS / rec).read_bytes()) == rw, "pin " + rec)
    print("R131_PINS|programs=2|tables=1|receipts=2|solver_in_the_check=NONE|table_found_by=NUMERICAL_SEARCH|json=0", flush=True)
    for prog, _, rec, _ in PAIRS:
        for optimize in ((False, True) if prog == "window131.py" else (False,)):
            code, out, _ = run(BOX / prog, table, optimize)
            need(code == 0 and out == (ATLAS / rec).read_bytes(), "replay %s %s" % (prog, optimize))
    print("R131_REPLAY|outputs=3|programs=2|shared_code=NONE|receipt_byte_identical=YES|json=0", flush=True)
    rejected = 0
    for name, old, new, expected, fast in MUTATIONS:
        source = (BOX / name).read_text()
        need(source.count(old) == 1, "mutation site " + name + " " + old)
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "bad.py"
            bad.write_text(source.replace(old, new))
            code, _, err = run(bad, table, fast=fast)
            need(code != 0 and err.decode().rstrip().endswith("Error: " + expected), "mutation " + new + " " + err.decode()[-200:])
            rejected += 1
    text = table.read_text()
    for old, new, expected, fast in SPOILS:
        need(text.count(old) == 1, "table site " + old)
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "bad.txt"
            bad.write_text(text.replace(old, new))
            code, _, err = run(BOX / "window131.py", bad, fast=fast)
            need(code != 0 and err.decode().rstrip().endswith("Error: " + expected), "table " + new + " " + err.decode()[-200:])
            rejected += 1
    need(rejected == 14, "control count")
    print("R131_CONTROLS|mutations=12|tampered_tables=2|rejected=%d|json=0" % rejected)
    print("R131_THEOREM|U40=HAUG_AT_LEAST_1/10_HREF|angles_at_most=1/40|slice=BLOCK_LOCAL_COULOMB|form=FOUR_CORNER_AVERAGE"
          "|backgrounds=EVERY_CONSTRAINED_STATIONARY|evidence=WRITTEN_PROOF_WITH_INTEGER_CERTIFICATE|new_bounds_read_by=NOBODY_YET"
          "|human_review=NONE|external_review=NONE|json=0")
    print("R131_SCOPE|no_status_change=YES|node_added=NO|YM4-27S=OPEN_AT_1/30|R130_2/5_AT_1/90=UNCHANGED|YM4-27=OPEN|YM4-Q10=OPEN"
          "|R94=CONDITIONAL|R89=CONDITIONAL|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
