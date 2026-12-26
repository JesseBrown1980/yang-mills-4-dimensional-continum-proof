#!/usr/bin/env python3
"""Review 115: replay of the blind-certificate audit.

A SECOND AUDIT RESULT, companion to YM4-CONTROLS-R113.  That review gave the test for a CONTROL - it is
vacuous if it fires on untampered input.  This one gives the test for a CERTIFICATE:

    A CERTIFICATE IS BLIND IF ITS VERDICT DOES NOT MOVE WHEN THE THING IT WITNESSES MOVES.

G1 closes the item YM4-BLIND-R115 left queued: its determinant was computed by cofactor expansion and
flattening the alternating sign changed no verdict, every verdict there being decided at order two
where the recursion is never entered.  Cross-checked here against the LEIBNIZ EXPANSION OVER
PERMUTATIONS, which shares no code with the recursion, the flattened sign is caught 58 of 60 times
against 0 of any before.

G2.  YM4-LANDING-COST-R97 prints routes=2 for a statement about the gap between the ARITHMETIC and the
GEOMETRIC mean.  THE SECOND ROUTE NEVER READS THE GEOMETRIC MEAN: over 150 pairs, corrupting it moved
the first verdict 43 times and the second 0 times.

G3.  YM4-TIGHT-R102 prints instances=851 for Lemma J0.  What it checks is trace log-convexity, true for
EVERY real symmetric matrix by Cauchy-Schwarz at even powers; it passed on all 150 instances here,
including all 150 where the hypothesis it claims to witness fails against another anchor.

NO THEOREM IS WITHDRAWN.  Lemma J0 is TRUE and Review 97's identity is CORRECT; no frozen receipt is
rewritten, and what changes is what those counts mean.

Written note: docs/certificate-atlas/NOTE-YM4-BLIND-R115-20261226.md.  No status promotion;
YM4-LANDING-R94 and YM4-BRIDGE-R89 stay CONDITIONAL and the checked endpoint stays at beta <= 17/50.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe PR #61, merged at a9e05a776e12039f5b08b831d2e490c1be3f07c9.
Byte-identical: the program needed no change to pass the no-float gate.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review115"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "a9e05a776e12039f5b08b831d2e490c1be3f07c9"
PROGRAM = (BOX / "blind115.py", "ec918bf7af3f7f3655d7d5e475a15a1fb6d0484a775d9d658be3884a4efa165d")
RECEIPT = (ATLAS / "EXPECTED-YM4-R115-BLIND-20261226.hbp", "d4b765b64613d7caecddd7aa2acc9458885a0540af46fba51b7d0114073927ae")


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
    print("R115_PINS|source=Metatagging-data-for-a-Quantum-universe#61,merge=%s|programs=1|receipts=1"
          "|receipt_byte_identical_to_source=YES|program_change=NONE|solver=NONE|json=0" % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R115_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    lines = RECEIPT[0].read_text().splitlines()
    need(len(lines) == 6, "receipt lines")
    need("R115_G1 statement=THE_DETERMINANT_RECURSION_IS_MADE_LOAD_BEARING" in lines[0]
         and "queued_by=YM4-REPAIRS-R114" in lines[0]
         and "remedy=LEIBNIZ_EXPANSION_OVER_PERMUTATIONS" in lines[0]
         and "matrices_cross_checked=60|routes_agree=ALWAYS" in lines[0]
         and "flattened_sign_caught=58_of_60|before_this_it_was_caught=0_of_ANY" in lines[0],
         "G1 the determinant")
    need("R115_G2 statement=THE_SECOND_ROUTE_OF_REVIEW_97_NEVER_READS_THE_GEOMETRIC_MEAN" in lines[1]
         and "pairs=150|first_route_verdict_moved=43|second_route_verdict_moved=0" in lines[1]
         and "so_routes=2_IS_NOT_TWO_CONFIRMATIONS_OF_THE_STATED_CLAIM" in lines[1]
         and "the_identity_itself_is_NOT_in_question=YES" in lines[1], "G2 the second route")
    need("R115_G3 statement=THE_LEMMA_J0_CHECK_HOLDS_FOR_EVERY_SYMMETRIC_MATRIX" in lines[2]
         and "why_universal=CAUCHY_SCHWARZ_ON_THE_EIGENVALUES_AT_EVEN_POWERS" in lines[2]
         and "instances=150|passed=150" in lines[2]
         and "and_the_check_still_passed_on_all_of_them=YES" in lines[2]
         and "lemma_J0_itself_is_TRUE=YES" in lines[2], "G3 the J0 counter")
    need("R115_G0 statement=A_CERTIFICATE_IS_BLIND_IF_ITS_VERDICT_DOES_NOT_MOVE" in lines[3]
         and "companion_to=THE_VACUOUS_CONTROL_TEST_OF_YM4-CONTROLS-R113" in lines[3], "G0")
    need("R115_CONTROLS" in lines[4] and "rejected=8/8" in lines[4], "controls")
    need("class=AUDIT_RESULT|node=YM4-BLIND-R115" in lines[5]
         and "withdraws=NO_THEOREM|lemma_J0_is_TRUE|review_97_identity_is_CORRECT" in lines[5]
         and "closes=THE_ITEM_YM4-REPAIRS-R114_LEFT_QUEUED" in lines[5]
         and "R94_stays=CONDITIONAL|R89_stays=CONDITIONAL" in lines[5]
         and "checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN" in lines[5], "scope")
    print("R115_THEOREM|criterion=BLINDNESS|blind_found=TWO|made_load_bearing=ONE"
          "|withdraws=NO_THEOREM|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = (
        ("        sign = 1 if (flatten or j % 2 == 0) else -1", "        sign = 1",
         b"ArithmeticError: the two determinant routes disagree"),
        ("    need(flat_caught*10 >= PERM_CASES*9,", "    need(flat_caught*10 >= PERM_CASES*20,",
         b"ArithmeticError: the self-check rarely catches the flattened sign"),
        ("    need(two_moved == 0,", "    need(two_moved > 0,",
         b"ArithmeticError: the second route did move when the geometric mean was corrupted"),
        ("    need(one_moved > 0,", "    need(one_moved == 0,",
         b"ArithmeticError: the first route never moved either"),
        ("        bound = (am4[0]*true[0], am4[1]*true[1])",
         "        bound = (am4[0]*true[0], am4[1]*true[1]+1)",
         b"ArithmeticError: the second route does not hold on its own construction"),
        ("    return b2*b6 >= b4*b4 and b4*b8 >= b6*b6",
         "    return b2*b6 >= b4*b4 and b4*b8 > b6*b6*1000",
         b"ArithmeticError: the trace sequence is not log convex"),
        ("    return sum(x*x for x in rest) <= a*sum(rest)",
         "    return sum(x*x for x in rest) >= a*sum(rest)",
         b"ArithmeticError: Lemma J0 failed against the largest eigenvalue"),
        ("if e & 1:", "if e & 2:", b"ArithmeticError: controls"),
    )
    source = PROGRAM[0].read_text()
    for before, after, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            need(source.count(before) == 1, "mutation anchor")
            path = Path(tmp, "blind115.py")
            path.write_text(source.replace(before, after))
            code, out, err = run(path, True)
            rejected += (code != 0 and err.strip().endswith(reason)) or out != RECEIPT[0].read_bytes()
    need(rejected == 10, "tamper controls")
    print("R115_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|cofactor_sign_flattened=REJECTED"
          "|catch_rate_overstated=REJECTED|second_route_claimed_to_move=REJECTED"
          "|first_route_claimed_blind=REJECTED|second_route_construction_broken=REJECTED"
          "|log_convexity_made_to_fail=REJECTED|j0_comparison_inverted=REJECTED"
          "|broken_power_helper=REJECTED|rejected=10/10|json=0")
    print("R115_SCOPE|class=AUDIT_RESULT|node=YM4-BLIND-R115"
          "|criterion=A_CERTIFICATE_IS_BLIND_IF_ITS_VERDICT_DOES_NOT_MOVE_WITH_WHAT_IT_WITNESSES"
          "|companion_to=YM4-CONTROLS-R113|closes=THE_ITEM_YM4-REPAIRS-R114_LEFT_QUEUED"
          "|blind_found=REVIEW_97_SECOND_ROUTE,REVIEW_102_LEMMA_J0_COUNTER"
          "|review_97_first_route_moved=43_OF_150|second_route_moved=0_OF_150"
          "|review_102_check_is_universal_by=CAUCHY_SCHWARZ_AT_EVEN_POWERS"
          "|determinant_flattened_sign_caught=58_OF_60_WAS_0_OF_ANY"
          "|withdraws=NO_THEOREM|lemma_J0_is_TRUE=YES|review_97_identity_is_CORRECT=YES"
          "|frozen_receipts_rewritten=NONE|what_changes=WHAT_THOSE_COUNTS_MEAN"
          "|found_by=AN_ADVERSARIAL_AGENT_REVIEW_NOT_BY_THE_AUTHOR"
          "|advances_the_open_question=NO|closes_the_open_problem=NO"
          "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
          "|R94_stays=CONDITIONAL|R89_stays=CONDITIONAL"
          "|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
