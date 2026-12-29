#!/usr/bin/env python3
"""Review 132: replay and exact checks. PROOF CANDIDATE for the homogeneous SU(2) Wilson action, fixed lattice spacing.

Claim: on every periodic cubic slice of even side >= 4 the transfer matrix satisfies lambda_1 <= (835/1000) lambda_0 for 0 < beta <= 23/25
and lambda_1 <= (95/100) lambda_0 for 23/25 <= beta <= 93/100.
Written proof: docs/certificate-atlas/NOTE-YM4-BOX-R132-20261228.md. The checked homogeneous endpoint stays at beta <= 17/50.

This test, integers only:
  1. pins the programs and the receipt and, with --full, replays the whole cover against the receipt;
  2. reads the receipt back: the 20 couplings, both ranges, no gap between them, the limits;
  3. checks the 6j table by its orthogonality relation, all weight tables of the 20 couplings against its own Bessel series, and the layer table
     against closed two-dimensional formulas;
  4. counts the faces that are cut (every face of a slice, whatever axis is called vertical) and tests the allowance for the cut after an insertion at
     every coupling and 81 fields with its own series;
  5. computes the sums of products for two twists again with exact integers and compares the difference with the allowance of final.py;
  6. rejects: a 6j symbol with the wrong sign, a changed weight, a missing class of states of the slice, each line of the overlap sums removed in turn, beta = 47/50, a largest entry that is
     stated too small, half of the allowance for the insertions,
     a rate that is too good, a box number above the limit of the rounds.
usage: test_ym4_review132.py [--full]"""
import hashlib
import subprocess
import sys
import tempfile
from array import array
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = ROOT / "tests" / "review132"
RECEIPT = ROOT / "docs" / "certificate-atlas" / "EXPECTED-YM4-R132-COVER-REV3-20261229.hbp"
PINS = {
    "cover.py": "d161d5cc2bd48a28611a0b36749cf8e30879fec2efb1e0bc420d414921631c7a",
    "final.py": "3a17c9f65b6dc8cdbc3513ff20dd26ef93a430a0d27625d97d7e05195e5b3f11",
    "graphs.py": "66865e55a6c115f26d66b3713068d6a6a6169b6a9fed1f03d71bfde7670d5024",
    "layer.c": "1aad7f2a94ba41f5727165fdc3d7af6b5871e90bbdda27455ec11819467f7a68",
    "overlap.c": "c32d9ebfd3b90bc2659cf4dd37475b6385288125df976374407f2344e951bd8b",
    "params.py": "1379b8322dfe3280d30b1bf3f3ca819075fc19299d9fc687109135c522dde759",
    "rat.py": "127bed2f1676b2a7b17d8b8805519f4308bc0f91e324348cb45cfff7ac4d19e0",
    "rounds.py": "594cf2babb9ef9b086c7c00b96bcbf8d9c8779795b92c5577ef914767c3582c7",
    "sixj.py": "89c3fdf4993ab08519c1fca366e0a5853f60fe8f9146f74c2284dbbb178baf52",
    "square.c": "3f935a00a53899cca08487a7d5c3d63c17da65b5b283f51673b836e25edcc8c4",
    "states.c": "01071b6dfde0d354932553abc879ba8e2ce1466255ddccc066aa6d6eeafc7ae4",
    "sums.py": "07fadd499b8298882b941915ea47560c01835c7cbc756c1b9321cc1a18c9c586",
    "sup2d.py": "86933e729708bcede9c84888fb4154c068a88b1460fe75133b1ec5e78ceefef9",
    "weights.py": "c72011289dca5d8a0237ca1312734af246e787da6dea20999c15f9ff1ca88830",
}
RECEIPT_PIN = "7c0ed99fc4387a3be12eb8cde28a379b484c5690b07b9f87b25c2976de26713f"
LAUNCH = "import runpy, sys; sys.path[:0] = [sys.argv[1]]; sys.argv = sys.argv[2:]; runpy.run_path(sys.argv[0], run_name='__main__')"
S = 1 << 54


def need(ok, label):
    if not ok:
        raise ValueError(label)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def run(home, args, ok=True):
    r = subprocess.run([sys.executable, "-I", "-B", "-c", LAUNCH, str(home)]+[str(x) for x in args], capture_output=True, text=True, check=False)
    need((r.returncode == 0) == ok, "unexpected end of "+str(args[0])+": "+r.stderr[-300:])
    return r.stdout if ok else r.stderr


