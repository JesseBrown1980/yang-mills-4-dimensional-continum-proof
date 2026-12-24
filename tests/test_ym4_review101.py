#!/usr/bin/env python3
"""Review 101: replay and controls for the error bound that answers the question YM4-MODEL-R100 left open.

Theorem H: if (1-d) B <= A <= (1+d) B in the order of quadratic forms then the box numbers differ by at
most 8d/(1-d), WITH NO FACTOR OF THE VOLUME. The bulk cancels by itself, because the box number of a
time-local weight is (Tr A^2)^2 / Tr A^4 and the scale of A drops out. The order of quadratic forms is
certified by the decomposition of YM4-LAWS-R98; no eigenvalues are computed anywhere.

What remains open is a bound on the operator norm, on one time slice, of the part of the blocked action
the fit does not explain.

Written note: docs/certificate-atlas/NOTE-YM4-BOUND-R101-20261224.md. No status promotion; YM4-LANDING-R94
stays CONDITIONAL and the checked homogeneous endpoint stays at beta <= 17/50.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe PR #46, merged at f16faca1e51697ae762833cca7c17331991a4f80.
Byte-identical: the program needed no change to pass the no-float gate.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review101"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "f16faca1e51697ae762833cca7c17331991a4f80"
PROGRAM = (BOX / "bound101.py", "f8d54ee34470e474f691efd405a073056c5c698c66056b0f5cc233cc6ca1da84")
RECEIPT = (ATLAS / "EXPECTED-YM4-R101-BOUND-20261224.hbp", "ae05fb5ae962ecde4299d621b5f8810dac10223afb964abe348be678ffaaecdd")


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
    print("R101_PINS|source=Metatagging-data-for-a-Quantum-universe#46,merge=%s|programs=1|receipts=1"
          "|receipt_byte_identical_to_source=YES|program_change=NONE|solver=NONE|json=0" % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R101_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    lines = RECEIPT[0].read_text().splitlines()
    need(len(lines) == 7, "receipt lines")
    need("statement=THE_BOX_NUMBER_ERROR_IS_BOUNDED_BY_THE_RELATIVE_OPERATOR_DISTANCE"
         "|evidence=PROVED_AND_CERTIFIED_PER_INSTANCE|cases=168|trace_bounds=672"
         "|largest_distance_needed=62/64|no_volume_factor=YES" in lines[0], "Theorem H")
    need("|cases_within_one_eighth=118_of_168" in lines[1], "H1")
    need("statement=EVERY_BOX_NUMBER_OF_A_SYMMETRIC_OPERATOR_IS_AT_LEAST_ZERO" in lines[2]
         and "checked_on=168_PAIRS" in lines[2], "purity")
    need("name=POSITIVE_SEMIDEFINITE_DECOMPOSITION_OF_REVIEW_98" in lines[3]
         and "eigenvalues=NONE" in lines[3], "tool")
    need("R101_CONTROLS rejected=6/6" in lines[4], "controls")
    need("needs=A_TIME_LOCAL_TRANSFER_REPRESENTATION_AND_POSITIVITY" in lines[5]
         and "still_open=A_BOUND_ON_THE_OPERATOR_NORM_OF_THE_UNEXPLAINED_PART_OF_THE_BLOCKED_ACTION"
         in lines[5], "scope")
    need("no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN" in lines[6], "endpoint")
    print("R101_THEOREM|proved=THEOREM_H,H1_NO_VOLUME_FACTOR,H2_FROM_THE_OPERATOR_NORM"
          "|certified_instances=168|trace_bounds=672|eigenvalues=NONE"
          "|answers=THE_QUESTION_LEFT_OPEN_BY_YM4-MODEL-R100|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = (
        ('need(up and down, "Theorem H failed")', 'need(up and not down, "Theorem H failed")',
         b"ArithmeticError: Theorem H failed"),
        ("up = an*bd*raised(q-p, 4) <= raised(q+p, 4)*bn*ad",
         "up = an*bd*raised(q+p, 4) <= raised(q-p, 4)*bn*ad",
         b"ArithmeticError: Theorem H failed"),
        ("return raised(t2, 2), t4", "return raised(t2, 2), t4*t4",
         b"ArithmeticError: a box number below one"),
        ("if a < 0:\n            return None", "if a < -1000000:\n            return None",
         b"ArithmeticError: a trace bound failed"),
        ('need(trace_bounds(a, b, p, GRID, k), "a trace bound failed")',
         'need(not trace_bounds(a, b, p, GRID, k), "a trace bound failed")',
         b"ArithmeticError: a trace bound failed"),
        ("if e & 1:", "if e & 2:", b"ArithmeticError: a box number below one"),
    )
    source = PROGRAM[0].read_text()
    for before, after, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            need(source.count(before) == 1, "mutation anchor")
            path = Path(tmp, "bound101.py")
            path.write_text(source.replace(before, after))
            code, out, err = run(path, True)
            rejected += (code != 0 and err.strip().endswith(reason)) or out != RECEIPT[0].read_bytes()
    need(rejected == 8, "tamper controls")
    print("R101_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|lower_bound_negated=REJECTED"
          "|sides_exchanged=REJECTED|wrong_fourth_trace=REJECTED|negative_pivot_allowed=REJECTED"
          "|trace_bound_negated=REJECTED|broken_power_helper=REJECTED|rejected=8/8|json=0")
    print("R101_SCOPE|class=ERROR_BOUND|node=YM4-BOUND-R101"
         "|answers=HOW_FAR_A_FITTED_MODELS_BOX_NUMBER_CAN_BE_FROM_THE_TRUE_ONE"
         "|bound=EIGHT_d_OVER_ONE_MINUS_d|no_volume_factor=YES|eigenvalues=NONE"
         "|needs=A_TIME_LOCAL_TRANSFER_REPRESENTATION_AND_POSITIVITY"
         "|still_open=A_BOUND_ON_THE_OPERATOR_NORM_OF_THE_UNEXPLAINED_PART_OF_THE_BLOCKED_ACTION"
         "|not_covered=R89_THEOREM_B_AS_A_WHOLE,R94_THEOREM_D_FOR_THE_REAL_BLOCKING,R85,R88,R90,R91,R93_ESTIMATES"
         "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
         "|R94_stays=CONDITIONAL|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
