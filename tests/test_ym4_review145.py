#!/usr/bin/env python3
"""Review 145: over every coarse field whose squares have angles up to 1/2500 a constrained stationary background exists.

witness145.c finds, for each of 17 kinds of links and squares, a finite witness: a list of whole numbers.  sums145.c and own145.c compute its exact remainder and every sum that the proof needs, without shared code;
close145.py and own145.py check the twenty inequalities of section 5, again without shared code.  How a witness is found does not matter.
A square is read from one fixed corner, which is not invariant under reflections; so every sum that depends on it is computed for sixteen ways to read, and the largest counts.
Here both chains are run from the sources, compared with the frozen outputs and with each other, and damaged copies are tried: each has to be refused for the right reason, or to move a number away from the other chain.
The estimates themselves are proved in the note, not here.

One step only, coarse angles up to 1/2500.  YM4-27S asks for a floor at the angle 1/30 and stays OPEN.

usage: python3 -I -B tests/test_ym4_review145.py [NUMBER_OF_JOBS]
"""
import hashlib
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATLAS = ROOT / "docs" / "certificate-atlas"
BOX = ROOT / "tests" / "review145"
KINDS = ("s0", "s1", "s2", "f0", "f1", "f2", "k0", "k1", "k2", "i0", "i1", "i2", "i3", "c0", "c1", "c2", "c3")
KEPT = ("k2", "c3")                                                   # witnesses that are kept for the damaged programs
FILES = (
    ("witness145.c", "cb428fca70d6db13905a1d03446bcb2b37285666a475c284f97fe8a45b52acc4"),
    ("sums145.c", "de6e7091487e86ef289b1737d5061dbd1597b693ac36ac0adf81121b4c5bddcf"),
    ("own145.c", "0dd5fd36af1d760a663c9e3f16ad0169f7c4402781fe6f9d1412a31bc522724e"),
    ("close145.py", "f0b1fe16cebe6a15481a9fc3d0b8206b96a037c86b15d5beaaaec4d2b86701ca"),
    ("own145.py", "1b877fc603eb25a72995f39116948bf6f819332aa23aec21aba1f82f23c45e29"),
)
RECEIPTS = (
    ("EXPECTED-YM4-R145-SUMS-20270101.hbp", "969e9faed3fe91c3e1e9c76aca3f2c9c5114f3e6b8a884a50d8d9ea69dfebfb9"),
    ("EXPECTED-YM4-R145-CLOSE-20270101.hbp", "9b28f70c1db1a25a871c46a12d7f6d01103a327129a13faa571d7646ebc68808"),
    ("EXPECTED-YM4-R145-OWN-20270101.hbp", "0b964b13e470d7df4bd4b741aaaa7361120e0ae69b062df90019684dfdc9f2a0"),
)
SECOND = "76a60f9bafee3db9f14f8ddc9865b8fbc85b51043f7551774dc553e1c6a9b1cb"                                                 # digest of the sums of the second chain
FIRST_ROWS, NUMBERS = 3301, 90
SUMS = (  # program, kind, old, new, what it means, words of the refusal; empty: the copy still runs, but a row leaves the other chain
    ("sums145.c", "k2", "+w[4*(s+str[a])+b]-w[4*(s+str[b])+a]-w[4*s+b]; } } }", "+w[4*(s+str[a])+b]-w[4*(s+str[b])+a]+w[4*s+b]; } } }", "sign in the curl", ""),
    ("sums145.c", "k2", "OWN[o][q][K[nb]]+=2*W[fa_];", "OWN[o][q][K[nb]]+=W[fa_];", "way around the square too short", ""),
    ("sums145.c", "k2", "if(m!=a) ta+=", "if(m==a) ta+=", "turn from the wrong distance", ""),
    ("sums145.c", "k2", "int sa=o>>a&1,sb=o>>b&1;", "int sa=0,sb=0;", "mirror images forgotten", ""),
    ("sums145.c", "k2", "home[o][a]=block(p0[a]+", "home[o][a]=block(p0[a]+0*", "corner of the observed square not moved", ""),
    ("sums145.c", "k2", "-=(i128)v*lam[f]; }", "+=(i128)v*lam[f]; }", "sign of the multipliers", ""),
    ("sums145.c", "k2", "gr[6*h+k]+=f;", "gr[6*h+k]+=af;", "no cancellation in a coarse square", ""),
    ("sums145.c", "k2", "s[n-1]==-m) n--;", "s[n-1]==m) n--;", "steps back and forth not cancelled", "FAIL paths"),
    ("own145.c", "k2", "WAY[corner][ks][kv]+=2*ab(v);", "WAY[corner][ks][kv]+=ab(v);", "one link passed only once on the way", ""),
    ("own145.c", "k2", "if((corner>>b&1)==side) continue;", "if(side==0) continue;", "mirror images forgotten", ""),
    ("own145.c", "c3", "if(mine<4) force+=pot[s]-pot[s+step[a]];", "", "flow inside the blocks left out", ""),
    ("own145.c", "k2", "int sign=role<2?1:-1;", "int sign=1;", "sign of the force", ""),
    ("own145.c", "k2", "DEFECT+=ab(g-(here?ONE:0));", "DEFECT+=ab(g);", "the defect itself left out", ""),
)
CLOSING = (  # program, old, new, what it means, words of the refusal; empty: the copy still accepts, but a closing number leaves the other chain
    ("close145.py", "((2500, 680),", "((2380, 1),", "coarse field too rough", "the frames of the coarse lattice: (1001/1000)/(1 - (216 d)^2/2) <= 1005/1000"),
    ("close145.py", "(60000, 20000)", "(57000, 20000)", "angle above the stated one", "the angle of the theorem"),
    ("close145.py", "C = q(11, 10)", "C = q(1, 10)", "constant of the logarithm", ""),
    ("close145.py", "force = 54 * max(angle[6:]) + 108 * x(bc + bi, max(angle[3:6]))", "force = 54 * 0", "force on a face left out", ""),
    ("close145.py", "+ 4 * s] * 3\n", "] * 3\n", "shifts at a corner left out", ""),
    ("close145.py", "sum(x(angle[k], dot(t[\"WAY\", o, k], b)) for k in range(9)),", "0,", "turn of the velocities left out", ""),
    ("close145.py", "for o in range(16)]", "for o in range(1)]", "one corner only, no mirror images", ""),
    ("close145.py", "dot(t[\"REST\"], sig),", "0,", "remainder of the witness left out", ""),
    ("own145.py", "((2500, 680),", "((2380, 1),", "coarse field too rough", "frames"),
    ("own145.py", "quadratic = 11 * sum(t[\"pairs\"]", "quadratic = 1 * sum(t[\"pairs\"]", "constant of the logarithm", ""),
    ("own145.py", "push = 54 * max(size[6:])", "push = 0 * max(size[6:])", "corner force on a face left out", ""),
    ("own145.py", "up(t[\"GROUP\"][0] * N, Q) + common", "common", "source left out", ""),
    ("own145.py", "common += up(inside(t[\"REST\"], link), Q)", "", "remainder of the witness left out", ""),
    ("own145.py", "zip(t[\"ways\"], t[\"turns\"]):", "zip(t[\"ways\"][:1], t[\"turns\"]):", "one corner only, no mirror images", ""),
)
TABLES = (  # row of the witness k2 whose largest number is doubled, words of the refusal; empty: a closing number leaves the other chain
    ("GROUP", "the angle of the theorem"),
    ("DEFECT", "the shift, lengths of the paths"),
    ("WAY 5 8", "the angle of the theorem"),
    ("PAIR 7", "the angle of the theorem"),
    ("EDGE", ""),
    ("WORD", "the angle of the theorem"),
)


