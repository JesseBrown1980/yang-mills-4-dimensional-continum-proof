#!/usr/bin/env python3
"""Review 130: the two matrices of Review 129 and the one of Review 130, rebuilt and tested on the full space.

The method is the second reader's, rewritten here with integers only (his program used rational numbers from a
library that this repository does not admit).  It shares no code with window129.py or window130.py; the tables of
parameters are copied.  Links are pairs of end points.  Filling costs come from cancelling letters one pair at a
time, not from areas.  No reflection symmetry is used: all 459 pivots are taken in one elimination, in units of
2^-48, with the rounding of every step subtracted from the diagonal.

It also tests, on exact integer instances, the second reader's additive form of the Wilson bound,
    D2S(a,a) >= F^2(a) - (6 delta + 12 delta^2) |a|^2.
"""
import hashlib
import struct
from itertools import combinations, permutations, product
from math import isqrt

AT_100 = {
    "margin": 249,
    "mean": 827,
    "squares": {
        (0, (0, 0, 1)): (10000, 12),
        (0, (0, 1, 2)): (10000, 4),
        (0, (1, 2, 2)): (10000, 2),
        (1, (0, 1, 1)): (2412, 20),
        (1, (1, 1, 2)): (3028, 20),
        (2, (0, 0, 1)): (1834, 20),
        (2, (0, 1, 2)): (1755, 20),
        (2, (1, 2, 2)): (1320, 10),
        (3, (0, 1, 1)): (1294, 20),
        (3, (1, 1, 2)): (1189, 10),
        (4, (0, 0, 1)): (578, 20),
        (4, (0, 1, 2)): (526, 20),
        (4, (1, 2, 2)): (274, 10),
        (5, (0, 1, 1)): (648, 10),
        (5, (1, 1, 2)): (378, 10),
    },
    "links": {
        (0, (0, 0, 0)): 867,
        (0, (0, 0, 2)): 867,
        (0, (0, 2, 2)): 867,
        (0, (2, 2, 2)): 867,
        (1, (0, 0, 1)): 1924,
        (1, (0, 1, 2)): 2222,
        (1, (1, 2, 2)): 2751,
        (2, (0, 0, 0)): 2671,
        (2, (0, 0, 2)): -2298,
        (2, (0, 2, 2)): -3325,
        (2, (2, 2, 2)): -4610,
        (3, (0, 0, 1)): -456,
        (3, (0, 1, 2)): 679,
        (3, (1, 2, 2)): 527,
        (4, (0, 0, 0)): 932,
        (4, (0, 0, 2)): -1163,
        (4, (0, 2, 2)): -1398,
        (4, (2, 2, 2)): -1849,
        (5, (0, 0, 1)): -312,
        (5, (0, 1, 2)): 46,
        (5, (1, 2, 2)): -309,
    },
    "divergence": {
        (1, (0, 0, 0)): 12360,
        (1, (0, 0, 2)): 4845,
        (1, (0, 2, 2)): 3364,
        (1, (2, 2, 2)): 3118,
        (3, (0, 0, 2)): 2402,
        (3, (0, 2, 2)): 2006,
        (3, (2, 2, 2)): 1777,
        (5, (0, 0, 0)): 2057,
        (5, (0, 0, 2)): 1658,
        (5, (0, 2, 2)): 1443,
        (5, (2, 2, 2)): 1483,
    },
}

