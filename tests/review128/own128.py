#!/usr/bin/env python3
"""Review 128: independent integer recomputation of the finite inputs of the Coulomb-locality note.

It shares no code with tests/ym4_coulomb_locality.py. Where the supplied program enumerates paths or
searches for fillings, this one uses closed formulas; where it uses a tensor basis, this one uses
integer elimination on the actual matrix. Integers only, standard library only, run with -I -B.

What it does not do: it does not check the analytic steps of the note. Those were read line by line;
the reading is recorded in the note, and it is an AI reading.
"""
from itertools import combinations, permutations, product
from math import factorial, isqrt

AX = (0, 1, 2, 3)
SITES = list(product((-1, 0, 1), repeat=4))
CENTRE = (0, 0, 0, 0)


def fail_unless(condition, what):
    if not condition:
        raise ValueError(what)


def step(site, axis, amount=1):
    out = list(site)
    out[axis] += amount
    return tuple(out)


LINKS = [(s, a) for a in AX for s in SITES if s[a] < 1]


# ---------------------------------------------------------------- integer inertia
def smallest_pivots(matrix):
    """Fraction-free symmetric elimination. Returns (positive pivots, zero pivots).

    A zero pivot is accepted only when its whole remaining row vanishes, which is what positive
    semidefiniteness forces; a negative pivot, or a zero pivot with a nonzero row, raises.
    """
    size = len(matrix)
    work = [list(r) for r in matrix]
    for r in range(size):
        for c in range(size):
            fail_unless(work[r][c] == work[c][r], "matrix not symmetric")
    last, positive, zero = 1, 0, 0
    for k in range(size):
        top = work[k][k]
        fail_unless(top >= 0, "negative pivot")
        if top == 0:
            fail_unless(not any(work[k][k:]), "indefinite at a zero pivot")
            zero += 1
            continue
        rowk = work[k]
        for r in range(k + 1, size):
            lead = work[r][k]
            row = work[r]
            for c in range(k + 1, size):
                number = row[c] * top - lead * rowk[c]
                quotient, rest = divmod(number, last)
                fail_unless(rest == 0, "elimination not exact")
                row[c] = quotient
        for r in range(k + 1, size):
            work[r][k] = 0
        last = top
        positive += 1
    return positive, zero


# ---------------------------------------------------------------- 1. the rooted estimate
def rooted(coefficient):
    """coefficient * (Dirichlet graph Laplacian on 80 sites) - diag(sum of squared doubled mean swap counts)."""
    free = [s for s in SITES if s != CENTRE]
    place = {s: n for n, s in enumerate(free)}
    out = [[0] * 80 for _ in free]
    for s, a in LINKS:
        t = step(s, a)
        for x, y in ((s, t), (t, s)):
            if x != CENTRE:
                out[place[x]][place[x]] += coefficient
                if y != CENTRE:
                    out[place[x]][place[y]] -= coefficient
        # Mean number of letters standing after letter a, over all orderings at the farther endpoint.
        far = t if s[a] == 0 else s
        letters = [b for b in AX if far[b]]
        total = sum(sum(1 for later in order[order.index(a) + 1:]) for order in permutations(letters))
        doubled, rest = divmod(2 * total, factorial(len(letters)))
        fail_unless(rest == 0, "mean swap count")
        # |Ad(U') - 1| <= doubled * delta / r acts on the variation at the source end of the link.
        if s != CENTRE:
            out[place[s]][place[s]] -= doubled * doubled
        else:
            fail_unless(doubled == 0, "the centre carries no swap")
    return out


# ---------------------------------------------------------------- 2. the open-cube curl
def curl_minus(level):
    """curl* curl + level * (gradient gradient*) - level, on the 216 internal links of the open block."""
    place = {l: n for n, l in enumerate(LINKS)}
    out = [[0] * 216 for _ in LINKS]
    faces = 0
    for s in SITES:
        for a, b in combinations(AX, 2):
            if s[a] < 1 and s[b] < 1:
                faces += 1
                ring = ((place[s, a], 1), (place[step(s, a), b], 1), (place[step(s, b), a], -1), (place[s, b], -1))
                for p, u in ring:
                    for q, v in ring:
                        out[p][q] += u * v
        star = [(place[s, a], 1) for a in AX if s[a] < 1] + [(place[step(s, a, -1), a], -1) for a in AX if s[a] > -1]
        for p, u in star:
            for q, v in star:
                out[p][q] += level * u * v
    fail_unless(faces == 216, "open-block face count")
    for n in range(216):
        out[n][n] -= level
    return out


