#!/usr/bin/env python3
"""Review 94: replay and controls. CONDITIONAL NOTE on what is missing for the continuum mass gap.

Lemma 1 (blocking keeps the partition function) and Theorem D (a landing criterion) carry the hypothesis H(l) of
YM4-BRIDGE-R89 to a coarse lattice with 4 sites per side, where the proof candidates YM4-BOX-R82 to -R93 apply.
This proves no case of H(l) and no mass gap. Written proof: docs/certificate-atlas/NOTE-YM4-LANDING-R94-20261224.md.
The checked homogeneous endpoint stays at beta <= 17/50.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe PR #38, merged at b13f4570c8daf6b9f15ad1629cb08320a4e62407,
where the expected output was frozen before the import. The program and the receipt are byte-identical to that source.

This test, integers only: pins and replays the program (normal and -O) against its receipt, reads the four counts back
from the receipt, and rejects a changed receipt byte, a changed pin and five changes to the program.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review94"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "b13f4570c8daf6b9f15ad1629cb08320a4e62407"
PROGRAM = (BOX / "land94.py", "d5a78ebb67dc0493b77455b13e6ee60c3e05a02c4f597c195edcd67aa715597b")
RECEIPT = (ATLAS / "EXPECTED-YM4-R94-LAND-20261224.hbp", "ec9353c0de478b36919ad05fca56ce99dff9b968326c917b8e21ba87f12708b1")


def need(ok, label):
    if not ok:
        raise ValueError(label)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    out = subprocess.run(cmd, capture_output=True, timeout=1200)
    return out.returncode, out.stdout, out.stderr


def main():
    need(sys.argv[1:] == [], "no arguments")
    for path, want in (PROGRAM, RECEIPT):
        need(digest(path.read_bytes()) == want, "pin " + path.name)
    print("R94_PINS|source=Metatagging-data-for-a-Quantum-universe#38,merge=%s|programs=1|receipts=1"
          "|byte_identical_to_source=YES|json=0" % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R94_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    lines = RECEIPT[0].read_text().splitlines()
    need(len(lines) == 5, "receipt lines")
    need("|cases=96|blocking_keeps_the_partition_function=EXACT|violations=0|" in lines[0], "Lemma 1")
    need("|cases=192|exact_integer_comparison=YES|violations=0|equalities=2|strict=190|" in lines[1], "Jensen step")
    need("|cases=144|holds=IDENTITY_NOT_INEQUALITY|proves_nothing_by_itself=YES|" in lines[2], "exact form")
    need("|rejected=6/6|" in lines[3] and "|hypothesis_H(l)=OPEN|continuum_mass_gap=OPEN|" in lines[4], "scope")
    print("R94_MODEL|model=ISING_RING_EXACT|group=NONE|lemma1_cases=96|jensen_cases=192|identity_cases=144"
          "|exact_form=IDENTITY_NOT_INEQUALITY|violations=0|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = (
        ("for j in range(T):\n                w *= c+a*V[j]*s[j*b]", "for j in range(T-1):\n                w *= c+a*V[j]*s[j*b]",
         b"ArithmeticError: Lemma 1 at b = 1"),
        ("return raised(2*q, n)+raised(2*p, n)", "return raised(2*q, n)+raised(2*p, n)+1", b"ArithmeticError: Lemma 1 at b = 1"),
        ("    return left, right, left-right", "    return right, left, right-left", b"ArithmeticError: Jensen at b = 1, T = 2"),
        ("mean = cut((mean[0], mean[1]*Z))", "mean = cut((mean[0], mean[1]*Z*2))", b"ArithmeticError: Jensen at b = 1, T = 2"),
        ("left = box[0]*ref[1]*raised(d2, 2)*n4", "left = box[0]*ref[1]*raised(d2, 3)*n4", b"ArithmeticError: identity at b = 1"),
    )
    source = PROGRAM[0].read_text()
    for before, after, reason in changes:
        with tempfile.TemporaryDirectory() as tmp:
            need(source.count(before) == 1, "mutation anchor")
            path = Path(tmp, "land94.py")
            path.write_text(source.replace(before, after))
            code, _, err = run(path, True)
            rejected += code != 0 and err.strip().endswith(reason)
    need(rejected == 7, "tamper controls")
    print("R94_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|missing_kernel_factor=REJECTED|wrong_ring=REJECTED"
          "|reversed_jensen=REJECTED|wrong_mean=REJECTED|wrong_identity=REJECTED|rejected=7/7|json=0")
    print("R94_SCOPE|class=CONDITIONAL|node=YM4-LANDING-R94|proves_H(l)=NO|proves_mass_gap=NO"
          "|lands_in=YM4-BOX-R82..R93_RANGE_beta_le_59/80|jensen_form_measured_to_miss_by=FACTOR_ABOUT_27"
          "|exact_form=IDENTITY|checked_endpoint=17/50_UNCHANGED|second_reviewer=NONE|outside_AI_read=SECTIONS_2_AND_4"
          "|human_review=NONE|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
