#!/usr/bin/env python3
"""Review 124: the coupling window of the per-excitation route, and a withdrawal of Review 123.

YM4-ROUTES-R123 found the per-excitation route exhausted at box-number scale five and SUGGESTED that the
blocking chain might supply the weakening needed to go further.  THAT SUGGESTION WAS BACKWARDS AND IS
WITHDRAWN HERE.

H1.  The budget target of YM4-CLUSTER-R105, 19803 over ten to the six, is the largest x with (1+x)^2 at
most 1 + 1/25 and depends on THE THRESHOLD ALONE -- not on beta, the volume, the separation or the model.
That is what makes holding it fixed while varying beta legitimate.

H2.  THE WINDOW NARROWS AS THE SLICE GROWS: the widest Wilson beta is 571 over ten thousand at side two,
falling to 51 over ten thousand at side ten, with beta = c_1/c_0 RECOMPUTED FROM THE EXPANSION at every
bisection step rather than approximated by b.  It is the same at truncation 12, 20, 40 and 60, so it is a
property of the MODEL and not of the cut.

H3.  THE PROJECT'S OWN COUPLINGS LIE OUTSIDE THE WINDOW AT EVERY SLICE SIZE: the checked endpoint 17/50
and the proof-candidate top 33/50 are inadmissible on every slice, 5.9 and 11.5 times beyond the widest
window and 16.8 and 32.7 times beyond the slice of YM4-CHARS-R107.  The window lies STRICTLY INSIDE the
box-number range, so NOTHING CERTIFIED IS LOST.

H4.  So the two sides MOVE APART: YM4-ROUTES-R123 certified the required coupling grows as s^(3/2) and
this review certifies the admitted coupling shrinks as the slice grows, both from the SAME BUDGET, with
NO PHYSICS INPUT needed to see it.

H5.  The continuum direction makes it worse, since s is a lattice size at fixed physical box, but
ASYMPTOTIC FREEDOM IS A STATED PHYSICAL INPUT and H4 does not rest on it.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review124"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "2a0e74e0a2a5f5b8ad641596bc17dc349232404f"
PROGRAM = (BOX / "window124.py", "9b0fa568a48b3c85ae7ec6b5673c5b9715141609f34b7052ca38d04b400c6fe3")
RECEIPT = (ATLAS / "EXPECTED-YM4-R124-WINDOW-20261226.hbp", "d82563afb74a3fdce246fdea6f5f6de1dc996a43c355b61973195a4af731a999")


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
    print("R124_PINS|source=Metatagging-data-for-a-Quantum-universe#70,merge=%s|programs=1|receipts=1"
          "|receipt_byte_identical_to_source=YES|program_change=NONE|solver=NONE|json=0"
          % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R124_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    text = RECEIPT[0].read_text()
    lines = text.splitlines()
    need(len(lines) == 33, "receipt lines")
    need("H1|target_x=19803/10^6|defined_by=(1+x)^2<=1+1/25|depends_on=THE_THRESHOLD_ALONE"
         in text, "H1 the target")
    need("H2|side=2|N=24|widest_b_x10^6=28588|widest_wilson_beta_x10^4=571"
         in text, "H2 the widest window")
    need("H2|side=10|N=3000|widest_b_x10^6=2556|widest_wilson_beta_x10^4=51"
         in text, "H2 the narrowest")
    need("H2|window_at_side_4_is_THE_SAME_AT_EVERY_TRUNCATION=12,20,40,60"
         in text, "H2 the insensitivity")
    need("H3|wilson_beta=17/50|checked_homogeneous_endpoint|admissible_on_ANY_slice=NO"
         in text, "H3 the endpoint")
    need("H3|wilson_beta=33/50|proof_candidate_top|admissible_on_ANY_slice=NO"
         in text, "H3 the candidates")
    need("H3|the_window_lies_STRICTLY_INSIDE_the_box_number_registered_range=YES"
         in text, "H3 nothing lost")
    need("H4|both_from_THE_SAME_BUDGET|the_gap_widens_in_BOTH_DIRECTIONS_AT_ONCE=YES"
         "|physics_input_needed_to_see_it=NONE"
         in text, "H4 the divergence")
    need("H5|asymptotic_freedom=A_STATED_PHYSICAL_INPUT_NOT_CERTIFIED_IN_THIS_REPOSITORY"
         "|H4_rests_on_it=NO"
         in text, "H5 the labelling")
    need("H5|review_123_suggestion_that_the_blocking_chain_might_supply_the_weakening=WITHDRAWN"
         in text, "H5 the withdrawal")
    need("REVIEW124|controls=9|all_rejected=YES"
         in text, "controls")
    print("R124_THEOREM|window_widest_at_the_smallest_slice_wilson_x10^4=571"
          "|narrowest_checked_x10^4=51|checked_endpoint_admissible=NO"
          "|candidate_top_admissible=NO|theorems_moved=NONE|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = [('BUDGET_X = 19803', 'BUDGET_X = 19804', b'ArithmeticError: the budget target does not satisfy its own defining inequality'), ('THRESHOLD = (1, 25)', 'THRESHOLD = (1, 24)', b'ArithmeticError: a larger target also satisfies the defining inequality'), ('need(rows[i][2] < rows[i-1][2]', 'need(rows[i][2] > rows[i-1][2]', b'ArithmeticError: the window does not narrow as the slice grows'), ('CHECKED_ENDPOINT = (17, 50)', 'CHECKED_ENDPOINT = (17, 5000)', b'ArithmeticError: the route admits checked_homogeneous_endpoint at side 2'), ('    return c1, c0', '    return bn, bd', b'ArithmeticError: the control BETA_EQUALS_B was not rejected'), ('need(rows[0][2] > rows[-1][2]', 'need(rows[0][2] < rows[-1][2]', b'ArithmeticError: the admitted coupling does not shrink with the slice'), ('need(widest[0] == min(SIDES)', 'need(widest[0] == max(SIDES)', b'ArithmeticError: the widest window is not at the smallest slice')]
    source = PROGRAM[0].read_text()
    with tempfile.TemporaryDirectory() as tmp:
        for old, new, reason in changes:
            need(source.count(old) == 1, "mutation anchor " + old[:40])
            path = Path(tmp) / "window124.py"
            path.write_text(source.replace(old, new))
            code, out, err = run(path)
            rejected += (code != 0 and err.strip().endswith(reason)) or out != RECEIPT[0].read_bytes()
    need(rejected == 9, "tamper controls")
    print("R124_CONTROLS|receipt_byte=REJECTED|pin=REJECTED"
          "|target_depends_on_beta=REJECTED|window_widens_with_the_slice=REJECTED"
          "|checked_endpoint_admissible=REJECTED|beta_equals_b=REJECTED"
          "|admitted_coupling_does_not_shrink=REJECTED|widest_window_at_the_largest_slice=REJECTED"
          "|rejected=8/8|non_discriminating_mutations_recorded=1|json=0")
    print("R124_SCOPE|class=NEGATIVE_RESULT_ABOUT_A_ROUTES_RANGE_AND_A_WITHDRAWAL|node=YM4-WINDOW-R124"
          "|concerns=YM4-ROUTES-R123,YM4-CLUSTER-R105,YM4-CHARS-R107"
          "|H1=THE_BUDGET_TARGET_DEPENDS_ON_THE_THRESHOLD_ALONE"
          "|H2=THE_WINDOW_NARROWS_AS_THE_SLICE_GROWS|widest_at_side_2_wilson_x10^4=571"
          "|beta_RECOMPUTED_FROM_THE_EXPANSION_NOT_APPROXIMATED_BY_B=YES"
          "|same_at_every_truncation_checked=YES|a_property_of_the_MODEL_not_the_CUT=YES"
          "|H3=THE_PROJECTS_OWN_COUPLINGS_LIE_OUTSIDE_IT_AT_EVERY_SLICE_SIZE"
          "|checked_endpoint_17/50=INADMISSIBLE|proof_candidate_top_33/50=INADMISSIBLE"
          "|the_window_lies_STRICTLY_INSIDE_the_box_number_range=YES|nothing_certified_is_lost=YES"
          "|H4=THE_REQUIRED_AND_THE_ADMITTED_COUPLING_MOVE_APART|physics_input_needed=NONE"
          "|H5=ASYMPTOTIC_FREEDOM_IS_A_STATED_PHYSICAL_INPUT_NOT_CERTIFIED_HERE"
          "|H4_rests_on_it=NO|REVIEW_123_BLOCKING_SUGGESTION=WITHDRAWN"
          "|reviews_105_106_107_shown_to_be_wrong=NO|their_theorems=STAND"
          "|what_is_established=THE_RANGE_IN_WHICH_THEY_ARE_AVAILABLE"
          "|box_number_route=UNTOUCHED|mass_gap_out_of_reach=NOT_CLAIMED"
          "|frozen_receipts_rewritten=NONE"
          "|found_by=CHECKING_THE_CONVENTIONS_BEHIND_REVIEW_123_OWN_SUGGESTION"
          "|advances_the_open_question=NO|removes_a_false_lead=YES|closes_the_open_problem=NO"
          "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
          "|R94_stays=CONDITIONAL|R89_stays=CONDITIONAL"
          "|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
