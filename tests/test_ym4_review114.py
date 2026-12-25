#!/usr/bin/env python3
"""Review 114: replay of the four repairs from the audit.

F1.  Theorem Z3 of YM4-CLOSE-R110 carried evidence=COMPOSED_AND_CERTIFIED while ONE comparison of two
constants stood behind it and its five links were text in a format string.  Composed here, the chain
demands a reference box number of 7957/10^6, about FOUR AND A HALF TIMES TIGHTER than the registered
359/10000: every statement of the form "the box number is inside the registered threshold, therefore
the chain closes" is too weak by that factor.

F2.  Theorem L of Review 103 is stated for a product over sites while its proof writes each factor on
its OWN block.  The anchored kernel keeps reflection positivity in 16 of 16 parameter sets; with one
factor reading across the reflection plane it fails in 12 of 16.  The sentence that Review 97's
smearing is a product over sites by construction is WITHDRAWN.  DECIMATION IS ANCHORED, so
YM4-BLOCK-R108 to YM4-CORRECT-R112 are unaffected.

F3.  Lemma 3 of YM4-BRIDGE-R89, on which every round of that chain depends, writes the first term of a
logarithmic derivative as positive when it is 2(my-rho)/((1+my)(1+rho)), NON-POSITIVE because rho >= my.
THE LEMMA IS TRUE; the repair is certified at eight levels by exact rational enclosure of rho, with no
division anywhere.

F4.  M3 and M4 of YM4-LAWS-R98 are certified at whole-number q from 2 to 6 while Review 82 uses
q = (n+1)/n between 64/63 and 3/2.  The sets are DISJOINT.  Nothing downstream is wrong, but "M3 and M4
in general" and "laws closed" are withdrawn; M4 is certified at the exponents used.

NO TRUE THEOREM IS WITHDRAWN and no frozen receipt is rewritten.

Written note: docs/certificate-atlas/NOTE-YM4-REPAIRS-R114-20261225.md.  No status promotion;
YM4-LANDING-R94 and YM4-BRIDGE-R89 stay CONDITIONAL and the checked endpoint stays at beta <= 17/50.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe PR #60, merged at 676d840487e6faa1576197efa7ab671867d46705.
Change of form: this gate rejects (-1)**j as a power with an unproven exponent, so the
sign in the cofactor expansion is computed by parity here.  THE OUTPUT IS BYTE-IDENTICAL to the
source copy's, and both hashes are recorded in the targets file.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review114"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "676d840487e6faa1576197efa7ab671867d46705"
PROGRAM = (BOX / "repairs114.py", "30e359022dba91829a1d8c6038a508c711d78d4dd633796c6debeb81d90dd67d")
RECEIPT = (ATLAS / "EXPECTED-YM4-R114-REPAIRS-20261225.hbp", "e46f463787ebe7f192f1a8c1e871c335e0b7bfb543389faa980853d41082ef53")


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
    print("R114_PINS|source=Metatagging-data-for-a-Quantum-universe#60,merge=%s|programs=1|receipts=1"
          "|receipt_byte_identical_to_source=YES|program_change=NONE|solver=NONE|json=0" % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R114_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    lines = RECEIPT[0].read_text().splitlines()
    need(len(lines) == 7, "receipt lines")
    need("R114_F1 statement=THEOREM_Z3_IS_COMPOSED_HERE_FOR_THE_FIRST_TIME" in lines[0]
         and "what_stood_behind_it=ONE_COMPARISON_OF_TWO_CONSTANTS_359000_LESS_THAN_10000000"
             in lines[0]
         and "its_five_links_were=TEXT_IN_A_FORMAT_STRING" in lines[0]
         and "largest_admissible_reference_box_number=7957/1000000" in lines[0]
         and "registered_threshold=359/10000|the_chain_demands_about=4_TIMES_TIGHTER" in lines[0],
         "F1 the composition")
    need("R114_F2 statement=THEOREM_L_NEEDS_THE_ANCHOR_ITS_PROOF_USES" in lines[1]
         and "anchored_keeps_reflection_positivity=16/16" in lines[1]
         and "one_factor_reading_across_the_plane_breaks_it=12/16" in lines[1]
         and "withdrawn=REVIEW_97_SMEARING_IS_A_PRODUCT_OVER_SITES_BY_CONSTRUCTION" in lines[1]
         and "decimation_is_anchored_and_unaffected=YES" in lines[1]
         and "so_REVIEWS_108_TO_111_ARE_UNAFFECTED=YES" in lines[1], "F2 the anchor")
    need("R114_F3 statement=THE_APPENDIX_PROOF_OF_LEMMA_3_HAS_THE_FIRST_TERM_WITH_THE_WRONG_SIGN"
         in lines[2]
         and "true_first_term=2(my-rho)/((1+my)(1+rho))_NON_POSITIVE_BECAUSE_rho>=my" in lines[2]
         and "the_lemma_is_TRUE=YES" in lines[2]
         and "rho_handled_by=EXACT_RATIONAL_ENCLOSURE_NO_DIVISION" in lines[2]
         and "levels_checked=8|corrected_expression_positive_at_every_one=YES" in lines[2]
         and "must_be_fixed_in=REVIEW_82_AND_THE_APPENDIX_OF_REVIEW_89" in lines[2], "F3 Lemma 3")
    need("R114_F4 statement=THE_LAWS_WERE_CERTIFIED_AT_EXPONENTS_THE_CHAIN_NEVER_USES" in lines[3]
         and "the_two_sets_are_DISJOINT=YES" in lines[3]
         and "overstated=M3_AND_M4_IN_GENERAL,LAWS_CLOSED" in lines[3]
         and "M4_certified_here_at_the_exponents_used=110_INSTANCES" in lines[3]
         and "M3_at_rational_q=WRITTEN_PROOF_NOT_CERTIFIED_HERE" in lines[3], "F4 the exponents")
    need("R114_OPEN statement=WHAT_THESE_REPAIRS_LEAVE_OPEN" in lines[4]
         and "the_chain_now_demands=A_REFERENCE_BOX_NUMBER_4_TIMES_TIGHTER_THAN_REGISTERED"
             in lines[4], "the open items")
    need("R114_CONTROLS" in lines[5] and "rejected=8/8" in lines[5], "controls")
    need("class=FOUR_REPAIRS|node=YM4-REPAIRS-R114" in lines[6]
         and "no_true_theorem_is_withdrawn=YES|lemma_3_is_TRUE_and_repaired=YES" in lines[6]
         and "decimation_and_so_REVIEWS_108_TO_111=UNAFFECTED" in lines[6]
         and "R94_stays=CONDITIONAL|R89_stays=CONDITIONAL" in lines[6]
         and "checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN" in lines[6], "scope")
    print("R114_THEOREM|repairs=FOUR|Z3_composed=YES|demand=7957/1000000_AGAINST_359/10000"
          "|theorem_L_needs_its_anchor=YES|lemma_3_TRUE_AND_REPAIRED=YES"
          "|laws_scoped_to_the_exponents_used=YES|no_true_theorem_withdrawn=YES|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = (
        ("DEPARTURE = (3244683, 16000000)", "DEPARTURE = (3436565, 16000000)",
         b"ArithmeticError: the composed budget moved"),
        ("EXP_CAP = (1036553, 10**6)", "EXP_CAP = (1436553, 10**6)",
         b"ArithmeticError: the composed demand is not tighter than the registered threshold"),
        ("    rn, rd = dd + dn, dd - dn ", "    rn, rd = dd - dn, dd + dn ",
         b"ArithmeticError: the composed demand is not tighter than the registered threshold"),
        ("    need(tried == 16 and broke == 12,", "    need(tried == 16 and broke == 11,",
         b"ArithmeticError: the anchoring tally moved"),
        ("    anchored = tuple(range(RING))\n"
         "    crossing = (0, RING-1) + tuple(range(2, RING-1)) + (1,)",
         "    anchored = tuple(range(RING))\n    crossing = tuple(range(RING))",
         b"ArithmeticError: the anchoring hypothesis never bites"),
        ("    need(sign_at(lo, den) < 0 < sign_at(hi, den),",
         "    need(sign_at(lo, den) > 0 > sign_at(hi, den),",
         b"ArithmeticError: the root is not bracketed"),
        ("        need(rlt(a_upper, b_exact),", "        need(rlt(b_exact, a_upper),",
         b"ArithmeticError: the corrected sign expression is not positive"),
        ("        b_lo = two_over_one_plus((m*yn*yn, yd*yd))",
         "        b_lo = two_over_one_plus((m*yn, yd))",
         b"ArithmeticError: the corrected sign expression is not positive"),
        ("    return raised(s_hi, n)*raised(s_lo, 2) >= raised(s_mid, n + 2)",
         "    return raised(s_hi, n)*raised(s_lo, 2) >= raised(s_mid, n + 3)",
         b"ArithmeticError: M4 failed at an exponent the chain actually uses"),
        ("if e & 1:", "if e & 2:", b"ArithmeticError: the composed budget moved"),
    )
    source = PROGRAM[0].read_text()
    for before, after, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            need(source.count(before) == 1, "mutation anchor")
            path = Path(tmp, "repairs114.py")
            path.write_text(source.replace(before, after))
            code, out, err = run(path, True)
            rejected += (code != 0 and err.strip().endswith(reason)) or out != RECEIPT[0].read_bytes()
    need(rejected == 12, "tamper controls")
    print("R114_CONTROLS|receipt_byte=REJECTED|pin=REJECTED"
          "|superseded_requirement_restored=REJECTED|exponential_cap_loosened=REJECTED"
          "|comparison_ratio_inverted=REJECTED|anchoring_tally_understated=REJECTED"
          "|crossing_permutation_made_anchored=REJECTED|root_bracket_inverted=REJECTED"
          "|corrected_sign_test_inverted=REJECTED|lemma_3_last_term_misread=REJECTED"
          "|M4_exponent_moved=REJECTED|broken_power_helper=REJECTED|rejected=12/12|json=0")
    print("R114_SCOPE|class=FOUR_REPAIRS|node=YM4-REPAIRS-R114"
          "|repairs=THEOREM_Z3_OF_YM4-CLOSE-R110,THEOREM_L_OF_REVIEW_103"
          ",LEMMA_3_OF_YM4-BRIDGE-R89,M3_AND_M4_OF_YM4-LAWS-R98"
          "|Z3_evidence_was=ONE_COMPARISON_OF_TWO_CONSTANTS|composed_here=YES"
          "|the_chain_demands=7957/1000000_AGAINST_A_REGISTERED_359/10000"
          "|theorem_L_stands_for_ANCHORED_kernels=YES"
          "|withdrawn=REVIEW_97_SMEARING_IS_A_PRODUCT_BY_CONSTRUCTION"
          ",M3_AND_M4_IN_GENERAL,LAWS_CLOSED"
          "|lemma_3_is_TRUE_and_repaired=YES|no_true_theorem_is_withdrawn=YES"
          "|frozen_receipts_rewritten=NONE"
          "|decimation_and_so_REVIEWS_108_TO_112=UNAFFECTED"
          "|M3_at_rational_q=WRITTEN_PROOF_NOT_CERTIFIED"
          "|found_by=AN_ADVERSARIAL_AGENT_REVIEW_NOT_BY_THE_AUTHOR"
          "|advances_the_open_question=NO|closes_the_open_problem=NO"
          "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
          "|R94_stays=CONDITIONAL|R89_stays=CONDITIONAL"
          "|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