FLOOR_100 = {
    "margin": 2000,
    "mean": 1712,
    "squares": {
        (0, (0, 0, 1)): (10000, 16),
        (0, (0, 1, 2)): (10000, 4),
        (0, (1, 2, 2)): (10000, 3),
        (1, (0, 1, 1)): (3036, 30),
        (1, (1, 1, 2)): (2726, 20),
        (2, (0, 0, 1)): (3326, 30),
        (2, (0, 1, 2)): (2633, 20),
        (2, (1, 2, 2)): (2138, 10),
        (3, (0, 1, 1)): (197, 20),
        (3, (1, 1, 2)): (0, 30),
        (4, (0, 0, 1)): (1280, 30),
        (4, (0, 1, 2)): (516, 20),
        (4, (1, 2, 2)): (0, 30),
        (5, (0, 1, 1)): (666, 10),
        (5, (1, 1, 2)): (136, 10),
    },
    "links": {
        (0, (0, 0, 0)): 2000,
        (0, (0, 0, 2)): 2000,
        (0, (0, 2, 2)): 2000,
        (0, (2, 2, 2)): 2000,
        (1, (0, 0, 1)): 4262,
        (1, (0, 1, 2)): 4652,
        (1, (1, 2, 2)): 4177,
        (2, (0, 0, 0)): -93,
        (2, (0, 0, 2)): 1758,
        (2, (0, 2, 2)): -854,
        (2, (2, 2, 2)): -2524,
        (3, (0, 0, 1)): 279,
        (3, (0, 1, 2)): -796,
        (3, (1, 2, 2)): -1280,
        (4, (0, 0, 0)): 419,
        (4, (0, 0, 2)): -2466,
        (4, (0, 2, 2)): -4146,
        (4, (2, 2, 2)): -5262,
        (5, (0, 0, 1)): 1630,
        (5, (0, 1, 2)): 128,
        (5, (1, 2, 2)): -915,
    },
    "divergence": {
        (1, (0, 0, 0)): 20000,
        (1, (0, 0, 2)): 9183,
        (1, (0, 2, 2)): 6224,
        (1, (2, 2, 2)): 5518,
        (3, (0, 0, 2)): 5136,
        (3, (0, 2, 2)): 3812,
        (3, (2, 2, 2)): 3282,
        (5, (0, 0, 0)): 3989,
        (5, (0, 0, 2)): 3084,
        (5, (0, 2, 2)): 2626,
        (5, (2, 2, 2)): 2661,
    },
}

