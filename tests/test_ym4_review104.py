#!/usr/bin/env python3
"""Review 104: replay and controls for the weakened hypothesis and the correction of Corollary H2.

Corollary H2 of YM4-BOUND-R101 claimed that a bound on the operator norm of log A - log B delivers the
ORDER OF QUADRATIC FORMS. THAT IS FALSE - the exponential is not operator monotone - and it is WITHDRAWN.
What it delivers, by the inequality of Weyl applied to the logarithms, is the TWO-SIDED EIGENVALUE
COMPARISON, which is the only thing Theorems H, J and K ever use. The hypothesis is strictly weaker and
NO CONCLUSION OF YM4-BOUND-R101, YM4-TIGHT-R102 OR YM4-SHARP-R103 CHANGES.

One control drops the lower side of the comparison and shows Theorem H then fails, so the two-sidedness is
certified rather than assumed.

Written note: docs/certificate-atlas/NOTE-YM4-WEAKER-R104-20261224.md. No status promotion;
YM4-LANDING-R94 stays CONDITIONAL and the checked homogeneous endpoint stays at beta <= 17/50.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe PR #49, merged at 58ff81c58709bba374cc4ca03ff26eff2ff18bec.
Byte-identical: the program needed no change to pass the no-float gate.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review104"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "58ff81c58709bba374cc4ca03ff26eff2ff18bec"
PROGRAM = (BOX / "weaker104.py", "16b99c5f5080253f17c9f962c5006a7cbcb9621ffb09206d50df4e22d503b597")
RECEIPT = (ATLAS / "EXPECTED-YM4-R104-WEAKER-20261224.hbp", "ee28a63fc8f9375fa9af7866200dc916e422123ee5008b5e52133b1653a72a33")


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
    print("R104_PINS|source=Metatagging-data-for-a-Quantum-universe#49,merge=%s|programs=1|receipts=1"
          "|receipt_byte_identical_to_source=YES|program_change=NONE|solver=NONE|json=0" % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R104_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    lines = RECEIPT[0].read_text().splitlines()
    need(len(lines) == 7, "receipt lines")
    need("statement=THE_EIGENVALUE_COMPARISON_IS_STRICTLY_WEAKER_THAN_THE_ORDER_OF_QUADRATIC_FORMS"
         "|evidence=PROVED_AND_CERTIFIED|identical_spectra_pairs=4|neither_order_holds=4" in lines[0],
         "Lemma N1")
    need("statement=THEOREMS_H_AND_J_HOLD_UNDER_THE_EIGENVALUE_COMPARISON_ALONE" in lines[1]
         and "cases=1185|violations=0" in lines[1]
         and "cases_where_the_order_of_quadratic_forms_fails=869" in lines[1], "Lemma N")
    need("statement=COROLLARY_H2_OF_REVIEW_101_IS_CORRECTED" in lines[2]
         and "reason=THE_EXPONENTIAL_IS_NOT_OPERATOR_MONOTONE" in lines[2]
         and "conclusions_of_reviews_101_102_103=UNCHANGED" in lines[2], "the correction")
    need("statement=ONLY_THE_SPREAD_OF_THE_LOGARITHM_DIFFERENCE_MATTERS_NOT_ITS_NORM" in lines[3], "Lemma N2")
    need("R104_CONTROLS rejected=6/6" in lines[4], "controls")
    need("corrects=COROLLARY_H2_OF_REVIEW_101" in lines[5]
         and "strengthens=THEOREMS_H_J_K_BY_A_WEAKER_HYPOTHESIS" in lines[5], "scope")
    need("no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN" in lines[6], "endpoint")
    print("R104_THEOREM|proved=LEMMA_N,LEMMA_N1,LEMMA_N2|corrects=COROLLARY_H2_OF_YM4-BOUND-R101"
          "|hypothesis=TWO_SIDED_EIGENVALUE_COMPARISON|strictly_weaker=YES"
          "|cases_outside_the_old_hypothesis=869_of_1185|conclusions_changed=NONE|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = (
        ('need(theorem_h(a, b, p, GRID), "Theorem H failed under the weaker hypothesis")',
         'need(not theorem_h(a, b, p, GRID), "Theorem H failed under the weaker hypothesis")',
         b"ArithmeticError: Theorem H failed under the weaker hypothesis"),
        ('need(theorem_j(a, b, p, GRID), "Theorem J failed under the weaker hypothesis")',
         'need(not theorem_j(a, b, p, GRID), "Theorem J failed under the weaker hypothesis")',
         b"ArithmeticError: Theorem J failed under the weaker hypothesis"),
        ("return all((q-p)*y <= q*x <= (q+p)*y for x, y in zip(ea, eb))",
         "return all(q*x <= (q+p)*y for x, y in zip(ea, eb))",
         b"ArithmeticError: Theorem H failed under the weaker hypothesis"),
        ('need(characteristic(a) == characteristic(b), "the two matrices have different spectra")',
         'need(characteristic(a) != characteristic(b), "the two matrices have different spectra")',
         b"ArithmeticError: the two matrices have different spectra"),
        ('need(not semidefinite(difference(b, a)), "the order of quadratic forms holds one way")',
         'need(semidefinite(difference(b, a)), "the order of quadratic forms holds one way")',
         b"ArithmeticError: the order of quadratic forms holds one way"),
        ("return an*bd*raised(q-p, 4) <= raised(q+p, 4)*bn*ad",
         "return an*bd*raised(q+p, 4) <= raised(q-p, 4)*bn*ad",
         b"ArithmeticError: Theorem H failed under the weaker hypothesis"),
        ("if e & 1:", "if e & 2:", b"ArithmeticError: a box number below zero"),
    )
    source = PROGRAM[0].read_text()
    for before, after, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            need(source.count(before) == 1, "mutation anchor")
            path = Path(tmp, "weaker104.py")
            path.write_text(source.replace(before, after))
            code, out, err = run(path, True)
            rejected += (code != 0 and err.strip().endswith(reason)) or out != RECEIPT[0].read_bytes()
    need(rejected == 9, "tamper controls")
    print("R104_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|theorem_H_negated=REJECTED"
          "|theorem_J_negated=REJECTED|comparison_made_one_sided=REJECTED|spectra_claimed_different=REJECTED"
          "|order_claimed_to_hold=REJECTED|distance_powers_swapped=REJECTED|broken_power_helper=REJECTED"
          "|rejected=9/9|json=0")
    print("R104_SCOPE|class=CORRECTION_AND_WEAKENING|node=YM4-WEAKER-R104"
         "|corrects=COROLLARY_H2_OF_YM4-BOUND-R101|withdrawn=THE_ORDER_OF_QUADRATIC_FORMS_FROM_THE_LOGARITHMS"
         "|hypothesis_now=TWO_SIDED_EIGENVALUE_COMPARISON|two_sidedness=CERTIFIED_BY_A_CONTROL"
         "|conclusions_of_YM4-BOUND-R101_YM4-TIGHT-R102_YM4-SHARP-R103=UNCHANGED"
         "|quantity_to_bound_is_now=THE_SPREAD_NOT_THE_NORM"
         "|still_open=A_BOUND_ON_THE_SPREAD_OF_THE_UNEXPLAINED_PART_OF_THE_BLOCKED_ACTION"
         "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
         "|R94_stays=CONDITIONAL|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
