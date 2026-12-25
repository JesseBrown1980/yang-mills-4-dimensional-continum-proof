#!/usr/bin/env python3
"""Review 107: replay and controls for the character grading of SU(2) behind YM4-LEVELS-R106.

YM4-LEVELS-R106 proved the per-excitation bound from three hypotheses about an ABSTRACT graded space.
This supplies the grading and discharges the structural part of all three.  The grading is the CHARACTER
GRADING: a link at spin j is given n = 2j and the level of a state is its total flux.

W1: a plaquette multiplies each of its four links by the fundamental and n (x) 1 = (n-1) + (n+1), so THE
LEVEL MOVES BY AT MOST FOUR, certified exactly as U_1 U_n = U_{n-1} + U_{n+1} between Chebyshev
polynomials with integer coefficients, the tensor-power multiplicities cross-checked against the ballot
formula.  W2: EVERY LINK LIES IN EXACTLY FOUR PLAQUETTES, so at most 4m of the N terms act on a state with
m excited links, WHATEVER N IS - the whole difference from the triangle inequality, certified on slices of
side 2, 3, 4 and 5 where N runs 24, 81, 192, 375 while the acting count stays capped at 4m and attains it.
W3: the band structure is the character expansion, so beta is COMPUTED and not assumed, with an exact
rational tail bound.

WHAT REMAINS IS THE SIZE OF ONE TERM ON ONE PLAQUETTE.  This DISCHARGES RATHER THAN REDUCES, but it does
NOT close the problem.  NO CONCLUSION of YM4-BOUND-R101 to YM4-LEVELS-R106 changes.

Written note: docs/certificate-atlas/NOTE-YM4-CHARS-R107-20261224.md.  No status promotion;
YM4-LANDING-R94 stays CONDITIONAL and the checked homogeneous endpoint stays at beta <= 17/50.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe PR #52, merged at 020022f45c5ecd92d6b886b7b60164750a1b8be8.
Byte-identical: the program needed no change to pass the no-float gate.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review107"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "020022f45c5ecd92d6b886b7b60164750a1b8be8"
PROGRAM = (BOX / "chars107.py", "c3796c3abc6557609f2d57edfcbff9a6d1b7df9be8872f81ca6c85678803c883")
RECEIPT = (ATLAS / "EXPECTED-YM4-R107-CHARS-20261224.hbp", "6826fbc2161b4850f3ad6f731e9c10fb7ee606842b486948dd854ab4dc6808b3")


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
    print("R107_PINS|source=Metatagging-data-for-a-Quantum-universe#52,merge=%s|programs=1|receipts=1"
          "|receipt_byte_identical_to_source=YES|program_change=NONE|solver=NONE|json=0" % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R107_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    lines = RECEIPT[0].read_text().splitlines()
    need(len(lines) == 7, "receipt lines")
    need("R107_W1 statement=A_PLAQUETTE_MOVES_THE_LEVEL_BY_AT_MOST_FOUR"
         "|evidence=PROVED_AND_CERTIFIED|fusion_rule_checked_to_spin=24" in lines[0]
         and "characters=CHEBYSHEV_OF_THE_SECOND_KIND_WITH_INTEGER_COEFFICIENTS" in lines[0]
         and "level_changes=-4,-2,0,2,4|finite_range_k0=4" in lines[0]
         and "multiplicities_cross_checked_against_the_ballot_formula=336" in lines[0], "Lemma W1")
    need("R107_W2 statement=AT_MOST_FOUR_M_OF_THE_N_TERMS_ACT_ON_A_STATE_WITH_M_EXCITED_LINKS"
         in lines[1]
         and "every_link_lies_in_exactly_four_plaquettes=YES" in lines[1]
         and "4:links=192,plaquettes=192" in lines[1]
         and "5:links=375,plaquettes=375,most_terms_acting=24" in lines[1]
         and "bound_is_four_m_whatever_N_is=YES" in lines[1], "Lemma W2")
    need("R107_W3 statement=THE_BAND_STRUCTURE_IS_THE_CHARACTER_EXPANSION_AND_BETA_IS_COMPUTED"
         in lines[2]
         and "truncation=40|tail=BOUNDED_EXACTLY|sigma=2" in lines[2]
         and "largest_coupling_where_the_band_condition_holds=1/2" in lines[2], "Lemma W3")
    need("1/439:beta_at_most=2278/1000000:band_condition=HOLDS" in lines[3]
         and "1/2:beta_at_most=480388/1000000:band_condition=HOLDS" in lines[3]
         and "1/1:beta_at_most=866255/1000000:band_condition=FAILS" in lines[3], "the band table")
    need("R107_CONTROLS rejected=7/7" in lines[4], "controls")
    need("grading=THE_CHARACTER_GRADING_OF_SU2" in lines[5]
         and "discharges=THE_STRUCTURAL_PART_OF_B1_A1_AND_A2" in lines[5]
         and "B1_discharged_for=THE_SINGLE_PLAQUETTE_MODEL_NOT_THE_BLOCKED_WEIGHT" in lines[5]
         and "what_remains=THE_SIZE_OF_ONE_TERM_WHICH_IS_NOW_A_ONE_PLAQUETTE_QUANTITY" in lines[5]
         and "keeps=EVERY_CONCLUSION_OF_REVIEWS_101_TO_106|closes_the_open_problem=NO" in lines[5],
         "scope")
    need("no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN" in lines[6],
         "endpoint")
    print("R107_THEOREM|proved=LEMMA_W1,LEMMA_W2,LEMMA_W3|grading=THE_CHARACTER_GRADING_OF_SU2"
          "|finite_range_k0=4|every_link_in_exactly_four_plaquettes=YES"
          "|terms_acting=AT_MOST_FOUR_M_WHATEVER_N_IS|beta=COMPUTED_NOT_ASSUMED"
          "|discharges=THE_STRUCTURAL_PART_OF_B1_A1_AND_A2"
          "|what_remains=ONE_LOCAL_NUMBER|conclusions_changed=NONE|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = (
        ('need(left == right, "the fusion rule failed")',
         'need(left != right, "the fusion rule failed")',
         b"ArithmeticError: the fusion rule failed"),
        ("        a, b = b, add(shift(b), negated(a))", "        a, b = b, add(shift(b), a)",
         b"ArithmeticError: the fusion rule failed"),
        ('        need(state[n] == ballot(k, n), "the multiplicities disagree")',
         '        need(state[n] != ballot(k, n), "the multiplicities disagree")',
         b"ArithmeticError: the multiplicities disagree"),
        ('    need(seen == {-4, -2, 0, 2, 4}, "the level changes are wrong")',
         '    need(seen == {-4, -2, 0, 2}, "the level changes are wrong")',
         b"ArithmeticError: the level changes are wrong"),
        ('    need(set(count.values()) == {PLAQ_LINKS}, "a link is not in exactly four plaquettes")',
         '    need(set(count.values()) == {PLAQ_LINKS+1}, "a link is not in exactly four plaquettes")',
         b"ArithmeticError: a link is not in exactly four plaquettes"),
        ('        need(act <= PLAQ_LINKS*len(excited), "more terms act than the counting allows")',
         '        need(act < PLAQ_LINKS*len(excited), "more terms act than the counting allows")',
         b"ArithmeticError: more terms act than the counting allows"),
        ('    need(len(links) == 3*raised(side, 3), "the link count is wrong")',
         '    need(len(links) == 4*raised(side, 3), "the link count is wrong")',
         b"ArithmeticError: the link count is wrong"),
        ('        need(shown*den >= num*REPORT, "the reported bound is not an upper bound")',
         '        need(shown*den <= num*REPORT, "the reported bound is not an upper bound")',
         b"ArithmeticError: the reported bound is not an upper bound"),
        ('    need(best is not None, "the band condition never holds")',
         '    need(best is None, "the band condition never holds")',
         b"ArithmeticError: the band condition never holds"),
        ("if e & 1:", "if e & 2:", b"ArithmeticError: the link count is wrong"),
    )
    source = PROGRAM[0].read_text()
    for before, after, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            need(source.count(before) == 1, "mutation anchor")
            path = Path(tmp, "chars107.py")
            path.write_text(source.replace(before, after))
            code, out, err = run(path, True)
            rejected += (code != 0 and err.strip().endswith(reason)) or out != RECEIPT[0].read_bytes()
    need(rejected == 12, "tamper controls")
    print("R107_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|fusion_rule_negated=REJECTED"
          "|chebyshev_recurrence_broken=REJECTED|multiplicities_negated=REJECTED"
          "|level_range_truncated=REJECTED|link_incidence_changed=REJECTED"
          "|acting_count_made_strict=REJECTED|link_count_changed=REJECTED"
          "|reported_bound_inverted=REJECTED|band_condition_negated=REJECTED"
          "|broken_power_helper=REJECTED|rejected=12/12|json=0")
    print("R107_SCOPE|class=DISCHARGE_OF_STRUCTURAL_HYPOTHESES|node=YM4-CHARS-R107"
         "|grading=THE_CHARACTER_GRADING_OF_SU2|supplies_the_grading_for=YM4-LEVELS-R106"
         "|lemma_W1=A_PLAQUETTE_MOVES_THE_LEVEL_BY_AT_MOST_FOUR|finite_range_k0=4"
         "|lemma_W2=AT_MOST_FOUR_M_OF_THE_N_TERMS_ACT_WHATEVER_N_IS"
         "|lemma_W3=BETA_IS_COMPUTED_FROM_THE_CHARACTER_EXPANSION_NOT_ASSUMED"
         "|band_condition_holds_up_to_coupling=1/2"
         "|discharges=THE_STRUCTURAL_PART_OF_B1_A1_AND_A2"
         "|B1_discharged_for=THE_SINGLE_PLAQUETTE_MODEL_NOT_THE_BLOCKED_WEIGHT"
         "|what_remains=THE_SIZE_OF_ONE_TERM_ON_ONE_PLAQUETTE|discharges_rather_than_reduces=YES"
         "|conclusions_of_YM4-BOUND-R101_TO_YM4-LEVELS-R106=UNCHANGED|closes_the_open_problem=NO"
         "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
         "|R94_stays=CONDITIONAL|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
