#!/usr/bin/env python3
"""Review 120: the volume YM4-CLUSTER-R105 said it had removed is still there, as the square root.

The headline of Review 105, repeated in P3 and P4 of its targets, is that after Theorem S THE
REQUIREMENT NO LONGER CARRIES N AT ALL.  N is in the requirement explicitly; what the headline can only
mean is that the largest admissible alpha does not depend on N.  It does.

D1.  alpha_max SQUARED TIMES N IS CONSTANT.  By exact integer bisection on the review's own 10^-6 grid,
at its own frozen C = 1, L = 4, T = 2, beta = 1/439 and x = 19803/10^6: as N runs 48, 192, 768, 3072 the
largest admissible alpha runs 8.873130, 4.436565, 2.218282, 1.109141 -- HALVING EACH TIME N QUADRUPLES
-- and the product holds at 3779.15, with a spread of exactly TWO STEPS of that grid.  The 4.436565 at
N = 192 is the value in Review 105's own frozen receipt, reproduced here independently.  The m = 1 term
alone carries 99.02 % of the level sum, and that term is N (alpha beta)^T, so what the budget fixes is
alpha^T N.

D2.  THE BUDGET IS EMPTY AT N = 3780.  Review 107's slice carries N = 192, a factor of about twenty
inside the wall; a slice of SIDE 11 or more is outside it.

D3.  The law is alpha PROPORTIONAL TO N^{-1/2} -- the same exponent YM4-BAND-R118 reaches from the other
side, through the norm of the vacuum-to-level-4 block.  Two independent routes, the same power of the
volume.  The gain over the triangle inequality is REAL, sqrt(N) in place of N, and it is NOT the removal
of N.

D4.  The headline is withdrawn.  THEOREMS R AND S ARE UNTOUCHED, and so is the budget's arithmetic; the
audit found both written proofs valid.  What is withdrawn is a statement ABOUT the budget.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review120"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "0a20c5294d0327457e9a1aa4239b73f72ce94e62"
PROGRAM = (BOX / "volume120.py", "cbb5e9e6555162d2908d908316fbeb0e2f4b4eaa3e24e959a6f19ba4c5bebdc5")
RECEIPT = (ATLAS / "EXPECTED-YM4-R120-VOLUME-20261226.hbp", "5ebeee282fa0d7d33a4b6f622ac78b0a86b27ebd20164d8138f01b4f5ccb1317")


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
    print("R120_PINS|source=Metatagging-data-for-a-Quantum-universe#66,merge=%s|programs=1|receipts=1"
          "|receipt_byte_identical_to_source=YES|program_change=NONE|solver=NONE|json=0"
          % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R120_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    text = RECEIPT[0].read_text()
    lines = text.splitlines()
    need(len(lines) == 26, "receipt lines")
    need("D1|N=192|alpha_max=4.436565|alpha_max^2_times_N=3779.15"
         in text, "D1 the receipt volume")
    need("D1|review_105_receipt_alpha_at_N=192|reproduced=4.436565"
         "|spread_of_the_product_x10^6=1703|two_steps_of_the_alpha_grid_x10^6=1703"
         in text, "D1 the constancy")
    need("D1|m=1_term_share_of_the_level_sum_x10^6=990227|levels_summed=4"
         in text, "D1 the leading term")
    need("D2|largest_volume_with_alpha_at_least_one=3779|budget_empty_from=3780"
         "|review_107_slice=192|margin_in_volume=19"
         in text, "D2 the wall")
    need("D3|volume_ratio=64|alpha_ratio=8|square_root_of_the_volume_ratio=8"
         "|law=ALPHA_PROPORTIONAL_TO_N_TO_THE_MINUS_ONE_HALF"
         in text, "D3 the law")
    need("D4|theorems_R_and_S_of_review_105=UNTOUCHED|the_budget_arithmetic=UNTOUCHED"
         in text, "D4 what is untouched")
    need("REVIEW120|controls=8|all_rejected=YES"
         in text, "controls")
    print("R120_THEOREM|alpha_squared_times_N=CONSTANT_AT_3779.15"
          "|spread=TWO_STEPS_OF_THE_ALPHA_GRID|budget_empty_from_N=3780"
          "|law=N_TO_THE_MINUS_ONE_HALF|theorems_withdrawn=NONE|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = [('RECEIPT_ALPHA = 4436565', 'RECEIPT_ALPHA = 4436566', b"ArithmeticError: the bisection does not reproduce Review 105's own receipt value"), ('need(lo + 1 == 3780', 'need(lo + 1 == 3781', b'ArithmeticError: the budget empties at a volume other than 3780'), ('need(first[1]//last[1] == 8', 'need(first[1]//last[1] == 64', b'ArithmeticError: alpha does not fall by the square root of the volume ratio'), ('SEPARATION = 2', 'SEPARATION = 1', b'ArithmeticError: alpha does not halve when N quadruples at N = 192'), ('BUDGET = (19803, GRID)', 'BUDGET = (19903, GRID)', b'ArithmeticError: the product alpha^2 N moves by more than two steps of the alpha grid'), ('    lhs = level_sum(CONSTANT, n, alpha_num, GRID, BETA[0], BETA[1], SEPARATION, 1, LEVELS)', '    lhs = level_sum(CONSTANT, n, alpha_num, GRID, BETA[0], BETA[1], SEPARATION, 1, 1)', b'ArithmeticError: the product alpha^2 N moves by more than two steps of the alpha grid')]
    source = PROGRAM[0].read_text()
    with tempfile.TemporaryDirectory() as tmp:
        for old, new, reason in changes:
            need(source.count(old) == 1, "mutation anchor " + old[:40])
            path = Path(tmp) / "volume120.py"
            path.write_text(source.replace(old, new))
            code, out, err = run(path)
            rejected += (code != 0 and err.strip().endswith(reason)) or out != RECEIPT[0].read_bytes()
    need(rejected == 8, "tamper controls")
    print("R120_CONTROLS|receipt_byte=REJECTED|pin=REJECTED"
          "|receipt_alpha_changed=REJECTED|wall_moved_by_one=REJECTED"
          "|alpha_falling_as_one_over_N=REJECTED|separation_changed_to_one=REJECTED"
          "|budget_loosened=REJECTED|level_sum_truncated_to_one_term=REJECTED"
          "|rejected=8/8|non_discriminating_mutations_recorded=1|json=0")
    print("R120_SCOPE|class=CORRECTION_OF_A_HEADLINE|node=YM4-VOLUME-R120"
          "|concerns=YM4-CLUSTER-R105,YM4-CHARS-R107,YM4-BAND-R118"
          "|D1=ALPHA_MAX_SQUARED_TIMES_N_IS_CONSTANT|reproduces_the_frozen_receipt_value=YES"
          "|D2=THE_BUDGET_IS_EMPTY_AT_N=3780|smallest_slice_side_outside_it=11"
          "|D3=ALPHA_PROPORTIONAL_TO_N_TO_THE_MINUS_ONE_HALF"
          "|agrees_with_YM4-BAND-R118_from_the_norm_of_the_block=YES"
          "|D4=THE_REQUIREMENT_NO_LONGER_CARRIES_N_AT_ALL_IS_WITHDRAWN"
          "|theorems_R_and_S=UNTOUCHED|budget_arithmetic=UNTOUCHED"
          "|gain_over_the_triangle_inequality=SQRT_N_IN_PLACE_OF_N|removal_of_N=NO"
          "|conclusions_changed=NONE|frozen_receipts_rewritten=NONE"
          "|found_by=AN_ADVERSARIAL_AGENT_REVIEW_NOT_BY_THE_AUTHOR"
          "|advances_the_open_question=NO|closes_the_open_problem=NO"
          "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
          "|R94_stays=CONDITIONAL|R89_stays=CONDITIONAL"
          "|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
