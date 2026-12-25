#!/usr/bin/env python3
"""Review 110: replay of the correction, the absorbing region and the composed chain.

YM4-CLUSTER-R105 to YM4-FOUR-R109 used the threshold exp(e) <= 1 + 1/25, which is LOOSER than the
registered requirement e(2) <= 359/10000.  Z0 CORRECTS IT with an exact rational bound on the
exponential: the cap per excitation falls from 4436565 to 4244683 millionths and the admissible departure
from 3436565 to 3244683 over sixteen million.  NOTHING FAILS, because the headroom absorbs it.

Z1: THE REGION rho <= 1/55 IS ABSORBING and super-exponentially contracting - one step from the boundary
lands below ten to the minus eight, two steps below ten to the minus thirty-three.  Z2: the corrected
budget is met at six probes across the region, worst at the boundary with headroom 48910199, and the
probe at one over four hundred and thirty-nine reproduces the figure of YM4-FOUR-R109.  Z3: the chain
composed under ONE hypothesis, that some blocking step reaches the region.

THAT HYPOTHESIS IS NOT PROVED HERE AND NOTHING HERE WEAKENS IT.  It is the remaining physics and it is
open.  Everything downstream of it is now proved or computed; it itself is untouched.

Written note: docs/certificate-atlas/NOTE-YM4-CLOSE-R110-20261224.md.  No status promotion;
YM4-LANDING-R94 stays CONDITIONAL and the checked homogeneous endpoint stays at beta <= 17/50.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe PR #55, merged at 89d27e26bef2eb178ee7fbf14e569a471505dd5a.
Byte-identical: the program needed no change to pass the no-float gate.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review110"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "89d27e26bef2eb178ee7fbf14e569a471505dd5a"
PROGRAM = (BOX / "close110.py", "a8163d085ee2ff02c0d28830e14db2a84c161414eb4caad7e8e50bd48cf288ab")
RECEIPT = (ATLAS / "EXPECTED-YM4-R110-CLOSE-20261224.hbp", "f86c416cd53c4020a67b8f05bb4f0ecbbb7935f7be3fbabeeb8dd02488c095ce")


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
    print("R110_PINS|source=Metatagging-data-for-a-Quantum-universe#55,merge=%s|programs=1|receipts=1"
          "|receipt_byte_identical_to_source=YES|program_change=NONE|solver=NONE|json=0" % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R110_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    lines = RECEIPT[0].read_text().splitlines()
    need(len(lines) == 8, "receipt lines")
    need("R110_Z0 statement=THE_THRESHOLD_USED_BY_REVIEWS_105_TO_109_WAS_LOOSER_THAN_THE"
         "_REGISTERED_ONE|evidence=PROVED_AND_CERTIFIED|registered_e2=359/10000" in lines[0]
         and "exp_bound_at_most=1036553/1000000|old_threshold=1+1/25" in lines[0]
         and "old_cap_per_excitation=4436565/1000000"
             "|corrected_cap_per_excitation=4244683/1000000" in lines[0]
         and "old_requirement=3436565/16000000|corrected_requirement=3244683/16000000"
             "|nothing_fails=YES" in lines[0], "Lemma Z0")
    need("R110_Z1 statement=THE_STRONG_COUPLING_REGION_IS_ABSORBING_AND_SUPER_EXPONENTIALLY"
         "_CONTRACTING" in lines[1]
         and "region=rho_at_most_1/55|after_one_step_below=1/100000000" in lines[1]
         and "each_step_strictly_decreases_the_suppression=YES" in lines[1], "Theorem Z1")
    need("R110_Z2 statement=THE_CORRECTED_BUDGET_HOLDS_EVERYWHERE_IN_THE_REGION" in lines[2]
         and "probes=6|worst_is_at_the_boundary=YES" in lines[2]
         and "corrected_requirement=3244683/16000000" in lines[2], "Theorem Z2")
    need("1/55:departure_at_most=4146224921493810047907" in lines[3]
         and "headroom=48910199" in lines[3]
         and "1/439:departure_at_most=16082311630685963" in lines[3]
         and "headroom=12609672798098" in lines[3], "the probe table")
    need("R110_Z3 statement=THE_CHAIN_CLOSES_UNDER_ONE_HYPOTHESIS" in lines[4]
         and "hypothesis=SOME_BLOCKING_STEP_REACHES_rho_AT_MOST_1/55" in lines[4]
         and "link4=THE_BOX_NUMBER_IS_INSIDE_THE_REGISTERED_THRESHOLD_359/10000" in lines[4]
         and "link5=THE_SPECTRAL_RATIO_AT_THAT_SCALE_835/1000" in lines[4]
         and "hypothesis_proved_here=NO|hypothesis_weakened_here=NO" in lines[4], "Theorem Z3")
    need("R110_CONTROLS rejected=7/7" in lines[5], "controls")
    need("corrects=THE_THRESHOLD_OF_REVIEWS_105_TO_109|nothing_fails=YES" in lines[6]
         and "the_hypothesis=FINITELY_MANY_BLOCKING_STEPS_REACH_THE_STRONG_COUPLING_REGION"
             "|proved_here=NO|weakened_here=NO|this_is_the_remaining_physics=YES" in lines[6]
         and "keeps=EVERY_CONCLUSION_OF_REVIEWS_101_TO_109|closes_the_open_problem=NO" in lines[6],
         "scope")
    need("no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN" in lines[7],
         "endpoint")
    print("R110_THEOREM|proved=LEMMA_Z0,THEOREM_Z1,THEOREM_Z2,THEOREM_Z3"
          "|corrects=THE_THRESHOLD_OF_YM4-CLUSTER-R105_TO_YM4-FOUR-R109|nothing_fails=YES"
          "|corrected_requirement=3244683/16000000|region_is_absorbing=YES"
          "|worst_headroom_in_the_region=48910199|chain_closes_under_one_hypothesis=YES"
          "|that_hypothesis_is_open=YES|conclusions_changed=NONE|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = (
        ("    need(tn*OLD_THRESHOLD[1] < td*(OLD_THRESHOLD[1]+OLD_THRESHOLD[0]),",
         "    need(tn*OLD_THRESHOLD[1] > td*(OLD_THRESHOLD[1]+OLD_THRESHOLD[0]),",
         b"ArithmeticError: the registered threshold is not tighter than the one that was used"),
        ('    need(en*od < on*ed, "the corrected requirement is not tighter")',
         '    need(en*od > on*ed, "the corrected requirement is not tighter")',
         b"ArithmeticError: the corrected requirement is not tighter"),
        ('        need(na*b < a*nb, "the step did not decrease the suppression")',
         '        need(na*b > a*nb, "the step did not decrease the suppression")',
         b"ArithmeticError: the step did not decrease the suppression"),
        ('        need(dn*ed <= en*dd, "the departure exceeds the corrected requirement")',
         '        need(dn*ed >= en*dd, "the departure exceeds the corrected requirement")',
         b"ArithmeticError: the departure exceeds the corrected requirement"),
        ("    tail_num = raised(xn, terms+1)*(xd*(terms+2))", "    tail_num = 0",
         b"ArithmeticError: the series tail was dropped"),
        ("    dim = raised(n+1, PATCH[2])", "    dim = raised(n+1, PATCH[2]-1)",
         b"ArithmeticError: the minimal surface weight is wrong"),
        ("    need(steps[1][0]*raised(10, 33) < steps[1][1], "
         '"two steps do not land below ten to the minus 33")',
         "    need(steps[1][0]*raised(10, 36) < steps[1][1], "
         '"two steps do not land below ten to the minus 33")',
         b"ArithmeticError: two steps do not land below ten to the minus 33"),
        ('        need(2*rem[0] < rem[1], "the probe is outside the radius")',
         '        need(2*rem[0] > rem[1], "the probe is outside the radius")',
         b"ArithmeticError: the probe is outside the radius"),
        ("if e & 1:", "if e & 2:", b"ArithmeticError: the minimal surface weight is wrong"),
    )
    source = PROGRAM[0].read_text()
    for before, after, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            need(source.count(before) == 1, "mutation anchor")
            path = Path(tmp, "close110.py")
            path.write_text(source.replace(before, after))
            code, out, err = run(path, True)
            rejected += (code != 0 and err.strip().endswith(reason)) or out != RECEIPT[0].read_bytes()
    need(rejected == 11, "tamper controls")
    print("R110_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|threshold_comparison_inverted=REJECTED"
          "|corrected_requirement_inverted=REJECTED|step_claimed_to_increase=REJECTED"
          "|departure_check_inverted=REJECTED|exponential_tail_dropped=REJECTED"
          "|minimal_surface_power_changed=REJECTED|two_step_bound_overstated=REJECTED"
          "|radius_check_inverted=REJECTED|broken_power_helper=REJECTED|rejected=11/11|json=0")
    print("R110_SCOPE|class=CORRECTION_AND_COMPOSITION|node=YM4-CLOSE-R110"
         "|corrects=THE_THRESHOLD_OF_YM4-CLUSTER-R105_TO_YM4-FOUR-R109"
         "|the_threshold_used_was_LOOSER_than_the_registered_one=YES|nothing_fails=YES"
         "|corrected_cap_per_excitation=4244683/1000000|corrected_requirement=3244683/16000000"
         "|proves=THE_STRONG_COUPLING_REGION_IS_ABSORBING"
         "|worst_headroom_in_the_region=48910199_AT_THE_BOUNDARY"
         "|composes=THE_CHAIN_UNDER_ONE_HYPOTHESIS"
         "|hypothesis=FINITELY_MANY_BLOCKING_STEPS_REACH_THE_STRONG_COUPLING_REGION"
         "|hypothesis_proved_here=NO|hypothesis_weakened_here=NO"
         "|this_is_the_remaining_physics_and_it_is_OPEN=YES"
         "|earlier_conditional_scopes_stand=YES"
         "|conclusions_of_YM4-BOUND-R101_TO_YM4-FOUR-R109=UNCHANGED|closes_the_open_problem=NO"
         "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
         "|R94_stays=CONDITIONAL|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
