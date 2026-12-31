#!/usr/bin/env python3
"""Review 139, second program for the constants: the one of Review 137 with other tables and the sharper lift, without shared code and with other linear algebra.
Repaired: the test of the background angle had a factor 36 on the wrong side and accepted angles that are too large (found by another AI system, 31 December 2026).

The formulas follow the separate calculation of the second reader (30 December 2026), rewritten here in whole numbers.
Paths are walked and then reduced.  The block operator is inverted without fractions (Bareiss).  Matrix inequalities are
tested by a factor L L^T with an exact remainder.  usage: python3 -I -B own139.py SETTING
"""
from itertools import permutations, product
from math import isqrt
import sys

# angle of the table, charge and surplus over 10^4 (charge None: not used), cap, radius, background (all as 1/n), floors as 1/n, density bound, least coupling
CASES = {"36": (36, True, 25, 1000, 1034, 43, 100, 1000, 239, 1000000), "48near": (48, False, 588, 400, 432, 93, 20, 40, 270, 100000), "48far": (48, False, 588, 283, 315, 150, 20, 40, 290, 100000),
         "60near": (60, False, 813, 360, 392, 180, 10, 20, 270, 100000), "60far": (60, False, 813, 276, 307, 480, 10, 20, 290, 100000)}
ANG, CHARGED, SPARE, CAP, RAD, BG, FLOOR_I, FLOOR_C, DENS, BETA = CASES[sys.argv[1]]
FINE = 10 ** 15
WHOLE = 46656                                    # 81 * 24^2: one displaced position, two orders


def sure(ok, text):
    if not ok:
        raise ValueError(text)


