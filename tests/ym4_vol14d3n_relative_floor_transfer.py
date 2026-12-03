#!/usr/bin/env python3
"""Relative-floor transfer at b=3: which D3 constant background-uniform weighted locality needs.

Suppose the D3 relative floor H_aug(U) >= rho H_ref(U) holds on Z with some rho > 0. D3L bounds the Euclidean floor of
H_ref(U) by 1/(194 kappa^2) and its weighted Hermitian defect by kappa^2 F_pre(t). D3M certifies kappa <= 2592/2303 at
fine angles <= 1/30. Write B = H_aug - H_ref, with range two in coarse l1 distance (33 offsets, D3F). Then for every t > 1
and every z in Z,
  Re<z, W H_aug W^-1 z> >= [rho/(194 kappa^2) - (kappa^2 Phi + 2 beta)(t-1)^2] ||z||^2,
where Phi is a t-uniform bound for D3L's pre-cancellation envelope, F_pre(t) <= Phi (t-1)^2, and beta bounds the off-diagonal
block Schur norm of B. This checker imports D3L's integer stencil and verifies:
  the D3L envelope reproduces (33 offsets, F_pre(257/256) <= 9/5000);
  Phi <= 115 for the pre-cancellation envelope and Phi <= 21 for the flat one, by positive integer weights for the folded
  majorant M1 + 4 M2 (M_k the length-k absolute folds), since (t-1)^2/(2t) < (t-1)^2/2 and (t^2-1)^2/(2t^2) < 2(t-1)^2;
  Collatz-Wielandt lower bounds 114 and 20, so this majorant cannot certify a smaller Phi;
  the uniform bound reproduces both D3L rates;
  at D3M's kappa, D3L's rates 201/200 and 257/256 give no positive floor for rho <= 1/2;
  for rho in {1, 1/2, 2/5, 1/3, 1/4} and the beta budget, the least N with half margin at t = 1 + 1/N, exactly;
  a sample budget for review 32's localized lemmas whose exact sum is 2/5.
Integers only. The beta budget is an input, not a certificate."""
from math import gcd, isqrt
import ym4_vol14d3l_covariant_locality as L

KAPPA = (2592, 2303)
PHI_PRE, PHI_PRE_LO = 115, 114
PHI_FLAT, PHI_FLAT_LO = 21, 20
BETA = (8, 1)
RHOS = ((1, 1), (1, 2), (2, 5), (1, 3), (1, 4))
ITERATIONS = 40


def require(ok, why):
    if not ok:
        raise ValueError(why)


