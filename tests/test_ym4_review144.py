#!/usr/bin/env python3
"""Review 144: over a nearly flat coarse field the full measure of one blocking step has the free energy of the nearly flat fields, for very large beta.

full144.py and own144.py compute the constants of the note: three quadratic inequalities, the links near good blocks, the repair of a field with bad blocks, the Jacobian and the price of one bad block.
Checked with different methods: the inequalities, the kinds of squares, the paths, the links, the Jacobian.  The estimates of the repair are the same formulas written twice; the second reader derived them again.
Here both are run from the sources, compared with the frozen outputs and with each other, and damaged copies are tried: each has to be refused for the right reason, or to move a number away from the other program.
The estimates themselves are proved in the note, not here.

One step only, beta from 9^19, coarse squares with angles up to 3*10^-9.  No decay of correlations.  YM4-27S asks for a floor at the angle 1/30 and stays OPEN.

usage: python3 -I -B tests/test_ym4_review144.py [NUMBER_OF_JOBS]
"""
import hashlib
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATLAS = ROOT / "docs" / "certificate-atlas"
BOX = ROOT / "tests" / "review144"
FILES = (
    ("full144.py", "f0dd5c094f5fdc91447ed67805587bc0b36894f51cb73ee657b848e4891d5a48"),
    ("own144.py", "00c4655dd835dfa3a937e6a87193f1e123efb65d360baec86aaf18034822af6e"),
)
RECEIPTS = (
    ("EXPECTED-YM4-R144-FULL-20270101.hbp", "22e7e1be5cf1caa6d7e0002f63d40205edbe9ccf9a8f2d72d86adb41ece5680f"),
    ("EXPECTED-YM4-R144-OWN-20270101.hbp", "66c0bca883fd4823fa5e93f4f317078f29ca354792e8e4d77aa10d92a17fee32"),
)
LAST = {"full144.py": "PASS", "own144.py": "ACCEPTED"}
ALLOWED = [100] * 9 + [10, 100, 1000]                                 # the densities are bounded with different methods; the exponent has to agree to one part in a thousand
DAMAGES = (  # program, old, new, what it means, words of the refusal; empty: the copy still accepts, but a number leaves the other program
    ("full144.py", "BENT = 2800 ", "BENT = 2300 ", "bad squares from a larger angle", "nearly flat"),
    ("full144.py", "RATE = 35 ", "RATE = 28 ", "weights that fall too fast", "the weights cost less than they save"),
    ("full144.py", "RATE = 35 ", "RATE = 60 ", "weights that fall too slowly for this coupling", "a quarter of the action of one bad square"),
    ("full144.py", "POWER = 19\n", "POWER = 18\n", "smaller coupling constant beta", "the number of the theorem"),
    ("full144.py", "COARSE = 333333333 ", "COARSE = 100000000 ", "coarse field too rough", "a quarter of the action of one bad square"),
    ("full144.py", "F * 100 // 199", "F * 100 // 201", "sum of b^2 below its true value", "sum |b|^2 <= (100/199) sum curl^2 on a block"),
    ("full144.py", "F * 5 // 4", "F * 6 // 5", "weighted sum of b^2 below its true value", "sum n |b|^2 <= (5/4) sum curl^2 on a block"),
    ("full144.py", "F * 27 // 10", "F * 26 // 10", "face inequality below its true value", "sum |x|^2 <= (27/10) sum between + (51/100) sum inside on two blocks"),
    ("full144.py", "(1, 1, -1, -1)", "(1, 1, -1, 1)", "sign in the curl", "sum |b|^2 <= (100/199) sum curl^2 on a block"),
    ("full144.py", "- (F // 20 if", "- (F // 2 if", "lowest eigenvalue of the gradient", "lowest eigenvalue of the gradient"),
    ("full144.py", "24 * (SQ_IN + 8 * A2) + x(both", "0 * (SQ_IN + 8 * A2) + x(both", "curvature of the action left out", ""),
    ("full144.py", "w_cross = 12 * (cc + cf)", "w_cross = 12 * cf", "corner squares left out", ""),
    ("full144.py", "far = exp(2 * r)", "far = U", "weights of neighbours taken as equal", ""),
    ("full144.py", "(408 * (c4 - U) + 78", "(0 * (c4 - U) + 78", "Jacobian of the blocks left out", ""),
    ("full144.py", "exp(r), 54 * SUM1", "exp(r), 486 * SUM1", "more corner squares than there are", "a quarter of the action of one bad square"),
    ("full144.py", "3 * LOG_ETA * U", "0 * LOG_ETA * U", "cost of the smallest eta left out", ""),
    ("full144.py", "DENS = 12 * SUM1 + 8 * SUM1 // 10", "DENS = 0", "change of the densities left out", ""),
    ("full144.py", "x(864 * U, q(11, 2), e0, e0)", "0", "squares that touch a bad block left out", ""),
    ("full144.py", "x(q(55, 100), r, r))  ", "0)  ", "smaller constant at faces that touch a bad block", ""),
    ("own144.py", "ANGLE, COARSE_NUM, COARSE_DEN, STEP, CAP = 2800, 3, 10 ** 9, 35, 1300", "ANGLE, COARSE_NUM, COARSE_DEN, STEP, CAP = 2300, 3, 10 ** 9, 35, 1300", "bad squares from a larger angle", "nearly flat"),
    ("own144.py", "STEP, CAP = 2800, 3, 10 ** 9, 35", "STEP, CAP = 2800, 3, 10 ** 9, 28", "weights that fall too fast", "the weights cost less than they save"),
    ("own144.py", "NINES, PRICE = 10 ** 11, 10 ** 6, 19", "NINES, PRICE = 10 ** 11, 10 ** 6, 18", "smaller coupling constant beta", "the price of a bad block"),
    ("own144.py", "inequality(ONE, 199, 100, 0", "inequality(ONE, 201, 100, 0", "sum of b^2 below its true value", "sum of b^2 on a block"),
    ("own144.py", "inequality(TWO, 100, 51, 270", "inequality(TWO, 100, 51, 260", "face inequality below its true value", "sum of x^2 on a face"),
    ("own144.py", "(1, 1, -1, -1)", "(1, -1, -1, -1)", "sign in the curl", "sum of b^2 on a block"),
    ("own144.py", "net[e] = net.get(e, 0) + s\n", "net[e] = net.get(e, 0) + 1\n", "steps back and forth not cancelled", ""),
    ("own144.py", "halt(near_one == 864", "halt(near_one == 486", "squares that touch a block miscounted", "squares that touch a block"),
    ("own144.py", "mul(fr(6000001, 10 ** 6), flux)", "mul(fr(5000001, 10 ** 6), flux)", "constant of the crossing links", ""),
    ("own144.py", "per_cross = 4 * 3 * (corner + side)", "per_cross = 4 * 3 * side", "corner squares left out", ""),
    ("own144.py", "(408 * count[n] + 78 * faces[n])", "(408 * count[n])", "Jacobian of the faces left out", ""),
    ("own144.py", "out.append(u[n] + 2 * run)", "out.append(u[n] + run)", "blocks counted on one side only", "counts"),
    ("own144.py", "STEP << 40), 40)", "STEP << 40), 39)", "exponential with half the exponent", "squares that touch a bad block"),
    ("own144.py", "3 * LOG_ETA * T", "0 * LOG_ETA * T", "cost of the smallest eta left out", ""),
    ("own144.py", "change = 13 * ALL_B + ALL_F // 10", "change = 0 * ALL_B", "change of the densities left out", ""),
    ("own144.py", "near_bad = near_one * mul(fr(11, 2), zero, zero)", "near_bad = 0 * near_one + 1", "squares that touch a bad block left out", ""),
)