AT_90 = {
    "margin": 1,
    "mean": 744,
    "squares": {
        (0, (0, 0, 1)): (10000, 12),
        (0, (0, 1, 2)): (10000, 4),
        (0, (1, 2, 2)): (10000, 2),
        (1, (0, 1, 1)): (2412, 20),
        (1, (1, 1, 2)): (3028, 20),
        (2, (0, 0, 1)): (1834, 20),
        (2, (0, 1, 2)): (1755, 20),
        (2, (1, 2, 2)): (1320, 10),
        (3, (0, 1, 1)): (1294, 20),
        (3, (1, 1, 2)): (1189, 10),
        (4, (0, 0, 1)): (578, 20),
        (4, (0, 1, 2)): (526, 20),
        (4, (1, 2, 2)): (274, 10),
        (5, (0, 1, 1)): (648, 10),
        (5, (1, 1, 2)): (378, 10),
    },
    "links": {
        (0, (0, 0, 0)): 691,
        (0, (0, 0, 2)): 691,
        (0, (0, 2, 2)): 691,
        (0, (2, 2, 2)): 691,
        (1, (0, 0, 1)): 2237,
        (1, (0, 1, 2)): 2157,
        (1, (1, 2, 2)): 2652,
        (2, (0, 0, 0)): 3256,
        (2, (0, 0, 2)): -2080,
        (2, (0, 2, 2)): -3033,
        (2, (2, 2, 2)): -4289,
        (3, (0, 0, 1)): -494,
        (3, (0, 1, 2)): 537,
        (3, (1, 2, 2)): 429,
        (4, (0, 0, 0)): 398,
        (4, (0, 0, 2)): -1089,
        (4, (0, 2, 2)): -1345,
        (4, (2, 2, 2)): -1768,
        (5, (0, 0, 1)): -526,
        (5, (0, 1, 2)): -52,
        (5, (1, 2, 2)): -403,
    },
    "divergence": {
        (1, (0, 0, 0)): 11124,
        (1, (0, 0, 2)): 4361,
        (1, (0, 2, 2)): 3028,
        (1, (2, 2, 2)): 2806,
        (3, (0, 0, 2)): 2162,
        (3, (0, 2, 2)): 1805,
        (3, (2, 2, 2)): 1599,
        (5, (0, 0, 0)): 1851,
        (5, (0, 0, 2)): 1492,
        (5, (0, 2, 2)): 1299,
        (5, (2, 2, 2)): 1335,
    },
}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def ceiling(p, q):
    return -((-p) // q)


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


class Sum:
    """An array of exact rationals, kept as integer numerators by denominator."""

    def __init__(self):
        self.parts = {}

    def add(self, at, num, den):
        g = gcd(abs(num), den)
        part = self.parts.setdefault(den // g, {})
        part[at] = part.get(at, 0) + num // g

    def over_common(self):
        base = 1
        for den in self.parts:
            base = base * den // gcd(base, den)
        out = {}
        for den, part in self.parts.items():
            lift = base // den
            for at, num in part.items():
                out[at] = out.get(at, 0) + num * lift
        return out, base


# ------------------------------------------------------------------ the window, by end points
AXES = (1, 2, 3, 4)                            # a letter is an axis with a sign
O = (0, 0, 0, 0)
CELL = sorted(product((-1, 0, 1), repeat=4))
SITES = sorted(product(range(-1, 5), (-1, 0, 1), (-1, 0, 1), (-1, 0, 1)))


def go(v, h, n=1):
    a = abs(h) - 1
    return v[:a] + (v[a] + (n if h > 0 else -n),) + v[a + 1:]


HERE = set(SITES)
EDGES = [(v, go(v, h)) for v in SITES for h in AXES if go(v, h) in HERE]
L = len(EDGES)
STEP = {(v, w): (i, 1) for i, (v, w) in enumerate(EDGES)}
STEP.update({(w, v): (i, -1) for i, (v, w) in enumerate(EDGES)})
CUT = [u[0] == 1 and v[0] == 2 for u, v in EDGES]
END = go(O, 1, 3)
D4 = [sum(abs(x - b) for base in (go(O, 1), go(O, 1, 2)) for b, x, y in zip(base, u, v) if x == y) for u, v in EDGES]


def place(points, axis=0, side=1):
    """Twice the barycentre: distance to the face on the given side, then sorted transverse distances."""
    c = [2 * sum(z) // len(points) for z in zip(*points)]
    d = abs(c.pop(axis) - 3 * side)
    return d, tuple(sorted(abs(t) for t in c))


def shares(table, target):
    counts = []
    for size, kind in ((1, "links"), (2, "squares")):
        seen = dropped = 0
        for v in CELL:
            for dirs in combinations(AXES, size):
                points = [v]
                for h in dirs:
                    points += [go(w, h) for w in points]
                faces = [(h - 1, 1) for h in dirs if v[h - 1] == 1]
                if len(faces) == 2:
                    dropped += 1
                    continue
                total = 0
                for a, s in faces or product(range(4), (-1, 1)):
                    entry = table[kind][place(points, a, s)]
                    if size == 2:
                        need(entry[0] >= 0 and entry[1] > 1, "square entry")
                        entry = entry[0]
                    total += entry
                need(total == 10000 if size == 2 else total >= target, "shares")
                seen += 1
        counts.append((seen, dropped))
    need(counts == [(324, 0), (432, 54)], "cell counts")


# ------------------------------------------------------------------ paths
MEMORY = {}


def fill(loop):
    """Fewest swaps of unlike neighbours that cancel a closed word, over all orders of removing inverse pairs."""
    if not loop:
        return 0
    if loop in MEMORY:
        return MEMORY[loop]
    last, options = {}, []
    for j, a in enumerate(loop):
        if -a in last and last[-a] > last.get(a, -1):
            i = last[-a]
            rest = loop[:i] + loop[i + 1:j] + loop[j + 1:]
            options.append(j - i - 1 + fill(rest))
            if i + 1 == j:
                options = [options[-1]]
                break
        last[a] = j
    MEMORY[loop] = min(options)
    return MEMORY[loop]


def back(w):
    return tuple(-a for a in reversed(w))


def path_sums(shorten):
    first = second = words = shortened = removed = 0
    mean, turn, scalar, load = ([0] * L for _ in range(4))
    skew = {}
    for z in CELL:
        orders = sorted(permutations(tuple(a * z[a - 1] for a in AXES if z[a - 1])))
        unit = 576 // (len(orders) * len(orders))
        for left in orders:
            for right in orders:
                word = left + (1, 1, 1) + back(right)
                n = fill(word + (-1, -1, -1))
                spot, links = O, []
                for letter in word:
                    after = go(spot, letter)
                    links.append(STEP[spot, after])
                    spot = after
                need(spot == END and sum(CUT[i] for i, _ in links) == 1, "path")
                words += 1
                first += unit * n
                second += unit * n * n
                if shorten:
                    kept = []
                    for i, s in links:
                        if kept and kept[-1] == (i, -s):
                            kept.pop()
                            removed += 2
                        else:
                            kept.append((i, s))
                    shortened += len(kept) != len(links)
                    links = kept
                size = [D4[i] for i, _ in links]
                whole = 2 * sum(size)
                near = []
                for r in range(len(size)):
                    start = 2 * sum(size[:r]) + size[r]
                    near.append(min(start, whole - start))
                for r, (i, s) in enumerate(links):
                    mean[i] += unit * s
                    turn[i] += unit * min(whole, 8 * n + 2 * near[r])
                    scalar[i] += unit * (3 * n + 20)
                    load[i] += unit * (24 * n + 160) * (2 if CUT[i] else 1)
                    for q, (j, t) in enumerate(links):
                        if q != r:
                            skew[i, j] = skew.get((i, j), 0) + unit * s * t * (1 if r < q else -1)
                            pair = 160 + min(3 * whole, 24 * n + 6 * near[r] + 6 * near[q])
                            load[i] += unit * pair * (2 if CUT[j] else 1)
    need((words, first, second) == (10473, 311040, 2556288), "path moments")
    need((shortened, removed) == ((2618, 5236) if shorten else (0, 0)), "shortened words")
    return mean, turn, scalar, {k: v for k, v in skew.items() if v}, load


# ------------------------------------------------------------------ the matrices
def matrix(table, sums, inverse, stretch, full):
    """delta = 1/inverse, stretch = (a, b), rho = 2/5.  Exact real and imaginary parts, each over one denominator."""
    a, b = stretch
    k = inverse * inverse
    r = k - 72
    # s^2 (r0^2 - (9 delta/8)^2) >= 1 with r0 = r/k covers 1/|M| and 2 arcsin(x/2) <= x / sqrt(1 - x^2/4)
    need(r > 0 and a * a * (64 * r * r - 81 * k) >= 64 * b * b * k * k, "frame stretch")
    need(a * a * (162 * k - 4438) >= b * b * 162 * k, "mean stretch")
    need(inverse >= 30, "face estimate")
    gn, gd = a, b * inverse                      # stretched angle
    en, ed = a * a, b * b * k                    # its square
    mn, md = (54 * inverse + 180) * 72, 72 * k - 7225
    cn, cd = (6 * k - 5, 10 * k) if full else (1, 1)   # 1 - 1/(2k) - 2/5
    shares(table, table["margin"] + (ceiling((6 * inverse + 18) * 10000, k) if full else 0))
    real, imaginary = Sum(), Sum()

    def square(row, num, den):
        for i, s in row:
            for j, t in row:
                real.add((i, j), num * s * t, den)

    for i, e in enumerate(EDGES):
        real.add((i, i), -table["links"][place(e)], 10000)
    squares = sites = 0
    for v in SITES:
        if v not in (O, END):
            sites += 1
            star = [STEP[v, w] for h in AXES for w in (go(v, h), go(v, -h)) if (v, w) in STEP and not CUT[STEP[v, w][0]]]
            weight = table["divergence"][place([v])]
            need(weight >= 0, "divergence weight")
            square(star, weight, 100)
            total = sum(D4[i] for i, _ in star)
            for i, _ in star:
                real.add((i, i), -weight * en * total * D4[i], 1600 * ed)
        for g, h in combinations(AXES, 2):
            far = go(go(v, g), h)
            if far not in HERE:
                continue
            squares += 1
            corners = (v, go(v, g), far, go(v, h))
            ring = [STEP[corners[c - 1], corners[c]] for c in range(4)]
            part, inv = table["squares"][place(corners)]
            square(ring, cn * part * (inv - 1), cd * 10000 * inv)
            for c in corners:
                cost = {}
                for i, _ in ring:
                    cost[i] = D4[i]
                    if c not in EDGES[i]:
                        cost[i] += sum(2 * D4[j] for j, _ in ring if c in EDGES[j] and set(EDGES[i]) & set(EDGES[j]))
                total = sum(cost.values())
                for i, x in cost.items():
                    real.add((i, i), -cn * part * (inv - 1) * en * total * x, cd * 10000 * 64 * ed)
    need((L, squares, sites) == (459, 486, 160), "geometry")
    mean, turn, scalar, skew, load = sums
    weight = table["mean"]
    need(weight >= 0, "mean weight")
    square_row = [(i, v) for i, v in enumerate(mean) if v]
    square(square_row, weight, 100 * 46656 * 46656)
    g = [ceiling(10000 * u, 8 * 46656) + ceiling(10000 * 20 * gn * v, 9 * gd * 46656) for u, v in zip(turn, scalar)]
    need(min(g) > 0, "mean error weights")
    total = sum(3 * x if c else x for x, c in zip(g, CUT))
    for i in range(L):
        real.add((i, i), -weight * en * total * g[i], 100 * ed * 10000 * 10000 * (3 if CUT[i] else 1))
        if full:
            bound = ceiling(1000 * load[i], 24 * 46656 * (2 if CUT[i] else 1))
            real.add((i, i), -mn * gn * bound, md * gd * 1000)
    if full:
        for at, v in skew.items():
            imaginary.add(at, mn * v, md * 46656)
    x, y = real.over_common(), imaginary.over_common()
    need(all(x[0].get((j, i), 0) == v for (i, j), v in x[0].items()), "real part symmetric")
    need(all(y[0].get((j, i), 0) == -v for (i, j), v in y[0].items()), "imaginary part antisymmetric")
    return x, y


def digest(x, y):
    """Both arrays rounded to 10^-7 as in the other program, 459 units taken from the real diagonal."""
    out = hashlib.sha256()
    for (table, base), less in ((x, L), (y, 0)):
        for i in range(L):
            line = []
            for j in range(L):
                v = table.get((i, j), 0) * 10000000
                near = (2 * abs(v) + base) // (2 * base)
                line.append((near if v >= 0 else -near) - (less if i == j else 0))
            out.update(struct.pack(">459q", *line))
    return out.hexdigest()


def pivots(x, y):
    """Lower bounds for the Schur complements, in units of 2^-48.

    Only the upper triangle is stored.  Taking a floor moves each of the two components by less than one unit, so
    an m by m Hermitian matrix moves by at most 2m in norm; 2m units are taken from its diagonal every time."""
    unit = 281474976710656
    re = [[0] * L for _ in range(L)]
    im = [[0] * L for _ in range(L)]
    for (table, base), store in ((x, re), (y, im)):
        for (i, j), v in table.items():
            if i <= j:
                store[i][j] = v * unit // base
    for i in range(L):
        re[i][i] -= 2 * L
    least = None
    for k in range(L):
        a, b = re[k], im[k]
        p = a[k]
        need(p > 0 and b[k] == 0, "pivot not positive")
        least = p if least is None else min(least, p)
        left = L - k - 1
        for i in range(k + 1, L):
            u, v = a[i], b[i]
            s, t = re[i], im[i]
            if u or v:
                for j in range(i, L):
                    s[j] -= (u * a[j] + v * b[j]) // p
                    t[j] -= (u * b[j] - v * a[j]) // p
            s[i] -= 2 * left
            need(t[i] == 0, "real diagonal")
    return least


# ------------------------------------------------------------------ the additive Wilson bound
def times(p, q):
    a, b, c, d = p
    e, f, g, h = q
    return (a * e - b * f - c * g - d * h, a * f + b * e + c * h - d * g, a * g - b * h + c * e + d * f, a * h + b * g - c * f + d * e)


def size(p):
    return sum(v * v for v in p)


def at_most_root(a, r, b, c):
    """a * sqrt(r) + b <= sqrt(c), decided exactly; r, c >= 0."""
    def nonpositive(u, w):
        # u * sqrt(r) + w <= 0
        if u <= 0 and w <= 0:
            return True
        if u >= 0 and w >= 0:
            return u * u * r == 0 and w == 0
        return u * u * r <= w * w if w < 0 else u * u * r >= w * w
    if nonpositive(a, b):
        return True
    return nonpositive(2 * a * b, a * a * r + b * b - c)


def wilson():
    state = 28122026

    def draw(n):
        nonlocal state
        state = (state * 1103515245 + 12345) % 2147483648
        return state // 65536 % n
    close = 0
    for case in range(4000):
        links = []
        for _ in range(3):
            q = tuple(draw(15) - 7 for _ in range(4))
            links.append(q if size(q) else (1, 0, 0, 0))
        p = times(times(links[0], links[1]), links[2])
        turn = (40 + draw(60) if case % 2 else draw(9) - 4,) + tuple(draw(5) - 2 for _ in range(3))
        links.append(times((p[0], -p[1], -p[2], -p[3]), turn if size(turn) else (1, 0, 0, 0)))
        vary = [(0,) + tuple(draw(9) - 4 for _ in range(3)) for _ in range(4)]
        total = sum(size(a) for a in vary)
        whole = 1
        for q in links:
            whole *= size(q)
        loop, one, two = (1, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0)
        for q, a in zip(links, vary):
            qa = times(q, a)
            two = tuple(x + 2 * y + z for x, y, z in zip(times(two, q), times(one, qa), times(loop, times(qa, a))))
            one = tuple(x + y for x, y in zip(times(one, q), times(loop, qa)))
            loop = times(loop, q)
        four = 0
        for c in range(4):
            u, v = (1, 0, 0, 0), (0, 0, 0, 0)
            for j in range(4):
                q, a = links[(c + j) % 4], vary[(c + j) % 4]
                v = tuple(x + y for x, y in zip(times(v, q), times(u, times(q, a))))
                u = times(u, q)
            four += size(v)
        # times 4 whole^(3/2):  F^2 - D2S - 4 (1 - cos) |a|^2 <= sin |a|^2
        root = four - 16 * whole * total
        plain = 4 * whole * two[0] + 16 * whole * loop[0] * total
        sine = 16 * whole * whole * total * total * (whole - loop[0] * loop[0])
        need(at_most_root(root, whole, plain, sine), "additive Wilson bound")
        # how close: the same with half the sine term
        close += not at_most_root(2 * root, whole, 2 * plain, sine)
    need(close > 0, "no instance near the bound")
    return close


def main():
    need(isqrt(281474976710656) == 16777216 and max(D4) == 9 and sum(CUT) == 27, "constants")
    print("WINDOW links=459 squares=486 noncentral_sites=160 | end points and explicit cancellations, no symmetry used")
    kept, short = path_sums(False), path_sums(True)
    need(kept[0] == short[0] and kept[3] == short[3], "cancellation changed the mean or the pair form")
    print("PATHS words=10473 mean_n=20/3 mean_n2=2556288/46656 | words_changed=2618 passages_deleted=5236")
    for name, table, sums, inverse, stretch, full in (
            ("review129 full form 1/100", AT_100, kept, 100, (126, 125), True),
            ("review129 floor 1/100", FLOOR_100, kept, 100, (126, 125), False),
            ("review130 full form 1/90", AT_90, short, 90, (101, 100), True)):
        x, y = matrix(table, sums, inverse, stretch, full)
        print("ARRAYS sha256=%s | %s" % (digest(x, y), name))
        print("PIVOTS positive=459 least=%d/2^48 | %s" % (pivots(x, y), name))
    print("WILSON additive form | exact_instances=4000 above_half_the_sine_term=%d violations=0" % wilson())
    print("PASS full space, integers only")


if __name__ == "__main__":
    main()
