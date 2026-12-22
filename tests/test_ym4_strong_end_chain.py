#!/usr/bin/env python3
"""Strong-end chain for 4D SU(2) Wilson theory, ranks 2-3 and the revised comparison: replay and independent checks.

Source: JesseBrown1980/Metatagging-data-for-a-Quantum-universe at main aac1b108287cf576aaf63f667dbcbccda35df2d1
(PRs #20, #21, #22, #23 and #24; each with replication targets frozen before its import and marked post-exploration).
PR #24 adds the corrected edition of Review 72: verify_page6.py, kept byte for byte, and ym4_range72_corrected.py,
which is ym4_range71.py with one coefficient changed from 125 to 150, as the forwarded replay.sh defines it.
Every file under tests/strong_end_chain/ is byte-identical to that source; pr22.py is a byte-identical copy of
ym4_rank3.py under the module name the two cross-check scripts import. Every receipt is byte-identical to the
source receipt. No file is ported or edited, and the no-float gate passes on all of them without exceptions.

What this test does, integers only:
  1. pins every checker and receipt by SHA-256;
  2. replays the eight standalone checkers, normally and with -O, and compares each output byte for byte with its
     receipt; replays the two --base modes (which rehash and replay the rank-2 checker beside them);
  3. runs the two cross-check scripts: compare72.py (the independent orbit construction against both lattice
     builders, 8 matrices) and spacetime72.py (182,272 physical time-weighted rows on the 8^4 torus);
  4. rederives, independently of the imported code:
     - the endpoint board from the receipts, with every weighted maximum compared to 1 by cross-multiplication;
     - that the orbit construction's peak fractions equal both lattice checkers' peaks (four endpoints each);
     - the rank-2 lift arithmetic 1 + 76*18*1000/3 = 456001 and 1 + 18*50*456001 = 410400901;
     - the survivor inverse gap 1/(1 - q) at 17/50 from the printed peak fraction;
     - the transfer rate floors 2(z - 1)/(z + 1) from the time weights z;
     - the Review 72 page 6 variance budget with the corrected coefficient 150 t^2/384 (the first edition printed
       125), below 52/10000 at all four endpoints, so the constant H and every matrix are unchanged;
     - that this budget equals verify_page6.py's and the corrected range checker's ceilings at every endpoint, that
       the corrected checker differs from ym4_range71.py in that one coefficient only, and that its receipt differs
       from the Review 72 receipt in the four variance ceilings only;
  5. rejects tampered inputs: a changed receipt byte, a changed pin, a mutated checker endpoint, the variance
     budget with a coefficient large enough to break it, verify_page6.py with the B = 4 coefficient, and the
     corrected checker with the cap lowered to 51/10000 (the uncorrected checker passes that cap).
The analysis behind these checkers is a written proof: AI-read throughout, and read by the user for rank 2 and for
the Review 72 note. It holds at fixed lattice spacing and says nothing about the continuum mass gap, which is OPEN.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHAIN = ROOT / "tests" / "strong_end_chain"
ATLAS = ROOT / "docs" / "certificate-atlas"
SOURCE_COMMIT = "aac1b108287cf576aaf63f667dbcbccda35df2d1"
CHECKERS = {
    "ym4_rank2.py": "8d493539b858d43a3a55765fd1e81943629e8304c16ffdde114391a8caaf127a",
    "ym4_followup69.py": "10cea6828d6982ffde62ae735d33d1efea51c2ce7cc6305ee153e00f25145bd6",
    "ym4_projection_lift.py": "f31d5e2a9734c01479241e8ddec8a28b8dbcafc200259e28364472eeac68454d",
    "ym4_rank3.py": "41d1e3ccf2779f2b046ae026d0625bcb8f5b3b6b155f114fcc4853fe7e15317e",
    "pr22.py": "41d1e3ccf2779f2b046ae026d0625bcb8f5b3b6b155f114fcc4853fe7e15317e",
    "ym4_range71.py": "4548a5eaa7defed56a8ff78d1eb249b3f53aa6d0bcb341af5f483b72b63e0389",
    "ym4_bridge72.py": "08b8e3da7d4536ccee6f72e74f2c369936d155910638977909cdd7ea600009d9",
    "compare72.py": "c6d693b7dcf91720d292942a79a320c989bf78d9115b0ac2269bd46b10cced22",
    "spacetime72.py": "1966448f3e6d2e69748fb46e87eede563a1c0ba0c8439ccf960a2017c048f7f0",
    "verify_page6.py": "00b22d3befb466580cb6874f4ab21e1237ddc6e4e7b9eff4d29a4346abde53a8",
    "ym4_range72_corrected.py": "404a627af1a88c32195ba8eb2225ec75898d189459b7ef88b5178194d9fb5f1a",
}
RECEIPTS = {
    "R2": ("EXPECTED-YM4-STRONG-R2-20261222.hbp", "2bf3f4566d2fd61fd28c798e00dec3cae64f0e77c17c64e6af3a7b21b4b08c3e"),
    "R69": ("EXPECTED-YM4-STRONG-R69-FOLLOWUP-20261222.hbp", "3bbbfd1bec3110868c685027f6ad97c7bcad36309b4caf073b824b12e5d791ea"),
    "LIFT": ("EXPECTED-YM4-STRONG-R69-LIFT-20261222.hbp", "f34b37dbbab5083833063835acffe92c485c206afa3d8d3f8f5c4123e7f215de"),
    "R3": ("EXPECTED-YM4-STRONG-R3-20261222.hbp", "f15a44f41fbb0b8373863874758d2ed4bd7b2b27bf88e232eaca4834b2cf8868"),
    "R72": ("EXPECTED-YM4-STRONG-R72-RANGE-20261222.hbp", "1bb4490d49595a34226cdbd5d4ef7ffb340fee9b485509b9c71c8cd57ae66a3b"),
    "BRIDGE": ("EXPECTED-YM4-STRONG-R72-BRIDGE-20261222.hbp", "de44ab51f736a6e4fa7d9c28ad007be337b8ba42e4ff35f05ced479da502e7d2"),
    "COMPARE": ("EXPECTED-YM4-STRONG-R72-COMPARE-20261222.hbp", "059e2198914baeead1da8913e9e49d6bfb63c762111f4f08b365424ac7ebb739"),
    "SPACETIME": ("EXPECTED-YM4-STRONG-R72-SPACETIME-20261222.hbp", "abbded6b0d89f0ab3c9e23e026601bf16336eaed6c4da999a28f726d26372b20"),
    "PAGE6": ("EXPECTED-YM4-STRONG-R72-PAGE6-20261222.hbp", "9867939727b3827020c291410c8ce34daab0c1ee6ca503563922b070ee71682d"),
    "R72C": ("EXPECTED-YM4-STRONG-R72-CORRECTED-RANGE-20261222.hbp", "24bdfc8f86a7d4d40d5c4143c101ec8854a72df0e44a620108d2ca9df4e92f8c"),
}
REPLAYS = (("ym4_rank2.py", "R2"), ("ym4_followup69.py", "R69"), ("ym4_projection_lift.py", "LIFT"),
           ("ym4_rank3.py", "R3"), ("ym4_range71.py", "R72"), ("ym4_bridge72.py", "BRIDGE"),
           ("verify_page6.py", "PAGE6"), ("ym4_range72_corrected.py", "R72C"))


def need(ok, label):
    if not ok:
        raise ValueError(label)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def run(script, args=(), optimize=False, isolated=True):
    flags = ["-I"] if isolated else ["-E", "-s"]
    cmd = [sys.executable] + flags + ["-B"] + (["-O"] if optimize else []) + [str(script)] + list(args)
    out = subprocess.run(cmd, capture_output=True, cwd=str(script.parent), timeout=1800)
    return out.returncode, out.stdout, out.stderr


def receipt(key):
    return (ATLAS / RECEIPTS[key][0]).read_bytes()


def fields(line):
    return dict(part.split("=", 1) for part in line.split("|")[1:] if "=" in part)


def tagged(text, tag, contains=""):
    return [x for x in text.splitlines() if x.startswith(tag + "|") and contains in x]


def frac(text):
    n, d = text.split("/")
    return int(n), int(d)


def below_one(text):
    n, d = frac(text)
    return 0 < n < d


# ---- exact rationals as reduced integer pairs (no imported rational type) ----
def gcd(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def q(n, d=1):
    need(d != 0, "zero denominator")
    if d < 0:
        n, d = -n, -d
    g = gcd(n, d) or 1
    return (n // g, d // g)


def add(a, b):
    return q(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def sub(a, b):
    return add(a, (-b[0], b[1]))


def mul(a, b):
    return q(a[0] * b[0], a[1] * b[1])


def inv(a):
    return q(a[1], a[0])


def lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def variance_budget(beta, coefficient):
    # Review 72 page 6, written out again from the formula: sigma0 = 21/40, M = 395/1000, r = (4/5)^2,
    # rho = (1 - 25 t^2 sigma0^2/16)^-1, e = (1 - 25 t^2/16)^-1, d0 = (251/250) M (10t/96 + c t^2/384),
    # budget = (rho/4 - (1/4 - 3r/96)/e)/16 + (251/250) d0/2 + d0^2.
    t = mul(beta, beta)
    t2 = mul(t, t)
    sig2 = q(441, 1600)
    rho = inv(sub(q(1), mul(q(25, 16), mul(t2, sig2))))
    e = inv(sub(q(1), mul(q(25, 16), t2)))
    r = q(16, 25)
    root = q(251, 250)
    d0 = mul(mul(root, q(395, 1000)), add(mul(q(10, 96), t), mul(q(coefficient, 384), t2)))
    first = mul(q(1, 16), sub(mul(rho, q(1, 4)), mul(sub(q(1, 4), mul(q(3, 96), r)), inv(e))))
    return add(add(first, mul(mul(root, d0), q(1, 2))), mul(d0, d0))


def main():
    need(sys.argv[1:] == [], "no arguments")
    # 1. pins
    for name, want in CHECKERS.items():
        need(digest((CHAIN / name).read_bytes()) == want, "pin " + name)
    for key, (name, want) in RECEIPTS.items():
        need(digest((ATLAS / name).read_bytes()) == want, "pin " + name)
    print("STRONG_CHAIN_PINS|source=Metatagging-data-for-a-Quantum-universe@%s|checkers=%d|receipts=%d"
          "|byte_identical_to_source=YES|ported=NONE|json=0" % (SOURCE_COMMIT[:12], len(CHECKERS), len(RECEIPTS)))

    # 2. replays, normal and optimized
    for script, key in REPLAYS:
        for optimize in (False, True):
            code, out, err = run(CHAIN / script, optimize=optimize)
            need(code == 0 and out == receipt(key), "replay %s optimize=%s" % (script, optimize))
    code, out, _ = run(CHAIN / "ym4_followup69.py", ["--base"])
    need(code == 0 and out == b"BASE|verified=checker_and_both_modes|ordinary_and_optimized=YES\n" + receipt("R69"),
         "followup base replay")
    code, out, _ = run(CHAIN / "ym4_projection_lift.py", ["--base"])
    need(code == 0 and out == b"BASE|checker_and_weights=PASS\n" + receipt("LIFT"), "lift base replay")
    print("STRONG_CHAIN_REPLAY|checkers=8|modes=normal,optimized|base_modes=2|receipts_byte_identical=YES|json=0")

    # 3. cross-check scripts (they import their siblings, so run with the script folder on the path)
    for script, key in (("compare72.py", "COMPARE"), ("spacetime72.py", "SPACETIME")):
        code, out, _ = run(CHAIN / script, isolated=False)
        need(code == 0 and out == receipt(key), "cross-check " + script)
    need(receipt("COMPARE").endswith(b"PASS|matrices=8|entries=253472|weights=1424|mismatches=0\n"), "compare totals")
    need(receipt("SPACETIME").endswith(b"PASS|physical_time_rows=182272|mismatches=0\n"), "spacetime totals")
    print("STRONG_CHAIN_CROSSCHECK|matrices=8|entries=253472|weights=1424|physical_time_rows=182272|mismatches=0|json=0")

    # 4. independent reading of the receipts
    r2 = receipt("R2").decode()
    rows2 = {fields(x)["beta"]: fields(x) for x in tagged(r2, "ROWS")}
    need(below_one(rows2["13/40"]["weighted"]) and not below_one(rows2["13/40"]["unweighted"]), "rank 2 rows")
    need(lt(frac(rows2["13/40"]["weighted"]), q(997, 1000)), "rank 2 cap")
    r69 = receipt("R69").decode()
    m69 = fields(tagged(r69, "MATRIX", "beta=163/500|local=1|")[0])
    need(below_one(m69["hi"]) and lt(frac(m69["hi"]), q(999, 1000)), "review 69 individual costs")
    r3 = receipt("R3").decode()
    r72 = receipt("R72").decode()
    peaks3 = [fields(x)["peak"] for x in tagged(r3, "WITNESS")]
    peaks72 = [fields(x)["peak"] for x in tagged(r72, "WITNESS")]
    need(len(peaks3) == 4 and all(below_one(p) for p in peaks3), "rank 3 peaks")
    need(len(peaks72) == 4 and all(below_one(p) for p in peaks72), "revised peaks")
    bridge = receipt("BRIDGE").decode()
    orbit = [fields(x)["q"] for x in tagged(bridge, "ROW", "|z=1/1|")]
    need(orbit == peaks3 + peaks72, "orbit construction equals both lattice checkers")
    print("STRONG_CHAIN_BOARD|classical=1/18|rank0=1/9|rank1=23/125|rank2=13/40|individual_costs=163/500"
          "|rank3=1/3|revised=17/50|peaks_below_one=YES|orbit_equals_lattice=8/8|json=0")

    need(1 + 76 * 18 * 1000 // 3 == 456001 and (76 * 18 * 1000) % 3 == 0, "rank 2 first lift")
    need(1 + 18 * 50 * 456001 == 410400901, "rank 2 second lift")
    need(tagged(r2, "LIFT")[0].startswith("LIFT|conditional_on_analysis=YES|inverse_gap_lt=410400901|"), "rank 2 lift line")
    lifts72 = [fields(x) for x in tagged(r72, "LIFT")]
    need([x["full_inverse_strict_lt"] for x in lifts72] == ["32", "65", "192", "1648"], "revised lifts")
    qn, qd = frac(peaks72[3])
    b3 = q(qd, qd - qn)
    need(-((-b3[0] * 10 ** 6) // b3[1]) == int(lifts72[3]["inverse_ceil_1e6"].split(",")[0]), "survivor inverse gap 17/50")
    zs = []
    for x in tagged(bridge, "LOG_BOUND"):
        z = frac(fields(x)["z"])
        floor = q(2 * (z[0] - z[1]), z[0] + z[1])
        need("%d/%d" % floor == fields(x)["two_times_diff_over_sum"], "rate floor")
        zs.append("%d/%d" % z)
    need(zs[4:] == ["2/1", "17/10", "4/3", "11/10"], "revised time weights")
    print("STRONG_CHAIN_GAPS|rank2_full_inverse_lt=410400901|revised_full_inverse_lt=32,65,192,1648"
          "|survivor_inverse_17_50_matches=YES|transfer_floor_log_z_gt=2/3,14/27,2/7,2/21|json=0")

    budgets = []
    for beta in (q(13, 40), q(1, 3), q(169, 500), q(17, 50)):
        drafted, corrected = variance_budget(beta, 125), variance_budget(beta, 150)
        need(lt(drafted, corrected) and lt(corrected, q(52, 10000)), "variance budget")
        budgets.append(-((-corrected[0] * 10 ** 7) // corrected[1]))
    print("STRONG_CHAIN_CORRECTION|review72_page6_coefficient=125_to_150|budget_ceil_1e7=%s|cap=52/10000|H_unchanged=YES|json=0"
          % ",".join(map(str, budgets)))

    # the corrected edition: three computations of the same budget, and a one-coefficient change
    page6 = receipt("PAGE6").decode()
    rows6 = [fields(x) for x in tagged(page6, "PAGE6")]
    need([x["beta"] for x in rows6] == ["13/40", "1/3", "169/500", "17/50"], "page 6 endpoints")
    need([int(x["ceil_1e7"]) for x in rows6] == budgets, "page 6 checker equals this test")
    need(all(x["coefficient"] == "150" for x in rows6), "page 6 coefficient")
    need(page6.endswith("PASS|endpoints=4|inflated_300=REJECT|integer_arithmetic=YES\n"), "page 6 pass line")
    old_src, new_src = (CHAIN / "ym4_range71.py").read_bytes(), (CHAIN / "ym4_range72_corrected.py").read_bytes()
    need(old_src.count(b"125*sq(t)*R(1,384)") == 1
         and old_src.replace(b"125*sq(t)*R(1,384)", b"150*sq(t)*R(1,384)") == new_src, "one coefficient changed")
    first, second = receipt("R72"), receipt("R72C")
    olds = [int(fields(x)["delta_var_ceil"]) for x in tagged(first.decode(), "RANGE")]
    news = [int(fields(x)["delta_var_ceil"]) for x in tagged(second.decode(), "RANGE")]
    need(news == [-((-b) // 10) for b in budgets], "corrected ceilings equal this test")
    patched = first
    for a, b in zip(olds, news):
        token = b"|delta_var_ceil=%d|" % a
        need(patched.count(token) == 1, "variance token")
        patched = patched.replace(token, b"|delta_var_ceil=%d|" % b)
    need(patched == second, "only the variance ceilings change")
    changed = sum(x != y for x, y in zip(first.split(b"\n"), second.split(b"\n")))
    need(changed == 4 and len(first.split(b"\n")) == len(second.split(b"\n")), "four lines changed")
    print("STRONG_CHAIN_PAGE6|corrected_edition=YES|budget_three_ways=EQUAL|delta_var_ceil_1e6=%s|was=%s"
          "|checker_diff=one_coefficient|receipt_diff=4_lines|matrices_unchanged=YES|json=0"
          % (",".join(map(str, news)), ",".join(map(str, olds))))

    # 5. tamper controls
    rejected = 0
    bad = bytearray(receipt("R72"))
    bad[-3] ^= 1
    rejected += bytes(bad) != receipt("R72")
    rejected += digest(bytes(bad)) != RECEIPTS["R72"][1]
    rejected += not lt(variance_budget(q(17, 50), 300), q(52, 10000))
    with tempfile.TemporaryDirectory() as tmp:
        source = (CHAIN / "ym4_range71.py").read_text()
        anchor = "need(hi<R(999,1000),'selected target')"
        need(source.count(anchor) == 1, "mutation anchor")
        mutant = Path(tmp) / "ym4_range71.py"
        mutant.write_text(source.replace(anchor, anchor.replace("999", "998")))
        code, _, err = run(mutant)
        rejected += code != 0 and err.strip().endswith(b"ValueError: selected target")
        page6_src = (CHAIN / "verify_page6.py").read_text()
        anchor = "coefficient = 5*5*(1+5)"
        need(page6_src.count(anchor) == 1, "page 6 anchor")
        mutant = Path(tmp) / "verify_page6.py"
        mutant.write_text(page6_src.replace(anchor, "coefficient = 5*5*(1+4)"))
        code, _, err = run(mutant)
        rejected += code != 0 and err.strip().endswith(b"ArithmeticError: Taylor bound at B=5")
        cap_ok = 0
        for name in ("ym4_range72_corrected.py", "ym4_range71.py"):
            text = (CHAIN / name).read_text()
            need(text.count("DG=R(52,10000)") == 1, "cap anchor")
            mutant = Path(tmp) / name
            mutant.write_text(text.replace("DG=R(52,10000)", "DG=R(51,10000)"))
            code, _, err = run(mutant)
            if name == "ym4_range72_corrected.py":
                rejected += code != 0 and err.strip().endswith(b"ValueError: variance budget")
            else:
                cap_ok += code == 0
        need(cap_ok == 1, "uncorrected checker passes the lowered cap")
    need(rejected == 6, "tamper controls")
    print("STRONG_CHAIN_CONTROLS|receipt_byte=REJECTED|pin=REJECTED|budget_300=REJECTED|endpoint_998=REJECTED"
          "|page6_coefficient_B4=REJECTED|corrected_cap_51=REJECTED|uncorrected_cap_51=PASSES|rejected=6/6|json=0")
    print("STRONG_CHAIN_SCOPE|integer_checks=PASS|analysis=WRITTEN_PROOF|human_read=rank2,review72_note"
          "|external_review=NONE|lattice_spacing=FIXED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
