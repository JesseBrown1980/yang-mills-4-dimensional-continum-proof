#!/usr/bin/env python3
"""Review 134: replay of the certificate for H_aug >= H_ref / 10 at fine angles up to 1/36 on the block-local Coulomb slice.

window134.py checks the table: every splitting and the final window matrix.  recon134.py repeats all of it without shared
code and derives the first-order forms another way, but it takes the second-order allowances from the note of Review 131, so
it does not check them.  The charge of a square across two faces and the return constant 113/100 are tested here with exact integers.  The table came from a
floating-point search on which nothing depends.

YM4-27S asks for this at 1/30 and stays OPEN.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATLAS = ROOT / "docs" / "certificate-atlas"
BOX = ROOT / "tests" / "review134"
TABLE = ("table134.txt", "634385014a3c19afab517ac30933b58c67938184c13ab387cb3a4ca267baf716")
PAIRS = (
    ("window134.py", "46c62c1c95a985ba39d36fc684dea5b75efeb14f224f0891ac6a4a0351d2c284", "EXPECTED-YM4-R134-WINDOW-20261230.hbp", "8bafd33f7ca0eb2d87d54c42cb7ea3be3d423638e5605de985bf2a719d3ec490"),
    ("recon134.py", "cdbd25c2aafccf2dccf545a3e4733442c4586c4e436ea28adbbd269f82d94704", "EXPECTED-YM4-R134-RECON-20261230.hbp", "c2b4b99d34bba70ca764ffa026bc50a6bf54a006dd090362db6624f4cfa77c47"),
)
# Each change makes a claim or a bound wrong.  The last entry tells whether the fast path without the splitting tests is enough.
MUTATIONS = (
    ("window134.py", "v = SIGN[i] * SIGN[j] * s.sq[r] * (UNIT", "v = -SIGN[i] * SIGN[j] * s.sq[r] * (UNIT", "plaquette splitting 0", False),
    ("window134.py", "k: 2 if tgt[k] == o else -2}", "k: 1 if tgt[k] == o else -1}", "plaquette splitting 0", False),
    ("window134.py", "rat(54 * INV + 72, INV * INV)", "rat(57 * INV + 72, INV * INV)", "pair splitting 0", False),
    ("window134.py", "[[8 * v for v in r] for r in base]", "[[7 * v for v in r] for r in base]", "lending adds up to zero", True),
    ("window134.py", "INV = 36 ", "INV = 29 ", "return constant", True),
    ("window134.py", "kappa = rat(113, 100)", "kappa = rat(9, 4)", "window", True),
    ("window134.py", "goal = rat(1, 10)", "goal = rat(1, 8)", "reference share", True),
    ("window134.py", "SIGN = (1, 1, -1, -1)", "SIGN = (1, 1, 1, -1)", "oriented square", True),
    ("window134.py", "word[-1] == (e, -s)", "word[-1] == (e, s)", "second moment", True),
    ("window134.py", "t = acc[i][i] if i == j else acc[i][j] + acc[j][i]", "t = 2 * acc[i][i] if i == j else 2 * acc[i][j] + 2 * acc[j][i]", "window", True),
    ("window134.py", "rat(s.taylor[i], 32 * WHOLE)", "rat(9 * s.taylor[i], 32 * WHOLE)", "window", True),
    ("recon134.py", "return k, s * t * (1 if i < j else -1), g", "return k, s * t, g", "link strips", False),
    ("recon134.py", "r[f] += t * w0\n                        e +=", "r[f] -= t * w0\n                        e +=", "site strips", False),
)
# Damage to the table itself.
SPOILS = (
    ("window134.py", "surplus|250000000", "surplus|1000000000", "window", True),
    ("window134.py", "squares|1000000 ", "squares|1000001 ", "face share", True),
    ("window134.py", "reference|125 1000", "reference|95 1000", "reference share", True),
    ("recon134.py", "reference|125 1000", "reference|95 1000", "reference share", False),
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
    """one square across two faces, components orthogonal to its axis, at the angle 2 atan(1/72) < 1/36: D2S - (1/8) F2 + charge on every link.
    Hermitian 4 x 4 matrices over the Gaussian integers, tested by their leading minors.  The angle alone, 1/36, is not enough and must fail."""
    n, c, s = 5185, 5183, 144                                    # cos = c/n, sin = s/n
    need(c * c + s * s == n * n, "unit")

    def mul(x, y):
        return x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0]

    def minors(p, q):
        """leading minors of 32 n^2 q (D2S - (1/8) F2 + p/q)"""
        e = [[None] * 4 for _ in range(4)]
        z = (c * c - s * s, -2 * c * s)                          # n^2 e^(-2 i theta)
        for i in range(4):
            e[i][i] = (32 * q * c * n - 4 * q * n * n + 32 * n * n * p, 0)
            for j in range(i + 1, 4):
                h = j - i
                re = 32 * q * c * n - q * ((4 - h) * n * n + h * z[0])
                im = -32 * q * s * n - q * h * z[1]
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
    need(min(minors(19, 648)) > 0, "charge across two faces")
    need(min(minors(1, 36)) < 0, "the angle alone has to fail")
    print("R134_TWO_FACES|angle=2atan(1/72)|charge=19/648:POSITIVE|angle_alone=1/36:REJECTED|json=0", flush=True)


def return_constant():
    """|w| <= (113/100)|b| for every angle up to 1/36: the test of the reading of 28 December, section 2, in exact integers.
    With u = angle^2, Young parameter y/100 and R = 50/k:  L = 1 - y/100 - 0.0849 + ((100/y - 1) 3.06^2 - 16) u,  C = 0.0849 - (100/y - 1) 3.06^2 u - (y/100) R^2,
    and L > 0, C > 0, L C > 16 R^2 u are needed on 0 <= u <= 1/1296.  L and C are linear and L C - 16 R^2 u is concave in u, so the two ends are enough."""
    grid = 36 * 36

    def holds(k, y):
        slope = (100 - y) * 93636
        if not (slope > 160000 * y and 50 * 100 * 36 > 306 * k):          # concave; R > 3.06 / 36
            return False
        for m in (0, 1):
            low = y * grid * (9151 - 100 * y) + m * (slope - 160000 * y)
            top = 849 * y * grid * k * k - m * slope * k * k - 250000 * y * y * grid
            if not (low > 0 and top > 0 and low * top > 40000 * m * 10 ** 8 * y * y * grid):
                return False
        return True
    need(holds(113, 23), "return constant 113/100")
    need(not any(holds(96, y) for y in range(1, 100)), "96/100 has to fail")
    print("R134_RETURN|kappa=113/100:HOLDS_UP_TO_1/36|young=23/100|kappa=96/100:REJECTED|json=0", flush=True)


def main():
    need(sys.argv[1:] == [], "no arguments")
    table = BOX / TABLE[0]
    need(digest(table.read_bytes()) == TABLE[1], "pin " + TABLE[0])
    for prog, pw, rec, rw in PAIRS:
        need(digest((BOX / prog).read_bytes()) == pw, "pin " + prog)
        need(digest((ATLAS / rec).read_bytes()) == rw, "pin " + rec)
    print("R134_PINS|programs=2|tables=1|receipts=2|solver_in_the_check=NONE|table_found_by=NUMERICAL_SEARCH|json=0", flush=True)
    two_faces()
    return_constant()
    for prog, _, rec, _ in PAIRS:
        for optimize in ((False, True) if prog == "window134.py" else (False,)):
            code, out, _ = run(BOX / prog, table, optimize)
            need(code == 0 and out == (ATLAS / rec).read_bytes(), "replay %s %s" % (prog, optimize))
    print("R134_REPLAY|outputs=3|programs=2|shared_code=NONE|receipt_byte_identical=YES|json=0", flush=True)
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
    for name, old, new, expected, fast in SPOILS:
        need(text.count(old) == 1, "table site " + old)
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "bad.txt"
            bad.write_text(text.replace(old, new))
            code, _, err = run(BOX / name, bad, fast=fast)
            need(code != 0 and err.decode().rstrip().endswith("Error: " + expected), "table " + name + " " + new + " " + err.decode()[-200:])
            rejected += 1
    need(rejected == 17, "control count")
    print("R134_CONTROLS|mutations=13|tampered_tables=4|rejected=%d|json=0" % rejected)
    print("R134_THEOREM|U36=HAUG_AT_LEAST_1/10_HREF|angles_at_most=1/36|slice=BLOCK_LOCAL_COULOMB|form=FOUR_CORNER_AVERAGE"
          "|backgrounds=EVERY_CONSTRAINED_STATIONARY|evidence=WRITTEN_PROOF_WITH_INTEGER_CERTIFICATE|estimates=THOSE_OF_R131|second_reader=A_SECOND_AI_AGENT_OF_THE_SAME_KIND_20261230"
          "|human_review=NONE|external_review=NONE|json=0")
    print("R134_SCOPE|no_status_change=YES|node=YM4-THIRTY-SIXTH-R134|YM4-27S=OPEN_AT_1/30|R130_2/5_AT_1/90=UNCHANGED|YM4-27=OPEN|YM4-Q10=OPEN"
          "|R94=CONDITIONAL|R89=CONDITIONAL|R131_1/10_AT_1/40=UNCHANGED|checked_range_in_beta=UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
