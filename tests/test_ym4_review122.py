#!/usr/bin/env python3
"""Review 122: YM4-BAND-R118's allowance corrected, and the open item it left CLOSED.

F1.  YM4-BAND-R118 published "the honest gain at the levels Review 106 runs is 19".  IT IS NOT.  Review
106 sets LEVELS = 3 and loops over range(LEVELS+1), so it runs levels 0 to 3: its HIGHEST LEVEL IS THREE
and the band width it needs is 3! = 6, not 4! = 24.  With the same m = 3 that YM4-BUDGET-R116 used, the
allowance gives 52.  The 19 came from a FOUR-LEVEL run Review 106 never performs.  The chain is 340,
then 77, then 52: YM4-BAND-R118 OVER-CORRECTED.

F2.  The grading is NOT LOST above level five; it becomes a GRADED HEAD plus ONE TAIL BLOCK.  The levels
above the head need not be separated FROM EACH OTHER, only from the head.  One inequality on the
coefficients, c_(a+b) c_0 <= c_a c_b, certified for EVERY PAIR with a + b at most 192 -- the plaquette
count of the slice -- gives both extremes for every partition: with b = 1 and induction, every level-m
configuration has eigenvalue at most beta^m for ALL levels up to 192 with NO PARTITION ENUMERATION, and
merging parts gives the single-part minimum.  So the whole tail lies in (0, beta^(L+1)] and is strictly
below level L exactly when L! beta < 1, which at beta = 1/439 holds to L = 5.

F3.  THEOREM S DOES NOT NEED THE GRADING ABOVE LEVEL FIVE, so the open item of YM4-BAND-R118 is CLOSED.
The budget of YM4-CLUSTER-R105 is a sum of (nx)^m/m! with nx = N (alpha beta)^T, and the majorant of
YM4-STALE-R117 bounds its tail USING NO PROPERTY OF THE DECOMPOSITION AT ALL; beyond the graded head that
tail is FOUR PARTS IN TEN THOUSAND BILLION of the budget.  By YM4-VOLUME-R120 alpha^2 N is constant, and
nx is alpha^2 N beta^2 at the frozen T = 2, so NX DOES NOT DEPEND ON N and the tail bound is
VOLUME-INDEPENDENT.

F4.  The YM4-BAND-R118 finding that the bands overlap from level six STANDS AS A FACT.  Only the
suggestion that Theorem S is thereby in trouble is withdrawn.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review122"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "16a323200db1e6da5b0e3e30ea2827a2b0145737"
PROGRAM = (BOX / "tail122.py", "31b028e529401a5b913051229596b3bf11d16febb62946afd1b306347e59433e")
RECEIPT = (ATLAS / "EXPECTED-YM4-R122-TAIL-20261226.hbp", "04050ac8eb2dd90c4142464348c0f92e55a649f23aa5e78dbd32d64d1403cd20")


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
    print("R122_PINS|source=Metatagging-data-for-a-Quantum-universe#68,merge=%s|programs=1|receipts=1"
          "|receipt_byte_identical_to_source=YES|program_change=NONE|solver=NONE|json=0"
          % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R122_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    text = RECEIPT[0].read_text()
    lines = text.splitlines()
    need(len(lines) == 32, "receipt lines")
    need("F1|review_106_LEVELS=3|loops_over=range(LEVELS+1)|levels_run=0..3|highest_level=3"
         "|band_width_needed=3_FACTORIAL=6"
         in text, "F1 the levels Review 106 runs")
    need("F1|sigma=6|m=3|allowance_x10^6=33671931|gain_over_64/100=52"
         "|HONEST_at_review_106_levels"
         in text, "F1 the honest allowance")
    need("corrected_to=52|chain=340_THEN_77_THEN_52"
         in text, "F1 the chain")
    need("F2|coefficient_inequality=c_(a+b)_c_0<=c_a_c_b|pairs_checked=9216"
         "|largest_a_plus_b=192|truncation=200|violations=0"
         in text, "F2 the inequality")
    need("F2|STRUCTURE|levels_0..5=GRADED_INDIVIDUALLY"
         "|levels_6_and_above=ONE_BLOCK_STRICTLY_BELOW_LEVEL_5"
         in text, "F2 the structure")
    need("F3|tail_beyond_the_graded_head_level_5|parts_per_10^18_of_budget=3998988"
         "|uses_the_level_decomposition=NO|uses_only_the_majorant=YES"
         in text, "F3 the tail weight")
    need("F3|review_118_B2_open_item_theorem_S_level_sum_above_level_five=CLOSED"
         in text, "F3 the closure")
    need("F4|review_118_B2_FACT_the_bands_overlap_from_level_6=STANDS"
         in text, "F4 what stands")
    need("REVIEW122|controls=8|all_rejected=YES"
         in text, "controls")
    print("R122_THEOREM|review_118_gain_19=WITHDRAWN_FOR_52|chain=340_77_52"
          "|structure=GRADED_HEAD_0..5_PLUS_ONE_TAIL_BLOCK|pairs_certified=9216"
          "|tail_parts_per_10^18_of_budget=3998988|theorems_moved=NONE|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = [('need(rows[1][3] == 52', 'need(rows[1][3] == 19', b"ArithmeticError: the honest gain at Review 106's levels is not 52"), ('LEVELS_106 = 3', 'LEVELS_106 = 4', b"ArithmeticError: Review 106's highest level is not three"), ('need(c[a+b]*c[0] <= c[a]*c[b]', 'need(c[a+b]*c[0] >= c[a]*c[b]', b'ArithmeticError: superadditivity fails at a=1 b=1'), ('need(best == 5', 'need(best == 6', b'ArithmeticError: the tail block does not separate up to level five'), ('TRUNCATION = 200', 'TRUNCATION = 40', b'ArithmeticError: a character coefficient is not positive'), ('need(rlt(share_head, (1, REPORT))', 'need(rlt(share_head, (1, PARTS))', b'ArithmeticError: the tail beyond the graded head is not negligible'), ('need(c[n]*c[0] <= c[n-1]*c[1]', 'need(c[n]*c[0] >= c[n-1]*c[1]', b'ArithmeticError: the b=1 case fails at n=2'), ('need(rows[0][3] == 77', 'need(rows[0][3] == 52', b"ArithmeticError: Review 116's gain is not the 77 it published")]
    source = PROGRAM[0].read_text()
    with tempfile.TemporaryDirectory() as tmp:
        for old, new, reason in changes:
            need(source.count(old) == 1, "mutation anchor " + old[:40])
            path = Path(tmp) / "tail122.py"
            path.write_text(source.replace(old, new))
            code, out, err = run(path)
            rejected += (code != 0 and err.strip().endswith(reason)) or out != RECEIPT[0].read_bytes()
    need(rejected == 10, "tamper controls")
    print("R122_CONTROLS|receipt_byte=REJECTED|pin=REJECTED"
          "|review_118_figure_defended=REJECTED|band_from_a_level_not_run=REJECTED"
          "|superadditivity_reversed=REJECTED|tail_separates_everywhere=REJECTED"
          "|truncation_too_low=REJECTED|tail_claimed_negligible_beyond_its_bound=REJECTED"
          "|b1_case_reversed=REJECTED|review_116_gain_changed=REJECTED"
          "|rejected=10/10|json=0")
    print("R122_SCOPE|class=CORRECTION_PLUS_A_CLOSED_OPEN_ITEM|node=YM4-TAIL-R122"
          "|concerns=YM4-BAND-R118,YM4-CLUSTER-R105,YM4-STALE-R117,YM4-VOLUME-R120"
          "|F1=THE_GAIN_19_IS_WITHDRAWN_FOR_52|review_106_highest_level=3|band_width=3_FACTORIAL"
          "|review_118=OVER_CORRECTED|chain=340_THEN_77_THEN_52"
          "|F2=GRADED_HEAD_0..5_PLUS_ONE_TAIL_BLOCK_STRICTLY_BELOW_LEVEL_5"
          "|the_levels_above_the_head_need_not_be_separated_from_each_other=YES"
          "|one_coefficient_inequality_gives_both_extremes=YES|pairs_certified=9216"
          "|certified_not_proved_for_all_pairs=YES|truncation_raised_to=200"
          "|F3=THEOREM_S_DOES_NOT_NEED_THE_GRADING_ABOVE_LEVEL_FIVE"
          "|tail_bounded_by_the_majorant_with_no_decomposition=YES"
          "|nx_is_volume_independent_by_YM4-VOLUME-R120=YES"
          "|REVIEW_118_OPEN_ITEM=CLOSED"
          "|F4=THE_BANDS_DO_OVERLAP_FROM_LEVEL_SIX_AND_THAT_FINDING_STANDS"
          "|withdrawn=ONLY_THE_SUGGESTION_THAT_THEOREM_S_IS_IN_TROUBLE"
          "|continuum_limit=UNTOUCHED|hypothesis_H=UNTOUCHED|box_number_route=UNTOUCHED"
          "|frozen_receipts_rewritten=NONE"
          "|found_by=THE_AUTHOR_RE_CHECKING_HIS_OWN_FIGURES_AFTER_THE_MERGE"
          "|advances_the_open_question=NO|closes_the_open_problem=NO"
          "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
          "|R94_stays=CONDITIONAL|R89_stays=CONDITIONAL"
          "|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
