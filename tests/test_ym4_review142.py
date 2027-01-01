#!/usr/bin/env python3
"""Review 142: all links and squares at once on the set of Review 140, and correlations that decay with the distance on a product set.

joint142.py and own142.py bound the averages when the walls of any links and squares are moved inwards, the probabilities that follow for all of them at once, and the part of the measure outside the set K at 9^10.
decay142.py and owndecay142.py find the floors of the curvature where all links are at most 1/820 and the cost of weights that change by 1/100 per block.  The two programs of each pair share no code.
Here all four are run from the sources, compared with the frozen outputs and with each other, and damaged copies are tried: each has to be refused for the right reason, or to change a number that the other program computes too.
The estimates themselves are proved in the note, not here.

The measures are cut off.  Fields outside the set are not treated.  YM4-27S asks for a floor at the angle 1/30 and stays OPEN.

usage: python3 -I -B tests/test_ym4_review142.py [NUMBER_OF_JOBS]
"""
import hashlib
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATLAS = ROOT / "docs" / "certificate-atlas"
BOX = ROOT / "tests" / "review142"
FILES = (
    ("joint142.py", "fb1e460ccabe205ea249f2d27d1b39117f2c15cf13aa5645bca294300218ab9c"),
    ("own142.py", "ad541e42497226fa6c468d081a638ebb3c751a6afada7795917f7901e66dc46a"),
    ("decay142.py", "a64d44a301b4e130134c5f8c54d10333eb4924842f3a177d60ba7bfa939ded00"),
    ("owndecay142.py", "6a167f3e6a1bc2b4c4d4dbbadafc52248029626928cde1ea8eb4f3ce9751dae0"),
)
RECEIPTS = (
    ("EXPECTED-YM4-R142-JOINT-20270101.hbp", "38fe8950bcfd626a590167d9c90d72b410b3e4c2d1c81f0d928d531f719b8a88"),
    ("EXPECTED-YM4-R142-OWN-20270101.hbp", "f9f1d620a2ecbc3198c43e11a5c849cc15410970333a3eb4d48f50ad80a44b10"),
    ("EXPECTED-YM4-R142-DECAY-20270101.hbp", "c4fbde08d2fe7d4b5f42546ef1152891a3bdf50bcd592d71ad55220b2b0d111e"),
    ("EXPECTED-YM4-R142-OWNDECAY-20270101.hbp", "b3b0bc74e086aaa144eb69a70f53eec9a32309864c8bef80d2a442e6f215f496"),
)
LAST = {"joint142.py": "PASS", "own142.py": "ACCEPTED", "decay142.py": "DECAY PASS", "owndecay142.py": "DECAY ACCEPTED"}
KINDS = ("i0", "i1", "i2", "i3", "c0", "c1", "c2", "c3", "s0", "s1", "s2", "f0", "f1", "f2", "k0", "k1", "k2")
SHARES = ("4/5", "17/20", "9/10", "19/20")
LOSS = (483000, 483400)                                               # bracket of the loss proved by owndecay142.py, over 10^6
DAMAGES = (  # program, old, new, what it means, words of the refusal; empty: the copy still accepts, but a compared number changes
    ("joint142.py", "LIMITS, WALLS = (15, 20), (1200, 700)", "LIMITS, WALLS = (15, 20), (1100, 700)", "density at a wall too small", "densities at the walls"),
    ("joint142.py", "LIMITS, WALLS = (15, 20), (1200, 700)", "LIMITS, WALLS = (16, 20), (1200, 700)", "averages asked below what closes", "one fifteenth and one twentieth"),
    ("joint142.py", "WALL = (4, 5)", "WALL = (39, 50)", "wall further in", "densities at the walls"),
    ("joint142.py", "24, 96, 96, 24, 96, 96, 6, 24, 24]", "24, 96, 96, 24, 96, 96, 6, 24, 12]", "squares of a block", "81 sites, 4 links and 6 squares each"),
    ("joint142.py", "KX, KC, KI = 1700, 3200, 820", "KX, KC, KI = 1600, 3200, 820", "K too large", "K lies in the set where links are at most 1/820"),
    ("joint142.py", "KX, KC, KI = 1700, 3200, 820", "KX, KC, KI = 2000, 3200, 820", "K too small for the probability", "the number of the theorem"),
    ("joint142.py", "((11, 10 ** 7), (4, 10 ** 7)", "((1, 10 ** 6), (4, 10 ** 7)", "probability asked too small", "the numbers of the theorem at 4/5"),
    ("decay142.py", "RATE = 100 ", "RATE = 95 ", "rate too fast", "at most one half"),
    ("decay142.py", "360, 820, 205, 3800, 230, 9 ** 7", "360, 820, 205, 3800, 250, 9 ** 7", "floor too high", "floors"),
    ("decay142.py", "360, 820, 205, 3800, 230, 9 ** 7", "360, 800, 205, 3800, 230, 9 ** 7", "squares no longer follow from the links", "four links of 1/820 make a square of at most 1/205"),
    ("decay142.py", "(CORNERS if n == 2 else SIDED if n == 1 else [])", "(CORNERS if n == 1 else SIDED if n == 2 else [])", "the two kinds of squares exchanged", "squares between blocks"),
    ("decay142.py", "FX = F_CR * (1 - LAMBDA) * (1 - LAMBDA)", "FX = 2 * F_CR", "floor of x_f twice too high", ""),
    ("decay142.py", "I0 = Q(1).over(1 - LAMBDA)", "I0 = Q(1, 2)", "shift of the crossing links halved", ""),
    ("decay142.py", "((CORNERS, far), (SIDED, near))", "((CORNERS, near), (SIDED, near))", "corners with the small weight (reader)", ""),
    ("decay142.py", "        for i in CROSS[a]:\n            w[i] += c\n", "        for i in CROSS[a]:\n            w[i] += 0 * c\n", "shift left out of the velocity (reader)", ""),
    ("decay142.py", "            o[i] += y\n", "            o[i] += 0 * y\n", "first variation of the lift left out (reader)", ""),
    ("decay142.py", "up(sinh2(Q(1, 2 * RATE)))", "up(sinh2(Q(1, 4 * RATE)))", "weight of a face a quarter (reader)", ""),
    ("decay142.py", "AWAY(far, up(54 * ANG_CORNER * IA))", "AWAY(near, up(54 * ANG_CORNER * IA))", "second variation of the lift at corners", ""),
    ("own142.py", "return 50 * p * 1001 // 1000 * scale", "return 5 * p * 1001 // 1000 * scale", "density at a wall ten times too small", ""),
    ("joint142.py", "return total", "return total * 2", "exponential twice too large", ""),
    ("owndecay142.py", "STEPS = 100 ", "STEPS = 95 ", "rate too fast", "one half minus the loss is not positive"),
    ("owndecay142.py", "820, 205, 3800, 230, 4782969", "820, 205, 3800, 250, 4782969", "floor too high", "floors"),
    ("owndecay142.py", "weak_out = weak_out - 2 * times(lam, weak_out) - 1 ", "weak_out = 2 * weak_out ", "floor of x_f twice too high", "bracket of the loss"),
    ("owndecay142.py", "pairs[i][j] += wide_ if faces_ == 4 else close_", "pairs[i][j] += wide_", "all squares with the larger weight", "one half minus the loss is not positive"),
    ("own142.py", "averages(BETA, 1200, 700, 15, 20)", "averages(BETA, 1200, 700, 16, 20)", "averages asked below what closes", "a child program: REFUSED: one fifteenth and one twentieth"),
    ("own142.py", "averages(BETA, 1200, 700, 15, 20)", "averages(BETA, 12000, 7000, 15, 20)", "density at the walls ten times larger", "a child program: REFUSED: one fifteenth and one twentieth"),
    ("own142.py", "gap = 78 * E // 100", "gap = 72 * E // 100", "value used for the density at a wall", "density at the walls"),
    ("own142.py", "XW, CW, IW = 1700, 3200, 820", "XW, CW, IW = 1600, 3200, 820", "K too large", "K inside"),
    ("own142.py", "XW, CW, IW = 1700, 3200, 820", "XW, CW, IW = 2000, 3200, 820", "K too small for the probability", "the number of the theorem"),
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
    """a printed number d.ddd or d.ddde-k, times 10^40"""
    digits, _, power = t.strip(",;:").partition("e-")
    whole, _, part = digits.partition(".")
    zeros = 40 - len(part) - int(power or "0")
    need(zeros >= 0 and (whole + part).isdigit(), "number " + t)
    return int(whole + part + "0" * zeros)


def table(name, out):
    """the 17 averages, the 12 probabilities and the two densities at a wall, as both programs print them"""
    rows = [t.split() for t in out.decode().split("\n") if t]
    if name == "joint142.py":
        averages = [value(t[2]) for t in rows if len(t) == 3 and t[0] in KINDS]
        beyond = [value(v) for t in rows if t[0] in SHARES for v in t[1:4]]
        walls = [value(t[i + 1]) for t in rows if t[0] == "walls" for i, v in enumerate(t) if v == "<="]
    else:
        averages = [value(v) for t in rows if t[0] == "averages" for v in t[7::2]]
        beyond = [value(t[i]) for t in rows if t[0] == "beyond" for i in (3, 5, 7)]
        walls = [value(t[i]) for t in rows if t[0] == "density" for i in (7, 9)]
    return averages + beyond + walls


def near(a, b):
    return len(a) == len(b) and all(20 * abs(p - q) <= max(p, q) for p, q in zip(a, b))


def gradients(out):
    """the two numbers for one component of a link, printed by both decay programs"""
    row = [t for t in out.decode().split("\n") if "one component" in t]
    need(len(row) == 1, "row of the gradients")
    words = [t.strip(",;|^") for t in row[0].split("one component")[1].split()]
    return [value(t) for t in words if t.count(".") == 1 and t.replace(".", "").isdigit()]


def loss(out):
    row = [t for t in out.decode().split("\n") if t.startswith("rate 1/")]
    need(len(row) == 1, "row of the loss")
    return int(row[0].split("at most ")[1].split()[0].replace(".", ""))


def main():
    jobs = int(sys.argv[1]) if len(sys.argv) > 1 else max(1, (os.cpu_count() or 1))
    for name, sha in FILES:
        need(digest((BOX / name).read_bytes()) == sha, "digest " + name)
    for name, sha in RECEIPTS:
        need(digest((ATLAS / name).read_bytes()) == sha, "digest " + name)
    print("REVIEW142|files=%d|receipts=%d|digests=as_frozen" % (len(FILES), len(RECEIPTS)))
    good = {}
    for (name, _), (receipt, _), (code, out, err) in zip(FILES, RECEIPTS, together([BOX / name for name, _ in FILES], jobs)):
        need(code == 0 and out.decode().split("\n")[-2:] == [LAST[name], ""], name + " refuses: " + err[-200:])
        need(out == (ATLAS / receipt).read_bytes(), "output of " + name)
        good[name] = out
    first, second = table("joint142.py", good["joint142.py"]), table("own142.py", good["own142.py"])
    need(len(first) == 31 and near(first, second), "averages and probabilities of the two programs")
    print("REVIEW142|walls=ANYWHERE_BETWEEN_4/5_AND_1|averages=17_kinds|probabilities=12|densities=2|first=PASS|second=ACCEPTED|the_two_agree_to_one_part_in_20=1")
    pair = gradients(good["decay142.py"])
    need(len(pair) == 2 and pair == gradients(good["owndecay142.py"]) and LOSS[0] <= loss(good["decay142.py"]) <= LOSS[1], "the two decay programs")
    p, q = [t for t in good["decay142.py"].decode().split("\n") if t.startswith("LAMBDA ")][0].split()[1:]
    need("fr(%s, %s - %s)" % (q, q, p) in (BOX / "joint142.py").read_text(), "1/(1 - Lambda) in joint142.py")
    print("REVIEW142|links_at_most=1/820|floors=0.38_AND_0.023|weights=1/100_PER_BLOCK|loss_at_most=0.4834|first=PASS|second=ACCEPTED|gradients_equal=1")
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
            if name == "decay142.py":
                seen = gradients(out) != pair or not LOSS[0] <= loss(out) <= LOSS[1]
            else:
                seen = not near(table(name, out), second if name == "joint142.py" else first)
            need(seen, "damage not noticed: %s: %s" % (name, what))
            changed += 1
    print("REVIEW142|damaged_programs=%d|refused=%d|changed_a_number_that_the_other_program_computes=%d" % (len(DAMAGES), refused, changed))
    print("REVIEW142_DONE|all_at_once=beta_ge_9^7_angle_le_1/3000|decay=beta_ge_9^7_angle_le_1/360_ON_PRODUCT_SETS|such_a_set_holds_almost_everything=beta_ge_9^10|measures=CUT_OFF|fields_outside=NOT_TREATED|YM4_27S=OPEN|json=0")


if __name__ == "__main__":
    main()
