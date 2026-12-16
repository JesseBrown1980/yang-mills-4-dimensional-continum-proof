#!/usr/bin/env python3
"""Integer-only checker for the exact lower bound of AI review 53 (harmonic magnetic slope C_h >= 10.3106).

Review 53 studies the leading-order constant-field (harmonic) term of YM4-27S: at constant field strength the
multiplier vanishes and H_aug - H_ref = delta M_f, so the background-uniform coefficient is
C_h = sup_{k, f} lambda_max(H0(k)^-1/2 M_f(k) H0(k)^-1/2) on the flat constrained space Z.

This file rebuilds, from the VOL14-C path definition alone and in exact integer arithmetic (no float,
no Fraction, no true division), one Bloch wave of the flat constrained operator and evaluates its two
quadratic forms exactly:

  * L (flat VOL14-C derivative, per colour) from the path family, weights over 46656; LR = I is checked;
  * the witness h: a Gaussian-integer function on the 324 link types of block 0, checked to lie in Z
    (zero on the 80 coordinate-ordered tree links, zero outside block 0, every face sums to zero);
  * g = 46656 h - R (L h)  (= S T h / 27 with T = P - R L P; P h = h on Z);
  * the Bloch wave b = sum_Y e^{i k.Y} g( . - 3Y) at a Pythagorean momentum, tan(k_j/2) = a_j/b_j, so
    every phase is a Gaussian rational; the sum runs over every block shift that reaches the plaquette
    neighbourhood of supp g (no stencil-range assumption);
  * N_H = <K g, K b> (curl energy per block) and N_M = <g, A_sigma b> with
    A_sigma = sum_planes sigma_p (-(i/2)) Om_p,  x^T Om_p y = sum_{plaquettes of p} sum_{i<j} 2 s_i s_j (x_i y_j - x_j y_i),
    which is the aligned-field (n = e3) magnetic term a1^T Om a2 written on xi = a1 + i a2.

It checks that both imaginary parts vanish exactly, N_H > 0, and N_M / N_H > 10310612/1000000.
Since a Rayleigh quotient never exceeds the top generalized eigenvalue at that momentum, and Bloch waves
are limits of l^2 wave packets, every background-uniform leading-order constant obeys C_h >= N_M / N_H.
It does not certify the upper bound C_h <= 11 (open; see review 53).
Usage: python3 -I -B tests/ai_review53_harmonic_lower_bound.py   (prints a receipt; exit 1 on any mismatch)."""
import itertools
import sys

