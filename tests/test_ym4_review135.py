#!/usr/bin/env python3
"""Review 135: replay of the certificate for H_aug >= H_ref / 100 at fine angles up to 1/33 on the block-local Coulomb slice.

window135.py checks the table: every splitting and the final window matrix.  recon135.py repeats all of it without shared
code and derives the first-order forms another way, but it takes the second-order allowances from the notes of Reviews 131 and 135,
so it does not check them.  The charge of a square across two faces and the return constant 113/100 are tested here with exact integers.  The table came from a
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
BOX = ROOT / "tests" / "review135"
TABLE = ("table135.txt", "643654f2b02bdedc10a907e37df46e473ad71db3bbc13b11e3bf9b5c772c7212")
PAIRS = (
    ("window135.py", "eb06b42ecc080a47993664fcaf8e2567736382def44c208f82556324110e2881", "EXPECTED-YM4-R135-WINDOW-20261230.hbp", "6dc26e51c8cd3acefcdd4f998db8017654137c08ed84af0f412e8d31a581f993"),
    ("recon135.py", "9a140ed1210a6f006a8f0bd0e06f929a55505fe970a8936421f52f3b3c19ed12", "EXPECTED-YM4-R135-RECON-20261230.hbp", "c030e1265cea2ed0d60d6dfaf916aa31df57ca2878f71d67134bb34b19343036"),
)
# Each change makes a claim or a bound wrong.  The last entry tells whether the fast path without the splitting tests is enough.
MUTATIONS = (
    ("window135.py", "v = SIGN[i] * SIGN[j] * s.sq[r] * (UNIT", "v = -SIGN[i] * SIGN[j] * s.sq[r] * (UNIT", "plaquette splitting 0", False),
    ("window135.py", "k: 2 if tgt[k] == o else -2}", "k: 1 if tgt[k] == o else -1}", "plaquette splitting 0", False),
    ("window135.py", "plus(rat(54), times(rat(99), big)", "plus(rat(57), times(rat(99), big)", "pair splitting 0", False),
    ("window135.py", "[[8 * v for v in r] for r in base]", "[[7 * v for v in r] for r in base]", "lending adds up to zero", True),
    ("window135.py", "INV = 33 ", "INV = 29 ", "return constant", True),
    ("window135.py", "INV = 33 ", "INV = 32 ", "window", True),
    ("window135.py", "goal = rat(1, 100)", "goal = rat(3, 200)", "reference share", True),
    ("window135.py", "SIGN = (1, 1, -1, -1)", "SIGN = (1, 1, 1, -1)", "oriented square", True),
    ("window135.py", "word[-1] == (e, -s)", "word[-1] == (e, s)", "second moment", True),
    ("window135.py", "t = acc[i][i] if i == j else acc[i][j] + acc[j][i]", "t = 2 * acc[i][i] if i == j else 2 * acc[i][j] + 2 * acc[j][i]", "window", True),
    ("window135.py", "rat(s.taylor[i], 32 * WHOLE)", "rat(9 * s.taylor[i], 32 * WHOLE)", "window", True),
    ("recon135.py", "return k, s * t * (1 if i < j else -1), g", "return k, s * t, g", "link strips", False),
    ("recon135.py", "r[f] += t * w0\n                        e +=", "r[f] -= t * w0\n                        e +=", "site strips", False),
)
# Damage to the table itself.
SPOILS = (
    ("surplus|100000000", "surplus|1000000000", "window", True),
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
    """one square across two faces, components orthogonal to its axis, at the angle 2 atan(1/66) < 1/33: D2S - (13/1000) F2 + charge on every link.
    Hermitian 4 x 4 matrices over the Gaussian integers, tested by their leading minors.  The angle alone, 1/33, is not enough and must fail."""
    n, c, s = 4357, 4355, 132                                    # cos = c/n, sin = s/n
    need(c * c + s * s == n * n, "unit")

    def mul(x, y):
        return x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0]

    def minors(p, q):
        """leading minors of 4000 n^2 q (D2S - (13/1000) F2 + p/q)"""
        e = [[None] * 4 for _ in range(4)]
        z = (c * c - s * s, -2 * c * s)                          # n^2 e^(-2 i theta)
        for i in range(4):
            e[i][i] = (4000 * q * c * n - 52 * q * n * n + 4000 * n * n * p, 0)
            for j in range(i + 1, 4):
                h = j - i
                re = 4000 * q * c * n - 13 * q * ((4 - h) * n * n + h * z[0])
                im = -4000 * q * s * n - 13 * q * h * z[1]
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
    need(min(minors(35, 1089)) > 0, "charge across two faces")
    need(min(minors(1, 33)) < 0, "the angle alone has to fail")
    print("R135_TWO_FACES|angle=2atan(1/66)|charge=35/1089:POSITIVE|angle_alone=1/33:REJECTED|json=0", flush=True)


def return_constant():
    """|w| <= (113/100)|b| for every angle up to 1/33: the test of the reading of 28 December, section 2, in exact integers.
    With u = angle^2, Young parameter y/100 and R = 50/k:  L = 1 - y/100 - 0.0849 + ((100/y - 1) 3.06^2 - 16) u,  C = 0.0849 - (100/y - 1) 3.06^2 u - (y/100) R^2,
    and L > 0, C > 0, L C > 16 R^2 u are needed on 0 <= u <= 1/1089.  L and C are linear and L C - 16 R^2 u is concave in u, so the two ends are enough."""
    grid = 33 * 33

    def holds(k, y):
        slope = (100 - y) * 93636
        if not (slope > 160000 * y and 50 * 100 * 33 > 306 * k):          # concave; R > 3.06 / 33
            return False
        for m in (0, 1):
            low = y * grid * (9151 - 100 * y) + m * (slope - 160000 * y)
            top = 849 * y * grid * k * k - m * slope * k * k - 250000 * y * y * grid
            if not (low > 0 and top > 0 and low * top > 40000 * m * 10 ** 8 * y * y * grid):
                return False
        return True
    need(holds(113, 23), "return constant 113/100")
    need(not any(holds(101, y) for y in range(1, 100)), "101/100 has to fail")
    print("R135_RETURN|kappa=113/100:HOLDS_UP_TO_1/33|young=23/100|kappa=101/100:REJECTED|json=0", flush=True)


def main():
    need(sys.argv[1:] == [], "no arguments")
    table = BOX / TABLE[0]
    need(digest(table.read_bytes()) == TABLE[1], "pin " + TABLE[0])
    for prog, pw, rec, rw in PAIRS:
        need(digest((BOX / prog).read_bytes()) == pw, "pin " + prog)
        need(digest((ATLAS / rec).read_bytes()) == rw, "pin " + rec)
    print("R135_PINS|programs=2|tables=1|receipts=2|solver_in_the_check=NONE|table_found_by=NUMERICAL_SEARCH|json=0", flush=True)
    two_faces()
    return_constant()
    for prog, _, rec, _ in PAIRS:
        for optimize in ((False, True) if prog == "window135.py" else (False,)):
            code, out, _ = run(BOX / prog, table, optimize)
            need(code == 0 and out == (ATLAS / rec).read_bytes(), "replay %s %s" % (prog, optimize))
    print("R135_REPLAY|outputs=3|programs=2|shared_code=NONE|receipt_byte_identical=YES|json=0", flush=True)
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
            code, _, err = run(BOX / "window135.py", bad, fast=fast)
            need(code != 0 and err.decode().rstrip().endswith("Error: " + expected), "table " + new + " " + err.decode()[-200:])
            rejected += 1
    need(rejected == 15, "control count")
    print("R135_CONTROLS|mutations=13|tampered_tables=2|rejected=%d|json=0" % rejected)
    print("R135_THEOREM|U33=HAUG_AT_LEAST_1/100_HREF|angles_at_most=1/33|slice=BLOCK_LOCAL_COULOMB|form=FOUR_CORNER_AVERAGE"
          "|backgrounds=EVERY_CONSTRAINED_STATIONARY|evidence=WRITTEN_PROOF_WITH_INTEGER_CERTIFICATE|estimates=THOSE_OF_R131_AND_A_SHARPER_MULTIPLIER_BOUND|second_reader=A_SECOND_AI_AGENT_OF_THE_SAME_KIND_20261230"
          "|human_review=NONE|external_review=NONE|json=0")
    print("R135_SCOPE|no_status_change=YES|node=YM4-THIRTY-THIRD-R135|YM4-27S=OPEN_AT_1/30|R130_2/5_AT_1/90=UNCHANGED|YM4-27=OPEN|YM4-Q10=OPEN"
          "|R94=CONDITIONAL|R89=CONDITIONAL|R131_1/10_AT_1/40=UNCHANGED|checked_range_in_beta=UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
