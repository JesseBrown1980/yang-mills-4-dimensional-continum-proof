#!/usr/bin/env python3
"""Review 141: the averages of links and squares on the set of Review 140, for backgrounds with angles up to 1/3000.

response141.c finds, for each of 17 kinds of links and squares, a finite witness and adds up everything the proof needs from it; sums141.c does the sums again from the
same witness, without shared code; average141.py and own141.py check the closing inequality, again without shared code, with constants from the two programs of Review 140.
Here both chains are run from the sources, compared with the frozen outputs and with each other, and damaged inputs and programs are tried.
The estimates themselves are proved in the note, not here.

Both chains use the witness of response141.c.  That is no shared assumption: each program computes the remainder of the equation of the witness on its own.
YM4-27S asks for a floor at the angle 1/30 and stays OPEN.  Fields outside the set are not treated.

usage: python3 -I -B tests/test_ym4_review141.py [NUMBER_OF_JOBS]
"""
import hashlib
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATLAS = ROOT / "docs" / "certificate-atlas"
BOX = ROOT / "tests" / "review141"
KINDS = ("c3", "c2", "c1", "c0", "k2", "k1", "k0", "f2", "f1", "f0", "s2", "s1", "s0", "i3", "i2", "i1", "i0")
FILES = (
    ("response141.c", "43e05559d671aa6480d1e1324a9a605e287d21ccb9cf5c5e8ff16f0b2b2917b8"),
    ("sums141.c", "7a96903a153f1630217b39ad5b2c529fd79f35cf88b9c8c68a7ac151e8f50b17"),
    ("constants141.py", "842dd6150f0e96fd79f2ee1446aa797a6d8f4e8c35de80c10cf37a8629609fea"),
    ("tables141.py", "697e5e1e136a5091b6a6c881a5f0ec71a4bdd863d5d439854906c3ae8eaf63b8"),
    ("average141.py", "9a863b88c517b858258584ca81dfb54280e27ee424d63329fd1e86a9b3a691fb"),
    ("own141.py", "77bc1b48105a4c435550bd5bfe21b056ec985b688bd56b050d7b7f9fe3e7dee4"),
)
RECEIPTS = (
    ("EXPECTED-YM4-R141-CONSTANTS-20270101.hbp", "44cbbf7d1f1ae8065e82d2e950c3cd81b458e9adcfa32381f0a7ad0fcb0a24d1"),
    ("EXPECTED-YM4-R141-RESPONSES-20270101.hbp", "f1163f81cda2f6205a16e05868958d0ea95995eda9f0cbadb700b08df9fc9165"),
    ("EXPECTED-YM4-R141-SUMS-20270101.hbp", "22b238311e56979ff66f080ed8da2cb40d9bed3dc42aa56c1e890f9cd2382dea"),
    ("EXPECTED-YM4-R141-AVERAGE-20270101.hbp", "540769ce9719232d7a97c8f4bcdfdf40bb8b97088ad2a2d5c40c4dcdb7fd7e6b"),
    ("EXPECTED-YM4-R141-OWN-20270101.hbp", "46f197d5c352c2e7de3924991fa45c98e8ee05432e932b6eeb4f9d29afb4cd6e"),
)
TABLES = "7bf763d7959846fae77b4608f2711e0f9ff6c385cc74bf74cc3ea9fe514502a1"
ANGLE, WIDTH = "3000", "4"
# names in the output of the first program, names in the second, power of two between the units
SAME = (("NORM", "norm", 28), ("NORM2", "norm_repaired", 28), ("RESIDUAL", "remainder", 28), ("PARTS first", "part_first", -2), ("PARTS gauge", "part_flow", -2), ("PARTS means", "part_means", -2), ("PARTS multiplier", "part_multiplier", -2),
        ("PARTS curvature", "part_curvature", -2), ("PARTS second", "part_second", -2), ("PARTS block", "violation_block", -2), ("PARTS observed", "part_observed", -2), ("PARTS vfirst", "violation_first", -2), ("PARTS vsecond", "violation_second", -2), ("VS", "repair", 28), ("MW", "visits", 28),
        ("MU", "mu", 30), ("TMAX", "kappa", 30), ("LAM", "lambda", 28), ("LAMk", "lambda_kappa", -2))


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
    """both programs for all kinds; the witness is deleted after use"""
    first, second = build(BOX / "response141.c", folder / "response"), build(BOX / "sums141.c", folder / "sums")
    (folder / "1").mkdir()
    (folder / "2").mkdir()
    line = 'set -e; "$0" "$2" "$3" "$6" "$5/$6.witness" > "$5/1/$6.txt"; "$1" "$2" "$6" "$5/$6.witness" "$4" > "$5/2/$6.txt"; rm "$5/$6.witness"'
    waiting, running = list(KINDS), []
    while waiting or running:
        while waiting and len(running) < jobs:
            kind = waiting.pop(0)
            running.append((kind, subprocess.Popen(["sh", "-c", line, str(first), str(second), ANGLE, WIDTH, str(folder / "tables"), str(folder), kind])))
        kind, process = running.pop(0)
        need(process.wait() == 0, "sums of " + kind)


