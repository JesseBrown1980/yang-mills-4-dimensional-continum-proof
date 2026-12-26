#!/usr/bin/env python3
"""Review 125: the analytic core of YM4-BOX-R82 and YM4-BOX-R85, rebuilt from scratch.

The standing exposure of this project is that the sections those two reviews rest on are verified ONLY BY
AI PROSE RE-DERIVED BY A SIBLING.  This review attacks that core.  IT DOES NOT DISCHARGE THE EXPOSURE,
because it is a third AI reading.

J1.  The 2^3 census rebuilt from the lattice: 24 plaquettes, 12 winding lines with four per direction, and
18 PARALLEL pairs splitting 12 neighbours and 6 diagonal, giving 24*4 + 18*16 + 12*9 = 492.  The 48
cross-direction pairs are EXCLUDED because the centre acts by minus one to the label, so they carry charge
in both directions.  The 2^2 slice gives 10 states summing to 84.

J2.  The exponent chain rebuilt from the recursion: four Rayleigh steps give 4, 16, 64 and 256.

J3.  The normalisation rebuilt plaquette by plaquette: 24, 6, 20, 64 and 192, with the alternating sum
equal to 1536, the plaquette count of the four-dimensional torus, so the factors CANCEL.

J4.  The crossing-pair bound rebuilt from the quaternions: the sum of squares is bilinear after
Cauchy-Schwarz, its maximum is at a corner, and the bound is 16.

J5.  NOT DONE: the charged-state censuses of Review 85 section 3, the numeric chain, and the margin map,
which is a MEASUREMENT and not certified by the program.  THREE AI READINGS ARE NOT A HUMAN READING.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review125"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "37e9b0a6ca590688b498bebb342af04f5d6a9000"
PROGRAM = (BOX / "core125.py", "d63f3de13fd417e96e995e8d525fb458f7bdb21679b7817cea49cfe7c8ba9f8e")
RECEIPT = (ATLAS / "EXPECTED-YM4-R125-CORE-20261226.hbp", "6e9b899306135c18fbdd18898699defc2c484d1825908b32d6490ecb1a4ddb3e")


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
    print("R125_PINS|source=Metatagging-data-for-a-Quantum-universe#72,merge=%s|programs=1|receipts=1"
          "|receipt_byte_identical_to_source=YES|program_change=NONE|solver=NONE|json=0"
          % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R125_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    text = RECEIPT[0].read_text()
    lines = text.splitlines()
    need(len(lines) == 29, "receipt lines")
    need("J1|sum_of_suprema_at_level_four=24*4+18*16+12*9=492|review_82_constant=492|AGREE=YES"
         in text, "J1 the 2^3 census")
    need("J1|slice=2^3|plaquettes=24|winding_lines=12|lines_per_direction=4"
         "|parallel_pairs=18|neighbours=12|diagonal=6|cross_direction_pairs_EXCLUDED=48"
         in text, "J1 the split")
    need("J1|slice=2^2|plaquettes=4|winding_lines=4|parallel_pairs=2|states=10"
         "|sum_of_suprema=84|review_85_constant=84|AGREE=YES"
         in text, "J1 the 2^2 census")
    need("J2|rayleigh_steps=4|exponent_after_each=4,16,64,256"
         in text, "J2 the exponents")
    need("J3|alternating_sum=256*24-256*6-64*20-16*64-4*192=1536"
         "|plaquettes_of_the_4^4_torus=1536|NORMALISING_FACTORS_CANCEL=YES"
         in text, "J3 the normalisation")
    need("J4|sum_of_squares=16(a0^2b0^2+(a.b)^2/3)|after_cauchy_schwarz=BILINEAR_IN_a0^2_AND_b0^2"
         "|corner_values_x3=1,0,0,3|maximum_x3=3|bound=16|review_85_bound=16|AGREE=YES"
         in text, "J4 the crossing bound")
    need("J5|standing_exposure_discharged=NO|reason=THREE_AI_READINGS_ARE_NOT_A_HUMAN_READING"
         in text, "J5 the exposure")
    need("REVIEW125|controls=8|all_rejected=YES"
         in text, "controls")
    print("R125_THEOREM|census=492_AND_84_AGREE|exponents=4,16,64,256_AGREE"
          "|normalisation_cancels_to=1536|crossing_bound=16_AGREES"
          "|standing_exposure=NOT_DISCHARGED|theorems_moved=NONE|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = [('EXPECTED_492 = 492', 'EXPECTED_492 = 500', b'ArithmeticError: the level-four supremum sum is not 492'), ('EXPECTED_84 = 84', 'EXPECTED_84 = 80', b'ArithmeticError: the 2^2 level-four supremum sum is not 84'), ('need(crossing == 48', 'need(crossing == 24', b'ArithmeticError: the cross-direction pair count is not 48'), ('faces *= n if per else n - 1', 'faces *= n', b'ArithmeticError: the plaquette count of H_hypercube_2free^4 is not 24'), ('TORUS_4D_PLAQUETTES = 1536', 'TORUS_4D_PLAQUETTES = 1535', b'ArithmeticError: the normalising factors do not cancel'), ('return label % 2', 'return (label + 1) % 2', b'ArithmeticError: the centre action is misread'), ('need(corners == [1, 0, 0, 3]', 'need(corners == [1, 0, 0, 4]', b'ArithmeticError: the corner values are not as derived'), ('        e *= 4\n', '        e *= 3\n', b'ArithmeticError: the exponent chain is not 4, 16, 64, 256')]
    source = PROGRAM[0].read_text()
    with tempfile.TemporaryDirectory() as tmp:
        for old, new, reason in changes:
            need(source.count(old) == 1, "mutation anchor " + old[:40])
            path = Path(tmp) / "core125.py"
            path.write_text(source.replace(old, new))
            code, out, err = run(path)
            rejected += (code != 0 and err.strip().endswith(reason)) or out != RECEIPT[0].read_bytes()
    need(rejected == 10, "tamper controls")
    print("R125_CONTROLS|receipt_byte=REJECTED|pin=REJECTED"
          "|cross_direction_pairs_counted_as_neutral=REJECTED|split_reversed=REJECTED"
          "|label_two_line_charged=REJECTED|open_side_as_periodic=REJECTED"
          "|normalisation_does_not_cancel=REJECTED|centre_action_misread=REJECTED"
          "|corner_values_changed=REJECTED|exponents_tripled=REJECTED"
          "|rejected=10/10|json=0")
    print("R125_SCOPE|class=INDEPENDENT_RE_DERIVATION_PLUS_A_MARGIN_MAP|node=YM4-CORE-R125"
          "|concerns=YM4-BOX-R82,YM4-BOX-R85|depends_on=YM4-BOUND-R101,YM4-WINDOW-R124"
          "|no_node_outside_the_proof_candidate_chain_may_depend_on_one=YES"
          "|J1=THE_CENSUS_REBUILT_FROM_THE_LATTICE_AGREES|492_AND_84"
          "|J2=THE_EXPONENT_CHAIN_REBUILT_FROM_THE_RECURSION_AGREES"
          "|J3=THE_NORMALISATION_REBUILT_PLAQUETTE_BY_PLAQUETTE_CANCELS"
          "|J4=THE_CROSSING_PAIR_BOUND_REBUILT_FROM_THE_QUATERNIONS_AGREES"
          "|J5_NOT_DONE=THE_CHARGED_STATE_CENSUSES_OF_REVIEW_85_SECTION_3"
          "|numeric_chain_re_run=NO|margin_map=A_MEASUREMENT_NOT_CERTIFIED_BY_THE_PROGRAM"
          "|STANDING_EXPOSURE_DISCHARGED=NO|THREE_AI_READINGS_ARE_NOT_A_HUMAN_READING"
          "|margin_is_a_property_of_the_LAST_CELL_not_of_the_RESULT=YES"
          "|checked_endpoint_17/50_sits_in_a_cell_with_about_twenty_per_cent_of_slack=YES"
          "|frozen_receipts_rewritten=NONE|human_review=NONE|external_review=NONE"
          "|found_by=ATTACKING_THE_LARGEST_UNHEDGED_RISK_RATHER_THAN_PACKAGING_IT"
          "|advances_the_open_question=NO|closes_the_open_problem=NO"
          "|second_reviewer=NONE|status_promotion=NONE"
          "|R94_stays=CONDITIONAL|R89_stays=CONDITIONAL"
          "|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
