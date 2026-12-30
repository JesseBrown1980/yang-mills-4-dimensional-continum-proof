#!/usr/bin/env python3
"""Review 137: replay of the constants behind the window inequality at every small field and the radius 1/1100.

radius137.py computes every constant of the note from the lattice; own137.py computes them again without shared code and with
other linear algebra.  The inputs from the certificate of Review 134 (charge, surplus, bound of the multiplier) are compared
here with its receipt and its program.  The estimates themselves are proved in the note, not here.

YM4-27S asks for a floor at the angle 1/30 and stays OPEN.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATLAS = ROOT / "docs" / "certificate-atlas"
BOX = ROOT / "tests" / "review137"
PAIRS = (
    ("radius137.py", "0d26750d40a727675ee27e1ae9eb332da205079aa7914359a56298b568f7abce", "EXPECTED-YM4-R137-RADIUS-20261230.hbp", "1f0be49afa50ae27ebec9c7708b56ea0090b7e4cdcf5b287e77c6c0f72f2810c"),
    ("own137.py", "4a5cd9b7c87d4e0bcdb74efaf1d791911ba503feb506a4293fe6cdb4b997de5f", "EXPECTED-YM4-R137-OWN-20261230.hbp", "cbf44273267785c0f624bd582eab767729151f2776f6dc8934ec2da7aa734deb"),
)
# the certificate of Review 134, which this review uses at fields that are not stationary
BASE = (
    ("tests/review134/window134.py", "46c62c1c95a985ba39d36fc684dea5b75efeb14f224f0891ac6a4a0351d2c284"),
    ("tests/review134/table134.txt", "634385014a3c19afab517ac30933b58c67938184c13ab387cb3a4ca267baf716"),
    ("docs/certificate-atlas/EXPECTED-YM4-R134-WINDOW-20261230.hbp", "8bafd33f7ca0eb2d87d54c42cb7ea3be3d423638e5605de985bf2a719d3ec490"),
)
# Each change makes a bound, a count or a claim wrong.  It has to be refused, or the output has to differ from the receipt.
MUTATIONS = (
    ("radius137.py", "(2 * f - 1) + 1)", "(1 * f - 1) + 1)", "one frame mean forgotten"),
    ("radius137.py", "CHANGE = 4 * ((TOPS + SIDES) * D", "CHANGE = 4 * (TOPS * D", "squares with two crossing links: one sum forgotten"),
    ("radius137.py", "LEMMA = SINGLE * d + SIDES * d * D", "LEMMA = SINGLE * d + TOPS2 * d * D", "bound of the multiplier"),
    ("radius137.py", "DMU = (4 * SINGLE + CHANGE", "DMU = (CHANGE", "squares with one crossing link forgotten"),
    ("radius137.py", "* Q(f - 1, 2) for f in FAR]", "* Q(f - 1, 4) for f in FAR]", "frame error halved"),
    ("radius137.py", "for p in (v, move(v, a)) if p != ORIGIN] for v, a in LINKS]", "for p in (v, move(v, a))[:1] if p != ORIGIN] for v, a in LINKS]", "one end of each link"),
    ("radius137.py", "abs(green(i, v) - green(i, move(v, a)))", "abs(green(i, v) + green(i, move(v, a)))", "sign in K"),
    ("radius137.py", "return -((-s.p * unit) // s.q)", "return (s.p * unit) // s.q", "rounded down"),
    ("radius137.py", "FIRST = [(2 * (S_IN + g) * X)", "FIRST = [(2 * g * X)", "loss of first order forgotten"),
    ("radius137.py", "c = (3 * GRAD[l] * X * X).up()", "c = 0", "loss of second order forgotten"),
    ("radius137.py", "GRAD_CR = (24 + MU_U * NC + DMU * MC) * X * ONE", "GRAD_CR = Q(0)", "gradient on crossing links"),
    ("radius137.py", "NB = [sum((N_.get(in_window(l, a, s), Q(0)) for a, s in FACES)", "NB = [sum((N_.get(in_window(l, a, s), Q(0)) for a, s in FACES[:4])", "half of the faces"),
    ("radius137.py", "MB = [sum((M_.get(in_window(l, a, s), Q(0)) for a, s in FACES)", "MB = [sum((M_.get(in_window(l, a, s), Q(0)) for a, s in FACES[:4])", "half of the faces"),
    ("radius137.py", "X, Z = Q(1, 1000), Q(1, 1100)", "X, Z = Q(1, 1000), Q(1, 1050)", "radius 1/1050"),
    ("radius137.py", "X, Z = Q(1, 1000), Q(1, 1100)", "X, Z = Q(1, 850), Q(1, 950)", "distance 1/850"),
    ("radius137.py", "BACK = Q(1, 43)", "BACK = Q(1, 41)", "background angle 1/41"),
    ("radius137.py", "+ 8 * Q(1, 400)", "+ 1 * Q(1, 400)", "one window for an internal link"),
    ("radius137.py", "word[-1] == (e, -s)", "word[-1] == (e, s)", "retraced links"),
    ("radius137.py", "LIFT = Z + (LEN2 * X * Z)", "LIFT = Z + (LEN1 * X * Z)", "mean length for mean square"),
    ("radius137.py", "4 * BLOCK_INV * BLOCK_INV", "2 * BLOCK_INV * BLOCK_INV", "one end of a link in the block determinant"),
    ("radius137.py", "D_MEAN = (3 * TOPN", "D_MEAN = (0 * TOPN", "length of the mean forgotten"),
    ("radius137.py", "(18 * X * KP[i][p]).up(1)", "0", "injectivity without the change of the frame"),
    ("own137.py", "turn = [2 * share(", "turn = [1 * share(", "frame of a link halved"),
    ("own137.py", "extra = 4 * (198 * big + 54 * delta)", "extra = 4 * (99 * big + 54 * delta)", "squares with two crossing links"),
    ("own137.py", "inside_low = 12769 * FINE // 1080000 + 8 * (FINE // 400)", "inside_low = 12769 * FINE // 1080000 + 1 * (FINE // 400)", "one window for an internal link"),
    ("own137.py", "radius_all, radius = fixed(1, 1000), fixed(1, 1100)", "radius_all, radius = fixed(1, 1000), fixed(1, 1050)", "radius 1/1050"),
    ("own137.py", "mean = 3 * share(", "mean = 0 * share(", "length of the mean forgotten"),
    ("own137.py", "row += abs(", "row += 2 * unit * unit + abs(", "remainder of the factor"),
)


def need(ok, label):
    if not ok:
        raise ValueError(label)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(script, optimize=False):
    out = subprocess.run([sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)], capture_output=True, timeout=3600)
    return out.returncode, out.stdout


def certificate():
    """charge, surplus and multiplier bound of Review 134, as its receipt and its program state them"""
    for path, want in BASE:
        need(digest(ROOT / path) == want, "pin " + path)
    receipt = (ROOT / BASE[2][0]).read_text(encoding="utf-8")
    need("WINDOW positive with surplus 250000000/100000000000 on every link of every window" in receipt and 400 * 250000000 == 100000000000, "surplus 1/400")
    need("PASS angle 1/36, reference share 1/8, return charge 12769/1080000," in receipt, "reference share and charge")
    source = (ROOT / BASE[0][0]).read_text(encoding="utf-8")
    need(source.count("s.mu = times(rat(54 * INV + 72, INV * INV), inverse(plus(rat(1), rat(-7225, 72 * INV * INV))))") == 1, "bound of the multiplier in the certificate")
    need(source.count("put(i, s.m, 1, 8)") == 1, "charge shared by eight windows")
    first = (BOX / PAIRS[0][0]).read_text(encoding="utf-8")
    for line in ("MU_CERT = (54 * d + 72 * d * d).over(1 - Q(7225, 72) * d * d)", "S_IN = Q(12769, 1080000) + 8 * Q(1, 400)", "S_CR = Q(1, 400)"):
        need(first.count(line) == 1, "input " + line)
    print("R137_CERTIFICATE|of=REVIEW_134|angle=1/36|reference_share=1/8|charge=12769/1080000|surplus=1/400|multiplier_bound=(54d+72dd)/(1-7225dd/72)|same_inputs=YES|json=0", flush=True)


def main():
    need(sys.argv[1:] == [], "no arguments")
    for prog, pw, rec, rw in PAIRS:
        need(digest(BOX / prog) == pw, "pin " + prog)
        need(digest(ATLAS / rec) == rw, "pin " + rec)
    print("R137_PINS|programs=2|receipts=2|json=0", flush=True)
    certificate()
    receipts = {}
    for prog, _, rec, _ in PAIRS:
        receipts[prog] = (ATLAS / rec).read_bytes()
        for optimize in (False, True):
            code, out = run(BOX / prog, optimize)
            need(code == 0 and out == receipts[prog], "replay %s %s" % (prog, optimize))
    print("R137_REPLAY|outputs=4|programs=2|shared_code=NONE|receipt_byte_identical=YES|json=0", flush=True)
    refused = other = 0
    for name, old, new, label in MUTATIONS:
        source = (BOX / name).read_text(encoding="utf-8")
        need(source.count(old) == 1, "mutation site " + name + " " + old)
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "bad.py"
            bad.write_text(source.replace(old, new), encoding="utf-8")
            code, out = run(bad)
        need(code != 0 or out != receipts[name], "not noticed: " + label)
        refused += code != 0
        other += code == 0
    need(refused + other == 28 and refused >= 8, "control count")
    print("R137_CONTROLS|mutations=%d|refused=%d|output_differs=%d|unnoticed=0|json=0" % (refused + other, refused, other))
    print("R137_THEOREMS|T1=WINDOW_INEQUALITY_AT_EVERY_FIELD_ANGLES_LE_1/36_STATIONARY_OR_NOT|T2=STRICT_CONVEXITY_RADIUS_1/1100_BACKGROUND_LE_1/43|floors=1/100,1/1000|T3=DENSITY_239,LOG_CONCAVE_FROM_BETA_1000000"
          "|evidence=WRITTEN_PROOF_WITH_INTEGER_CERTIFICATE_OF_R134|second_reader=A_SECOND_AI_AGENT_OF_THE_SAME_KIND_20261230_REPAIRS_CARRIED_OUT|human_review=NONE|external_review=NONE|json=0")
    print("R137_SCOPE|no_status_change=YES|node=YM4-SMALL-FIELDS-R137|YM4-27S=OPEN_AT_1/30|YM4-27=OPEN|YM4-Q10=OPEN|fields_outside_the_radius=NOT_TREATED|coupling_9^7=NOT_REACHED"
          "|checked_range_in_beta=UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
