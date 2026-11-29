# A gauge-covariant reference removes the δ = 1/30 failures

**Provenance:** written by Claude (AI) on 28 Nov 2026, as the follow-up to review 15. This is AI verification, not human review. Floating-point numerics are exploratory; **none is a certificate.**

## 1. Summary

1. Review 15 found that the relative floor λ_min(H₀^(−1/2) H_aug H₀^(−1/2)) against the fixed flat H₀ depends on the coarse gauge, and falls below 1/2 at δ = 1/30 for non-Abelian fields.
2. Replacing H₀ by the **covariant reference**
   H_ref(U) = (T_U P)ᵀ d_Uᵀ d_U (T_U P), with (d_U a)_p = vec(δU_p · U_p⁻¹),
   removes both problems.
   - It equals H₀ at U = 1 and transforms exactly like H_aug under block-constant gauge rotations, so every pure gauge has covariant floor exactly 1.
   - On every field tested, including the two built to minimise it, the covariant floor λ_min(H_aug, H_ref) is **at least 0.77 at δ = 1/30**. Review 15's counterexamples (flat floors 0.461 and 0.260) have covariant floors **0.823 and 0.777**.
3. **The covariant first-order model is predictive.** For the D3G three-colour data it predicts 0.843 against the nonlinear 0.849, whereas the flat model gave 0.42 against 0.566. The ‖[A, a]‖² terms cancel between H_aug and H_ref.
4. **A covariant adversarial search** (first order, six steps from the D3G data) reaches κ = 7.53, a predicted floor of 0.749 at δ = 1/30. Its candidate, rebuilt nonlinearly, has **covariant floor 0.771** but flat floor 0.444. A random start converges to the same range (κ = 7.06 after eight steps). Rebuilt nonlinearly, the random-start candidate has covariant floor **0.786** and flat floor 0.415.
5. **Recommendation:** restate the D3 target as H_aug(U) ≥ c·H_ref(U). The cost is that D2's locality estimate must be re-proved for the covariant reference, uniformly in the background. This is the standard covariant-propagator setting of Bałaban's work, rather than a flat-H₀ Neumann series.

## 2. The covariant reference and its validation

- **Definition.** (d_U a)_p is the right-trivialised first variation of the plaquette holonomy, computed exactly by forward-mode differentiation. T_U, P and R_U are the same as in H_aug (review 12/15 conventions), so H_ref keeps the constraint structure.
- **What it contains.** H_ref contains the covariant Laplacian part of the Wilson Hessian, including its ‖[A, a]‖² terms, but not the curvature terms ⟨F, [a, a]⟩ or the multiplier term. The ratio H_aug/H_ref therefore measures only the curvature and multiplier effects.

| Check (M = 2) | Result |
|---|---|
| H_ref(1) against the flat H₀ on random vectors | relative difference 2×10⁻¹⁶ |
| pure gauge, checkerboard face-link angle 0.1 (flat floor 0.372) | Rayleigh ratios z·H_aug z / z·H_ref z = 1.0, 1.0 |
| D3G three-colour field, and the same field rotated by 0.05 | covariant floor 0.8487396491 for both (equal to 14 digits); flat floors 0.566 and 0.472 |

The covariant floors are lowest eigenvalues of H_aug y = λ H_ref y from LOBPCG, preconditioned with H₀⁻¹ and using the JAX operators of review 15. Eigen-residuals are at most 4×10⁻⁸.

## 3. Covariant floors of the known fields

| Field (M = 2) | θ_max | flat-H₀ floor (review 15) | **covariant floor** | next two covariant eigenvalues |
|---|---|---|---|---|
| D3G three colours | 0.033331 | 0.5660 | **0.8487** | 0.8510, 0.8555 |
| same, coarse rotation 0.05 | 0.033331 | 0.4722 | **0.8487** | 0.8510, 0.8555 |
| review 15 search step 1 | 0.033314 | 0.4611 | **0.8225** | 0.8264, 0.8273 |
| review 15 search step 4 | 0.033310 | 0.2604 | **0.7772** | 0.7782, 0.7819 |
| review 15 search step 4 at δ = 1/60 | 0.016658 | 0.4894 | **0.8838** | 0.8858, 0.8870 |

**Reading.**
- Most of what made review 15's fields hard was the fixed reference, not the background's curvature.
- The covariant drop is linear in θ: for the step-4 data it is 0.223 at 1/30 and 0.116 at 1/60, an effective constant of 6.7–7.0. This is consistent with a curvature-driven first-order effect.

