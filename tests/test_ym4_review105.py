#!/usr/bin/env python3
"""Review 105: replay and controls for the replacement of the triangle inequality over the slice.

YM4-BOUND-R101, YM4-TIGHT-R102, YM4-SHARP-R103 and YM4-WEAKER-R104 reduce the box-number error to a
two-sided comparison of spectra, and everything after that is proved.  The one large factor left was the
single estimate used to SUPPLY the distance: the unexplained part of the blocked action is a sum of one
local term per plaquette of the slice, and the distance was bounded by the TRIANGLE INEQUALITY,
d <= N eps with N = 192, which demands eps <= 333/100000 per plaquette and falls off as 1/N.

Lemma R0 shows that estimate is TIGHT for the spread, so it cannot be improved as it stands.  Theorem R
needs the comparison only on the LOW-LYING spectrum, which leaves the volume factor multiplying the
model's spectral tail alone.  Theorem S replaces the sum over plaquettes by a sum over EXCITATION LEVELS,
capping the distortion PER EXCITATION with NO CAP on the total across the slice.

THE LEVEL-WISE HYPOTHESIS OF THEOREM S IS THE NEW OPEN INPUT AND IS NOT PROVED HERE.  It is what a
convergent cluster expansion for the blocked weight would supply, and it is strictly weaker than the
estimate it replaces.  Review 105 replaces one open problem by a weaker open problem.

NO CONCLUSION of YM4-BOUND-R101, YM4-TIGHT-R102, YM4-SHARP-R103 or YM4-WEAKER-R104 changes.

Written note: docs/certificate-atlas/NOTE-YM4-CLUSTER-R105-20261224.md.  No status promotion;
YM4-LANDING-R94 stays CONDITIONAL and the checked homogeneous endpoint stays at beta <= 17/50.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe PR #50, merged at a8df442c866fe8cd2a60aec8f5ab34cfa296a209.
Byte-identical: the program needed no change to pass the no-float gate.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review105"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "a8df442c866fe8cd2a60aec8f5ab34cfa296a209"
PROGRAM = (BOX / "cluster105.py", "6ee768074ef85473f9a2d828e74e5f2f21bfc4c40a07e64f1ce936517c3bd934")
RECEIPT = (ATLAS / "EXPECTED-YM4-R105-CLUSTER-20261224.hbp", "12c5a6b7f8734b8dd4a534eee40916443ece94164983e93accf1f404624c986d")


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
    print("R105_PINS|source=Metatagging-data-for-a-Quantum-universe#50,merge=%s|programs=1|receipts=1"
          "|receipt_byte_identical_to_source=YES|program_change=NONE|solver=NONE|json=0" % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R105_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    lines = RECEIPT[0].read_text().splitlines()
    need(len(lines) == 7, "receipt lines")
    need("R105_R0 statement=THE_TRIANGLE_INEQUALITY_IS_TIGHT_FOR_THE_SPREAD"
         "|evidence=PROVED_AND_CERTIFIED|slice_sizes=1,2,3,8,24,192" in lines[0]
         and "consequence=THE_VOLUME_FACTOR_IS_REAL_AND_THE_SPREAD_ROUTE_CANNOT_BE_RESCUED" in lines[0],
         "Lemma R0")
    need("R105_R statement=THE_COMPARISON_IS_ONLY_NEEDED_ON_THE_LOW_LYING_SPECTRUM" in lines[1]
         and "cases=462|violations=0" in lines[1]
         and "cases_where_the_comparison_of_review_104_fails_on_the_tail=270" in lines[1]
         and "volume_factor_now_multiplies=THE_SPECTRAL_TAIL_ONLY" in lines[1], "Theorem R")
    need("R105_S statement=THE_SUM_OVER_PLAQUETTES_IS_REPLACED_BY_A_SUM_OVER_EXCITATION_LEVELS" in lines[2]
         and "cases=867|violations=0" in lines[2]
         and "cases_with_an_eigenvalue_distorted_by_more_than_two_excitations_worth=243" in lines[2]
         and "cap_on_the_total_distortion_across_the_slice=NONE" in lines[2], "Theorem S")
    need("R105_BUDGET threshold=1/25|model_box_number=1/500|slice_plaquettes=192|separation=2"
         "|largest_admissible_box_ratio=19803/1000000" in lines[3]
         and "old_route_cap_per_plaquette=1+5988/1000000" in lines[3]
         and "theorem_S_cap_per_excitation=4436565/1000000|theorem_S_cap_on_the_total=NONE" in lines[3],
         "the budget")
    need("R105_CONTROLS rejected=8/8" in lines[4], "controls")
    need("replaces=THE_TRIANGLE_INEQUALITY_OVER_THE_SLICE_OF_REVIEWS_101_TO_104" in lines[5]
         and "keeps=EVERY_CONCLUSION_OF_REVIEWS_101_102_103_104" in lines[5]
         and "proved_here=NO|weaker_than_the_old_open_input=YES" in lines[5], "scope")
    need("no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN" in lines[6],
         "endpoint")
    print("R105_THEOREM|proved=LEMMA_R0,THEOREM_R,THEOREM_S,COROLLARY_S1"
          "|replaces=THE_TRIANGLE_INEQUALITY_OVER_THE_SLICE|triangle_is_tight_for_the_spread=YES"
          "|volume_factor_now_multiplies=THE_SPECTRAL_TAIL_ONLY"
          "|cap_per_excitation=4436565/1000000|cap_on_the_total=NONE"
          "|new_open_input=NOT_PROVED_HERE|conclusions_changed=NONE|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = (
        ('need(ok, "Theorem R failed")', 'need(not ok, "Theorem R failed")',
         b"ArithmeticError: Theorem R failed"),
        ('need(ok, "Theorem S failed")', 'need(not ok, "Theorem S failed")',
         b"ArithmeticError: Theorem S failed"),
        ("xn = raised(q+p, t)*head*raised(ld, t) + raised(ln*q, t)*tail",
         "xn = raised(q+p, t)*head*raised(ld, t)",
         b"ArithmeticError: Theorem R failed"),
        ("        if not a[i]*raised(ad, m)*b[0] <= a[0]*raised(an, m)*b[i]:",
         "        if not a[i]*raised(ad, m)*b[0] >= a[0]*raised(an, m)*b[i]:",
         b"ArithmeticError: Theorem S was not exercised"),
        ("        if not b[i]*raised(bd, m) <= b[0]*raised(bn, m):",
         "        if not b[i]*raised(bd, m) >= b[0]*raised(bn, m):",
         b"ArithmeticError: Theorem S was not exercised"),
        ("        if holds(mid):\n            lo = mid\n        else:\n            hi = mid-1",
         "        if holds(mid):\n            hi = mid-1\n        else:\n            lo = mid",
         b"ArithmeticError: the budget is empty at its floor"),
        ("terms = [[1 if s > j else 0 for s in range(n+1)] for j in range(n)]",
         "terms = [[1 if s >= j else 0 for s in range(n+1)] for j in range(n)]",
         b"ArithmeticError: a local term does not have unit spread"),
        ("    return an*an*xd*xd <= raised(xd+xn, 2)*a2, (xn, xd)",
         "    return an*an*xd*xd <= raised(xd+xn, 2)*a2*2, (xn, xd)",
         b"ArithmeticError: a control did not bite"),
        ("    return san*ud <= un*sad, (un, ud)",
         "    return san*ud <= un*sad*2, (un, ud)",
         b"ArithmeticError: a control did not bite"),
        ("if e & 1:", "if e & 2:", b"ArithmeticError: Theorem R failed"),
    )
    source = PROGRAM[0].read_text()
    for before, after, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            need(source.count(before) == 1, "mutation anchor")
            path = Path(tmp, "cluster105.py")
            path.write_text(source.replace(before, after))
            code, out, err = run(path, True)
            rejected += (code != 0 and err.strip().endswith(reason)) or out != RECEIPT[0].read_bytes()
    need(rejected == 12, "tamper controls")
    print("R105_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|theorem_R_negated=REJECTED"
          "|theorem_S_negated=REJECTED|tail_term_dropped=REJECTED|per_excitation_hypothesis_flipped=REJECTED"
          "|level_suppression_flipped=REJECTED|bisection_reversed=REJECTED|unit_spread_broken=REJECTED"
          "|theorem_R_loosened=REJECTED|theorem_S_loosened=REJECTED|broken_power_helper=REJECTED"
          "|rejected=12/12|json=0")
    print("R105_SCOPE|class=REPLACEMENT_OF_AN_ESTIMATE|node=YM4-CLUSTER-R105"
         "|replaces=THE_TRIANGLE_INEQUALITY_OVER_THE_SLICE_OF_YM4-BOUND-R101_TO_YM4-WEAKER-R104"
         "|lemma_R0=THE_TRIANGLE_INEQUALITY_IS_TIGHT_FOR_THE_SPREAD"
         "|theorem_R=THE_COMPARISON_IS_ONLY_NEEDED_ON_THE_LOW_LYING_SPECTRUM"
         "|theorem_S=A_SUM_OVER_EXCITATION_LEVELS_IN_PLACE_OF_A_SUM_OVER_PLAQUETTES"
         "|cap_per_excitation=4436565/1000000|cap_on_the_total_across_the_slice=NONE"
         "|conclusions_of_YM4-BOUND-R101_YM4-TIGHT-R102_YM4-SHARP-R103_YM4-WEAKER-R104=UNCHANGED"
         "|new_open_input=A_BOUNDED_DISTORTION_PER_EXCITATION_LEVEL|proved_here=NO"
         "|weaker_than_the_old_open_input=YES|closes_the_open_problem=NO"
         "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
         "|R94_stays=CONDITIONAL|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
