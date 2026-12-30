#!/usr/bin/env python3
"""Review 136: replay and exact checks. PROOF CANDIDATE for the homogeneous SU(2) Wilson action, fixed lattice spacing.

Claim: on every periodic cubic slice of even side >= 4 the transfer matrix satisfies lambda_1 <= (95/100) lambda_0 for 93/100 <= beta <= 95/100.
Written proof: docs/certificate-atlas/NOTE-YM4-BOX-R136-20261230.md.

This test, integers only.  It uses the checks of tests/test_ym4_review132.py on the programs of Review 136, and adds:
  1. pins of the programs and the receipt; with --full a replay of the whole cover; the receipt read back;
  2. the constant 30 for four faces and the numbers of cut faces;
  3. Lemma M in tests/ym4_review136_lemma.py: with no averaged link the bounds are the suprema of states.c, class by class; the sets of averaged links are found
     again with an own list of faces; the sums agree with an own Bessel series; for the constant weight every bound is at least the exact mean;
  4. controls: neighbouring links averaged together, a ratio with the wrong index, a missing label set, the suprema in place of the means, the old constant 27,
     the coupling 96/100, a rate that is too good.
usage: test_ym4_review136.py [--full]"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review136"
RECEIPT = ROOT / "docs" / "certificate-atlas" / "EXPECTED-YM4-R136-COVER-20261230.hbp"
PINS = {
    "cover.py": "d656e45e8a2f0385eee4047cc5f62b81ad08e8ab3860454d221ba3633117b287",
    "final.py": "8175d0baff433164633cafb96720592ced4413db2051f846e7b6e57aa3f189ff",
    "graphs.py": "66865e55a6c115f26d66b3713068d6a6a6169b6a9fed1f03d71bfde7670d5024",
    "layer.c": "1aad7f2a94ba41f5727165fdc3d7af6b5871e90bbdda27455ec11819467f7a68",
    "means.py": "135957dcafb91d431efbe2b6c3b76727cb7e37d45e44945f4ee3128435f8d834",
    "overlap.c": "33963a8645c2f61ce6e091cffc03ab5ce3ca8cc3d46f39be1bcc12cdce84812f",
    "params.py": "1379b8322dfe3280d30b1bf3f3ca819075fc19299d9fc687109135c522dde759",
    "rat.py": "127bed2f1676b2a7b17d8b8805519f4308bc0f91e324348cb45cfff7ac4d19e0",
    "rounds.py": "594cf2babb9ef9b086c7c00b96bcbf8d9c8779795b92c5577ef914767c3582c7",
    "sixj.py": "89c3fdf4993ab08519c1fca366e0a5853f60fe8f9146f74c2284dbbb178baf52",
    "square.c": "3f935a00a53899cca08487a7d5c3d63c17da65b5b283f51673b836e25edcc8c4",
    "states.c": "01071b6dfde0d354932553abc879ba8e2ce1466255ddccc066aa6d6eeafc7ae4",
    "sums.py": "07fadd499b8298882b941915ea47560c01835c7cbc756c1b9321cc1a18c9c586",
    "sup2d.py": "86933e729708bcede9c84888fb4154c068a88b1460fe75133b1ec5e78ceefef9",
    "weights.py": "c72011289dca5d8a0237ca1312734af246e787da6dea20999c15f9ff1ca88830",
}
RECEIPT_PIN = "b89c64d2faf3cb535162acb0c3216a7beabd76a76f073ad35e105bfdcbf55a37"
BASE = ROOT / "tests" / "test_ym4_review132.py"
BASE_PIN = "e711ce5f7885afcb918a5ecea913d60892469c760fd2909effd324ea4bcfb0d8"
LEMMA = ROOT / "tests" / "ym4_review136_lemma.py"
LAUNCH = "import runpy, sys; sys.path[:0] = [sys.argv[1]]; sys.argv = sys.argv[2:]; runpy.run_path(sys.argv[0], run_name='__main__')"


def need(ok, label):
    if not ok:
        raise ValueError(label)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(home, args, ok=True, text=None):
    r = subprocess.run([sys.executable, "-I", "-B", "-c", LAUNCH, str(home)]+[str(x) for x in args], input=text, capture_output=True, text=True, check=False)
    need((r.returncode == 0) == ok, "unexpected end of "+str(args[0])+": "+r.stderr[-300:])
    return r.stdout if ok else r.stderr


OLD = """import sys
from pathlib import Path
sys.path[:0] = [%r]
import test_ym4_review132 as b
b.BOX, b.RECEIPT = Path(%r), Path(%r)
work = Path(%r)
b.recoupling(work / 'sixj.bin')
b.weight_tables(work)
print('INSERTION|couplings=5|fields=81|largest_used_part_of_the_allowance=%%d,%%d /1000|PASS' %% tuple(b.insertion()))
"""


def old_checks(work):
    """the checks of Review 132 on the 6j table, the weights and the allowance for insertions, pointed at the programs and the receipt of Review 136"""
    need(digest(BASE) == BASE_PIN, "pin of the test of Review 132")
    r = subprocess.run([sys.executable, "-I", "-B", "-c", OLD % (str(ROOT / "tests"), str(BOX), str(RECEIPT), str(work))], capture_output=True, text=True, check=False)
    need(r.returncode == 0, "checks of Review 132: "+r.stderr[-300:])
    print(r.stdout, end="")


def pins():
    for name, h in PINS.items():
        need(digest(BOX.joinpath(name)) == h, "pin of "+name)
    need({p.name for p in BOX.iterdir() if p.is_file()} == set(PINS), "files of the programs")
    need(digest(RECEIPT) == RECEIPT_PIN, "pin of the receipt")
    same = sum(digest(BOX.joinpath(n)) == digest(ROOT / "tests" / "review132" / n) for n in PINS if (ROOT / "tests" / "review132" / n).exists())
    need(same == 11, "programs shared with Review 132")
    print("PINS|programs=%d|identical_to_review_132=%d|receipt=1|PASS" % (len(PINS), same))


def receipt():
    lines = RECEIPT.read_text().split("\n")
    nodes = [int(x.split("=")[1].split("/")[0]) for x in lines if x.startswith("NODE|")]
    box = [x.split("|") for x in lines if x.startswith("BOX|")]
    gap = [x.split("|") for x in lines if x.startswith("GAP|")]
    need(nodes == [930, 935, 940, 945, 950] and len(box) == len(gap) == 1, "couplings")
    need(box[0][1] == gap[0][1] == "930/1000<=beta<=950/1000" and box[0][3] == "no_gap" and box[0][5] == "limit=425/10000", "range")
    v = box[0][4].split("<=")[1].replace(".", "")
    need(len(v) == 8 and int(v) < 425000, "limit")
    need("lambda1/lambda0<=950/1000 on every cubic slice of side 2n, n>=2" in gap[0][2], "ratio")
    print("RECEIPT|couplings=5|range=[93/100,95/100]|cells=%s|e(2)*10^7<=%d|limit=425/10000|ratio=950/1000|PASS" % (box[0][2].split("=")[1], int(v)))


FACES = """
import sys
sys.path[:0] = [%r]
import params as par
from rat import iv
import final
for k in (930, 950):
    f = iv(1)
    for n in range(1, 10):
        f = f+(n+1)*(n+1)*iv(par.ratios(k, 1000, 9)[n][1])
    print(k, int(f.power(4).below(final.FOUR)), int(f.power(4).below(28)), f.power(4).show(2))