def cdiv(a, b):
    return -(-a // b)


def fixed(p, q):
    """p/q over FINE, rounded up"""
    return cdiv(p * FINE, q)


def times(*v):
    """product of nonnegative numbers over FINE, rounded up"""
    o = FINE
    for t in v:
        o = cdiv(o * t, FINE)
    return o


def share(a, b):
    """a/b for a nonnegative number and a lower bound b > 0, over FINE, rounded up"""
    sure(b > 0, "divisor")
    return cdiv(a * FINE, b)


def root(a):
    return isqrt(a * FINE) + 1


def text(a, k):
    unit = FINE
    for _ in range(k):
        unit //= 10
    v = cdiv(a, unit)
    ten = FINE // unit
    return "%d.%s" % (v // ten, str(v % ten).zfill(k))


# paths, first walked, then reduced
def walk(steps):
    x, out = [0, 0, 0, 0], []
    for a, s in steps:
        if s > 0:
            out.append((tuple(x), a, 1))
            x[a] += 1
        else:
            x[a] -= 1
            out.append((tuple(x), a, -1))
    sure(x == [3, 0, 0, 0], "end")
    return out


def reduce_word(w):
    k = 0
    while k + 1 < len(w):
        if w[k][:2] == w[k + 1][:2] and w[k][2] + w[k + 1][2] == 0:
            w = w[:k] + w[k + 2:]
            k = max(k - 1, 0)
        else:
            k += 1
    return w


H = (-1, 0, 1)
visits, load = {}, {}
total = first = second = areas = halves = number = 0


def drift(x, a):
    """four times the deviation of a link from the middle of the window"""
    return (0 if a == 0 else abs(2 * x[0] - 3)) + sum(2 * abs(x[j]) for j in (1, 2, 3) if j != a)


for z in product(H, repeat=4):
    used = [a for a in range(4) if z[a]]
    ways = list(permutations(used))
    c = (24 // len(ways)) * (24 // len(ways))
    for go in ways:
        for back in ways:
            w = reduce_word(walk([(a, z[a]) for a in go] + [(0, 1), (0, 1), (0, 1)] + [(a, -z[a]) for a in back[::-1]]))
            here = [i for i, (x, a, _) in enumerate(w) if a == 0 and x[0] == 1]
            sure(len(here) == 1 and w[here[0]][2] == 1, "one passage of the face, forwards")
            sure(len({t[:2] for t in w}) == len(w), "a link twice")
            total += c
            number += 1
            first += c * len(w)
            second += c * len(w) * len(w)
            t = 2 * sum(drift(x, a) for x, a, _ in w[here[0] + 1:]) + drift(*w[here[0]][:2])            # the half behind the face, over 8
            halves += c * t * t
            for x, a, _ in w:
                visits[x, a] = visits.get((x, a), 0) + c
                load[x, a] = load.get((x, a), 0) + c * len(w)
sure(total == WHOLE and halves * 54 == 1057 * 64 * WHOLE, "weights and the half word")
print("paths", number, "mean length %d/%d" % (first, WHOLE), "mean square %d/%d" % (second, WHOLE))

# squares that contain a crossing link, found from the links
cross = {((1,) + t, 0) for t in product(H, repeat=3)}
found = set()
for x, _ in cross:
    for j in (1, 2, 3):
        for s in (0, -1):
            y = list(x)
            y[j] += s
            found.add((tuple(y), j))
one = two = tops = sides = both = 0
for y, j in found:
    up = list(y)
    up[j] += 1
    side = list(y)
    side[0] += 1
    a, b = (y, 0), (tuple(up), 0)
    if a in cross and b in cross:
        two += 1
        tops += drift(*a) + drift(*b)
        both += drift(*a) * drift(*b)
        sides += drift(y, j) + drift(tuple(side), j)
    else:
        one += 1
sure((one, two, tops, sides, both) == (54, 54, 4 * 99, 4 * 99, 16 * 48), "squares at a face")

# the links of one block and what its eight faces do to them
sites = [v for v in product(H, repeat=4) if any(v)]
place = {v: i for i, v in enumerate(sites)}
links = [(v, a) for v in product(H, repeat=4) for a in range(4) if v[a] < 1]
number_of = {l: i for i, l in enumerate(links)}
seen = [0] * 216
heavy = [0] * 216
face_rows = [[0] * 216 for _ in range(8)]
for (x, a), v in visits.items():
    if a == 0 and x[0] == 1:
        continue
    for mu in range(4):
        order = [mu if k == 0 else (0 if k == mu else k) for k in range(4)]
        y = [x[order[k]] for k in range(4)]
        far_side = x[0] > 1
        if far_side:
            y[mu] -= 3
        i = number_of[tuple(y), order[a]]
        seen[i] += v
        heavy[i] += load[x, a]
        face_rows[2 * mu + far_side][i] += load[x, a]
seen_c = max(visits[l] for l in cross)
heavy_c = max(load[l] for l in cross)
size = [sum(map(abs, v)) for v in sites]


def ends(l):
    v, a = l
    w = list(v)
    w[a] += 1
    return v, tuple(w)


reach = [max(sum(map(abs, p)) for p in ends(l)) for l in links]
tips = [[place[p] for p in ends(l) if any(p)] for l in links]
slope = []
for l in links:
    r = [0] * 80
    v, w = ends(l)
    if any(v):
        r[place[v]] += 1
    if any(w):
        r[place[w]] -= 1
    slope.append(r)


def bareiss(a, b):
    """x and det with a x = det b, all integers"""
    n = len(a)
    m = [list(r) + list(s) for r, s in zip(a, b)]
    last = 1
    for k in range(n):
        sure(m[k][k] > 0, "leading minor")
        for i in range(n):
            if i != k:
                f = m[i][k]
                m[i] = [(m[k][k] * s - f * t) // last for s, t in zip(m[i], m[k])]
        last = m[k][k]
    for i in range(n):
        sure(m[i][i] == last, "diagonal")
    return [r[n:] for r in m], last


normal = [[sum(r[i] * r[j] for r in slope) for j in range(80)] for i in range(80)]
sol, det = bareiss(normal, [[r[i] for r in slope] for i in range(80)])
K = [[fixed(abs(t), det) for t in r] for r in sol]


def psd(t, m, unit):
    """t - m >= 0 for a symmetric matrix m over unit: t - m = L L^T + remainder, and the rows of the remainder stay below a reserve"""
    n = len(m)
    spare = max(unit // 10 ** 6, 1)
    a = [[(t - spare if i == j else 0) - m[i][j] for j in range(n)] for i in range(n)]
    low = []
    for i in range(n):
        r = []
        for j in range(i):
            r.append((a[i][j] * unit - sum(x * y for x, y in zip(r, low[j]))) // low[j][j])
        v = a[i][i] * unit - sum(x * x for x in r)
        if v <= 0:
            return False
        r.append(isqrt(v))
        low.append(r)
    for i in range(n):
        row = 0
        for j in range(n):
            k = min(i, j) + 1
            row += abs(a[i][j] * unit - sum(x * y for x, y in zip(low[i][:k], low[j][:k])))
        if row > spare * unit:
            return False
    return True


def least(m, unit, digits=4):
    """a number t, over unit, with t >= every eigenvalue of m, close to the best one"""
    lo, hi = 0, max(sum(abs(x) for x in r) for r in m) + unit
    for _ in range(14):
        mid = (lo + hi) // 2
        if psd(mid, m, unit):
            hi = mid
        else:
            lo = mid
    return hi


def square(m):
    """m m^T over FINE, rounded up"""
    return [[cdiv(sum(x * y for x, y in zip(r, s)), FINE) for s in m] for r in m]


# numbers at the angle of the table
sure(ANG >= 36, "angle above 1/36")
delta, big = fixed(1, ANG), fixed(101, 100 * ANG)
e = fixed(1057 * 10201, 540000 * ANG * ANG)
xx = FINE - e
q = share(2 * e, 2 * xx - e)
lam = 2 * e + times(2 * e, q) + times(q, q)
lam -= times(q, q) // 2
lemma = 54 * delta + 99 * times(delta, big) + 24 * times(delta, big, big)
mu = share(lemma, FINE - lam)
allowed = (54 * 36 + 72) * 72 * FINE // (72 * 1296 - 7225) if CHARGED else 11 * (mu - 1000) // 10          # inside the certificate: Review 134, or with room 11/10
radius_all, radius = fixed(1, CAP), fixed(1, RAD)
alpha = FINE - lam - times(fixed(first, WHOLE), radius_all)
extra = 4 * (198 * big + 54 * delta)
mu_far = share(lemma + times(extra, radius_all), alpha)
dmu = share(216 * FINE + extra + times(mu, fixed(first, WHOLE)), alpha)
sure(mu <= allowed and mu_far <= allowed, "multiplier")
sure(CAP * BG >= ANG * (CAP + 4 * BG), "angle budget")                     # 1/BG + 4/CAP <= 1/ANG
lift = radius + share(times(fixed(second, WHOLE), radius, radius), 2 * alpha)
sure(lift < FINE // CAP, "lift")
print("multiplier", text(mu, 6), text(mu_far, 6), "allowed", text(allowed, 6), "change", text(dmu, 6))

near_one = [fixed(250 * (r - 1), 498 * ANG) for r in reach]                                    # d (250/249) (j-1)/2
turn = [2 * share(fixed(250 * (2 * r - 1) + 249, 249), isqrt(3998 * FINE * (FINE // 1000))) + FINE for r in reach]
again = [[0] * 80 for _ in range(80)]
plain = [[0] * 80 for _ in range(80)]
for i in range(80):
    for l in range(216):
        for p in tips[l]:
            again[i][p] += times(K[i][l], near_one[l])
            plain[i][p] += K[i][l]
start = [[times(K[i][l], turn[l]) for l in range(216)] for i in range(80)]
rows = max(sum(r) for r in again)
sure(rows < FINE, "row sums")
omega, term, power = [r[:] for r in start], start, FINE
for _ in range(24):
    columns = list(zip(*term))
    term = [[cdiv(sum(x * y for x, y in zip(r, c)), FINE) for c in columns] for r in again]
    omega = [[x + y for x, y in zip(r, s)] for r, s in zip(omega, term)]
    power = times(power, rows)
tail = share(times(power, max(max(r) for r in start), rows), FINE - rows) + 1
omega = [[x + tail for x in r] for r in omega]
om = root(least(square(omega), FINE))
print("row sums", text(rows, 6), "generator <=", text(om, 4), "X |w|")

grow = FINE + times(radius_all, radius_all)
steep = [times(24 * FINE + times(mu, fixed(h, WHOLE)) + times(dmu, fixed(s, WHOLE)), radius_all, grow) for s, h in zip(seen, heavy)]
steep_c = times(24 * FINE + times(mu, fixed(heavy_c, WHOLE)) + times(dmu, fixed(seen_c, WHOLE)), radius_all, grow)
inside = CHARGED * fixed(12769, 1080000) + 8 * fixed(SPARE, 10000)
inside_low = CHARGED * (12769 * FINE // 1080000) + 8 * (SPARE * FINE // 10000)
outside = SPARE * FINE // 10000
pair = [[sum(omega[p][k] for p in t) for k in range(216)] for t in tips]
left = [[times(2 * (inside + steep[l]), radius_all, pair[l][k]) for k in range(216)] for l in range(216)]
weight = [times(3 * steep[l], radius_all, radius_all) for l in range(216)]
scaled = [[cdiv(weight[l] * pair[l][k], FINE) for l in range(216)] for k in range(216)]
turned = [[pair[l][k] for l in range(216)] for k in range(216)]
loss = [[cdiv(left[i][k] + left[k][i], 2) + cdiv(sum(x * y for x, y in zip(turned[i], scaled[k])), FINE) for k in range(216)] for i in range(216)]
for i in range(216):
    loss[i][i] += cdiv(7 * times(radius_all, steep[i]), 10)
    for k in range(i):
        loss[i][k] = loss[k][i] = max(loss[i][k], loss[k][i])
lost = least(loss, FINE)
at_faces = [[times(t, root(size[i] * FINE)) for t in r] for i, r in enumerate(omega)]
om_c = root(least(square(at_faces), FINE))
faces8 = [[fixed(t, WHOLE) for t in r] for r in face_rows]
n_in = root(2 * least(square(faces8), FINE))
n_c = root(sum(times(fixed(load[l], WHOLE), fixed(load[l], WHOLE)) for l in cross))
push = share(times(root(27 * FINE), radius_all), alpha)
p_in, p_c = times(push, n_in), times(push, n_c)
keep_in = inside_low - 2 * times(inside, radius_all, radius_all) - lost - 6 * times(steep_c, radius_all, radius_all, om_c, om_c)
keep_c = outside - 2 * times(outside, radius_all, radius_all) - cdiv(7 * times(radius_all, steep_c), 10)
mixed = times(2 * (outside + steep_c), root(2 * FINE), radius_all, om_c)
k = share(share(fixed(1, FLOOR_C), FINE - p_c), FINE - p_c)
u, v, o = keep_in - fixed(1, FLOOR_I) - times(k, p_in, p_in), keep_c - k, cdiv(mixed, 2) + times(k, p_in)
sure(u > 0 and v > 0 and u * v >= o * o, "floors")
print("gradient <=", text(share(max(steep), radius_all), 3), text(share(steep_c, radius_all), 3), "losses <=", text(lost, 4), "norms", text(n_in, 2), text(n_c, 2), text(om_c, 2))
print("CONVEX: radius 1/%d, background angles up to 1/%d, floors 1/%d and 1/%d" % (RAD, BG, FLOOR_I, FLOOR_C))

# density
once = [[again[i][p] + times(fixed(18, CAP), plain[i][p]) for p in range(80)] for i in range(80)]
test = [FINE] * 80
for _ in range(40):
    new = [sum(x * y for x, y in zip(r, test)) for r in once]
    test = [t * FINE // max(new) + 10 ** 6 for t in new]
sure(all(4 * sum(x * y for x, y in zip(r, test)) < 3 * t * FINE for r, t in zip(once, test)), "injective: contraction below 3/4")
signed = [[t * FINE // det for t in r] for r in sol]                                          # each entry off by less than one unit
short = root(least(square(signed), FINE)) + 200
drag = root(least(square(again), FINE)) + times(root(least(square(plain), FINE)), radius_all, fixed(11, 10))
hold = share(short, FINE - drag)
wide = times(FINE + root(times(p_in, p_in) + times(p_c, p_c)), FINE + root(times(p_in, p_in) + times(p_c, p_c)))
most, ia = fixed(max(heavy), WHOLE), share(FINE, alpha)
size_mean = FINE - 2 * e
block = cdiv(44 * times(hold, hold), 10) + cdiv(44 * times(hold, root(2 * FINE)), 30)
face = 3 * times(most, times(FINE + ia, ia) + times(ia, ia), wide)
mean = 3 * share(times(most, FINE + ia, wide), size_mean)
link = 27 * times(radius_all, most, ia, wide)
print("density: blocks", text(block, 1), "faces", text(face, 1), "means", text(mean, 1), "links", text(link, 1), "sum", text(block + face + mean + link, 1))
sure(block + face + mean + link <= DENS * FINE, "density")
sure(4 * DENS * FLOOR_C <= BETA and 10 * DENS * FLOOR_I <= BETA, "coupling")
print("DENSITY: %d is at most a quarter of %d/%d and a tenth of %d/%d" % (DENS, BETA, FLOOR_C, BETA, FLOOR_I))
print("ACCEPTED")