# ---------------------------------------------------------------- 3. loop areas by formula
def inversions(p, q):
    return sum(1 for a, b in combinations(p, 2) if q.index(a) > q.index(b))


def orders(z):
    return list(permutations([a for a in AX if z[a]]))


def loop_areas(mu):
    """Weighted squared areas of the two D3M loops, times 46656.

    A loop of lattice letters needs at least the sum over the coordinate planes of the absolute winding
    areas of its projections. For these words the bound is attained: the letters along mu all commute
    in one direction, and the transverse letters then sort by adjacent transpositions.
    """
    whole = tail = 0
    for z in SITES:
        lists = orders(z)
        weight, rest = divmod(24, len(lists))
        fail_unless(rest == 0, "integral weight")
        weight *= weight
        side = [b for b in AX if b != mu and z[b]]

        def height(order, b):
            return z[mu] if z[mu] and order.index(mu) < order.index(b) else 0
        flat = {o: tuple(b for b in o if b != mu) for o in lists}
        natural = tuple(side)
        for right in lists:
            h = {b: height(right, b) for b in side}
            # Against the tree suffix: the target has mu-coordinate -1, taken in axis order.
            t = sum(abs(h[b] - (-1 if mu < b else 0)) for b in side) + inversions(flat[right], natural)
            tail += weight * len(lists) * t * t
            for left in lists:
                n = sum(abs(3 + h[b] - height(left, b)) for b in side) + inversions(flat[left], flat[right])
                whole += weight * n * n
    return whole, tail


# ---------------------------------------------------------------- 4. link occurrences by formula
def occurrences():
    """Mean number of passages through each fine link of a fixed block, times 1944, for each direction mu.

    A uniformly ordered shortest path centre -> z passes the link leaving x along a exactly when the
    letters already used are the nonzero coordinates of x. That has probability j!(n-1-j)!/n!.
    """
    table = []
    for mu in AX:
        row = {(s, a): 0 for s in SITES for a in AX}
        for z in SITES:
            support = [b for b in AX if z[b]]
            n = len(support)
            for count in range(n):
                for used in combinations(support, count):
                    here = tuple(z[b] if b in used else 0 for b in AX)
                    for a in support:
                        if a in used:
                            continue
                        share, rest = divmod(24 * factorial(count) * factorial(n - 1 - count), factorial(n))
                        fail_unless(rest == 0, "integral share")
                        base = here if z[a] == 1 else step(here, a, -1)
                        row[base, a] += 2 * share           # once in the source block, once in the target block
            for h in range(z[mu], z[mu] + 3):               # the straight middle, folded into one block
                here = list(z)
                here[mu] = (h + 1) % 3 - 1
                row[tuple(here), mu] += 24
        table.append(row)
    return table                                            # denominator 81 * 24 = 1944


