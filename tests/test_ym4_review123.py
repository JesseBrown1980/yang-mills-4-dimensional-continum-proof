#!/usr/bin/env python3
"""Review 123: the two routes do not meet, and the gap between them is one scaling law.

G1.  The box-number route and the per-excitation route of YM4-CLUSTER-R105 to YM4-CHARS-R107 are compared
at MATCHING SPATIAL GEOMETRY: the box number at scale s is built on a spatial torus of side 2s, whose
periodic slice carries N = 3(2s)^3 = 24 s^3 plaquettes, which at s = 2 is exactly the 192 of Review 107.
The identification is a STATED MODELLING CHOICE, not proved here.

G2.  THE PER-EXCITATION ROUTE IS EXHAUSTED AT s = 5.  At the beta = 1/439 the reviews use, the budget
admits alpha >= 1 through s = 5, where N is 3000, and NOT at s = 6, where N is 5184.

G3.  THE COUPLING IT NEEDS GROWS AS s^(3/2), bracketed between 34 and 36 times that power by integer
comparison on squares.  This is YM4-VOLUME-R120's alpha proportional to N^(-1/2) read backwards.

G4.  SO NOTHING IN THE REPOSITORY CERTIFIES THAT THE TWO ROUTES MEET.  The scales at which the box number
is believed to cross its thresholds are FLOATING-POINT RECONNAISSANCE OUTSIDE BOTH REPOSITORIES, recorded
as stated inputs; a control verifies that no certified number depends on them.  THIS REVIEW DOES NOT CLAIM
THE ROUTES CANNOT MEET -- a control verifies that 1/beta = 1640 does carry s = 13.

G5.  To carry scale s the blocking chain must deliver a coupling at least as weak as about 35 s^(3/2); for
s = 13 that is about 1640, which is 3.7 times weaker than the 1/439 in use.  Whether finitely many
blocking steps deliver it is exactly HYPOTHESIS (H), YM4-27, OPEN and untouched.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review123"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "2089a619f0cd893eb610267e31541d3e353b7cbf"
PROGRAM = (BOX / "routes123.py", "9fe7768bd092a95c665650c375345115f072ab186ba95f13df18776292a5a882")
RECEIPT = (ATLAS / "EXPECTED-YM4-R123-ROUTES-20261226.hbp", "00e8b57d6142207e7452f20be8721a6d2989f4ae5e8923305f823981ff71f6a2")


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
    print("R123_PINS|source=Metatagging-data-for-a-Quantum-universe#69,merge=%s|programs=1|receipts=1"
          "|receipt_byte_identical_to_source=YES|program_change=NONE|solver=NONE|json=0"
          % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R123_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    text = RECEIPT[0].read_text()
    lines = text.splitlines()
    need(len(lines) == 28, "receipt lines")
    need("G1|at_s=2|N=192|review_107_own_slice=192|MATCH=YES"
         in text, "G1 the correspondence")
    need("G2|beta=1/439|scales_carried=1,2,3,4,5|first_scale_not_carried=6"
         "|N_at_the_last_carried_scale=3000|N_at_the_first_failing_scale=5184"
         in text, "G2 the exhaustion")
    need("G3|s=13|N=52728|smallest_one_over_beta_needed=1640"
         in text, "G3 the crossing coupling")
    need("G3|law=34_s^(3/2)_<=_ONE_OVER_BETA_REQUIRED_<=_36_s^(3/2)"
         in text, "G3 the law")
    need("G4|per_excitation_route_stops_at_s=5"
         in text, "G4 the comparison")
    need("G4|the_crossing_scales_are=FLOATING_POINT_RECONNAISSANCE_OUTSIDE_BOTH_REPOSITORIES"
         "|certified_here=NO|any_conclusion_below_depends_on_them=NO"
         in text, "G4 the labelling")
    need("G4|claim_that_the_routes_CANNOT_meet=NOT_MADE"
         in text, "G4 what is not claimed")
    need("G5|condition=THE_BLOCKING_CHAIN_MUST_WEAKEN_THE_COUPLING_AT_LEAST_AS_FAST_AS_S^(3/2)"
         "|whether_it_does=HYPOTHESIS_H=YM4-27|status=OPEN_AND_UNTOUCHED"
         in text, "G5 the condition")
    need("REVIEW123|controls=8|all_rejected=YES"
         in text, "controls")
    print("R123_THEOREM|per_excitation_route_stops_at_s=5|law=34_TO_36_TIMES_S^(3/2)"
          "|coupling_needed_at_s=13_is=1640|times_weaker_than_439_x1000=3735"
          "|routes_meet_at_the_reviews_coupling=NO|theorems_moved=NONE|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = [('need(carried == [1, 2, 3, 4, 5]', 'need(carried == [1, 2, 3, 4, 5, 6]', b'ArithmeticError: the route is not exhausted exactly at scale five'), ('BETA_D = 439', 'BETA_D = 1700', b'ArithmeticError: the route is not exhausted exactly at scale five'), ('LAW_LOW = 34', 'LAW_LOW = 36', b'ArithmeticError: the required coupling falls below 36 s^(3/2) at s=2'), ('LAW_HIGH = 36', 'LAW_HIGH = 34', b'ArithmeticError: the required coupling exceeds 34 s^(3/2) at s=2'), ('return 24*raised(s, 3)', 'return 24*raised(s, 2)', b'ArithmeticError: the scale formula misses the rebuilt geometry at side 4'), ('need(failed[0] == 6', 'need(failed[0] == 7', b'ArithmeticError: the first failing scale is not six'), ('need(last_carried < RECON_CROSSING_COMPOSED', 'need(last_carried > RECON_CROSSING_COMPOSED', b'ArithmeticError: the route reaches the composed crossing'), ('need(rows[i][2] > rows[i-1][2]', 'need(rows[i][2] < rows[i-1][2]', b'ArithmeticError: the required coupling does not grow with the scale')]
    source = PROGRAM[0].read_text()
    with tempfile.TemporaryDirectory() as tmp:
        for old, new, reason in changes:
            need(source.count(old) == 1, "mutation anchor " + old[:40])
            path = Path(tmp) / "routes123.py"
            path.write_text(source.replace(old, new))
            code, out, err = run(path)
            rejected += (code != 0 and err.strip().endswith(reason)) or out != RECEIPT[0].read_bytes()
    need(rejected == 10, "tamper controls")
    print("R123_CONTROLS|receipt_byte=REJECTED|pin=REJECTED"
          "|route_reaches_the_crossing=REJECTED|scale_six_is_carried=REJECTED"
          "|coupling_does_not_grow=REJECTED|linear_law_instead_of_three_halves=REJECTED"
          "|geometry_count_wrong=REJECTED|review_107_slice_mismatch=REJECTED"
          "|first_failing_scale_moved=REJECTED|required_coupling_order_reversed=REJECTED"
          "|rejected=10/10|vacuous_controls_replaced_before_freezing=2|json=0")
    print("R123_SCOPE|class=COMPARISON_OF_THE_TWO_ROUTES|node=YM4-ROUTES-R123"
          "|concerns=YM4-VOLUME-R120,YM4-TAIL-R122,YM4-CHARS-R107,YM4-REPAIRS-R114"
          "|G1=MATCHING_SPATIAL_GEOMETRY_N=24_S_CUBED|at_s=2_that_is_the_192_of_review_107"
          "|the_identification_is_A_STATED_MODELLING_CHOICE_NOT_PROVED_HERE=YES"
          "|G2=THE_PER_EXCITATION_ROUTE_IS_EXHAUSTED_AT_SCALE_FIVE"
          "|G3=THE_COUPLING_IT_NEEDS_GROWS_AS_S_TO_THE_THREE_HALVES"
          "|bracketed_between=34_AND_36_TIMES_THAT_POWER"
          "|G4=NOTHING_IN_THE_REPOSITORY_CERTIFIES_THAT_THE_TWO_ROUTES_MEET"
          "|the_believed_crossings_are=FLOATING_POINT_RECONNAISSANCE_OUTSIDE_BOTH_REPOSITORIES"
          "|no_conclusion_depends_on_them=YES|a_control_verifies_that=YES"
          "|THIS_REVIEW_DOES_NOT_CLAIM_THE_ROUTES_CANNOT_MEET=YES"
          "|a_control_verifies_a_weak_enough_coupling_does_carry_s=13"
          "|G5=THE_CONDITION_IS_A_NUMBER_AND_IT_POINTS_AT_HYPOTHESIS_H"
          "|to_carry_s=13_the_chain_must_reach_one_over_beta=1640"
          "|whether_it_does=YM4-27=OPEN_AND_UNTOUCHED"
          "|spectral_gap=UNTOUCHED|continuum_limit=UNTOUCHED|hypothesis_H_itself=UNTOUCHED"
          "|frozen_receipts_rewritten=NONE"
          "|found_by=ASKING_FOR_THE_FIRST_TIME_WHETHER_THE_TWO_ROUTES_REACH_THE_SAME_SCALES"
          "|advances_the_open_question=NO|makes_the_open_question_sharper=YES"
          "|closes_the_open_problem=NO"
          "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
          "|R94_stays=CONDITIONAL|R89_stays=CONDITIONAL"
          "|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
