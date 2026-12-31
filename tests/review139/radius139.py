#!/usr/bin/env python3
"""Review 139, first program for the constants: the one of Review 137 with other tables and the sharper lift, in whole numbers.

Rational numbers are pairs of integers (class Q).  Matrices are integers over UNIT, rounded up.  Largest eigenvalues of
nonnegative matrices are bounded with a positive test vector.  usage: python3 -I -B radius139.py SETTING
"""
from itertools import permutations, product
from math import gcd, isqrt
import sys

# table angle 1/A, charge, surplus, cap 1/H on |a|, radius 1/R on |z|, background angle 1/B, floors on internal and crossing links, bound of D^2 log J, least beta
SETTINGS = {
    "36": (36, (12769, 1080000), (1, 400), 1000, 1034, 43, (1, 100), (1, 1000), 239, 10 ** 6),
    "48near": (48, (0, 1), (588, 10000), 400, 432, 93, (1, 20), (1, 40), 270, 10 ** 5),
    "48far": (48, (0, 1), (588, 10000), 283, 315, 150, (1, 20), (1, 40), 290, 10 ** 5),
    "60near": (60, (0, 1), (813, 10000), 360, 392, 180, (1, 10), (1, 20), 270, 10 ** 5),
    "60far": (60, (0, 1), (813, 10000), 276, 307, 480, (1, 10), (1, 20), 290, 10 ** 5),
}
A_, CHARGE, SURPLUS, H_, R_, B_, F_IN, F_CR, K_, B0 = SETTINGS[sys.argv[1]]
AX = (0, 1, 2, 3)
UNIT = 10 ** 9
TEN12 = 10 ** 12


def need(ok, what):
    if not ok:
        raise ValueError(what)


