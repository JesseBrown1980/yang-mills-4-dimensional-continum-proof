# Uniform covariant locality, first step: the covariant floor is flat to second order

**Provenance:** written by Claude (AI) on 29 Nov 2026. This is AI research, not human review. §3 is an exact argument. Everything else is floating-point numerics on the M = 2 torus and is **not a certificate**.

**Scope.** The user's D3 sequence is:
1. H_aug ⪰ ½·H_ref on every sector of both fixtures — verified in review 19; the integer D3I is pending;
2. transfer to exact stationary points — verified in review 19;
3. **uniform covariant locality.**

This review starts on item 3. Review 18 reduced D2-type weighted accretivity for H_ref to the criterion

  m − η·R ≥ 1/220,  with η = 16641/34611200.

Here m is a floor of H_ref on Z and R is its folded envelope. Uniformity over backgrounds therefore needs, first of all, a background-uniform lower bound on λ_min(H_ref(U)). Review 17 noticed that the floor never fell below the flat value on the fields it tried, and suggested a diamagnetic (Kato–Simon) route. This review tests that idea directly.

## 1. Summary

1. **The flat floor sits at the corner of the Brillouin zone.** Its infinite-volume value, 0.0326440, is attained at the corner k = (π, π, π, π) by a colour triplet, and equals the M = 2 value. D2's certified 1/105 is 3.4× lower. That gap, not the background, is where the locality criterion loses its margin: with the true flat floor, m − η·R is 6.1 × 1/220.
2. **Exact lemma: the first-order background shift of the floor vanishes identically.** It follows from global colour invariance: a symmetric bilinear form cannot be built from SO(3)'s only invariant 3-tensor, ε. Numerically the first-order gradient is at most 1.9×10⁻¹⁸.
3. **The exact diamagnetic inequality is false, but its defect is tiny and exactly quadratic.**
   - Adversarial searches at full field strength find backgrounds with λ_min(H_ref) below flat.
   - The shift is μ·θ_max², with μ constant over θ_max from 0.008 to 0.13.
   - The worst found is μ = −2.0×10⁻³: at θ_max = 1/30 the floor drops by 2.3×10⁻⁶, i.e. 7×10⁻⁵ relative.
   - Generic fields raise the floor (μ ≈ +0.10 to +0.24).
4. **D2's locality quantity behaves the same way.** The exact weighted floor at D2's rate moves by at most 2×10⁻⁶ at θ_max = 1/30 (8.7×10⁻⁶ at 0.1).
5. **Consequence for D3.** The covariant floor is not the obstruction to uniform covariant locality. The next certificate to ask for is a **sharp flat floor**, near 0.03 instead of 1/105. After that comes a localized second-order perturbation bound, whose first order is already exact by the lemma.

## 2. Where the locality margin actually is

| Quantity | Value |
|---|---|
| flat floor λ_min(H₀) on Z, M = 2 | 0.0326440 |
| flat floor in infinite volume (minimum of the block symbol over the Brillouin zone) | **0.0326440**, at the corner k = (π, π, π, π), colour triplet |
| D2's certified flat floor | 1/105 = 0.0095238 |
| η·R for the flat folded envelope (R ≈ 10.35) | 23/4620 = 0.0049784 |
| criterion with D2's certified floor | 1/105 − 23/4620 = **1/220 exactly (no slack)** |
| criterion with the true flat floor | 0.0326440 − 0.0049784 = 0.0276656 = **6.09 × 1/220** |

So D2's calibration is tight only because its floor certificate is 3.4 times below the truth. The slack that a background-uniform argument can spend (about 0.023 in m) exists, but only once the flat floor is certified sharply. The infinite-volume minimum is attained at the Brillouin-zone corner, the same mode that sets the M = 2 floor. A sharp flat certificate is therefore a single-mode statement plus a uniform gap away from it.

## 3. Exact: the first-order shift of the floor vanishes

**Lemma.** Let E = {v ⊗ c : c ∈ ℝ³} be a colour-isotropic eigenspace of H₀ on Z (fixed real v). For every background direction A,

  d/ds ⟨z, H_ref(exp(sA)) z′⟩ |_{s=0} = 0  for all z, z′ ∈ E.