def fraction(a, b):
    require(b > 0, "denominator")
    g = gcd(a, b)
    return str(a//g)+"/"+str(b//g)


def emit(s):
    print("YM4_VOL14D3N|"+s+"|json=0")


def folded(H, w1, w2):
    """the folded absolute majorant with weight w1 on length-one offsets and w2 on length-two offsets."""
    mat = [{} for unused in L.LINKS]
    for (a, i, j), v in H.items():
        dist = sum(map(abs, a))
        require(dist <= 2, "range_two")
        if dist:
            mat[i][j] = mat[i].get(j, 0)+abs(v)*(w1 if dist == 1 else w2)
    require(all(mat[j].get(i, 0) == v for i, row in enumerate(mat) for j, v in row.items()), "symmetric_majorant")
    return mat


def apply(mat, w):
    return [sum(a*w[j] for j, a in row.items()) for row in mat]


def bracket(mat, scale, hi, lo):
    """Upper: a positive integer weight w with mat w <= hi*scale*w (Schur test). Lower (Collatz-Wielandt): the same weight
    cut to the nonzero rows, x >= 0 and x != 0, with mat x >= lo*scale*x entrywise, so the Perron root is >= lo*scale."""
    w = [1]*len(mat)
    for unused in range(ITERATIONS):
        w = L.next_weight(apply(mat, w))
    require(all(x > 0 for x in w), "positive_weight")
    u = apply(mat, w)
    upper = all(x <= hi*scale*y for x, y in zip(u, w))
    x = [y if row else 0 for y, row in zip(w, mat)]
    require(any(x), "nonzero_support")
    ux = apply(mat, x)
    return upper, all(a >= lo*scale*b for a, b in zip(ux, x))


def half_margin_n(rho, kappa, phi, beta):
    """least N with (kappa^2 phi + 2 beta)/N^2 <= rho/(388 kappa^2), and the exact floor at t = 1 + 1/N."""
    rn, rd = rho
    kn, kd = kappa
    bn, bd = beta
    lhs = 388*kn*kn*(kn*kn*phi*bd+2*bn*kd*kd)*rd
    unit = rn*kd*kd*kd*kd*bd
    n = isqrt(lhs//unit)
    while n*n*unit < lhs:
        n += 1
    require((n-1)*(n-1)*unit < lhs, "least_n")
    # floor = rho/(194 kappa^2) - (kappa^2 phi + 2 beta)/n^2
    num = rn*kd*kd*kd*kd*bd*n*n-194*rd*kn*kn*(kn*kn*phi*bd+2*bn*kd*kd)
    den = 194*rd*kn*kn*kd*kd*bd*n*n
    require(num*388*kn*kn*rd >= rn*kd*kd*den, "half_margin")
    return n, num, den


def main():
    Hp = L.hessian(L.stencil(True), True)
    require(len({a for a, i, j in Hp}) == 33, "H_pre_offsets")
    require(len(Hp) == 1077036, "H_pre_entries")
    require(L.envelope(Hp, 257, 256, 9, 5000), "D3L_F_pre_257_256_reproduced")
    emit("H_pre_offsets=33|H_pre_entries=1077036|F_pre_257_256_le=9/5000|reproduces=VOL14D3L")
    scale = 2*L.D*L.D
    up, low = bracket(folded(Hp, 1, 4), scale, PHI_PRE, PHI_PRE_LO)
    require(up, "Phi_pre_upper")
    require(low, "Phi_pre_collatz_wielandt_lower")
    Hf = L.hessian(L.stencil(False), False)
    require(len(Hf) == 525780, "D2_H_entries")
    up, low = bracket(folded(Hf, 1, 4), scale, PHI_FLAT, PHI_FLAT_LO)
    require(up, "Phi_flat_upper")
    require(low, "Phi_flat_collatz_wielandt_lower")
    emit("F_pre(t)_le=115*(t-1)^2_for_all_t>1|majorant_perron_in=[114,115]|F_flat(t)_le=21*(t-1)^2|flat_majorant_perron_in=[20,21]")
    # the uniform bound reproduces both D3L rates: 115/200^2 <= 29/10000 and 115/256^2 <= 9/5000
    require(PHI_PRE*10000 <= 29*200*200 and PHI_PRE*5000 <= 9*256*256, "uniform_reproduces_D3L_rates")
    emit("uniform_at_201_200_le=23/8000<=29/10000|uniform_at_257_256_le=115/65536<=9/5000")
    kn, kd = KAPPA
    for p, q, cn, cd in ((201, 200, 29, 10000), (257, 256, 9, 5000)):
        # rho/(194 kappa^2) - kappa^2 c <= 0  <=>  rho cd kd^4 <= 194 cn kn^4, already for beta = 0
        for rn, rd in ((1, 2), (2, 5)):
            require(rn*cd*kd*kd*kd*kd <= 194*cn*kn*kn*kn*kn*rd, "D3L_rate_fails_at_rho")
        require(cd*kd*kd*kd*kd > 194*cn*kn*kn*kn*kn, "D3L_rate_passes_rho_1")
        emit("kappa=2592/2303|t="+fraction(p, q)+"|rho_1=PASS|rho_1/2=NO_FLOOR|rho_2/5=NO_FLOOR|beta=0")
    rows = []
    for rho in RHOS:
        n, num, den = half_margin_n(rho, KAPPA, PHI_PRE, BETA)
        rows.append(n)
        inverse = -(-den//num)
        emit("rho="+fraction(*rho)+"|kappa=2592/2303|Phi=115|beta_budget="+fraction(*BETA)+"|least_N_half_margin="+str(n)
             + "|t=1+1/"+str(n)+"|floor_ge="+fraction(num, den)+"|inverse_le="+str(inverse)+"|floor_ge_1/3000="
             + ("PASS" if 3000*num >= den else "FAIL"))
    require(rows == sorted(rows), "rate_monotone_in_rho")
    # localized route (review 32): f - g (1 + eps) - e3 at f = 3/4, g = 1/5, eps = 1/3, e3 = 1/12, over 60
    require(45-12*(3+1)//3-5 == 24, "localized_budget_is_2/5")
    emit("localized_budget|f_ge=3/4|g_le=1/5|eps_le=1/3|e3_le=1/12|f-g(1+eps)-e3=2/5")
    emit("rate_scales_as_sqrt(rho)|D3_constant_1/2=NOT_REQUIRED|any_rho>0_gives_decay|beta_bound=OPEN|D3_relative_floor=OPEN|continuum=OPEN")


if __name__ == "__main__":
    main()