def pins():
    for name, h in PINS.items():
        need(digest(BOX.joinpath(name).read_bytes()) == h, "pin of "+name)
    need(digest(RECEIPT.read_bytes()) == RECEIPT_PIN, "pin of the receipt")
    print("PINS|programs=%d|receipt=1|PASS" % len(PINS))


def receipt():
    nodes, box, gap = [], [], []
    for l in RECEIPT.read_text().split("\n"):
        t = l.split("|")
        if t[0] == "NODE":
            nodes.append(int(t[1].split("=")[1].split("/")[0]))
        if t[0] == "BOX":
            a, b = [int(x.split("/")[0]) for x in t[1].split("<=beta<=")]
            v = t[4].split("<=")[1].replace(".", "")
            box.append((a, b, int(t[2].split("=")[1]), int(v), int(t[5].split("=")[1].split("/")[0])))
        if t[0] == "GAP":
            gap.append(int(t[2].split("<=")[1].split("/")[0]))
    need(nodes == sorted(nodes) and len(nodes) == 20 and nodes[-1] == 930, "couplings")
    need([x[:2] for x in box] == [(0, 920), (920, 930)] and [x[4] for x in box] == [359, 425] and gap == [835, 950], "ranges")
    need(all(x[3] < 1000*x[4] for x in box), "limits")               # eight decimals against 1/10000
    print("RECEIPT|couplings=20|ranges=(0,23/25],[23/25,93/100]|cells=%d,%d|e(2)*10^7<=%d,%d|limits=359,425 /10000|ratios=835,950 /1000|PASS" % (box[0][2], box[1][2], box[0][3], box[1][3]))


def tri(a, b, c):
    return (a+b+c) % 2 == 0 and abs(a-b) <= c <= a+b


def recoupling(path):
    """sum_x (x+1)(f+1) {a b x; c d f}{a b x; c d g} = delta_fg, labels up to 5"""
    h = path.open("rb")
    n = array("q")
    n.fromfile(h, 1)
    k, v = array("q"), array("q")
    k.fromfile(h, n[0])
    v.fromfile(h, n[0])
    h.close()
    t = dict(zip(k, v))

    def six(a, b, c, d, e, f):
        return t.get(((((a*16+b)*16+c)*16+d)*16+e)*16+f, 0)
    count, worst, one = 0, 0, 1 << 60
    for a in range(6):
        for b in range(6):
            for c in range(6):
                for d in range(6):
                    fs = [f for f in range(11) if tri(a, d, f) and tri(b, c, f)]
                    for f in fs:
                        for g in fs:
                            s = sum((x+1)*(f+1)*six(a, b, x, c, d, f)*six(a, b, x, c, d, g) for x in range(11) if tri(a, b, x) and tri(c, d, x))
                            worst = max(worst, abs((s >> 60)-(one if f == g else 0)))
                            count += 1
    need(worst < 2000, "orthogonality")
    print("RECOUPLING|relations=%d|largest_error_2^-60<2000|PASS" % count)