**Proof.**
1. Let B_A(z, z′) denote the derivative. It is linear in A and symmetric bilinear in (z, z′).
2. A global colour rotation g is a block-constant gauge transformation. It acts on Z by R = Ad(g) ∈ SO(3), and H_ref is covariant: H_ref(gUg⁻¹) = R·H_ref(U)·Rᵀ, with the blocking map, its right inverse and T_U all transported. Conjugating exp(s·φ⊗e_a) by g gives exp(s·φ⊗R e_a). Hence B_{RA}(Rz, Rz′) = B_A(z, z′).
3. Fix the spatial profile φ of A. The map (a, c, c′) ↦ B_{φ⊗e_a}(v⊗e_c, v⊗e_c′) is then an SO(3)-invariant 3-tensor.
4. Invariant 3-tensors of SO(3) are multiples of ε_{acc′}, which is antisymmetric in (c, c′). But B is symmetric in (z, z′). So it vanishes. ∎

**Consequences.**
- The flat floor (the colour triplet at k = (π, π, π, π)) is stationary under every background perturbation: λ_min(H_ref(exp(sA))) = λ₀ + O(s²).
- Numerically, the gradient of all six bilinear entries with respect to all 15,552 background variables is at most **1.9×10⁻¹⁸**, with background maps (C, the blocking derivative, the right inverse) included.

## 4. Second order: the diamagnetic inequality fails, but only by about 10⁻⁴ relative

**Search (`20-dia_search.py`).**
- **Objective.** Minimize λ_min(H_ref(exp A)) over all admissible backgrounds on the 6⁴ torus.
- **Field strength.** The search stays on the boundary θ_max = δ, i.e. at full field strength.
- **Slice.** Tree links are held at the identity (A = 0 there).
- **Method.** Projected gradient descent, using the Hellmann–Feynman gradient with background maps included, plus backtracking.

| Start, δ | Floor at start (μ) | Floor at end | Shift from flat | μ at end | Weighted floor, D2 rate |
|---|---|---|---|---|---|
| random, 1/30 (30 steps) | 0.0327597 (+0.104) | 0.0326429 | −1.1×10⁻⁶ | −1.0×10⁻³ | 0.0324458 |
| smooth, 1/30 (30 + 14 steps) | 0.0329070 (+0.237) | **0.0326417** | **−2.3×10⁻⁶** | **−2.0×10⁻³** | 0.0324447 |
| random, 0.1 (30 steps) | 0.0336827 (+0.104) | 0.0326353 | −8.7×10⁻⁶ | −8.7×10⁻⁴ | 0.0324382 |
| flat | 0.0326440 | — | 0 | — | 0.0324469 |

**Scaling along the worst fields (`20-dia_scale.py`).** The floor is evaluated at exp(tA) for t = ¼ … 4.

| t | θ_max | worst-random field: shift (μ) | worst-smooth field: shift (μ) |
|---|---|---|---|
| ¼ | 0.0083 | −7.0×10⁻⁸ (−1.006×10⁻³) | −1.3×10⁻⁷ (−1.926×10⁻³) |
| ½ | 0.0167 | −2.8×10⁻⁷ (−1.006×10⁻³) | −5.3×10⁻⁷ (−1.926×10⁻³) |
| 1 | 0.0333 | −1.1×10⁻⁶ (−1.004×10⁻³) | −2.1×10⁻⁶ (−1.925×10⁻³) |
| 2 | 0.0667 | −4.4×10⁻⁶ (−0.998×10⁻³) | −8.5×10⁻⁶ (−1.918×10⁻³) |
| 4 | 0.1335 | −1.7×10⁻⁵ (−0.974×10⁻³) | −3.3×10⁻⁵ (−1.880×10⁻³) |

