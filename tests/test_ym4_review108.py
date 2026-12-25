#!/usr/bin/env python3
"""Review 108: replay and controls for the computation of the one-plaquette departure.

YM4-CHARS-R107 discharged the structural part of every hypothesis of YM4-LEVELS-R106 and left exactly one
input: THE SIZE OF ONE TERM ON ONE PLAQUETTE.  Being a one-plaquette quantity it can be COMPUTED rather
than assumed, and this computes it exactly with integers, through the character expansion, where EVERY
GROUP INTEGRAL BECOMES RATIONAL ARITHMETIC ON THE COEFFICIENTS.

X1: the characters of SU(2) are orthonormal, certified by expanding in the Chebyshev basis of
YM4-CHARS-R107.  X2: convolution multiplies the coefficients and divides by the dimension, so one
decimation step takes c_n to c_n squared over n plus one; classical, with its algebra certified here.
X3: the departure of the blocked weight from the fitted single-plaquette model, EVERY RATIO CARRIED AS A
CERTIFIED INTEGER INTERVAL.  X4: the computed departure MEETS what YM4-CLUSTER-R105 and YM4-LEVELS-R106
require at every coupling tested, by a factor between twenty-three and seventy-nine thousand, and that is
ASSERTED and not merely printed.

THE BLOCKING IS DECIMATION ALONG ONE DIRECTION.  THE FULL FOUR-DIMENSIONAL BLOCKING OF THE WILSON ACTION
IS NOT COMPUTED HERE, so the last input is discharged IN A MODEL and not for four-dimensional Yang-Mills.
NO CONCLUSION of YM4-BOUND-R101 to YM4-CHARS-R107 changes.

Written note: docs/certificate-atlas/NOTE-YM4-BLOCK-R108-20261224.md.  No status promotion;
YM4-LANDING-R94 stays CONDITIONAL and the checked homogeneous endpoint stays at beta <= 17/50.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe PR #53, merged at 0f921d864333c141b087e3cbdf33102d8eb93b68.
Byte-identical: the program needed no change to pass the no-float gate.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review108"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "0f921d864333c141b087e3cbdf33102d8eb93b68"
PROGRAM = (BOX / "block108.py", "cd0415eade53435d423ff25999f9973e85fb795fae1112ea93523181a795916a")
RECEIPT = (ATLAS / "EXPECTED-YM4-R108-BLOCK-20261224.hbp", "d96bb7ddff4c5baa140b2823800934dfb82fccd3fb2b67b745f786a95684ee42")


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
    print("R108_PINS|source=Metatagging-data-for-a-Quantum-universe#53,merge=%s|programs=1|receipts=1"
          "|receipt_byte_identical_to_source=YES|program_change=NONE|solver=NONE|json=0" % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R108_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    lines = RECEIPT[0].read_text().splitlines()
    need(len(lines) == 8, "receipt lines")
    need("R108_X1 statement=THE_CHARACTERS_OF_SU2_ARE_ORTHONORMAL"
         "|evidence=PROVED_AND_CERTIFIED|pairs_checked=289" in lines[0]
         and "group_integrals_become_rational_arithmetic=YES" in lines[0], "Lemma X1")
    need("R108_X2 statement=CONVOLUTION_MULTIPLIES_THE_COEFFICIENTS_AND_DIVIDES_BY_THE_DIMENSION"
         in lines[1]
         and "associative=YES|delta_is_the_unit=YES|top_spin=16" in lines[1], "Lemma X2")
    need("R108_X3 statement=THE_ONE_PLAQUETTE_DEPARTURE_IS_A_COMPUTED_NUMBER_NOT_AN_ASSUMPTION"
         in lines[2]
         and "blocking=DECIMATION_ALONG_ONE_DIRECTION" in lines[2]
         and "every_ratio_is_a_certified_interval=YES" in lines[2]
         and "largest_departure_over_the_couplings=9131/1000000" in lines[2], "Theorem X3")
    need("1/20:fitted_coupling=1248/1000000:departure_at_most=3/1000000" in lines[3]
         and "1/4:fitted_coupling=30617/1000000:departure_at_most=504/1000000" in lines[3]
         and "1/2:fitted_coupling=115642/1000000:departure_at_most=9131/1000000"
             ":meets_the_requirement=YES" in lines[3]
         and "meets_the_requirement=NO" not in lines[3], "the departure table")
    need("R108_X4 statement=THE_COMPUTED_DEPARTURE_IS_COMPARED_WITH_WHAT_REVIEWS_105_AND_106_ASK"
         in lines[4]
         and "alpha=4436565/1000000" in lines[4]
         and "requirement_eps_at_most=3436565/16000000" in lines[4], "Corollary X4")
    need("R108_CONTROLS rejected=7/7" in lines[5], "controls")
    need("computes=THE_LAST_INPUT_LEFT_BY_REVIEW_107" in lines[6]
         and "blocking=DECIMATION_ALONG_ONE_DIRECTION_WHERE_THE_CHARACTER_ALGEBRA_CLOSES" in lines[6]
         and "four_dimensional_blocking_of_the_wilson_action=NOT_COMPUTED_HERE" in lines[6]
         and "keeps=EVERY_CONCLUSION_OF_REVIEWS_101_TO_107|closes_the_open_problem=NO" in lines[6],
         "scope")
    need("no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN" in lines[7],
         "endpoint")
    print("R108_THEOREM|proved=LEMMA_X1,LEMMA_X2,THEOREM_X3,COROLLARY_X4"
          "|computes=THE_LAST_INPUT_LEFT_BY_YM4-CHARS-R107"
          "|departure_at_coupling_one_half=9131/1000000|requirement=3436565/16000000"
          "|meets_the_requirement_at_every_coupling_tested=YES|smallest_headroom=23524285/1000000"
          "|blocking=DECIMATION_ALONG_ONE_DIRECTION|four_dimensional=NOT_COMPUTED_HERE"
          "|conclusions_changed=NONE|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = (
        ('need(value == (1 if a == b else 0), "the characters are not orthonormal")',
         'need(value == (0 if a == b else 1), "the characters are not orthonormal")',
         b"ArithmeticError: the characters are not orthonormal"),
        ("        out.append((num, k+1))", "        out.append((num, 1))",
         b"ArithmeticError: the delta is not the unit"),
        ('    need(m[0] < m[1], "the character series is not under control")',
         '    need(m[0] > m[1], "the character series is not under control")',
         b"ArithmeticError: the character series is not under control"),
        ('        need(shown*ed >= en*REPORT, "the reported departure is not an upper bound")',
         '        need(shown*ed <= en*REPORT, "the reported departure is not an upper bound")',
         b"ArithmeticError: the reported departure is not an upper bound"),
        ("        if r[0]*target[1] <= target[0]*r[1]:",
         "        if r[0]*target[1] >= target[0]*r[1]:",
         b"ArithmeticError: the character series is not under control"),
        ("    return ALPHA[0] - ALPHA[1], ALPHA[1]*LINKS*MAXLEVEL",
         "    return ALPHA[0] - ALPHA[1], ALPHA[1]*LINKS*MAXLEVEL*100000",
         b"ArithmeticError: the computed departure exceeds what Reviews 105 and 106 require"),
        ('        need(d <= top, "the degree is above the basis")',
         '        need(d <= top//2, "the degree is above the basis")',
         b"ArithmeticError: the degree is above the basis"),
        ("if e & 1:", "if e & 2:",
         b"ArithmeticError: the character series is not under control"),
    )
    source = PROGRAM[0].read_text()
    for before, after, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            need(source.count(before) == 1, "mutation anchor")
            path = Path(tmp, "block108.py")
            path.write_text(source.replace(before, after))
            code, out, err = run(path, True)
            rejected += (code != 0 and err.strip().endswith(reason)) or out != RECEIPT[0].read_bytes()
    need(rejected == 10, "tamper controls")
    print("R108_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|orthonormality_negated=REJECTED"
          "|convolution_dimension_dropped=REJECTED|series_control_inverted=REJECTED"
          "|reported_bound_inverted=REJECTED|fit_direction_reversed=REJECTED"
          "|requirement_tightened=REJECTED|basis_degree_truncated=REJECTED"
          "|broken_power_helper=REJECTED|rejected=10/10|json=0")
    print("R108_SCOPE|class=COMPUTATION_OF_THE_LAST_INPUT|node=YM4-BLOCK-R108"
         "|computes=THE_SIZE_OF_ONE_TERM_ON_ONE_PLAQUETTE_LEFT_BY_YM4-CHARS-R107"
         "|method=THE_CHARACTER_EXPANSION_WHERE_GROUP_INTEGRALS_BECOME_RATIONAL_ARITHMETIC"
         "|every_ratio_is_a_certified_interval=YES"
         "|departure_at_coupling_one_half=9131/1000000|requirement=3436565/16000000"
         "|meets_the_requirement_at_every_coupling_tested=YES_AND_ASSERTED"
         "|smallest_headroom=23524285/1000000"
         "|blocking=DECIMATION_ALONG_ONE_DIRECTION_WHERE_THE_CHARACTER_ALGEBRA_CLOSES"
         "|four_dimensional_blocking_of_the_wilson_action=NOT_COMPUTED_HERE"
         "|discharged_in_a_model_not_for_four_dimensional_yang_mills=YES"
         "|conclusions_of_YM4-BOUND-R101_TO_YM4-CHARS-R107=UNCHANGED|closes_the_open_problem=NO"
         "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
         "|R94_stays=CONDITIONAL|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
