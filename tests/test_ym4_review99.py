#!/usr/bin/env python3
"""Review 99: replay and controls for the identification theorem that corrects YM4-LANDING-COST-R97.

Theorem F: a coarse action known only up to an additive constant on each torus gives the box number of the
FITTED MODEL, not of the fine theory, and the difference is exactly that constant. Score matching never fixes
it, so the landing reading in sections 5 and 6 of the Review 97 note is WITHDRAWN. Theorem E of Review 97 is
proved and untouched, and by Corollary F1 every loss recorded in Reviews 94 and 97 stands.

Written note: docs/certificate-atlas/NOTE-YM4-CORRECTION-R99-20261224.md. No status promotion; YM4-LANDING-R94
stays CONDITIONAL, YM4-Q10 and the continuum stay OPEN, and the checked homogeneous endpoint stays at
beta <= 17/50.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe PR #44, merged at 07a22dae6b33700c901acdccda7b5a08d54924ea.
Byte-identical: the program needed no change to pass the no-float gate.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review99"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "07a22dae6b33700c901acdccda7b5a08d54924ea"
PROGRAM = (BOX / "ident99.py", "ab6bd4f56c531495669f64b5fb320ac0888243cfab372207e0299b38fde4aaf5")
RECEIPT = (ATLAS / "EXPECTED-YM4-R99-IDENT-20261224.hbp", "48e03a806a8f23d3c33054bd2bd15f01ae140105c85d8dbbb23257d5dd39cb8b")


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
    print("R99_PINS|source=Metatagging-data-for-a-Quantum-universe#44,merge=%s|programs=1|receipts=1"
          "|receipt_byte_identical_to_source=YES|program_change=NONE|solver=NONE|json=0" % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R99_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    lines = RECEIPT[0].read_text().splitlines()
    need(len(lines) == 7, "receipt lines")
    need("statement=THE_REFERENCE_ENSEMBLES_RETURN_THE_BOX_NUMBER_OF_THE_FITTED_MODEL"
         "|evidence=PROVED_AND_CHECKED_IN_MODEL|cases=480" in lines[0], "Theorem F")
    need("|comparisons=384|moved=384|agreed=0" in lines[1], "not identified")
    need("statement=THE_LOSS_IS_UNCHANGED_BY_THAT_CONSTANT" in lines[2]
         and "|comparisons=384" in lines[2], "F1")
    need("statement=THE_LANDING_READING_OF_REVIEW_97_SECTION_5_IS_WITHDRAWN" in lines[3]
         and "theorem_E_of_review_97=UNAFFECTED" in lines[3]
         and "loss_tables_of_reviews_94_and_97=UNAFFECTED" in lines[3], "F2")
    need("R99_CONTROLS rejected=6/6" in lines[4], "controls")
    need("corrects=REVIEW_97_SECTION_5_AND_6|does_not_touch=REVIEW_97_THEOREM_E" in lines[5], "scope")
    need("no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN" in lines[6], "endpoint")
    print("R99_THEOREM|proved=THEOREM_F,F1_LOSS_UNCHANGED,F2_LANDING_READING_WITHDRAWN"
          "|checked_in_model=480_CASES|normalisation_comparisons=384|measured_box_number_moved=384"
          "|loss_moved=0|theorem_E_of_YM4-LANDING-COST-R97=UNAFFECTED|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = (
        ('need(m.theorem_f(), "Theorem F fails")', 'need(not m.theorem_f(), "Theorem F fails")',
         b"ArithmeticError: Theorem F fails"),
        ("self.model = cut((raised(sw2, 2)*n4, sw4*raised(n2, 2)))",
         "self.model = cut((raised(sw2, 2)*n2, sw4*raised(n4, 2)))",
         b"ArithmeticError: Theorem F fails"),
        ("self.am4 = cut((sw4, den4*sr4*n4))", "self.am4 = cut((sw4, den4*sr4*n2))",
         b"ArithmeticError: Theorem F fails"),
        ('need(unchanged(base, m), "the loss moved with the normalisation")',
         'need(not unchanged(base, m), "the loss moved with the normalisation")',
         b"ArithmeticError: the loss moved with the normalisation"),
        ("return a[0]*b[1] == a[1]*b[0]", "return a[0]*b[1] != a[1]*b[0]",
         b"ArithmeticError: the loss moved with the normalisation"),
        ('need(m.shift() and base.shift(), "the difference is not the normalisation alone")',
         'need(m.shift() and not base.shift(), "the difference is not the normalisation alone")',
         b"ArithmeticError: the difference is not the normalisation alone"),
        ("if e & 1:", "if e & 2:", b"ArithmeticError: Lemma 1 on the short torus"),
    )
    source = PROGRAM[0].read_text()
    for before, after, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            need(source.count(before) == 1, "mutation anchor")
            path = Path(tmp, "ident99.py")
            path.write_text(source.replace(before, after))
            code, out, err = run(path, True)
            rejected += (code != 0 and err.strip().endswith(reason)) or out != RECEIPT[0].read_bytes()
    need(rejected == 9, "tamper controls")
    print("R99_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|theorem_negated=REJECTED|swapped_normalisation=REJECTED"
          "|wrong_tall_normalisation=REJECTED|loss_claimed_to_move=REJECTED|equality_negated=REJECTED"
          "|shift_negated=REJECTED|broken_power_helper=REJECTED|rejected=9/9|json=0")
    print("R99_SCOPE|class=CORRECTION|node=YM4-CORRECTION-R99|corrects=YM4-LANDING-COST-R97_SECTIONS_5_AND_6"
         "|withdrawn=THE_LANDING_READING|unaffected=THEOREM_E,LOSS_TABLES_OF_R94_AND_R97"
         "|the_box_number_of_the_fine_theory_is_NOT_IDENTIFIED_by_a_fitted_action=YES"
         "|not_covered=R89_THEOREM_B_AS_A_WHOLE,R94_THEOREM_D_FOR_THE_REAL_BLOCKING,R85,R88,R90,R91,R93_ESTIMATES"
         "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
         "|R94_stays=CONDITIONAL|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
