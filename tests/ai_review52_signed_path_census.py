#!/usr/bin/env python3
"""Integer-only verifier for the signed-path coercivity chain of commit 55b01ab (AI review 52).

Commit 55b01ab added docs/certificate-atlas/NOTE-YM4-SIGNED-PATH-REVIEW51-20261215.md but not its executable verifier.
This file rebuilds every number the note states, from the VOL14-C path definition alone, in exact integer
arithmetic (rationals are integer numerator/denominator pairs; no float, no Fraction, no true division):

  * the path family (offsets z in {-1,0,1}^4, orderings of z's steps, three +mu steps, reversed ordering),
    weights 1/(81 (|z|_1!)^2) over the common denominator 46656: 10473 paths per direction, 41892 in all;
  * the unsigned CIPC155 envelope Q = 685/81 (length-weighted folded incidence);
  * the signed flat commutator envelope Q0 = 541/81: per face, the coefficient of a_e x a_e' (e < e') summed
    over ordered occurrence pairs before absolute values, then folded over translated faces;
  * the 17469 nonzero signed pairs per direction;
  * the tree-loop filling costs A_e in the face-local gauge (both block trees plus the central crossing
    edge, constructive commute-and-cancel rule of D3M): maxima 3, 5, 7, 9 by direction, path sums <= 21;
  * the remainder envelope Q1 = 79366/81 from delta[42 n + (4 A_P + 42)(n - 1)] per path;
  * the face counts 54 paired / 54 boundary and tree-area sums 36, 54, 72, 90 (so 54 delta + 180 delta^2);
  * kappa(delta) = 1/(1 - 7225 delta^2/72), kappa(1/30) = 2592/2303;
  * E(delta) = delta^2/2 + 194 kappa^2 [18 delta + (Q0 + Q1 delta) kappa (54 delta + 180 delta^2)] at
    delta = 1/150000:  E < 49021/100000, i.e. the relative floor exceeds 0.50979.

It does not verify the inherited D3L envelope (194) or D3M's kappa derivation; those stay inherited.
Usage: python3 -I -B tests/ai_review52_signed_path_census.py   (prints a receipt; exit 1 on any mismatch)."""
import itertools
import math
import sys

DEN = 46656


