#!/usr/bin/env python3
"""Review 116: replay of the Lemma V1 correction.

A CORRECTION, and the OLDEST of the audit's findings to be repaired.

Lemma V1 of YM4-LEVELS-R106 states sigma beta (1 + c M eps) < 1 - c m eps.  Both occurrences are the
SAME distortion counted over different sets - M = 192 plaquettes against m = 3 levels - so they are
LOCKED AT M/m = 64 and a solution must move them together.  The program bisects the left as a free
variable while the right stays FROZEN at 3/1000, and the answer it returns asserts a left-hand
distortion about 1134 times the right-hand one it was solved against.

Solved with one eps the condition gives c M eps < M (1 - sigma beta) / (sigma beta M + m), which rises
to M/m = 64 as beta falls to zero and NEVER REACHES IT.  The reported 217841499/10^6 exceeds 64, so it
was unattainable at ANY coupling, not merely at the model's.

The defensible values are 49326278/10^6 at the model coupling and 6222222/10^6 at the instance one,
and the gain over the old 64/100 is about SEVENTY-SEVEN fold where Review 106 reported about THREE
HUNDRED AND FORTY.  THE GAIN IS STILL REAL AND LARGE; what is withdrawn is its size.

Theorem V0, Theorem V and Lemma V2 are UNTOUCHED, no later review consumes this number, and Review
106's frozen receipt is NOT rewritten - though its node scope is updated to carry the correction.

Written note: docs/certificate-atlas/NOTE-YM4-BUDGET-R116-20261226.md.  No status promotion;
YM4-LANDING-R94 and YM4-BRIDGE-R89 stay CONDITIONAL and the checked endpoint stays at beta <= 17/50.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe PR #62, merged at e374b5a69db2fb46e4d19677db0e834989611283.
Byte-identical: the program needed no change to pass the no-float gate.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review116"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "e374b5a69db2fb46e4d19677db0e834989611283"
PROGRAM = (BOX / "budget116.py", "c7a4158ebc8bb795d180d23fc90b764c67aba99921f5310d1be7fed3b09a4afd")
RECEIPT = (ATLAS / "EXPECTED-YM4-R116-BUDGET-20261226.hbp", "e11b15667c8cd64a933e1c6f701f9ef83e0fa262de9992dea1f33e396eeace23")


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
    print("R116_PINS|source=Metatagging-data-for-a-Quantum-universe#62,merge=%s|programs=1|receipts=1"
          "|receipt_byte_identical_to_source=YES|program_change=NONE|solver=NONE|json=0" % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R116_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    lines = RECEIPT[0].read_text().splitlines()
    need(len(lines) == 7, "receipt lines")
    need("R116_H1 statement=THE_TWO_SIDES_OF_LEMMA_V1_WERE_SOLVED_AT_DIFFERENT_VALUES" in lines[0]
         and "left_hand_c_M_eps=BISECTED_AS_A_FREE_VARIABLE" in lines[0]
         and "right_hand_c_m_eps=FROZEN_AT_c_LEVELS_EPS=3/1000" in lines[0]
         and "reported_left=217841499/1000000|matching_right=192/1000" in lines[0]
         and "they_differ_by_about=1134_FOLD|but_they_are_locked_at=M_over_m=64" in lines[0]
         and "reproduced_from_review_106=YES" in lines[0], "H1 the defect")
    need("R116_H2 statement=THE_REPORTED_VALUE_IS_ABOVE_A_CEILING_THAT_HOLDS_AT_EVERY_COUPLING"
         in lines[1]
         and "ceiling=M/m=192/3" in lines[1]
         and "reported_exceeds_the_ceiling=YES" in lines[1]
         and "so_it_was_unattainable_at_ANY_coupling=YES|couplings_probed=6" in lines[1],
         "H2 the ceiling")
    need("R116_H3 statement=THE_DEFENSIBLE_VALUES" in lines[2]
         and "at_the_model_beta_1/439=49326278/1000000_EXACTLY_83904/1701" in lines[2]
         and "at_the_instance_beta_1/16=6222222/1000000_EXACTLY_2688/432" in lines[2],
         "H3 the values")
    need("R116_H4 statement=THE_GAIN_IS_REAL_AND_REMAINS_LARGE" in lines[3]
         and "reported_gain=ABOUT_340_FOLD|corrected_gain=ABOUT_77_FOLD" in lines[3]
         and "symmetric_reading_allowance=437/441" in lines[3]
         and "so_this_correction_adopts=ABOUT_77_FOLD" in lines[3], "H4 the gain")
    need("R116_SCOPE_NOTE statement=WHAT_DOES_NOT_MOVE" in lines[4]
         and "theorem_V0=UNTOUCHED|theorem_V=UNTOUCHED|lemma_V2=UNTOUCHED" in lines[4]
         and "no_later_review_consumes_this_number=YES" in lines[4], "what does not move")
    need("R116_CONTROLS" in lines[5] and "rejected=8/8" in lines[5], "controls")
    need("class=CORRECTION|node=YM4-BUDGET-R116" in lines[6]
         and "corrects=LEMMA_V1_OF_YM4-LEVELS-R106" in lines[6]
         and "the_gain_is_still_real_and_large=YES" in lines[6]
         and "oldest_audit_finding_repaired=YES" in lines[6]
         and "R94_stays=CONDITIONAL|R89_stays=CONDITIONAL" in lines[6]
         and "checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN" in lines[6], "scope")
    print("R116_THEOREM|corrects=LEMMA_V1|reported=217841499/1000000|corrected=49326278/1000000"
          "|ceiling=64|gain=77_NOT_340|still_a_large_gain=YES|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = (
        ("SLICE = 192  ", "SLICE = 1920 ",
         b"ArithmeticError: the two sides are not further apart than their fixed ratio"),
        ("LEVELS = 3   ", "LEVELS = 1   ",
         b"ArithmeticError: the model figure is not reproduced"),
        ("    den = sigma*bn*cap + m*bd", "    den = sigma*bn*cap",
         b"ArithmeticError: an allowance reached or passed the ceiling"),
        ("    num = cap*(bd - sigma*bn)", "    num = cap*bd",
         b"ArithmeticError: the corrected instance value is not smaller"),
        ("    return (cap, m)", "    return (cap*1000, m)",
         b"ArithmeticError: the reported value does not exceed the ceiling"),
        ("    inner = grid - LEVELS*CONST*grid*EPS[0]//EPS[1]", "    inner = grid",
         b"ArithmeticError: the model figure is not reproduced"),
        ("    need((shown_model, shown_inst) == (49326278, 6222222),",
         "    need((shown_model, shown_inst) == (49326279, 6222222),",
         b"ArithmeticError: a corrected figure moved"),
        ("    need((gain_reported, gain_corrected, gain_symmetric) == (340, 77, 1),",
         "    need((gain_reported, gain_corrected, gain_symmetric) == (340, 340, 1),",
         b"ArithmeticError: a gain figure moved"),
        ("if e & 1:", "if e & 2:", b"ArithmeticError: controls"),
    )
    source = PROGRAM[0].read_text()
    for before, after, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            need(source.count(before) == 1, "mutation anchor")
            path = Path(tmp, "budget116.py")
            path.write_text(source.replace(before, after))
            code, out, err = run(path, True)
            rejected += (code != 0 and err.strip().endswith(reason)) or out != RECEIPT[0].read_bytes()
    need(rejected == 11, "tamper controls")
    print("R116_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|plaquette_count_inflated=REJECTED"
          "|level_count_understated=REJECTED|level_term_dropped=REJECTED"
          "|coupling_term_dropped=REJECTED|ceiling_inflated=REJECTED"
          "|frozen_right_hand_side_removed=REJECTED|corrected_figure_moved=REJECTED"
          "|corrected_gain_claimed_equal_to_reported=REJECTED|broken_power_helper=REJECTED"
          "|rejected=11/11|json=0")
    print("R116_SCOPE|class=CORRECTION|node=YM4-BUDGET-R116"
          "|corrects=LEMMA_V1_OF_YM4-LEVELS-R106"
          "|defect=THE_TWO_SIDES_WERE_SOLVED_AT_DIFFERENT_VALUES_THOUGH_LOCKED_AT_M_OVER_m=64"
          "|withdrawn=217841499/1000000,6975999/1000000,THE_FACTOR_OF_ABOUT_340"
          "|corrected=49326278/1000000,6222222/1000000,A_FACTOR_OF_ABOUT_77"
          "|ceiling_that_holds_at_every_coupling=M/m=64|reported_exceeded_it=YES"
          "|the_gain_is_still_real_and_large=YES"
          "|theorem_V0_theorem_V_lemma_V2=UNTOUCHED|no_later_review_consumes_this_number=YES"
          "|review_106_receipt_rewritten=NO|its_node_scope_carries_the_correction=YES"
          "|found_by=AN_ADVERSARIAL_AGENT_REVIEW_NOT_BY_THE_AUTHOR"
          "|oldest_audit_finding_repaired=YES"
          "|advances_the_open_question=NO|closes_the_open_problem=NO"
          "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
          "|R94_stays=CONDITIONAL|R89_stays=CONDITIONAL"
          "|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