"""


def faces():
    """horizontal and vertical faces of the slice 2^3; final.py uses 96 for four slices and for the change between W^2 and W'^2 (twice 24 faces, squared)"""
    slice_ = [(x, y, z, d) for x in range(2) for y in range(2) for z in range(2) for d in ((0, 1), (1, 2), (0, 2))]
    need(len(slice_) == 24, "faces of a slice")
    text = BOX.joinpath("final.py").read_text()
    need(text.count("(1+x1).power(%d)" % (4*len(slice_))) == 2 and text.count("(1+x1).power(%d)" % (2*len(slice_))) == 1 and text.count("(1+x1).power(") == 3, "exponents")
    need("swap = (1+x1).power(96)" in text and text.count("(swap*means.total(") == 2, "change of the weight")
    need(BOX.joinpath("overlap.c").read_text().count("(I)30<<(2*o)") == 1 and text.count("\nFOUR = 30 ") == 1, "constant 30 in both programs")
    out = subprocess.run([sys.executable, "-I", "-B", "-c", FACES % str(BOX)], capture_output=True, text=True, check=True).stdout.split("\n")
    need([x.split()[:3] for x in out if x] == [["930", "1", "1"], ["950", "1", "0"]], "four faces: "+repr(out))
    print("FACES|slice=24|four_faces_at_95/100_above_28_below_30=1|exponents=96,96,48|PASS")