def need(ok, label):
    if not ok:
        raise ValueError(label)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def run(*command):
    out = subprocess.run([str(t) for t in command], capture_output=True, timeout=14400)
    return out.returncode, out.stdout, out.stderr.decode().rstrip().split("\n")[-1]


def python(script, *arguments):
    return run(sys.executable, "-I", "-B", script, *arguments)


def build(source, target):
    code, _, why = run("gcc", "-O2", "-std=gnu11", "-o", target, source)
    need(code == 0, "compiler: " + why)
    return target


def chains(folder, jobs):
    """witness and both sums for every kind; large witnesses are deleted after use"""
    made = [str(build(BOX / (name + ".c"), folder.joinpath(name))) for name in ("witness145", "sums145", "own145")]
    line = 'set -e; "$0" 1 4 "$4" "$3/$4.w"; "$1" "$4" "$3/$4.w" > "$3/$4.1"; "$2" "$4" "$3/$4.w" > "$3/$4.2"; if [ "$5" = drop ]; then rm "$3/$4.w"; fi'
    waiting, running = list(KINDS), []
    while waiting or running:
        while waiting and len(running) < jobs:
            kind = waiting.pop(0)
            running.append((kind, subprocess.Popen(["sh", "-c", line] + made + [str(folder), kind, "keep" if kind in KEPT else "drop"], stdout=subprocess.DEVNULL)))
        kind, process = running.pop(0)
        need(process.wait() == 0, "sums of " + kind)
    return ["".join(folder.joinpath(kind + end).read_text() for kind in KINDS) for end in (".1", ".2")]