# ---------------------------------------------------------------- 5. ranges
def reach():
    blocks = set()
    def owner(x):
        return tuple((c + 1) // 3 for c in x)
    kinds = {}
    for s in SITES:
        for a, b in combinations(AX, 2):
            used = set()
            for x, d in ((s, a), (step(s, a), b), (step(s, b), a), (s, b)):
                used |= {owner(x), owner(step(x, d))}
            kinds[len(used)] = kinds.get(len(used), 0) + 1
            blocks |= {tuple(p - q for p, q in zip(x, y)) for x in used for y in used}
    return kinds, blocks


# ---------------------------------------------------------------- 6. the chain of constants
ONE = 10 ** 12


def root_up(number, over=1):
    """An integer r with r / ONE >= sqrt(number / over)."""
    scaled = number * ONE * ONE
    r = isqrt(scaled // over) + 2
    fail_unless(r * r * over >= scaled, "upper root")
    return r


def root_down(number, over=1):
    scaled = number * ONE * ONE
    r = isqrt(scaled // over)
    fail_unless(r * r * over <= scaled, "lower root")
    return r


def up(numerator, denominator):
    return -((-numerator) // denominator)


def chain(d, constant=160):
    """Everything from delta = 1/d to the four stated constants, each rounded against the claim."""
    # frame length r >= 1 - (6 delta)^2 / 2
    r = ONE - up(36 * ONE, 2 * d * d)
    fail_unless(50 * r >= 49 * ONE, "frame length 49/50")
    # projection loss^2 <= constant * (delta/r)^2 ; the flat transverse curl floor is 2
    loss = up(constant * ONE * ONE * ONE, d * d * r * r)
    fail_unless(loss < ONE, "projection loss")
    inner = root_down(2 * (ONE - loss), ONE)
    fail_unless(4 * inner > 5 * ONE, "inner curl 5/4")
    inner -= up(root_up(6) * 3 * ONE, d * r)               # transport to the opposite corner
    inner -= up(root_up(120), 4 * d)                       # change of starting corner
    fail_unless(10 * inner >= 9 * ONE, "inner floor 9/10")
    # crossing solve
    face = ONE - up(85 * 85 * ONE, 36 * 2 * d * d)
    kappa = up(ONE * ONE, face)
    fail_unless(7 * kappa <= 8 * ONE, "face inverse 8/7")
    return inner, kappa


def floors(inner, kappa, lift_square, d):
    """p <= Ff + sqrt6 i + (2 sqrt14 + sqrt3) delta c,  c <= kappa (p + sqrt(lift) i)."""
    lift = root_up(lift_square)
    slope = up(2 * root_up(14) + root_up(3), d)
    fail_unless(100 * slope <= 31 * ONE, "crossing slope 31/100")
    feed = up(slope * kappa, ONE)
    left = ONE - feed
    fail_unless(left > 0, "absorb the crossing norm")
    a = up(ONE * ONE, left)                                # coefficient of Ff
    b = up((root_up(6) + up(feed * lift, ONE)) * ONE, left)  # coefficient of i
    fail_unless(a <= 2 * ONE and b <= 9 * ONE, "p <= 2 Ff + 9 i")
    out = []
    for s in (1, 8):
        # s^2 i^2 + p^2 <= ((s^2 + b^2) / inner^2 + a^2) F^2
        total = up((s * s * ONE * ONE + b * b) * ONE, inner * inner) + up(a * a, ONE)
        out.append(total)
    lift_norm = ONE + up(up(kappa * kappa, ONE) * (64 + lift_square), 64)
    return a, b, out, lift_norm


def weighted(floor_over, cap, n, wanted_over):
    """1/floor_over - cap / n^2 >= 1/wanted_over, with (x^2 - 1) <= (t - 1)^2 at x = cosh(log t), t = 1 + 1/n."""
    # x^2 - 1 = ((t - 1/t)/2)^2 = ((2n+1) / (2n(n+1)))^2 <= 1/n^2
    fail_unless((2 * n + 1) * n <= 2 * n * (n + 1), "hyperbolic factor")
    fail_unless(n * n * wanted_over - cap * floor_over * wanted_over >= n * n * floor_over, "weighted margin")


def shown(value, upper=True):
    """Four decimals, rounded against the claim, from integers."""
    unit = ONE // 10000
    q = up(value, unit) if upper else value // unit
    return "%d.%04d" % (q // 10000, q % 10000)


def must_fail(name, act, reason):
    try:
        act()
    except ValueError as problem:
        fail_unless(str(problem) == reason, "control %s failed for another reason: %s" % (name, problem))
        print("CONTROL %s | false as required | %s" % (name, reason))
        return 1
    raise ValueError("control survived: " + name)


def main():
    pivots = smallest_pivots(rooted(160))
    fail_unless(pivots == (80, 0), "rooted estimate at 160")
    least = next(c for c in range(150, 161) if holds(c))
    print("ROOTED 160*D-J positive | pivots=80 | least integer coefficient=%d" % least)
    pos, zero = smallest_pivots(curl_minus(2))
    fail_unless(pos + zero == 216 and zero > 0, "curl floor")
    print("CURL curl*curl+2*grad*grad^*-2 is semidefinite on 216 links | positive=%d zero=%d" % (pos, zero))
    areas = [loop_areas(mu) for mu in AX]
    fail_unless([x for x, _ in areas] == [2556288] * 4, "whole-path area")
    fail_unless([y for _, y in areas] == [496512, 359424, 249984, 168192], "suffix area")
    fail_unless(all(4 * x <= 225 * 46656 and 9 * y <= 100 * 46656 for x, y in areas), "loop root mean squares")
    print("AREAS whole=%s suffix=%s over 46656 | rms <= 15/2 and 10/3" % (areas[0][0], "/".join(str(y) for _, y in areas)))
    table = occurrences()
    rows = [[row[s, a] for s, a in LINKS] for row in table]
    gram = [[sum(x * y for x, y in zip(p, q)) for q in rows] for p in rows]
    fail_unless(all(gram[p][q] == (2809728 if p == q else 2529792) for p in AX for q in AX), "occurrence Gram")
    top = max(sum(row[key] for row in table) for key in table[0])
    fail_unless(top == 1992, "largest occurrence")
    crossing = {row[s, mu] for mu, row in enumerate(table) for s in SITES if s[mu] == 1}
    fail_unless(crossing == {1944 // 27}, "crossing weight 1/27")
    lift = 27 * (2809728 + 3 * 2529792)
    fail_unless(lift < 75 * 1944 * 1944, "internal lift below 75")
    print("OCCURRENCES gram=2809728/2529792 over 1944^2 | lift^2 <= %s < 75 | largest=1992/1944" % shown(up(lift * ONE, 1944 * 1944)))
    kinds, blocks = reach()
    fail_unless(kinds == {1: 216, 2: 216, 4: 54}, "face kinds")
    far = max(sum(abs(c) for c in b) for b in blocks)
    fail_unless(len(blocks) == 33 and far == 2, "range two")
    print("RANGE faces 216/216/54 on 1/2/4 blocks | offsets=33 | range=2")
    inner, kappa = chain(30)
    a, b, (plain, scaled), lift_norm = floors(inner, kappa, 75, 30)
    fail_unless(plain <= 106 * ONE and scaled <= 200 * ONE, "reference floors 1/106 and 1/200")
    fail_unless(lift_norm <= 4 * ONE, "lift norm 4")
    print("CHAIN inner>=%s kappa<=%s p<=%s*Ff+%s*i | 1/floor <= %s (106) and %s (200) | lift^2 <= %s (4)"
          % (shown(inner, upper=False), shown(kappa), shown(a), shown(b), shown(plain), shown(scaled), shown(lift_norm)))
    weighted(200, 96, 200, 400)
    print("WEIGHTED reference 1/200-96/200^2 >= 1/400 at t=201/200")
    own = 24 * ONE + up(27 * 6 * 11 * 1992 * kappa, 30 * 1944)
    fail_unless(4 * own <= 400 * ONE, "augmented cap 400")
    weighted(500, 400, 640, 1000)
    print("AUGMENTED cap <= %s (400) | IF Haug >= (2/5) Href THEN floor 1/1000 at t=641/640" % shown(4 * own))
    count = 0
    count += must_fail("rooted_coefficient_below_least", lambda: smallest_pivots(rooted(least - 1)), "negative pivot")
    count += must_fail("curl_floor_three", lambda: smallest_pivots(curl_minus(3)), "negative pivot")
    count += must_fail("angle_1_over_29", lambda: chain(29), "frame length 49/50")
    count += must_fail("face_estimate_at_1_over_20", lambda: floors(9 * ONE // 10, 8 * ONE // 7 + 1, 75, 20), "crossing slope 31/100")
    count += must_fail("reference_rate_65_over_64", lambda: weighted(200, 96, 64, 400), "weighted margin")
    count += must_fail("augmented_rate_501_over_500", lambda: weighted(500, 400, 500, 1000), "weighted margin")
    print("PASS controls=%d | finite inputs only | YM4-27S OPEN | the comparison Haug >= rho*Href is not established" % count)


def holds(coefficient):
    try:
        return smallest_pivots(rooted(coefficient)) == (80, 0)
    except ValueError:
        return False


if __name__ == "__main__":
    main()
