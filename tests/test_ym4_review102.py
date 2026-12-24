#!/usr/bin/env python3
"""Review 102: replay and controls for the multiplicative bound.

Theorem J: if (1-d) B <= A <= (1+d) B then exp(e_A) <= (1 + r^2 (exp(e_B) - 1))^2, so the box-number error
of a fitted model is PROPORTIONAL to the box number rather than added to it, and the admissible relative
distance GROWS as the box number falls. For the threshold 1/25 and a model box number of 0.002, Theorem H of
YM4-BOUND-R101 allows d <= 0.0050 and Theorem J allows d <= 0.52.

THEOREM J DOES NOT SUPERSEDE THEOREM H. Both are proved and both are checked on every instance here; on
generic matrices H is the tighter three times in four, and J wins where the box number is small.

Written note: docs/certificate-atlas/NOTE-YM4-TIGHT-R102-20261224.md. No status promotion; YM4-LANDING-R94
stays CONDITIONAL and the checked homogeneous endpoint stays at beta <= 17/50.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe PR #47, merged at 1c74603499d2180427e1c69cec77d9233c8474eb.
Byte-identical: the program needed no change to pass the no-float gate.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review102"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "1c74603499d2180427e1c69cec77d9233c8474eb"
PROGRAM = (BOX / "tight102.py", "395084d0b5a5898a1146e1ff3a2cecadc809c334cd46c1bacb1a3076b0a7100c")
RECEIPT = (ATLAS / "EXPECTED-YM4-R102-TIGHT-20261224.hbp", "dc893df8b11cacbb339a94e712f2cc054e1b3bc7696bef95afb273ec33e922bb")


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
    print("R102_PINS|source=Metatagging-data-for-a-Quantum-universe#47,merge=%s|programs=1|receipts=1"
          "|receipt_byte_identical_to_source=YES|program_change=NONE|solver=NONE|json=0" % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R102_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    lines = RECEIPT[0].read_text().splitlines()
    need(len(lines) == 7, "receipt lines")
    need("statement=THE_BOX_NUMBER_ERROR_IS_PROPORTIONAL_TO_THE_BOX_NUMBER"
         "|evidence=PROVED_AND_CERTIFIED_PER_INSTANCE|cases=851|violations=0"
         "|eigenvalues=NONE" in lines[0], "Theorem J")
    need("statement=THE_TRACE_SEQUENCE_IS_LOG_CONVEX_SO_S4_IS_AT_MOST_S2" in lines[1]
         and "instances=851" in lines[1], "Lemma J0")
    need("both_hold=851|generic_J_tighter=108_of_402|gapped_J_tighter=246_of_449"
         "|small_box_number_J_tighter=313_of_377" in lines[2], "the comparison")
    need("statement=THE_ADMISSIBLE_RELATIVE_DISTANCE_GROWS_AS_THE_MODEL_BOX_NUMBER_FALLS"
         "|opposite_of=THEOREM_H" in lines[3], "Corollary J1")
    need("R102_CONTROLS rejected=6/6" in lines[4], "controls")
    need("replaces=THE_ADDITIVE_BOUND_OF_REVIEW_101" in lines[5]
         and "still_open=A_BOUND_ON_THE_OPERATOR_NORM_OF_THE_UNEXPLAINED_PART_OF_THE_BLOCKED_ACTION"
         in lines[5], "scope")
    need("no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN" in lines[6], "endpoint")
    print("R102_THEOREM|proved=LEMMA_J0,THEOREM_J,COROLLARY_J1|certified_instances=851|eigenvalues=NONE"
          "|theorem_H_still_proved_and_sometimes_tighter=YES"
          "|generic_J_tighter=108_of_402|small_box_number_J_tighter=313_of_377|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = (
        ('need(theorem_j(a, b, p, GRID), "Theorem J failed")',
         'need(not theorem_j(a, b, p, GRID), "Theorem J failed")',
         b"ArithmeticError: Theorem J failed"),
        ("return raised(a2, 2)*raised(q-p, 4)*raised(b4, 2) <= a4*raised(inner, 2)",
         "return raised(a2, 2)*raised(q+p, 4)*raised(b4, 2) <= a4*raised(inner, 2)",
         b"ArithmeticError: Theorem J failed"),
        ("return b2*b6 >= b4*b4 and b4*b8 >= b6*b6", "return b2*b6 <= b4*b4 and b4*b8 >= b6*b6",
         b"ArithmeticError: the trace sequence is not log-convex"),
        ("need(raised(t2, 2) >= t4", "need(raised(t2, 2) <= t4",
         b"ArithmeticError: a box number below zero"),
        ('need(theorem_h(a, b, p, GRID), "Theorem H failed")',
         'need(not theorem_h(a, b, p, GRID), "Theorem H failed")',
         b"ArithmeticError: Theorem H failed"),
        ("if e & 1:", "if e & 2:", b"ArithmeticError: a box number below zero"),
    )
    source = PROGRAM[0].read_text()
    for before, after, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            need(source.count(before) == 1, "mutation anchor")
            path = Path(tmp, "tight102.py")
            path.write_text(source.replace(before, after))
            code, out, err = run(path, True)
            rejected += (code != 0 and err.strip().endswith(reason)) or out != RECEIPT[0].read_bytes()
    need(rejected == 8, "tamper controls")
    print("R102_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|theorem_J_negated=REJECTED"
          "|wrong_distance_power=REJECTED|log_convexity_denied=REJECTED|purity_reversed=REJECTED"
          "|theorem_H_negated=REJECTED|broken_power_helper=REJECTED|rejected=8/8|json=0")
    print("R102_SCOPE|class=MULTIPLICATIVE_BOUND|node=YM4-TIGHT-R102"
         "|bound=ONE_PLUS_R_SQUARED_TIMES_EXP_E_MINUS_ONE_ALL_SQUARED"
         "|admissible_distance_grows_as_the_box_number_falls=YES"
         "|does_not_supersede=YM4-BOUND-R101_THEOREM_H|eigenvalues=NONE"
         "|needs=A_TIME_LOCAL_TRANSFER_REPRESENTATION_AND_POSITIVITY"
         "|still_open=A_BOUND_ON_THE_OPERATOR_NORM_OF_THE_UNEXPLAINED_PART_OF_THE_BLOCKED_ACTION"
         "|not_covered=R89_THEOREM_B_AS_A_WHOLE,R94_THEOREM_D_FOR_THE_REAL_BLOCKING,R85,R88,R90,R91,R93_ESTIMATES"
         "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
         "|R94_stays=CONDITIONAL|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