def rows(text):
    return [t.split() for t in text.split("\n") if t]


def same(a, b):
    """the rows of two tables are equal up to rounding: 100 units of 2^-32, or one part in a million; the remainder one in a thousand"""
    p, q = rows(a), rows(b)
    if [len(s) for s in p] != [len(t) for t in q]:
        return False
    for s, t in zip(p, q):
        part = 1000 if s[0] == "REST" else 1000000
        for u, v in zip(s, t):
            if u != v and not (u.isdigit() and v.isdigit() and abs(int(u) - int(v)) <= max(100, max(int(u), int(v)) // part)):
                return False
    return True


def numbers(name, text):
    """the closing numbers in thousandths: nine squares, eight links and the shift, for five coarse angles"""
    lines, take = text.split("\n"), []
    for i, t in enumerate(lines):
        if name == "own145.py" and t.startswith("coarse angle"):
            take += t.split()
        if name == "close145.py" and t.startswith("coarse squares"):
            take += t.split() + lines[i + 1].split("parts")[0].split()
    return [int(v.strip(",;").replace(".", "")) for v in take if v.strip(",;").count(".") == 1]


def near(a, b):
    return len(a) == len(b) == NUMBERS and all(abs(s - t) <= 10 for s, t in zip(a, b))


def edited(target, path, old, new):
    text = path.read_text()
    need(text.count(old) == 1 and old != new, "damage: " + old)
    target.write_text(text.replace(old, new))
    return target


def damaged_sums(folder, item, good):
    """refusal of a damaged C program, or whether its rows leave the other chain"""
    name, kind, old, new = item[:4]
    program = build(edited(folder.joinpath("damaged.c"), BOX.joinpath(name), old, new), folder.joinpath("damaged"))
    code, out, why = run(program, kind, folder.joinpath(kind + ".w"))
    return (why, True) if code else ("", not same(out.decode(), good["own145.c" if name == "sums145.c" else "sums145.c", kind]))


def damaged_closing(folder, item, good):
    name, old, new = item[:3]
    code, out, why = python(edited(folder.joinpath("damaged.py"), BOX.joinpath(name), old, new), folder.joinpath("1" if name == "close145.py" else "2"))
    return (why, True) if code else ("", not near(numbers(name, out.decode()), good["own145.py" if name == "close145.py" else "close145.py"]))


def damaged_table(folder, key, first, good):
    lines, here = first.split("\n"), False
    for i, t in enumerate(lines):
        if t.startswith("NAME "):
            here = t == "NAME k2"
        if here and t.startswith(key + " "):
            w = t.split()
            j = max(range(len(key.split()), len(w)), key=lambda k: int(w[k]))
            w[j] = str(2 * int(w[j]))
            lines[i] = " ".join(w)
    folder.joinpath("damaged").write_text("\n".join(lines))
    code, out, why = python(BOX / "close145.py", folder.joinpath("damaged"))
    return (why, True) if code else ("", not near(numbers("close145.py", out.decode()), good["own145.py"]))


def changed_witness(folder, good):
    """one number of a witness changed by 2^-8: both chains have to find a larger remainder"""
    data = bytearray(folder.joinpath("k2.w").read_bytes())
    sites = int.from_bytes(data[:8], "little")
    j = 128 + 8 * (4 * (sites // 2 + 5) + 1)
    data[j:j + 8] = (int.from_bytes(data[j:j + 8], "little", signed=True) + 16777216).to_bytes(8, "little", signed=True)
    folder.joinpath("bad.w").write_bytes(data)
    rest = lambda text: sum(int(v) for w in rows(text) if w[0] == "REST" for v in w[1:])
    for name in ("sums145", "own145"):
        code, out, _ = run(folder.joinpath(name), "k2", folder.joinpath("bad.w"))
        need(code != 0 or rest(out.decode()) > rest(good[name + ".c", "k2"]) + 4 * 16777216, "changed witness: " + name)


def main():
    jobs = int(sys.argv[1]) if len(sys.argv) > 1 else max(1, (os.cpu_count() or 1))
    for name, sha in FILES:
        need(digest((BOX / name).read_bytes()) == sha, "digest " + name)
    for name, sha in RECEIPTS:
        need(digest((ATLAS / name).read_bytes()) == sha, "digest " + name)
    frozen = {name.split("-")[3]: (ATLAS / name).read_bytes() for name, _ in RECEIPTS}
    print("REVIEW145|files=%d|receipts=%d|digests=as_frozen" % (len(FILES), len(RECEIPTS)))
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        first, second = chains(folder, jobs)
        need(first.encode() == frozen["SUMS"] and digest(second.encode()) == SECOND, "sums of the two chains as frozen")
        need(len(rows(first)) == FIRST_ROWS and same(first, second), "the sums of the two chains differ")
        print("REVIEW145|kinds=%d|ways_to_read=16|rows=%d|sums_of_both_chains=as_frozen|every_row_of_the_two_compared=1" % (len(KINDS), FIRST_ROWS))
        folder.joinpath("1").write_text(first)
        folder.joinpath("2").write_text(second)
        good = {("sums145.c", kind): folder.joinpath(kind + ".1").read_text() for kind in KEPT}
        good.update({("own145.c", kind): folder.joinpath(kind + ".2").read_text() for kind in KEPT})
        code, out, why = python(BOX / "close145.py", folder / "1")
        need(code == 0 and out == frozen["CLOSE"] and out.endswith(b"\nPASS\n"), "first closing program " + why)
        good["close145.py"] = numbers("close145.py", out.decode())
        code, out, why = python(BOX / "own145.py", folder / "2")
        need(code == 0 and out == frozen["OWN"] and out.endswith(b"\nACCEPTED\n"), "second closing program " + why)
        good["own145.py"] = numbers("own145.py", out.decode())
        need(near(good["close145.py"], good["own145.py"]), "closing numbers of the two chains")
        print("REVIEW145|coarse_angles=5|first=PASS|second=ACCEPTED|closing_numbers=%d|equal_to=1/100" % NUMBERS)
        refused = moved = 0
        trials = [(item[4], item[5], damaged_sums(folder, item, good)) for item in SUMS] + [(item[3], item[4], damaged_closing(folder, item, good)) for item in CLOSING]
        trials += [(key + " doubled", words, damaged_table(folder, key, first, good)) for key, words in TABLES]
        for what, words, (why, seen) in trials:
            need(words in why and (words != "" or why == ""), "damage refused for another reason: %s: %s" % (what, why))
            need(seen, "damage not noticed: " + what)
            refused, moved = refused + (why != ""), moved + (why == "")
        changed_witness(folder, good)
        print("REVIEW145|damaged_copies=%d|refused=%d|moved_a_number_away_from_the_other_chain=%d|changed_witness_seen_by_both=1" % (len(trials), refused, moved))
    print("REVIEW145_DONE|coarse_angle_le=1/2500|background=EXISTS|fine_angle_le=1/680|factor_le=3.66|coarse_1/60000_gives=1/20000|uniqueness_from=1/60000|steps=ONE|YM4_27S=OPEN|json=0")


if __name__ == "__main__":
    main()
