#!/usr/bin/env python3
"""Review 129: the inputs of the window certificate, recomputed another way, and the Wilson bound on exact instances.

It shares no code with window129.py.  Frame deviations are counted over explicit words from the two base
points; the mean and the pair form come from a recursion over path ends instead of a list of paths; the
second variation of one plaquette is checked on integer quaternions.  Integers only.
"""
from itertools import combinations, permutations, product

AX = (0, 1, 2, 3)


def need(ok, what):
    if not ok:
        raise ValueError(what)


def moved(x, a, n=1):
    return tuple(v + n if j == a else v for j, v in enumerate(x))


VERTICES = list(product(range(-1, 5), (-1, 0, 1), (-1, 0, 1), (-1, 0, 1)))
BONDS = [(x, a) for x in VERTICES for a in AX if moved(x, a) in set(VERTICES)]
BASES = ((1, 0, 0, 0), (2, 0, 0, 0))


# ---------------------------------------------------------------- frame deviations, by counting letters
def words(b, v):
    letters = [(a, 1 if v[a] > b[a] else -1) for a in AX for _ in range(abs(v[a] - b[a]))]
    return sorted(set(permutations(letters)))


def mean_swaps(b, x, a):
    """Mean cost of moving a uniformly chosen letter of axis a to the end, over words to the farther end of the link.

    Returned as (total, number of marked words)."""
    y = moved(x, a)
    far = x if abs(x[a] - b[a]) > abs(y[a] - b[a]) else y
    total = marked = 0
    for w in words(b, far):
        for i, letter in enumerate(w):
            if letter[0] == a:
                marked += 1
                total += sum(1 for other in w[i + 1:] if other[0] != a)
    return total, marked


