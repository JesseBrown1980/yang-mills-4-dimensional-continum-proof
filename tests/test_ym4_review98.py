#!/usr/bin/env python3
"""Review 98: replay and controls for the three laws YM4-MATRIX-R96 could only check on instances.

M5, the trace convexity step of Theorem B of YM4-BRIDGE-R89, is PROVED outright by a sum-of-squares identity,
and for every real symmetric T, which is weaker than the hypothesis Review 96 assumed; only an even first
exponent is covered. M3 and M4 are proved in the note and carried by per-instance integer certificates, the
first by an exact integer decomposition of a positive semidefinite matrix that signs the trace of a product
without a square root.

This closes the three laws that the scope of YM4-MATRIX-R96 records as checked only. That scope stands as the
record of what Review 96 itself established; it is not rewritten.

Written note: docs/certificate-atlas/NOTE-YM4-LAWS-R98-20261224.md. No status promotion; the checked
homogeneous endpoint stays at beta <= 17/50 and the continuum mass gap stays OPEN.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe PR #43, merged at 0dfb3b693282a465db9370399438b0b2f9588795.
Byte-identical: the program needed no change to pass the no-float gate.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review98"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "0dfb3b693282a465db9370399438b0b2f9588795"
PROGRAM = (BOX / "laws98.py", "a90079435865c75b7d3812ca9fd339270378216abe659b5c7ab63687e8c13d06")
RECEIPT = (ATLAS / "EXPECTED-YM4-R98-LAWS-20261224.hbp", "43c42fc6edbe7524565e49726c2030a50fe4cc8c46a91e519419dbdd244d360d")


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
    for path, want in (PROGRAM, RECEIPT):
        need(digest(path.read_bytes()) == want, "pin " + path.name)
    print("R98_PINS|source=Metatagging-data-for-a-Quantum-universe#43,merge=%s|programs=1|receipts=1"
          "|receipt_byte_identical_to_source=YES|program_change=NONE|solver=NONE|json=0" % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R98_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    lines = RECEIPT[0].read_text().splitlines()
    need(len(lines) == 7, "receipt lines")
    need("law=M5_TRACE_CONVEXITY|was=CHECKED_ON_INSTANCES|now=PROVED|evidence=SUM_OF_SQUARES_IDENTITY"
         "|first_exponent=EVEN_ONLY|positive_semidefiniteness_of_T=NOT_NEEDED|instances=1000"
         "|violations=0" in lines[0], "M5")
    need("law=M3_POWER_SUMS|was=CHECKED_ON_INSTANCES|now=CERTIFIED_PER_INSTANCE"
         "|evidence=INTEGER_POSITIVE_SEMIDEFINITE_DECOMPOSITION|instances=200|chain_steps=600"
         "|violations=0" in lines[1], "M3")
    need("law=M4_HOLDER|was=CHECKED_ON_INSTANCES|now=CERTIFIED"
         "|evidence=TANGENT_LINE_POSITIVE_COEFFICIENT_IDENTITY|exponents=3,5,7,9,11"
         "|smallest_coefficient=1|instances=400|violations=0" in lines[2], "M4")
    need("name=INTEGER_POSITIVE_SEMIDEFINITE_DECOMPOSITION" in lines[3]
         and "division=NONE|solver=NONE" in lines[3], "tool")
    need("R98_CONTROLS rejected=7/7" in lines[4], "controls")
    need("three_laws_of_R96_closed=M3,M4,M5|M5_even_first_exponent_only=YES" in lines[5], "scope")
    need("no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN" in lines[6], "endpoint")
    print("R98_LAWS|proved=M5_TRACE_CONVEXITY|certified_per_instance=M3_POWER_SUMS|certified=M4_HOLDER"
          "|total_instances=1600|violations=0|closes_the_checked_only_laws_of_YM4-MATRIX-R96=YES"
          "|M5_odd_first_exponent=NOT_COVERED|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = (
        ('need(left == right, "the sum-of-squares identity failed")',
         'need(left != right, "the sum-of-squares identity failed")',
         b"ArithmeticError: the sum-of-squares identity failed"),
        ("g, rest = 2*m, 2*p-2*m", "g, rest = 2*m+1, 2*p-2*m-1",
         b"ArithmeticError: the sum-of-squares identity failed"),
        ("need(total == scale*trace(product(p, q))", "need(total == scale*trace(product(q, q))",
         b"ArithmeticError: the decomposition does not reproduce the trace"),
        ("out = [(c*a, u) for c, u in out]", "out = [(c, u) for c, u in out]",
         b"ArithmeticError: the decomposition does not reproduce the trace"),
        ("gap = difference(times(identity(n), t), a)", "gap = difference(a, times(identity(n), t))",
         b"ArithmeticError: Tr A times the identity does not dominate A"),
        ("need(poly and min(poly.values()) > 0", "need(poly and min(poly.values()) < 0",
         b"ArithmeticError: a coefficient of the quotient is not positive"),
        ("need(left == (u-m)*(u-m)*evaluate(poly, u, m)", "need(left == (u-m)*evaluate(poly, u, m)",
         b"ArithmeticError: the tangent identity failed"),
        ("n = sum(v*v for v in x)", "n = sum(v for v in x)",
         b"ArithmeticError: the weighted identity failed"),
        ("if e & 1:", "if e & 2:", b"ArithmeticError: the power-sum law failed"),
    )
    source = PROGRAM[0].read_text()
    for before, after, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            need(source.count(before) == 1, "mutation anchor")
            path = Path(tmp, "laws98.py")
            path.write_text(source.replace(before, after))
            code, out, err = run(path, True)
            rejected += (code != 0 and err.strip().endswith(reason)) or out != RECEIPT[0].read_bytes()
    need(rejected == 11, "tamper controls")
    print("R98_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|identity_negated=REJECTED|odd_exponent=REJECTED"
          "|wrong_product=REJECTED|unscaled_pieces=REJECTED|reversed_dominance=REJECTED"
          "|negative_quotient=REJECTED|wrong_square=REJECTED|wrong_second_moment=REJECTED"
          "|broken_power_helper=REJECTED|rejected=11/11|json=0")
    print("R98_SCOPE|class=LAWS_CLOSED|node=YM4-LAWS-R98|covers=M3_POWER_SUMS,M4_HOLDER,M5_TRACE_CONVEXITY"
         "|M5_positive_semidefiniteness_of_T=NOT_NEEDED|M5_odd_first_exponent=NOT_COVERED"
         "|not_covered=R89_THEOREM_B_AS_A_WHOLE,R85,R88,R90,R91,R93_ESTIMATES,R94_THEOREM_D,R97_MEASUREMENT"
         "|YM4-MATRIX-R96_scope_unchanged=YES|second_reviewer=NONE|human_review=NONE|external_review=NONE"
         "|status_promotion=NONE|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
