#!/usr/bin/env python3
"""Review 143: nearly flat fields with the block averages of a much flatter background lie, up to gauge, inside the set of Review 140.

cover143.py and own143.py find certificates for the links of a field without divergence inside the blocks, check that the mean over the paths is a gradient inside a block, and iterate the estimates of the note.
The certificates, the generator and the gradient are checked with different methods (conjugate gradients and elimination); the nonlinear estimates are the same formulas written twice.
Here both are run from the sources, compared with the frozen outputs and with each other, and damaged copies are tried: each has to be refused for the right reason, or to move a number away from the other program.
The estimates themselves are proved in the note, not here.

Nothing is shown about the weight of the fields outside.  YM4-27S asks for a floor at the angle 1/30 and stays OPEN.

usage: python3 -I -B tests/test_ym4_review143.py [NUMBER_OF_JOBS]
"""
import hashlib
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATLAS = ROOT / "docs" / "certificate-atlas"
BOX = ROOT / "tests" / "review143"
FILES = (
    ("cover143.py", "82fe18ed9fb9869f439c3fc047ae5aa5b88e4ae1a4250360a6056760a6c6fc8f"),
    ("own143.py", "d1cf8d5e37d58b1dd6df75721d249b7cf308a1f2cc84f5d0943bd80dcd406d20"),
)
RECEIPTS = (
    ("EXPECTED-YM4-R143-COVER-20270101.hbp", "f7991f14960befac1a1f29ce8018c5ef8a370d920fe7544df17bc0cca86d1273"),
    ("EXPECTED-YM4-R143-OWN-20270101.hbp", "acdba60545f463973bc40de04a546a42e0f7a2dc40a632fbdc53e3c675e81e6e"),
)
LAST = {"cover143.py": "PASS", "own143.py": "ACCEPTED"}
DAMAGES = (  # program, old, new, what it means, words of the refusal; empty: the copy still accepts, but a number leaves the other program
    ("cover143.py", "(20000, 1300, 173, 205, 0, 0, 0)", "(20000, 1200, 173, 205, 0, 0, 0)", "field too rough", "inside the set"),
    ("cover143.py", "(20000, 7400, 820, 205, 3000", "(20000, 7100, 820, 205, 3000", "field too rough", "inside the set"),
    ("cover143.py", "(22000, 22000, 820", "(20000, 22000, 820", "background rougher than the field", "the background is at least as flat as the field, and flatter than 1/360"),
    ("cover143.py", "C = q(11, 10) ", "C = q(1, 10) ", "constant of Lemma 2", ""),
    ("cover143.py", "CAP = q(15, 100)", "CAP = q(15, 1000)", "the lengths have to stay below the cap", "lengths of the exponents"),
    ("cover143.py", "x(q(8 * k + k * (k - 1), 4), delta), 8 * delta", "x(q(8 * k + k * (k - 1), 4), delta), 0 * delta", "area of the path mean", ""),
    ("cover143.py", "+ 2 * y, sq([max(b_cr)] * 4) + 4 * y", "+ 2 * y, sq([max(b_cr)] * 0) + 0 * y", "corner squares left out", ""),
    ("cover143.py", "link_cr = max(b_in), max(b_cr) + y", "link_cr = max(b_in), max(b_cr)", "lift left out", ""),
    ("cover143.py", "m[e] = m.get(e, 0) + s * w", "m[e] = m.get(e, 0) + w", "visits without signs", "the mean is a gradient"),
    ("cover143.py", "w[i] + w[j] - w[k] - w[l]", "w[i] + w[j] - w[k] + w[l]", "sign in the curl", "inside the set"),
    ("cover143.py", "return -(-sum(map(abs, g)) // W)", "return -(-sum(map(abs, g)) // (2 * W))", "certificate halved", ""),
    ("cover143.py", "x(g, large) + m + x(r", "x(g, large) + x(r", "mean over the paths left out", ""),
    ("cover143.py", "+ pairs([top(ui)] * 2 + [top(uc)] * 2)", "", "second order of the background left out", ""),
    ("own143.py", "check(20000, 1300, 173, 205)", "check(20000, 1200, 173, 205)", "field too rough", "not inside"),
    ("own143.py", "(20000, 7400, 820, 205), (3000", "(20000, 7100, 820, 205), (3000", "field too rough", "not inside"),
    ("own143.py", "halt(20 * sum(lengths) <= 3 * T", "halt(200 * sum(lengths) <= 3 * T", "the lengths have to stay below the cap", "exponents too long"),
    ("own143.py", "return (11 * (sum(lengths)", "return (1 * (sum(lengths)", "constant of Lemma 2", ""),
    ("own143.py", "near(8 * d)", "near(0 * d)", "area of the path mean", ""),
    ("own143.py", "+ lift, max(b[k] for k in inside)", ", max(b[k] for k in inside)", "lift left out", ""),
    ("own143.py", "times(GAIN[k][0], flux) + drift", "times(GAIN[k][0], flux)", "mean over the paths left out", ""),
    ("own143.py", "VISITS[p, a] = VISITS.get((p, a), 0) + s", "VISITS[p, a] = VISITS.get((p, a), 0) + abs(s)", "visits without signs", "the visits are no gradient"),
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
    """a printed number d.ddd as a whole number over the number of its digits"""
    whole, _, part = t.partition(".")
    need((whole + part).isdigit(), "number " + t)
    return int(whole + part)


def numbers(out):
    """the numbers that both programs print for the three cases: first bound, links inside and between, squares, lift; then the shift and |x| of the product sets"""
    got = []
    lines = out.decode().split("\n")
    for row in [t for t in lines if t.startswith("background")]:
        w = [t.strip(",;:()") for t in row.split()]
        first = w.index("start") + 1 if "start" in w else w.index("bound") + 4
        links = [t for t in w[w.index("links"):] if t.count(".") == 1][:2]
        got += [w[first]] + links + [w[w.index("squares") + 1], w[w.index("lift") + 1]]
    for row in [t for t in lines if t.strip().startswith("product set")]:
        got += [t.strip(",;:()") for t in row.split() if t.count(".") == 1][-2:]
    need(len(got) == 19, "the common numbers")
    return got


def near(a, b):
    """equal to one part in a thousand, or to three units of the last digit"""
    return all(len(s) == len(t) and 1000 * abs(value(s) - value(t)) <= max(3000, value(s)) for s, t in zip(a, b))


def main():
    jobs = int(sys.argv[1]) if len(sys.argv) > 1 else max(1, (os.cpu_count() or 1))
    for name, sha in FILES:
        need(digest((BOX / name).read_bytes()) == sha, "digest " + name)
    for name, sha in RECEIPTS:
        need(digest((ATLAS / name).read_bytes()) == sha, "digest " + name)
    print("REVIEW143|files=%d|receipts=%d|digests=as_frozen" % (len(FILES), len(RECEIPTS)))
    good = {}
    for (name, _), (receipt, _), (code, out, err) in zip(FILES, RECEIPTS, together([BOX / name for name, _ in FILES], jobs)):
        need(code == 0 and out.decode().split("\n")[-2:] == [LAST[name], ""], name + " refuses: " + err[-200:])
        need(out == (ATLAS / receipt).read_bytes(), "output of " + name)
        good[name] = out
    first, second = numbers(good["cover143.py"]), numbers(good["own143.py"])
    need(near(first, second), "the numbers of the two programs")
    print("REVIEW143|certificates=8|common_numbers=19|first=PASS|second=ACCEPTED|equal_to_one_part_in_1000_or_three_units_of_the_last_digit=1")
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
            seen = not near(numbers(out), second if name == "cover143.py" else first)
            need(seen, "damage not noticed: %s: %s" % (name, what))
            changed += 1
    print("REVIEW143|damaged_programs=%d|refused=%d|moved_a_number_away_from_the_other_program=%d" % (len(DAMAGES), refused, changed))
    print("REVIEW143_DONE|background_angle_le=1/20000|field_angle_le_1/1300=INSIDE_THE_SET_OF_REVIEW_140|field_angle_le_1/7400=INSIDE_A_PRODUCT_SET_OF_REVIEW_142|weight_of_the_fields_outside=NOT_TREATED|YM4_27S=OPEN|json=0")


if __name__ == "__main__":
    main()
