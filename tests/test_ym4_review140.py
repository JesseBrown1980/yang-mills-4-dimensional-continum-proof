#!/usr/bin/env python3
"""Review 140: a convex set, cut out by single links and by squares, that holds eight standard deviations of every component of each of them, for the measure cut off there
at the coupling 9^7.

window140.py and recon140.py check the window table at 1/72 without shared code and find, each in its own way, how much a single link and a single square of
one window can fluctuate.  set140.py and own140.py compute all constants of the note from these numbers, again without shared code.  Here the two lists of
945 numbers are compared, the settings of the programs are compared with each other and with the table, and damaged copies are tried.  The estimates themselves
are proved in the note, not here.  The first copy of a bound is always the program's own: a damage has to be refused or to change the output.

YM4-27S asks for a floor at the angle 1/30 and stays OPEN.  Fields outside the set are not treated.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATLAS = ROOT / "docs" / "certificate-atlas"
BOX = ROOT / "tests" / "review140"
FILES = (
    ("window140.py", "5ddc9e6dd0f043ecade706e56dcfc26d5e141514801ef7a12574830e6414d275"),
    ("recon140.py", "12f755cdf121b8b8aeddab2224c3088b04c48cf84787f75d2910e691cbf8eed9"),
    ("set140.py", "87e8dc96bd8bdff1e1cade0b52a4e0eefe99673a0ceb7808a823f6514260b4af"),
    ("own140.py", "647eb5d092989cbfa90952b8ac317027a7004a18213acbaea7ce068fce5443af"),
    ("table140.txt", "dbec1c0559150d14c87da90a2c00cebe5cc7f87c015160cb04f482ca1e7d7ee2"),
)
RECEIPTS = (
    ("EXPECTED-YM4-R140-WINDOW-20261231.hbp", "1e90151ff660ca11a49cf75c591064bd1a78f4544acf8342852bf171a82d4162"),
    ("EXPECTED-YM4-R140-RECON-20261231.hbp", "3a27dc4b460ce3357f67d29b632d126d928def8f0a8b9bf8a91c1a62f450c416"),
    ("EXPECTED-YM4-R140-SET-20261231.hbp", "b14eb1c7b0f2118f53a54c2fc847c430e6aeeca8e5262b80f6b78cf0eec3946f"),
    ("EXPECTED-YM4-R140-OWN-20261231.hbp", "2acfb77ea0a8b1293ab430c0c4d65417c706ad6cb06cfb648136a395b4cce677"),
)
BUDGET = ("550", "250")
SURPLUS = 9948058179
POSITIVE = ("amplitudes", "edges", "lends", "mean amplitude", "reference", "curls")
# (program, old, new, label): refused, or the output differs from the receipt
MUTATIONS = (
    ("set140.py", "SEC = 2 * X * X", "SEC = 0 * X", "second order of a square"),
    ("set140.py", "4 * dB * X + 4 * Y", "4 * dB * X", "corner: the correction of four links"),
    ("set140.py", "SINGLE * ANG_CORNER", "0 * ANG_CORNER", "multiplier: corners"),
    ("set140.py", "4 * len(PAIRS) * X))", "0 * X))", "multiplier: change of the two velocities"),
    ("set140.py", "Q(max(MOVE), UNIT) + norm(SHIFT)", "norm(SHIFT)", "change of slice: the projection"),
    ("set140.py", "+ norm(SHIFT)", "", "change of slice: the frames"),
    ("set140.py", "S_IN, S_CR = 8 * BI, BC", "S_IN, S_CR = 9 * BI, BC", "nine windows for a link"),
    ("set140.py", "EXTRA = DENS.over(BETA)", "EXTRA = Q(0)", "density forgotten"),
    ("set140.py", "+ (8 * X + 4 * dB) * (SC + YF)", "", "corner: transport"),
    ("set140.py", "LOOSE = Y4 + 2 * d", "LOOSE = 2 * d", "corner: four faces"),
    ("set140.py", "X * (4 * SC + 4 * SI + 4 * YF)", "0 * X", "square at a face: transport"),
    ("set140.py", "root_up(kap) + frame_loss(x, a, b)", "root_up(kap)", "square at a face: frames"),
    ("set140.py", "(deviation(*e) + 2 * deviation(*f)) if first", "deviation(*e) if first", "carried velocity"),
    ("set140.py", "(X * X * s1).over(F_IN)", "Q(0)", "link: slice and lift"),
    ("set140.py", "MEAN_MOVE = X +", "MEAN_MOVE = 0 *", "injectivity"),
    ("set140.py", "- 2 * SLIDE * X)", ")", "loss of first order"),
    ("own140.py", "bend = 2 * times(X, X)", "bend = 0", "second order of a square"),
    ("own140.py", "low_angle + r_square + bend + 4 * Y", "low_angle + r_square + bend", "corner: the correction of four links"),
    ("own140.py", "54 * corner_angle +", "0 * corner_angle +", "multiplier: corners"),
    ("own140.py", "198 * step + 216 * X", "198 * step", "multiplier: change of the two velocities"),
    ("own140.py", "slide = max(turn) + root", "slide = 0 + root", "change of slice: the projection"),
    ("own140.py", "speed = X + cdiv(81 * X, 20)", "speed = X", "injectivity"),
    ("own140.py", "cdiv(dens, BETA)", "0", "density forgotten"),
    ("own140.py", "+ share(faces8[0][l], alpha)", "", "link: the lift"),
    ("own140.py", "slack = y_four +", "slack =", "corner: four faces"),
    ("own140.py", "d_ += 2 * drift(*nxt)", "d_ += 0", "carried velocity"),
    ("own140.py", "t = 2 * times(delta, gen[z])", "t = 0", "square: the generator"),
    ("own140.py", "+ max(ring(t) for t in seen8)", "", "square inside: frames"),
    ("own140.py", "sum(FINE * FINE // t for t in ks)", "sum(2 * FINE * FINE // t for t in ks)", "sixteen windows"),
    ("own140.py", "weight = [times(3 *", "weight = [times(1 *", "loss of second order"),
    ("own140.py", "i // 2 != j // 2", "i // 2 == j // 2", "wrong pair of faces"),
)
# cases in which a guard has to refuse: (program, old, new, end of the message)
GUARDS = (
    ("set140.py", "360, 173, 205,", "360, 173, 120,", "angles stay below the angle of the table"),
    ("set140.py", "360, 173, 205,", "300, 173, 205,", "multiplier"),
    ("set140.py", "205, 900, 60,", "205, 1300, 60,", "floors"),
    ("set140.py", "360, 173, 205,", "360, 183, 205,", "eight standard deviations"),
    ("set140.py", "360, 173, 205,", "360, 173, 216,", "eight standard deviations"),
    ("set140.py", "9 ** 7\n", "9 ** 7 * 9 // 10\n", "eight standard deviations"),
    ("set140.py", "turn, Q(81, 10) * X)", "turn, Q(79, 10) * X)", "condition: turn 81/10"),
    ("set140.py", "MEAN_MOVE = X +", "MEAN_MOVE = 30 * X +", "injective"),
    ("set140.py", "XA = Q(XA.up(TEN12) + 1, TEN12)", "XA = R", "the lift stays inside"),
    ("set140.py", "FRAME = [d * Q(250, 249)", "FRAME = [12 * d * Q(250, 249)", "frame equation"),
    ("set140.py", "norm(KP) * X * Q(11, 10)", "norm(KP) * X * Q(300, 10)", "block operator"),
    ("own140.py", "+ 1000\nalpha", "- 10 ** 6\nalpha", "lift"),
    ("own140.py", "near_one = [fixed(", "near_one = [12 * fixed(", "row sums"),
    ("own140.py", "X, fixed(11, 10))", "X, fixed(300, 10))", "divisor"),
    ("own140.py", "360, 173, 205,", "360, 173, 120,", "angles below the table"),
    ("own140.py", "360, 173, 205,", "300, 173, 205,", "multiplier"),
    ("own140.py", "205, 900, 60,", "205, 1300, 60,", "floors"),
    ("own140.py", "360, 173, 205,", "360, 183, 205,", "eight deviations"),
    ("own140.py", "360, 173, 205,", "360, 173, 216,", "eight deviations"),
    ("own140.py", "4782969\n", "4304672\n", "eight deviations"),
    ("own140.py", "speed = X +", "speed = 30 * X +", "injective"),
)
# the output of a window program that says something else about its table: (program, old, new, end of the message)
SOURCES = (
    ("set140.py", "allowance 960/1000", "allowance 900/1000", "multiplier"),
    ("set140.py", "|angle 1/72|", "|angle 1/80|", "the window program accepts the table"),
    ("set140.py", "MULTIPLIER splitting accepted\n", "", "splittings"),
    ("set140.py", "CLASS 7 squares=48 splittings accepted\n", "", "splittings"),
    ("set140.py", "PASS angle", "NO angle", "the window program accepts the table"),
    ("set140.py", "BUDGETS|550 250", "BUDGETS|400 250", "floors"),
    ("set140.py", "END|459 486", "END|459 485", "constants of the window"),
    ("own140.py", "allowance 960/1000", "allowance 900/1000", "multiplier"),
    ("own140.py", "class 7: 48 faces, both candidates hold\n", "", "the window program accepts the table"),
    ("own140.py", "ACCEPTED angle", "REFUSED angle", "the window program accepts the table"),
    ("own140.py", "END|459 486", "END|459 485", "constants of the windows"),
)
# damage to the table or to the first window program: (program or None, old, new, end of the message)
WINDOW = (
    (None, "surplus|9948058179", "surplus|10248058179", "window"),
    (None, "surplus|9948058179", "surplus|-9948058179", "window"),
    (None, "squares|1000000 ", "squares|1000001 ", "face share"),
    (None, "reference|2 1000", "reference|42 1000", "window"),
    ("window140.py", "ALLOW = 960 ", "ALLOW = 3000 ", "window"),
    ("window140.py", "SIGN = (1, 1, -1, -1)", "SIGN = (1, 1, 1, -1)", "oriented square"),
    ("window140.py", "word[-1] == (e, -s)", "word[-1] == (e, s)", "second moment"),
)


def need(ok, label):
    if not ok:
        raise ValueError(label)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(script, *arguments, optimize=False):
    out = subprocess.run([sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)] + list(map(str, arguments)), capture_output=True, timeout=7200)
    return out.returncode, out.stdout, out.stderr.decode().rstrip()


def numbers(text):
    """the constants of links and squares printed by a window program"""
    out, closed = {}, False
    for row in text.split("\n"):
        part = row.split("|")
        if part[0] in ("LINK", "SQUARE"):
            need(tuple(part[:-1]) not in out, "a constant twice")
            out[tuple(part[:-1])] = int(part[-1])
        elif part[0] == "BUDGETS":
            need(part[1].split() == list(BUDGET), "budgets")
        elif part[0] == "END":
            closed = part[1] == "459 486"
    need(closed and len(out) == 945, "945 constants")
    return out


def inputs():
    rows = {}
    for row in (BOX / "table140.txt").read_text(encoding="utf-8").split("\n"):
        name, bar, rest = row.partition("|")
        if bar:
            rows[name] = rest
    need(int(rows["surplus"]) == SURPLUS and rows["reference"].split() == ["2", "1000"], "surplus and reference share")
    need(all(min(map(int, rows[name].split())) > 0 for name in POSITIVE), "positive parameters")
    first, second = [numbers((ATLAS / name).read_text(encoding="utf-8")) for name, _ in RECEIPTS[:2]]
    need(set(first) == set(second), "the same links and squares")
    need(all(abs(first[k] - second[k]) * 1000 <= first[k] for k in first), "the two lists agree to one part in a thousand")
    crossing = [v for k, v in second.items() if k[0] == "LINK" and k[1].split()[0] == "1" and k[2] == "0"]
    need(len(crossing) == 27, "crossing links")
    for name, mark in (("window140.py", "ALLOW = 960 "), ("recon140.py", "MOST = 960\n"), ("set140.py", "= 360, 173, 205, 900, 60, 9 ** 7"), ("own140.py", "= 360, 173, 205, 900, 60, 4782969")):
        need((BOX / name).read_text(encoding="utf-8").count(mark) == 1, "setting of " + name)
    need(9 ** 7 == 4782969, "the same coupling")
    for name, _ in RECEIPTS[:2]:
        head = "TABLE|%s|angle 1/72|allowance 960/1000" % dict(FILES)["table140.txt"]
        need((ATLAS / name).read_text(encoding="utf-8").split("\n").count(head) == 1, "table of " + name)
    print("R140_INPUTS|constants_of_one_window=945|programs=2|agree_to=1/1000|largest_on_a_crossing_link=%d,%d_OVER_10^6|surplus=%d/10^11|allowance_for_the_multiplier=960/1000,READ_FROM_THE_OUTPUT_OF_THE_WINDOW_PROGRAMS|json=0"
          % (max(v for k, v in first.items() if k in second and k[0] == "LINK" and k[1].split()[0] == "1" and k[2] == "0"), max(crossing), SURPLUS), flush=True)


def constants():
    good = {}
    for prog, source, rec in (("set140.py", 0, 2), ("own140.py", 1, 3)):
        for optimize in (False, True):
            code, out, _ = run(BOX / prog, ATLAS / RECEIPTS[source][0], optimize=optimize)
            need(code == 0 and out == (ATLAS / RECEIPTS[rec][0]).read_bytes(), "replay " + prog)
        good[prog] = ATLAS / RECEIPTS[source][0], out
    print("R140_CONSTANTS|programs=2|shared_code=NONE|receipts_byte_identical=YES|json=0", flush=True)
    refused = other = 0
    for name, old, new, label in MUTATIONS:
        source = (BOX / name).read_text(encoding="utf-8")
        need(source.count(old) == 1, "mutation site " + name + " " + old)
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "bad.py"
            bad.write_text(source.replace(old, new), encoding="utf-8")
            code, out, err = run(bad, good[name][0])
        need(code == 0 or "Error: " in err.split("\n")[-1], "crash instead of a refusal: " + label)
        need(code != 0 or out != good[name][1], "not noticed: " + name + " " + label)
        refused += code != 0
        other += code == 0
    print("R140_CONTROLS|mutations_of_the_constants=%d|refused=%d|output_differs=%d|unnoticed=0|json=0" % (len(MUTATIONS), refused, other), flush=True)
    for rows, damaged in ((GUARDS, True), (SOURCES, False)):
        for name, old, new, message in rows:
            source, given = (BOX / name).read_text(encoding="utf-8"), good[name][0].read_text(encoding="utf-8")
            need((source if damaged else given).count(old) == 1, "site " + name + " " + old)
            with tempfile.TemporaryDirectory() as tmp:
                script, text = Path(tmp) / "bad.py", Path(tmp) / "bad.txt"
                script.write_text(source.replace(old, new) if damaged else source, encoding="utf-8")
                text.write_text(given if damaged else given.replace(old, new), encoding="utf-8")
                code, _, err = run(script, text)
            need(code != 0 and err.endswith("Error: " + message), "guard: " + name + " " + message + " " + err[-200:])
    print("R140_GUARDS|cases_in_which_a_guard_has_to_refuse=%d|all_refused=YES|outputs_of_the_window_programs_with_a_change=%d_REFUSED|json=0" % (len(GUARDS), len(SOURCES)), flush=True)


def table():
    for prog, rec in (("window140.py", 0), ("recon140.py", 1)):
        code, out, _ = run(BOX / prog, BOX / "table140.txt", "72", *BUDGET)
        need(code == 0 and out == (ATLAS / RECEIPTS[rec][0]).read_bytes(), "replay " + prog)
    print("R140_TABLE|angle=1/72|reference_share=1/500|surplus=%d/10^11|programs=2|shared_code=NONE|receipts_byte_identical=YES|json=0" % SURPLUS, flush=True)
    text = (BOX / "table140.txt").read_text(encoding="utf-8")
    for prog, old, new, message in WINDOW:
        source = (BOX / "window140.py").read_text(encoding="utf-8")
        need((text if prog is None else source).count(old) == 1, "site " + old)
        with tempfile.TemporaryDirectory() as tmp:
            script, bad = Path(tmp) / "bad.py", Path(tmp) / "bad.txt"
            script.write_text(source if prog is None else source.replace(old, new), encoding="utf-8")
            bad.write_text(text.replace(old, new) if prog is None else text, encoding="utf-8")
            code, _, err = run(script, bad, "72", *BUDGET, "--window-only")
        need(code != 0 and err.endswith("Error: " + message), "window damage " + new + " " + err[-200:])
    source = (BOX / "window140.py").read_text(encoding="utf-8")
    need(source.count("need(quick or hermitian(m, ") == 1, "splitting of the multiplier")
    for allow in (960, 1000):                             # the table carries 960/1000 and not 1000/1000 of the sharper bound
        with tempfile.TemporaryDirectory() as tmp:
            script = Path(tmp) / "bad.py"
            script.write_text(source.replace("need(quick or hermitian(m, ", "need(hermitian(m, ").replace("ALLOW = 960 ", "ALLOW = %d " % allow), encoding="utf-8")
            code, _, err = run(script, BOX / "table140.txt", "72", *BUDGET, "--window-only")
        need((code == 0) == (allow == 960) and (code == 0 or err.endswith("Error: multiplier splitting")), "allowance %d" % allow)
    rows = text.split("\n")
    bad_rows = ["curls|" + " ".join(["-1000000000"] * 15) if r.startswith("curls|") else r for r in rows]
    need(sum(a != b for a, b in zip(rows, bad_rows)) == 1, "one line changed")
    with tempfile.TemporaryDirectory() as tmp:
        bad = Path(tmp) / "bad.txt"
        bad.write_text("\n".join(bad_rows), encoding="utf-8")
        code, _, err = run(BOX / "recon140.py", bad, "72", *BUDGET)
        need(code != 0 and err.endswith("Error: positive parameters"), "negative parameters")
    print("R140_TABLE_CONTROLS|damages=%d|refused=%d|json=0" % (len(WINDOW) + 2, len(WINDOW) + 2), flush=True)


def main():
    need(sys.argv[1:] == [], "no arguments")
    for name, want in FILES:
        need(digest(BOX / name) == want, "pin " + name)
    for name, want in RECEIPTS:
        need(digest(ATLAS / name) == want, "pin " + name)
    print("R140_PINS|programs=4|tables=1|receipts=4|table_found_by=NUMERICAL_SEARCH_OUTSIDE_THIS_REPOSITORY|json=0", flush=True)
    inputs()
    constants()
    table()
    print("R140_THEOREM|coupling_at_least=9^7|background_angles_at_most=1/360|set=LINKS_1/173_AND_FIRST_VARIATION_OF_SQUARES_1/205|on_the_set=STRICTLY_CONVEX,LOG_CONCAVE,INJECTIVE"
          "|every_component_of_every_link_and_square:standard_deviation_at_most_1/8_OF_THE_BOUND|measure=CUT_OFF_AT_THE_SET|coarse_side=EVEN_AT_LEAST_4|json=0")
    print("R140_ORIGIN|author=AI|second_reader=A_SECOND_AI_AGENT_OF_THE_SAME_KIND_20261231:DRAFT_CORRECT_AFTER_SMALL_REPAIRS,CORNER_CONSTANT_SHARPENED_BY_THAT_READER|evidence=WRITTEN_PROOF_WITH_INTEGER_CERTIFICATE"
          "|human_review=NONE|external_review=NONE|json=0")
    print("R140_SCOPE|no_status_change=YES|node=YM4-LINKS-AND-SQUARES-R140|YM4-27S=OPEN_AT_1/30|YM4-27=OPEN|YM4-Q10=OPEN|mean=NOT_BOUNDED|fields_outside_the_set=NOT_TREATED|all_links_at_once=NOT_TREATED"
          "|existence_of_the_background=ASSUMED|checked_range_in_beta=UNCHANGED|continuum_mass_gap=OPEN|json=0")

if __name__ == "__main__":
    main()
