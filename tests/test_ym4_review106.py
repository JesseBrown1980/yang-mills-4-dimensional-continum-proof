#!/usr/bin/env python3
"""Review 106: replay and controls for the proof of the per-excitation bound of YM4-CLUSTER-R105.

YM4-CLUSTER-R105 replaced the triangle inequality over the time slice by a sum over excitation levels and
left exactly one hypothesis open: that a local perturbation moves an m-quantum state by a factor at most
alpha^m.  THIS PROVES IT, from two structural properties of a local operator on a graded space and
nothing else.  The engine is a Schur complement, used twice.

Theorem V0 is quadratic in the coupling, which is what makes the argument work; the first-order reading is
false and a control exhibits data where it fails.  Theorem V applies V0 twice, once splitting the levels
below m and once splitting level m from the levels above, and puts every level-m eigenvalue in a window of
relative half-width c m eps + O(eps^2) WITH NO VOLUME FACTOR AND NO FACTOR OF ONE OVER BETA.

NO EIGENVALUE IS EVER COMPUTED: they are counted by the signs of the leading principal minors, and the
minors produced by the elimination of Bareiss are themselves checked against determinants computed by
expansion over permutations.

(B1), (A1) AND (A2) ARE NOW THE INPUT AND ARE NOT PROVED HERE for the blocked SU(2) transfer operator.
The chain of demands is d <= N eps, then the per-excitation bound, then locality in the level, each
strictly weaker and NONE DISCHARGED.  NO CONCLUSION of YM4-BOUND-R101 to YM4-CLUSTER-R105 changes.

Written note: docs/certificate-atlas/NOTE-YM4-LEVELS-R106-20261224.md.  No status promotion;
YM4-LANDING-R94 stays CONDITIONAL and the checked homogeneous endpoint stays at beta <= 17/50.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe PR #51, merged at 5ba6bdf9c83eab094cb390a0afe5dfb894bf877e.
Byte-identical: the program needed no change to pass the no-float gate.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review106"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "5ba6bdf9c83eab094cb390a0afe5dfb894bf877e"
PROGRAM = (BOX / "levels106.py", "da653d0304eac4498600f2fe3fa80723e318b75f7ac8cd5bd31d683154b8dc84")
RECEIPT = (ATLAS / "EXPECTED-YM4-R106-LEVELS-20261224.hbp", "a94cd83dcde9528c533fcdbb95a5d6405f958399b7e623b743eea942868819fe")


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
    print("R106_PINS|source=Metatagging-data-for-a-Quantum-universe#51,merge=%s|programs=1|receipts=1"
          "|receipt_byte_identical_to_source=YES|program_change=NONE|solver=NONE|json=0" % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R106_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    lines = RECEIPT[0].read_text().splitlines()
    need(len(lines) == 7, "receipt lines")
    need("R106_V0 statement=A_SCHUR_COMPLEMENT_EXCLUDES_EIGENVALUES_QUADRATICALLY_IN_THE_COUPLING"
         "|evidence=PROVED_AND_CERTIFIED|cases=590|violations=0" in lines[0]
         and "cases_within_a_factor_four_of_the_boundary=28" in lines[0]
         and "bound_is=QUADRATIC_NOT_LINEAR|minors_checked_against_expansion=378" in lines[0],
         "Theorem V0")
    need("R106_V statement=EVERY_LEVEL_M_EIGENVALUE_STAYS_IN_ITS_OWN_WINDOW" in lines[1]
         and "cases=120|violations=0|levels=4" in lines[1]
         and "eigenvalues_counted_by=THE_SIGNS_OF_THE_LEADING_PRINCIPAL_MINORS" in lines[1]
         and "hypothesis_S3_of_review_105=PROVED_FROM_LOCALITY_IN_THE_LEVEL" in lines[1], "Theorem V")
    need("R106_V1 statement=THE_ONLY_RESIDUAL_ROLE_OF_THE_VOLUME_IS_TO_NOT_CLOSE_THE_LEVEL_GAPS"
         in lines[2]
         and "at_the_model_beta_1/439_largest_extensive_distortion=217841499/1000000" in lines[2]
         and "old_route_demanded_N_eps_at_most=64/100|slice_plaquettes=192" in lines[2]
         and "per_plaquette_now=217841499/192000000|per_plaquette_before=64/19200" in lines[2],
         "Lemma V1")
    need("R106_V2 statement=ONE_SPLIT_COSTS_A_FACTOR_OF_ONE_OVER_BETA_AND_TWO_SPLITS_DO_NOT" in lines[3]
         and "worst_ratio_of_the_two_bounds=46/4" in lines[3]
         and "cases_where_two_splits_win=113|one_over_beta=16" in lines[3], "Lemma V2")
    need("R106_CONTROLS rejected=8/8" in lines[4], "controls")
    need("proves=HYPOTHESIS_S3_OF_REVIEW_105_FROM_LOCALITY_IN_THE_LEVEL" in lines[5]
         and "engine=A_SCHUR_COMPLEMENT_APPLIED_TWICE" in lines[5]
         and "keeps=EVERY_CONCLUSION_OF_REVIEWS_101_TO_105" in lines[5]
         and "proved_here=NO|weaker_than_the_old_open_input=YES|closes_the_open_problem=NO" in lines[5],
         "scope")
    need("no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN" in lines[6],
         "endpoint")
    print("R106_THEOREM|proved=THEOREM_V0,THEOREM_V,LEMMA_V1,LEMMA_V2"
          "|proves=THE_PER_EXCITATION_BOUND_OF_YM4-CLUSTER-R105|engine=A_SCHUR_COMPLEMENT_APPLIED_TWICE"
          "|bound_is=QUADRATIC_NOT_LINEAR|eigenvalues_computed=NONE"
          "|volume_tolerance=217841499/1000000_AGAINST_64/100|new_open_input=NOT_PROVED_HERE"
          "|conclusions_changed=NONE|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = (
        ('need(verdict, "Theorem V0 failed")', 'need(not verdict, "Theorem V0 failed")',
         b"ArithmeticError: Theorem V0 failed"),
        ('need(verdict, "Theorem V failed")', 'need(not verdict, "Theorem V failed")',
         b"ArithmeticError: Theorem V failed"),
        ("        if above_hi != seen or above_lo != seen + DIMS[m]:\n            return False",
         "        if above_hi != seen and above_lo != seen + DIMS[m]:\n            return False",
         b"ArithmeticError: a control did not bite"),
        ("    shift = r1//d1 + r2//d2 + 2", "    shift = r1//d1 + r2//d2 - 2",
         b"ArithmeticError: Theorem V failed"),
        ("    return len(m) - low", "    return low",
         b"ArithmeticError: Theorem V failed"),
        ("        if (v > 0) != (last > 0):", "        if (v > 0) == (last > 0):",
         b"ArithmeticError: Theorem V failed"),
        ("            a[i][j] = (a[k][k]*a[i][j] - a[i][k]*a[k][j])//prev\n"
         "        prev = a[k][k]\n    return out",
         "            a[i][j] = (a[k][k]*a[i][j] + a[i][k]*a[k][j])//prev\n"
         "        prev = a[k][k]\n    return out",
         b"ArithmeticError: the leading principal minors are wrong"),
        ('need(worst[0] > worst[1]*8, "the two-split bound is not better")',
         'need(worst[0] > worst[1]*20, "the two-split bound is not better")',
         b"ArithmeticError: the two-split bound is not better"),
        ("if e & 1:", "if e & 2:", b"ArithmeticError: the level gaps cannot be kept open"),
    )
    source = PROGRAM[0].read_text()
    for before, after, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            need(source.count(before) == 1, "mutation anchor")
            path = Path(tmp, "levels106.py")
            path.write_text(source.replace(before, after))
            code, out, err = run(path, True)
            rejected += (code != 0 and err.strip().endswith(reason)) or out != RECEIPT[0].read_bytes()
    need(rejected == 11, "tamper controls")
    print("R106_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|theorem_V0_negated=REJECTED"
          "|theorem_V_negated=REJECTED|window_check_weakened=REJECTED|schur_shift_removed=REJECTED"
          "|eigenvalue_count_inverted=REJECTED|minor_sign_rule_inverted=REJECTED"
          "|bareiss_recurrence_broken=REJECTED|two_split_gain_overstated=REJECTED"
          "|broken_power_helper=REJECTED|rejected=11/11|json=0")
    print("R106_SCOPE|class=PROOF_OF_A_HYPOTHESIS|node=YM4-LEVELS-R106"
         "|proves=THE_PER_EXCITATION_BOUND_LEFT_OPEN_BY_YM4-CLUSTER-R105"
         "|from=LOCALITY_IN_THE_LEVEL|engine=A_SCHUR_COMPLEMENT_APPLIED_TWICE"
         "|bound_is=QUADRATIC_NOT_LINEAR|eigenvalues_computed=NONE"
         "|minors_checked_against_permutation_expansion=YES"
         "|volume_tolerance=217841499/1000000_AGAINST_64/100_OF_THE_OLD_ROUTE"
         "|conclusions_of_YM4-BOUND-R101_TO_YM4-CLUSTER-R105=UNCHANGED"
         "|new_open_input=THAT_THE_BLOCKED_TRANSFER_OPERATOR_HAS_SUCH_A_GRADING|proved_here=NO"
         "|weaker_than_the_old_open_input=YES|closes_the_open_problem=NO"
         "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
         "|R94_stays=CONDITIONAL|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
