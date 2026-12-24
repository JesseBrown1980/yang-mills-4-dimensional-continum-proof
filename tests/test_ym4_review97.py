#!/usr/bin/env python3
"""Review 97: replay and controls for the exact cost of the landing step.

Theorem E: the amount by which the right-hand side of Theorem D of YM4-LANDING-R94 exceeds the true box number is
exactly the gap between the arithmetic and the geometric mean of W_4 / R_4 in the reference measure on the four-slice
torus, and nothing else. Theorem E and its three corollaries are PROVED; the program checks them by exact integer
arithmetic in the solvable model of Review 94. The blocking measurement quoted in the note is floating point, outside
the certificate path, and is no part of any proof.

Written note: docs/certificate-atlas/NOTE-YM4-LANDING-COST-R97-20261224.md. No status promotion; YM4-LANDING-R94 stays
CONDITIONAL, YM4-Q10 and the continuum stay OPEN, and the checked homogeneous endpoint stays at beta <= 17/50.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe PR #41, merged at a1f34f0f4a20184c2f0510d0b22c26637a3e020d.
Byte-identical: the program needed no change to pass the no-float gate.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review97"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "a1f34f0f4a20184c2f0510d0b22c26637a3e020d"
PROGRAM = (BOX / "gap97.py", "ee31241137e13bb50277764e65a5069cc0c6ddca1795b904210da83a68d6aba2")
RECEIPT = (ATLAS / "EXPECTED-YM4-R97-GAP-20261224.hbp", "6240f3ad1ae270205a995e9f84151891a1587ea8dbdf3f89984a5d5d1d92c03a")


def need(ok, label):
    if not ok:
        raise ValueError(label)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    out = subprocess.run(cmd, capture_output=True, timeout=1800)
    return out.returncode, out.stdout, out.stderr


def main():
    need(sys.argv[1:] == [], "no arguments")
    for path, want in (PROGRAM, RECEIPT):
        need(digest(path.read_bytes()) == want, "pin " + path.name)
    print("R97_PINS|source=Metatagging-data-for-a-Quantum-universe#41,merge=%s|programs=1|receipts=1"
          "|receipt_byte_identical_to_source=YES|program_change=NONE|solver=NONE|json=0" % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R97_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    lines = RECEIPT[0].read_text().splitlines()
    need(len(lines) == 9, "receipt lines")
    need("statement=BOX_NUMBER_EQUALS_REFERENCE_PLUS_TWO_MEANS|evidence=PROVED_AND_CHECKED_IN_MODEL"
         "|cases=96|routes=2" in lines[0], "identity")
    need("statement=THEOREM_D_LOSS_IS_THE_FOUR_SLICE_MEAN_GAP|evidence=PROVED_AND_CHECKED_IN_MODEL"
         "|cases=96|equalities=1|strict=95" in lines[1], "Theorem E")
    need("statement=TWO_SLICE_TORUS_USED_EXACTLY|evidence=PROVED" in lines[2], "E1")
    need("|shifts=8" in lines[3], "E2")
    need("|zeros=12" in lines[4], "E3")
    need("over_one_per_cent=93|over_one_tenth=82|over_a_factor_of_two=0" in lines[5], "size of the loss")
    need("model_counts_are_not_evidence_about_yang_mills=YES" in lines[5], "model is not Yang-Mills")
    need("R97_CONTROLS rejected=6/6" in lines[6], "controls")
    need("integer_only=YES|division=NONE|geometric_mean=NEVER_FORMED"
         "|model=ISING_RING_NOT_YANG_MILLS" in lines[7], "method")
    need("no_status_change=YES|continuum_mass_gap=OPEN" in lines[8], "scope")
    print("R97_THEOREM|proved=THEOREM_E,E1_TWO_SLICE_TORUS_EXACT,E2_CONSTANT_SHIFT_INVISIBLE,"
          "E3_ZERO_LOSS_IFF_CONSTANT_RATIO|checked_in_model=96_CASES|routes=2|violations=0"
          "|the_model_is_not_yang_mills=YES|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = (
        ("left >= right, left == right\n\n    def bound_holds", "left > right, left == right\n\n    def bound_holds",
         b"ArithmeticError: arithmetic mean below geometric mean"),
        ("need(sw4 == ring(tall*b, q, p)*den4", "need(sw4 == ring(tall*b+1, q, p)*den4",
         b"ArithmeticError: Lemma 1 on the tall torus"),
        ("return left == right\n\n    def loss_above", "return left != right\n\n    def loss_above",
         b"ArithmeticError: the loss is not the mean gap"),
        ("return self.true[0]*self.bound_den*self.am4[0] == self.true[1]*self.bound_num*self.am4[1]",
         "return self.true[0]*self.bound_den*self.am4[1] == self.true[1]*self.bound_num*self.am4[0]",
         b"ArithmeticError: the exact identity fails"),
        ("return out, raised(2*c, T)", "return out, raised(2*c, T+1)",
         b"ArithmeticError: Lemma 1 on the short torus"),
        ("Landing(b, q, p, c, a, k*Q, k*P)", "Landing(b, q, p, c, a, k*Q, P)",
         b"ArithmeticError: the loss moved when D was shifted"),
        ("Landing(b, q, p, 1, 0, Q, 0).loss_power()", "Landing(b, q, p, 1, 0, Q, 1).loss_power()",
         b"ArithmeticError: a constant ratio still lost something"),
        ("if e & 1:", "if e & 2:", b"ArithmeticError: Lemma 1 on the short torus"),
        ("gn *= raised(w4[V], self.weights[V])", "gn *= raised(w4[V], self.weights[V]+1)",
         b"ArithmeticError: arithmetic mean below geometric mean"),
    )
    source = PROGRAM[0].read_text()
    for before, after, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            need(source.count(before) == 1, "mutation anchor")
            path = Path(tmp, "gap97.py")
            path.write_text(source.replace(before, after))
            code, out, err = run(path, True)
            rejected += (code != 0 and err.strip().endswith(reason)) or out != RECEIPT[0].read_bytes()
    need(rejected == 11, "tamper controls")
    print("R97_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|equality_case_forced_strict=REJECTED"
          "|wrong_tall_ring=REJECTED|mean_gap_negated=REJECTED|identity_swapped=REJECTED"
          "|wrong_denominator=REJECTED|shift_made_non_constant=REJECTED|constant_ratio_broken=REJECTED"
          "|broken_power_helper=REJECTED|wrong_geometric_weight=REJECTED|rejected=11/11|json=0")
    print("R97_SCOPE|class=LANDING_COST|node=YM4-LANDING-COST-R97|covers=THE_EXACT_LOSS_OF_THEOREM_D"
          "|not_covered=R89_THEOREM_B_AS_A_WHOLE,R94_THEOREM_D_FOR_THE_REAL_BLOCKING,R85,R88,R90,R91,R93_ESTIMATES"
          "|measurement_is_floating_point_outside_the_certificate_path=YES|one_spacing_is_not_all_spacings=YES"
          "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
          "|R94_stays=CONDITIONAL|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
