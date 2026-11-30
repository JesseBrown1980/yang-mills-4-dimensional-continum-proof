# Gluing robustness: the glued relative floor at a second, non-periodic hard field, and the loss ≈ ⅔ of the floor drop

**Provenance:** written by Claude (AI) on 30 Nov 2026, following review 26. This is AI research. All numbers are floating point on the M = 4 torus (12⁴ sites, 256 blocks) and are **not certificates**.

**Question.** Review 26 glued the relative floor H_aug ⪰ c·H_ref from 2⁴-block patches in H₀-whitened coordinates, getting a bound of about 0.65 at one field. That field was periodic, and only two of its sixteen inequivalent patch positions had been checked. Does the bound depend on the patch position, and does it survive at a different, non-periodic hard background?

## 1. Summary

1. **Patch position barely matters at the tiled field.** Whitened 2⁴-box floors at 9 of the 16 inequivalent offsets of the period-2 background lie in **[0.8173, 0.8193]**, a spread of 0.002 and all at least 0.017 above the f = 0.80 used for gluing (§2).
2. **A non-periodic admissible hard field.** It is built from the tiled worst field's coarse data plus a random non-periodic component: 5% of the coarse norm, about 23% of the threshold curvature. Its flat constrained minimizer is rescaled to **θ_max = 0.0333308** (just under 1/30) and minimized (§3). Its covariant floor at M = 4 is **0.8080**, and its weak mode is less uniform than at the tiled field (block-norm max/min 2.0, against 1.15).
3. **Its patch floors follow the weak mode.** Whitened 2⁴-box floors are 0.8449 and 0.8469 on the two boxes holding the most weak-mode energy, and 0.8495 on the box holding the least (§4).
4. **The glued bound survives: about 0.678.** The L = 2 gluing term at f = 0.80 is λ_min(E[H_aug′ − 0.8·H_ref′], H_ref′) ≈ −0.122. The Ritz value is −0.1211 at 24 steps, with band-edge extrapolations of −0.1222 and −0.1223. So **floor ≥ 0.80 − 0.122 ≈ 0.678**, against the true 0.808 and the target ½ (§5).
5. **An empirical law: the gluing loss is about ⅔ of the floor drop.**

   | field | floor | drop 1 − floor | gluing loss g (f = 0.80) | g / drop | glued bound |
   |---|---|---|---|---|---|
   | tiled covariant-worst (period 2) | 0.7710 | 0.229 | 0.148 | 0.647 | 0.652 |
   | non-periodic hard | 0.8080 | 0.192 | 0.122 | 0.637 | 0.678 |

   The gluing loss scales with the size of the background deviation, as it must: E kills the identity, so only H′ − I is cut. The patch floors follow the global floor (f ≈ floor + 0.04–0.05 at both fields). So the glued bound behaves like floor + 0.045 − 0.64·(1 − floor), which is at least ½ when floor ≳ 0.67. This ignores the weak dependence of g on f: changing f by δ shifts E by −δ·E[H_ref′ − I], a term of about 0.1·δ. The worst admissible floor found by review 16's adversarial search is 0.771.

## 2. Patch position at the tiled field

Whitened Dirichlet floors of the pencil (H_aug′, H_ref′) on 2⁴-block boxes. The offset is the box origin modulo the period-2 pattern.

| offset | 0000 | 1111 | 0001 | 0010 | 0011 | 0100 | 0101 | 0110 | 0111 |
|---|---|---|---|---|---|---|---|---|---|
| floor | 0.81898 | 0.81858 | 0.81920 | 0.81933 | 0.81909 | 0.81729 | 0.81767 | 0.81805 | 0.81749 |

The offsets with a 1 in the first direction other than 1111 (seven of them) were not run. The nine computed span only 0.002, so a large outlier among the rest is unlikely, but it is not excluded.

## 3. The non-periodic field

- **Construction.**
  1. **Coarse data.** v = v_t + v_r, where v_t = log B(U_tiled) is the coarse data of the tiled worst field and v_r is Gaussian (seed 27) with ‖v_r‖ = 0.05‖v_t‖.
  2. **Flat minimizer and scale.** A₀ is the flat constrained minimizer of v; its largest fine curvature is 0.0403, against 0.0323 for v_t alone. U₀ = exp(s·A₀) with s = 0.8274.
  3. **Minimization.** Review 14's constrained minimizer with B(U) = B(U₀).

  At equal coarse norm, random coarse data carries 6× more fine curvature than the worst field's smooth data (0.188 against 0.032). That is why the random part is only 5% in norm. A first attempt with 40% plus a direct perturbation of the tiled field reached θ_max = 0.0439 and was discarded as inadmissible.
