#!/usr/bin/env python3
"""Review 118: the band of YM4-CHARS-R107 is a factorial, and the levels stop at six.

B1.  The width of the level-m band is m FACTORIAL, not the constant 2 that Review 107 checked AT LEVEL
ONE.  Over every partition of m the product of c_{n_i}/c_0 is largest at the spread partition, giving
beta^m, and smallest at the single-part partition, giving c_m/c_0.  Both extremes are certified by
enumeration, and the required width is within one of m! at every level checked.  SIGMA = 2 is right at
levels one and two and WRONG FROM LEVEL THREE ON.

B2.  THE LEVELS STOP AT SIX.  The grading needs m! beta < 1, which at the beta = 1/439 of Reviews 105,
106 and 107 holds to m = 5 and FAILS AT m = 6.  Separating all 192 levels of the slice would need a
coupling below 1/192!, a denominator of 357 decimal digits.  THIS DOES NOT SAY THE GAP FAILS: a gap
between level zero and level one is a statement about the bottom of the spectrum.  It says Theorem S of
YM4-CLUSTER-R105 cannot take its level decomposition for granted above level five, and NO REPLACEMENT
FOR THAT TAIL IS SUPPLIED HERE.

B3.  Lemma V1's factor is 19 at the levels Review 106 runs.  The 340 of YM4-LEVELS-R106 and the 77 of
YM4-BUDGET-R116 are BOTH WITHDRAWN; both used SIGMA = 2.

B4.  Lemma W2's premise is false.  On the side-4 slice with one excited link, 188 of the 192 plaquettes
touch no excited link and by W1 every one of them still raises the level by four.  The incidence count
the program certifies is true and is pure lattice geometry.  The constant of (A2) carries the volume as
its SQUARE ROOT.

B5.  YM4-STALE-R117's receipt line last_of_the_audit_open_items=YES IS WITHDRAWN.  Six serious items,
one closed.  Its frozen receipt is NOT rewritten; the withdrawal stands beside it.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review118"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "a05aef08297c23d7e1b6b284ebb3b61def7573f7"
PROGRAM = (BOX / "band118.py", "c09308d9ddf8a76ebf036b6a8a9b158b788eaf72011ee48db6a5bfe19842e2f9")
RECEIPT = (ATLAS / "EXPECTED-YM4-R118-BAND-20261226.hbp", "13fffe2499820b246408bed95de113a5d14a2c89d8622ecbeb24e6152b7b33ab")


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
    print("R118_PINS|source=Metatagging-data-for-a-Quantum-universe#64,merge=%s|programs=1|receipts=1"
          "|receipt_byte_identical_to_source=YES|program_change=NONE|solver=NONE|json=0"
          % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R118_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    text = RECEIPT[0].read_text()
    lines = text.splitlines()
    need(len(lines) == 44, "receipt lines")
    need("B1|sigma_2_of_review_106_first_fails_at_level=3|correct_width_at_level_m=m_FACTORIAL"
         in text, "B1 the band width")
    need("B2|bands_first_overlap_at_level=6|beta=1/439|grading_available_up_to_level=5"
         in text, "B2 the level wall")
    need("B2|theorem_S_level_sum_above_level_five=OPEN_NO_REPLACEMENT_SUPPLIED_HERE"
         in text, "B2 the open tail")
    need("B3|review_106_factor_340=WITHDRAWN|review_116_factor_77=WITHDRAWN"
         "|honest_gain_at_the_levels_review_106_runs=19"
         in text, "B3 the allowance")
    need("B4|constant_of_A2_carries_the_volume_as=SQUARE_ROOT_OF_N"
         "|review_107_claim_volume_free=WITHDRAWN"
         in text, "B4 the volume")
    need("B5|review_117_receipt_last_of_the_audit_open_items=WITHDRAWN"
         "|serious_items_in_the_findings_on_105_106_107=6|closed_by_review_117=1|remaining=5"
         in text, "B5 the withdrawal")
    need("REVIEW118|controls=8|all_rejected=YES"
         in text, "controls")
    print("R118_THEOREM|band_width=M_FACTORIAL|grading_available_up_to_level=5"
          "|bands_overlap_from_level=6|honest_gain=19|volume_in_A2=SQRT_N"
          "|theorems_withdrawn=NONE|spectral_gap_untouched=YES|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = [('SIGMA_REVIEW_106 = 2', 'SIGMA_REVIEW_106 = 1000', b'ArithmeticError: SIGMA = 2 fails at a level other than three'), ('need(rle(sig, (fact, 1))', 'need(rle(sig, (fact-1, 1))', b'ArithmeticError: the factorial does not cover the band at level 1'), ('need(first_overlap == 6', 'need(first_overlap == 7', b'ArithmeticError: the bands first overlap at a level other than six'), ('low = partition_value(c, (m,))', 'low = partition_value(c, tuple([1]*m))', b'ArithmeticError: a partition falls below the single-part partition'), ('== 188,', '== 187,', b'ArithmeticError: the untouched count on the side-4 slice is not 188'), ('table[2][3], 1) == 19', 'table[2][3], 1) == 77', b'ArithmeticError: the honest gain at level four is not 19')]
    source = PROGRAM[0].read_text()
    with tempfile.TemporaryDirectory() as tmp:
        for old, new, reason in changes:
            need(source.count(old) == 1, "mutation anchor " + old[:40])
            path = Path(tmp) / "band118.py"
            path.write_text(source.replace(old, new))
            code, out, err = run(path)
            rejected += (code != 0 and err.strip().endswith(reason)) or out != RECEIPT[0].read_bytes()
    need(rejected == 8, "tamper controls")
    print("R118_CONTROLS|receipt_byte=REJECTED|pin=REJECTED"
          "|band_width_constant=REJECTED|factorial_off_by_one=REJECTED"
          "|bands_overlap_one_level_later=REJECTED|spread_partition_as_the_minimum=REJECTED"
          "|untouched_plaquettes_miscounted=REJECTED|honest_gain_inflated_to_77=REJECTED"
          "|rejected=8/8|json=0")
    print("R118_SCOPE|class=CORRECTION_WITH_A_STRUCTURAL_LIMIT|node=YM4-BAND-R118"
          "|concerns=YM4-CHARS-R107,YM4-LEVELS-R106,YM4-BUDGET-R116,YM4-STALE-R117"
          "|B1=THE_BAND_WIDTH_AT_LEVEL_M_IS_M_FACTORIAL_NOT_A_CONSTANT"
          "|B2=THE_BANDS_OVERLAP_FROM_LEVEL_SIX_AT_BETA_1/439"
          "|separating_all_192_levels_needs_beta_below=1/192_FACTORIAL"
          "|B3=LEMMA_V1_FACTOR_340_AND_77_BOTH_WITHDRAWN|honest_factor=19"
          "|B4=LEMMA_W2_PREMISE_IS_FALSE|volume_in_A2=SQRT_N_NOT_VOLUME_FREE"
          "|B5=REVIEW_117_LAST_OF_THE_AUDIT_CLAIM_WITHDRAWN|frozen_receipts_rewritten=NONE"
          "|gain_of_reviews_105_to_107=REAL_BUT_SQRT_N_NOT_REMOVAL_OF_N"
          "|replacement_for_the_level_sum_above_level_five=NONE_SUPPLIED_HERE"
          "|spectral_gap=UNTOUCHED|found_by=AN_ADVERSARIAL_AGENT_REVIEW_NOT_BY_THE_AUTHOR"
          "|advances_the_open_question=NO|closes_the_open_problem=NO"
          "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
          "|R94_stays=CONDITIONAL|R89_stays=CONDITIONAL"
          "|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
