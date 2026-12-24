#!/usr/bin/env python3
"""Review 100: replay and controls for the identity the Review 97 procedure actually satisfies.

Theorem G: the procedure returns the box number of the FITTED MODEL exactly, and does not depend on the
reference at all. Corollary F2 of YM4-CORRECTION-R99 - that the box number is not identified - is WITHDRAWN:
the fitted weight is a local weight with no constant term, and a constant added to a local action is
proportional to the volume, hence to the torus height, and cancels. The landing reading of
YM4-LANDING-COST-R97 STAYS WITHDRAWN, now because nothing bounds the model's box-number error. Corollary F1
of Review 99 and Theorem E of Review 97 stand.

Written note: docs/certificate-atlas/NOTE-YM4-MODEL-R100-20261224.md. No status promotion; YM4-LANDING-R94
stays CONDITIONAL and the checked homogeneous endpoint stays at beta <= 17/50.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe PR #45, merged at b03ec2c02a967ac331307a125fbd60c65c1cc8d2.
Byte-identical: the program needed no change to pass the no-float gate.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review100"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "b03ec2c02a967ac331307a125fbd60c65c1cc8d2"
PROGRAM = (BOX / "model100.py", "ef728a93a9dda58ac7e9b18a3c4e464b745bad60a270fbc747eb96e13d2329e5")
RECEIPT = (ATLAS / "EXPECTED-YM4-R100-MODEL-20261224.hbp", "b46dcb5e34744da3b56e42321524880844357c2c0498368a54565ad65ba69ed4")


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
    print("R100_PINS|source=Metatagging-data-for-a-Quantum-universe#45,merge=%s|programs=1|receipts=1"
          "|receipt_byte_identical_to_source=YES|program_change=NONE|solver=NONE|json=0" % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R100_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    lines = RECEIPT[0].read_text().splitlines()
    need(len(lines) == 8, "receipt lines")
    need("statement=THE_PROCEDURE_RETURNS_THE_BOX_NUMBER_OF_THE_MODEL_EXACTLY"
         "|evidence=PROVED_AND_CHECKED_IN_MODEL|cases=432|independent_of_the_reference=288"
         "|free_constants=NONE" in lines[0], "Theorem G")
    need("statement=COROLLARY_F2_OF_REVIEW_99_IS_WITHDRAWN" in lines[1], "G1")
    need("|fitted_on_a_local_expectation=36|off_by_more_than_one_per_cent=16" in lines[2], "G2")
    need("statement=THE_LANDING_READING_OF_REVIEW_97_STAYS_WITHDRAWN" in lines[3]
         and "reason=NOTHING_BOUNDS_THE_BOX_NUMBER_ERROR_OF_THE_MODEL" in lines[3]
         and "not=THE_REVIEW_99_REASON" in lines[3], "G3")
    need("statement=COROLLARY_F1_OF_REVIEW_99_STANDS" in lines[4]
         and "loss_tables_of_reviews_94_and_97=UNAFFECTED" in lines[4]
         and "theorem_E_of_review_97=UNAFFECTED" in lines[4], "G4")
    need("R100_CONTROLS rejected=6/6" in lines[5], "controls")
    need("corrects=REVIEW_99_COROLLARY_F2|restores=THE_PRECISE_STATUS_OF_REVIEW_97" in lines[6], "scope")
    need("no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN" in lines[7], "endpoint")
    print("R100_THEOREM|proved=THEOREM_G,G1_F2_WITHDRAWN,G2_ERROR_IS_THE_MODELS,G3_LANDING_STAYS_WITHDRAWN,"
          "G4_F1_STANDS|cases=432|independent_of_the_reference=288|truncated_fits=36|off_by_over_one_per_cent=16"
          "|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = (
        ('need(procedure[0]*model[1] == procedure[1]*model[0], "Theorem G fails")',
         'need(procedure[0]*model[1] != procedure[1]*model[0], "Theorem G fails")',
         b"ArithmeticError: Theorem G fails"),
        ("am2 = cut((sm2, sr2))", "am2 = cut((sm2, sr4))", b"ArithmeticError: Theorem G fails"),
        ("model = cut((raised(sm2, 2), sm4))", "model = cut((raised(sm4, 2), sm2))",
         b"ArithmeticError: Theorem G fails"),
        ("need(first[0]*procedure[1] == first[1]*procedure[0],",
         "need(first[0]*procedure[1] != first[1]*procedure[0],",
         b"ArithmeticError: the procedure moved with the reference"),
        ("expE = cut((raised(sr2, 2), sr4))", "expE = cut((raised(sr4, 2), sr2))",
         b"ArithmeticError: Theorem G fails"),
        ("if e & 1:", "if e & 2:", b"ArithmeticError: Lemma 1 on the short torus"),
    )
    source = PROGRAM[0].read_text()
    for before, after, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            need(source.count(before) == 1, "mutation anchor")
            path = Path(tmp, "model100.py")
            path.write_text(source.replace(before, after))
            code, out, err = run(path, True)
            rejected += (code != 0 and err.strip().endswith(reason)) or out != RECEIPT[0].read_bytes()
    need(rejected == 8, "tamper controls")
    print("R100_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|theorem_negated=REJECTED|wrong_short_mean=REJECTED"
          "|swapped_model=REJECTED|independence_negated=REJECTED|swapped_reference=REJECTED"
          "|broken_power_helper=REJECTED|rejected=8/8|json=0")
    print("R100_SCOPE|class=CORRECTION|node=YM4-MODEL-R100|corrects=YM4-CORRECTION-R99_COROLLARY_F2"
         "|the_procedure_identifies_one_number_exactly=THE_BOX_NUMBER_OF_THE_FITTED_MODEL"
         "|landing_reading_of_YM4-LANDING-COST-R97=STAYS_WITHDRAWN"
         "|unaffected=THEOREM_E,LOSS_TABLES_OF_R94_AND_R97,THEOREM_F,COROLLARY_F1"
         "|what_is_needed=A_BOUND_ON_THE_BOX_NUMBER_ERROR_OF_A_TRUNCATED_LOCAL_FIT"
         "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
         "|R94_stays=CONDITIONAL|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