## 4. Covariant adversarial search

Review 15's alternating search was rerun with the covariant first-order operator δH_aug − δH_ref (central differences at exp(±10⁻³A_v), exact JAX operators) and the same cone program over the 135 co-exact coarse directions on M = 2. With max_p |dA_v|_p = 1 the covariant floor is 1 − κθ + O(θ²).

| Search path | step | κ (covariant, first order) | predicted floor at 1/30 |
|---|---|---|---|
| from the D3G three-colour data | 0 | 4.72 | 0.843 (nonlinear: 0.849) |
| | 1 | 5.73 | 0.809 |
| | 2 | 6.45 | 0.785 |
| | 3 | 6.73 | 0.776 |
| | 4 | 7.01 | 0.766 |
| | 5 | 7.26 | 0.758 |
| | 6 | **7.53** | **0.749** |
| from random coarse data | 0 | 2.56 | 0.915 |
| | 1 | 5.49 | 0.817 |
| | 2 | 6.22 | 0.793 |
| | 3 | 6.65 | 0.778 |
| | 4 | 6.81 | 0.773 |
| | 5 | 6.88 | 0.771 |
| | 6 | 6.94 | 0.769 |
| | 7 | 7.01 | 0.766 |
| | 8 | **7.06** | **0.765** |

Nonlinear check of the final candidates, rebuilt as constrained-stationary fields at θ_max ≈ 1/30:

| candidate | θ_max | Wilson-only (flat H₀) | augmented (flat H₀) | **covariant floor** |
|---|---|---|---|---|
| D3G path, step 6 | 0.033279 | 0.4023 | 0.4439 | **0.7710** |
| random path, step 8 | 0.033316 | 0.3767 | 0.4155 | **0.7858** |

**Reading.**
- The covariant constant grows much more slowly than the flat one (review 15: 17 → 44 in four steps), and both paths approach κ ≈ 7–8. The covariant worst case on M = 2 at δ = 1/30 appears to be about 0.75, a 50% margin over 1/2.
- The nonlinear covariant floors of both candidates (0.771 and 0.786) are slightly above their first-order predictions (0.749 and 0.765), so the remaining second-order effect is small and positive.
- Both candidates fail the flat-H₀ target (0.444 and 0.415). The two formulations agree on which fields are hard, but only the flat one puts them below 1/2.

## 5. What would change in the D3 programme

1. **Target.** Replace "H_aug ≥ ½H₀" by H_aug(U) ≥ c·H_ref(U), stated for the same constrained Z space. The numbers above suggest c = 1/2 holds at δ = 1/30 with a wide margin, about 0.75 on the hardest field found. That is evidence, not proof.
2. **Locality.** D2 proved weighted accretivity and decay for the flat H₀. The covariant version needs decay of H_ref⁻¹ uniform in the background, the analogue of Bałaban's covariant Green's-function bounds in small-field regions. The pure-gauge case is free, because H_ref = Γᵀ H₀ Γ there.
3. **Certificates.** For a rational fixture, H_ref is exactly computable in the same integer arithmetic as H_aug, since d_U is polynomial in the link entries. The D3F/D3G inertia certificates would then certify H_aug − c·H_ref instead of H_aug − c·H₀.
4. **Gluing.** D3F's compensated gluing applies verbatim to H_aug − c·H_ref. Because both operators are gauge covariant, each patch can be put in any gauge, and the review 15 gauge-mismatch problem disappears.

## 6. Limits

- Everything is on M = 2 (an M = 2 floor bounds the tiled 4⁴ floor from above) and at one or two tolerances.
- H_ref is one natural covariant reference. Others, for example the constrained Hessian at D3D's canonical lift, may suit the locality proof better.
- The covariant search is first-order with few steps and few starting points. Its candidates are checked nonlinearly, but the worst case is not established.

## 7. Reproduction

Scripts are stored in the project as `reviews/16-*.py`. They use the review 15 modules (`15-jaug.py`, `15-bgH.py` with `YM_MC=2`).

| Script | What it does |
|---|---|
| `16-jcov.py` | covariant reference H_ref and the LOBPCG covariant floor |
| `16-cov_check.py` | validation (identity, pure gauge, gauge invariance) and covariant floors of the known fields |
| `16-search_cov.py` | covariant first-order adversarial search |
| `16-cov_eval.py` | covariant floor of a saved stationary field |
| `16-results.json` | all numbers above |
