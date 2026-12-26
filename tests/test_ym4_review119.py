#!/usr/bin/env python3
"""Review 119: the chaining of YM4-LEVELS-R106, closed by a bootstrap.

C1.  Review 106 applies its Theorem V0 TWICE.  The second application's lower bound d2 is valid only if
the eigenvalue ALREADY lies in the unperturbed level-m window, which is what that application is meant
to establish; the first assumes t <= hi_m while the theorem's own conclusion is wider.  THE HYPOTHESIS
WAS ASSUMED, NOT DERIVED.  The repair: the shift is the LEAST FIXED POINT of F(d) = sum r_i/(d_i - d),
and F is increasing below the smallest gap, so a fixed point exists below any integer w with F(w) <= w.
The least such w is exhibited for ALL 120 CHAININGS as one exact integer inequality.  Largest witness
SEVEN against a smallest level gap of 14863.

C2.  d1 and d2 ignored the couplings BETWEEN two levels on the same side of m, which row_cap -- a row
sum of the diagonal block only -- does not cover.  The largest such push is 3632, up to a QUARTER of its
own gap.  With every gap reduced by its push the bootstrap STILL CLOSES, largest witness eight.  No
conclusion of Review 106 moves.

C3.  Forcing the quadratic term to zero certifies the SAME 120 instances with no violations.  It is NOT
LOAD-BEARING in the certificate, though the algebra of the note is right.

C4.  The receipt line hypothesis_S3_of_review_105=PROVED_FROM_LOCALITY_IN_THE_LEVEL IS WITHDRAWN:
nothing in levels106.py computes alpha.  The step is supplied here, (1 + x + y)^m >= 1 + m x + y, with
LEVEL ONE THE BINDING CASE AND AN EQUALITY -- alpha must absorb the quadratic.

C5.  Two of Review 106's V0 controls chose a t that is NOT AN EIGENVALUE of A, so neither witnessed
anything.  One matrix replaces both: [[3, 2], [2, 0]], eigenvalues exactly 4 and -1, where at t = -1 the
first-order reading is FALSE AT A GENUINE EIGENVALUE and the quadratic reading holds AT EQUALITY -- so
V0's strict inequality cannot be weakened to >=.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review119"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "ab85df0a426b5872304a258e1669912afc2c69d1"
PROGRAM = (BOX / "chain119.py", "6af852209a82950c335c44ef3eac5bc5c1d989cd9c150c9068b6ad74056fca68")
RECEIPT = (ATLAS / "EXPECTED-YM4-R119-CHAIN-20261226.hbp", "1166af517b621b6f99a931a8e58444398235f87b88ced695bb8c74045740567e")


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
    print("R119_PINS|source=Metatagging-data-for-a-Quantum-universe#65,merge=%s|programs=1|receipts=1"
          "|receipt_byte_identical_to_source=YES|program_change=NONE|solver=NONE|json=0"
          % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R119_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    text = RECEIPT[0].read_text()
    lines = text.splitlines()
    need(len(lines) == 23, "receipt lines")
    need("C1|instances=30|levels=4|chainings_certified=120|largest_witness=7"
         "|smallest_level_gap=14863|largest_witness_over_gap_x10^6=470"
         in text, "C1 the bootstrap")
    need("C1|statement=THE_SHIFT_IS_THE_LEAST_FIXED_POINT_OF_F_AND_A_WITNESS_BOUNDS_IT"
         "|evidence=PROVED_AND_CERTIFIED|the_hole_in_review_106=CLOSED"
         in text, "C1 the closure")
    need("C2|chainings_recertified_against_reduced_gaps=120|gaps_actually_reduced=120"
         "|largest_ignored_push=3632|largest_share_of_its_gap_x10^6=244365|largest_witness=8"
         in text, "C2 the reduced gaps")
    need("C3|quadratic_term=ZEROED|certified=120|skipped=0|violations=0"
         in text, "C3 the quadratic term")
    need("C4|binding_case=LEVEL_ONE_WHERE_ALPHA_MUST_ABSORB_THE_QUADRATIC"
         in text, "C4 the alpha")
    need("C5|witness=[[3,2],[2,0]]|eigenvalues=-1,4|t=-1|dist_to_spec_P=4|frobenius_squared=4"
         in text, "C5 the witness")
    need("REVIEW119|controls=8|all_rejected=YES"
         in text, "controls")
    print("R119_THEOREM|chainings_certified=120|largest_witness=7|smallest_gap=14863"
          "|recertified_against_the_ignored_couplings=120|largest_push=3632"
          "|conclusions_of_review_106_changed=NONE|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = [('return lhs <= w*whole', 'return lhs >= w*whole', b'ArithmeticError: the witness is zero though the couplings are not'), ('            w = bootstrap_witness(terms, 1 << 20)\n            need(w is not None, "the bootstrap does not close at level %d" % m)', '            w = bootstrap_witness(terms, 1 << 20) + 1\n            need(w is not None, "the bootstrap does not close at level %d" % m)', b'ArithmeticError: the witness is not the least one'), ('reduced = [(r, d - p)', 'reduced = [(r, d - 0*p)', b'ArithmeticError: the ignored push was not taken off the gap'), ('WITNESS_T = -1', 'WITNESS_T = -2', b'ArithmeticError: the witness value -2 is not an eigenvalue'), ('base = (x[1]*y[1] + x[0]*y[1] + y[0]*x[1], x[1]*y[1])', 'base = (x[1]*y[1] + x[0]*y[1], x[1]*y[1])', b'ArithmeticError: alpha does not cover level 1 at x=0 y=1'), ('need(tally[True][0] == tally[False][0]', 'need(tally[True][0] != tally[False][0]', b'ArithmeticError: the two runs certify different counts')]
    source = PROGRAM[0].read_text()
    with tempfile.TemporaryDirectory() as tmp:
        for old, new, reason in changes:
            need(source.count(old) == 1, "mutation anchor " + old[:40])
            path = Path(tmp) / "chain119.py"
            path.write_text(source.replace(old, new))
            code, out, err = run(path)
            rejected += (code != 0 and err.strip().endswith(reason)) or out != RECEIPT[0].read_bytes()
    need(rejected == 8, "tamper controls")
    print("R119_CONTROLS|receipt_byte=REJECTED|pin=REJECTED"
          "|fixed_point_direction_reversed=REJECTED|witness_not_the_least=REJECTED"
          "|ignored_push_dropped_from_the_gaps=REJECTED|witness_eigenvalue_changed=REJECTED"
          "|alpha_grid_drops_the_quadratic=REJECTED|quadratic_claimed_load_bearing=REJECTED"
          "|rejected=8/8|json=0")
    print("R119_SCOPE|class=REPAIR_THAT_CLOSES_A_HOLE|node=YM4-CHAIN-R119"
          "|concerns=YM4-LEVELS-R106,YM4-CLUSTER-R105"
          "|C1=V0_APPLIED_TWICE_WITH_THE_SECOND_HYPOTHESIS_ASSUMED|now=CLOSED_BY_A_BOOTSTRAP"
          "|witness=EXHIBITED_NOT_DERIVED_IN_CLOSED_FORM"
          "|C2=ROW_CAP_COVERS_THE_DIAGONAL_BLOCK_ONLY|bootstrap_against_reduced_gaps=HOLDS"
          "|C3=THE_QUADRATIC_TERM_IS_NOT_LOAD_BEARING_IN_THE_CERTIFICATE"
          "|C4=THE_S3_RECEIPT_LINE_IS_WITHDRAWN_AND_THE_STEP_SUPPLIED"
          "|C5=TWO_CONTROLS_REPLACED_BY_ONE_EXACT_WITNESS"
          "|conclusions_changed=NONE|frozen_receipts_rewritten=NONE"
          "|found_by=AN_ADVERSARIAL_AGENT_REVIEW_NOT_BY_THE_AUTHOR"
          "|advances_the_open_question=NO|closes_the_open_problem=NO"
          "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
          "|R94_stays=CONDITIONAL|R89_stays=CONDITIONAL"
          "|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
