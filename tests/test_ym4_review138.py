#!/usr/bin/env python3
"""Review 138: the second program for the box number of 2x4^3, 0 < beta <= 93/100 (Review 132).  PROOF CANDIDATE, fixed lattice spacing.

Note: docs/certificate-atlas/NOTE-YM4-SECOND-PROGRAM-R138-20261230.md.  This test, integers only:
  1. pins the programs and the receipt and, with --full, replays all couplings, the cover and the rounds against the receipt;
  2. reads the receipts of both programs back and compares them, coupling by coupling;
  3. compares the lines of the two programs: nine short ones are the same (listed below), any other is refused; no import across;
  4. compares the suprema of the states of the slice, class by class, for the energies 4 to 8;
  5. runs the coupling 93/100 and compares it with the receipt;
  6. compares the rounds of both programs, also for limits that are too good;
  7. damages the programs on purpose: every copy must be refused, or miss the limit.
usage: test_ym4_review138.py [--full]"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECOND = ROOT.joinpath("tests", "review138")
FIRST = ROOT.joinpath("tests", "review132")
ATLAS = ROOT.joinpath("docs", "certificate-atlas")
RECEIPT = ATLAS.joinpath("EXPECTED-YM4-R138-SECOND-20261230.hbp")
OLD = ATLAS.joinpath("EXPECTED-YM4-R132-COVER-REV3-20261229.hbp")
PINS = {
    "box2.py": "cd4eea28e87c7b2093e3d720cd1f4e1bd9c56e10297957f1f750eac2e5a3e2ac",
    "chain2.py": "f5641378a8d2427ca398cab7e6a6b90589df766e963c01754361e1fc3723aab4",
    "coef.py": "ac71dccbb217091c4170153e60da1dce8079d7e0ae0601f80b1fc74a8b3d9120",
    "graph2.py": "b2f104d6b41d066957919051c6e2f8b6f70b3a9d4ffdcfd810b52ca1d09ef1cb",
    "low2.py": "c685ceb17c8e5a6ab93dbab0d2b9b10a3b310dac104c19fb8f7a8c3c9c92cd7e",
    "num.py": "209c27211c91c1e8a557a27199b8c6500da76c4c1f1275e740f04d131582b08e",
    "six.py": "881d4b3c5c49b09088a48845aef50733a8cdf13bd83ce2578d66df1efce1995b",
    "sums2.c": "df0c3afeb346b080be5b60c7766e3bf27b114b2b5864dd65676fd4bcd0573abf",
    "sup2.c": "fe6b9d1b0d4dd4d591c16ffd12d86627c39be098662727c04e58526acd084954",
}
RECEIPT_PIN = "f1039f6b20f00e8bb9e9f01fffeff5e04d9c932b3f7094650791e8b9b2999ec2"
OLD_PIN = "7c0ed99fc4387a3be12eb8cde28a379b484c5690b07b9f87b25c2976de26713f"


# lines that both directories contain, without spaces: the couplings (the same on purpose), the triangle condition of three spins, a loop over the axes,
# the call of a program, the key of a 6j symbol, writing a file, a description, an error text.  Both programs have the same author.
SAME = (
    "NODES=(500,560,610,650,690,720,750,775,800,820,840,860,875,890,900,910,915,920,925,930)",
    "staticinlineinttri(inta,intb,intc){return!((a+b+c)&1)&&c<=a+b&&c>=abs(a-b);}",
    "return(a+b+c)%2==0andabs(a-b)<=c<=a+b",
    "foroinitertools.permutations(range(3)):",
    "r=subprocess.run([str(x)forxinargs],capture_output=True,text=True,check=False)",
    "keys.append(((((a*16+b)*16+c)*16+d)*16+e)*16+f)",
    "array('q',[len(keys)]).tofile(h)",
    '"""upperboundofZ(4,4,4)atthecouplingw;lad=upperboundofZ(I,4,4)there"""',
    "raiseValueError('emptyinterval')",
)


def need(ok, label):
    if not ok:
        raise ValueError(label)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(args):
    r = subprocess.run([str(x) for x in args], capture_output=True, text=True, check=False)
    return r.returncode, r.stdout, r.stderr


def fixed(text):
    """decimal number with seven places as an integer"""
    a, b = text.split(".")
    need(len(b) == 7 and a.isdigit() and b.isdigit(), "number")
    return int(a+b)


def nodes(text, name):
    out = {}
    for line in text.split("\n"):
        t = line.split("|")
        if t[0] == name:
            out[int(t[1].split("=")[1].split("/")[0])] = (fixed(t[2].split("<=")[1]), fixed(t[3].split(">=")[1]), fixed(t[4].split("<=")[1]))
    return out


def receipts():
    new, old = RECEIPT.read_text(encoding="utf-8"), OLD.read_text(encoding="utf-8")
    a, b = nodes(old, "NODE"), nodes(new, "NODE2")
    need(list(a) == list(b) and len(a) == 20, "couplings")
    upper = lower = box = 0
    for k in a:
        need(b[k][2] >= 2*b[k][0]-b[k][1]-2, "arithmetic of a line")
        upper, lower, box = max(upper, abs(a[k][0]-b[k][0])), max(lower, abs(a[k][1]-b[k][1])), max(box, abs(a[k][2]-b[k][2]))
    need(upper <= 1000 and lower <= 10 and box <= 2000, "the two programs differ by more than their allowances")
    limits = [line.split("|") for line in new.split("\n") if line.startswith("BOX2|")]
    need([x[1] for x in limits] == ["0/1000<=beta<=920/1000", "920/1000<=beta<=930/1000"], "ranges")
    need([x[5] for x in limits] == ["limit=359/10000", "limit=425/10000"], "limits")
    need(fixed(limits[0][4].split("<=")[1]) <= 359000 and fixed(limits[1][4].split("<=")[1]) <= 425000, "box number above the limit")
    gaps = [line.split("|") for line in new.split("\n") if line.startswith("GAP2|")]
    past = [line.split("|") for line in old.split("\n") if line.startswith("GAP|")]
    need([x[1:4] for x in gaps] == [x[1:4] for x in past], "gap lines")
    need(new.rstrip().endswith("PASS"), "last line")
    print("RECEIPTS|couplings=20|largest_difference_in_units_of_10^-7|log_Z(2;4,4,4)=%d|log_Z(4;4,4,4)=%d|e(2)=%d|same_ranges_limits_and_rounds|PASS" % (upper, lower, box))


def separate():
    """lines of at least 30 characters, compared without spaces"""
    def lines(folder):
        out = set()
        for p in sorted(folder.iterdir()):
            if p.suffix in (".py", ".c"):
                for line in p.read_text(encoding="utf-8").split("\n"):
                    s = "".join(line.split())
                    if len(s) >= 30:
                        out.add(s)
        return out
    a, b = lines(FIRST), lines(SECOND)
    common = sorted(a & b)
    names = {p.stem for p in FIRST.iterdir() if p.suffix == ".py"}
    for p in sorted(SECOND.iterdir()):
        for line in p.read_text(encoding="utf-8").split("\n"):
            w = line.split()
            need(not (w[:1] in (["import"], ["from"]) and len(w) > 1 and w[1].split(".")[0] in names), "a program of the first chain is imported")
    need(common == sorted(SAME), "other common lines than the nine listed")
    print("SEPARATE|lines_of_30_characters_or_more|first=%d|second=%d|common=%d, all listed in the test|no_import_across|PASS" % (len(a), len(b), len(common)))


def build(folder, work):
    for name, more in (("sums2", ["-fopenmp"]), ("sup2", [])):
        c, _, e = run(["gcc", "-O2", "-w"]+more+["-o", work.joinpath(name), folder.joinpath(name+".c")])
        need(c == 0, "compiler: "+e[:200])


def suprema(work):
    c, _, e = run(["gcc", "-O2", "-w", "-o", work.joinpath("states"), FIRST.joinpath("states.c")])
    need(c == 0, "compiler: "+e[:200])
    classes = 0
    for energy in (4, 6, 8):
        a, b = {}, {}
        for line in run([work.joinpath("states"), energy])[1].split("\n"):
            t = line.split()
            if t and t[0] == "R":
                a[t[2], t[3]] = (int(t[5]), int(t[7]), int(t[8]))
        for line in run([work.joinpath("sup2"), 3, energy])[1].split("\n"):
            t = line.split()
            if t and t[0] == "R":
                b[t[2], t[3]] = (int(t[5]), int(t[6]))
        need(a and set(a) == set(b), "classes")
        for k, (n, p, q) in a.items():
            m, s = b[k]
            need(n == m, "number of states in a class")
            need(s*q <= (p << 20)+(p << 20 >> 20)+q*n and s >= n << 20, "supremum of a class")
            classes += 1
    print("SUPREMA|slice=2^3|energies=4,6,8|classes=%d|same_numbers_of_states|second_bound_never_larger|PASS" % classes)


def attempt(folder, work, beta="930"):
    """one coupling with the programs of a folder: (error text or None, e(2) in units of 10^-7)"""
    c, out, err = run([sys.executable, "-I", "-B", folder.joinpath("chain2.py"), work, beta])
    if c:
        return (err.strip().split("\n") or ["?"])[-1], None
    return None, nodes(out, "NODE2")[int(beta)][2]


CONTROLS = [
    ("one entry of the 6j table with the wrong sign", "six.py", "vals.append(s*isqrt((n << 124)//m))", "vals.append((-s if (a, b, c, d, e, f) == (2, 1, 1, 1, 2, 2) else s)*isqrt((n << 124)//m))"),
    ("all 6j symbols with the labels 1,1,1,2,2,2 with the wrong sign", "six.py", "vals.append(s*isqrt((n << 124)//m))", "vals.append((-s if sorted((a, b, c, d, e, f)) == [1, 1, 1, 2, 2, 2] else s)*isqrt((n << 124)//m))"),
    ("factor of the vertical links 2 instead of 4", "sums2.c", "dp[4]={1,4,4,3}", "dp[4]={1,2,4,3}"),
    ("number of places of a pair of vertical links", "sums2.c", "mult[4]={1,4,4,8}", "mult[4]={1,2,4,8}"),
    ("sign of the recoupling at a site", "sums2.c", "int e=(L_+D-q)/2+(D+R-Q)/2+(J+Q-p)/2;", "int e=(L_+D-q)/2+(D+R-Q)/2;"),
    ("coupling of the outer spin in a product", "sums2.c", "u9(m[0],m[1],p->P[v],r[0],r[1],0,w[0],w[1],p->P[v])", "u9(m[1],m[0],p->P[v],r[1],r[0],0,w[1],w[0],p->P[v])*(m[0]>m[1]?-1:1)"),
    ("no allowance for the intermediate states", "sums2.c", "lost[b][3*(size_t)a+o]=q<0?0:q;", "lost[b][3*(size_t)a+o]=0;"),
    ("twist in one vertical plane only", "sums2.c", "return((z&f)&1)^(((z&f)>>1)&1);", "return(z&f)&1;"),
    ("first derivative of the vertical weights 1 % too large", "coef.py", "for a in (w.a, w.a1, w.a2, d.a):\n        lines.append(ints(a[:NC]))", "for a in (w.a, [x*101 .by(100) for x in w.a1], w.a2, d.a):\n        lines.append(ints(a[:NC]))"),
    ("a class of states missing in the first column", "box2.py", "            if t[0] == 'Z':", "            if t[:2] == ['C', 'p2'] and t[2:5] == ['2', '4', '2']:\n                continue\n            if t[0] == 'Z':"),
    ("a class of pairs missing in the blocks", "box2.py", "            if t[0] == 'Z':", "            if t[:2] == ['B', 'c'] and t[2:4] == ['2', '2']:\n                continue\n            if t[0] == 'Z':"),
    ("intermediate states only up to energy 12", "chain2.py", "CUT = 20 ", "CUT = 12 "),
    ("a class of states missing in the count of the slice", "box2.py", "if x and x[0] == 'R':", "if x and x[0] == 'R' and x[3] != '1^6,':"),
]


def controls(work):
    texts = {p.name: p.read_text(encoding="utf-8") for p in sorted(SECOND.iterdir()) if p.suffix in (".py", ".c")}
    seen = 0
    for i, (what, name, old, new) in enumerate(CONTROLS):
        need(texts[name].count(old) == 1, "control not applicable: "+what)
        folder = work.joinpath("c%d" % i)
        folder.mkdir()
        for n, t in texts.items():
            folder.joinpath(n).write_text(t.replace(old, new) if n == name else t, encoding="utf-8")
        error, box = attempt(folder, folder.joinpath("work"))
        need(error is not None or box > 425000, "NOT NOTICED: "+what)
        print("CONTROL|%s|%s" % (what, "REJECTED" if error is not None else "e(2)<=0.%07d above the limit 0.0425000" % box), flush=True)
        seen += 1
    # the rounds: both programs stop at the same number, and both refuse a rate or a box number that is too good
    same = []
    for e, num, expected in ((359, 835, "63"), (425, 950, "97"), (425, 940, "225"), (359, 825, "109"), (425, 930, None), (460, 950, None), (480, 950, None)):
        got = []
        for folder, module in ((SECOND, "chain2"), (FIRST, "rounds")):
            code = "import sys; sys.path[:0] = [sys.argv[1]]; import %s as m; r = m.rounds(int(sys.argv[2]), int(sys.argv[3])); print(r[0] if type(r) is tuple else r)" % module
            c, out, err = run([sys.executable, "-I", "-B", "-c", code, folder, e, num])
            need(c == 0 or "REJECTED" in err, "rounds: "+err[-200:])
            got.append(out.strip() if c == 0 else None)
        need(got == [expected, expected], "NOT NOTICED: rounds")
        same.append("%d,%d:%s" % (e, num, expected or "REJECTED"))
        seen += expected is None
    print("ROUNDS|box_number*10^4,rate*10^3:rounds|%s|both_programs_equal|PASS" % "|".join(same))
    print("CONTROLS|damaged_copies_and_wrong_limits=%d|noticed=%d|PASS" % (seen, seen))


def main():
    for name, pin in PINS.items():
        need(digest(SECOND.joinpath(name)) == pin, "pin of "+name)
    need(sorted(PINS) == sorted(p.name for p in SECOND.iterdir() if p.is_file()), "files")
    need(digest(RECEIPT) == RECEIPT_PIN and digest(OLD) == OLD_PIN, "pin of a receipt")
    print("PINS|programs=%d|receipts=2|PASS" % len(PINS))
    receipts()
    separate()
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        build(SECOND, work)
        suprema(work)
        if "--full" in sys.argv[1:]:
            c, out, err = run([sys.executable, "-I", "-B", SECOND.joinpath("chain2.py"), work.joinpath("full")])
            need(c == 0, "chain2.py: "+err[-300:])
            need(out == RECEIPT.read_text(encoding="utf-8"), "the replay differs from the receipt")
            print("REPLAY|chain2.py|20 couplings and all cells|byte-identical|PASS")
            return
        c, out, err = run([sys.executable, "-I", "-B", SECOND.joinpath("chain2.py"), work.joinpath("one"), "930"])
        need(c == 0, "chain2.py: "+err[-300:])
        line = [x for x in out.split("\n") if x.startswith("NODE2|")]
        need(len(line) == 1 and line[0] in RECEIPT.read_text(encoding="utf-8").split("\n"), "the coupling 93/100 differs from the receipt")
        print("NODE|beta=93/100|run_again|byte-identical|PASS")
        error, box = attempt(SECOND, work.joinpath("far"), "940")
        need(error is None and box > 425000, "beta = 47/50")
        print("CONTROL|beta=47/50|e(2)<=0.%07d above the limit 0.0425000" % box, flush=True)
        controls(work)
    print("REVIEW138|second program for 0<beta<=93/100|class=PROOF_CANDIDATE|external_review=NONE|PASS")


if __name__ == "__main__":
    main()