def joined(folder):
    return b"".join((folder / (kind + ".txt")).read_bytes() for kind in KINDS)


def values(path):
    out = {}
    for row in path.read_text().split("\n"):
        part = row.rsplit(" ", 1)
        if len(part) == 2 and part[0] not in ("END", "ROWS") and part[0].split()[0] not in ("NAME", "CLASS"):
            out[part[0]] = int(part[1])
    return out


def rows(path):
    """numbers of one output by name, and the number of rows that it states itself"""
    return values(path), int(path.read_text().split()[-1])


def differ(a, b):
    """the first row in which the two programs differ by more than other choices of a corner and other rounding allow, or an empty text.
    All numbers in units 2^-60.  Feedback, norms, repairs: 2 per cent if above 1/4, else one eighth.  The tables for the cubic terms: one sixth.  Below 2^-10: not compared."""
    close = [(x, y, s, 1) for x, y, s in SAME] + [("A %d" % i, "feedback %d" % i, -2, 1) for i in range(8)]
    wide = [("W %d" % i, "w %d" % i, 28, 1) for i in range(8)] + [("E1 %d" % i, "pairs %d" % i, 28, 1) for i in range(8)] + [("E1s %d" % i, "pairs_signed %d" % i, 28, 1) for i in range(8)] + [("E1k %d" % i, "pairs_kappa %d" % i, -2, 1) for i in range(8)]
    wide += [("SW %d" % k, "square_w %d" % k, 28, 1) for k in range(9)] + [("T1 %d %d" % (i, j), "cubic_f %d %d" % (i, j), 28, 1) for i in range(8) for j in range(i, 8)]
    wide += [("T2 %d %d" % (i, k), "cubic_w %d %d" % (i, k), 28, 1) for i in range(8) for k in range(9)] + [("TR %d %d" % (i, j), "triple %d %d" % (i, j), 28, 46656) for i in range(8) for j in range(8)]
    need({y for _, y, _, _ in close + wide} == set(b) and set(a) <= {x for x, _, _, _ in close + wide}, "every row is compared")
    for group, pairs in ((0, close), (1, wide)):
        for x, y, s, d in pairs:
            p, q = a.get(x, 0), b[y]
            p = (p << s) // d if s >= 0 else p >> -s
            top, gap = max(p, q), abs(p - q)
            if top >> 50 and ((6 * gap > top) if group else (50 * gap > top if top >> 58 else 8 * gap > top)):
                return y
    return ""


def compare(folder):
    for kind in KINDS:
        (a, m), (b, n) = rows(folder / "1" / (kind + ".txt")), rows(folder / "2" / (kind + ".txt"))
        need([len(a), len(b)] == [m, n], "numbers of " + kind)
        why = differ(a, b)
        need(why == "", "the two programs differ: %s %s" % (kind, why))


