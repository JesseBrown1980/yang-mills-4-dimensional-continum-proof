#!/usr/bin/env python3
"""Review 103: replay and controls for the sharpening and the discharged hypothesis.

Lemma K: the sharp bound on S_2 is the lower root of u S_2^2 - 2 S_2 + u >= 0, not u itself, which recovers
the factor of two YM4-TIGHT-R102 lost. No square root is ever taken.

Theorem L: if the fine weight is reflection positive and the blocking kernel is a product over sites, THE
BLOCKED WEIGHT IS REFLECTION POSITIVE. This DISCHARGES the positivity hypothesis carried by YM4-BOUND-R101
and YM4-TIGHT-R102. The other hypothesis, that the blocked weight is a product over time slices and so has a
transfer operator at all, STILL STANDS.

Written note: docs/certificate-atlas/NOTE-YM4-SHARP-R103-20261224.md. No status promotion; YM4-LANDING-R94
stays CONDITIONAL and the checked homogeneous endpoint stays at beta <= 17/50.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe PR #48, merged at 298cd012e5ad7e5694e87e18ef036737d60aefb7.
Byte-identical: the program needed no change to pass the no-float gate.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review103"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "298cd012e5ad7e5694e87e18ef036737d60aefb7"
PROGRAM = (BOX / "sharp103.py", "2f8016147ec0c095a5eb89d137881419902c508e6844d0501063713eb4adeab2")
RECEIPT = (ATLAS / "EXPECTED-YM4-R103-SHARP-20261224.hbp", "76c1bee90149931e971090e1954dcbf7e8a570984fc9748c775b52523bf57921")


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
    print("R103_PINS|source=Metatagging-data-for-a-Quantum-universe#48,merge=%s|programs=1|receipts=1"
          "|receipt_byte_identical_to_source=YES|program_change=NONE|solver=NONE|json=0" % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R103_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    lines = RECEIPT[0].read_text().splitlines()
    need(len(lines) == 6, "receipt lines")
    need("statement=THE_SHARP_BOUND_ON_S2_IS_THE_LOWER_ROOT_NOT_U"
         "|evidence=PROVED_AND_CERTIFIED_PER_INSTANCE|cases=224"
         "|sharper_than_review_102=217" in lines[0], "Lemma K")
    need("statement=BLOCKING_WITH_A_PRODUCT_KERNEL_KEEPS_REFLECTION_POSITIVITY" in lines[1]
         and "cases=96|broken=0" in lines[1]
         and "discharges=THE_POSITIVITY_HYPOTHESIS_OF_REVIEWS_101_AND_102" in lines[1]
         and "still_standing=THE_TIME_LOCAL_TRANSFER_REPRESENTATION" in lines[1], "Theorem L")
    need("name=POSITIVE_SEMIDEFINITE_DECOMPOSITION_OF_REVIEW_98" in lines[2]
         and "eigenvalues=NONE" in lines[2], "tool")
    need("R103_CONTROLS rejected=6/6" in lines[3], "controls")
    need("hypotheses_of_reviews_101_and_102=ONE_DISCHARGED_ONE_REMAINING" in lines[4]
         and "still_open=A_BOUND_ON_THE_OPERATOR_NORM_OF_THE_UNEXPLAINED_PART_OF_THE_BLOCKED_ACTION"
         in lines[4], "scope")
    need("no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN" in lines[5], "endpoint")
    print("R103_THEOREM|proved=LEMMA_K,THEOREM_L|sharper_in=217_of_224|reflection_positivity_kept=96_of_96"
          "|discharges=THE_POSITIVITY_HYPOTHESIS|still_standing=THE_TIME_LOCAL_TRANSFER_REPRESENTATION"
          "|square_roots=NONE|eigenvalues=NONE|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = (
        ('need(theorem_k(a, b, p, 64, sn), "Theorem K failed")',
         'need(not theorem_k(a, b, p, 64, sn), "Theorem K failed")',
         b"ArithmeticError: Theorem K failed"),
        ("return un*sn*sn*sd + un*sd*sd*sd <= 2*sn*sd*sd*ud",
         "return un*sn*sn*sd + un*sd*sd*sd >= 2*sn*sd*sd*ud",
         b"ArithmeticError: Theorem K failed"),
        ('need(broken == 0, "blocking broke reflection positivity")',
         'need(broken != 0, "blocking broke reflection positivity")',
         b"ArithmeticError: blocking broke reflection positivity"),
        ("V = (v0,)+left+(vm,)+tuple(reversed(right))", "V = (v0,)+left+(vm,)+tuple(right)",
         b"ArithmeticError: the fine weight is not reflection positive"),
        ("need(T % 2 == 0 and T >= 4", "need(T % 2 == 1 and T >= 4",
         b"ArithmeticError: the ring is too short to reflect"),
        ("if a < 0:\n            return None", "if a < -1000000:\n            return None",
         b"ArithmeticError: Theorem K failed"),
        ("if e & 1:", "if e & 2:", b"ArithmeticError: a box number below zero"),
    )
    source = PROGRAM[0].read_text()
    for before, after, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            need(source.count(before) == 1, "mutation anchor")
            path = Path(tmp, "sharp103.py")
            path.write_text(source.replace(before, after))
            code, out, err = run(path, True)
            rejected += (code != 0 and err.strip().endswith(reason)) or out != RECEIPT[0].read_bytes()
    need(rejected == 9, "tamper controls")
    print("R103_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|lemma_K_negated=REJECTED|quadratic_reversed=REJECTED"
          "|positivity_claimed_broken=REJECTED|reflection_unreversed=REJECTED|odd_ring=REJECTED"
          "|negative_pivot_allowed=REJECTED|broken_power_helper=REJECTED|rejected=9/9|json=0")
    print("R103_SCOPE|class=SHARPENING_AND_POSITIVITY|node=YM4-SHARP-R103"
         "|discharges=THE_POSITIVITY_HYPOTHESIS_OF_YM4-BOUND-R101_AND_YM4-TIGHT-R102"
         "|still_standing=THE_TIME_LOCAL_TRANSFER_REPRESENTATION"
         "|lemma_K_gain=SEVENTEEN_PER_CENT_NOT_A_LARGE_FACTOR|square_roots=NONE|eigenvalues=NONE"
         "|still_open=A_BOUND_ON_THE_OPERATOR_NORM_OF_THE_UNEXPLAINED_PART_OF_THE_BLOCKED_ACTION"
         "|not_covered=R89_THEOREM_B_AS_A_WHOLE,R94_THEOREM_D_FOR_THE_REAL_BLOCKING,R85,R88,R90,R91,R93_ESTIMATES"
         "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
         "|R94_stays=CONDITIONAL|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
