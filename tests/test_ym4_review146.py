#!/usr/bin/env python3
"""Review 146: given the block averages, over a nearly flat coarse field and for beta from 9^22, correlations of the full measure of one blocking step decay exponentially, down to an extremely small level.

decay146.py and own146.py compute the constants of the note: the price of a bad block (with the two programs of Review 144 and other constants), the cut of the repair, the curvature with weights on the set K, the densities and the numbers of the theorem.
Computed with different methods: the kinds of squares, the paths, sinh, the cut, the price of a bad block.  The curvature is the same formula in both; the second reader derived it again.
Here both are run from the sources, compared with the frozen outputs and with each other, and damaged copies are tried: each has to be refused for the right reason, or to move a number away from the other program.
The estimates themselves are proved in the note, not here.

One step only, beta from 9^22, coarse squares with angles up to 10^-10.  The bound does not go to zero.  YM4-27S asks for a floor at the angle 1/30 and stays OPEN.

usage: python3 -I -B tests/test_ym4_review146.py [NUMBER_OF_JOBS]
"""
import hashlib
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATLAS = ROOT / "docs" / "certificate-atlas"
BOX = ROOT / "tests" / "review146"
FILES = (
    ("decay146.py", "82fdf3f814340d3a3de4aad77940b336b776ba1097dff29f1db6bcbcd43f7aa5"),
    ("own146.py", "548455676f2a54838228ea6e304cc16508579640f9b904d809c8a031ab1b1977"),
)
RECEIPTS = (
    ("EXPECTED-YM4-R146-DECAY-20270102.hbp", "349e929d3f76e5f271fa4b22545b301ed588c107b488ddb93036ae8c6f953617"),
    ("EXPECTED-YM4-R146-OWN-20270102.hbp", "d8e42a6ee476e552a658432359f8fec3f06299126f4edf3f20e2d8d9ea55b5c1"),
)
LAST = {"decay146.py": "PASS", "own146.py": "ACCEPTED"}
COMMON = 18                                                           # numbers that both programs print
DAMAGES = (  # program, old, new, what it means, words of the refusal; empty: the copy still accepts, but a number leaves the other program
    ("decay146.py", "BENT = 10 ** 5 ", "BENT = 5 * 10 ** 4 ", "bad squares from a larger angle", "the shift"),
    ("decay146.py", "RATE = 25 ", "RATE = 20 ", "decay in 20 blocks", "the weights cost less than they save"),
    ("decay146.py", "POWER = 22\n", "POWER = 21\n", "smaller coupling constant beta", "the number of the theorem"),
    ("decay146.py", "COARSE = 10 ** 10 ", "COARSE = 3 * 10 ** 9 ", "coarse field too rough", "a quarter of the action of one bad square"),
    ("decay146.py", "CUT = 1500 ", "CUT = 900 ", "the repair cut too early", "the cut costs less than a millionth of a bad square"),
    ("decay146.py", "WALL_IN, WALL_CROSS = (16, 10 ** 6), (63, 10 ** 6)", "WALL_IN, WALL_CROSS = (16, 10 ** 6), (59, 10 ** 6)", "K smaller than the good fields", "good blocks lie in K"),
    ("decay146.py", "TIMES = 300 ", "TIMES = 200 ", "upper bound of the curvature too small", "ratio of the curvatures"),
    ("decay146.py", "c = 12 * (four_k + four_f)", "c = 12 * four_f", "corner squares left out", ""),
    ("decay146.py", "push = x(54 * bend_k + 108 * bend_f,", "push = x(0 * bend_k + 0 * bend_f,", "force on the shifts left out", ""),
    ("decay146.py", "sh_c = x(grow - low(mu), grow - low(mu)) // 2 + 1", "sh_c = x(grow - T, grow - T) // 2 + 1", "weights at a corner too small", ""),
    ("decay146.py", "th_s, th_f, th_k = 4 * li, 2 * li + 2 * bc, 4 * bc + dC", "th_s, th_f, th_k = 4 * li, 4 * li, 4 * li", "angles on K too small", ""),
    ("own146.py", "BAD, ROUGH, SMEAR, NINES, LENGTH, PRICE, STOP = 10 ** 5,", "BAD, ROUGH, SMEAR, NINES, LENGTH, PRICE, STOP = 5 * 10 ** 4,", "bad squares from a larger angle", "good blocks are not in K"),
    ("own146.py", "10 ** 12, 22, 25, 3", "10 ** 12, 22, 20, 3", "decay in 20 blocks", "own144.py: REFUSED: the weights cost less than they save"),
    ("own146.py", "10 ** 12, 22, 25, 3", "10 ** 12, 21, 25, 3", "smaller coupling constant beta", "own144.py: REFUSED: the price of a bad block"),
    ("own146.py", "3 * 10 ** 10, 1500", "3 * 10 ** 10, 900", "the repair cut too early", "cut"),
    ("own146.py", "inner, outer = fr(16, 10 ** 6), fr(63, 10 ** 6)", "inner, outer = fr(15, 10 ** 6), fr(63, 10 ** 6)", "K smaller than the good fields", "good blocks are not in K"),
    ("own146.py", "term = mul(term, 2 * s, 2 * s)", "term = mul(term, s, s)", "sinh of half the angle", ""),
    ("own146.py", "push = mul(54 * bend[4] + 108 * bend[2],", "push = mul(54 * bend[2],", "force on the shifts too small", ""),
    ("own146.py", "out.append(len(corners))", "out.append(min(2, len(corners)))", "corner squares taken for face squares", "links"),
    ("decay146.py", "shell = 486 * sum(", "shell = 0 * sum(", "squares at the cut not counted", ""),
    ("own146.py", "near = sum(count[STOP - 1:STOP + 3]) * 486", "near = 0", "squares at the cut not counted", ""),
    ("decay146.py", "216 * x(li, li) + 108 * x(lc, lc)", "216 * x(li, li) + 27 * x(lc, lc)", "one face for a frozen block", ""),
    ("own146.py", "216 * mul(inner, inner) + 108 * mul(outer, outer)", "216 * mul(inner, inner) + 27 * mul(outer, outer)", "one face for a frozen block", ""),
    ("decay146.py", "NEAR = (4 * CUT + 1) ** 4 ", "NEAR = 1 ", "clusters not counted", ""),
    ("decay146.py", "split = x(27 * 101 * T,", "split = x(0 * T,", "directions v left out", ""),
    ("own146.py", "moved = 27 * 101 *", "moved = 101 *", "one link instead of 27", ""),
    ("decay146.py", "turned = x(99 * 9 * T, bc, bc)", "turned = x(0 * T, bc, bc)", "turning left out", ""),
    ("decay146.py", "print(\"K: internal links <= %s, x <= %s, v <= %s; turn along a path <= %s;", "K0 //= 2\nprint(\"K: internal links <= %s, x <= %s, v <= %s; turn along a path <= %s;", "shorter paths", ""),
    ("own146.py", "+ 8 * mul(c, Q_INSIDE)", "+ 1 * mul(c, Q_INSIDE)", "one face for each block", ""),
    ("decay146.py", "SPEED, BENDING = 25, 700", "SPEED, BENDING = 25, 600", "second derivative of the shift too small", "the shift moves too fast"),
    ("own146.py", "halt(45 ** 2 > 20 * 100,", "halt(44 ** 2 > 20 * 100,", "inverse of the gradient too small", "inverse of the anchored gradient"),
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
    """a printed number d.ddd or d.ddd*10^k, times 10^12"""
    digits, _, power = t.partition("*10^")
    whole, _, part = digits.partition(".")
    need((whole + part).isdigit(), "number " + t)
    zeros = 12 - len(part) + int(power or "0")
    if zeros < 0:
        return int(whole + part) // int("1" + "0" * -zeros)
    return int(whole + part + "0" * zeros)


def numbers(name, out):
    """turn along a path; links near good blocks (2); lost by bending (2) and weights (2); left (2); turning (2); floor; upper bound; exponent; squares at the cut; blocks that a cluster can reach at once; directions v; one frozen block"""
    lines = out.decode().split("\n")

    def dotted(*keys):
        line = [t for t in lines if t.startswith(keys)][0]
        return [value(v) for v in line.replace(",", " ").replace(";", " ").split() if "." in v and v[:1].isdigit()]

    def whole(key):
        line = [t for t in lines if t.startswith(key)][0]
        return [int(v) for v in line.replace("*", " ").replace(")", " ").split() if v.isdigit()]
    first = name == "decay146.py"
    links = dotted("K: internal", "links near good blocks")
    links = links[3:4] + links[-2:] if first else links[-1:] + links[:2]
    got = links + dotted("curvature:", "lost:")[:8] + dotted("floor")[:1] + dotted("upper bound")[:1] + dotted("exponent of a bad block")[:1]
    got += [whole("the cut at distance")[0], max(whole("the cut at distance"))] if first else [whole("cut:")[0], max(whole("blocks within"))]
    got += dotted("directions v")[:1] + dotted("one frozen", "frozen")[:1]
    need(len(got) == COMMON, "the common numbers")
    return got


def near(a, b):
    """equal to three parts in a hundred"""
    return all(100 * abs(s - t) <= 3 * max(s, t) for s, t in zip(a, b))


def main():
    jobs = int(sys.argv[1]) if len(sys.argv) > 1 else max(1, (os.cpu_count() or 1))
    for name, sha in FILES:
        need(digest((BOX / name).read_bytes()) == sha, "digest " + name)
    for name, sha in RECEIPTS:
        need(digest((ATLAS / name).read_bytes()) == sha, "digest " + name)
    print("REVIEW146|files=%d|receipts=%d|digests=as_frozen" % (len(FILES), len(RECEIPTS)))
    good = {}
    for (name, _), (receipt, _), (code, out, err) in zip(FILES, RECEIPTS, together([BOX / name for name, _ in FILES], jobs)):
        need(code == 0 and out.decode().split("\n")[-2:] == [LAST[name], ""], name + " refuses: " + err[-200:])
        need(out == (ATLAS / receipt).read_bytes(), "output of " + name)
        good[name] = out
    first, second = numbers("decay146.py", good["decay146.py"]), numbers("own146.py", good["own146.py"])
    need(near(first, second), "the numbers of the two programs")
    print("REVIEW146|common_numbers=%d|first=PASS|second=ACCEPTED|equal_to=3/100" % COMMON)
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
            seen = not near(numbers(name, out), second if name == "decay146.py" else first)
            need(seen, "damage not noticed: %s: %s" % (name, what))
            changed += 1
    print("REVIEW146|damaged_programs=%d|refused=%d|moved_a_number_away_from_the_other_program=%d" % (len(DAMAGES), refused, changed))
    print("REVIEW146_DONE|beta_ge=9^22|coarse_angle_le=1e-10|bad_block=SQUARE_ABOVE_1e-5|bad_block_probability=2_EXP_MINUS_BETA_OVER_3e10|decay_length_blocks=25|says_something_from_about=1100_blocks|floor=EXP_MINUS_BETA_OVER_6e10|decay_to_zero=NOT_SHOWN|steps=ONE|YM4_27S=OPEN|json=0")


if __name__ == "__main__":
    main()
