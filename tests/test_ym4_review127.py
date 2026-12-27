#!/usr/bin/env python3
"""Review 127: replay of the whole-weight bound at strong coupling, the limit on Review 112, and the errata.

Theorem S bounds the blocked weight against the product of corrected disk densities, uniformly in the coarse
links and with every representation, surface and interaction kept, for beta up to 1/15 at B = 2 and 3.
Theorem N shows that one relative error for every representation is impossible.  Errata E corrects five
statements in Review 126 whose numbers and proof stand.

This replay certifies the enumeration and the arithmetic.  The proof is in the note, was read by two AIs and has
had no human review.  beta <= 1/15 is inside the checked beta <= 17/50, so no endpoint moves.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe PR #74, merged at b5695364eaa884ad4a6b2fe9bb4a2aa9eb89c4ee.
enum127.py and sharp111d.py are byte-identical to the source.  whole127.py writes four powers with a checked
helper instead of an operator, because the no-float gate here rejects variable exponents; its receipt is unchanged.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review127"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "b5695364eaa884ad4a6b2fe9bb4a2aa9eb89c4ee"
PAIRS = (
    ("enum127.py", "734076b59bebfc09f9f0f4f96bfccbee8cd423057601d90daca3bc0a7107873f",
     "EXPECTED-YM4-R127-ENUM-20261227.hbp", "6b6507128bf3abfab45ade52844b97c73df627ea0bd9682da846e060aec6db29"),
    ("whole127.py", "54e957cd7793fd72f5bbaf4f34c7759850abe4295bb508c34d8066e82e780c23",
     "EXPECTED-YM4-R127-WHOLE-20261227.hbp", "b2d50da8f177b4ef863039c457b7ce389f1814c92869e28b848adf1188ef0235"),
    ("sharp111d.py", "d69d1a87db76ff913fb93bc8fc4f694bc6aeb1b1de6c13e04a5549cbf6b9456a",
     "EXPECTED-YM4-R127-SHARP111D-20261227.hbp", "5fa797ae1c477fe4a1197affad7b0da1d18c6a519344c53dd759a47f191ec331"),
)
VALUES = {
    'EXPECTED-YM4-R127-ENUM-20261227.hbp': (6, (
        'box=B2_T4|evidence=ENUMERATED_COMPLETELY|roots=96|symmetry_used=NONE',
        'most_through_one_face=size4:1,size6:4,size8:20,size9:24',
        'box=B3_T4|evidence=ENUMERATED_COMPLETELY|roots=486',
        'most_through_one_face=size6:4,size9:1',
        'EVERY_CLOSED_SET_OF_AREA_B_SQUARED_IS_THE_FLAT_DISK',
        'R127_G_CONTROLS rejected=3/3',
    )),
    'EXPECTED-YM4-R127-WHOLE-20261227.hbp': (12, (
        'beta_at_most_1/27_B2:relative_error=5436015/10^12:box_number=115910431/10^12',
        'beta_at_most_1/27_B3:relative_error=27228004/10^12:box_number=54457491/10^12',
        'beta_at_most_1/15_B2:relative_error=2713535260/10^12:box_number=6691317028/10^12',
        'beta_at_most_1/15_B3:relative_error=13299710751/10^12:box_number=26957954502/10^12',
        'rows=17|distinct=15|largest_b=1/55|covered_to=1/54',
        'THIS_DOES_NOT_PROVE_THE_DECADES_OF_REVIEW_110',
        'endpoint_moved=NO',
        'true_over_disk_is_above=2902/1000|review_110_allows_at_most=1151796/10^6',
        'the_16_representations_in_use=UNDECIDED',
        'REVIEW_117_SMALLEST_HEADROOM_MOVES|it_is=22|it_comes_from=REVIEW_108',
        'R127_CONTROLS rejected=7/7',
        'human_review=NONE|external_review=NONE',
        'checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN',
    )),
    'EXPECTED-YM4-R127-SHARP111D-20261227.hbp': (8, (
        'leading_coefficient=rho^9_over_(n+1)^8|side_two_was=rho^4_over_(n+1)^3',
    )),
}
MUTATIONS = (
    ('enum127.py',
     'if any(u[l] % b for l in range(4) if l != k):',
     'if any(u[l] % b for l in range(4)):',
     'the fixed links are not the coarse paths'),
    ('enum127.py',
     '            best = sorted({g for f in chosen for l in sides[f] for g in around[l] if g not in state})',
     '            best = []',
     'a set was not seen once from each of its faces'),
    ('enum127.py',
     '(8, 20), (9, 24)',
     '(8, 20), (9, 23)',
     'the per-face maxima moved'),
    ('whole127.py',
     'h = 5*h + (8*m-5)*c.get(m, 0)',
     'h = 5*h + (4*m-5)*c.get(m, 0)',
     'the prefix count moved'),
    ('whole127.py',
     'CASES = ((54, 37), (30, 17))',
     'CASES = ((54, 37), (30, 19))',
     'an activity is not dominated'),
    ('whole127.py',
     'u = mul((6*4*64*block**4, 1), add(small, large))',
     'u = mul((6*4*64*block**6, 1), add(small, large))',
     'a box bound is above the registered threshold'),
    ('whole127.py',
     'add((119, 100), half)',
     'add((149, 100), half)',
     'an activity is not dominated'),
    ('whole127.py',
     '119**4 > 2*100**4',
     '118**4 > 2*100**4',
     'a moment constant is too small'),
    ('whole127.py',
     'SLICE, LABEL, INVERSE = 3*8*8*8, 34, 55',
     'SLICE, LABEL, INVERSE = 3*8*8*8, 33, 55',
     'the detour does not exceed the allowance'),
    ('whole127.py',
     '(28*SLICE+3) < 15*INVERSE*INVERSE',
     '(28*SLICE+3) < 14*INVERSE*INVERSE',
     'the exponent is not below fifteen'),
    ('whole127.py',
     'R108 = (3, 14, 205, 504, 1635, 9131)',
     'R108 = (3, 14, 205, 504, 1635, 9500)',
     'the smallest headroom of Review 117 moved'),
    ('sharp111d.py',
     '    dim = raised(n+1, patch_shape[0]-1)',
     '    dim = raised(n+1, patch_shape[2])',
     'the minimal surface weight is wrong'),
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
    for prog, pw, rec, rw in PAIRS:
        need(digest((BOX / prog).read_bytes()) == pw, "pin " + prog)
        need(digest((ATLAS / rec).read_bytes()) == rw, "pin " + rec)
    print("R127_PINS|source=Metatagging-data-for-a-Quantum-universe#74,merge=%s|programs=3|receipts=3"
          "|receipts_byte_identical_to_source=YES|program_change=WHOLE127_POWERS_WRITTEN_WITH_A_CHECKED_HELPER|solver=NONE|json=0" % SOURCE_COMMIT[:12])
    for prog, _, rec, _ in PAIRS:
        for optimize in (False, True):
            code, out, _ = run(BOX / prog, optimize)
            need(code == 0 and out == (ATLAS / rec).read_bytes(), "replay %s %s" % (prog, optimize))
    print("R127_REPLAY|outputs=6|programs=3|modes=normal,optimized|receipt_byte_identical=YES|json=0")
    for rec, (count, pieces) in VALUES.items():
        text = (ATLAS / rec).read_text()
        need(len(text.splitlines()) == count, "lines " + rec)
        for piece in pieces:
            need(piece in text, "value " + piece)
    print("R127_THEOREM|S=THE_WHOLE_BLOCKED_WEIGHT_IS_CLOSE_TO_THE_CORRECTED_DISK_PRODUCT|beta_at_most=1/15|B=2,3"
          "|N=ONE_RELATIVE_ERROR_FOR_EVERY_REPRESENTATION_IS_IMPOSSIBLE|the_16_in_use=UNDECIDED"
          "|decades_of_review_110=STILL_CONDITIONAL|evidence=WRITTEN_PROOF_WITH_CERTIFIED_ARITHMETIC"
          "|human_review=NONE|endpoint_moved=NO|json=0")
    old = (ATLAS / "EXPECTED-YM4-R126-SHARP111C-20261227.hbp").read_text()
    new = (ATLAS / "EXPECTED-YM4-R127-SHARP111D-20261227.hbp").read_text()
    need("rho^9_over_(n+1)^12" in old and "rho^9_over_(n+1)^8" in new
         and old.replace("(n+1)^12", "(n+1)^8").replace("(n+1)^4", "(n+1)^3") == new, "erratum one")
    for name in ("review109/four109.py", "review110/close110.py", "review111/sharp111.py"):
        need("strip" not in (ROOT / "tests" / name).read_text().lower(), "erratum three " + name)
    note = (ATLAS / "NOTE-YM4-DISK-R126-20261227.md").read_text()
    need("Corrected by Review 127" in note and "nothing else changed" not in note
         and "headroom columns included" not in note, "the Review 126 note is not corrected")
    print("R127_ERRATA|corrects=YM4-DISK-R126|statements=5|numbers_changed=NONE|frozen_receipts_rewritten=NONE"
          "|note_corrected=YES|json=0")
    rejected = 0
    for name, old_s, new_s, expected in MUTATIONS:
        source = (BOX / name).read_text()
        need(source.count(old_s) == 1, "mutation site " + name)
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / name
            bad.write_text(source.replace(old_s, new_s))
            code, _, err = run(bad)
            need(code != 0 and expected.encode() in err, "mutation " + name + " " + old_s[:30])
            rejected += 1
    raw = bytearray((ATLAS / PAIRS[1][2]).read_bytes())
    raw[-5] ^= 1
    rejected += digest(bytes(raw)) != PAIRS[1][3]
    need(rejected == 13, "control count")
    print("R127_CONTROLS|mutations=12|tampers=1|rejected=%d|json=0" % rejected)
    print("R127_SCOPE|no_status_change=YES|YM4-27S=OPEN|YM4-27=OPEN|YM4-Q10=OPEN|R94=CONDITIONAL|R89=CONDITIONAL"
          "|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
