#!/usr/bin/env python3
"""Review 121: the audit's serious items counted correctly, and YM4-BAND-R118's count withdrawn.

YM4-BAND-R118 withdrew the claim of YM4-STALE-R117 to have closed the last of the audit's open items --
and published its own miscount in doing so: SIX serious items where the findings file carries SEVEN.
Review 117 closed one and SIX remained, which is the number reported when the error in Review 117 was
found and the number YM4-BAND-R118, YM4-CHAIN-R119 and YM4-VOLUME-R120 then closed.

E1.  The ledger.  Seven items, each listed once in file order with exactly one closing review.  Per-closer
counts one, two, three and one for Reviews 117, 118, 119 and 120; per-source counts two, three and two for
Reviews 105, 106 and 107; totals adding up both ways.

E2.  The figures 6, 1, 5 are WITHDRAWN for 7, 1, 6, and the atlas closed_here=5 for 6.  NOTHING ELSE IN
REVIEWS 118, 119 OR 120 MOVES: no theorem, no measurement, no control, no other receipt figure.  The
withdrawal of the YM4-STALE-R117 closing claim STANDS and is if anything STRONGER, one more item having
been open than YM4-BAND-R118 recorded.  The frozen receipt of YM4-BAND-R118 is NOT rewritten.

E3.  The findings file is OUTSIDE BOTH REPOSITORIES, so its line numbers are a STATED POINTER and are NOT
certified here; what is certified is the arithmetic and the partition.  After this review that file has no
open serious item -- a statement about THAT FILE, not that Reviews 105 to 107 are correct, and not a
movement of the open question.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review121"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "ff8a58a309b43c20b48ac4b8880fd80ae7478078"
PROGRAM = (BOX / "ledger121.py", "cf5f105edce22cb94155deb6a5412eb27e8aabf34743293adc4e323149660e55")
RECEIPT = (ATLAS / "EXPECTED-YM4-R121-LEDGER-20261226.hbp", "f1e528c5c60b3cffab0c7f2289104b3db81449dda591d1a0640e47d8abd6019a")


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
    print("R121_PINS|source=Metatagging-data-for-a-Quantum-universe#67,merge=%s|programs=1|receipts=1"
          "|receipt_byte_identical_to_source=YES|program_change=NONE|solver=NONE|json=0"
          % SOURCE_COMMIT[:12])

    for optimize in (False, True):
        code, out, _ = run(PROGRAM[0], optimize)
        need(code == 0 and out == RECEIPT[0].read_bytes(), "replay optimize=%s" % optimize)
    print("R121_REPLAY|outputs=2|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    text = RECEIPT[0].read_text()
    lines = text.splitlines()
    need(len(lines) == 31, "receipt lines")
    need("E1|serious_items_in_the_findings_on_105_106_107=7|closed_by_review_117=1"
         "|remained_after_review_117=6|closed_by_reviews_118_119_120=6"
         in text, "E1 the ledger")
    need("E1|closed_by=REVIEW_119|items=3|findings_lines=280,305,338"
         in text, "E1 the partition")
    need("E2|review_118_B5_published=6,1,5|corrected=7,1,6|short_by=1"
         in text, "E2 the withdrawal")
    need("E2|review_117_closing_claim_stays_WITHDRAWN=YES"
         "|the_withdrawal_is_if_anything_stronger=YES"
         in text, "E2 what stands")
    need("E2|theorems_moved=NONE|measurements_moved=NONE|controls_moved=NONE"
         "|other_receipt_figures_moved=NONE|frozen_receipts_rewritten=NONE"
         in text, "E2 what does not move")
    need("E3|findings_file_is_outside_both_repositories=YES"
         "|line_numbers_are_a_STATED_POINTER_AND_NOT_CERTIFIED_HERE=YES"
         in text, "E3 the limit")
    need("REVIEW121|controls=10|all_rejected=YES"
         in text, "controls")
    print("R121_THEOREM|serious_items=7|closed_by_117=1|closed_by_118_119_120=6"
          "|partition_certified=YES|theorems_moved=NONE|json=0")

    rejected = 0
    raw = bytearray(RECEIPT[0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != RECEIPT[1]
    rejected += digest(PROGRAM[0].read_bytes() + b" ") != PROGRAM[1]
    changes = [('119, "C3")', '118, "C3")', b'ArithmeticError: review 118 does not close the number of items recorded for it'), ('CORRECTED = (7, 1, 6)', 'CORRECTED = (6, 1, 5)', b'ArithmeticError: the ledger does not hold the corrected total'), ('(443, 107', '(443, 106', b'ArithmeticError: review 106 does not carry the number of items recorded against it'), ('REVIEW_118_PUBLISHED = (6, 1, 5)', 'REVIEW_118_PUBLISHED = (7, 1, 6)', b'ArithmeticError: the published count equals the corrected one'), ('(117, 1), (118, 2)', '(117, 1), (118, 3)', b'ArithmeticError: review 118 does not close the number of items recorded for it'), ('(105, 2), (106, 3)', '(105, 3), (106, 3)', b'ArithmeticError: review 105 does not carry the number of items recorded against it')]
    source = PROGRAM[0].read_text()
    with tempfile.TemporaryDirectory() as tmp:
        for old, new, reason in changes:
            need(source.count(old) == 1, "mutation anchor " + old[:40])
            path = Path(tmp) / "ledger121.py"
            path.write_text(source.replace(old, new))
            code, out, err = run(path)
            rejected += (code != 0 and err.strip().endswith(reason)) or out != RECEIPT[0].read_bytes()
    need(rejected == 8, "tamper controls")
    print("R121_CONTROLS|receipt_byte=REJECTED|pin=REJECTED"
          "|closer_takes_an_extra_item=REJECTED|corrected_total_made_six=REJECTED"
          "|item_moved_to_another_source_review=REJECTED|published_count_made_right=REJECTED"
          "|per_closer_counts_altered=REJECTED|per_source_counts_altered=REJECTED"
          "|rejected=8/8|uncertifiable_mutations_recorded=1|json=0")
    print("R121_SCOPE|class=CORRECTION_OF_THIS_AUTHORS_OWN_ARITHMETIC|node=YM4-LEDGER-R121"
          "|concerns=YM4-BAND-R118,YM4-STALE-R117"
          "|E1=SEVEN_SERIOUS_ITEMS_NOT_SIX|per_closer=1,2,3,1|per_source=2,3,2"
          "|E2=REVIEW_118_B5_COUNT_WITHDRAWN|published=6,1,5|corrected=7,1,6"
          "|atlas_closed_here=5_WITHDRAWN_FOR_6"
          "|review_117_closing_claim_stays_WITHDRAWN=YES|and_is_stronger=YES"
          "|nothing_else_in_118_119_120_moves=YES|frozen_receipts_rewritten=NONE"
          "|E3=THE_FINDINGS_FILE_IS_OUTSIDE_BOTH_REPOSITORIES"
          "|line_numbers=STATED_POINTER_NOT_CERTIFIED|certified=ARITHMETIC_AND_PARTITION"
          "|open_serious_items_in_that_file=0|reviews_105_to_107_declared_correct=NO"
          "|found_by=THE_AUTHOR_RE_READING_THE_FINDINGS_AFTER_THE_MERGE"
          "|advances_the_open_question=NO|closes_the_open_problem=NO"
          "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
          "|R94_stays=CONDITIONAL|R89_stays=CONDITIONAL"
          "|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
