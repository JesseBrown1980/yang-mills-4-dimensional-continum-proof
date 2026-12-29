#!/usr/bin/env python3
"""Review 131: replay of the certificate for H_aug >= H_ref / 10 at fine angles up to 1/40 on the block-local Coulomb slice.

window131.py checks the table: every splitting and the final window matrix.  recon131.py repeats all of it without shared
code and derives the first-order forms another way, but it takes the second-order allowances from the note, so it does not
check them.  One of them, the charge of a square across two faces, was wrong in both programs until 29 December 2026; it is
tested here with exact integers.  The table came from a floating-point search on which nothing depends.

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
    ("window131.py", "a62d77231a4da97c63c0abd480671d1676e6a8ecdc08ddaa7ee534254a6230c1", "EXPECTED-YM4-R131-WINDOW-REV2-20261229.hbp", "e3bd404103130e8f75ece9839dca558aef40d1ec9feb924cc0dea89e5ce73e99"),
    ("recon131.py", "9806de11ddcaf83ea6225c8982dd62811924956dbb7803d325032707493e0bc8", "EXPECTED-YM4-R131-RECON-REV2-20261229.hbp", "171ceae87d5f31cd2ab0c8e4d5e793f06bd80aca7337456f4b9cbf4ad1d5554b"),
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


def two_faces():
    """one square across two faces, components orthogonal to its axis, at the angle 2 atan(1/80) < 1/40: D2S - (11/100) F2 + charge on every link.
    Hermitian 4 x 4 matrices over the Gaussian integers, tested by their leading minors.  The charge 1/40 of the first version must fail."""
    n, c, s = 6401, 6399, 160                                    # cos = c/n, sin = s/n
    need(c * c + s * s == n * n, "unit")

    def mul(x, y):
        return x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0]

    def minors(p, q):
        """leading minors of 400 n^2 q (D2S - (11/100) F2 + p/q)"""
        e = [[None] * 4 for _ in range(4)]
        z = (c * c - s * s, -2 * c * s)                          # n^2 e^(-2 i theta)
        for i in range(4):
            e[i][i] = (400 * q * c * n - 44 * q * n * n + 400 * n * n * p, 0)
            for j in range(i + 1, 4):
                h = j - i
                re = 400 * q * c * n - 11 * q * ((4 - h) * n * n + h * z[0])
                im = -400 * q * s * n - 11 * q * h * z[1]
                e[i][j], e[j][i] = (re, im), (re, -im)

        def det(m):
            if len(m) == 1:
                return m[0][0]
            t = (0, 0)
            for k, x in enumerate(m[0]):
                y = mul(x, det([r[:k] + r[k + 1:] for r in m[1:]]))
                t = (t[0] - y[0], t[1] - y[1]) if k % 2 else (t[0] + y[0], t[1] + y[1])
            return t
        d = [det([r[:k] for r in e[:k]]) for k in (1, 2, 3, 4)]
        need(all(x[1] == 0 for x in d), "hermitian")
        return [x[0] for x in d]
    need(min(minors(21, 800)) > 0, "charge across two faces")
    need(min(minors(1, 40)) < 0, "the charge of the first version has to fail")
    print("R131_TWO_FACES|angle=2atan(1/80)|charge=21/800:POSITIVE|charge_of_the_first_version=1/40:REJECTED|json=0", flush=True)


def main():
    need(sys.argv[1:] == [], "no arguments")
    table = BOX / TABLE[0]
    need(digest(table.read_bytes()) == TABLE[1], "pin " + TABLE[0])
    for prog, pw, rec, rw in PAIRS:
        need(digest((BOX / prog).read_bytes()) == pw, "pin " + prog)
        need(digest((ATLAS / rec).read_bytes()) == rw, "pin " + rec)
    print("R131_PINS|programs=2|tables=1|receipts=2|solver_in_the_check=NONE|table_found_by=NUMERICAL_SEARCH|json=0", flush=True)
    two_faces()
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
          "|backgrounds=EVERY_CONSTRAINED_STATIONARY|evidence=WRITTEN_PROOF_WITH_INTEGER_CERTIFICATE|new_bounds_read_by=A_SECOND_AI_AGENT_OF_THE_SAME_KIND_20261229|corrected=20261229"
          "|human_review=NONE|external_review=NONE|json=0")
    print("R131_SCOPE|no_status_change=YES|node=YM4-FORTIETH-R131|YM4-27S=OPEN_AT_1/30|R130_2/5_AT_1/90=UNCHANGED|YM4-27=OPEN|YM4-Q10=OPEN"
          "|R94=CONDITIONAL|R89=CONDITIONAL|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
