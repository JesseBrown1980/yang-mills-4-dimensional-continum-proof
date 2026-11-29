# Covariant reference: locality evidence, certificate targets, and how the Matrix Laws tools apply

**Provenance:** written by Claude (AI) on 29 Nov 2026, as the follow-up to review 16. This is AI verification, not human review. Floating-point numerics are exploratory; **none is a certificate.**

**Scope.** Review 16 proposed restating D3 as H_aug(U) ≥ c·H_ref(U), with H_ref(U) = (T_U P)ᵀ d_Uᵀ d_U (T_U P). It listed three follow-ups: locality of H_ref, certificates for H_aug − c·H_ref, and a wider search. On the user's instruction, the period-4 adversarial search on the 4⁴ torus is **ruled out as too costly**. Instead, the tools in The-matrix-law-essentials (`e7c2218`) guide the certificate plan (§4). This review covers the other two items.

## 1. Summary

1. **Locality evidence (D2 analogue).** The weighted floor of H_ref, the exact lowest eigenvalue of the Hermitian part of W H_ref W⁻¹, was measured at the flat background and at the three hardest fields, for ρ from 0 to 0.25 per coarse step.
   - At every rate it is **at least the flat value**: 0.03256–0.03287 at D2's rate ln(65/64), against flat 0.03245 and D2's certified 1/220.
   - The accretivity ceiling stays between 0.15 and 0.25, as for the flat operator.
   - This is what a diamagnetic (Kato–Simon) inequality would predict, and it suggests a proof route for background-uniform locality (§2).
2. **Certificate targets at the D3F rational fixtures.**

   | D3F fixture (M = 2) | neutral covariant floor | charged covariant floor | charged flat-H₀ floor (D3F/D3G) |
   |---|---|---|---|
   | δ = 1/30, θ_max = 0.033317 | 0.998996 | **0.884637** (doubly degenerate) | 0.611646 |
   | δ = 1/36, θ_max = 0.027765 | 0.999303 | **0.902866** (doubly degenerate) | 0.662992 |

   - Leakage between the neutral and charged sectors is exactly 0 for both operators.
   - The charged covariant drop is linear in θ (0.1154 and 0.0971, an effective constant of about 3.5).
   - An integer certificate of H_aug − ½·H_ref on the charged sectors would have a margin of about 0.38.
3. **The neutral sector needs no new computation.** At an Abelian background d_U a = d a for neutral a, so H_aug − c·H_ref ≥ (cos θ_max − c − ‖M‖)·H_ref on that sector, with D3G-A's existing integer bounds (§3). That gives a neutral covariant floor of at least 1799/1800 − 1/30 ≈ 0.966, without D3G-A's E bound or its (1 + 12‖E‖)² factor.
4. **Matrix Laws tools that carry over directly** (§4):
   - D3F's symmetry-sector reduction;
   - frozen-trial replay for the affine pencil H_aug − c·H_ref;
   - a Schur bound U − G/γ ≤ S ≤ U for the charged sectors;
   - compensated gluing, now with free gauge choice per patch.

## 2. Locality evidence: weighted accretivity of H_ref

D2 proved, for the flat constrained Hessian, Re⟨z, W H₀ W⁻¹ z⟩ ≥ (1/220)‖z‖² with block weight W = (65/64)^d(b, b₀). The covariant statement needed for D3 is the same bound for H_ref(U), uniform over admissible backgrounds.

Measured below: the exact lowest eigenvalue of the Hermitian part ½(W H_ref W⁻¹ + W⁻¹ H_ref W) on Z, on M = 2, with W = e^(ρ·d(b, b₀)) and d the coarse ℓ¹ torus distance. Two centres were used: block 0, and the block holding the largest plaquette angle. The table shows the smaller value.