- **Result.**
  - θ_max = 0.0333308, with plaquette-angle quantiles of 0.0091 (median), 0.0269 (90%) and 0.0285 (99%).
  - The constraint holds to 7×10⁻¹⁷.
  - The stationarity residual is 1.5×10⁻⁴ (relative). The minimizer converged linearly at a ratio of about 0.94 per iteration and stopped at its 40-iteration cap. The effect on H_aug is of order 10⁻⁴, below the 10⁻³ accuracy of the floors here.
- **Floor.** LOBPCG on H_aug y = λ H_ref y gives 0.80798, 0.80870, 0.81066 and 0.81105 (relative residuals ≤ 5×10⁻⁵). The weak mode's block norms vary by a factor of 2.0.

## 4. Patch floors at the non-periodic field

The field has no translation symmetry, so all 256 box positions are inequivalent. Boxes were ranked by the share of the weak mode's energy they hold (uniform share 0.0625).

| box origin | weak-mode share | whitened floor |
|---|---|---|
| 3010 | 0.0945 (highest) | 0.84491 |
| 0010 | 0.0916 | 0.84688 |
| 1133 | 0.0456 (lowest) | 0.84946 |

The floors order exactly as the weak-mode shares predict, with a spread of only 0.005 between the extremes. That makes the energy ranking a cheap screen for the lowest patch. The minimum over all 256 boxes was not computed. If the screen holds, it is near 0.845, well above f = 0.80.

## 5. The glued bound at the non-periodic field

Generalized Lanczos for (E[H_aug′ − 0.8·H_ref′], H_ref′) uses L = 2 sine tents and the 81-term character expansion, as in review 26. The run was checkpointed and resumed once.

| step | 3 | 6 | 9 | 12 | 15 | 18 | 20 | 22 | 24 |
|---|---|---|---|---|---|---|---|---|---|
| Ritz min | −0.0539 | −0.1032 | −0.1158 | −0.1189 | −0.1198 | −0.1202 | −0.1205 | −0.1208 | −0.1211 |
| tiled field (review 26) | −0.0671 | −0.1268 | −0.1413 | −0.1449 | −0.1459 | −0.1463 | −0.1466 | −0.1468 | −0.1470 |

The two runs have the same band-edge shape, with the non-periodic loss about 18% smaller throughout. The extrapolations C/m² from steps 20/22 and 22/24 give −0.1222 and −0.1223. The last residual estimate is 2.3×10⁻³.

## 6. Reading

1. **The whitened-tent gluing is not a feature of one periodic field.** At a second, non-periodic admissible field the bound is again well above ½, and the loss is a stable fraction (0.64) of the floor drop.
2. **Why a fixed fraction is natural.** The gluing term is E applied to the background deviation H′ − I, and the floor drop measures the same deviation along its worst direction. A ratio near ⅔ says that cutting with width-2 tents costs about two-thirds of the deviation's worst-direction size. Wider tents should lower that fraction, but they need M ≥ 6.
3. **Certificate budget.** With f ≈ floor + 0.045 and g ≈ 0.64·(1 − floor), the c = ½ target needs floor ≳ 0.67 over the admissible domain. The worst admissible floor known (review 16) is 0.771, so the estimated margin is about 0.10. A certified version must bound g by an explicit inter-block envelope and f by a local certificate over all local backgrounds. Neither is done here.

## 7. Limits

- **Coverage.** Two fields, one torus (M = 4), and tents of width 2 only.
- **Sampled patch floors.** 9 of 16 offsets at the tiled field and 3 of 256 boxes at the non-periodic field.
- **Stationarity.** The non-periodic field is stationary to 1.5×10⁻⁴, not to machine precision.
- **Floating point throughout.**

## 8. Reproduction

| File | What it does |
|---|---|
| `27-np_field.py` | builds the non-periodic admissible field (coarse data, flat minimizer, rescaling rounds, constrained minimization, multipliers) |
| `27-iface.py` | review 25 operators plus `load_field()` (`FIELD=np` selects the non-periodic field) |
| `27-iface_floor.py` | LOBPCG floor at the selected field |
| `27-iface_white.py` | whitened patch floors (per-direction offsets), deviation probe, and the checkpointed generalized Lanczos for the gluing term |
| `27-results.json` | all numbers above |

The scripts use the review 10/12/14/25 modules and run with `YM_MC=4`.