DEN = 46656
SIGMA = (-1, -1, -1, -1, -1, -1)          # planes 01 02 03 12 13 23: all signs equal (pattern 32)
TAN_HALF = ((5404, 3839), (-6785, 3664), (-1123, 1805), (494, 1405))
TARGET = (10310612, 1000000)
WITNESS = """
-1 -1 -1 -1 0 1716795 -6802987
-1 -1 -1 -1 1 1055222 -1752882
-1 -1 -1 -1 2 448725 -355295
-1 -1 -1 0 0 3345220 -5913516
-1 -1 -1 0 1 985066 -1064620
-1 -1 -1 1 0 5299374 -4673222
-1 -1 -1 1 1 1204059 -239211
-1 -1 -1 1 2 290271 300725
-1 -1 -1 1 3 1200150 -85783
-1 -1 0 -1 0 2907641 -5315124
-1 -1 0 -1 1 1384204 -1111384
-1 -1 0 -1 2 -276710 -225925
-1 -1 0 0 0 3946773 -4209605
-1 -1 0 1 0 6123537 -3395453
-1 -1 0 1 1 1662708 560383
-1 -1 0 1 2 -1084616 648819
-1 -1 0 1 3 1919982 -752459
-1 -1 1 -1 0 5055703 -3748701
-1 -1 1 -1 1 2106910 -153169
-1 -1 1 -1 2 11857937 3571007
-1 -1 1 0 0 6360713 -3110027
-1 -1 1 0 1 2126511 681097
-1 -1 1 0 2 11508793 5173868
-1 -1 1 1 0 8399875 -2176448
-1 -1 1 1 1 2665638 1715612
-1 -1 1 1 2 11262924 7064748
-1 -1 1 1 3 3745863 -2277700
-1 0 -1 -1 0 1908893 -4629156
-1 0 -1 -1 1 -920282 665575
-1 0 -1 -1 2 256877 -406074
-1 0 -1 0 0 2679742 -3936981
-1 0 -1 0 1 -1033030 1108043
-1 0 -1 1 0 4890342 -3751958
-1 0 -1 1 1 -1308036 2093294
-1 0 -1 1 2 479960 272812
-1 0 -1 1 3 2102650 -1355743
-1 0 0 -1 0 2623672 -3183451
-1 0 0 -1 1 -723617 583169
-1 0 0 -1 2 -247913 -137591
-1 0 0 1 0 4904860 -2717917
-1 0 0 1 1 -701168 2034107
-1 0 0 1 2 -443480 829848
-1 0 0 1 3 2146773 -2276117
-1 0 1 -1 0 4886882 -3033467
-1 0 1 -1 1 -681958 1458142
-1 0 1 -1 2 8613210 1060197
-1 0 1 0 0 5283950 -2566642
-1 0 1 0 1 -537263 1895691
-1 0 1 0 2 8760797 2024598
-1 0 1 1 0 7341223 -2859358
-1 0 1 1 1 -371611 2815202
-1 0 1 1 2 9106720 3196539
-1 0 1 1 3 2775717 -4061592
-1 1 -1 -1 0 5084897 -4319012
-1 1 -1 -1 1 12447995 -4314097
-1 1 -1 -1 2 95387 -576295
-1 1 -1 0 0 5958911 -4312137
-1 1 -1 0 1 13328357 -2868468
-1 1 -1 1 0 7882761 -4427449
-1 1 -1 1 1 14674862 -1146655
-1 1 -1 1 2 785951 14354
-1 1 -1 1 3 2616241 -4325559
-1 1 0 -1 0 6101752 -3762723
-1 1 0 -1 1 12957870 -3244249
-1 1 0 -1 2 -329790 27622
-1 1 0 0 0 6276520 -3485234
-1 1 0 0 1 13778901 -1999728
-1 1 0 1 0 8161616 -4057674
-1 1 0 1 1 14804768 -542499
-1 1 0 1 2 11128 914044
-1 1 0 1 3 1986520 -5318751
-1 1 1 -1 0 8165734 -4185942
-1 1 1 -1 1 14522883 -2026199
-1 1 1 -1 2 9870635 140769
-1 1 1 0 0 8607713 -4187503
-1 1 1 0 1 15326968 -905194
-1 1 1 0 2 10359633 1012243
-1 1 1 1 0 10134557 -4680078
-1 1 1 1 1 16773428 356508
-1 1 1 1 2 11245024 1986003
-1 1 1 1 3 1558394 -7173290
0 -1 -1 -1 0 4415210 -5450035
0 -1 -1 -1 1 880094 -768176
0 -1 -1 -1 2 232406 -68477
0 -1 -1 0 0 5680835 -4934806
0 -1 -1 0 1 770529 -545257
0 -1 -1 1 0 7737419 -4476952
0 -1 -1 1 1 1010920 -514122
0 -1 -1 1 2 276907 -73645
0 -1 -1 1 3 -119728 -1398442
0 -1 0 -1 0 5069806 -4331681
0 -1 0 -1 1 597587 -497717
0 -1 0 -1 2 48187 302492
0 -1 0 0 0 5699898 -3754711
0 -1 0 1 0 7851539 -3859381
0 -1 0 1 1 638890 -408630
0 -1 0 1 2 -51057 277808
0 -1 0 1 3 -173974 -1312918
0 -1 1 -1 0 7165484 -4359953
0 -1 1 -1 1 754478 -553374
0 -1 1 -1 2 9737 917199
0 -1 1 0 0 8166710 -4237292
0 -1 1 0 1 723784 -398303
0 -1 1 0 2 18443 454385
0 -1 1 1 0 10087184 -4468407
0 -1 1 1 1 1032575 -474735
0 -1 1 1 2 204454 -15461
0 -1 1 1 3 -241526 -1457040
0 0 -1 -1 0 3442268 -2532389
0 0 -1 -1 1 1652304 363774
0 0 -1 -1 2 93657 7141
0 0 -1 0 0 3607396 -2537463
0 0 -1 0 1 1345115 453763
0 0 -1 1 0 5394529 -3295574
0 0 -1 1 1 1541847 604109
0 0 -1 1 2 60722 -61175
0 0 -1 1 3 -29781 -1056231
0 0 0 -1 0 3462662 -1768794
0 0 0 -1 1 1016806 279926
0 0 0 -1 2 75292 222714
0 0 0 1 0 4661283 -2997238
0 0 0 1 1 1049822 337553
0 0 0 1 2 204454 210622
0 0 0 1 3 -133212 -967239
0 0 1 -1 0 5174749 -2976257
0 0 1 -1 1 1282620 137546
0 0 1 -1 2 -1004014 -151355
0 0 1 0 0 4947084 -3182267
0 0 1 0 1 1136909 237510
0 0 1 0 2 -838223 -617279
0 0 1 1 0 6240658 -4479719
0 0 1 1 1 1421180 276694
0 0 1 1 2 -699370 -1098495
0 0 1 1 3 -559046 -1091577
0 1 -1 -1 0 4220312 -3526245
0 1 -1 -1 1 -199215 1205856
0 1 -1 -1 2 -196189 -87359
0 1 -1 0 0 4576714 -4243845
0 1 -1 0 1 -456832 556981
0 1 -1 1 0 5603686 -5496105
0 1 -1 1 1 -587668 -151778
0 1 -1 1 2 -131672 -206712
0 1 -1 1 3 -522929 -523677
0 1 0 -1 0 4741385 -3597690
0 1 0 -1 1 -413959 414934
0 1 0 -1 2 230228 37464
0 1 0 0 0 4375623 -4039198
0 1 0 0 1 -583247 -264265
0 1 0 1 0 5279165 -5514014
0 1 0 1 1 -645517 -929324
0 1 0 1 2 461023 103866
0 1 0 1 3 -693086 -552929
0 1 1 -1 0 5527713 -5025866
0 1 1 -1 1 -533228 -511827
0 1 1 -1 2 -1162199 -2063915
0 1 1 0 0 5362867 -5682920
0 1 1 0 1 -650015 -1101738
0 1 1 0 2 -919972 -2385498
0 1 1 1 0 5652993 -7075159
0 1 1 1 1 -733776 -1855682
0 1 1 1 2 -728352 -2873478
0 1 1 1 3 -1293965 -614255
1 -1 -1 -1 0 1488081 2093621
1 -1 -1 -1 1 341974 1247655
1 -1 -1 -1 2 -89163 387129
1 -1 -1 0 0 1201689 1108284
1 -1 -1 0 1 -25803 787162
1 -1 -1 1 0 980204 -365872
1 -1 -1 1 1 -562370 69375
1 -1 -1 1 2 -337913 -353301
1 -1 -1 1 3 -2613548 753124
1 -1 0 -1 0 1214816 1242603
1 -1 0 -1 1 -491158 960186
1 -1 0 -1 2 556689 324221
1 -1 0 0 0 980899 257505
1 -1 0 1 0 826063 -1114042
1 -1 0 1 1 -1620209 -366153
1 -1 0 1 2 675187 -756747
1 -1 0 1 3 -2743360 1835342
1 -1 1 -1 0 468147 -791774
1 -1 1 -1 1 -1627630 316584
1 -1 1 -1 2 -11637763 -840944
1 -1 1 0 0 383398 -1791951
1 -1 1 0 1 -2027246 -257370
1 -1 1 0 2 -11754031 -2637950
1 -1 1 1 0 20891 -3309445
1 -1 1 1 1 -2849809 -1027213
1 -1 1 1 2 -12039407 -4691551
1 -1 1 1 3 -3577962 3843900
1 0 -1 -1 0 1903700 2259049
1 0 -1 -1 1 2288433 -661699
1 0 -1 -1 2 23196 395667
1 0 -1 0 0 1438446 1371085
1 0 -1 0 1 1869264 -905464
1 0 -1 1 0 1046740 289759
1 0 -1 1 1 1733443 -1663644
1 0 -1 1 2 -604302 -147252
1 0 -1 1 3 -2227222 2628846
1 0 0 -1 0 1464648 1632226
1 0 0 -1 1 1468883 -593763
1 0 0 -1 2 442920 133312
1 0 0 0 0 662218 642422
1 0 0 1 0 769651 -118841
1 0 0 1 1 719523 -1545940
1 0 0 1 2 224169 -648527
1 0 0 1 3 -1673846 3503078
1 0 1 -1 0 851158 377617
1 0 1 -1 1 1111644 -1374924
1 0 1 -1 2 -8039411 -438793
1 0 1 0 0 448163 -375220
1 0 1 0 1 688847 -1491180
1 0 1 0 2 -8228062 -1361083
1 0 1 1 0 -128033 -1250477
1 0 1 1 1 328741 -2034675
1 0 1 1 2 -8781969 -2377059
1 0 1 1 3 -1629549 5027310
1 1 -1 -1 0 -889770 1231029
1 1 -1 -1 1 -11687248 4659903
1 1 -1 -1 2 -79235 381708
1 1 -1 0 0 -1212587 316036
1 1 -1 0 1 -12824352 3267664
1 1 -1 1 0 -2092232 -745820
1 1 -1 1 1 -14500773 1749051
1 1 -1 1 2 -925851 141475
1 1 -1 1 3 -1533772 5754922
1 1 0 -1 0 -942776 618958
1 1 0 -1 1 -12311335 3332569
1 1 0 -1 2 474340 -205294
1 1 0 0 0 -1253959 -172564
1 1 0 0 1 -13227202 2156914
1 1 0 1 0 -1951780 -916196
1 1 0 1 1 -14405190 905714
1 1 0 1 2 31294 -568917
1 1 0 1 3 -497632 6122248
1 1 1 -1 0 -1996533 -128351
1 1 1 -1 1 -13954473 2072135
1 1 1 -1 2 -8516119 -1128580
1 1 1 0 0 -2354666 -856723
1 1 1 0 1 -14718128 1080787
1 1 1 0 2 -8836425 -1672850
1 1 1 1 0 -3326576 -1502918
1 1 1 1 1 -16183874 102687
1 1 1 1 2 -9632990 -2247265
1 1 1 1 3 211848 7132532
"""
LOC = list(itertools.product((-1, 0, 1), repeat=4))
PLANES = [(m, n) for m in range(4) for n in range(m + 1, 4)]
SGN = (1, 1, -1, -1)


