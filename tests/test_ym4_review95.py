#!/usr/bin/env python3
"""Review 95: replay and controls for the integer certificates of the core inequalities.

They certify the polynomial cores of Lemmas 1, 2 and 3 of YM4-BOX-R82 and Lemma 4 and the sum in Theorem A of
YM4-BRIDGE-R89, and nothing else: the reduction from each lemma to its core, Theorem B, and the estimates of
YM4-BOX-R85, -R88, -R90, -R91 and -R93 are not covered. Written note:
docs/certificate-atlas/NOTE-YM4-CERT-R95-20261224.md. No status promotion; the checked homogeneous endpoint
stays at beta <= 17/50.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe PR #39, merged at 662aadfb3d795bf5cc5ea4f04026ce6c15b17807.
The program and the receipt are byte-identical to that source. Integer arithmetic only; no solver is used here or there.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review95"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "662aadfb3d795bf5cc5ea4f04026ce6c15b17807"
PROGRAM = (BOX / "certify95.py", "84ca750880f7af0a9c4d948e3993b259899b110efe676b9d98284a350d0778e2")
RECEIPT = (ATLAS / "EXPECTED-YM4-R95-CERT-20261224.hbp", "a6c92dbd898ed113fdabd42f1dc8b63699b530ae24cdab881bdc9661b4d6a8cf")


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
    print("R95_PINS|source=Metatagging-data-for-a-Quantum-universe#39,merge=%s|programs=1|receipts=1"
          "|byte_identical_to_source=YES|dependencies=NONE|solver=NONE|json=0" % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R95_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    lines = RECEIPT[0].read_text().splitlines()
    need(len(lines) == 7, "receipt lines")
    need("|check=POLYNOMIAL_IDENTITY_OVER_Z|monomials=4|difference=0|" in lines[0], "Lemma 1")
    need("|expansion=my^2k+2mys+s^2|negative_coefficients=0|" in lines[1], "Lemma 3")
    need("|check=BERNSTEIN_ON_[0,1]^2|degrees=5,1|smallest_coefficient=1452940350|negative=0|" in lines[2], "Lemma 4")
    need("|check=BERNSTEIN_ON_[0,1]|degree=3|smallest_coefficient=500000|negative=0|" in lines[3], "Lemma 2")
    need("|check=POLYNOMIAL_IDENTITY_OVER_Z|difference=0|" in lines[4], "Theorem A sum")
    need("|rejected=8/8|" in lines[5], "controls")
    need("|certificates=INTEGER_ARITHMETIC_ONLY|solver=NONE|" in lines[6]
         and "|continuum_mass_gap=OPEN|" in lines[6], "scope")
    print("R95_CERTIFICATES|covers=R82_LEMMA1,R82_LEMMA2,R82_LEMMA3,R89_LEMMA4,R89_THEOREM_A_SUM"
          "|forms=IDENTITY_OVER_Z,BERNSTEIN_ON_A_BOX|margins=LEMMA2_0.25pc,LEMMA4_2.4pc"
          "|inputs_taken_as_hypotheses=3_LOGARITHM_FACTS|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = (
        ("scale(mul(add(b, neg(a)), add(one, neg(mul(a, b)))), 2)", "scale(mul(add(b, neg(a)), add(one, neg(mul(a, b)))), 3)",
         b"ArithmeticError: Lemma 1 identity"),
        ("def lemma4_polynomial(top=3, cap=1053, tau=29):", "def lemma4_polynomial(top=3, cap=1053, tau=28):",
         b"ArithmeticError: Lemma 4 Bernstein"),
        ("def lemma4_polynomial(top=3, cap=1053, tau=29):", "def lemma4_polynomial(top=5, cap=1053, tau=29):",
         b"ArithmeticError: Lemma 4 Bernstein"),
        ("def lemma2_polynomial(ell=27725, slope=377):", "def lemma2_polynomial(ell=27000, slope=377):",
         b"ArithmeticError: Lemma 2 Bernstein"),
        ("def lemma2_polynomial(ell=27725, slope=377):", "def lemma2_polynomial(ell=27725, slope=378):",
         b"ArithmeticError: Lemma 2 Bernstein"),
        ("    left = add(scale(mul(mul(rho, rho), add(one, mul(m, mul(y, y)))), 2),",
         "    left = add(scale(mul(mul(rho, rho), add(one, mul(m, mul(y, y)))), 3),",
         b"ArithmeticError: Lemma 3 identity"),
        ("        for k in itertools.product(*[range(e[i], d[i]+1) for i in range(n)]):",
         "        for k in itertools.product(*[range(e[i], d[i]) for i in range(n)]):",
         b"ArithmeticError: controls"),
    )
    source = PROGRAM[0].read_text()
    for before, after, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            need(source.count(before) == 1, "mutation anchor")
            path = Path(tmp, "certify95.py")
            path.write_text(source.replace(before, after))
            code, _, err = run(path, True)
            rejected += code != 0 and err.strip().endswith(reason)
    need(rejected == 9, "tamper controls")
    print("R95_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|identity_scaled=REJECTED|constant_28/25=REJECTED"
          "|interval_5/100=REJECTED|log16_as_2.7=REJECTED|slope_3.78=REJECTED|lemma3_scaled=REJECTED"
          "|bernstein_truncated=REJECTED|rejected=9/9|json=0")
    print("R95_SCOPE|class=CERTIFICATES|node=YM4-CERT-R95|covers=POLYNOMIAL_CORES_ONLY"
          "|not_covered=REDUCTIONS_TO_THE_CORES,R89_THEOREM_B,R85,R88,R90,R91,R93,R94_THEOREM_D"
          "|lean_formalization=ATTEMPTED_TOOLCHAIN_UNAVAILABLE|second_reviewer=NONE|human_review=NONE"
          "|external_review=NONE|status_promotion=NONE|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