def need(ok, label):
    if not ok:
        raise ValueError(label)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def start(path):
    return subprocess.Popen([sys.executable, "-I", "-B", str(path), str(ROOT)], stdout=subprocess.PIPE, stderr=subprocess.PIPE)


def finish(process):
    out, err = process.communicate(timeout=7200)
    return process.returncode, out, err.decode()


def together(paths, jobs):
    """results of all programs, in order, at most `jobs` at the same time"""
    out, running, waiting = [], [], list(paths)
    while waiting or running:
        while waiting and len(running) < jobs:
            running.append(start(waiting.pop(0)))
        out.append(finish(running.pop(0)))
    return out


def value(t):
    """a printed number d.ddd or d.ddd*10^k, times 10^20"""
    digits, _, power = t.partition("*10^")
    whole, _, part = digits.partition(".")
    need((whole + part).isdigit(), "number " + t)
    if not int(whole + part):
        return 0
    zeros = 20 - len(part) + int(power or "0")
    if zeros < 0:
        return int(whole + part) // int("1" + "0" * -zeros)
    return int(whole + part + "0" * zeros)


def numbers(name, out):
    """links inside and between; share; angle on the way; action of a bad square; action added; of this near bad blocks; largest square; Jacobian; densities; the block itself; exponent"""
    text = out.decode()
    if name == "own144.py":
        got = [value(t.split()[-1]) for t in text.split("\n") if "*10^" in t.split(" ")[-1]]
    else:
        w = [v.strip(",;:()") for v in text.replace("\n", " \n ").split(" ")]

        def after(*key):
            n = len(key)
            return value([w[i + n] for i in range(len(w) - n) if tuple(w[i:i + n]) == key and w[i + n][:1].isdigit()][0])
        got = [after("links", "inside"), after("between"), after("weights", "cost"), after("the", "way"), after("bad", "square", ">="), after("averages", "<="), after("a", "bad", "block"),
               after("field", "<="), after("Jacobian", "<="), after("densities", "<="), after("itself", "<="), after("exponent", "is")]
    need(len(got) == 12, "the common numbers")
    return got