**Reading.**
- **Exactly quadratic.** The shift is μ·θ_max² with μ constant to about 3% over θ_max from 0.008 to 0.13.
- **Generic fields raise the floor.** A random field has μ ≈ +0.10. That is the diamagnetic behaviour review 17 saw.
- **Adversarial fields lower it, slightly.** Fields exist with μ < 0. The worst found is μ ≈ −2.0×10⁻³, so the exact diamagnetic inequality λ_min(H_ref(U)) ≥ λ_min(H₀) is **false**. The defect at θ_max = 1/30 is 2.3×10⁻⁶, i.e. 7×10⁻⁵ of the floor.
- **The searches had not fully converged**, so the true worst μ is somewhat more negative. For the floor to reach 1/105 at δ = 1/30, μ would have to be about −21: four orders of magnitude beyond anything seen.
- **The locality quantity behaves the same way.** The exact weighted floor at D2's rate ln(65/64) is 0.0324469 flat. At the adversarial fields it is 0.0324458 and 0.0324448 (θ_max = 1/30), and 0.0324382 (θ_max = 0.1).

## 5. What this means for uniform covariant locality

1. **The floor part is not the obstruction.** On this torus, for admissible backgrounds, λ_min(H_ref(U)) = λ_min(H₀) − O(10⁻³·δ²). The covariant floor needed for the locality criterion (about 1/105 with the flat envelope) leaves a slack of about 3.4× once the flat floor is certified near its true value.
2. **A diamagnetic theorem is the wrong target.** The exact inequality is false. The right statement is a second-order perturbation bound, H_ref(U) ⪰ H₀ − C·δ² on the bottom of the spectrum, with C small. The lemma in §3 supplies the vanishing first order. What remains:
   - **Relative first-order bound.** On the complement of the bottom eigenspace the first-order term does not vanish. A relative bound ⟨z, E₁z⟩ ≤ ε⟨z, H₀z⟩ + (c/ε)δ²‖z‖² gives λ_min ≥ (1 − ε)·m₀ − (c/ε)δ², which only works if c is moderate. The numbers here (|μ| ≈ 10⁻³) say the true second-order coefficient is tiny. A crude Cauchy–Schwarz constant c, built from transport deviations in a local tree gauge, may be far larger. The sharp route is degenerate second-order perturbation theory with the explicit flat resolvent, which is translation invariant and computable by Bloch symbols.
   - **Gauge.** Coarse links need not be near the identity on a large torus. The perturbation argument has to be localized (IMS or tent partition, each patch in its own block gauge), which H_ref's covariance permits (review 17 §4.4). The localization error is O(1/patch²) and has to fit inside the 0.023 slack.
3. **The certificate to ask for next is a sharp flat floor.** Certify λ_min(H₀(k)) ≥ m₀ for all k with m₀ near 0.03, against the true 0.0326440 at the corner. D2's 1/105 leaves no room for any background perturbation. The symbol is 240 × 240 with 33 coarse offsets. A useful decomposition: a neighbourhood of the corner (a second-order/convexity argument on one mode), plus a uniform gap elsewhere. The floor rises slowly away from the corner: 0.03314 one grid step (π/6) away on a 12⁴ grid, and 0.0370 at the next M = 2 character (0, π, π, π). The crude Lipschitz bound of the symbol is 51, so a brute-force grid is hopeless. An analytic expansion at the corner, or the least-action/LMI device of review 19 in one direction, is needed.

## 6. Limits

- M = 2 (6⁴ fine torus, 16 blocks). The infinite-volume flat floor equals the M = 2 value, but background fields on larger tori can be more varied.
- The searches are local descents from three starts, and were still improving slowly. μ_worst is a lower bound on the size of the worst defect, not a certified worst case.
- Only the floor was tested. The background dependence of the folded envelope R(U) was probed only through the exact weighted floor at D2's rate, which is the quantity the criterion bounds.

## 7. Reproduction

Scripts are stored in the project as `reviews/20-*.py`. They use the review 15/16 modules (`15-jaug.py`, `16-jcov.py`, `15-bgH.py` with `YM_MC=2`).

| Script | What it does |
|---|---|
| `20-dia_first.py` | flat bottom eigenspace from block symbols; first-order gradients of all bilinear entries |
| `20-dia_search.py` | adversarial descent of λ_min(H_ref) at θ_max = δ; weighted floor at D2's rate at the result |
| `20-dia_scale.py` | floor along t·A for the worst fields; second-order coefficient μ |
| `20-flat_bz.py` | infinite-volume flat floor over the Brillouin zone; Lipschitz bound of the symbol |
| `20-results.json` | all numbers above |
