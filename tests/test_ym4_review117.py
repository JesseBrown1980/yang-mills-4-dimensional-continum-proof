#!/usr/bin/env python3
"""Review 117: replay of the four stale-receipt corrections.

A HOUSEKEEPING CORRECTION, the LAST of the audit's open items.  NO THEOREM IS WITHDRAWN AND NO
CONCLUSION CHANGES: every defect is in what a receipt or a note SAYS about a result, not in the result.

J1.  YM4-CLOSE-R110 corrected the budget from 4436565 to 4244683 millionths and the requirement from
3436565 to 3244683 over sixteen million, FORWARD ONLY.  YM4-BLOCK-R108 and YM4-FOUR-R109 still carry
the superseded ALPHA in their programs and their FROZEN RECEIPTS.  All ELEVEN departures those reviews
publish clear the CORRECTED requirement, smallest headroom TWENTY-TWO fold, so nothing fails; the
target they name is what is wrong.

J2.  Theorem S of YM4-CLUSTER-R105 sums only to LEVELS = 4 with NOTHING BOUNDING THE TAIL.  Summed to
the honest limit of N = 192 plaquettes the bound holds and THE LARGEST ADMISSIBLE ALPHA IS UNCHANGED to
the grid unit; the whole tail beyond level four is 1224160140 parts per 10^18 of the budget, and beyond
level eight under one part per 10^18.  An explicit majorant is supplied and dominates the exact tail,
so the truncation is CERTIFIED rather than assumed.

J3.  Section 5 of Review 91 quotes x <= 0.006873 where its last cell certifies 6886540/10^9 - a
displayed upper bound claiming MORE than was proved.

J4.  Review 85's evidence table says recon85.py gives the same numbers as reach85.py; it gives
41434071/10^9 where reach85.py gives 41584/10^6.

Written note: docs/certificate-atlas/NOTE-YM4-STALE-R117-20261226.md.  No status promotion;
YM4-LANDING-R94 and YM4-BRIDGE-R89 stay CONDITIONAL and the checked endpoint stays at beta <= 17/50.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe PR #63, merged at aa2d91ba9829c5d9f356b90e0b205d347aa6a41d.
Byte-identical: the program needed no change to pass the no-float gate.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review117"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "aa2d91ba9829c5d9f356b90e0b205d347aa6a41d"
PROGRAM = (BOX / "stale117.py", "532f773ac8cb1b6915b0ede3f15726a7c201b8b4f43b2b5da984851e42357501")
RECEIPT = (ATLAS / "EXPECTED-YM4-R117-STALE-20261226.hbp", "05c73388621104d2dbc1ae6426e4139c9f78bc77c9b6a20852fd51c6d4049e4c")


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
    print("R117_PINS|source=Metatagging-data-for-a-Quantum-universe#63,merge=%s|programs=1|receipts=1"
          "|receipt_byte_identical_to_source=YES|program_change=NONE|solver=NONE|json=0" % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R117_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    lines = RECEIPT[0].read_text().splitlines()
    need(len(lines) == 7, "receipt lines")
    need("R117_J1 statement=REVIEW_110_APPLIED_ITS_CORRECTION_FORWARD_ONLY" in lines[0]
         and "reviews_still_carrying_the_superseded_target=108_AND_109" in lines[0]
         and "published_requirement=3436565/16000000" in lines[0]
         and "corrected_requirement=3244683/16000000|corrected_is_tighter=YES" in lines[0]
         and "published_departures_checked=11|all_meet_the_corrected_requirement=YES" in lines[0]
         and "smallest_headroom=22|so_no_conclusion_moves=YES" in lines[0], "J1 the stale target")
    need("R117_J2 statement=THE_LEVEL_SUM_WAS_TRUNCATED_WITHOUT_A_TAIL_BOUND" in lines[1]
         and "summed_to=LEVELS=4|honest_limit=N=192_PLAQUETTES" in lines[1]
         and "the_whole_tail_beyond_level_four_is=1224160140_PARTS_PER_10^18_OF_THE_BUDGET"
             in lines[1]
         and "what_lies_beyond_level_eight_is=UNDER_ONE_PART_PER_10^18" in lines[1]
         and "largest_admissible_alpha_with_the_tail=4436565|as_published=4436565|unchanged=YES"
             in lines[1]
         and "an_explicit_majorant_is_supplied_and_dominates_the_exact_tail=YES" in lines[1],
         "J2 the tail")
    need("R117_J3 statement=REVIEW_91_QUOTES_A_BOUND_TIGHTER_THAN_ITS_OWN_CERTIFICATE" in lines[2]
         and "quoted_in_section_5=6873/1000000|certified_by_the_last_cell=6886540/1000000000"
             in lines[2], "J3 the quoted bound")
    need("R117_J4 statement=REVIEW_85_EVIDENCE_TABLE_CLAIMS_TWO_PROGRAMS_AGREE_WHEN_THEY_DO_NOT"
         in lines[3]
         and "recon85_largest=41434071/1000000000|reach85_largest=41584/1000000|they_differ=YES"
             in lines[3], "J4 the evidence table")
    need("R117_J0 statement=EVERY_DEFECT_HERE_IS_IN_WHAT_A_RECEIPT_SAYS_NOT_IN_THE_RESULT"
         in lines[4]
         and "theorems_withdrawn=NONE|conclusions_changed=NONE" in lines[4], "J0")
    need("R117_CONTROLS" in lines[5] and "rejected=8/8" in lines[5], "controls")
    need("class=HOUSEKEEPING_CORRECTION|node=YM4-STALE-R117" in lines[6]
         and "last_of_the_audit_open_items=YES" in lines[6]
         and "R94_stays=CONDITIONAL|R89_stays=CONDITIONAL" in lines[6]
         and "checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN" in lines[6], "scope")
    print("R117_THEOREM|four_receipts_corrected=YES|conclusions_changed=NONE"
          "|smallest_headroom_against_the_corrected_target=22|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = (
        ("CORRECTED_ALPHA = (4244683, 1000000)", "CORRECTED_ALPHA = (4436565, 1000000)",
         b"ArithmeticError: the corrected requirement is not reproduced"),
        ("    return alpha[0] - alpha[1], alpha[1]*LINKS*MAXLEVEL",
         "    return alpha[0], alpha[1]*LINKS*MAXLEVEL",
         b"ArithmeticError: the published requirement is not reproduced"),
        ("R108_DEPARTURES = (3, 14, 205, 504, 1635, 9131)",
         "R108_DEPARTURES = (3, 14, 205, 504, 1635, 913100)",
         b"ArithmeticError: a Review 108 departure misses the corrected requirement"),
        ("    need(resolved == a,", "    need(resolved == a+1,",
         b"ArithmeticError: the largest admissible alpha moved when the tail was included"),
        ("    den = factorial(k)*raised(wd, k)*((mmax + 2)*wd - wn)",
         "    den = factorial(k)*raised(wd, k)*((mmax + 2)*wd - wn)*1000000",
         b"ArithmeticError: the majorant does not dominate the exact tail"),
        ("    num = raised(wn, k)*(mmax + 2)*wd", "    num = raised(wn, k)*wd",
         b"ArithmeticError: the majorant does not dominate the exact tail"),
        ("R91_QUOTED = (6873, 1000000)", "R91_QUOTED = (6900, 1000000)",
         b"ArithmeticError: the quoted bound is not tighter than the certified one"),
        ("R85_REACH = (41584, 1000000)", "R85_REACH = (41434071000, 1000000000000)",
         b"ArithmeticError: the two programs agree"),
        ("beyond_eight[0]*BUDGET[1]*raised(10, 18)", "beyond_eight[0]*BUDGET[1]*raised(10, 40)",
         b"ArithmeticError: the series has not settled by level eight"),
        ("if e & 1:", "if e & 2:", b"ArithmeticError: the truncated sum misses the budget"),
    )
    source = PROGRAM[0].read_text()
    for before, after, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            need(source.count(before) == 1, "mutation anchor")
            path = Path(tmp, "stale117.py")
            path.write_text(source.replace(before, after))
            code, out, err = run(path, True)
            rejected += (code != 0 and err.strip().endswith(reason)) or out != RECEIPT[0].read_bytes()
    need(rejected == 12, "tamper controls")
    print("R117_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|correction_undone=REJECTED"
          "|requirement_drops_the_minus_one=REJECTED|departure_inflated_past_the_target=REJECTED"
          "|resolved_alpha_claimed_to_move=REJECTED|majorant_inflated=REJECTED"
          "|majorant_loses_its_geometric_factor=REJECTED|quoted_bound_made_looser=REJECTED"
          "|the_two_review_85_figures_made_to_agree=REJECTED"
          "|settling_tolerance_tightened=REJECTED|broken_power_helper=REJECTED"
          "|rejected=12/12|json=0")
    print("R117_SCOPE|class=HOUSEKEEPING_CORRECTION|node=YM4-STALE-R117"
          "|concerns=YM4-BLOCK-R108,YM4-FOUR-R109,YM4-CLUSTER-R105,REVIEW_91,REVIEW_85"
          "|J1=THE_SUPERSEDED_TARGET_OF_YM4-CLOSE-R110_IS_STILL_NAMED_BY_TWO_REVIEWS"
          "|published_requirement=3436565/16000000|corrected_requirement=3244683/16000000"
          "|departures_checked=11|smallest_headroom=22|no_conclusion_moves=YES"
          "|J2=THE_LEVEL_SUM_WAS_TRUNCATED_WITHOUT_A_TAIL_BOUND_BUT_HARMLESSLY"
          "|alpha_unchanged_when_summed_to_N=YES|an_explicit_majorant_is_supplied=YES"
          "|J3=A_QUOTED_BOUND_TIGHTER_THAN_ITS_CERTIFICATE"
          "|J4=AN_EVIDENCE_TABLE_CLAIMING_AGREEMENT_THAT_DOES_NOT_HOLD"
          "|theorems_withdrawn=NONE|conclusions_changed=NONE|frozen_receipts_rewritten=NONE"
          "|found_by=AN_ADVERSARIAL_AGENT_REVIEW_NOT_BY_THE_AUTHOR"
          "|last_of_the_audit_open_items=YES"
          "|advances_the_open_question=NO|closes_the_open_problem=NO"
          "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
          "|R94_stays=CONDITIONAL|R89_stays=CONDITIONAL"
          "|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
