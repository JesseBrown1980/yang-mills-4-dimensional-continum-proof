#!/usr/bin/env python3
"""Review 136, checks of Lemma M; started by tests/test_ym4_review136.py with the folder of the programs on the path.  Integers only.
  1. with no averaged link the bounds are the suprema of states.c, class by class, as exact fractions;
  2. all allowed sets of averaged links are listed with an own list of faces; the least bound is the one of means.py;
  3. for the constant weight (all ratios zero) every bound is at least the number of states, the exact mean;
  4. the sums of means.py are computed again with an own Bessel series, sector by sector, at the five couplings.
usage: ym4_review136_lemma.py < output of states.c for the energies 4 to 12"""
import sys
from itertools import combinations
import final
import means
from rat import Q, iv


def need(ok, label):
    if not ok:
        raise ValueError(label)


def own_near():
    """pairs of links in one face, from the sites: link = (site, direction) as 8 d + x"""
    step = (1, 2, 4)
    pairs = set()
    for x in range(8):
        for d, e in combinations(range(3), 2):
            four = {8*d+x, 8*e+x, 8*d+(x ^ step[e]), 8*e+(x ^ step[d])}
            need(len(four) == 4, "face")
            pairs |= {(a, b) for a in four for b in four if a != b}
    need(all(sum(a == k for a, _ in pairs) == 10 for k in range(24)), "neighbours")
    return pairs


def bessel_ratio(p, q, n):
    """[2^90 a_k], a_k = I_{k+1}(p/q)/I_1(p/q), own series"""
    big = 1 << 220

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


def pieces(n):
    """closed chains, loops, chains, colour bound, and the flux class of a label set"""
    closed, terms, chains, colour = means.loops(n)
    f = sum(sum(n[8*d+x] for x in range(8) if x >> d & 1) & 1 for d in range(3))
    return closed, sorted(terms.items()), chains, colour, f


def form(closed, terms, chains, colour, a):
    return ([(m, sum(k in a for k in links)) for m, links in closed], [(c, [sum(k in a for j in one for k in chains[j][3]) for one in key]) for key, c in terms], colour)


def main():
    states, _ = final.read_states(sys.stdin.read())
    pairs, one = own_near(), tuple(Q(1) for _ in range(7))
    zero = tuple(Q(1 if j == 0 else 0) for j in range(7))
    classes, best_forms, count, listed = {}, [], 0, 0
    for energy in (4, 6):
        for n, size in means.label_sets(energy):
            closed, terms, chains, colour, f = pieces(n)
            key = f, energy, tuple(sorted({(k, n.count(k)) for k in n if k}))
            classes[key] = classes.get(key, Q(0))+size*means.value(form(closed, terms, chains, colour, ()), one)
            free = [k for m, _, _, links in chains if m == 1 for k in links]+[k for _, links in closed for k in links]
            need(all(n[k] == 1 or any(k in links for _, links in closed) for k in free), "link that may be averaged")
            sets, best = [()], None
            for k in free:
                sets += [a+(k,) for a in sets if all((k, j) not in pairs for j in a)]
            for a in sets:
                v = means.value(form(closed, terms, chains, colour, a), means.TRIAL)
                if best is None or v < best:
                    best = v
            chosen = means.shape(n)
            need(means.value(chosen, means.TRIAL) == best, "averaged links")
            here = 1
            for x in range(8):
                here *= means.dim([n[k] for k in means.AT[x]])
            need(not means.value(chosen, zero) < Q(here), "mean for the constant weight")
            best_forms.append((f, energy, [k for k in n if k], size, chosen))
            count, listed = count+1, listed+len(sets)
    want = {}
    for (f, energy), rows in states.items():
        if energy in (4, 6):
            for labels, v in rows:
                key = f, energy, tuple(sorted(labels))
                want[key] = want.get(key, Q(0))+v
    need(set(want) == set(classes) and all(not want[k] < classes[k] and not classes[k] < want[k] for k in want), "suprema")
    sums = 0
    for p in (930, 935, 940, 945, 950):
        c, own = final.at(Q(p, 1000)), bessel_ratio(8*p, 1000, 18)
        r = [iv(Q(own[2*j]+1, 1 << 90)) for j in range(9)]
        for energy, power in ((4, 1), (6, 2)):
            for flux in range(4):
                s = iv(0)
                for f, e, labels, size, chosen in best_forms:
                    if (f, e) == (flux, energy):
                        t = size*means.value(chosen, r)
                        for k in labels:
                            t = t*c.a[k].power(power)
                        s = s+t
                s = s.over(3) if flux in (1, 2) else s
                got = means.total(energy, flux, Q(p, 1000), lambda n: c.a[n].power(power))
                need(got.hi <= s.hi+(s.hi >> 40)+1 and s.lo <= got.hi+(got.hi >> 40)+1, "sums of the means")
                sums += 1
    print("LEMMA_M|orbits=%d|classes_with_the_suprema_of_states.c=%d|sets_of_averaged_links_listed=%d|least_bound_found_again=%d|constant_weight=%d|sums_with_own_Bessel_series=%d|PASS" % (count, len(want), listed, count, count, sums))


if __name__ == "__main__":
    main()
