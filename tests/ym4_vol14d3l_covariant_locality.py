#!/usr/bin/env python3
"""Background-uniform covariant locality envelopes at b=3: the pre-cancellation lift of D1 and D2.

At a background U in the D1 tree gauge, every flat coefficient of the D1 curvature reconstruction S,
of T P and of K = d T P becomes the same scalar weight times a linear map of norm at most one (an
orthogonal transport, or the vector part of a unit-quaternion product), one per path or plaquette
contribution.  Cancellation-free absolute sums therefore dominate the covariant 3x3 block norms for
every background, up to the face factor kappa (crossing solve and blocking normalisation).  This
checker rebuilds D1's S and D2's K with signed and with cancellation-free accumulation and verifies:
  flat S reproduces D1 (weighted sequence ending at 105) and flat F reproduces D2 (23/4620);
  ||S|_pre||^2 <= 194 by an integer positive weight;
  the pre-cancellation conjugation envelope F_pre(t) passes at t = 201/200 (29/10000) and
  t = 257/256 (9/5000) and is rejected at D2's t = 65/64 against 1/194;
  the uniform criterion 1/(194 kappa^2) - kappa^2 c(t) > 0 and its kappa thresholds, exactly.
Integers only."""
from itertools import product, permutations

Z = (0,)*4
B = tuple(product((-1, 0, 1), repeat=4))
D = 1944


def require(ok, why):
    if not ok:
        raise ValueError(why)


def put(t, k, v, pre):
    """signed accumulation (zeros removed) or cancellation-free absolute accumulation."""
    if pre:
        t[k] = t.get(k, 0)+abs(v)
    else:
        t[k] = t.get(k, 0)+v
        if not t[k]:
            del t[k]


# ---------------------------------------------------------------- D1 reconstruction S
def step(x, s):
    return tuple(a+(1 if s > 0 else -1) if j == abs(s)-1 else a for j, a in enumerate(x))


def sub(x, y):
    return tuple(a-b for a, b in zip(x, y))


def path1(z):
    return tuple((i+1)*(1 if v > 0 else -1) for i, v in enumerate(z) for unused in range(abs(v)))


def edge(x, s):
    y = step(x, s)
    return (x if s > 0 else y, abs(s)-1), 1 if s > 0 else -1


def swap(x, a, b):
    i, j = abs(a)-1, abs(b)-1
    require(i != j, "perpendicular")
    y = step(step(x, a), b)
    base = tuple(min(v, w) for v, w in zip(x, y))
    sg = (1 if a*b > 0 else -1)*(1 if i < j else -1)
    return (base, min(i, j), max(i, j)), sg


def internal(root, x, mu, pre):
    v = sub(x, root)
    w = list(path1(v))+[mu+1]
    p = len(w)-1
    out = {}
    require(all(-1 <= a <= 1 for a in v) and v[mu] < 1, "internal_edge")
    while p > 0 and abs(w[p-1]) > mu+1:
        u = root
        for a in w[:p-1]:
            u = step(u, a)
        k, sg = swap(u, w[p-1], w[p])
        put(out, k, sg, pre)
        w[p-1], w[p] = w[p], w[p-1]
        p -= 1
    return out


def internal_signed(root, x, s, pre):
    k, sg = edge(x, s)
    a, mu = k
    return {k2: sg*v for k2, v in internal(root, a, mu, pre).items()}


def accum(t, s, n, pre):
    for k, v in s.items():
        put(t, k, n*v, pre)


def crossing_difference(x, mu, pre):
    root2 = step(step(step(Z, mu+1), mu+1), mu+1)
    u = step(Z, mu+1)
    out = {}
    for a in path1(tuple(v if j != mu else 0 for j, v in enumerate(x))):
        k, sg = swap(u, a, mu+1)
        put(out, k, sg, pre)
        accum(out, internal_signed(Z, u, a, pre), -1, pre)
        accum(out, internal_signed(root2, step(u, mu+1), a, pre), 1, pre)
        u = step(u, a)
    require(u == x, "cross_endpoint")
    return out


def walk1(t, x, w, n, pre):
    for s in w:
        k, sg = edge(x, s)
        put(t, k, sg*n, pre)
        x = step(x, s)