def constants_agree(folder):
    """the constants of the two chains against each other, to one part in two thousand"""
    one = dict(t.split() for t in (folder / "constants").read_text().split("\n") if t)
    two = dict(t.split()[1:] for t in (folder / "tables").read_text().split("\n") if t.startswith("CONST "))
    names = {"X": "CAP", "INVALPHA": "IALPHA", "LOOSE": "SLACK", "SC": "ROUT", "YF": "YONE", "INVMEAN": "IMEAN", "BLOCKGRAD": "BLOCK"}
    need(len(one) == 25 and len(two) == 25, "number of constants")
    for name, v in one.items():
        if name != "Y":                                                          # only the first chain prints the largest lift
            p, q = 1000 * int(v), int(two[names.get(name, name)])
            need(2000 * abs(p - q) <= max(p, q), "the constants differ: " + name)


def edited(folder, name, path, old, new, every=False):
    text = path.read_text()
    need(text.count(old) == 1 or (every and old in text), "damage: " + old)
    target = folder.joinpath(name)
    target.write_text(text.replace(old, new))
    return target


def scaled(path, key, factor):
    rows = path.read_text().split("\n")
    need(sum(t.rsplit(" ", 1)[0] == key for t in rows) == 1, "damage: " + key)
    path.write_text("\n".join(key + " " + str(int(t.rsplit(" ", 1)[1]) * factor) if t.rsplit(" ", 1)[0] == key else t for t in rows))


def dropped(path, key, factor):
    rows = path.read_text().split("\n")
    need(sum(t.rsplit(" ", 1)[0] == key for t in rows) == 1, "damage: " + key)
    path.write_text("\n".join(t for t in rows if t.rsplit(" ", 1)[0] != key))


DATA = (  # chain, kind, change, row, factor, end of the message
    (1, "c3", scaled, "A 7", 4, "parts in c3"), (1, "c3", scaled, "VS", 12, "room"), (1, "k0", scaled, "LAM", 10, "one twentieth"), (1, "c3", dropped, "A 7", 0, "complete output of c3"), (1, "s1", dropped, "END", 0, "complete output of s1"),
    (1, "k2", scaled, "VS", -1, "negative"), (1, "k2", scaled, "MU", 0, "one multiplier"), (1, "s0", scaled, "PARTS curvature", 0, "parts in s0"), (1, "i2", scaled, "A 2", 0, "parts in i2"),
    (2, "c3", scaled, "feedback 7", 4, "sum of its parts"), (2, "c3", scaled, "repair", 12, "do not close"), (2, "k0", scaled, "lambda", 10, "one twentieth"), (2, "c3", dropped, "feedback 7", 0, "number of rows of c3"), (2, "s1", dropped, "ROWS", 0, "head or end of s1"),
    (2, "k2", scaled, "mu", 0, "one multiplier"), (2, "s0", scaled, "part_curvature", 0, "sum of its parts"), (2, "i2", scaled, "feedback 2", 0, "sum of its parts"),
)
CODE = (  # program, old, new, end of the message
    ("average141.py", "9 ** 7, 173", "9 ** 6, 173", "room"), ("average141.py", "fr(1, 15 * RR)", "fr(1, 16 * RR)", "one twentieth"), ("average141.py", "fr(1, 20 * RS)", "fr(1, 22 * RS)", "one twentieth"),
    ("average141.py", "+ mul(o[\"VS\"], F0)", "+ mul(8 * o[\"VS\"], F0)", "room"),
    ("own141.py", "BETA = 4782969", "BETA = 531441", "do not close"), ("own141.py", "15 * 173 * b", "16 * 173 * b", "one twentieth"), ("own141.py", "20 * 205 * b", "22 * 205 * b", "one twentieth"),
)
SUMS = (  # damage to one of the C programs, small box: (program, kind, old, new, row that has to change)
    ("response141.c", "k2", "sn[4]={1,1,-1,-1}", "sn[4]={1,1,1,-1}", "PARTS first"), ("response141.c", "k2", "acc[fz[m]]-=la*kq[m];", "acc[fz[m]]+=la*kq[m];", "PARTS first"),
    ("response141.c", "k2", "if(j<i) KS[e[i]][e[j]]+=", "if(j<i) KS[e[i]][e[j]]-=", "PARTS first"), ("response141.c", "k2", "z[fl[f][e_]]-=(i128)G0[e_]*lam[f];", "z[fl[f][e_]]+=(i128)G0[e_]*lam[f];", "RESIDUAL"),
    ("response141.c", "k2", "A[C[bo[i]]]+=(i128)th*iabs(cu);", "", "A 7"), ("response141.c", "c3", "A[(int)lc[l]]+=z; pg+=z;", "pg+=z;", "A 3"), ("response141.c", "c3", "A[(int)lc[l]]+=(i128)z<<HS;", "", "A 7"),
    ("response141.c", "k2", "+(i128)4*th*km*sw;", ";", "PARTS second"), ("response141.c", "k2", "aw2[fl[f][crl[k]]]+=vf[f];", "aw2[fl[f][crl[k]]]+=0;", "NORM2"),
    ("sums141.c", "k2", "SG[4]={1,1,-1,-1}", "SG[4]={1,1,1,-1}", "part_first"), ("sums141.c", "k2", "acc[pos[g][e]]-=(Y)la", "acc[pos[g][e]]+=(Y)la", "part_first"), ("sums141.c", "k2", "order[a][b]+=(j<i?1:-1)", "order[a][b]+=(j<i?1:1)", "part_first"),
    ("response141.c", "k2", "i64 v_=sn[o[q_]]*sn[o[m]]*((m<q_?2:m==q_?1:0)*F);", "i64 v_=sn[o[q_]]*sn[o[m]]*((m<q_?2:m==q_?2:0)*F);", "PARTS first"), ("response141.c", "k2", "T2[v_][cp]+=Wb[boT[i]];", "", "T2 7 8"),
    ("sums141.c", "k2", "C2[cv][p]+=aw[u];", "", "cubic_w 7 8"), ("sums141.c", "k2", "if(k!=i) cur=minus_re(k<i?2:3,k<i?3:2,1);", "if(k!=i) cur=-minus_re(k<i?2:3,k<i?3:2,1);", "part_first"),
    ("sums141.c", "k2", "+w[4*(s+st[a])+b]-w[4*s+b]", "-w[4*(s+st[a])+b]+w[4*s+b]", "remainder"), ("sums141.c", "k2", "curved[c]+=(Y)th*ab(cu);", "", "feedback 7"), ("sums141.c", "c3", "A[(int)kl[l]]+=t; flowcost+=t;", "flowcost+=t;", "feedback 3"),
)