def rat(n, d):
    if d < 0:
        n, d = -n, -d
    g = math.gcd(n, d)
    return (n // g, d // g)


def radd(a, b):
    return rat(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def rmul(a, b):
    return rat(a[0] * b[0], a[1] * b[1])


def rinv(a):
    return rat(a[1], a[0])


def rlt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def paths(mu):
    out = []
    for z in itertools.product((-1, 0, 1), repeat=4):
        steps = [(ax, v) for ax, v in enumerate(z) if v]
        pp = list(itertools.permutations(steps))
        w, r = divmod(DEN, 81 * len(pp) * len(pp))
        assert r == 0
        for p in pp:
            for q in pp:
                seq = list(p) + [(mu, 1)] * 3 + [(ax, -v) for ax, v in reversed(q)]
                out.append((w, seq))
    return out


def occurrences(seq):
    x = [0, 0, 0, 0]
    occ = []
    for ax, v in seq:
        if v > 0:
            occ.append(((tuple(x), ax), 1))
            x[ax] += 1
        else:
            x[ax] -= 1
            occ.append(((tuple(x), ax), -1))
    return occ, tuple(x)


def link_type(link):
    x, ax = link
    return (tuple((c + 1) % 3 for c in x), ax)


def root_path(rel):
    w = []
    for ax in range(4):
        v = rel[ax]
        w += [(ax, 1 if v > 0 else -1)] * abs(v)
    return w


def inverse(word):
    return [(ax, -s) for ax, s in reversed(word)]


FILL = {}


def fill(word):
    if not word:
        return 0
    if word in FILL:
        return FILL[word]
    best = -1
    n = len(word)
    for i in range(n):
        for j in range(i + 1, n):
            if word[j][0] == word[i][0]:
                if word[j][1] == -word[i][1]:
                    c = (j - i - 1) + fill(word[:i] + word[i + 1:j] + word[j + 1:])
                    if best < 0 or c < best:
                        best = c
                break
    assert best >= 0
    FILL[word] = best
    return best


def tree_cost(link, mu):
    x, ax = link
    y = list(x)
    y[ax] += 1
    tgt = tuple(3 * int(k == mu) for k in range(4))

    def from_root(p):
        if -1 <= p[mu] <= 1:
            return root_path(p)
        rel = tuple(p[k] - tgt[k] for k in range(4))
        return [(mu, 1), (mu, 1), (mu, 1)] + root_path(rel)

    word = from_root(x) + [(ax, 1)] + inverse(from_root(tuple(y)))
    return fill(tuple(word))


def main():
    fails = []

    def check(name, ok):
        print("CHECK|%s|%s" % (name, "PASS" if ok else "FAIL"))
        if not ok:
            fails.append(name)

    q0 = {}
    q1 = {}
    qu = {}
    total_paths = 0
    for mu in range(4):
        gam = {}
        cost = {}
        amax = 0
        apmax = 0
        npaths = 0
        totw = 0
        for w, seq in paths(mu):
            occ, end = occurrences(seq)
            assert end == tuple(3 * int(k == mu) for k in range(4))
            npaths += 1
            totw += w
            n = len(occ)
            for (l, s) in occ:
                qu[link_type(l)] = qu.get(link_type(l), 0) + w * n
            for i in range(n):
                for j in range(i + 1, n):
                    (ei, si), (ej, sj) = occ[i], occ[j]
                    if ei != ej:
                        gam[(ei, ej)] = gam.get((ei, ej), 0) + w * si * sj
            ap = 0
            for (l, s) in occ:
                if l not in cost:
                    cost[l] = tree_cost(l, mu)
                ap += cost[l]
            apmax = max(apmax, ap)
            coef = 42 * n + (4 * ap + 42) * (n - 1)
            for (l, s) in occ:
                q1[link_type(l)] = q1.get(link_type(l), 0) + w * coef
        amax = max(cost.values())
        un = {}
        for (e, f), v in gam.items():
            key, sg = ((e, f), 1) if e < f else ((f, e), -1)
            un[key] = un.get(key, 0) + sg * v
        nonzero = 0
        for (e, f), v in un.items():
            if v:
                nonzero += 1
                q0[link_type(e)] = q0.get(link_type(e), 0) + abs(v)
                q0[link_type(f)] = q0.get(link_type(f), 0) + abs(v)
        total_paths += npaths
        print("DIRECTION|mu=%d|paths=%d|weight_sum=%d/%d|nonzero_signed_pairs=%d|max_A_e=%d|max_A_P=%d" % (mu, npaths, totw, DEN, nonzero, amax, apmax))
        check("paths_mu%d" % mu, npaths == 10473 and totw == DEN)
        check("signed_pairs_mu%d" % mu, nonzero == 17469)
        check("max_A_e_mu%d" % mu, amax == 3 + 2 * mu)
        check("max_A_P_mu%d" % mu, apmax <= 21)
    Q = rat(max(qu.values()), DEN)
    Q0 = rat(max(q0.values()), DEN)
    Q1 = rat(max(q1.values()), DEN)
    print("ENVELOPES|paths=%d|Q_unsigned=%d/%d|Q0_signed=%d/%d|Q1=%d/%d" % (total_paths, Q[0], Q[1], Q0[0], Q0[1], Q1[0], Q1[1]))
    check("total_paths", total_paths == 41892)
    check("Q_unsigned_685_81", Q == (685, 81))
    check("Q0_541_81", Q0 == (541, 81))
    check("Q1_79366_81", Q1 == (79366, 81))
    # face counts: crossing links of face mu are x -> x+e_mu with x_mu = 1 in the source frame
    for mu in range(4):
        face = [tuple(z[:mu]) + (1,) + tuple(z[mu:]) for z in itertools.product((-1, 0, 1), repeat=3)]
        fs = set(face)
        paired = boundary = area = 0
        for x in face:
            for nu in range(4):
                if nu == mu:
                    continue
                for s in (-1, 1):
                    y = tuple(v + (s if k == nu else 0) for k, v in enumerate(x))
                    if y in fs:
                        if s == 1:
                            paired += 1
                            t = list(x)
                            t[mu] = -1
                            area += sum(abs(t[j]) for j in range(nu + 1, 4))
                    else:
                        boundary += 1
        print("FACE|mu=%d|paired=%d|boundary=%d|target_area_sum=%d" % (mu, paired, boundary, area))
        check("face_mu%d" % mu, paired == 54 and boundary == 54 and area == 36 + 18 * mu)

    def kappa(d):
        return rinv(radd((1, 1), rmul((-7225, 72), rmul(d, d))))
    c = rmul(radd((15, 2), rmul((2, 1), (10, 3))), radd((15, 2), rmul((2, 1), (10, 3))))
    check("kappa_constant_7225_72", rmul(c, (1, 2)) == (7225, 72))
    check("kappa_1_30", kappa((1, 30)) == (2592, 2303))

    def E(d):
        k = kappa(d)
        mult = rmul(radd(Q0, rmul(Q1, d)), rmul(k, radd(rmul((54, 1), d), rmul((180, 1), rmul(d, d)))))
        inner = radd(rmul((18, 1), d), mult)
        return radd(rmul((1, 2), rmul(d, d)), rmul((194, 1), rmul(rmul(k, k), inner)))
    e = E((1, 150000))
    digits = (e[0] * 10 ** 12) // e[1]
    print("FLOOR|delta=1/150000|E_numerator_digits=%d|E_denominator_digits=%d|E_times_10^12_floor=%d" % (len(str(e[0])), len(str(e[1])), digits))
    check("E_below_0.49021", rlt(e, (49021, 100000)))
    print("VERDICT|%s" % ("PASS" if not fails else "FAIL " + ",".join(fails)))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