def frame():
    size = square = top = 0
    memory = {}
    for x, a in BONDS:
        parts = []
        for b in BASES:
            kind = (abs(x[a] - b[a]), abs(moved(x, a)[a] - b[a]), a == 0, tuple(sorted(abs(x[j] - b[j]) for j in AX if j != a)))
            if kind not in memory:
                memory[kind] = mean_swaps(b, x, a)
            parts.append(memory[kind])
        # half the sum of the two means, in quarters
        num = 2 * (parts[0][0] * parts[1][1] + parts[1][0] * parts[0][1])
        quarter, rest = divmod(num, parts[0][1] * parts[1][1])
        need(rest == 0, "quarter units")
        size += quarter
        square += quarter * quarter
        top = max(top, quarter)
    need(top == 9, "largest deviation")
    worst = 0
    for v in VERTICES:
        for b in BASES:
            zeros = abs(v[0] - b[0])
            others = sum(1 for j in (1, 2, 3) if v[j])
            shuffle = zeros * others + others * (others - 1) // 2
            worst = max(worst, shuffle)
        # base 2 reached through base 1 when v lies on the near side: first remove one step back and forth
        if v[0] <= 1:
            zeros = 2 - v[0]
            others = sum(1 for j in (1, 2, 3) if v[j])
            worst = max(worst, others + (zeros - 1) * others + others * (others - 1) // 2)
    need(worst == 12, "swap bound")
    print("FRAME deviations: sum=%d/4 squares=%d/16 largest=9/4" % (size, square))
    print("FRAME products in one mean differ by at most %d swaps" % worst)


# ---------------------------------------------------------------- second-order series along paths
def cross(x, y):
    return tuple(x[(c + 1) % 3] * y[(c + 2) % 3] - x[(c + 2) % 3] * y[(c + 1) % 3] for c in range(3))


def join(p, q):
    """(weight, first, pair) of a product of ordered exponentials, truncated: weights multiply, terms are totals."""
    m, s, t = p
    n, u, v = q
    c = cross(s, u)
    return m * n, tuple(n * x + m * y for x, y in zip(s, u)), tuple(n * x + m * y + 2 * z for x, y, z in zip(t, v, c))


def add(p, q):
    return p[0] + q[0], tuple(x + y for x, y in zip(p[1], q[1])), tuple(x + y for x, y in zip(p[2], q[2]))


ZERO = (0, (0, 0, 0), (0, 0, 0))
ONE = (1, (0, 0, 0), (0, 0, 0))


def probe(x, a, k):
    t = (x[0] + 2) + 7 * (x[1] + 2) + 31 * (x[2] + 2) + 127 * (x[3] + 2) + 511 * (a + 1) + 2047 * (k + 1)
    return tuple((t * t * (c + 3) + 911 * t * (c + 1) + 77 * c) % 19 - 9 for c in range(3))


def letter(x, a, s, k):
    """The step from x along s*a, as a series element, and its end."""
    if s == 1:
        return (1, probe(x, a, k), (0, 0, 0)), moved(x, a)
    y = moved(x, a, -1)
    return (1, tuple(-v for v in probe(y, a, k)), (0, 0, 0)), y


def connectors(centre, k, back):
    """Sum over all orderings of the shortest path centre -> centre+z (or back), for every z, by recursion on z."""
    table = {(0, 0, 0, 0): ONE}
    for z in sorted(product((-1, 0, 1), repeat=4), key=lambda z: sum(map(abs, z))):
        if not any(z):
            continue
        total = ZERO
        for a in AX:
            if not z[a]:
                continue
            before = tuple(0 if j == a else z[j] for j in AX)
            spot = tuple(c + d for c, d in zip(centre, before))
            if back:
                here = tuple(c + d for c, d in zip(centre, z))
                piece, end = letter(here, a, -z[a], k)
                need(end == spot, "backward step")
                total = add(total, join(piece, table[before]))
            else:
                piece, _ = letter(spot, a, z[a], k)
                total = add(total, join(table[before], piece))
        table[z] = total
    return table


def series(k):
    first, last = (0, 0, 0, 0), (3, 0, 0, 0)
    out, into = connectors(first, k, False), connectors(last, k, True)
    whole = ZERO
    for z in product((-1, 0, 1), repeat=4):
        x, middle = z, ONE
        for _ in range(3):
            piece, x = letter(x, 0, 1, k)
            middle = join(middle, piece)
        term = join(join(out[z], middle), into[z])
        scale, rest = divmod(576, term[0])
        need(rest == 0, "path weight")
        whole = add(whole, tuple([scale * term[0], tuple(scale * v for v in term[1]), tuple(scale * v for v in term[2])]))
    need(whole[0] == 46656, "total weight")
    return whole


# ---------------------------------------------------------------- one plaquette
def qmul(p, q):
    a, b, c, d = p
    e, f, g, h = q
    return (a * e - b * f - c * g - d * h, a * f + b * e + c * h - d * g, a * g - b * h + c * e + d * f, a * h + b * g - c * f + d * e)


def conj(p):
    return p[0], -p[1], -p[2], -p[3]


def norm(p):
    return sum(v * v for v in p)


def stream(seed):
    state = seed
    while True:
        state = (state * 1103515245 + 12345) % 2147483648
        yield state // 65536


def plaquette():
    """D2 S_p against cos * F_p^2 minus (s + 3 s^2) sum |a|^2 with s = |Im U_p|, exactly, on integer quaternions.

    With links of integer norm squares n1..n4 and P their product, |P|^2 = R = n1 n2 n3 n4.  Everything is
    multiplied by R, so that the unit plaquette is P / sqrt(R) and only squares of sqrt(R) are compared."""
    rand = stream(20261227)
    cases = tight = 0
    while cases < 4000:
        near = cases % 2
        links = []
        for _ in range(3):
            q = tuple(next(rand) % 15 - 7 for _ in range(4))
            links.append(q if norm(q) else (1, 0, 0, 0))
        back = conj(qmul(qmul(links[0], links[1]), links[2]))
        # the fourth link closes the loop up to a chosen rotation, small in half of the cases
        turn = (40 + next(rand) % 60,) if near else (next(rand) % 9 - 4,)
        turn += tuple(next(rand) % 5 - 2 for _ in range(3))
        links.append(qmul(back, turn if norm(turn) else (1, 0, 0, 0)))
        vary = [tuple(next(rand) % 9 - 4 for _ in range(3)) for _ in range(4)]
        size = norm(vary[0]) + norm(vary[1]) + norm(vary[2]) + norm(vary[3])
        n = [norm(q) for q in links]
        whole = n[0] * n[1] * n[2] * n[3]
        product_ = qmul(qmul(links[0], links[1]), qmul(links[2], links[3]))
        need(norm(product_) == whole, "norm")
        # second derivative of the product of links * exp(s a), as an exact quaternion
        jet = ((1, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0))
        for q, a in zip(links, vary):
            one = qmul(q, (0,) + a)
            two = qmul(one, (0,) + a)
            p0, p1, p2 = jet
            jet = (qmul(p0, q),
                   tuple(x + y for x, y in zip(qmul(p1, q), qmul(p0, one))),
                   tuple(x + 2 * y + z for x, y, z in zip(qmul(p2, q), qmul(p1, one), qmul(p0, two))))
        second = -jet[2][0]                                   # sqrt(whole) * D2 S_p
        # corner average of |first derivative|^2, times whole
        four = 0
        for c in range(4):
            p0, p1 = (1, 0, 0, 0), (0, 0, 0, 0)
            for j in range(4):
                q, a = links[(c + j) % 4], vary[(c + j) % 4]
                p1 = tuple(x + y for x, y in zip(qmul(p1, q), qmul(p0, qmul(q, (0,) + a))))
                p0 = qmul(p0, q)
            four += norm(p1)
        # defect = 4 * whole * sqrt(whole) * (cos F^2 - D2 S), bound = 4 * whole * sqrt(whole) * (s + 3 s^2) * size
        defect = product_[0] * four - 4 * whole * second
        sine = whole - product_[0] * product_[0]              # whole * s^2
        # need defect <= 4 whole size sqrt(sine) + 12 size sine sqrt(whole)
        a2 = 16 * whole * whole * size * size * sine
        b2 = 144 * size * size * sine * sine * whole
        if defect > 0:
            rest = defect * defect - a2 - b2
            need(rest <= 0 or rest * rest <= 4 * a2 * b2, "Wilson bound")
            if defect * defect * 4 > a2:
                tight += 1
        cases += 1
    need(tight > 0, "no instance near the bound")
    print("WILSON exact_instances=%d above_half_the_leading_term=%d violations=0" % (cases, tight))




def main():
    frame()
    for k in range(3):
        value = series(k)
        print("PROBE %d mean=%s pair=%s over 46656" % (k, list(value[1]), list(value[2])))
    plaquette()
    print("PASS inputs recomputed without a path list")


if __name__ == "__main__":
    main()
