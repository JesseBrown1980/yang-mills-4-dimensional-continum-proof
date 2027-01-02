#!/usr/bin/env python3
"""Review 147: given the block averages, over a nearly flat coarse field and for beta from 9^23, correlations of the full measure of one blocking step decay exponentially at every distance, and two far coarse links are coupled only exponentially weakly in the blocked action.

gas147.py and own147.py compute the constants of the note: the curvature on the set K with weights (with the programs of Review 146 and other constants), the price of a defect block (with the programs of Review 144), the cut of the repair, the interaction of two clusters, the inequalities for the gas of clusters, and the numbers of the blocked action.
Here both are run from the sources, compared with the frozen outputs and with each other, and damaged copies are tried: each has to be refused for the right reason, or to move a number away from the other program.
This checks arithmetic.  The inequalities themselves are proved in the note, not here: both programs also passed when section 6 had a wrong proof.

One step only, beta from 9^23, coarse squares with angles up to 4*10^-11 everywhere.  Not the mass gap.  YM4-27S asks for a floor at the angle 1/30 and stays OPEN.

usage: python3 -I -B tests/test_ym4_review147.py [NUMBER_OF_JOBS]
"""
import hashlib
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATLAS = ROOT / "docs" / "certificate-atlas"
BOX = ROOT / "tests" / "review147"
FILES = (
    ("gas147.py", "84ed59635978b827ad6f3061b2e53458a862e14b7bf2f04ab86e90e7a4b2262e"),
    ("own147.py", "bd61ec341748ca71de9b6694352312eb9fc529b2bd508971a3cb54ccd8d2289f"),
)
RECEIPTS = (
    ("EXPECTED-YM4-R147-GAS-20270102.hbp", "288f0ed05e31e31a6781d780192d572c8548bd097d1b6ce91ade96db5e15472d"),
    ("EXPECTED-YM4-R147-OWN-20270102.hbp", "dabe7af0391e37ed7c2f1f3c4d67af24dc51b8e4477d395230a8daf7130985df"),
)
LAST = {"gas147.py": "PASS", "own147.py": "ACCEPTED"}
COMMON = 16                                                           # numbers that both programs print
DAMAGES = (  # program, old, new, what it means, words of the refusal; empty: the copy still accepts, but a number leaves the other program
    ("gas147.py", "POWER = 23\n", "POWER = 22\n", "smaller coupling constant beta", "the number of the theorem"),
    ("gas147.py", "COARSE = 25 * 10 ** 9 ", "COARSE = 15 * 10 ** 9 ", "coarse field too rough", "a quarter of the action of one bad square"),
    ("gas147.py", "BENT = 10 ** 5 ", "BENT = 2 * 10 ** 5 ", "bent squares from a smaller angle", "a quarter of the action of one bad square"),
    ("gas147.py", "BOUND = (26, 10 ** 5)", "BOUND = (25, 10 ** 5)", "squares on K larger than stated", "squares on K"),
    ("gas147.py", "SHARED = 9 ", "SHARED = 18 ", "a bent square pays for more defects", "a quarter of the action of one bad square"),
    ("gas147.py", "REPAIR = 28 ", "REPAIR = 25 ", "repair too short", "the weights cost less than they save"),
    ("gas147.py", "CUT = 1500 ", "CUT = 900 ", "the repair cut too early", "the cut"),
    ("gas147.py", "FAST, SLOW = 24, 25", "FAST, SLOW = 20, 25", "decay on K too fast", "floor, with one part in a hundred for the densities"),
    ("gas147.py", "FAST, SLOW = 24, 25", "FAST, SLOW = 25, 25", "no room between the two rates", "stronger than the hypotheses of Review 146"),
    ("gas147.py", "TIMES = 300 ", "TIMES = 340 ", "larger curvature", "interaction and influence"),
    ("gas147.py", "LEFT = 4 * 10 ** 11 ", "LEFT = 3 * 10 ** 11 ", "nothing left for the gas", "what the gas leaves"),
    ("gas147.py", "differ = 4 * ball[3] * frozen", "differ = 4 * ball[2] * frozen", "rim too thin", ""),
    ("gas147.py", "FIRST = 110000 ", "FIRST = 100000 ", "constant of the theorem too small", "constant of the theorem"),
    ("own147.py", "NINES, ROUGH, PRICE, LEFT, STEP, STOP = 23,", "NINES, ROUGH, PRICE, LEFT, STEP, STOP = 22,", "smaller coupling constant beta", "own144.py: REFUSED: the price of a bad block"),
    ("own147.py", "3 * 10 ** 11, 4 * 10 ** 11, 28, 1500", "3 * 10 ** 11, 4 * 10 ** 11, 25, 1500", "repair too short", "own144.py: REFUSED: the weights cost less than they save"),
    ("own147.py", "3 * 10 ** 11, 4 * 10 ** 11, 28, 1500", "2 * 10 ** 11, 4 * 10 ** 11, 28, 1500", "price too high", "own144.py: REFUSED: the price of a bad block"),
    ("own147.py", "3 * 10 ** 11, 4 * 10 ** 11, 28, 1500", "3 * 10 ** 11, 4 * 10 ** 11, 28, 900", "the repair cut too early", "the cut costs more than a hundred-thousandth of a defect block"),
    ("own147.py", "WEIGHT = 24\\n", "WEIGHT = 18\\n", "decay on K too fast", "own146.py: REFUSED: floor 1/10 and one part in a hundred"),
    ("own147.py", "999999 // 10 ** 6 // 9", "999999 // 10 ** 6 // 18", "a bent square pays for more defects", "own144.py: REFUSED: a quarter"),
    ("own147.py", "differ = 4 * 129 * 486", "differ = 4 * 41 * 486", "rim too thin", ""),
    ("own147.py", "fr(300 ** 4 * differ, 10 ** 10), rise(14)", "fr(300 ** 4 * differ, 10 ** 10), rise(20)", "influence from a larger distance", "interaction or influence"),
    ("own147.py", "fr(26, 10 ** 5), fr(16, 10 ** 6)", "fr(40, 10 ** 5), fr(16, 10 ** 6)", "larger squares on K", "own144.py: REFUSED: the weights cost less than they save"),
    ("gas147.py", "diam = -(-SEP * 1000 // SLOW)", "diam = 0 * SLOW", "diameters of clusters left out", ""),
    ("gas147.py", "ln(NEAR) + 3000 + diam ", "ln(1) + 3000 + diam ", "blocks near a block not counted", ""),
    ("gas147.py", "TAIL = (2 * SLOW * FAST // (SLOW - FAST) + 1) ** 4", "TAIL = 1", "lattice sum of section 5 left out", ""),
    ("gas147.py", "shell = 486 * sum(", "shell = 0 * sum(", "squares at the cut left out", ""),
    ("own147.py", "across = e(120)", "across = 0", "diameters of clusters left out", ""),
    ("own147.py", "near = bits(sum(count[:3001]))", "near = 0", "blocks near a block not counted", ""),
    ("own147.py", "spread = bits(spread // N + 1)", "spread = 0", "lattice sum of section 5 left out", ""),
    ("own147.py", "print(\"cut: %d squares, below a hundred-thousandth of the price\" % (486 *", "print(\"cut: %d squares, below a hundred-thousandth of the price\" % (0 *", "squares at the cut left out", ""),
    ("gas147.py", "FLAT, BENDED = q(4, 10 ** 8), q(1, 10 ** 7)", "FLAT, BENDED = q(3, 10 ** 8), q(1, 10 ** 7)", "the cutoff reaches into K", "the cutoff is 1 on K"),
    ("gas147.py", "FLAT, BENDED = q(4, 10 ** 8), q(1, 10 ** 7)", "FLAT, BENDED = q(4, 10 ** 8), q(2, 10 ** 7)", "the cutoff at larger squares", "blocked action"),
    ("gas147.py", "force = 6 * x(SPEED, sine)", "force = 1 * x(SPEED, sine)", "one square at the axial link instead of six", ""),
    ("own147.py", "whole_ = 6 * part +", "whole_ = 3 * part +", "three squares at the axial link instead of six", ""),
    ("own147.py", "constant = mul(4 * 110002 * N,", "constant = mul(2 * 110002 * N,", "two of the four errors left out", ""),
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
    """a printed number d.ddd or d.ddd*10^k, times 10^18"""
    digits, _, power = t.partition("*10^")
    whole, _, part = digits.partition(".")
    need((whole + part).isdigit(), "number " + t)
    zeros = 18 - len(part) + int(power or "0")
    if zeros < 0:
        return int(whole + part) // int("1" + "0" * -zeros)
    return int(whole + part + "0" * zeros)


def numbers(name, out):
    """floor, upper bound; share of the weights, added action, Jacobian, exponent; interaction, influence; squares at the cut; four needed exponents and what is left; force and constant of the blocked action"""
    rows = [t.strip() for t in out.decode().split("\n")]

    def line(key):
        return [t for t in rows if t.startswith(key)][0].replace(",", " ").replace(";", " ").split()

    def dotted(key, k=0):
        return value([v for v in line(key) if "." in v and v[:1].isdigit()][k])

    def whole(key):
        return [int(v) for v in line(key) if v.isdigit()]
    gas = line("gas:")
    got = [int(v) for v in gas[gas.index("needed") + 1:] if v.isdigit()]
    if name == "gas147.py":
        got += [dotted("floor"), dotted("upper bound"), dotted("repair:"), dotted("action of one bent", 1), dotted("per defect block", 1), dotted("so for beta", -1), dotted("interaction"), dotted("interaction", 1)]
        got += [whole("the cut at")[0], dotted("blocked action"), dotted("blocked action", 1)]
    else:
        pair, seen = [int(v.split("/")[0]) for v in line("interaction") if "/" in v]
        root = 0
        while root * root < seen * 1000:
            root += 100
        got += [dotted("floor"), dotted("upper bound"), dotted("share"), dotted("action added"), dotted("Jacobian"), dotted("exponent"), pair * 10 ** 15, root * 10 ** 15]
        force, last = line("blocked action")[3], line("blocked action")[-1]
        got += [whole("cut:")[0], int(force.split("/")[0]) * 10 ** 14, int(last) * 10 ** 18]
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
    print("REVIEW147|files=%d|receipts=%d|digests=as_frozen" % (len(FILES), len(RECEIPTS)))
    good = {}
    for (name, _), (receipt, _), (code, out, err) in zip(FILES, RECEIPTS, together([BOX / name for name, _ in FILES], jobs)):
        need(code == 0 and out.decode().split("\n")[-2:] == [LAST[name], ""], name + " refuses: " + err[-200:])
        need(out == (ATLAS / receipt).read_bytes(), "output of " + name)
        good[name] = out
    first, second = numbers("gas147.py", good["gas147.py"]), numbers("own147.py", good["own147.py"])
    need(near(first, second), "the numbers of the two programs")
    print("REVIEW147|common_numbers=%d|first=PASS|second=ACCEPTED|equal_to=3/100" % COMMON)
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
            seen = not near(numbers(name, out), second if name == "gas147.py" else first)
            need(seen, "damage not noticed: %s: %s" % (name, what))
            changed += 1
    print("REVIEW147|damaged_programs=%d|refused=%d|moved_a_number_away_from_the_other_program=%d" % (len(DAMAGES), refused, changed))
    print("REVIEW147_DONE|beta_ge=9^23|coarse_angle_le=4e-11_EVERYWHERE|decay_length_blocks=25|says_something_from_about=291_blocks|decay=AT_EVERY_DISTANCE|mixed_difference_of_the_blocked_action_le=2500_BETA^2_EXP_MINUS_D_OVER_25|steps=ONE|mass_gap=NOT_SHOWN|YM4_27S=OPEN|json=0")


if __name__ == "__main__":
    main()