def near(a, b):
    return all(k * abs(s - t) <= max(s, t) for s, t, k in zip(a, b, ALLOWED))


def main():
    jobs = int(sys.argv[1]) if len(sys.argv) > 1 else max(1, (os.cpu_count() or 1))
    for name, sha in FILES:
        need(digest((BOX / name).read_bytes()) == sha, "digest " + name)
    for name, sha in RECEIPTS:
        need(digest((ATLAS / name).read_bytes()) == sha, "digest " + name)
    print("REVIEW144|files=%d|receipts=%d|digests=as_frozen" % (len(FILES), len(RECEIPTS)))
    good = {}
    for (name, _), (receipt, _), (code, out, err) in zip(FILES, RECEIPTS, together([BOX / name for name, _ in FILES], jobs)):
        need(code == 0 and out.decode().split("\n")[-2:] == [LAST[name], ""], name + " refuses: " + err[-200:])
        need(out == (ATLAS / receipt).read_bytes(), "output of " + name)
        good[name] = out
    first, second = numbers("full144.py", good["full144.py"]), numbers("own144.py", good["own144.py"])
    need(near(first, second), "the numbers of the two programs")
    print("REVIEW144|inequalities=3|common_numbers=12|first=PASS|second=ACCEPTED|equal_to_one_part_in=100|densities=10|exponent=1000")
    with tempfile.TemporaryDirectory() as tmp:
        paths = []
        for i, (name, old, new, _, _) in enumerate(DAMAGES):
            text = (BOX / name).read_text()
            need(text.count(old) == 1 and old != new, "damage: " + old)
            paths.append(Path(tmp).joinpath(str(i) + "_" + name))
            paths[-1].write_text(text.replace(old, new))
        refused, changed = 0, 0
        for (name, _, _, what, words), (code, out, err) in zip(DAMAGES, together(paths, jobs)):
            if words:
                need(code != 0 and words in err, "damage accepted or refused for another reason: %s: %s: %s" % (name, what, err[-200:]))
                refused += 1
                continue
            need(code == 0, "this damage was noticed by comparison only: %s: %s" % (name, what))
            seen = not near(numbers(name, out), second if name == "full144.py" else first)
            need(seen, "damage not noticed: %s: %s" % (name, what))
            changed += 1
    print("REVIEW144|damaged_programs=%d|refused=%d|moved_a_number_away_from_the_other_program=%d" % (len(DAMAGES), refused, changed))
    print("REVIEW144_DONE|beta_ge=9^19|coarse_angle_le=3e-9|bad_block=SQUARE_ABOVE_1/2800|price_of_a_bad_block=EXP_MINUS_BETA_OVER_3e7|averages=UP_TO_ETA|steps=ONE|decay=NOT_SHOWN|YM4_27S=OPEN|json=0")


if __name__ == "__main__":
    main()