def main():
    jobs = int(sys.argv[1]) if len(sys.argv) > 1 else max(1, (os.cpu_count() or 1))
    for name, sha in FILES:
        need(digest((BOX / name).read_bytes()) == sha, "digest " + name)
    for name, sha in RECEIPTS:
        need(digest((ATLAS / name).read_bytes()) == sha, "digest " + name)
    frozen = {name.split("-")[3]: (ATLAS / name).read_bytes() for name, _ in RECEIPTS}
    print("REVIEW141|files=%d|receipts=%d|digests=as_frozen" % (len(FILES), len(RECEIPTS)))
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        code, out, why = python(BOX / "constants141.py", ROOT)
        need(code == 0 and out == frozen["CONSTANTS"], "constants " + why)
        (folder / "constants").write_bytes(out)
        code, out, why = python(BOX / "tables141.py", ROOT)
        need(code == 0 and digest(out) == TABLES, "tables " + why)
        (folder / "tables").write_bytes(out)
        constants_agree(folder)
        print("REVIEW141|constants=from_both_programs_of_Review_140|as_frozen=1|the_two_agree_to_one_part_in_2000=1")
        chains(folder, jobs)
        need(joined(folder / "1") == frozen["RESPONSES"], "sums of the first program")
        need(joined(folder / "2") == frozen["SUMS"], "sums of the second program")
        compare(folder)
        print("REVIEW141|kinds=%d|box=%s|background=1/%s|sums_of_both_programs=as_frozen|every_row_of_the_two_compared=1" % (len(KINDS), WIDTH, ANGLE))
        code, out, why = python(BOX / "average141.py", folder / "constants", folder / "1")
        need(code == 0 and out == frozen["AVERAGE"] and out.endswith(b"\nPASS\n"), "first closing program " + why)
        code, out, why = python(BOX / "own141.py", folder / "tables", folder / "2")
        need(code == 0 and out == frozen["OWN"] and out.endswith(b"\nACCEPTED\n"), "second closing program " + why)
        print("REVIEW141|averages=links_at_most_R/15_squares_at_most_r/20|first=PASS|second=ACCEPTED")
        refused = 0
        for chain, kind, change, key, factor, end in DATA:
            path = folder / str(chain) / (kind + ".txt")
            good = path.read_bytes()
            change(path, key, factor)
            code, _, why = python(*((BOX / "average141.py", folder / "constants", folder / "1") if chain == 1 else (BOX / "own141.py", folder / "tables", folder / "2")))
            path.write_bytes(good)
            need(code != 0 and why.endswith(end), "damage accepted or refused for another reason: %s %s: %s" % (kind, key, why))
            refused += 1
        for name, old, new, end in CODE:
            script = edited(folder, "damaged.py", BOX / name, old, new)
            code, _, why = python(script, *((folder / "constants", folder / "1") if name == "average141.py" else (folder / "tables", folder / "2")))
            need(code != 0 and why.endswith(end), "damage accepted or refused for another reason: %s: %s" % (old, why))
            refused += 1
        for old, new in (("c3 ", "c3 1\nc3 "), ("LOOSE ", "LOSE "), ("BLOCKGRAD ", "BLOCKGRAD 0\nX 1\nY ")):
            code, _, why = python(BOX / "average141.py", edited(folder, "damaged", folder / "constants", old, new), folder / "1")
            need(code != 0, "constants accepted: " + new)
            refused += 1
        print("REVIEW141|damaged_data_and_closing_programs_refused=%d" % refused)
        small, changed = {}, 0
        for kind in ("k2", "c3"):
            code, out, why = run(folder / "response", ANGLE, "2", kind, folder.joinpath(kind))
            need(code == 0, "small box: " + why)
            small["response141.c", kind] = out
            code, out, why = run(folder / "sums", ANGLE, kind, folder.joinpath(kind), folder / "tables")
            need(code == 0, "small box: " + why)
            small["sums141.c", kind] = out
        (folder / "x").mkdir()
        other = {"response141.c": "sums141.c", "sums141.c": "response141.c"}
        def table(text):
            (folder / "x" / "t").write_bytes(text)
            return values(folder / "x" / "t")
        for kind in ("k2", "c3"):
            need(differ(table(small["response141.c", kind]), table(small["sums141.c", kind])) == "", "small box: the two programs differ")
        itself = compared = 0
        for name, kind, old, new, key in SUMS:
            program = build(edited(folder, "damaged.c", BOX / name, old, new), folder / "damaged")
            code, out, _ = run(program, ANGLE, "2", kind) if name == "response141.c" else run(program, ANGLE, kind, folder.joinpath(kind), folder / "tables")
            need(code != 0 or table(out)[key] != table(small[name, kind])[key], "damage not noticed: " + old)
            changed += 1
            if code != 0:
                itself += 1
            else:
                good = table(small[other[name], kind])
                compared += differ(*((table(out), good) if name == "response141.c" else (good, table(out)))) != ""
        witness = (folder / "k2").read_bytes()
        (folder / "cut").write_bytes(witness[:-48])
        need(run(folder / "sums", ANGLE, "k2", folder / "cut", folder / "tables")[0] != 0 and run(folder / "sums", "2999", "k2", folder / "k2", folder / "tables")[0] != 0, "witness")
        print("REVIEW141|damaged_programs_for_the_sums=%d|refused_by_the_program_itself=%d|others_seen_by_the_other_program=%d|damaged_witness_refused=2" % (changed, itself, compared))
    print("REVIEW141_DONE|background_angle_le=1/3000|beta_at_least=9^7|average_of_a_link_le=R/15|average_of_a_square_le=r/20|measure=CUT_OFF_AT_THE_SET|fields_outside=NOT_TREATED|YM4_27S=OPEN|json=0")


if __name__ == "__main__":
    main()