def bessel_ratio(p, q, n):
    """[2^90 a_k], a_k = I_{k+1}(p/q)/I_1(p/q), own series"""
    big = 1 << 200

    def i(m):
        t = big
        for j in range(1, m+1):
            t = t*p//(2*q*j)
        s, k = 0, 0
        while t:
            s += t
            k += 1
            t = t*p*p//(4*q*q*k*(k+m))
        return s
    one = i(1)
    return [i(k+1)*(1 << 90)//one for k in range(n)]


def same_weights(path, p, q, n, s):
    """the six rows of a weight table against the series above: (k+1) a_k, then the coefficients in s w and s^2 w, then the same over k+1"""
    h = path.open("rb")
    v = array("q")
    v.fromfile(h, 96)
    h.close()
    a = bessel_ratio(p, q, n+4)
    e0 = [(k+1)*x for k, x in enumerate(a)]
    e1 = [((e0[k-1] if k else 0)+e0[k+1])//2 for k in range(n+3)]
    e2 = [((e1[k-1] if k else 0)+e1[k+1])//2 for k in range(n+2)]
    for i, e in enumerate((e0, e1, e2)):
        for k in range(16):
            one, two = (e[k] >> 90-s, e[k]//(k+1) >> 90-s) if k <= n else (0, 0)
            need(abs(v[16*i+k]-one) <= 2 and abs(v[48+16*i+k]-two) <= 2, "weight table")


def weight_tables(work):
    nodes = [int(l.split("=")[1].split("/")[0]) for l in RECEIPT.read_text().split("\n") if l.startswith("NODE")]
    for k in nodes:
        for m, n, s in ((1, 9, 54), (2, 9, 54), (4, 10, 48)):
            run(BOX, [BOX / "weights.py", m*k, 1000, work / "wt", n, s])
            same_weights(work / "wt", m*k, 1000, n, s)
    print("WEIGHTS|couplings=%d|tables=%d|own_series|difference<=2_units|PASS" % (len(nodes), 3*len(nodes)))


def faces():
    """faces of the torus 4 x 2^3 that lie in one of its four slices, and those of two slices 2^3; final.py must use these numbers as exponents"""
    slice_ = [(x, y, z, d) for x in range(2) for y in range(2) for z in range(2) for d in ((0, 1), (1, 2), (0, 2))]
    need(all(sum(up not in f[3] for f in slice_) == 8 for up in range(3)) and len(slice_) == 24, "faces of a slice")
    text = BOX.joinpath("final.py").read_text()
    need(text.count("(1+x1).power(%d)" % (4*len(slice_))) == 1 and text.count("(1+x1).power(%d)" % (2*len(slice_))) == 1 and text.count("(1+x1).power(") == 2, "exponents")
    print("FACES|slice=24|horizontal_for_one_axis=8|cut_in_4x2^3=%d|cut_in_W^2=%d|PASS" % (4*len(slice_), 2*len(slice_)))


def insertion(share=1):
    """|s^j C(w) - C(s^j w)| <= e_j C(w) at s = i/40, C = labels up to 9; e_1, e_2 of params.py divided by share.  Returns the largest used part in thousandths"""
    nodes = [int(l.split("=")[1].split("/")[0]) for l in RECEIPT.read_text().split("\n") if l.startswith("NODE")]
    code = "import params, rat\nfor k in %r: print(*[-(-rat.iv(x).hi//%d) for x in params.insertion(k, 1000)], rat.iv(1).hi)" % (nodes, share)
    r = subprocess.run([sys.executable, "-I", "-B", "-c", "import sys; sys.path[:0] = [%r]\n" % str(BOX)+code], capture_output=True, text=True, check=False)
    need(r.returncode == 0, "allowance: "+r.stderr[-300:])
    used, unit = [0, 0], [1]
    for _ in range(9):
        unit.append(20*unit[-1])
    for k, line in zip(nodes, r.stdout.strip().split("\n")):
        e1, e2, one = [int(x) for x in line.split()]
        a = bessel_ratio(k, 1000, 16)
        rows = [[(j+1)*x for j, x in enumerate(a)]]                      # twice each: 2 s w, 4 s^2 w
        for _ in range(2):
            v = rows[-1]
            rows.append([(v[j-1] if j else 0)+v[j+1] for j in range(len(v)-1)])
        for i in range(-40, 41):
            x = [1, i]                                                  # 20^n chi_n, chi_1 = 2 s = i/20
            while len(x) < 10:
                x.append(i*x[-1]-400*x[-2])
            w, w1, w2 = [sum(v[n]*x[n]*unit[9-n] for n in range(10)) for v in rows]
            need(w > 0, "cut weight positive")
            for j, (gap, e) in enumerate(((abs(i*w-20*w1), 20*w*2*e1), (abs(i*i*w-400*w2), 400*w*4*e2))):
                need(gap*one <= e, "allowance for the insertions")
                used[j] = max(used[j], gap*one*1000//e)
    return used


def layer(work):
    """closed table to energy 4 at beta = 93/100 against sums over one or two labels"""
    run(BOX, [BOX / "weights.py", 930, 1000, work / "wa"])
    r = subprocess.run([str(work / "layer"), str(work / "sixj.bin"), str(work / "wa"), "4", "4", "0", "0", "0", "0", "2", str(work / "small.bin")], capture_output=True, text=True, check=False)
    need(r.returncode == 0, "layer")
    h = work.joinpath("small.bin").open("rb")
    head = array("q")
    head.fromfile(h, 16)
    n = head[0]
    need(n == 35 and head[1] >> 8 == 35, "states of the layer")
    st = [h.read(16)[:8] for _ in range(n)]
    v = array("q")
    v.fromfile(h, 6*n*n)
    h.close()
    a, k90 = bessel_ratio(93, 100, 14), 1 << 90

    def m(*x):
        r_ = k90
        for y in x:
            r_ = r_*y >> 90
        return r_
    lines = [i for i in range(n) if sum(st[i]) == 2]
    need(len(lines) == 4, "lines")
    x = [i for i in lines if sum(st[i][:4])]
    y = [i for i in lines if sum(st[i][4:])]

    def plain(i, j, o=0):
        return v[6*(i*n+j)+o]+v[6*(i*n+j)+3+o]
    rng = range(10)
    s1 = [((j*a[j-1] if j else 0)+(j+2)*a[j+1])//(2*(j+1)) for j in rng]
    want = [("vacuum", plain(0, 0), sum(m(a[j], a[j], a[j], a[j]) for j in rng)),
            ("vacuum_twisted", v[0]-v[3], sum((-1 if j % 2 else 1)*m(a[j], a[j], a[j], a[j]) for j in rng)),
            ("one_insertion", plain(0, 0, 1), 4*sum(m(a[j], a[j], a[j], s1[j]) for j in rng)),
            ("line_line", plain(x[0], x[0]), sum(m(a[j], a[j], a[j], a[j])*(2 if j else 1) for j in rng)),
            ("two_lines", plain(x[0], x[1]), 2*sum(m(a[j], a[j], a[j+1], a[j+1]) for j in range(9))),
            ("two_lines_other_direction", plain(y[0], y[1]), 2*sum(m(a[j], a[j], a[j+1], a[j+1]) for j in range(9))),
            ("crossed_lines", plain(x[0], y[0]), 0)]
    for name, got, exact in want:
        need(abs(got-(exact >> 36)) < 1000000, "layer: "+name)
    need(all(abs(v[6*(i*n+j)+o]-v[6*(j*n+i)+o]) < 1000000 for i in range(n) for j in range(i) for o in range(6)), "symmetry")
    print("LAYER|beta=93/100|states=35|closed_formulas=%d|symmetric=1|PASS" % len(want))


def products(work, plant=None):
    """the sums over pairs of layer states at beta = 93/100: exact integers here, products cut at 2^-54 in overlap.c; work/out is its output"""
    w = work
    r = subprocess.run([str(w / "layer"), str(w / "sixj.bin"), str(w / "w1"), "10", "10", "0", "0", "0", "0", "2", str(w / "closed.bin")], capture_output=True, text=True, check=False)
    need(r.returncode == 0, "layer")
    h = w.joinpath("closed.bin").open("rb")
    head = array("q")
    head.fromfile(h, 16)
    n = head[0]
    need(n == 2093 and head[1] >> 8 == n, "closed states")
    st = [h.read(16)[:8] for _ in range(n)]
    v = array("q")
    v.fromfile(h, 6*n*n)
    h.close()
    z, big = {}, None
    for l in w.joinpath("out").read_text().split("\n"):
        t = l.split()
        if t and t[0] == "Z":
            z[int(t[1]), int(t[2])] = [int(x) for x in t[3:6]]
        if t and t[0] == "VMAX":
            big = [int(x) for x in t[1:4]]
    if plant:
        big = plant(big)
    for o in range(3):
        a, b = v[o::6], v[o+3::6]
        need(max(abs(x)+abs(y) for x, y in zip(a, b)) <= big[o] << 44, "largest entry")
    a = bessel_ratio(93, 100, 14)
    e0 = [(k+1)*x for k, x in enumerate(a)]
    e1 = [((e0[k-1] if k else 0)+e0[k+1])//2 for k in range(13)]
    e2 = [((e1[k-1] if k else 0)+e1[k+1])//2 for k in range(12)]
    e0, e1, e2 = [[x//(k+1) for k, x in enumerate(e[:12])] for e in (e0, e1, e2)]
    kk = []
    for s in st:
        k0, k1, k2 = 1 << 90, 0, 0
        for m in s:
            k2 = k2*e0[m]+2*k1*e1[m]+k0*e2[m] >> 90
            k1 = k1*e0[m]+k0*e1[m] >> 90
            k0 = k0*e0[m] >> 90
        kk.append((k0, k1, k2))
    m0, m1, m2 = big
    allow = [8*m0*m0+(2 << 20), 16*m0*m1+300*m0*m0+(20 << 20), 16*(m0*m2+m1*m1)+1100*m0*m1+9000*m0*m0+(400 << 20)]
    small = []
    for tw, c in ((0, 0), (1, 3)):
        g, tot = (-1 if tw else 1), [0, 0, 0]
        for i in range(n):
            a0, a1, a2 = kk[i]
            for j in range(n):
                b0, b1, b2 = kk[j]
                q = 6*(i*n+j)
                x0, x1, x2 = v[q]+g*v[q+3], v[q+1]+g*v[q+4], v[q+2]+g*v[q+5]
                f = c & ((st[j][0]+st[j][2]) % 2 | (st[j][4]+st[j][5]) % 2 << 1)
                if f in (1, 2):
                    b0, b1, b2 = -b0, -b1, -b2
                q0, q1 = x0*x0, 2*x0*x1
                k0, k1 = a0*b0, a1*b0+a0*b1
                tot[0] += k0*q0
                tot[1] += k0*q1+k1*q0
                tot[2] += 2*k0*(x0*x2+x1*x1)+2*k1*q1+(a2*b0+2*a1*b1+a0*b2)*q0
        for o in range(3):
            d = abs((tot[o] >> 234)-z[tw, c][o])
            need(500*d <= n*n*allow[o] >> 20, "products")
            small.append(d)
    return len(small)


PLANT = """import sys
sys.path[:0] = [%r]
import cover, final
from array import array
from pathlib import Path
from rat import Q
w = cover.Work(%r, %r)
kind = %r


def sixj(k):
    p = k.w.joinpath('sixj.bin')
    b = array('q')
    b.frombytes(p.read_bytes())
    n = b[0]
    i = [j for j in range(n) if b[1+j] in (((((1*16+1)*16+2)*16+1)*16+1)*16+2,)]
    if len(i) != 1:
        raise ValueError('plant')
    b[1+n+i[0]] = -b[1+n+i[0]]
    p.write_bytes(b.tobytes())


if kind == 'sixj':
    w.sums(930, 1000, sixj)
elif kind == 'overlaps':
    out, sq = w.sums(930, 1000)
    lines, b = out.split('\\n'), Q(93, 100)
    full = final.upper(out, sq, b, w.states, w.top).hi
    no, same = 0, 0
    for i in range(len(lines)-1):
        try:
            v = final.upper('\\n'.join(lines[:i]+lines[i+1:]), sq, b, w.states, w.top).hi
        except (ValueError, KeyError, AttributeError):
            no += 1
            continue
        if v != full:
            raise ValueError('a missing line changes the bound: '+lines[i][:40])
        same += 1
    print('REMOVED', len(lines)-1, no, same)
    sys.exit(0)
elif kind == 'beta':
    try:                                                                 # the constant 27 for four faces is tested and does not reach 47/50
        final.upper(*w.sums(940, 1000), Q(940, 1000), w.states, w.top)
        raise RuntimeError('ACCEPTED')
    except ValueError as x:
        if 'four faces above 27' not in str(x):
            raise
    final.FOUR = 28                                                      # with 28 there (it enters the rounding only) the box number itself is refused
    up = {k: w.node(k) for k in (930, 940)}
    cover.cover(up, (930, 940), 930, 940, Q(445, 10000))
print('ACCEPTED')
"""


def refused(work, home, kind, word):
    r = subprocess.run([sys.executable, "-I", "-B", "-c", PLANT % (str(home), str(home), str(work / ("p_"+kind)), kind)], capture_output=True, text=True, check=False)
    need(r.returncode != 0 and word in r.stderr and "ACCEPTED" not in r.stdout, "control "+kind+" not refused: "+r.stderr[-300:])


def controls(work):
    r = subprocess.run([sys.executable, "-I", "-B", "-c", PLANT % (str(BOX), str(BOX), str(work / "p_overlaps"), "overlaps")], capture_output=True, text=True, check=False)
    t = r.stdout.split()
    need(r.returncode == 0 and t[0] == "REMOVED" and t[1:] == ["213", "193", "20"], "removed lines: "+r.stdout+r.stderr[-300:])
    print("REMOVED|sums_at_beta=93/100|lines_removed_one_at_a_time=213|refused=193|unused_duplicates_same_bound=20|bound_changed=0|PASS")
    got = products(work / "p_overlaps")
    print("PRODUCTS|beta=93/100|pairs=2093^2|exact_sums=%d|difference<=allowance/500|PASS" % got)
    done = []
    try:
        insertion(2)
    except ValueError as x:
        need(str(x) == "allowance for the insertions", "insertion")
        done.append("insertion")
    need(done == ["insertion"], "control insertion not refused")
    try:
        products(work / "p_overlaps", lambda b: [b[0]*9//10]+b[1:])
    except ValueError as x:
        need(str(x) == "largest entry", "largest")
        done.append("largest")
    need(done[-1] == "largest", "control largest not refused")
    for kind, word in (("sixj", "table not symmetric"), ("beta", "REJECTED: cell at")):
        refused(work, BOX, kind, word)
        done.append(kind)
    run(BOX, [BOX / "weights.py", 930, 1000, work / "wt", 9, 54])
    b = array("q")
    b.frombytes((work / "wt").read_bytes())
    b[49] += b[49]//1000000
    (work / "wt").write_bytes(b.tobytes())
    try:
        same_weights(work / "wt", 930, 1000, 9, 54)
    except ValueError as x:
        need(str(x) == "weight table", "weight")
        done.append("weight")
    need(done[-1] == "weight", "control weight not refused")
    text = "".join(subprocess.run([str(work / "states"), str(e)], capture_output=True, text=True, check=True).stdout for e in (4, 6, 8, 10, 12))
    lines = text.split("\n")
    code = "import sys; sys.path[:0] = [%r]; import final; final.read_states(sys.stdin.read())" % str(BOX)
    for t, ok in ((text, True), ("\n".join(l for l in lines if not l.startswith("R 12 3 1^12")), False)):
        r = subprocess.run([sys.executable, "-I", "-B", "-c", code], input=t, capture_output=True, text=True, check=False)
        need((r.returncode == 0) == ok and (ok or "number of states of the slice" in r.stderr), "states")
    done.append("states")
    need("63" == run(BOX, [BOX / "rounds.py", 359, 835]).strip(), "rounds")
    need("REJECTED" in run(BOX, [BOX / "rounds.py", 359, 800], False), "rate")
    need("REJECTED" in run(BOX, [BOX / "rounds.py", 460, 990], False), "limit")
    done += ["rate", "limit"]
    print("REJECTED|%s|%d/%d|PASS" % (",".join(done), len(done), len(done)))


def main():
    pins()
    receipt()
    with tempfile.TemporaryDirectory() as d:
        work = Path(d)
        if "--full" in sys.argv:
            out = run(BOX, [BOX / "cover.py", BOX, work / "full"])
            need(out.encode() == RECEIPT.read_bytes(), "replay of the cover")
            print("REPLAY|cover.py|20 couplings and all cells|byte-identical|PASS")
        code = "import sys; sys.path[:0] = [%r]; import cover; cover.Work(%r, %r)" % (str(BOX), str(BOX), str(work / "w"))
        r = subprocess.run([sys.executable, "-I", "-B", "-c", code], capture_output=True, text=True, check=False)
        need(r.returncode == 0, "build: "+r.stderr[-300:])
        recoupling(work / "w" / "sixj.bin")
        weight_tables(work / "w")
        faces()
        used = insertion()
        print("INSERTION|couplings=20|fields=81|largest_used_part_of_the_allowance=%d,%d /1000|PASS" % tuple(used))
        layer(work / "w")
        controls(work / "w")
    print("STATUS|class=PROOF_CANDIDATE|checked_endpoint=17/50|YM4-27S=OPEN|YM4-Q10=OPEN|owner_read=VERSION_BEFORE_THE_REPAIR|external_review=NONE_RECORDED")


if __name__ == "__main__":
    main()