class Q:
    """an exact rational number"""
    __slots__ = ("p", "q")

    def __init__(s, p, q=1):
        need(q > 0, "denominator")
        g = gcd(p, q)
        s.p, s.q = p // g, q // g

    def __add__(s, o):
        o = o if isinstance(o, Q) else Q(o)
        return Q(s.p * o.q + o.p * s.q, s.q * o.q)
    __radd__ = __add__

    def __neg__(s):
        return Q(-s.p, s.q)

    def __sub__(s, o):
        return s + (-o if isinstance(o, Q) else -Q(o))

    def __rsub__(s, o):
        return -s + o

    def __mul__(s, o):
        o = o if isinstance(o, Q) else Q(o)
        return Q(s.p * o.p, s.q * o.q)
    __rmul__ = __mul__

    def over(s, o):
        o = o if isinstance(o, Q) else Q(o)
        need(o.p != 0, "division by zero")
        return Q(s.p * o.q, s.q * o.p) if o.p > 0 else Q(-s.p * o.q, -s.q * o.p)

    def sign(s, o):
        o = o if isinstance(o, Q) else Q(o)
        return s.p * o.q - o.p * s.q

    def __lt__(s, o): return s.sign(o) < 0

    def __le__(s, o): return s.sign(o) <= 0

    def __gt__(s, o): return s.sign(o) > 0

    def __ge__(s, o): return s.sign(o) >= 0

    def __eq__(s, o): return s.sign(o) == 0

    def __abs__(s): return Q(abs(s.p), s.q)

    def up(s, unit=UNIT):
        return -((-s.p * unit) // s.q)

    def down(s, unit=UNIT):
        return (s.p * unit) // s.q


def root_up(x):
    return Q(isqrt(x.down(TEN12 * TEN12)) + 1, TEN12)


def root_down(x):
    return Q(isqrt(x.down(TEN12 * TEN12)), TEN12)


def dec(x, k=6, lower=False):
    """decimal text of a nonnegative rational, rounded up, or down for a lower bound"""
    ten = int("1" + "0" * k)
    t = x.down(ten) if lower else x.up(ten)
    return str(t // ten) + "." + str(t % ten).zfill(k)


def move(x, a, k=1):
    y = list(x)
    y[a] += k
    return tuple(y)


def shell(v):
    return sum(abs(t) for t in v)


# ---------------------------------------------------------------- the path mean of one face
def reduced_words():
    """weight and links (link, sign) of every path from the centre 0 to the centre 3 e_0, retraced links cancelled"""
    out = []
    for z in product((-1, 0, 1), repeat=4):
        orders = list(permutations([a for a in AX if z[a]]))
        for left in orders:
            for right in orders:
                x, word = (0, 0, 0, 0), []
                for a, s in [(a, z[a]) for a in left] + [(0, 1)] * 3 + [(a, -z[a]) for a in reversed(right)]:
                    y = move(x, a, s)
                    e = (min(x, y), a)
                    if word and word[-1] == (e, -s):
                        word.pop()
                    else:
                        word.append((e, s))
                    x = y
                need(x == (3, 0, 0, 0), "path end")
                out.append((Q(1, 81 * len(orders) * len(orders)), word))
    return out


def crossing(e):
    return e[1] == 0 and e[0][0] == 1


WORDS = reduced_words()
need(sum((w for w, _ in WORDS), Q(0)) == 1, "weights")
need(all(sum(crossing(e) for e, _ in p) == 1 for _, p in WORDS), "every path crosses the face once")
need(all(len({e for e, _ in p}) == len(p) for _, p in WORDS), "no link twice in a word")
LEN1 = sum((w * len(p) for w, p in WORDS), Q(0))                      # E|P|
LEN2 = sum((w * (len(p) * len(p)) for w, p in WORDS), Q(0))           # E|P|^2
M_, N_ = {}, {}                                                       # E[l in P] and E[|P| ; l in P]
for w, p in WORDS:
    for e, _ in p:
        M_[e] = M_.get(e, Q(0)) + w
        N_[e] = N_.get(e, Q(0)) + w * len(p)
print("words", len(WORDS), "longest", max(len(p) for _, p in WORDS), "E|P| %d/%d" % (LEN1.p, LEN1.q), "E|P|^2 %d/%d" % (LEN2.p, LEN2.q), "links", len(M_))


# ---------------------------------------------------------------- one block: 80 sites, 216 internal links, eight faces
ORIGIN = (0, 0, 0, 0)
BLOCK = list(product((-1, 0, 1), repeat=4))
SITES = [v for v in BLOCK if v != ORIGIN]
AT = {v: i for i, v in enumerate(SITES)}
LINKS = [(v, a) for v in BLOCK for a in AX if v[a] < 1]
FACES = [(a, side) for a in AX for side in (0, 1)]
FAR = [max(shell(v), shell(move(v, a))) for v, a in LINKS]
ENDS = [[AT[p] for p in (v, move(v, a)) if p != ORIGIN] for v, a in LINKS]


def in_window(link, a, side):
    """a link of the block, seen in the window of its face in direction a; side 0: the block is the source, side 1: the target"""
    x, b = link

    def swap(k):
        return a if k == 0 else (0 if k == a else k)
    y = [x[swap(k)] for k in AX]
    if side:
        y[0] += 3
    return tuple(y), swap(b)


need((len(SITES), len(LINKS)) == (80, 216), "block")
MB = [sum((M_.get(in_window(l, a, s), Q(0)) for a, s in FACES), Q(0)) for l in LINKS]
NB = [sum((N_.get(in_window(l, a, s), Q(0)) for a, s in FACES), Q(0)) for l in LINKS]
MC = max((v for e, v in M_.items() if crossing(e)), key=lambda t: t.up())
NC = max((v for e, v in N_.items() if crossing(e)), key=lambda t: t.up())
need(sum(MB, Q(0)) + 4 * sum((v for e, v in M_.items() if crossing(e)), Q(0)) == 4 * LEN1, "every letter counted once per block")
for j in (1, 2, 3, 4):
    print("shell", j, "links", FAR.count(j), "occurrences <=", dec(max((t for t, f in zip(MB, FAR) if f == j), key=lambda t: t.up())),
          "weighted <=", dec(max((t for t, f in zip(NB, FAR) if f == j), key=lambda t: t.up())))
print("crossing link", "occurrences", dec(MC), "weighted <=", dec(NC))


# ---------------------------------------------------------------- squares at a face and deviations in the window with midpoint 3/2
def deviation(x, a):
    return Q(sum(abs(2 * x[j] - (3 if j == 0 else 0)) for j in AX if j != a), 4)


ACROSS = [(1,) + t for t in product((-1, 0, 1), repeat=3)]
PAIRS = [(x, j) for x in ACROSS for j in (1, 2, 3) if x[j] < 1]
SINGLE = sum(1 for x in ACROSS for j in (1, 2, 3) for k in (-1, 1) if abs(x[j] + k) > 1)
SIDES = sum((deviation(x, j) + deviation(move(x, 0), j) for x, j in PAIRS), Q(0))
TOPS = sum((deviation(x, 0) + deviation(move(x, j), 0) for x, j in PAIRS), Q(0))
TOPS2 = sum((deviation(x, 0) * deviation(move(x, j), 0) for x, j in PAIRS), Q(0))
HALF = Q(0)
for w, p in WORDS:
    t = Q(0)
    for e, _ in p:
        if crossing(e):
            t = t + deviation(*e).over(2)
            break
        t = t + deviation(*e)
    HALF = HALF + w * t * t
print("squares with one crossing link", SINGLE, "with two", len(PAIRS), "sums %d %d %d" % (SIDES.p, TOPS.p, TOPS2.p), "half word %d/%d" % (HALF.p, HALF.q))
need((SINGLE, len(PAIRS)) == (54, 54) and SIDES == 99 and TOPS == 99 and TOPS2 == 48 and HALF == Q(1057, 54), "counts of the sharper bound")

# ---------------------------------------------------------------- constants at the angle of the table
need(A_ >= 36, "the frame estimates and the constant 3998/1000 are proved up to 1/36")
d = Q(1, A_)
D = Q(101, 100) * d
eps = HALF * D * D
ex = 1 - eps
eq = (2 * eps).over(2 * ex - eps)
LAMBDA = 2 * eps + (1 - ex + eps) * eq + (eq * eq).over(2)
LEMMA = SINGLE * d + SIDES * d * D + TOPS2.over(2) * d * D * D
MU_U = LEMMA.over(1 - LAMBDA)
MU_CERT = (54 * d + 72 * d * d).over(1 - Q(7225, 72) * d * d) if A_ == 36 else Q(11, 10) * MU_U      # the bound inside the certificate: Review 134, or with room 11/10
CHANGE = 4 * ((TOPS + SIDES) * D + len(PAIRS) * d)                    # change of the squares with two crossing links, per X
print("lambda", dec(LAMBDA), "multiplier of a small field <=", dec(MU_U), "covered by the certificate", dec(MU_CERT, lower=True))
need(MU_U <= MU_CERT, "multiplier of a small field")


def invert(rows):
    n = len(rows)
    m = [r[:] + [Q(1 if i == j else 0) for j in range(n)] for i, r in enumerate(rows)]
    for i in range(n):
        p = Q(1).over(m[i][i])
        m[i] = [t * p if t.p else t for t in m[i]]
        for k in range(n):
            f = m[k][i]
            if k != i and f.p:
                m[k] = [s - f * t if t.p else s for s, t in zip(m[k], m[i])]
    return [r[n:] for r in m]


def bound(m, rounds=50):
    """upper bound of the spectral radius of a nonnegative matrix over UNIT: the largest (m v)_i / v_i, v positive"""
    v = [UNIT] * len(m)
    for _ in range(rounds):
        w = [sum(a * b for a, b in zip(r, v)) for r in m]
        top = max(w)
        v = [t * UNIT // top + 1000 for t in w]
    return max((Q(sum(a * b for a, b in zip(r, v)), v[i] * UNIT) for i, r in enumerate(m)), key=lambda t: t.up(TEN12))


def gram(m):
    return [[-((-sum(a * b for a, b in zip(r, s))) // UNIT) for s in m] for r in m]


def norm(m):
    return root_up(bound(gram(m)))


# the grounded block: K = (B*B)^-1 B*
SQ = [[Q(0)] * 80 for _ in range(80)]
for ends in ENDS:
    for i in ends:
        for j in ends:
            SQ[i][j] = SQ[i][j] + (1 if i == j else -1)
GREEN = invert(SQ)


def green(i, p):
    return GREEN[i][AT[p]] if p != ORIGIN else Q(0)


ABSK = [[abs(green(i, v) - green(i, move(v, a))).up() for v, a in LINKS] for i in range(80)]
FRAME = [d * Q(250, 249) * Q(f - 1, 2) for f in FAR]                  # |G_W - B| on each end of a link
MOVE = [(2 * (Q(250, 249) * (2 * f - 1) + 1).over(root_down(Q(3998, 1000))) + 1).up() for f in FAR]      # change of the frame of a link, per X
KE = [[0] * 80 for _ in range(80)]
KP = [[0] * 80 for _ in range(80)]
for i in range(80):
    for l in range(216):
        t = (FRAME[l] * ABSK[i][l]).up(1)
        for p in ENDS[l]:
            KE[i][p] += t
            KP[i][p] += ABSK[i][l]
RADIUS = bound(KE)
need(RADIUS < 1, "frame equation")
KC = [[-((-ABSK[i][l] * MOVE[l]) // UNIT) for l in range(216)] for i in range(80)]
OMEGA = [r[:] for r in KC]                                            # iterate w = KC + KE w, then add a little and test the inequality
for _ in range(30):
    cols = list(zip(*OMEGA))
    OMEGA = [[KC[i][l] - ((-sum(a * b for a, b in zip(KE[i], cols[l]))) // UNIT) for l in range(216)] for i in range(80)]
OMEGA = [[t + 1000 for t in r] for r in OMEGA]
for l in range(216):
    col = [OMEGA[p][l] for p in range(80)]
    need(all(UNIT * (col[i] - KC[i][l]) >= sum(a * b for a, b in zip(KE[i], col)) for i in range(80)), "bound of the generator")
print("frame equation contracts by", dec(RADIUS), "; |omega| <= X |w| times", dec(norm(OMEGA)))

# ---------------------------------------------------------------- the form at distance X, for |z| <= Z
X, Z = Q(1, H_), Q(1, R_)
BACK = Q(1, B_)
S_IN = Q(*CHARGE) + 8 * Q(*SURPLUS)                                   # charge and surplus of the certificate: eight windows
S_CR = Q(*SURPLUS)                                                    # one window
FLOOR_IN, FLOOR_CR = Q(*F_IN), Q(*F_CR)
alpha = 1 - LAMBDA - LEN1 * X
need(alpha > 0, "lift")
LIFT = Z + (LEN2 * Z * Z).over(2 * alpha)                             # the residual of the constraints at z vanishes to first order (note, section 2)
need(LIFT < X, "the lift keeps |a| below X")
need(BACK + 4 * X <= d, "angles stay below the angle of the table")
MU_W = (LEMMA + CHANGE * X).over(alpha)
need(MU_W <= MU_CERT, "multiplier at distance X")
DMU = (4 * SINGLE + CHANGE + MU_U * LEN1).over(alpha)
ONE = 1 + X * X
GRAD = [(24 + MU_U * n + DMU * m) * X * ONE for m, n in zip(MB, NB)]
GRAD_CR = (24 + MU_U * NC + DMU * MC) * X * ONE
print("multiplier at distance X <=", dec(MU_W), "; its change <=", dec(DMU), "X; gradient <=", dec(max(GRAD, key=lambda t: t.up()).over(X)), "X inside,", dec(GRAD_CR.over(X)), "X on crossing links")
SUM2 = [[sum(OMEGA[p][k] for p in ends) for k in range(216)] for ends in ENDS]                          # |omega_x| + |omega_y|, per X
FIRST = [(2 * (S_IN + g) * X) for g in GRAD]
LOSS = [[0] * 216 for _ in range(216)]
for l in range(216):
    for k in range(216):
        LOSS[l][k] = (FIRST[l] * SUM2[l][k]).up(1)
QUAD = [[0] * 216 for _ in range(216)]
for l in range(216):
    c = (3 * GRAD[l] * X * X).up()
    r = SUM2[l]
    q = [c * t for t in r]
    for i in range(216):
        f, row = r[i], QUAD[i]
        for k in range(216):
            row[k] += f * q[k]
TOTAL = [[(LOSS[i][k] + LOSS[k][i] + 1) // 2 + QUAD[i][k] // (UNIT * UNIT) + 1 + ((Q(7, 10) * X * GRAD[i]).up() if i == k else 0) for k in range(216)] for i in range(216)]
LAM = bound(TOTAL, 40)
AT_FACES = [[(Q(OMEGA[i][l] * root_up(Q(shell(v))).up(), UNIT)).up(1) for l in range(216)] for i, v in enumerate(SITES)]
OM_CR = norm(AT_FACES)
PER_FACE = [[N_.get(in_window(l, a, s), Q(0)).up() for l in LINKS] for a, s in FACES]
N_IN = root_up(2 * bound(gram(PER_FACE)))
N_CR = root_up(sum((v * v for e, v in N_.items() if crossing(e)), Q(0)))
R27, R2 = root_up(Q(27)), root_up(Q(2))
LIFT_IN, LIFT_CR = (R27 * X * N_IN).over(alpha), (R27 * X * N_CR).over(alpha)
KEEP_IN = S_IN * (1 - 2 * X * X) - LAM - 6 * GRAD_CR * X * X * OM_CR * OM_CR
KEEP_CR = S_CR * (1 - 2 * X * X) - Q(7, 10) * X * GRAD_CR
MIXED = 2 * (S_CR + GRAD_CR) * R2 * X * OM_CR
k = FLOOR_CR.over((1 - LIFT_CR) * (1 - LIFT_CR))
AA, BB, OFF = KEEP_IN - FLOOR_IN - k * LIFT_IN * LIFT_IN, KEEP_CR - k, MIXED.over(2) + k * LIFT_IN
print("losses inside a block <=", dec(LAM), "of", dec(S_IN, lower=True), "; norms", dec(N_IN), dec(N_CR), dec(OM_CR), "; lift", dec(LIFT), dec(LIFT_IN), dec(LIFT_CR))
print("what is left >=", dec(KEEP_IN, 9, True), dec(KEEP_CR, 9, True), "mixed <=", dec(MIXED, 9), "; test", dec(AA, 9, True), dec(BB, 9, True), "against", dec(OFF, 9))
need(AA > 0 and BB > 0 and AA * BB >= OFF * OFF, "floors")
print("sums", sum(map(sum, ABSK)), sum(map(sum, KE)), sum(map(sum, OMEGA)), sum(map(sum, LOSS)), sum(map(sum, QUAD)) // (UNIT * UNIT), sum(MOVE), sum(g.up() for g in GRAD))
print("CONVEX radius %d/%d background %d/%d table angle 1/%d floors %d/%d %d/%d" % (Z.p, Z.q, BACK.p, BACK.q, A_, FLOOR_IN.p, FLOOR_IN.q, FLOOR_CR.p, FLOOR_CR.q))

# ---------------------------------------------------------------- conditions that the note of Review 137 states without a program, at this cap and this angle
def conditions():
    """(name, left side, right side): left <= right in exact numbers; series are cut with an upper bound of the rest"""
    x2 = X * X
    series = X                                                        # |R| <= c |a| |a'|^2, c = sum over k >= 2 of (k-1) 2^k X^(k-2) / (k+1)!; the rest is below X
    fact, power = 6, Q(4)
    for k in range(2, 14):
        series = series + ((k - 1) * power).over(fact)
        power = power * 2 * X
        fact = fact * (k + 2)
    u = 4 * X
    turn = 2 * u * (1 + (u * u).over(6) * (1 + u * u))                # the angle of a gauge transformation from its chord 4X
    chord = X + 2 * Q(81, 10) * X
    arc = chord * (1 + (chord * chord).over(24) * (1 + chord * chord))

    def inverse2(t):
        """square of |J^-1(+-a) - 1| for |a| = t: t^2 + (1 - t cot t)^2, 1 - t cot t <= (t^2/3)(1 + t^2/5)"""
        c = (t * t).over(3) * (1 + (t * t).over(5))
        return t * t + c * c
    first = 2 * (Q(1, 3) * 2 * X + Q(8, 45) * X * x2)
    q_ = Q(250, 249) * d * Q(3, 2)
    return [("|R| 7/10", series, Q(7, 10)), ("1/J", Q(1).over(1 - x2.over(6)), 1 + x2), ("J", x2.over(3), 2 * x2), ("frame of a link", Q(3998, 1000), 4 - q_ * q_),
            ("mean over a block", Q(67, 12) * d * d, 1 - Q(249, 250) * Q(249, 250)), ("turn 81/10", turn, Q(81, 10) * X), ("moved frame 18", inverse2(arc), 324 * x2),
            ("frame 11/10", inverse2(X), Q(121, 100) * x2), ("block, first derivative", (1 + first) * (1 + first), Q(11, 10)), ("block, second derivative", 1 + Q(6, 5) * x2, Q(11, 10)),
            ("gradient of log det J", Q(2, 3) * (1 + x2), Q(1))]


LIST = conditions()
for name, left, right in LIST:
    need(left <= right, "condition: " + name)
print("conditions of the text", len(LIST), "hold at the cap 1/%d and the angle 1/%d" % (H_, A_))

# ---------------------------------------------------------------- the density
ONCE = bound([[KE[i][p] + (18 * X * KP[i][p]).up(1) for p in range(80)] for i in range(80)])
need(ONCE < 1, "injective")
K_NORM = Q(1).over(root_down(Q(8521, 100000)))                        # lowest eigenvalue of B*B: Reading of 28 December, section 2
BLOCK_INV = K_NORM.over(1 - norm(KE) - norm(KP) * X * Q(11, 10))
need(BLOCK_INV > 0, "block operator")
GROW = 1 + root_up(LIFT_IN * LIFT_IN + LIFT_CR * LIFT_CR)
GROW = GROW * GROW                                                    # |a'|^2 <= GROW |w|^2
TOPN = max(NB, key=lambda t: t.up())
IA = Q(1).over(alpha)
D_BLOCK = 4 * BLOCK_INV * BLOCK_INV * Q(11, 10) + 2 * BLOCK_INV * R2 * Q(4, 6) * Q(11, 10)
D_FACE = 3 * TOPN * ((1 + IA) * IA + IA * IA) * GROW
D_MEAN = (3 * TOPN * (1 + IA) * GROW).over(1 - 2 * eps)
D_LINK = 27 * X * TOPN * IA * GROW
ALL = D_BLOCK + D_FACE + D_MEAN + D_LINK
print("injective: contraction", dec(ONCE), "; second derivative of the logarithm of the density: blocks", dec(D_BLOCK, 2), "faces", dec(D_FACE, 2), "means", dec(D_MEAN, 2), "links", dec(D_LINK, 2), "sum", dec(ALL, 2))
need(ALL <= K_, "density")
need(B0 * FLOOR_CR - ALL >= Q(3, 4) * B0 * FLOOR_CR and B0 * FLOOR_IN - ALL >= Q(9, 10) * B0 * FLOOR_IN, "coupling")
print("DENSITY second derivative of the logarithm <= %d; log-concave for beta >= %d with 3/4 and 9/10 of the floors" % (K_, B0))
print("PASS")