def fail(msg):
    print("FAIL|" + msg)
    print("VERDICT|FAIL")
    sys.exit(1)


def vadd(x, d):
    return (x[0] + d[0], x[1] + d[1], x[2] + d[2], x[3] + d[3])


def unit(m):
    v = [0, 0, 0, 0]
    v[m] = 1
    return tuple(v)


def paths(mu):
    out = []
    for z in itertools.product((-1, 0, 1), repeat=4):
        steps = [(ax, v) for ax, v in enumerate(z) if v]
        pp = list(itertools.permutations(steps))
        w, r = divmod(DEN, 81 * len(pp) * len(pp))
        if r:
            fail("weight not integral over 46656")
        for p in pp:
            for q in pp:
                seq = list(p) + [(mu, 1)] * 3 + [(ax, -v) for ax, v in reversed(q)]
                out.append((w, seq))
    return out


def stencil(mu):
    acc = {}
    for w, seq in paths(mu):
        x = [0, 0, 0, 0]
        for ax, v in seq:
            if v > 0:
                key = (tuple(x), ax)
                acc[key] = acc.get(key, 0) + w
                x[ax] += 1
            else:
                x[ax] -= 1
                key = (tuple(x), ax)
                acc[key] = acc.get(key, 0) - w
    return {k: v for k, v in acc.items() if v}


