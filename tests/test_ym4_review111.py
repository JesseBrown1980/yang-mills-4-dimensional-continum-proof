#!/usr/bin/env python3
"""Review 111: replay of the side-three blocking and two closed routes to a wider radius.

YM4-FOUR-R109 computed the departure for a blocking of side TWO, while YM4-27S, YM4-22 and the VOL14
family are built on side THREE, so that computation could not attach to the node its own chain points at.
B3 carries it over: the minimal surface is NINE plaquettes with TWELVE internal links, the leading
coefficient is rho^9/(n+1)^12 where side two gave rho^4/(n+1)^4, and the departures improve by ten to
twenty orders of magnitude.

B1 AND B2 ARE NEGATIVE RESULTS, recorded rather than discarded.  B1: the shared-link route to a wider
radius is FALSE, because a link lies in six plaquettes so five can meet along ONE, and the least number of
shared links in a connected animal is ONE at every area, not A minus one.  B2: the exact animal counts
1, 20, 458, 11132 and 280175 tighten the sum but move the radius by UNDER ONE PER CENT, because the radius
is set by the tail and the measured ratios are LOWER bounds on the growth constant, not upper ones; the
factor of about two of slack between the measured growth of about twenty-five and the provable bound of
fifty-four CANNOT BE TAKEN.

THE RADIUS IS UNCHANGED.  B4 measures the window that is left: the criterion reaches a coupling of 18494
millionths, the physical point is 23/10 where the suppression EXCEEDS ONE, and the two differ by a factor
of about 124.  NOTHING HERE NARROWS IT, and this does not advance the open question.

Written note: docs/certificate-atlas/NOTE-YM4-SHARP-R111-20261225.md.  No status promotion;
YM4-LANDING-R94 stays CONDITIONAL and the checked homogeneous endpoint stays at beta <= 17/50.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe PR #57, merged at 79264fe733de45265e117ee4f8af178f96bde229.
Byte-identical: the program needed no change to pass the no-float gate.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review111"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "79264fe733de45265e117ee4f8af178f96bde229"
PROGRAM = (BOX / "sharp111.py", "ef4fe2b23aca643d5c1809d6d2c9dbe576b53dbdee0948733b86f8847762dc42")
RECEIPT = (ATLAS / "EXPECTED-YM4-R111-SHARP-20261225.hbp", "31aa3a169a96bfd26032a9d39e971eeb85e557c13120b1d05d95a20143e6e4b1")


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
    print("R111_PINS|source=Metatagging-data-for-a-Quantum-universe#57,merge=%s|programs=1|receipts=1"
          "|receipt_byte_identical_to_source=YES|program_change=NONE|solver=NONE|json=0" % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R111_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    lines = RECEIPT[0].read_text().splitlines()
    need(len(lines) == 8, "receipt lines")
    need("R111_B1 statement=THE_SHARED_LINK_ROUTE_TO_A_WIDER_RADIUS_IS_FALSE"
         "|evidence=REFUTED_BY_COMPLETE_ENUMERATION" in lines[0]
         and "least_shared_links_by_area=0,1,1,1,1|wanted_A_minus_one=0,1,2,3,4" in lines[0]
         and "expansion_parameter_unchanged=YES|radius_unchanged=YES" in lines[0], "Lemma B1")
    need("R111_B2 statement=THE_EXACT_COUNTS_TIGHTEN_THE_SUM_BUT_NOT_THE_RADIUS" in lines[1]
         and "exact=1,20,458,11132,280175|fuss_catalan=1,20,590,20540,784245" in lines[1]
         and "measured_growth_about=25|provable_growth_bound=54" in lines[1]
         and "radius_with_bounds=18452/1000000|radius_with_exact_counts=18494/1000000" in lines[1]
         and "MEASURED_RATIOS_ARE_LOWER_BOUNDS_NOT_UPPER" in lines[1], "Lemma B2")
    need("R111_B3 statement=THE_BLOCKING_IS_CARRIED_TO_SIDE_THREE" in lines[2]
         and "minimal_surface_plaquettes=9|links=24|internal_links=12" in lines[2]
         and "leading_coefficient=rho^9_over_(n+1)^12|side_two_was=rho^4_over_(n+1)^4" in lines[2]
         and "requirement=3244683/16000000|met_at_every_probe=YES|probes=6" in lines[2], "Theorem B3")
    need("1/439:departure_at_most=3849849231841577388478625417068" in lines[3]
         and "headroom=203494605284291888309607461473601" in lines[3], "the departure table")
    need("R111_B4 statement=THE_WINDOW_BETWEEN_THE_CRITERION_AND_THE_PHYSICAL_POINT" in lines[4]
         and "criterion_reaches_coupling=18494/1000000|physical_coupling=23/10" in lines[4]
         and "suppression_there_is_at_least=1394932/1000000|suppression_there_exceeds_one=YES"
             "|ratio_of_couplings_about=124" in lines[4]
         and "narrowed_by_this_review=NOTHING" in lines[4], "Corollary B4")
    need("R111_CONTROLS rejected=7/7" in lines[5], "controls")
    need("two_routes_to_a_wider_radius=BOTH_CLOSED_AND_RECORDED|radius=UNCHANGED"
         "|advances_the_open_question=NO" in lines[6]
         and "keeps=EVERY_CONCLUSION_OF_REVIEWS_101_TO_110|closes_the_open_problem=NO" in lines[6],
         "scope")
    need("no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN" in lines[7],
         "endpoint")
    print("R111_THEOREM|proved=LEMMA_B1,LEMMA_B2,THEOREM_B3,COROLLARY_B4"
          "|carries=THE_BLOCKING_OF_YM4-FOUR-R109_TO_SIDE_THREE"
          "|minimal_surface=NINE_PLAQUETTES_TWELVE_INTERNAL_LINKS"
          "|two_routes_to_a_wider_radius=BOTH_FALSE|radius=UNCHANGED"
          "|window=A_FACTOR_OF_ABOUT_124_IN_THE_COUPLING|narrowed=NOTHING"
          "|conclusions_changed=NONE|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = (
        ('        need(least[a] == 1, "the least number of shared links is not one")',
         '        need(least[a] == a-1, "the least number of shared links is not one")',
         b"ArithmeticError: the least number of shared links is not one"),
        ('        need(counts[a] == EXACT[a], "an animal count moved")',
         '        need(counts[a] == EXACT[a]+1, "an animal count moved")',
         b"ArithmeticError: an animal count moved"),
        ('    need((r_ex - r_fc)*100 < r_fc, '
         '"the exact counts moved the radius by more than one per cent")',
         '    need((r_ex - r_fc)*100000 < r_fc, '
         '"the exact counts moved the radius by more than one per cent")',
         b"ArithmeticError: the exact counts moved the radius by more than one per cent"),
        ('    need(g3 == PATCH3 and g2 == PATCH2, "the patch geometry is wrong")',
         '    need(g3 == PATCH2 and g2 == PATCH2, "the patch geometry is wrong")',
         b"ArithmeticError: the patch geometry is wrong"),
        ('        need(dn*REQUIREMENT[1] <= REQUIREMENT[0]*dd, '
         '"the departure exceeds the requirement")',
         '        need(dn*REQUIREMENT[1] >= REQUIREMENT[0]*dd, '
         '"the departure exceeds the requirement")',
         b"ArithmeticError: the departure exceeds the requirement"),
        ('    need(phys[0] > phys[1], "the suppression at the physical point is not above one")',
         '    need(phys[0] < phys[1], "the suppression at the physical point is not above one")',
         b"ArithmeticError: the suppression at the physical point is not above one"),
        ("    dim = raised(n+1, patch_shape[2])", "    dim = raised(n+1, patch_shape[2]-1)",
         b"ArithmeticError: the minimal surface weight is wrong"),
        ("    area = patch_shape[0]", "    area = patch_shape[0]-1",
         b"ArithmeticError: the minimal surface weight is wrong"),
        ('        need(2*rem[0] < rem[1], "the probe is outside the radius")',
         '        need(2*rem[0] > rem[1], "the probe is outside the radius")',
         b"ArithmeticError: the probe is outside the radius"),
        ("if e & 1:", "if e & 2:", b"ArithmeticError: the minimal surface weight is wrong"),
    )
    source = PROGRAM[0].read_text()
    for before, after, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            need(source.count(before) == 1, "mutation anchor")
            path = Path(tmp, "sharp111.py")
            path.write_text(source.replace(before, after))
            code, out, err = run(path, True)
            rejected += (code != 0 and err.strip().endswith(reason)) or out != RECEIPT[0].read_bytes()
    need(rejected == 12, "tamper controls")
    print("R111_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|shared_links_claimed_A_minus_one=REJECTED"
          "|animal_count_moved=REJECTED|radius_gain_overstated=REJECTED|patch_geometry_changed=REJECTED"
          "|departure_check_inverted=REJECTED|suppression_claimed_below_one=REJECTED"
          "|minimal_surface_dimension_changed=REJECTED|minimal_surface_area_changed=REJECTED"
          "|radius_check_inverted=REJECTED|broken_power_helper=REJECTED|rejected=12/12|json=0")
    print("R111_SCOPE|class=CONVENTION_REPAIR_AND_TWO_NEGATIVE_RESULTS|node=YM4-SHARP-R111"
         "|carries=THE_BLOCKING_OF_YM4-FOUR-R109_TO_SIDE_THREE_THE_CONVENTION_OF_YM4-27S_AND_YM4-22"
         "|minimal_surface=NINE_PLAQUETTES_TWENTY_FOUR_LINKS_TWELVE_INTERNAL"
         "|leading_coefficient=rho^9_over_(n+1)^12|side_two_was=rho^4_over_(n+1)^4"
         "|improvement_over_side_two=TEN_TO_TWENTY_ORDERS_OF_MAGNITUDE"
         "|shared_link_route=FALSE_A_LINK_LIES_IN_SIX_PLAQUETTES"
         "|exact_counts_route=TIGHTENS_THE_SUM_BUT_NOT_THE_RADIUS"
         "|measured_growth=ABOUT_25|provable_growth_bound=54|the_slack_cannot_be_taken=YES"
         "|radius=UNCHANGED|window=A_FACTOR_OF_ABOUT_124_IN_THE_COUPLING"
         "|suppression_at_the_physical_point_exceeds_one=YES"
         "|advances_the_open_question=NO|narrowed=NOTHING"
         "|conclusions_of_YM4-BOUND-R101_TO_YM4-CLOSE-R110=UNCHANGED|closes_the_open_problem=NO"
         "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
         "|R94_stays=CONDITIONAL|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
