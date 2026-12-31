#!/usr/bin/env python3
"""Review 139: larger radii of convexity around small backgrounds, from two new window tables and a sharper lift; two gaps in earlier check programs closed.

window139.py and recon139.py check the tables at 1/48 and 1/60 without shared code; both take the second-order allowances from the note of Review 131.
radius139.py and own139.py compute the constants of Theorem 2 of Review 137 at five settings, again without shared code.  Here their inputs (angle, surplus,
room for the multiplier) are compared with the tables and with each other.  The estimates themselves are proved in the notes of Reviews 137 and 139, not here.

Two gaps in programs of earlier reviews are shown and closed: recon131, 133, 134 and 135 never tested that the free parameters are positive, and the test of the
background angle in own137.py had a factor 36 on the wrong side.  No result rests on either: all stored tables have positive parameters, and 1/43 passes the right test.

YM4-27S asks for a floor at the angle 1/30 and stays OPEN.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATLAS = ROOT / "docs" / "certificate-atlas"
BOX = ROOT / "tests" / "review139"
PROGRAMS = (
    ("window139.py", "651091e9f732ccdc0f4e19b2cba872fe6508f49438ec9faa6a233031d001eec0"),
    ("recon139.py", "7c385bf65d12c9513eea10575be9d68a88cc4d7edeea5adcf09afc96f980a34e"),
    ("radius139.py", "cc24627cea83a68fb7db9248b907f599cf8b69b2aa69985b142bcde4a5c0b94e"),
    ("own139.py", "d56788aab460a390705031628caee86d20b44fe389259632f9eb677da666769a"),
)
TABLES = (
    ("48", "table139_48.txt", "3a82fe48f083ea3dd84fc572bcd88debf9e68199f14fe4dee7427ff268265e67", 5886774509),
    ("60", "table139_60.txt", "1d08deca43ddcd95921dfe2f96ee425b2e67d7a2c237fb2de449042d79710a57", 8136652953),
)
RECEIPTS = (
    ("EXPECTED-YM4-R139-WINDOW-48-20261231.hbp", "278e501f976b7951a79990ff0551a8207a025393512769930d37f7aa5f93570e"),
    ("EXPECTED-YM4-R139-WINDOW-60-20261231.hbp", "2f8e36bcde0858abd7fd60632d32d4cf6e99d1f649593187cb9cf2d5d5b4421d"),
    ("EXPECTED-YM4-R139-RECON-48-20261231.hbp", "eb688425e0c409ac9b35ce713d7c32c8ae12b3ddbe7396c05ae83fb7bb897070"),
    ("EXPECTED-YM4-R139-RECON-60-20261231.hbp", "836a7472db3406beeae4bc0814bdacadd30669b370441d25e0dc9c2237230633"),
    ("EXPECTED-YM4-R139-RADIUS-20261231.hbp", "b788e3ecc49c1e06457ef84ce715c764cf1944a2809a5338776535657624aba4"),
    ("EXPECTED-YM4-R139-OWN-20261231.hbp", "ee692874891e9e56ef0ee729c367b80dc6f8ff329adbafa735fa6314c0c3d846"),
)
# earlier files this review uses or corrects; they stay as they are
EARLIER = (
    ("tests/review131/table131.txt", "d8d6f903c4c7fd277d5e09d5b25a714647314c218094807983d5bc5bb89b9581"),
    ("tests/review133/table133.txt", "0070583f56d93cdf3f1c34b756b1865f1fbb92922c4a019c5598b0715a46685a"),
    ("tests/review134/table134.txt", "634385014a3c19afab517ac30933b58c67938184c13ab387cb3a4ca267baf716"),
    ("tests/review135/table135.txt", "643654f2b02bdedc10a907e37df46e473ad71db3bbc13b11e3bf9b5c772c7212"),
    ("tests/review134/recon134.py", "cdbd25c2aafccf2dccf545a3e4733442c4586c4e436ea28adbbd269f82d94704"),
    ("tests/review137/own137.py", "4a5cd9b7c87d4e0bcdb74efaf1d791911ba503feb506a4293fe6cdb4b997de5f"),
)
# setting: angle of the table, surplus used (over 10^4), cap on |a|, radius, background, floors (all as 1/n), bound of D^2 log J, least coupling
SETTINGS = (
    ("36", 36, 25, 1000, 1034, 43, 100, 1000, 239, 1000000),
    ("48near", 48, 588, 400, 432, 93, 20, 40, 270, 100000),
    ("48far", 48, 588, 283, 315, 150, 20, 40, 290, 100000),
    ("60near", 60, 813, 360, 392, 180, 10, 20, 270, 100000),
    ("60far", 60, 813, 276, 307, 480, 10, 20, 290, 100000),
)
POSITIVE = ("amplitudes", "edges", "lends", "mean amplitude", "reference", "curls")
# damage to the constants: (program, setting, old, new, label).  Refused, or the output differs from the receipt.
MUTATIONS = (
    ("radius139.py", "48far", "283, 315, 150,", "283, 315, 149,", "background 1/149 at 1/48"),
    ("radius139.py", "48far", "283, 315, 150,", "283, 314, 150,", "radius 1/314 at 1/48"),
    ("radius139.py", "60far", "276, 307, 480,", "276, 306, 480,", "radius 1/306 at 1/60"),
    ("radius139.py", "60far", "276, 307, 480,", "276, 307, 450,", "background 1/450 at 1/60"),
    ("radius139.py", "36", "1000, 1034, 43,", "1000, 1033, 43,", "radius 1/1033 at 1/36"),
    ("radius139.py", "36", "1000, 1034, 43,", "1000, 1034, 42,", "background 1/42 at 1/36"),
    ("radius139.py", "48far", "LIFT = Z + (LEN2 * Z * Z)", "LIFT = Z + (LEN2 * X * Z * 2)", "the lift of Review 137"),
    ("radius139.py", "48far", "+ 8 * Q(*SURPLUS)", "+ 1 * Q(*SURPLUS)", "one window for an internal link"),
    ("radius139.py", "60far", "c = (3 * GRAD[l] * X * X).up()", "c = 0", "loss of second order forgotten"),
    ("radius139.py", "60far", "SURPLUS, H_, R_, B_, F_IN, F_CR, K_, B0 = SETTINGS", "SURPLUS, H_, R_, B_, F_CR, F_IN, K_, B0 = SETTINGS", "floors exchanged"),
    ("radius139.py", "48far", "Q(11, 10) * MU_U", "Q(21, 20) * MU_U", "room 21/20 for the multiplier"),
    ("radius139.py", "36", "need(A_ >= 36,", "need(A_ >= 37,", "guard of the angle"),
    ("own139.py", "48far", "283, 315, 150,", "283, 315, 149,", "background 1/149 at 1/48"),
    ("own139.py", "48far", "283, 315, 150,", "283, 314, 150,", "radius 1/314 at 1/48"),
    ("own139.py", "60far", "276, 307, 480,", "276, 306, 480,", "radius 1/306 at 1/60"),
    ("own139.py", "60far", "276, 307, 480,", "276, 307, 450,", "background 1/450 at 1/60"),
    ("own139.py", "36", "1000, 1034, 43,", "1000, 1033, 43,", "radius 1/1033 at 1/36"),
    ("own139.py", "36", "1000, 1034, 43,", "1000, 1034, 42,", "background 1/42 at 1/36"),
    ("own139.py", "60far", "8 * (SPARE * FINE // 10000)", "1 * (SPARE * FINE // 10000)", "one window for an internal link"),
    ("own139.py", "48far", "turn = [2 * share(", "turn = [1 * share(", "frame of a link halved"),
    ("own139.py", "48far", "extra = 4 * (198 * big + 54 * delta)", "extra = 4 * (99 * big + 54 * delta)", "squares with two crossing links"),
    ("own139.py", "60far", "row += abs(", "row += 2 * unit * unit + abs(", "remainder of the factor"),
)
# damage to a table or to the first window program at 1/48: (program or None, old, new, end of the message)
WINDOW = (
    (None, "surplus|5886774509", "surplus|6186774509", "window"),
    (None, "surplus|5886774509", "surplus|-5886774509", "window"),
    (None, "squares|1000000 ", "squares|1000001 ", "face share"),
    (None, "reference|20 1000", "reference|60 1000", "window"),
    ("window139.py", "rat(11, 10)", "rat(13, 10)", "window"),
    ("window139.py", "SIGN = (1, 1, -1, -1)", "SIGN = (1, 1, 1, -1)", "oriented square"),
    ("window139.py", "word[-1] == (e, -s)", "word[-1] == (e, s)", "second moment"),
)


def need(ok, label):
    if not ok:
        raise ValueError(label)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(script, *arguments, optimize=False):
    out = subprocess.run([sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)] + list(map(str, arguments)), capture_output=True, timeout=7200)
    return out.returncode, out.stdout, out.stderr.decode().rstrip()


def lines(path):
    out = {}
    for row in path.read_text(encoding="utf-8").split("\n"):
        name, bar, rest = row.partition("|")
        if bar:
            out[name] = rest
    return out


def parameters():
    """every free parameter t of 2|x||y| <= t|x|^2 + |y|^2/t in every stored table is positive"""
    count = 0
    for path in [ROOT / name for name, _ in EARLIER[:4]] + [BOX / name for _, name, _, _ in TABLES]:
        rows = lines(path)
        for name in POSITIVE:
            values = [int(t) for t in rows[name].split()]
            need(values and min(values) > 0, "positive " + name + " in " + path.name)
            count += len(values)
    print("R139_PARAMETERS|tables=6|numbers=%d|all_positive=YES|results_that_fall=NONE|json=0" % count, flush=True)


def inputs():
    """the constants use what the tables certify, and both programs use the same settings"""
    certified = {36: int(lines(ROOT / EARLIER[2][0])["surplus"])}
    for angle, name, _, surplus in TABLES:
        certified[int(angle)] = int(lines(BOX / name)["surplus"])
        need(certified[int(angle)] == surplus, "surplus of " + name)
    first, second = [(BOX / name).read_text(encoding="utf-8") for name in ("radius139.py", "own139.py")]
    for name, angle, surplus, cap, radius, back, inner, cross, dens, beta in SETTINGS:
        need(surplus * 10 ** 7 <= certified[angle], "surplus used at " + name)
        need(cap * back >= angle * (cap + 4 * back), "angle budget at " + name)
        mark = '"%s": (%d, %s, %d, %d, %d, %d, %d, %d, %d, %d)' % (name, angle, angle == 36, surplus, cap, radius, back, inner, cross, dens, beta)
        need(second.count(mark) == 1, "setting of own139.py " + name)
        charge, used = ("(12769, 1080000)", "(1, 400)") if angle == 36 else ("(0, 1)", "(%d, 10000)" % surplus)
        mark = '"%s": (%d, %s, %s, %d, %d, %d, (1, %d), (1, %d), %d, 10 ** %d)' % (name, angle, charge, used, cap, radius, back, inner, cross, dens, len(str(beta)) - 1)
        need(first.count(mark) == 1, "setting of radius139.py " + name)
    for name, mark in (("window139.py", "rat(11, 10)"), ("recon139.py", "* kd * 11, 10 ** 5 * A0 ** 3 * kn)"), ("radius139.py", "Q(11, 10) * MU_U"), ("own139.py", "11 * (mu - 1000) // 10")):
        need((BOX / name).read_text(encoding="utf-8").count(mark) == 1, "room 11/10 in " + name)
    print("R139_INPUTS|settings=5|surplus_used_at_most_certified=YES|angle_budget=EXACT|room_for_the_multiplier=11/10_IN_FOUR_PROGRAMS|json=0", flush=True)


def constants(receipts):
    for prog, rec in (("radius139.py", RECEIPTS[4][0]), ("own139.py", RECEIPTS[5][0])):
        whole = b""
        for setting in SETTINGS:
            code, out, _ = run(BOX / prog, setting[0])
            need(code == 0, "replay %s %s" % (prog, setting[0]))
            receipts[prog, setting[0]] = out
            whole += out
        need(whole == (ATLAS / rec).read_bytes(), "receipt " + rec)
        for name in ("48far", "60far"):
            code, out, _ = run(BOX / prog, name, optimize=True)
            need(code == 0 and out == receipts[prog, name], "replay -O %s %s" % (prog, name))
    print("R139_CONSTANTS|programs=2|shared_code=NONE|settings=5|receipts_byte_identical=YES|json=0", flush=True)
    refused = other = 0
    for name, setting, old, new, label in MUTATIONS:
        source = (BOX / name).read_text(encoding="utf-8")
        need(source.count(old) == 1, "mutation site " + name + " " + old)
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "bad.py"
            bad.write_text(source.replace(old, new), encoding="utf-8")
            code, out, err = run(bad, setting)
        need(code == 0 or "Error: " in err.split("\n")[-1], "crash instead of a refusal: " + label)
        need(code != 0 or out != receipts[name, setting], "not noticed: " + name + " " + label)
        refused += code != 0
        other += code == 0
    need(refused + other == len(MUTATIONS), "control count")
    print("R139_CONTROLS|mutations_of_the_constants=%d|refused=%d|output_differs=%d|unnoticed=0|json=0" % (len(MUTATIONS), refused, other), flush=True)


def forged(text):
    """curls negative, and a surplus of one half that is false already for the flat field"""
    rows = text.split("\n")
    out = []
    for row in rows:
        if row.startswith("curls|"):
            row = "curls|" + " ".join(["-1000000000"] * 15)
        elif row.startswith("surplus|"):
            row = "surplus|50000000000"
        out.append(row)
    need(sum(a != b for a, b in zip(rows, out)) == 2, "two lines changed")
    return "\n".join(out)


def gaps():
    with tempfile.TemporaryDirectory() as tmp:
        place = Path(tmp)
        source = (ROOT / EARLIER[5][0]).read_text(encoding="utf-8")
        old = "sure(1000 * 36 * 43 >= 36 * (1000 + 4 * 43), \"angle budget\")"
        need(source.count(old) == 1, "angle test of own137.py")
        need(1000 * 43 >= 36 * (1000 + 4 * 43) and 1000 * 10 < 36 * (1000 + 4 * 10), "1/43 passes the right test and 1/10 does not")
        (place / "old.py").write_text(source.replace(old, old.replace("43", "10")), encoding="utf-8")
        need(run(place / "old.py")[0] == 0, "the old test accepts 1/10")
        source = (BOX / "own139.py").read_text(encoding="utf-8")
        need(source.count("1000, 1034, 43,") == 1, "setting 36")
        (place / "new.py").write_text(source.replace("1000, 1034, 43,", "1000, 1034, 10,"), encoding="utf-8")
        code, _, err = run(place / "new.py", "36")
        need(code != 0 and err.endswith("Error: angle budget"), "the repaired test refuses 1/10")
        print("R139_GAP_1|program=own137.py|angle_test=FACTOR_36_TOO_WEAK|background_1/10:OLD_TEST_ACCEPTS,NEW_TEST_REFUSES|background_1/43:PASSES_THE_RIGHT_TEST|json=0", flush=True)
        (place / "f48.txt").write_text(forged((BOX / TABLES[0][1]).read_text(encoding="utf-8")), encoding="utf-8")
        code, _, err = run(BOX / "recon139.py", place / "f48.txt", "48")
        need(code != 0 and err.endswith("Error: positive parameters"), "recon139.py refuses the forged table")
        code, _, err = run(BOX / "window139.py", place / "f48.txt", "48", "--window-only")
        need(code != 0 and "Error: " in err, "window139.py refuses the forged table")
        source = (BOX / "recon139.py").read_text(encoding="utf-8")
        guard = [row for row in source.split("\n") if '"positive parameters"' in row]
        need(len(guard) == 1, "one guard")
        (place / "open.py").write_text(source.replace(guard[0] + "\n", ""), encoding="utf-8")
        code, out, _ = run(place / "open.py", place / "f48.txt", "48")
        need(code == 0 and b"window positive with 50000000000/10^11" in out, "without the guard the forged table passes")
        (place / "f36.txt").write_text(forged((ROOT / EARLIER[2][0]).read_text(encoding="utf-8")), encoding="utf-8")
        code, _, _ = run(ROOT / EARLIER[4][0], place / "f36.txt")
        need(code == 0, "recon134.py accepts negative parameters")
    print("R139_GAP_2|programs=recon131,recon133,recon134,recon135|sign_of_the_free_parameters=NOT_TESTED|table_with_negative_parameters:recon134_ACCEPTS|forged_surplus_1/2_at_1/48:recon139_REFUSES,window139_REFUSES"
          ",recon139_WITHOUT_ITS_GUARD_ACCEPTS|json=0", flush=True)


def tables():
    for angle, name, _, surplus in TABLES:
        for prog, kind in (("window139.py", "WINDOW"), ("recon139.py", "RECON")):
            code, out, _ = run(BOX / prog, BOX / name, angle)
            need(code == 0 and out == (ATLAS / ("EXPECTED-YM4-R139-%s-%s-20261231.hbp" % (kind, angle))).read_bytes(), "replay %s %s" % (prog, angle))
        print("R139_TABLE|angle=1/%s|reference_share=1/50|surplus=%d/10^11|programs=2|shared_code=NONE|receipts_byte_identical=YES|json=0" % (angle, surplus), flush=True)
    text = (BOX / TABLES[0][1]).read_text(encoding="utf-8")
    for prog, old, new, message in WINDOW:
        source = (BOX / "window139.py").read_text(encoding="utf-8")
        need((text if prog is None else source).count(old) == 1, "site " + old)
        with tempfile.TemporaryDirectory() as tmp:
            script, table = Path(tmp) / "bad.py", Path(tmp) / "bad.txt"
            script.write_text(source if prog is None else source.replace(old, new), encoding="utf-8")
            table.write_text(text.replace(old, new) if prog is None else text, encoding="utf-8")
            code, _, err = run(script, table, "48", "--window-only")
        need(code != 0 and err.endswith("Error: " + message), "window damage " + new + " " + err[-200:])
    print("R139_TABLE_CONTROLS|damages=%d|refused=%d|json=0" % (len(WINDOW), len(WINDOW)), flush=True)


def main():
    need(sys.argv[1:] == [], "no arguments")
    for name, want in PROGRAMS:
        need(digest(BOX / name) == want, "pin " + name)
    for _, name, want, _ in TABLES:
        need(digest(BOX / name) == want, "pin " + name)
    for name, want in RECEIPTS:
        need(digest(ATLAS / name) == want, "pin " + name)
    for name, want in EARLIER:
        need(digest(ROOT / name) == want, "pin " + name)
    print("R139_PINS|programs=4|tables=2|receipts=6|earlier_files=6|tables_found_by=NUMERICAL_SEARCH_OUTSIDE_THIS_REPOSITORY|json=0", flush=True)
    parameters()
    inputs()
    constants({})
    gaps()
    tables()
    print("R139_THEOREM|T2=STRICT_CONVEXITY|table_1/36:background_1/43,radius_1/1034,floors_1/100,1/1000|table_1/48:background_1/93,radius_1/432_AND_background_1/150,radius_1/315,floors_1/20,1/40"
          "|table_1/60:background_1/180,radius_1/392_AND_background_1/480,radius_1/307,floors_1/10,1/20|T3=LOG_CONCAVE_FROM_BETA_1000000_AT_1/36_AND_100000_AT_1/48,1/60|json=0")
    print("R139_ORIGIN|sharper_lift=FOUND_BY_ANOTHER_AI_SYSTEM_OF_THE_OWNER,DERIVED_AGAIN_BY_A_SECOND_AI_AGENT|evidence=WRITTEN_PROOF_WITH_INTEGER_CERTIFICATES|second_reader=READ_THE_DRAFT_20261231,NOT_THESE_PROGRAMS"
          "|human_review=NONE|external_review=NONE|json=0")
    print("R139_SCOPE|no_status_change=YES|node=YM4-LARGER-RADIUS-R139|YM4-27S=OPEN_AT_1/30|YM4-27=OPEN|YM4-Q10=OPEN|fields_outside_the_radius=NOT_TREATED|coupling_9^7=NOT_REACHED"
          "|checked_range_in_beta=UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
