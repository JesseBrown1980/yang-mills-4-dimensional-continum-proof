"""Finite checks for the YM4-27S block-local Coulomb locality note.

Python 3 standard library. Integer arithmetic only. Run with -I -B or -I -B -O.
The continuous inequalities and hypotheses are in the note. No uniform augmented
floor, measure estimate, or continuum claim is made by this checker.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product
from math import prod

AXES = range(4)
O = (0, 0, 0, 0)
V = list(product((-1, 0, 1), repeat=4))
E = [(v, i) for v in V for i in AXES if v[i] < 1]
UNIT = 81 * 24 * 24


def need(ok, why):
    if not ok:
        raise ValueError(why)


def shift(v, i, step=1):
    return v[:i] + (v[i] + step,) + v[i+1:]


def letters(v):
    return tuple((i, s) for i, s in enumerate(v) if s)


def inverse(word):
    return tuple((i, -s) for i, s in reversed(word))


def neighbors(v):
    return [shift(v, i, s) for i in AXES for s in (-1, 1)
            if -1 <= v[i]+s <= 1]


def weight(v):
    return sum((sum(v[j] != 0 for j in AXES if j != i))**2
               for i in AXES if v[i] < 1)


# Keyed by number of negative and positive coordinates. The centre is Dirichlet.
WITNESS = {(0, 0): 0, (0, 1): 1173, (0, 2): 1345, (0, 3): 1391,
           (0, 4): 1392, (1, 0): 1206, (1, 1): 1383, (1, 2): 1436,
           (1, 3): 1446, (2, 0): 1422, (2, 1): 1482, (2, 2): 1502,
           (3, 0): 1531, (3, 1): 1561, (4, 0): 1623}


def pivot_test(c):
    """Fraction-free elimination of c * rooted graph Laplacian - diag(weight)."""
    points = [v for v in V if v != O]
    matrix = []
    for v in points:
        nb = neighbors(v)
        matrix.append([c*len(nb)-weight(v) if u == v else -c*int(u in nb)
                       for u in points])
    previous = 1
    for k, row in enumerate(matrix):
        pivot = row[k]
        need(pivot > 0, "rooted pivot")
        for i in range(k+1, len(points)):
            target = matrix[i]
            for j in range(i, len(points)):
                value, rem = divmod(target[j]*pivot - target[k]*row[j], previous)
                need(rem == 0, "fraction-free division")
                target[j] = matrix[j][i] = value
        previous = pivot
    return len(points)


def witness(c, change=0):
    h = {v: WITNESS[v.count(-1), v.count(1)] for v in V}
    h[(1, 1, 1, 1)] += change
    need(h[O] == 0, "pinned centre")
    residual = []
    for v in V:
        if v == O:
            continue
        need(h[v] > 0, "positive weight")
        lap = sum(h[v]-h[u] for u in neighbors(v))
        residual.append(c*lap-weight(v)*h[v])
    need(min(residual) > 0, "rooted witness")
    return min(residual)


def geometry():
    need(len(E) == 216, "inner link count")
    pairs = 0
    for v, i in E:
        # Compare random axis orders at a link. One endpoint includes axis i.
        active = max((v, shift(v, i)), key=lambda u: abs(u[i]))
        order = [j for j in AXES if active[j]]
        k = len(order)-1
        swaps = [k-p.index(i) for p in permutations(order)]
        need(2*sum(swaps) == k*len(swaps), "mean tail of permutation")
        pairs += len(swaps)
    need(sum(weight(v) for v in V) == 1008, "weight sum")
    # Each crossing face is represented at a target vertex with v[mu] = -1.
    # Count adjacent internal links on BOTH sides by translation.
    costs = []
    adjacent = Counter()
    for mu in AXES:
        for v in V:
            if v[mu] != -1:
                continue
            cost = 0
            for j in AXES:
                if j == mu or v[j] == 1:
                    continue
                cost += sum(v[k] != 0 for k in range(j+1, 4))**2
                adjacent[v, j] += 1
                adjacent[shift(v, mu, 2), j] += 1
            costs.append(cost)
    need(len(costs) == 108 and max(costs) == 14, "face tree load")
    need(max(adjacent.values()) == 3 and sum(adjacent.values()) == 432, "face neighbors")
    need(pivot_test(160) == 80 and witness(160) == 246, "rooted checks")
    print("ROOT vertices=81 inner=216 crossing=108 pairs=%d min_residual=246 pivots=80" % pairs)


def flat_complex():
    # Verify the tensor-product decomposition on the actual signed curl matrix.
    # In one component i, the edge basis has indices 1,2, the other three
    # factors use the site basis with indices 0,1,2.
    basis = ((1, 1, 1), (-1, 0, 1), (1, -2, 1))
    eigen = (0, 1, 3)
    counts = Counter()
    for i in AXES:
        for modes in product(range(3), repeat=4):
            if not modes[i]:
                continue
            a = Counter()
            for v in V:
                if v[i] < 1:
                    f = basis[modes[i]]
                    a[v, i] = (f[v[i]+1] - f[v[i]+2])*prod(
                        basis[modes[j]][v[j]+1] for j in AXES if i != j)
            out = Counter()
            div = Counter()
            for (v, k), val in a.items():
                div[v] += val
                div[shift(v, k)] -= val
            for v, k in E:
                out[v, k] += div[v]-div[shift(v, k)]
            for j, k in combinations(AXES, 2):
                if i not in (j, k):
                    continue
                for v in V:
                    if v[j] == 1 or v[k] == 1:
                        continue
                    edges = ((v, j), (shift(v, j), k), (shift(v, k), j), (v, k))
                    val = sum(s*a[e] for s, e in zip((1, 1, -1, -1), edges))
                    for s, e in zip((1, 1, -1, -1), edges):
                        out[e] += s*val
            lam = sum(eigen[j] for j in modes)
            need(all(out[e] == lam*a[e] for e in E), "flat tensor identity")
            if lam == 1:
                need(all(a[v, k] == div[v]-div[shift(v, k)] for v, k in E),
                     "eigenvalue one is gradient")
            counts[lam] += 1
    need(sum(counts.values()) == 216 and counts[1] == 4 and min(counts) == 1,
         "flat multiplicities")
    print("FLAT tensor_modes=216 eigenvalue_one_gradients=4 transverse_floor=2")


@lru_cache(None)
def filling(word):
    if not word:
        return 0
    previous = {}
    costs = []
    for j, (axis, sign) in enumerate(word):
        if axis in previous:
            i = previous[axis]
            if word[i][1] == -sign:
                shorter = word[:i] + word[i+1:j] + word[j+1:]
                costs.append(j-i-1+filling(shorter))
        previous[axis] = j
    need(bool(costs), "uncancelled word")
    return min(costs)


def support():
    def split(x):
        block = tuple((t+1)//3 for t in x)
        return block, tuple(t-3*b for t, b in zip(x, block))

    def link(x, i):
        anchor, local = split(x)
        if local[i] == 1:
            return {anchor, shift(anchor, i)}
        return {anchor}

    hist = Counter()
    offsets = set()
    for v in V:
        for i, j in combinations(AXES, 2):
            seen = link(v, i) | link(shift(v, i), j) | link(shift(v, j), i) | link(v, j)
            hist[len(seen)] += 1
            for a, b in product(seen, repeat=2):
                offsets.add(tuple(s-t for s, t in zip(a, b)))
    need(hist == {1: 216, 2: 216, 4: 54}, "plaquette classification")
    need(len(offsets) == 33 and max(sum(map(abs, x)) for x in offsets) == 2, "stencil range")
    print("STENCIL faces=216,216,54 offsets=33 max_distance=2")


def qmul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def conj(q):
    a, b, c, d = q
    return a, -b, -c, -d


def norm2(x):
    return sum(t*t for t in x)


def check_corners(freeze=False):
    """Exact local jets at a noncommuting square. No claim about stationarity."""
    m = 256
    n = m*m+1
    need(8*30 <= m, "angle sum")
    e = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (-1, 0, 0)]
    links = [(n-2, *(2*m*t for t in u)) for u in e]
    need(all(norm2(q) == n*n for q in links), "unit links")
    need(qmul(links[0], links[1]) != qmul(links[1], links[0]), "commutator")
    changed = 0
    for a in product(range(3), repeat=4):
        vel = [(0, *e[i]) for i in a]
        factors = []
        for j, (q, v) in enumerate(zip(links, vel)):
            qd = qmul(q, v)
            factors.append((q, qd) if j < 2 else (conj(q), conj(qd)))
        values = []
        for c in range(4):
            p, dp = (1, 0, 0, 0), O
            for q, dq in factors[c:] + factors[:c]:
                dp = tuple(x+y for x, y in zip(qmul(dp, q), qmul(p, dq)))
                p = qmul(p, q)
            need(norm2(p) == n**8, "jet denominator")
            values.append(norm2(dp))
        x = qmul(qmul(conj(links[1]), vel[0]), links[1])
        y = qmul(qmul(conj(links[2]), vel[3]), links[2])
        r = tuple(s-t + n*n*(u-v) for s, t, u, v in zip(x, y, vel[1], vel[2]))
        need(norm2(r)*n**4 == values[0], "opposite-corner derivative")
        for c in range(4):
            a0, b0 = values[c], values[(c+1) % 4]
            if a0 != b0:
                changed += 1
            # |sqrt(a0)-sqrt(b0)| <= (1/15)*n^4*|vel[c]|.
            diff = 225*(a0+b0) - (0 if freeze else n**8*norm2(vel[c]))
            need(diff <= 0 or diff*diff <= 4*225**2*a0*b0, "cyclic jet error")
    need(changed > 0, "corner control inactive")
    print("JETS rational_noncommuting=81 cyclic_comparisons=324 unequal=%d" % changed)


def paths():
    all_counts = []
    n2s, s2s = [], []
    for mu in AXES:
        counts, crossing = Counter(), Counter()
        n2 = s2 = mass = number = 0
        for z in V:
            orders = list(permutations(letters(z)))
            w, rem = divmod(24, len(orders))
            need(rem == 0, "integral path weights")
            line = ((mu, 1),)*3
            for left, right in product(orders, repeat=2):
                word = left + line + inverse(right)
                need(len(word) <= 11, "path length")
                v = O
                cuts = []
                for step, (i, sign) in enumerate(word):
                    u = shift(v, i, sign)
                    base = v if sign == 1 else u
                    r = tuple((a+1) % 3-1 for a in base)
                    if r[i] == 1:
                        need(i == mu and sign == 1, "oriented crossing")
                        crossing[r] += w*w
                        cuts.append((step, tuple(u[k]-3*int(k == mu) for k in AXES)))
                    counts[r, i] += w*w
                    v = u
                need(v == shift(O, mu, 3) and len(cuts) == 1, "path endpoints")
                cut, target = cuts[0]
                n = filling(word + inverse(line))
                s = filling(word[cut+1:] + letters(target))
                n2 += w*w*n*n
                s2 += w*w*s*s
                mass += w*w
                number += 1
        need(number == 10473 and mass == UNIT, "paths")
        need(len(crossing) == 27 and set(crossing.values()) == {UNIT//27}, "crossing weight")
        need(4*n2 <= 225*UNIT and 9*s2 <= 100*UNIT, "loop RMS")
        n2s.append(n2)
        s2s.append(s2)
        all_counts.append(counts)
    need(n2s == [2556288]*4 and s2s == [496512, 359424, 249984, 168192],
         "D3M moments")
    rows = []
    for c in all_counts:
        row = []
        for e in E:
            x, rem = divmod(c[e], 24)
            need(rem == 0, "folded weight")
            row.append(x)
        rows.append(row)
    gram = [[sum(x*y for x, y in zip(a, b)) for b in rows] for a in rows]
    need(all(gram[i][j] == (2809728 if i == j else 2529792)
             for i in AXES for j in AXES), "lift Gram")
    need(27*max(map(sum, gram)) < 75*1944**2, "lift bound")
    cap = max(sum(c[e] for c in all_counts) for e in set().union(*all_counts))
    need(cap == 1992*24, "weighted link incidence")
    print("PATHS total=41892 mass_per_axis=46656 D3M_moments=matched")
    print("FOLD gram_diag=2809728 gram_off=2529792 lift_squared<75 max_incidence=1992/1944")


def flat_budget(d=30):
    # r >= 49/50. The projection loss squared is at most 160/(r*d)^2.
    need(6**2*50 <= 2*d*d, "frame length")
    need(2*((49*d)**2-160*50**2)*16 > 25*(49*d)**2, "flat curl >5/4")
    need(6*(3*50)**2*16 < (49*d)**2, "curl perturbation <1/4")
    need(20*6*100 < (4*d)**2, "cyclic perturbation <1/10")
    # D3M raw face singular value and mean length.
    need(225*32 <= 8*d*d, "mean normalization")
    den = 2*d*d*6**2
    need((den-85**2)*2592 >= 2303*den, "raw D3M floor")
    need(8*85**2 <= den, "raw inverse <=8/7")
    # Ad error on the target face, then cyclic starting corner.
    need(4*14*16 < d*d and 3*100**2 < 6**2*d*d, "total error <31/100")
    need(4*6 <= 25 and 75*9 < 26**2, "rounded roots")
    # P <= F + 5/2 I + 31/100*(8/7)(P + 26/3 I).
    remaining = 700 - 31*8
    need(remaining > 0 and 700 < 2*remaining, "P face coefficient")
    need(5*350*3 + 31*8*26 < 9*remaining*3, "P inner coefficient")
    need((64+9**2)*100 + 4*81 < 200*81, "scaled floor")
    need((1+9**2)*100 + 4*81 < 106*81, "unscaled floor")
    need(7**2*64 + 8**2*(64+75) < 4*7**2*64, "lift norm")
    need(4*(24*30*7*1944+27*6*8*11*1992) < 400*30*7*1944, "augmented norm")


def weighted(d, mden, M, target, reach=2):
    # For t=(d+1)/d, cosh(j log t) is a rational number. At reach 2,
    # interpolation at 1,0,-1 yields m-(M-m)*sinh(log t)^2.
    need(reach == 2, "range-two hypothesis")
    a, b = (2*d+1)**2, 4*(d*(d+1))**2
    need(d*d*a <= b, "hyperbolic factor")
    need(target*(b - (M*mden-1)*a) >= mden*b, "weighted margin")


def reject(label, f, cause):
    try:
        f()
    except ValueError as error:
        need(str(error) == cause, "wrong control failure")
        print("REJECT", label)
        return
    raise ValueError("control survived " + label)


def main():
    geometry()
    support()
    check_corners()
    flat_complex()
    paths()
    flat_budget()
    weighted(200, 200, 96, 400)
    weighted(640, 500, 400, 1000)
    need(1000*2 == 400*5 and 640**2*2 >= 160000*5, "general transfer")
    need(400*400 == 160000 and 200*2 == 400, "half-margin constants")
    print("REFERENCE scaled_floor>=1/200 unscaled_floor>=1/106 upper_scaled<=96")
    print("REFERENCE t=201/200 weighted_floor>=1/400 inverse<=400")
    print("AUGMENTED upper_scaled<=400 IF_stationary_and_rho>=2/5 t=641/640 inverse<=1000")
    reject("assume_equal_corner_norms", lambda: check_corners(True), "cyclic jet error")
    reject("damaged_root_vector", lambda: witness(160, -300), "rooted witness")
    reject("root_coefficient_155", lambda: pivot_test(155), "rooted pivot")
    reject("delta_1_over_29", lambda: flat_budget(29), "frame length")
    reject("flat_rate_for_this_bound", lambda: weighted(64, 200, 96, 400), "weighted margin")
    reject("longer_range", lambda: weighted(200, 200, 96, 400, 3), "range-two hypothesis")
    reject("augmented_rate_too_fast", lambda: weighted(500, 500, 400, 1000), "weighted margin")
    print("PASS controls=7 analysis_review=pending uniform_augmented_floor=OPEN YM4-27S=OPEN")


if __name__ == "__main__":
    main()