def damaged(home, old, new):
    """a copy of the programs with one change in means.py"""
    home.mkdir()
    for name in PINS:
        home.joinpath(name).write_bytes(BOX.joinpath(name).read_bytes())
    text = home.joinpath("means.py").read_text(encoding="utf-8")
    need(text.count(old) == 1, "place of the change: "+old)
    home.joinpath("means.py").write_text(text.replace(old, new), encoding="utf-8")
    return home


PLANT = """import sys
sys.path[:0] = [%r]
import cover, final, means
from rat import Q, iv
w = cover.Work(%r, %r)
kind = %r
if kind == 'suprema':
    means.total = lambda *x: iv(10**6)
    up = {k: w.node(k) for k in (945, 950)}
    cover.cover(up, (945, 950), 945, 950, Q(425, 10000))
elif kind == 'four':
    final.FOUR = 27
    w.node(950)
elif kind == 'beta':
    up = {k: w.node(k) for k in (950, 960)}
    cover.cover(up, (950, 960), 950, 960, Q(445, 10000))
print('ACCEPTED')
"""


CHANGES = (
    ("neighbours", "NEAR = [{b for p in FACES if a in p for b in p if b != a} for a in LINKS]", "NEAR = [set() for a in LINKS]", "averaged links"),
    ("index", "ratios(8*b.n, b.d, 2*energy+2)][::2]", "ratios(8*b.n, b.d, 2*energy+2)][1:]", "sums of the means"),
    ("label_set", "combinations_with_replacement(LINKS, rest//2)", "combinations_with_replacement(LINKS[:23], rest//2)", "number of label sets"),
)


def controls(work, states):
    done = []
    for name, old, new, word in CHANGES:
        need(word in run(damaged(work / ("c_"+name), old, new), [LEMMA], False, states), "control "+name+" not refused as expected")
        done.append(name)
    for kind, word in (("suprema", "REJECTED: cell at"), ("four", "four faces above 27"), ("beta", "REJECTED: cell at")):
        r = subprocess.run([sys.executable, "-I", "-B", "-c", PLANT % (str(BOX), str(BOX), str(work / ("p_"+kind)), kind)], capture_output=True, text=True, check=False)
        need(r.returncode != 0 and word in r.stderr and "ACCEPTED" not in r.stdout, "control "+kind+" not refused: "+r.stderr[-300:])
        done.append(kind)
    need("97" == run(BOX, [BOX / "rounds.py", 425, 950]).strip(), "rounds")
    need("REJECTED" in run(BOX, [BOX / "rounds.py", 425, 900], False), "rate")
    done.append("rate")
    print("REJECTED|%s|%d/%d|PASS" % (",".join(done), len(done), len(done)))


def main():
    pins()
    receipt()
    faces()
    with tempfile.TemporaryDirectory() as d:
        work = Path(d)
        if "--full" in sys.argv:
            need(run(BOX, [BOX / "cover.py", BOX, work / "full"]).encode() == RECEIPT.read_bytes(), "replay of the cover")
            print("REPLAY|cover.py|5 couplings and all cells|byte-identical|PASS")
        code = "import sys; sys.path[:0] = [%r]; import cover; cover.Work(%r, %r)" % (str(BOX), str(BOX), str(work / "w"))
        r = subprocess.run([sys.executable, "-I", "-B", "-c", code], capture_output=True, text=True, check=False)
        need(r.returncode == 0, "build: "+r.stderr[-300:])
        old_checks(work / "w")
        states = "".join(subprocess.run([str(work / "w" / "states"), str(e)], capture_output=True, text=True, check=True).stdout for e in (4, 6, 8, 10, 12))
        print(run(BOX, [LEMMA], True, states), end="")
        controls(work, states)
    print("STATUS|class=PROOF_CANDIDATE|YM4-27S=OPEN|YM4-Q10=OPEN|external_review=NONE")


if __name__ == "__main__":
    main()