| ρ (per coarse step) | flat (U = 1) | D3G three colours | review 15 step 4 (flat floor 0.260) | covariant-worst candidate (review 16) |
|---|---|---|---|---|
| 0 (λ_min of H_ref) | 0.032644 | 0.033065 | 0.032902 | 0.032758 |
| ln(65/64) = 0.0155 (D2's rate) | 0.032447 | 0.032866 | 0.032704 | 0.032561 |
| 0.05 | 0.030568 | 0.030973 | 0.030822 | 0.030679 |
| 0.10 | 0.023950 | 0.024248 | 0.024188 | 0.024041 |
| 0.15 | 0.006022 | 0.006280 | 0.006229 | 0.006114 |
| 0.25 | −0.078943 | −0.078754 | −0.078778 | −0.078878 |

**Reading.**
- At every rate and for every field, including the two hardest fields found so far, the weighted floor of H_ref is **at least the flat value**: 0.3–1.3% higher at ρ ≤ 0.10, up to 4% higher at ρ = 0.15, and slightly less negative at ρ = 0.25.
- The exact-accretivity ceiling stays between ρ = 0.15 and 0.25, as for the flat operator (review 08: about 0.15).
- At D2's rate the measured covariant floor is about 0.0326 at every field, seven times D2's certified 1/220. So D2's slack is preserved over these backgrounds.
- Numerically, the locality of H_ref is background independent on this sample.

**Suggested proof route.** That the covariant floor never falls below the flat one is what a *diamagnetic inequality* predicts. For covariant Laplacians with unitary parallel transport, Kato–Simon semigroup domination gives |e^(−tΔ_U)f| ≤ e^(−tΔ₀)|f| pointwise. On the lattice, the random-walk (path-sum) expansion of the covariant Green's function is a sum of products of unitary matrices bounded by the flat path counts. That yields background-uniform decay with the flat rate.
- d_Uᵀd_U on 1-forms, restricted to Z through T_U P, is not literally of that "positive diagonal minus unitary hopping" form. A gauge-fixed covariant Hodge operator, or a domination argument on Z, would be needed.
- This is where Bałaban-style covariant random walks come in, and it looks like the most promising route to "D2 for H_ref".

Caveat: M = 2 is the smallest torus. Weighted accretivity is a local property (D2's argument uses only coarse offsets of ℓ¹ length ≤ 2), so the comparison with the flat values is meaningful. Decay rates themselves would need larger tori.

## 3. Neutral sector: an exact covariant bound

At an Abelian background with neutral variation a = T_U z and f = d a:
- **Covariant curl.** Ad acts trivially on the i direction, so (d_U a)_p = f_p and H_ref(z) = ‖f‖².
- **Augmented form.** D3G-A's signed-curl identity gives H_aug(z) = Σ_p cos θ_p f_p² + M(f), with M the multiplier form Σ_e [Σ_i w_i b_i (r_i f)² − 2(A_e f)(F_e f)].
- **Bound.**

  H_aug − c·H_ref = Σ_p (cos θ_p − c) f_p² + M(f) ≥ (cos θ_max − c − ‖M‖)·H_ref.

With D3G-A's pinned bounds cos θ_max ≥ 1799/1800 and ‖M‖ ≤ 1/30, the neutral covariant floor is at least 1799/1800 − 1/30 = 0.9661 > 1/2. Compared with the flat-H₀ version, the ‖E‖ ≤ 1/1000 step, the ‖dR‖ ≤ 12 step and the (247/250)² factor drop out. The measured value is 0.99900.

At this fixture the neutral covariant and flat floors agree to 12 digits. So here the neutral constraint map at U coincides with the flat one, and D3G-A's E is in fact negligible.

## 4. Certificates for H_aug − c·H_ref, guided by the Matrix Laws tools

1. **Symmetry sectors.** The Matrix Laws rule is to use a Fourier or sector reduction only after a proved commutation (`docs/YM_SYMMETRY_ARGUMENT.md`). H_ref is built from the same translation-covariant pieces as H_aug: the covariant curl, T_U, P, R_U. At D3F's periodic Abelian background it commutes with translations and with the residual U(1) exactly as H_aug does, and the measured leakage is 0. **D3F's 200-sector reduction** (72 neutral, 128 charged, dimension 480) therefore applies to H_aug − c·H_ref without change. The commutation proof is D3F's, with d replaced by d_U.
2. **Frozen-trial replay in c** (`docs/LAW-FROZEN-TRIAL-PARAMETER-REPLAY-20261114.md`). A(c) = H_aug − c·H_ref is an affine pencil, the generalized form of the law's A(z) = QHQ − zI. For a fixed trial map Y on a sector:
   - the residual R(c) = R₀ − δ·H_ref Y is affine in δ = c − c₀;
   - the Schur upper U(c) = U₀ − δ·YᵀH_ref Y is affine;
   - the residual Gram G(c) = G₀ − δJ + δ²·(H_ref Y)ᵀ(H_ref Y) is quadratic.

   One exact computation of the Grams at c₀ therefore certifies a whole range of c, which is useful for locating the best certifiable constant per sector.
3. **Schur bound.** With a whole-sector floor A(c) ⪰ γ(c)·I, the law's U(c) − G(c)/γ(c) ⪯ S(c) ⪯ U(c) bounds the Schur complement onto a small trial space from both sides. For the charged sectors, H_ref's own floor (λ_min between 0.0328 and 0.0331 at the fields in §2, never below the flat 0.0326) supplies γ, with a margin of about 0.38 to spend.
4. **Gluing.** D3F's tent-compensated identity ⟨z, Az⟩ = N⁻¹ Σ_c ⟨wz, A♯wz⟩ is linear in A, so it applies to A = H_aug − c·H_ref. Both operators are gauge covariant, so each patch may be put in its own tree or Landau gauge before its local certificate is computed. Review 15's gauge-mismatch obstruction does not arise.

## 5. Limits

- All numbers are on M = 2. The D3F charged flat floor on M = 2 equals the 4⁴ value to 9 digits (0.6116457375 against 0.6116457384), so the lowest D3F mode is period-2. The covariant floor on 4⁴ was not computed, because the JAX operator's memory grows 16-fold.
- The period-4 search is not done, by decision. Worst-case statements are limited to period-2 coarse data.
- The locality figures are spectral facts about the exact Hermitian part at a few fields, not certified envelopes; D2-style certification for H_ref uniformly in U remains open.

## 6. Reproduction

Scripts are stored in the project as `reviews/17-*.py`. They use the review 15/16 modules (`15-jaug.py`, `16-jcov.py`, `15-bgH.py` with `YM_MC=2`).

| Script | What it does |
|---|---|
| `17-cov_local.py` | weighted accretivity of H_ref at the flat and hardest fields |
| `17-cov_targets.py` | sector-resolved covariant and flat floors at the D3F fixtures |
| `17-results.json` | all numbers above |