def tree_local():
    t = set()
    for z in LOC:
        x = [0, 0, 0, 0]
        for i, v in enumerate(z):
            for _ in range(abs(v)):
                if v > 0:
                    t.add((tuple(x), i))
                    x[i] += 1
                else:
                    x[i] -= 1
                    t.add((tuple(x), i))
    return t


def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def plaquette_links(x, m, n):
    return ((x, m), (vadd(x, unit(m)), n), (vadd(x, unit(n)), m), (x, n))


def main():
    # ---- VOL14-C stencil (one coarse link, relative to the block centre) and LR = I
    ST = [stencil(mu) for mu in range(4)]
    for mu in range(4):
        s = sum(v for (x, ax), v in ST[mu].items() if ax == mu and x[mu] == 1 and all(abs(c) <= 1 for c in x))
        if s != DEN:
            fail("crossing sum of L row %d is %d, expected 46656" % (mu, s))
    print("CHECK|L_ROWS|paths_per_direction=%d|stencil_sizes=%s|crossing_sums=46656" % (len(paths(0)), ",".join(str(len(s)) for s in ST)))
    # ---- witness and membership in Z
    h = {}
    for line in WITNESS.split("\n"):
        if line.strip():
            a = [int(t) for t in line.split()]
            h[((a[0], a[1], a[2], a[3]), a[4])] = (a[5], a[6])
    tree = tree_local()
    if len(tree) != 80:
        fail("tree size")
    for (x, m), val in h.items():
        if any(abs(c) > 1 for c in x) or (x, m) in tree:
            fail("witness outside block 0 or on a tree link")
    for mu in range(4):
        sr = sum(h.get((x, mu), (0, 0))[0] for x in LOC if x[mu] == 1)
        si = sum(h.get((x, mu), (0, 0))[1] for x in LOC if x[mu] == 1)
        if sr or si:
            fail("face %d of the witness has nonzero sum" % mu)
    nz = sum(1 for v in h.values() if v != (0, 0))
    if nz == 0:
        fail("zero witness")
    n_cross = sum(1 for x in LOC for m in range(4) if x[m] == 1)
    n_inner = sum(1 for x in LOC for m in range(4) if x[m] != 1 and (x, m) not in tree)
    if (n_inner, n_cross) != (136, 108) or n_inner + 4 * 26 != 240:
        fail("block space dimension")
    print("CHECK|WITNESS_IN_Z|links=%d|tree_zero=yes|faces_sum_zero=4|inner_types=%d|face_links=%d|dim_Z_per_colour=240" % (nz, n_inner, n_cross))
    # ---- g = DEN h - R (L h)
    r = max(max(abs(c) for c in x) for s in ST for (x, ax) in s)
    yr = (r + 1) // 3 + 1
    g = {}
    for k, (re, im) in h.items():
        g[k] = (DEN * re, DEN * im)
    nfaces = 0
    for Y in itertools.product(range(-yr, yr + 1), repeat=4):
        base = (3 * Y[0], 3 * Y[1], 3 * Y[2], 3 * Y[3])
        for mu in range(4):
            lr, li = 0, 0
            for (x, ax), c in ST[mu].items():
                v = h.get((vadd(base, x), ax))
                if v:
                    lr += c * v[0]
                    li += c * v[1]
            if lr or li:
                nfaces += 1
                for x in LOC:
                    if x[mu] == 1:
                        key = (vadd(base, x), mu)
                        o = g.get(key, (0, 0))
                        g[key] = (o[0] - lr, o[1] - li)
    g = {k: v for k, v in g.items() if v != (0, 0)}
    # ---- plaquette neighbourhood of supp g
    plaqs = set()
    for (x, ax) in g:
        for (m, n) in PLANES:
            if ax == m:
                plaqs.add((x, m, n))
                plaqs.add((vadd(x, tuple(-c for c in unit(n))), m, n))
            elif ax == n:
                plaqs.add((x, m, n))
                plaqs.add((vadd(x, tuple(-c for c in unit(m))), m, n))
    need = set()
    for (x, m, n) in plaqs:
        for lk in plaquette_links(x, m, n):
            need.add(lk)
    # ---- Pythagorean phases: z_j = ((b^2 - a^2) + 2ab i) / (a^2 + b^2)
    lo = [min(x[j] for (x, ax) in g) for j in range(4)]
    hi = [max(x[j] for (x, ax) in g) for j in range(4)]
    yrange = []
    for j in range(4):
        ylo = -((hi[j] - lo[j] + 1) // 3) - 1
        yrange.append(range(ylo, -ylo + 1))
    mj = [max(abs(t) for t in yrange[j]) for j in range(4)]
    zt, nj = [], []
    for (a, b) in TAN_HALF:
        zt.append((b * b - a * a, 2 * a * b))
        nj.append(a * a + b * b)
    powz, pown = [], []
    for j in range(4):
        pz, pn = [(1, 0)], [1]
        for _ in range(mj[j]):
            pz.append(cmul(pz[-1], zt[j]))
            pn.append(pn[-1] * nj[j])
        powz.append(pz)
        pown.append(pn)
    dn = 1
    for j in range(4):
        dn *= pown[j][mj[j]]

    def phase(Y):
        ph = (1, 0)
        for j in range(4):
            z = powz[j][abs(Y[j])]
            if Y[j] < 0:
                z = (z[0], -z[1])
            ph = cmul(ph, z)
            ph = (ph[0] * pown[j][mj[j] - abs(Y[j])], ph[1] * pown[j][mj[j] - abs(Y[j])])
        return ph

    b = {}
    shifts = 0
    for Y in itertools.product(*yrange):
        d = (3 * Y[0], 3 * Y[1], 3 * Y[2], 3 * Y[3])
        ph = None
        for (x, ax), val in g.items():
            key = (vadd(x, d), ax)
            if key in need:
                if ph is None:
                    ph = phase(Y)
                    shifts += 1
                t = cmul(ph, val)
                o = b.get(key, (0, 0))
                b[key] = (o[0] + t[0], o[1] + t[1])
    print("CHECK|BLOCH|supp_g=%d|faces_hit=%d|plaquettes=%d|block_shifts_reaching=%d|max_shift=%s" % (len(g), nfaces, len(plaqs), shifts, ",".join(str(t) for t in mj)))
    # ---- quadratic forms (both carry the common denominator dn)
    hr, hi_ = 0, 0
    mr, mi = 0, 0
    for (x, m, n) in plaqs:
        lks = plaquette_links(x, m, n)
        gv = [g.get(lk, (0, 0)) for lk in lks]
        bv = [b.get(lk, (0, 0)) for lk in lks]
        cg = (sum(SGN[i] * gv[i][0] for i in range(4)), sum(SGN[i] * gv[i][1] for i in range(4)))
        cb = (sum(SGN[i] * bv[i][0] for i in range(4)), sum(SGN[i] * bv[i][1] for i in range(4)))
        # conj(cg) * cb
        hr += cg[0] * cb[0] + cg[1] * cb[1]
        hi_ += cg[0] * cb[1] - cg[1] * cb[0]
        sp = SIGMA[PLANES.index((m, n))]
        omr, omi = 0, 0
        for i in range(4):
            for j in range(i + 1, 4):
                c = SGN[i] * SGN[j]
                # conj(g_i) b_j - conj(g_j) b_i
                omr += c * (gv[i][0] * bv[j][0] + gv[i][1] * bv[j][1] - gv[j][0] * bv[i][0] - gv[j][1] * bv[i][1])
                omi += c * (gv[i][0] * bv[j][1] - gv[i][1] * bv[j][0] - gv[j][0] * bv[i][1] + gv[j][1] * bv[i][0])
        # -(i/2) * 2 * (omr + i omi) = omi - i omr
        mr += sp * omi
        mi -= sp * omr
    if hi_ != 0 or mi != 0:
        fail("imaginary parts do not vanish: %d %d" % (hi_, mi))
    if hr <= 0:
        fail("curl energy not positive")
    print("CHECK|HERMITIAN|imag_H=0|imag_M=0|curl_energy_positive=yes")
    # ---- exact quotient
    num, den = mr, hr
    if not num * TARGET[1] > TARGET[0] * den:
        fail("quotient does not exceed 10.310612")
    q, rem = divmod(num, den)
    digits = ""
    for _ in range(10):
        rem *= 10
        d, rem = divmod(rem, den)
        digits += str(d)
    print("QUOTIENT|R=%d.%s...|numerator_digits=%d|denominator_digits=%d" % (q, digits, len(str(num)), len(str(den))))
    print("BOUND|C_h>=10.310612|pattern=all_signs_equal|tan_half_k=%s" % ",".join("%d:%d" % t for t in TAN_HALF))
    print("VERDICT|PASS")


if __name__ == "__main__":
    main()