def constraint_row(mu, pre):
    t = {}
    y = step(step(step(Z, mu+1), mu+1), mu+1)
    for z in B:
        ps = set(permutations(path1(z)))
        require(24 % len(ps) == 0, "connector_weight")
        walk1(t, z, (mu+1,)*3, 24, pre)
        for p in ps:
            walk1(t, Z, p, 24//len(ps), pre)
            walk1(t, y, p, -24//len(ps), pre)
    return t


def fold1(a):
    return tuple((v+1) % 3-1 for v in a)


def reconstruction(pre):
    rows = {}
    for mu in range(4):
        l = constraint_row(mu, pre)
        root2 = tuple(3 if i == mu else 0 for i in range(4))
        require(len(l) == 459, "L_row_support")
        cross = {(x, i) for (x, i) in l if x[mu] == 1 and i == mu}
        require(len(cross) == 27, "cross_count")
        total = {}
        for (x, i), v in l.items():
            q = crossing_difference(x, mu, pre) if (x, i) in cross else internal(root2 if x[mu] >= 2 else Z, x, i, pre)
            accum(total, q, v, pre)
        for x in B:
            if x[mu] < 1:
                q = {k: D*v for k, v in internal(Z, x, mu, pre).items()}
            else:
                q = {k: D*v for k, v in crossing_difference(x, mu, pre).items()}
                accum(q, total, -1, pre)
            rows[x, mu] = q
    require(len(rows) == 324 and sum(not q for q in rows.values()) == 80, "tree_zero_rows")
    return rows


def weighted_schur(rows, iterations):
    """D1's folded weighted Schur test: positive integer w with M^T M w <= n D^2 w; returns the n sequence."""
    mat = []
    cols = set()
    for q in rows.values():
        folded = {}
        for (a, i, j), v in q.items():
            key = (fold1(a), i, j)
            folded[key] = folded.get(key, 0)+abs(v)
            cols.add(key)
        mat.append(folded)
    w = {k: 1 for k in cols}
    bounds = []
    for unused in range(iterations):
        mw = [sum(v*w[k] for k, v in a.items()) for a in mat]
        ww = {k: 0 for k in cols}
        for a, t in zip(mat, mw):
            for k, v in a.items():
                ww[k] += v*t
        n = max((ww[k]+D*D*w[k]-1)//(D*D*w[k]) for k in cols)
        require(all(ww[k] <= n*D*D*w[k] for k in cols), "positive_weight_bound")
        bounds.append(n)
        top = max(ww.values())
        w = {k: max(1, (v*1048576+top-1)//top) for k, v in ww.items()}
    return bounds


# ---------------------------------------------------------------- D2 stencil K and envelope
LINKS = [(x, m) for x in B for m in range(4)]
LIDX = {l: i for i, l in enumerate(LINKS)}
PLAQ = [(x, m, n) for x in B for m in range(4) for n in range(m+1, 4)]


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def unit(m, s=1):
    return tuple(s if i == m else 0 for i in range(4))


def canon(x):
    k = tuple((a+1)//3 for a in x)
    return k, tuple(a-3*b for a, b in zip(x, k))


def path2(z):
    return tuple((i, 1 if v > 0 else -1) for i, v in enumerate(z) for unused in range(abs(v)))


def walk2(t, x, steps, w, pre):
    for m, s in steps:
        y = add(x, unit(m, s))
        put(t, (x if s > 0 else y, m), s*w, pre)
        x = y
    return t


def stencil(pre):
    tree = set()
    for z in B:
        tree.update(walk2({}, Z, path2(z), 1, False))
    require(len(tree) == 80, "tree")
    L = []
    for m in range(4):
        r = {}
        y = unit(m, 3)
        for z in B:
            ps = set(permutations(path2(z)))
            walk2(r, z, ((m, 1),)*3, 24, pre)
            for p in ps:
                walk2(r, Z, p, 24//len(ps), pre)
                walk2(r, y, p, -24//len(ps), pre)
        require(len(r) == 459, "L_row")
        L.append(r)
    T = []
    for x, m in LINKS:
        r = {}
        if (x, m) not in tree:
            r[x, m] = D
            if x[m] == 1:
                # P: identity minus the crossing mean.  P is the fixed flat projector, so it is signed in both modes.
                for y in B:
                    if y[m] == 1:
                        put(r, (y, m), -(D//27), False)
                # -R L P: the background-dependent correction, cancellation-free in the covariant lift
                for (y, i), v in L[m].items():
                    unused, loc = canon(y)
                    if loc[i] != 1 and (loc, i) not in tree:
                        put(r, (y, i), -v, pre)
        T.append(r)
    K = []
    for x, m, n in PLAQ:
        r = {}
        for y, i, sg in ((x, m, 1), (add(x, unit(m)), n, 1), (add(x, unit(n)), m, -1), (x, n, -1)):
            a, loc = canon(y)
            shift = tuple(3*v for v in a)
            for (s, j), v in T[LIDX[loc, i]].items():
                put(r, (add(s, shift), j), sg*v, pre)
        allowed = {Z, unit(m), unit(n), add(unit(m), unit(n))}
        require(all(canon(s)[0] in allowed for s, j in r), "K_range")
        K.append(r)
    return K


def hessian(K, pre):
    H = {}
    for r in K:
        a = [(q, LIDX[x, m], v) for (s, m), v in r.items() for q, x in (canon(s),)]
        for q, i, v in a:
            for q2, j, w in a:
                put(H, (sub(q2, q), i, j), v*w, pre)
    require(all(H.get((tuple(-x for x in a), j, i), 0) == v for (a, i, j), v in H.items()), "H_adjoint")
    require(max(sum(map(abs, a)) for a, i, j in H) == 2, "H_range")
    return H


def next_weight(u):
    top = max(u)
    require(top > 0, "nonzero_matrix")
    return [max(1, (x*1048576+top-1)//top) for x in u]


def envelope(H, p, q, cnum, cden):
    """D2's folded conjugation test: F w <= (cnum/cden) w for a positive integer w after 12 iterations."""
    require(p > q > 0, "weight")
    w1 = (p-q)*(p-q)*p*q
    w2 = (p*p-q*q)*(p*p-q*q)
    den = 2*p*p*q*q*D*D
    mat = [{} for unused in LINKS]
    for (a, i, j), v in H.items():
        dist = sum(map(abs, a))
        if dist:
            mat[i][j] = mat[i].get(j, 0)+abs(v)*(w1 if dist == 1 else w2)
    require(all(mat[j].get(i, 0) == v for i, row in enumerate(mat) for j, v in row.items()), "symmetric_majorant")
    w = [1]*324
    for unused in range(12):
        u = [sum(a*w[j] for j, a in row.items()) for row in mat]
        w = next_weight(u)
    u = [sum(a*w[j] for j, a in row.items()) for row in mat]
    return all(cden*x <= cnum*den*y for x, y in zip(u, w))


def emit(s):
    print("YM4_VOL14D3L|"+s+"|json=0")


def main():
    flat_rows = reconstruction(False)
    seq = weighted_schur(flat_rows, 8)
    require(seq == [291, 118, 109, 107, 106, 105, 105, 105], "D1_flat_reproduced")
    pre_rows = reconstruction(True)
    pseq = weighted_schur(pre_rows, 16)
    require(pseq[-1] == 194 and pseq[-2] == 194, "S_pre_norm")
    emit("S_flat_weighted_sequence="+",".join(str(v) for v in seq)+"|S_flat_norm_sq_le=105|reproduces=VOL14D1")
    emit("S_pre_weighted_final="+",".join(str(v) for v in pseq[-3:])+"|S_pre_norm_sq_le=194|uniform_covariant_floor_ge=1/(194*kappa^2)")
    Hf = hessian(stencil(False), False)
    require(len(Hf) == 525780, "D2_H_entries")
    require(envelope(Hf, 65, 64, 23, 4620), "D2_flat_envelope_reproduced")
    Hp = hessian(stencil(True), True)
    offsets = {a for a, i, j in Hp}
    require(len(offsets) == 33, "H_pre_offsets")
    require(not envelope(Hp, 65, 64, 1, 194), "D2_rate_rejected_by_this_test")
    require(envelope(Hp, 201, 200, 29, 10000), "F_pre_201_200")
    require(envelope(Hp, 257, 256, 9, 5000), "F_pre_257_256")
    emit("H_flat_entries=525780|F_flat_65_64_le=23/4620|reproduces=VOL14D2|H_pre_offsets=33|H_pre_entries="+str(len(Hp)))
    emit("F_pre_65_64_vs_1/194=REJECTED|F_pre_201_200_le=29/10000|F_pre_257_256_le=9/5000")
    # exact criterion: floor 1/(194 k^2) - k^2 c > 0  <=>  194 k^4 c < 1, with k = a/b and c = cn/cd
    require(10000 > 194*29, "criterion_201_200_kappa1")
    fn, fd = 10000-194*29, 194*10000
    require((fn, fd) == (4374, 1940000), "floor_fraction")
    require(194*23*23*23*23*29 < 20*20*20*20*10000, "kappa_23_20_at_201_200")
    require(not 194*6*6*6*6*29 < 5*5*5*5*10000, "kappa_6_5_fails_at_201_200")
    require(194*13*13*13*13*9 < 10*10*10*10*5000, "kappa_13_10_at_257_256")
    emit("accretive_floor_kappa1_t201_200_ge=2187/970000|kappa_le_23/20_suffices_t201_200|kappa_le_13/10_suffices_t257_256")
    emit("face_factor_kappa=OPEN|D2_rate_65_64_covariant=OPEN_needs_sharp_floor|uniform_covariant_locality=CONDITIONAL_ON_KAPPA|continuum=OPEN")


if __name__ == "__main__":
    main()
