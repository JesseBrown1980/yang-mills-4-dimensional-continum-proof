# Review 34 — Where the locality rate is lost: signed versus envelope Combes–Thomas

**Status:** AI research review (Claude, December 3, 2026). Floating-point numerics plus one exact algebraic identity. **Not a certificate.** It follows the merged VOL14-D3N note (PR #157).

## 1. Why the rate matters

D3N shows that any relative floor H_aug ⪰ ρ·H_ref gives background-uniform weighted locality. The certified rate is small, though: at ρ = 2/5 it is t = 1 + 1/446, about 0.0022 per coarse step. The VOL14 multiscale gate D asks for uniform control of the background Hessian and covariance. A decay rate η per coarse step means correlations fall by a factor e only after about 1/η coarse blocks. At 0.0022 that is about 450 blocks, which is unlikely to be usable in a polymer or cluster expansion at b = 3.

For comparison, the true flat decay of H₀⁻¹ on Z is about 1.4 e-folds per coarse step (review 25). This review asks how much of the gap comes from the physics and how much from the bounding method.

## 2. The weighted floor itself (the quantity every Combes–Thomas certificate bounds)

For an ℓ¹ weight W = t^dist(·, y) with t = e^η, the weighted inverse satisfies ‖W H⁻¹ W⁻¹‖ ≤ 1/λ_min(Re(W H W⁻¹)) whenever that floor is positive. Here the floor is computed directly. Method: preconditioned LOBPCG on the M = 4 torus, centre block 0, Euclidean z-coordinates.

| η | flat H₀ | H_aug, tiled covariant-worst field (θ_max = 0.0333) |
|---|---:|---:|
| 0 | 0.03264 | 0.03241 |
| 0.05 | 0.03053 | 0.03030 |
| 0.10 | 0.02340 | 0.02310 |
| 0.15 | 0.00428 | — |
| 0.20 | −0.0300 | — |

LOBPCG Ritz values are upper estimates of the true floors; residuals are ≤ 10⁻⁵. **The background changes the weighted floor by about 1% at every rate tested.** The floor of H_aug falls by about 0.9·η² up to η = 0.1, as does the flat floor. Both cross zero near η ≈ 0.15.

**Flat directional Bloch test (exact symbol, infinite volume).** Take the weight e^{η s·x} with s ∈ {±1}⁴. The Hermitian part of W H₀ W⁻¹ has symbol S(θ) = Σ_a cosh(η s·a) H_a e^{ia·θ}. The 16 directions together give ℓ¹ decay.

Results at η = 0.1 on an 8⁴ grid, over the 8 direction classes (s and −s give the same symbol, since cosh is even):
- floors range from 0.0214 to 0.0303;
- the tree gauge breaks the hypercubic symmetry, so the classes differ;
- on a 12⁴ grid, s = (1,1,1,1) gives 0.0303 at η = 0.10, 0.0230 at 0.15 and 0.0123 at 0.18.

The best direction loses about 0.23·η² of floor and the worst about 1.1·η².

## 3. Where the rate goes

| layer | rate η per coarse step | what limits it |
|---|---:|---|
| true decay of H₀⁻¹ (review 25) | ≈ 1.4 | analyticity strip of the Bloch symbol |
| accretivity, signed, flat (ℓ¹ weight, §2) | ≈ 0.155 | the weighted floor reaches zero |
| accretivity, signed, background H_aug at the hardest field (§2) | ≈ 0.15 | floors within about 1% of flat for η ≤ 0.1 |
| D2, flat, cancellation-free envelope | 0.0155 = ln(65/64) | the defect 20.06·η² is compared with the floor 1/105 |
| D3N, background, envelope + ρ/(194κ²) | 0.0022 (ρ = 2/5) | the defect (115κ² + 2β)·η² is compared with the floor 0.0016 |

There are two separate losses between the accretivity limit and D3N:
- **The floor.** D3N uses ρ/(194κ²) ≈ 0.0016 at ρ = 2/5. The actual Euclidean floor of H_aug at the hardest field is 0.0324, about 20 times larger.
- **The defect coefficient.** D3N uses (115κ² + 2β)·η² ≈ 162·η², from cancellation-free envelopes. With signs kept, the measured floor falls by only about 0.9·η² under ℓ¹ weights, for both the flat operator and H_aug at the hardest field. That is about 180 times less. Even the flat envelope (20·η², D2) is about 22 times too large.

At a fixed margin, the rate scales like √(floor/coefficient). The two losses therefore compound to √(20 × 180) ≈ 60 in η. That matches the observed factor of about 70 between D3N's rate (0.0022) and the accretivity limit (≈ 0.15).

## 4. An exact identity, and why it does not help with absolute values

For H = KᵀK (here K = d_U T_U P, so H_ref(U) = KᵀK on Z), take any weights W on Z and W′ on plaquettes. Put P = W′KW⁻¹ and Q = W′⁻¹KW. Then W H W⁻¹ = QᵀP, and

  Re(W H W⁻¹) = K_cᵀK_c − K_sᵀK_s,

where K_c and K_s weight each entry K_{pX} by cosh and by sinh of (d̄(p) − d(X))·ln t. The proof is the polarization identity QᵀP + PᵀQ = ½[(P + Q)ᵀ(P + Q) − (P − Q)ᵀ(P − Q)]. The correction is second order and sits entirely in K_s, which sees only plaquettes whose blocks lie at different distances from y.

It is natural to hope that K_s, which carries only inter-block entries, is much smaller than the full Hessian envelope. **It is not, once absolute values are taken.** On D3L's own stencil, with the base assignment d̄(p) = d(block of p), the cancellation-free bound is ‖|K_s|‖² ≤ 115.8·η² (pre-cancellation) and 20.55·η² (flat). These essentially equal D3N's Φ = 114.7 and 20.06. The inter-block part of K is not small: its fold norm squared is 52 (pre-cancellation), against 77 for the intra-block part. So the whole gap is sign cancellation. A better certified rate needs a test that keeps signs.

## 5. A certificate route that keeps signs

1. **Flat, signed, exact.** Certify S_{η,s}(θ) ⪰ m₀ for all θ, for one moderate η (for example η = 1/10), in the 16 directions. Floating-point margins are m₀ ≈ 0.021–0.030 at η = 0.1. Since H₀ = K₀ᵀK₀, the symbol factors as K_c(θ)*K_c(θ) − sinh²η·J_s(θ)*J_s(θ), with J_s = Σ_b sgn(s·b) K_b e^{ib·θ}. Two possibilities:
   - per-θ positivity on a grid with exact rational points on the circle, plus a second-order (Hessian-of-symbol) interpolation bound near the minimum. For s = (1,1,1,1) and η ≤ 0.1 the minimum sits at the corner θ = π; at larger η it moves off the corner;
   - a per-θ relative bound J_s*J_s ⪯ j²·K₀*K₀.

   A plain Lipschitz grid is infeasible (spacing of about 5·10⁻⁴ over a 4-torus). The curvature bound is the work.
2. **Background, in K-space.** K_U = K₀ + δK with |δK| ≤ c·δ·|K|_pre entrywise, where c is a path-area constant of the kind D3M computes. Each envelope term then carries a factor (cδ) or (cδ)². At δ = 1/30 with D3M-size areas, cδ ≈ 0.5. That is not small enough on its own, so the background step probably needs either sharper area constants or a local-gauge localization.
3. **Sharp floor.** Two pieces:
   - A near-sharp covariant floor for H_ref (review 20: the flat floor 0.0326 up to O(10⁻³·δ²)) instead of 1/(194κ²) ≈ 0.0041 gains about 8 in floor, so about 2.8 in η, even without signs.
   - The relative-floor step costs a further factor ρ. The measured Euclidean floor of H_aug (0.0324, essentially flat) shows that this factor is also a bounding loss. A direct Euclidean floor for H_aug, if certifiable, would recover it.

## 6. Recommendation

- D3N's certified statement stands. Its rate is weak because of the method.
- Before investing in further D3 certificates, the multiscale design should fix the decay rate it needs per b = 3 step. If it needs η of order 0.1 or more, the signed flat certificate (§5.1) and a sharper floor (§5.3) are the next proof-seat items. If a rate of order 10⁻³ is acceptable, for example with super-blocks of about 3⁶, the D3 relative floor at ρ = 2/5 is the only remaining D3 input.
- β and the D3 relative floor itself remain OPEN, as recorded in D3N.

## Sources

D3N note (PR #157), D3L and D3M notes, D2 note, reviews 20, 25 and 32. Scripts in this archive: `34-weighted_floor.py`, `34-signed_ct.py`, `34-signed_ct2.py`, `34-gram_env.py`.
