#!/usr/bin/env python3
"""Review 126: the disk factor is 1/d^(A-1), and two thresholds of Review 110 are withdrawn.

A CORRECTION OF A PUBLISHED RESULT.  Reviews 109, 110 and 111 divide the leading blocked coefficient by
(n+1) raised to the patch's INTERNAL LINK count.  The correct exponent is the number of gluings, the
AREA MINUS ONE.  The two differ by the interior vertex count (W-1)(H-1), which is zero on a strip, so
every strip control in all three programs passes while the formula is wrong.

The proof uses Schur orthogonality and nothing else - no character gluing identity, no cubature rule and
no spherical design.  After the internal integrations the integrand is a product of Kronecker deltas and
its value is d raised to the closed index loop count, taken here by union-find.

Review 110's Theorem Z1 claimed one blocking step from 1/55 lands below 10^-8 and two steps below
10^-33.  BOTH ARE WITHDRAWN: the corrected values reach 10^-7 and 10^-32, and the first is unreachable
rather than tight, because the corrected leading term alone is 1/73205000.  What survives is the shape
of Z1 and not its constants.

The corrected copies of Reviews 109, 110 and 111 are replayed here.  Every departure still meets its
requirement, with the headroom divided by two, two and sixteen.  The original programs and their frozen
receipts are NOT rewritten.  The checked endpoint beta <= 17/50 is untouched.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe PR #73, merged at acb34fb98904c47a522a565e9b6aba9c6f1121cc.
Byte-identical: the programs needed no change to pass the no-float gate.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review126"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "acb34fb98904c47a522a565e9b6aba9c6f1121cc"
PAIRS = (
    ((BOX / "disk126.py", "a2df65fb24b85065557f8b781a20851a0948edf7583fa6b743b9fce1bd9e4491"),
     (ATLAS / "EXPECTED-YM4-R126-DISK-20261227.hbp", "8ad0782acb60b09c35393b92bc3a162b08fdca367387215bc52acb484218fab0")),
    ((BOX / "four109c.py", "8bf3e529952f0c13d8575bc329e9c7e17f3a59a8f46b382518a765bf96fe881b"),
     (ATLAS / "EXPECTED-YM4-R126-FOUR109C-20261227.hbp", "9d0c5d3391c9303495b9cb67c90ed1a9aead33a91b56b9c721a119342a0f25ad")),
    ((BOX / "close110c.py", "62a0f1e6c33c1907bd6c8a3e3a55f8db55494c0f8ddc475e1146cf475530043c"),
     (ATLAS / "EXPECTED-YM4-R126-CLOSE110C-20261227.hbp", "a3914a560bde40d6348bcf66a1101c819406ffa00698c1ff32844d1b9e962087")),
    ((BOX / "sharp111c.py", "8f4792f26942c8999cb08a4177ed04567ccbd02d7df2207d07c7915285de86ae"),
     (ATLAS / "EXPECTED-YM4-R126-SHARP111C-20261227.hbp", "4b88cd5645e714694951572403128a6c33aad16d41420ef1d9225eab106e5073")),
)


def need(ok, label):
    if not ok:
        raise ValueError(label)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    out = subprocess.run(cmd, capture_output=True, timeout=2400)
    return out.returncode, out.stdout, out.stderr


def main():
    need(sys.argv[1:] == [], "no arguments")
    for (prog, pw), (rec, rw) in PAIRS:
        need(digest(prog.read_bytes()) == pw, "pin " + prog.name)
        need(digest(rec.read_bytes()) == rw, "pin " + rec.name)
    print("R126_PINS|source=Metatagging-data-for-a-Quantum-universe#73,merge=%s|programs=4|receipts=4"
          "|receipt_byte_identical_to_source=YES|program_change=NONE|solver=NONE|json=0"
          % SOURCE_COMMIT[:12])

    for (prog, _), (rec, _) in PAIRS:
        for optimize in (False, True):
            code, out, _ = run(prog, optimize)
            need(code == 0 and out == rec.read_bytes(), "replay %s optimize=%s" % (prog.name, optimize))
    print("R126_REPLAY|outputs=8|programs=4|modes=normal,optimized|receipt_byte_identical=YES|json=0")

    lines = PAIRS[0][1][0].read_text().splitlines()
    need(len(lines) == 11, "receipt lines")
    need("R126_D1 statement=ONLY_SCHUR_ORTHOGONALITY_IS_USED" in lines[0]
         and "character_gluing_used=NO|cubature_used=NO|design_used=NO" in lines[0], "Lemma D1")
    need("R126_D2 statement=THE_PATCH_INTEGRAL_IS_A_LOOP_COUNT" in lines[1]
         and "holds_for_every_irrep=YES|patches=14" in lines[1], "Lemma D2")
    need("R126_D3 statement=THE_DISK_EXPONENT_IS_THE_AREA_MINUS_ONE_NOT_THE_INTERNAL_LINKS" in lines[2]
         and "2x2:area=4:links=12:internal=4:vertices=1:loops=2:true_exponent=3:stored_exponent=4"
             in lines[2]
         and "3x3:area=9:links=24:internal=12:vertices=4:loops=5:true_exponent=8:stored_exponent=12"
             in lines[2]
         and "3x1:area=3:links=10:internal=2:vertices=0:loops=1:true_exponent=2:stored_exponent=2"
             in lines[2], "Theorem D3")
    need("R126_D4 statement=THE_TWO_AGREE_EXACTLY_ON_STRIPS_WHICH_IS_WHY_IT_SURVIVED" in lines[3]
         and "excess=INTERIOR_VERTICES|interior_vertices=(W-1)(H-1)|strip_excess=0" in lines[3],
         "Corollary D4")
    need("patch=2x2|review=109|area=4|internal_links=4|interior_vertices=1"
         "|stored_exponent=4|true_exponent=3" in lines[4], "the 2x2 patch")
    need("patch=3x3|review=111|area=9|internal_links=12|interior_vertices=4"
         "|stored_exponent=12|true_exponent=8" in lines[5]
         and "stored_is_too_small_by_a_factor_of=d=2:16,d=3:81,d=4:256,d=5:625" in lines[5],
         "the 3x3 patch")
    need("R126_D5 statement=TWO_PUBLISHED_THRESHOLDS_OF_REVIEW_110_THEOREM_Z1_ARE_WITHDRAWN"
         in lines[6]
         and "published_one_step_below=1/10^8|published_two_steps_below=1/10^33" in lines[6]
         and "corrected_one_step_below=1/10^7|corrected_two_steps_below=1/10^32" in lines[6]
         and "the_corrected_leading_term_alone_is=1/73205000|which_already_exceeds=1/10^8" in lines[6]
         and "so_the_published_decade_is_unreachable_not_merely_tight=YES" in lines[6]
         and "each_step_still_strictly_decreases_the_suppression=YES" in lines[6]
         and "what_fails_is_the_constants_not_the_shape=YES" in lines[6], "Theorem D5")
    need("R126_CONTROLS rejected=7/7" in lines[8], "controls")
    need("no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN" in lines[10],
         "endpoint")

    old = (ROOT / "tests" / "review110" / "close110.py").read_text()
    need("raised(2, PATCH[2])" in old, "the original Review 110 still carries the superseded exponent")
    cor = PAIRS[2][1][0].read_text()
    need("after_one_step_below=1/10000000" in cor, "the corrected decade")
    print("R126_THEOREM|proved=LEMMA_D1,LEMMA_D2,THEOREM_D3,COROLLARY_D4,THEOREM_D5"
          "|identity_used=SCHUR_ORTHOGONALITY_ONLY|character_gluing=NOT_USED|cubature=NOT_USED"
          "|corrects=THE_LEADING_BLOCKED_COEFFICIENT_OF_REVIEWS_109_110_AND_111"
          "|withdrawn=THE_TWO_DECADE_CONSTANTS_OF_REVIEW_110_THEOREM_Z1"
          "|every_departure_still_meets_its_requirement=YES|headroom_divided_by=2,2,16"
          "|frozen_receipts_of_109_110_111=NOT_REWRITTEN"
          "|checked_endpoint=17/50_UNCHANGED|advances_the_open_question=NO|json=0")

    rejected = 0
    raw = bytearray(PAIRS[0][1][0].read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != PAIRS[0][1][1]
    rejected += digest(PAIRS[0][0][0].read_bytes() + b" ") != PAIRS[0][0][1]
    changes = (
        ("disk126.py", "    true = e + 1 - l", "    true = e",
         b"ArithmeticError: the true exponent is not the area minus one"),
        ("disk126.py", "NEW_DECADES = (7, 32)", "NEW_DECADES = (6, 32)",
         b"ArithmeticError: the corrected decade is not the one reported"),
        ("disk126.py", "        union(parent, index(fa, pa+1), index(fb, pb))",
         "        union(parent, index(fa, pa+1), index(fb, pb+1))",
         b"ArithmeticError: the loop count is not E - A + 2"),
        ("disk126.py", "OLD_DECADES = (8, 33)", "OLD_DECADES = (9, 33)",
         b"ArithmeticError: the stored run does not meet its own published decade"),
        ("four109c.py", "    dim = raised(n+1, PATCH[0]-1)", "    dim = raised(n+1, PATCH[2])",
         b"ArithmeticError: the minimal surface weight is wrong"),
        ("close110c.py", "    dim = raised(n+1, PATCH[0]-1)", "    dim = raised(n+1, PATCH[2])",
         b"ArithmeticError: the minimal surface weight is wrong"),
        ("sharp111c.py", "    dim = raised(n+1, patch_shape[0]-1)",
         "    dim = raised(n+1, patch_shape[2])",
         b"ArithmeticError: the minimal surface weight is wrong"),
    )
    for name, old_s, new_s, expected in changes:
        source = (BOX / name).read_text()
        need(source.count(old_s) == 1, "mutation site " + name)
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / name
            bad.write_text(source.replace(old_s, new_s))
            code, _, err = run(bad)
            need(code != 0 and expected in err, "mutation " + name + " " + old_s[:30])
            rejected += 1
    need(rejected == 9, "control count")
    print("R126_CONTROLS|mutations=7|tampers=2|rejected=%d|three_restore_the_superseded_exponent"
          "_and_are_rejected_by_the_program_own_frozen_self_test=YES|json=0" % rejected)
    print("R126_SCOPE|no_status_change=YES|YM4-27S=OPEN|YM4-27=OPEN|YM4-Q10=OPEN"
          "|relative_remainder=STILL_OPEN_AS_REVIEW_112_RECORDS"
          "|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
