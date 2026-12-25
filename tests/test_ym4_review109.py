#!/usr/bin/env python3
"""Review 109: replay and controls for the four-dimensional blocking computation.

YM4-BLOCK-R108 computed the one-plaquette departure for decimation along ONE direction and said plainly
that the four-dimensional blocking of the Wilson action was not computed.  THIS DOES THE FOUR-DIMENSIONAL
GEOMETRY AND CONVERGENCE, AND COMPUTES THE DEPARTURE THERE.

Y1: four links to a plaquette, SIX PLAQUETTES TO A LINK, TWENTY neighbours through a shared link, and a
minimal patch of four plaquettes, twelve links and four internal links, all by exact enumeration.
Y2: the animal counts 1, 20, 458 and 11132 are below the Fuss-Catalan bounds 1, 20, 590 and 20540.
Y3: the ratio bound is 54 so the tail is geometric; at the model suppression the polymer sum is at most
2390 millionths, inside by a factor of eight.  Y4: the minimal surface gives rho_n to the fourth over
n plus one to the fourth, which REDUCES TO THE RULE OF YM4-BLOCK-R108 when the surface is one internal
link wide, and the departure meets the requirement at every coupling by between 6.6 thousand million and
840 million million.

THE CONVERGENCE CRITERION IS SUFFICIENT AND CRUDE, covering couplings below about one fifty-fourth, which
is the STRONG-COUPLING REGIME and not the bare coupling.  THE POLYMER MACHINERY IS USED, NOT REPROVED.
THIS DOES NOT REACH THE CONTINUUM.  NO CONCLUSION of YM4-BOUND-R101 to YM4-BLOCK-R108 changes.

Written note: docs/certificate-atlas/NOTE-YM4-FOUR-R109-20261224.md.  No status promotion;
YM4-LANDING-R94 stays CONDITIONAL and the checked homogeneous endpoint stays at beta <= 17/50.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe PR #54, merged at b0e5edfbf9dc7ae3f4db0eda233febb9c93ef7a5.
Byte-identical: the program needed no change to pass the no-float gate.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review109"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "b0e5edfbf9dc7ae3f4db0eda233febb9c93ef7a5"
PROGRAM = (BOX / "four109.py", "13fdd6b700361c5c48ca0c8273b951b443b63ba09b87ced483557f5768c3a2f2")
RECEIPT = (ATLAS / "EXPECTED-YM4-R109-FOUR-20261224.hbp", "f25ad04cd80f6cf28348589b9aee9837a264ea1e6679e2728f92a43f2e04b3f1")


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
    print("R109_PINS|source=Metatagging-data-for-a-Quantum-universe#54,merge=%s|programs=1|receipts=1"
          "|receipt_byte_identical_to_source=YES|program_change=NONE|solver=NONE|json=0" % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R109_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    lines = RECEIPT[0].read_text().splitlines()
    need(len(lines) == 8, "receipt lines")
    need("R109_Y1 statement=THE_FOUR_DIMENSIONAL_PLAQUETTE_GEOMETRY_IS_EXACTLY_ENUMERATED"
         "|evidence=PROVED_AND_CERTIFIED|side=6|plaquettes=7776|links=5184" in lines[0]
         and "links_per_plaquette=4|plaquettes_per_link=6|neighbours_through_a_shared_link=20"
         in lines[0]
         and "minimal_patch_plaquettes=4|minimal_patch_links=12|minimal_patch_internal_links=4"
         in lines[0], "Lemma Y1")
    need("R109_Y2 statement=THE_SURFACE_COUNT_IS_BELOW_THE_FUSS_CATALAN_BOUND"
         "|evidence=PROVED_AND_CERTIFIED|degree=20|areas=1,2,3,4"
         "|enumerated=1,20,458,11132|bound=1,20,590,20540" in lines[1], "Lemma Y2")
    need("R109_Y3 statement=THE_SURFACE_SUM_CONVERGES_AT_THE_MODEL_SUPPRESSION" in lines[2]
         and "ratio_bound=54|model_suppression=1/439" in lines[2]
         and "polymer_sum_at_most=2390/1000000" in lines[2]
         and "largest_suppression_that_converges=18425/1000000|margin_over_the_model=8" in lines[2],
         "Theorem Y3")
    need("R109_Y4 statement=THE_FOUR_DIMENSIONAL_DEPARTURE_IS_A_COMPUTED_NUMBER" in lines[3]
         and "blocking=FOUR_DIMENSIONAL_SIDE_TWO" in lines[3]
         and "minimal_surface=FOUR_PLAQUETTES_AND_FOUR_INTERNAL_LINKS" in lines[3]
         and "requirement=3436565/16000000" in lines[3], "Theorem Y4")
    need("1/439:fitted_coupling=1678732656762786051" in lines[4]
         and "departure_at_most=16082311630685963" in lines[4]
         and "headroom=6590703671" in lines[4]
         and "outside_the_radius" not in lines[4], "the departure table")
    need("R109_CONTROLS rejected=7/7" in lines[5], "controls")
    need("carries=THE_COMPUTATION_OF_REVIEW_108_TO_THE_FOUR_DIMENSIONAL_BLOCKING" in lines[6]
         and "polymer_machinery=THE_STANDARD_ARGUMENT_OF_REVIEW_105_USED_NOT_REPROVED" in lines[6]
         and "keeps=EVERY_CONCLUSION_OF_REVIEWS_101_TO_108|closes_the_open_problem=NO" in lines[6],
         "scope")
    need("no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN" in lines[7],
         "endpoint")
    print("R109_THEOREM|proved=LEMMA_Y1,LEMMA_Y2,THEOREM_Y3,THEOREM_Y4"
          "|geometry=EXACTLY_ENUMERATED|plaquettes_per_link=6|neighbours=20"
          "|minimal_surface=FOUR_PLAQUETTES_FOUR_INTERNAL_LINKS|ratio_bound=54"
          "|polymer_sum_at_the_model=2390/1000000|margin=8"
          "|requirement_met_at_every_coupling=YES|smallest_headroom=6590703671"
          "|criterion=SUFFICIENT_AND_CRUDE|reaches_the_continuum=NO|conclusions_changed=NONE|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = (
        ('    need(set(len(v) for v in index.values()) == {6}, '
         '"a link is not in exactly six plaquettes")',
         '    need(set(len(v) for v in index.values()) == {5}, '
         '"a link is not in exactly six plaquettes")',
         b"ArithmeticError: a link is not in exactly six plaquettes"),
        ('    need(degrees == {DEGREE}, "a plaquette does not meet exactly twenty others")',
         '    need(degrees == {DEGREE+1}, "a plaquette does not meet exactly twenty others")',
         b"ArithmeticError: a plaquette does not meet exactly twenty others"),
        ('    need((len(patch), len(seen), internal) == PATCH, "the patch geometry is wrong")',
         '    need((len(patch), len(seen), internal) == (4, 12, 3), "the patch geometry is wrong")',
         b"ArithmeticError: the patch geometry is wrong"),
        ('        need(counts[a] <= bounds[a], "an animal count is above the Fuss-Catalan bound")',
         '        need(counts[a] >= bounds[a], "an animal count is above the Fuss-Catalan bound")',
         b"ArithmeticError: an animal count is above the Fuss-Catalan bound"),
        ("    tail_den = raised(rd, areas)*(rd - k*rn)", "    tail_den = raised(rd, areas)*rd",
         b"ArithmeticError: the polymer sum moved"),
        ("    lo = (raised(ln, PATCH[0])*(rem[1]-rem[0]), raised(ld, PATCH[0])*dim*rem[1])",
         "    lo = (raised(ln, PATCH[0])*(rem[1]+rem[0]), raised(ld, PATCH[0])*dim*rem[1])",
         b"ArithmeticError: the minimal surface weight is wrong"),
        ("    dim = raised(n+1, PATCH[2])", "    dim = raised(n+1, PATCH[2]-1)",
         b"ArithmeticError: the minimal surface weight is wrong"),
        ('        need(met, "the computed departure exceeds what Reviews 105 and 106 require")',
         '        need(not met, "the computed departure exceeds what Reviews 105 and 106 require")',
         b"ArithmeticError: the computed departure exceeds what Reviews 105 and 106 require"),
        ('        need(r[0]*bd <= bn*r[1], "the suppression is not below the coupling")',
         '        need(r[0]*bd >= bn*r[1], "the suppression is not below the coupling")',
         b"ArithmeticError: the suppression is not below the coupling"),
        ("if e & 1:", "if e & 2:", b"ArithmeticError: the plaquette count is wrong"),
    )
    source = PROGRAM[0].read_text()
    for before, after, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            need(source.count(before) == 1, "mutation anchor")
            path = Path(tmp, "four109.py")
            path.write_text(source.replace(before, after))
            code, out, err = run(path, True)
            rejected += (code != 0 and err.strip().endswith(reason)) or out != RECEIPT[0].read_bytes()
    need(rejected == 12, "tamper controls")
    print("R109_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|link_incidence_changed=REJECTED"
          "|degree_changed=REJECTED|patch_geometry_changed=REJECTED|animal_bound_inverted=REJECTED"
          "|polymer_tail_broken=REJECTED|blocked_interval_narrowed=REJECTED"
          "|minimal_surface_power_changed=REJECTED|requirement_negated=REJECTED"
          "|suppression_claim_inverted=REJECTED|broken_power_helper=REJECTED|rejected=12/12|json=0")
    print("R109_SCOPE|class=THE_FOUR_DIMENSIONAL_COMPUTATION|node=YM4-FOUR-R109"
         "|carries=THE_COMPUTATION_OF_YM4-BLOCK-R108_TO_THE_FOUR_DIMENSIONAL_BLOCKING"
         "|geometry=EXACTLY_ENUMERATED|plaquettes_per_link=6|neighbours_through_a_shared_link=20"
         "|minimal_surface=FOUR_PLAQUETTES_AND_FOUR_INTERNAL_LINKS"
         "|reduces_to_YM4-BLOCK-R108_when_the_surface_is_one_internal_link_wide=YES"
         "|surface_count=BOUNDED_BY_FUSS_CATALAN_AND_CERTIFIED|ratio_bound=54"
         "|polymer_sum_at_the_model_suppression=2390/1000000|margin_over_the_model=8"
         "|requirement=3436565/16000000|met_at_every_coupling=YES_AND_ASSERTED"
         "|smallest_headroom=6590703671"
         "|criterion=SUFFICIENT_AND_CRUDE_COVERING_COUPLINGS_BELOW_ABOUT_ONE_FIFTY_FOURTH"
         "|regime=STRONG_COUPLING_NOT_THE_BARE_COUPLING"
         "|polymer_machinery=THE_STANDARD_ARGUMENT_OF_YM4-CLUSTER-R105_USED_NOT_REPROVED"
         "|reaches_the_continuum=NO"
         "|conclusions_of_YM4-BOUND-R101_TO_YM4-BLOCK-R108=UNCHANGED|closes_the_open_problem=NO"
         "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
         "|R94_stays=CONDITIONAL|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
