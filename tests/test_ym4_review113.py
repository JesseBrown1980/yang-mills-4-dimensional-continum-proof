#!/usr/bin/env python3
"""Review 113: replay of the vacuous-control audit and the five replacements.

AN AUDIT RESULT.  A control is vacuous if its firing condition is already satisfied by UNTAMPERED
input: it fires whether or not the thing it guards is broken, and adds nothing to a rejection count.
SEVEN controls across Reviews 94, 95, 96 and 99 are vacuous by that test, in three kinds - arithmetic
constants, theorems restated as corruptions, and conditions that cannot depend on the claim they stand
in front of.  FIVE are replaced by controls that PASS on untampered input and FIRE on tampered input.

NO THEOREM IS WITHDRAWN.  The audit found all six matrix laws of YM4-MATRIX-R96 true and checked
elementwise, Theorem D of YM4-LANDING-R94 correct, and four of Review 95's five certificates genuine.
What changes is what the rejection counts in those receipts mean.  YM4-MATRIX-R96 matters most of the
four because it is the only one with a dependant: YM4-LAWS-R98 lists it.

The frozen receipts of those reviews are NOT rewritten; this node stands beside them.  It depends on
YM4-MATRIX-R96 and NOT on YM4-LANDING-R94, which is CONDITIONAL and which nothing may depend on.

Written note: docs/certificate-atlas/NOTE-YM4-CONTROLS-R113-20261225.md.  No status promotion;
YM4-LANDING-R94 stays CONDITIONAL and the checked homogeneous endpoint stays at beta <= 17/50.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe PR #59, merged at 460c349fc5c2387be82e94b295ef1e4a2f21d61f.
Byte-identical: the program needed no change to pass the no-float gate.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review113"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "460c349fc5c2387be82e94b295ef1e4a2f21d61f"
PROGRAM = (BOX / "controls113.py", "320f181276614ff1ae5aa891ce703ae860703d5860d871deb5722b5f3200957b")
RECEIPT = (ATLAS / "EXPECTED-YM4-R113-CONTROLS-20261225.hbp", "a6e9d52ed0dd2a48a03f8d539d00c95b29e469bc6a4dc9508fc9d13c9e53c63e")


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
    print("R113_PINS|source=Metatagging-data-for-a-Quantum-universe#59,merge=%s|programs=1|receipts=1"
          "|receipt_byte_identical_to_source=YES|program_change=NONE|solver=NONE|json=0" % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R113_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    lines = RECEIPT[0].read_text().splitlines()
    need(len(lines) == 7, "receipt lines")
    need("R113_E1 statement=A_CONTROL_IS_VACUOUS_IF_IT_FIRES_ON_UNTAMPERED_INPUT" in lines[0]
         and "consequence=IT_ADDS_NOTHING_TO_A_REJECTION_COUNT" in lines[0], "E1 the criterion")
    need("R113_E2 statement=SEVEN_NAMED_CONTROLS_ACROSS_FOUR_REVIEWS_ARE_VACUOUS" in lines[1]
         and "evidence=EACH_FIRES_ON_UNTAMPERED_INPUT_IN_EVERY_CASE|cases=240|firings=1680"
             in lines[1]
         and "review_96=perturbed_gram,reversed_power_sum,am_gm_direction" in lines[1]
         and "review_94=reversed_jensen,wrong_box_size|review_95=identity_plus_one" in lines[1]
         and "review_99=x_not_equal_x" in lines[1], "E2 the seven")
    need("R113_E2_KINDS arithmetic_constants=am_gm_direction,identity_plus_one,x_not_equal_x"
         in lines[2]
         and "theorems_restated=perturbed_gram,reversed_power_sum" in lines[2]
         and "cannot_depend_on_the_claim=reversed_jensen,wrong_box_size" in lines[2], "E2 kinds")
    need("R113_E3 statement=FIVE_REPLACEMENTS_PASS_CLEAN_AND_FIRE_TAMPERED" in lines[3]
         and "cases=240|clean_passes=1200|tampered_firings=1200" in lines[3], "E3 replacements")
    need("R113_E4 statement=TWO_ARE_NOT_REPLACED_HERE" in lines[4]
         and "also_identified_not_yet_demonstrated=REVIEW_97_SECOND_ROUTE"
             ",REVIEW_102_LEMMA_J0_COUNTER" in lines[4], "E4 what is left")
    need("R113_CONTROLS" in lines[5] and "rejected=8/8" in lines[5], "controls")
    need("class=AUDIT_RESULT|node=YM4-CONTROLS-R113" in lines[6]
         and "withdraws=NO_THEOREM" in lines[6]
         and "what_changes=THE_EVIDENTIARY_WEIGHT_THEIR_REJECTION_COUNTS_CLAIM" in lines[6]
         and "review_96_matters_most=IT_HAS_A_DEPENDANT_YM4-LAWS-R98" in lines[6]
         and "R94_stays=CONDITIONAL|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN"
             in lines[6], "scope")
    print("R113_THEOREM|criterion=E1|vacuous=SEVEN_ACROSS_FOUR_REVIEWS|firings_on_clean_input=1680"
          "|replacements=FIVE|clean_passes=1200|tampered_firings=1200"
          "|withdraws=NO_THEOREM|depends_on=YM4-MATRIX-R96|does_not_depend_on=YM4-LANDING-R94|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = (
        ("        b = a + c", "        b = a",
         b"ArithmeticError: a replacement control failed to fire on tampered input"),
        ("    two = trace(power(t, 2))*(2 if tampered else 1)", "    two = trace(power(t, 2))",
         b"ArithmeticError: a replacement control failed to fire on tampered input"),
        ("    return not (2*p*q <= p*p + q*q)", "    return (2*p*q <= p*p + q*q)",
         b"ArithmeticError: a replacement control fired on untampered input"),
        ("    if tampered:\n        left, right = right, left\n    return left < right",
         "    if tampered and False:\n        left, right = right, left\n    return left < right",
         b"ArithmeticError: a replacement control failed to fire on tampered input"),
        ("    b = value*value + (1 if tampered else 0)", "    b = value*value",
         b"ArithmeticError: a replacement control failed to fire on tampered input"),
        ("    need(vac_fires_clean == 7*CASES", "    need(vac_fires_clean == 6*CASES",
         b"ArithmeticError: not every vacuous control was exercised"),
        ("    return not (v != v)", "    return (v != v)",
         b"ArithmeticError: a control named vacuous did not fire on untampered input"),
        ("        b = a + c\n    return det2([[a, b], [b, c]]) < 0",
         "        b = a + c\n    return det2([[a, b], [b, c]]) > 0",
         b"ArithmeticError: a replacement control fired on untampered input"),
        ("    need(rep_clean_pass == 5*CASES", "    need(rep_clean_pass == 4*CASES",
         b"ArithmeticError: replacement tally"),
        ("CASES = 240", "CASES = 0", b"ArithmeticError: not every vacuous control was exercised"),
    )
    source = PROGRAM[0].read_text()
    for before, after, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            need(source.count(before) == 1, "mutation anchor")
            path = Path(tmp, "controls113.py")
            path.write_text(source.replace(before, after))
            code, out, err = run(path, True)
            rejected += (code != 0 and err.strip().endswith(reason)) or out != RECEIPT[0].read_bytes()
    need(rejected == 12, "tamper controls")
    print("R113_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|gram_corruption_weakened=REJECTED"
          "|power_sum_corruption_removed=REJECTED|am_gm_replacement_inverted=REJECTED"
          "|jensen_corruption_removed=REJECTED|equality_corruption_removed=REJECTED"
          "|vacuous_control_dropped_from_the_tally=REJECTED|x_not_equal_x_reading_inverted=REJECTED"
          "|gram_replacement_inverted=REJECTED|replacement_tally_reduced=REJECTED"
          "|no_cases_at_all=REJECTED|rejected=12/12|json=0")
    print("R113_SCOPE|class=AUDIT_RESULT|node=YM4-CONTROLS-R113"
          "|criterion=A_CONTROL_IS_VACUOUS_IF_IT_FIRES_ON_UNTAMPERED_INPUT"
          "|vacuous=SEVEN_ACROSS_FOUR_REVIEWS|firings_on_clean_input=1680"
          "|kinds=ARITHMETIC_CONSTANTS,THEOREMS_RESTATED,CANNOT_DEPEND_ON_THE_CLAIM"
          "|replacements=FIVE|clean_passes=1200|tampered_firings=1200"
          "|not_replaced_here=REVIEW_94_WRONG_BOX_SIZE,REVIEW_95_IDENTITY_PLUS_ONE"
          "|identified_not_demonstrated=REVIEW_97_SECOND_ROUTE,REVIEW_102_LEMMA_J0_COUNTER"
          "|withdraws=NO_THEOREM|frozen_receipts_rewritten=NONE"
          "|what_changes=THE_EVIDENTIARY_WEIGHT_THEIR_REJECTION_COUNTS_CLAIM"
          "|review_96_matters_most=IT_HAS_A_DEPENDANT_YM4-LAWS-R98"
          "|depends_on=YM4-MATRIX-R96|does_not_depend_on=YM4-LANDING-R94_WHICH_IS_CONDITIONAL"
          "|found_by=AN_ADVERSARIAL_AGENT_REVIEW_NOT_BY_THE_AUTHOR"
          "|advances_the_open_question=NO|closes_the_open_problem=NO"
          "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
          "|R94_stays=CONDITIONAL|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
