#!/usr/bin/env python3
"""Review 112: replay of the corrected coupling convention and the repaired Lemma B1.

A CORRECTION.  Corollary B4 of YM4-CORRECT-R112 passed the Wilson coupling 23/10 into a character
expansion whose parameter multiplies Tr U, while the project's weight is exp(beta * Tr U / 2), fixed in
section 1 of Review 93 and used by Reviews 85, 88, 90, 91 and 93.  It therefore evaluated the theory at
beta = 23/5, not at the physical point.

Read correctly the suppression at the physical point is 958558/10^6, which is BELOW ONE; Review 112
reported 1394932/10^6 and said there is no suppression at all, and both are WITHDRAWN.  The window
between the criterion and the physical point is a factor of 62, not 124.  Review 112's own assertion
that the suppression exceeds one FAILS at the corrected coupling, and a control certifies that.

C3 repairs Lemma B1.  Its refutation of the A-1 claim STANDS - the enumerated minima really are
0, 1, 1, 1, 1, and the six plaquettes carrying one fixed link really do form a connected animal of area
six with exactly one shared link - but one shared link joins at most six plaquettes, so a connected
animal of area A has at least ceil((A-1)/5) shared links, which is two from area seven.  A per-plaquette
factor survives there, so the route is WEAKENED, NOT CLOSED.  THE RADIUS IS NOT RECOMPUTED: it would
pass through the polymer remainder, which Review 112 uses as a relative error without deriving it, and
that is recorded as OPEN rather than assumed.

LEMMA B2 AND THEOREM B3 OF YM4-CORRECT-R112 STAND, and no conclusion of YM4-BOUND-R101 to YM4-CLOSE-R110
changes.  THE ERROR CORRECTED HERE WAS FOUND BY AN ADVERSARIAL AGENT REVIEW, NOT BY THE AUTHOR.

Written note: docs/certificate-atlas/NOTE-YM4-CORRECT-R112-20261225.md.  No status promotion;
YM4-LANDING-R94 stays CONDITIONAL and the checked homogeneous endpoint stays at beta <= 17/50.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe PR #58, merged at 28bb51bd75f7ad60c9b88dfac5b31374c5e94d0a.
Byte-identical: the program needed no change to pass the no-float gate.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review112"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "28bb51bd75f7ad60c9b88dfac5b31374c5e94d0a"
PROGRAM = (BOX / "correct112.py", "345d2f5f184fdf9962af2e9fb946ab16c6d072ade041a69dd23310a64ae4da9d")
RECEIPT = (ATLAS / "EXPECTED-YM4-R112-CORRECT-20261225.hbp", "fe5de4dbea558706b8f5c00969ed839864c2e245d14de6116d83caa36a1cfb53")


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
    print("R112_PINS|source=Metatagging-data-for-a-Quantum-universe#58,merge=%s|programs=1|receipts=1"
          "|receipt_byte_identical_to_source=YES|program_change=NONE|solver=NONE|json=0" % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R112_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    lines = RECEIPT[0].read_text().splitlines()
    need(len(lines) == 6, "receipt lines")
    need("R112_C1 statement=THE_PHYSICAL_COUPLING_WAS_NOT_HALVED" in lines[0]
         and "project_weight=exp(beta*TrU/2)_REVIEW_93_SECTION_1" in lines[0]
         and "expansion_parameter_is=beta/2|review_111_passed=beta" in lines[0]
         and "so_it_evaluated=46/10|intended=23/10" in lines[0], "C1 the convention")
    need("R112_C2 statement=THE_SUPPRESSION_AT_THE_PHYSICAL_POINT_IS_BELOW_ONE" in lines[1]
         and "withdrawn=REVIEW_111_COROLLARY_B4_SUPPRESSION_AND_WINDOW" in lines[1]
         and "reported_was=1394932/1000000|corrected_is=958558/1000000|above_one=NO" in lines[1]
         and "no_suppression_at_all=WITHDRAWN" in lines[1]
         and "window_reported_was=124|window_is=62" in lines[1], "C2 the corrected window")
    need("R112_C3 statement=LEMMA_B1_IS_WEAKENED_NOT_CLOSED" in lines[2]
         and "least_shared_links_by_area=0,1,1,1,1|wanted_A_minus_one=0,1,2,3,4" in lines[2]
         and "six_plaquettes_on_one_link_share=1_link" in lines[2]
         and "forced_shared_links=ceil((A-1)/5)|first_area_with_two=7" in lines[2]
         and "radius_recomputed_here=NO" in lines[2], "C3 Lemma B1 repaired")
    need("R112_OPEN statement=WHAT_THIS_CORRECTION_LEAVES_OPEN" in lines[3]
         and "the_polymer_remainder_as_a_relative_error=NOT_DERIVED" in lines[3]
         and "the_window=STILL_OPEN_AT_A_FACTOR_OF_62" in lines[3], "the open items")
    need("R112_CONTROLS" in lines[4] and "rejected=8/8" in lines[4], "controls")
    need("class=CORRECTION|node=YM4-CORRECT-R112" in lines[5]
         and "corrects=YM4-SHARP-R111_COROLLARY_B4_AND_LEMMA_B1" in lines[5]
         and "stands=LEMMA_B2_AND_THEOREM_B3_OF_YM4-SHARP-R111" in lines[5]
         and "found_by=AN_ADVERSARIAL_AGENT_REVIEW_NOT_BY_THE_AUTHOR" in lines[5]
         and "advances_the_open_question=NO|closes_the_open_problem=NO" in lines[5]
         and "R94_stays=CONDITIONAL|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN"
             in lines[5], "scope")
    print("R112_THEOREM|computed=C1,C2,C3|corrects=YM4-SHARP-R111_COROLLARY_B4_AND_LEMMA_B1"
          "|convention=exp(beta*TrU/2)|review_111_evaluated=46/10_NOT_23/10"
          "|suppression_at_the_physical_point=958558/1000000_BELOW_ONE"
          "|window=62_NOT_124|lemma_b1=WEAKENED_NOT_CLOSED|radius=NOT_RECOMPUTED"
          "|stands=LEMMA_B2,THEOREM_B3|conclusions_changed=NONE|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = (
        ("HALF = 2 ", "HALF = 1 ",
         b"ArithmeticError: the corrected reading is not below one"),
        ("CRITERION = (18494, 1000000)", "CRITERION = (9247, 1000000)",
         b"ArithmeticError: a window ratio moved"),
        ("WILSON = (23, 10) ", "WILSON = (23, 20) ",
         b"ArithmeticError: the uncorrected reading is not above one"),
        ("LINK_PLAQUETTES = 6 ", "LINK_PLAQUETTES = 5 ",
         b"ArithmeticError: a link is not in exactly six plaquettes"),
        ("JOIN = LINK_PLAQUETTES - 1 ", "JOIN = LINK_PLAQUETTES ", b"ArithmeticError: controls"),
        ("need(enumerated == (0, 1, 1, 1, 1)", "need(enumerated == (0, 1, 2, 3, 4)",
         b"ArithmeticError: the enumerated minima moved"),
        ("EXACT = (0, 1, 20, 458, 11132, 280175)", "EXACT = (0, 1, 20, 458, 11132, 280176)",
         b"ArithmeticError: an animal count moved"),
        ("TRUNCATION = 40", "TRUNCATION = 12",
         b"ArithmeticError: a reported suppression moved"),
        ("if e & 1:", "if e & 2:",
         b"ArithmeticError: the uncorrected reading is not above one"),
        ('need(shared == 1, "six plaquettes on one link do not share exactly one link")',
         'need(shared == 2, "six plaquettes on one link do not share exactly one link")',
         b"ArithmeticError: six plaquettes on one link do not share exactly one link"),
    )
    source = PROGRAM[0].read_text()
    for before, after, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            need(source.count(before) == 1, "mutation anchor")
            path = Path(tmp, "correct112.py")
            path.write_text(source.replace(before, after))
            code, out, err = run(path, True)
            rejected += (code != 0 and err.strip().endswith(reason)) or out != RECEIPT[0].read_bytes()
    need(rejected == 12, "tamper controls")
    print("R112_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|convention_not_halved=REJECTED"
          "|criterion_radius_moved=REJECTED|physical_point_quietly_halved=REJECTED"
          "|link_incidence_understated=REJECTED|join_number_claimed_seven=REJECTED"
          "|A_minus_one_minima_claimed=REJECTED|animal_count_moved=REJECTED"
          "|expansion_truncated_early=REJECTED|broken_power_helper=REJECTED"
          "|six_on_one_link_claimed_two=REJECTED|rejected=12/12|json=0")
    print("R112_SCOPE|class=CORRECTION|node=YM4-CORRECT-R112"
          "|corrects=YM4-SHARP-R111_COROLLARY_B4_AND_LEMMA_B1"
          "|convention=THE_PROJECT_WEIGHT_IS_exp(beta_TIMES_HALF_THE_TRACE)_REVIEW_93_SECTION_1"
          "|review_111_evaluated=46/10|intended=23/10"
          "|withdrawn=THE_SUPPRESSION_EXCEEDS_ONE,NO_SUPPRESSION_AT_ALL,THE_WINDOW_IS_124"
          "|corrected_suppression=958558/1000000_BELOW_ONE|corrected_window=62"
          "|lemma_b1=WEAKENED_NOT_CLOSED|A_minus_one_refutation=STANDS"
          "|forced_shared_links=ceil((A-1)/5)|first_area_with_two=7"
          "|radius_recomputed_here=NO|polymer_remainder=NOT_DERIVED_RECORDED_AS_OPEN"
          "|stands=LEMMA_B2_AND_THEOREM_B3_OF_YM4-SHARP-R111"
          "|conclusions_of_YM4-BOUND-R101_TO_YM4-CLOSE-R110=UNCHANGED"
          "|advances_the_open_question=NO|window_still_open_at=62"
          "|found_by=AN_ADVERSARIAL_AGENT_REVIEW_NOT_BY_THE_AUTHOR"
          "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
          "|R94_stays=CONDITIONAL|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
