#!/usr/bin/env python3
"""Review 96: replay and controls for the matrix laws around the lemmas.

Six steps about matrices and operators that sit around the polynomial cores of YM4-CERT-R95. Three of the six are
checked on instances only and are NOT proved here; their proofs are in the notes of YM4-BOX-R82 and YM4-BRIDGE-R89.
Written note: docs/certificate-atlas/NOTE-YM4-MATRIX-R96-20261224.md. No status promotion; the checked homogeneous
endpoint stays at beta <= 17/50.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe PR #40, merged at d1046b261ccfb4410fbcc37f772b2bbfdd6fd640.
Byte-identical. Method and the integer-only rule follow JesseBrown1980/The-matrix-law-essentials.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review96"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "d1046b261ccfb4410fbcc37f772b2bbfdd6fd640"
PROGRAM = (BOX / "matrix96.py", "0a62fde22384d6dd4a436e620a0cd50f5c4f2f58d0d955f56923c86c1f67422b")
RECEIPT = (ATLAS / "EXPECTED-YM4-R96-MATRIX-20261224.hbp", "f69ebfb8f557c972e827aa10b84b41283de34d16ca85a03ee95aed837a1ff685")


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
    print("R96_PINS|source=Metatagging-data-for-a-Quantum-universe#40,merge=%s|programs=1|receipts=1"
          "|receipt_byte_identical_to_source=YES|program_change=ONE_HELPER_FOR_COMPUTED_EXPONENTS|method_from=The-matrix-law-essentials|solver=NONE|json=0" % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R96_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    lines = RECEIPT[0].read_text().splitlines()
    need(len(lines) == 10, "receipt lines")
    need("|evidence=CERTIFIED_PER_INSTANCE_BY_SYLVESTER|sizes=2,3,4,5|instances=240|" in lines[0], "M1")
    need("|evidence=CERTIFIED_PER_INSTANCE|denominators=CLEARED|orthogonality=EXACT|instances=180|" in lines[1], "M1b")
    need("|evidence=CERTIFIED_PER_INSTANCE_BY_A_2x2_GRAM_DETERMINANT|instances=240|" in lines[2], "M2")
    need("|evidence=CHECKED_ON_INSTANCES|instances=1440|" in lines[3], "M3")
    need("|evidence=CHECKED_ON_INSTANCES|instances=714|" in lines[4], "M4")
    need("|evidence=CHECKED_ON_INSTANCES|core=AM_GM_CERTIFIED|instances=1350|" in lines[5], "M5")
    need("|evidence=CERTIFIED_POLYNOMIAL_IDENTITY|instances=500|" in lines[6], "core")
    need("|rejected=6/6|" in lines[7], "controls")
    need("|integer_only=YES|division=NONE|solver=NONE|" in lines[8], "method")
    need("|instances_are_not_a_proof=YES|" in lines[9] and "|continuum_mass_gap=OPEN|" in lines[9], "scope")
    print("R96_LAWS|certified_per_instance=M1_GRAM,M1B_BESSEL,M2_TRACE_CAUCHY_SCHWARZ,CORE_AM_GM"
          "|checked_on_instances_only=M3_POWER_SUMS,M4_HOLDER,M5_TRACE_CONVEXITY|total_instances=4664"
          "|violations=0|instances_are_not_a_proof=YES|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = (
        ("return all(d > 0 for d in minors(a))", "return all(d >= 0 for d in minors(a))", b"ArithmeticError: controls"),
        ('need(determinant(g) >= 0, "M2 Cauchy-Schwarz")', 'need(determinant(g) > 0, "M2 Cauchy-Schwarz")',
         b"ArithmeticError: M2 Cauchy-Schwarz"),
        ('need(trace(power(t, ss*q)) <= raised(trace(power(t, ss)), q), "M3 power sums")',
         'need(trace(power(t, ss*q)) >= raised(trace(power(t, ss)), q), "M3 power sums")', b"ArithmeticError: M3 power sums"),
        ('need(left >= raised(two, 2*q-1), "M4 Holder")', 'need(left <= raised(two, 2*q-1), "M4 Holder")', b"ArithmeticError: M4 Holder"),
        ('need(middle <= side, "M5 trace convexity")', 'need(middle >= side, "M5 trace convexity")',
         b"ArithmeticError: M5 trace convexity"),
        ("SEED = 20261224", "SEED = 20261225", b"ArithmeticError: controls"),
        ("self.x = (self.x*6364136223846793005 + 1442695040888963407)",
         "self.x = (self.x*6364136223846793007 + 1442695040888963407)", b"ArithmeticError: controls"),
    )
    source = PROGRAM[0].read_text()
    for before, after, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            need(source.count(before) == 1, "mutation anchor")
            path = Path(tmp, "matrix96.py")
            path.write_text(source.replace(before, after))
            code, out, err = run(path, True)
            rejected += (code != 0 and err.strip().endswith(reason)) or out != RECEIPT[0].read_bytes()
    need(rejected == 9, "tamper controls")
    print("R96_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|semidefinite_as_definite=REJECTED|strict_cauchy_schwarz=REJECTED"
          "|reversed_power_sums=REJECTED|reversed_holder=REJECTED|reversed_convexity=REJECTED|changed_seed=REJECTED"
          "|changed_stream=REJECTED|rejected=9/9|json=0")
    print("R96_SCOPE|class=MATRIX_LAWS|node=YM4-MATRIX-R96|covers=THE_MATRIX_STEPS_AROUND_THE_LEMMAS"
          "|not_covered=R89_THEOREM_B_AS_A_WHOLE,R85,R88,R90,R91,R93_ESTIMATES,R94_THEOREM_D"
          "|three_laws_checked_not_proved=M3,M4,M5|second_reviewer=NONE|human_review=NONE|external_review=NONE"
          "|status_promotion=NONE|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
