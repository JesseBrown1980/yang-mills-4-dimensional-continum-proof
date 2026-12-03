# VOL14-D3N — relative-floor transfer: which D3 constant the locality argument needs

**Status:** AI-authored derivation (Claude, proof seat, December 3) with an exact integer checker. Local replay PASS, and the plain run and the `-O` run are byte-identical. Hosted replay is by this PR's workflow. Independent mathematical review is pending.

**Conditional on three inputs:**
- the D3 relative floor H_aug ⪰ ρ·H_ref with some explicit ρ > 0, uniformly over admissible backgrounds (OPEN);
- D3M's face factor κ ≤ 2592/2303 on the angle ≤ 1/30 domain (merged, AI review 22, human review pending);
- a bound β on the non-reference part B = H_aug − H_ref (OPEN; floating-point evidence in §5).

There is no physical mass gap and no continuum statement.

## 1. The question

Reviews 23–32 aimed at H_aug ⪰ ½·H_ref. The constant ½ comes from D3F's instruction to "perform threshold inertia tests at c=1/2". No downstream note derives it. Review 32 found that the localized certificate route reaches about 0.47–0.53 at the hardest known field: marginal at ½, with a margin of 0.07–0.13 at 0.4. It asked which constant the downstream argument needs.

The downstream use of the relative floor is D2/D3L-style weighted locality of the background Hessian H_aug(U). This note derives what that argument needs from ρ.

## 2. Statement

Fix a background U in the D1 tree-gauge slice, every relevant fine plaquette angle at most 1/30, on a periodic torus compatible with b = 3. Write B = H_aug(U) − H_ref(U) on Z, and use Euclidean z-coordinates (the coordinates of D3L's floor). Assume:
- **(A)** H_aug(U) ⪰ ρ·H_ref(U) for some ρ > 0;
- **(B)** max_X Σ_{Y≠X} ‖B_XY‖ ≤ β, with B_XY the 720 × 720 coarse blocks of B.

Then for every t > 1, every centre block y, W = t^dist(·,y) and every z ∈ Z,

  Re⟨z, W H_aug(U) W⁻¹ z⟩ ≥ [ρ/(194κ²) − (115·κ² + 2β)(t − 1)²]·‖z‖²,  κ = 2592/2303.

When the bracket is positive, ‖W H_aug(U)⁻¹ W⁻¹‖ is at most its reciprocal. That is covariance decay at rate ln t per coarse step, uniform in the background.

**Proof.**
1. *Floor.* By (A) and D3L §2, H_aug ⪰ ρ·H_ref ⪰ ρ/(194κ²). A relative floor is a statement about quadratic forms, so it holds in every coordinate system. In particular it survives the whitening used in reviews 26–32.
2. *Split.* Re(W H_aug W⁻¹) − H_aug = [Re(W H_ref W⁻¹) − H_ref] + [Re(W B W⁻¹) − B].
3. *Reference part.* By D3L the first bracket is ⪰ −κ²·F_pre(t), and by §3 F_pre(t) ≤ 115·(t − 1)² for every t > 1.
4. *Non-reference part.* Every reduced offset of H_aug and of H_ref has l¹ length at most 2 (D3F: a plaquette sees four coarse blocks, a coarse-mean constraint sees its two endpoint blocks). B is symmetric, so Re(W B W⁻¹)_XY = cosh(Δ_XY·ln t)·B_XY with Δ_XY = dist(X,y) − dist(Y,y). The triangle inequality gives |Δ_XY| ≤ dist(X,Y) ≤ 2, so the off-diagonal factor is at most cosh(2 ln t) − 1 = (t² − 1)²/(2t²) ≤ 2(t − 1)². Diagonal blocks have Δ = 0. The block Schur test gives ‖Re(W B W⁻¹) − B‖ ≤ 2β(t − 1)².
5. Combine 1–4. ∎

## 3. A t-uniform pre-cancellation envelope (integer)

D2's folded test weights length-one absolute folds by (p − q)²pq and length-two folds by (p² − q²)², over 2p²q²D², at t = p/q. These weights equal (t − 1)²/(2t) and (t² − 1)²/(2t²), which are below (t − 1)²/2 and 2(t − 1)² for every t > 1. So at every rate the folded majorant is dominated entrywise by (t − 1)²·(M₁ + 4M₂)/(2D²), where M₁ and M₂ are the length-one and length-two absolute folds of D3L's pre-cancellation Hessian.

`tests/ym4_vol14d3n_relative_floor_transfer.py` imports D3L's integer stencil unchanged and verifies:

| Check | Result |
|---|---|
| D3L envelope reproduced | 33 offsets, 1077036 entries, F_pre(257/256) ≤ 9/5000 |
| (M₁ + 4M₂)w ≤ 2·115·D²·w, positive integer weight (40 power steps) | **F_pre(t) ≤ 115·(t − 1)² for every t > 1** |
| Collatz–Wielandt, same weight on the 244 nonzero rows | majorant Perron root ≥ 114 |
| flat D2 stencil, same test | F_flat(t) ≤ 21·(t − 1)², Perron root in [20, 21] |
| uniform bound at D3L's rates | 115/200² = 23/8000 ≤ 29/10000 and 115/256² ≤ 9/5000 |

The Collatz–Wielandt line shows that this majorant cannot certify a constant below 114. It is not a lower bound on the true defect. Floating-point Perron roots are 114.734 (pre-cancellation) and 20.063 (flat).

## 4. What the transfer says about ρ

**D3L's rates do not work at ρ ≤ ½.** With D3M's certified κ, the floor at t = 257/256 is positive only when ρ > 194κ⁴·9/5000 ≈ 0.560, even at β = 0. At t = 201/200 the threshold is ≈ 0.903. The checker verifies exactly that ρ = ½ and ρ = 2/5 give no floor at either rate, and that ρ = 1 does. So pairing the c = ½ target with the existing rates would not have closed locality. A slower rate is needed whatever constant D3 reaches.

**Any ρ > 0 gives a slower rate.** Choose t = 1 + 1/N with half the floor kept as margin:

  N² ≥ 388κ²(115·κ² + 2β)/ρ.

Then the weighted floor is at least ρ/(388κ²) ≈ ρ/491. The rate ln t ≈ 1/N scales like √ρ. The checker finds the least N exactly, with β budget 8 (§5):

| ρ | least N | rate ln(1 + 1/N) | weighted inverse ≤ |
|---|---:|---:|---:|
| 1 | 282 | 0.00354 | 492 |
| ½ | 399 | 0.00250 | 982 |
| **2/5** | **446** | **0.00224** | **1228** |
| ⅓ | 489 | 0.00204 | 1470 |
| ¼ | 564 | 0.00177 | 1965 |

Every row clears D3M's reporting threshold, floor ≥ 1/3000. For comparison:
- the original VOL14 Chebyshev rate is ln(256/255)/4 ≈ 0.00098 per step;
- D2's flat rate is ln(65/64) ≈ 0.0155.

At ρ = 2/5 the rate is 2.3 times the original VOL14 rate. Going from ½ to 2/5 costs a factor √(4/5) ≈ 0.89 in the rate and 5/4 in the inverse bound.

**Conclusion.** The constant ½ is not required. The D3 obligation can be restated as an explicit uniform ρ > 0. **ρ = 2/5** is a natural target: it matches the localized route's measured margin (0.07–0.13 over every formulation in review 32), and it costs only constants downstream. It does not change the structure of the argument.

## 5. The non-reference bound β (OPEN)

Floating-point evidence (scratch numerics, not a certificate):
- **Method.** For each source block X, eight Gaussian probes g supported on X give unbiased estimates of ‖B_YX‖_F² for every Y at once. Frobenius norms dominate the spectral norms that (B) needs.
- **Tiled covariant-worst field, M = 4 (θ_max = 0.03328), all 16 period-2 classes.** Σ_{Y≠X} ‖B_YX‖_F lies in 5.48–5.96. H_ref's own off-diagonal Frobenius sum is 247–258, so B is at most 2.4% of H_ref, the O(θ) size expected at θ ≤ 1/30. The multipliers themselves are not small (max |λ| ≈ 1.6). A bound of the form |λ|·‖∂²(constraint)‖ may therefore be far too crude, and a certified β will likely need the structure of the multiplier term.
- **Non-periodic field (review 27), M = 4 (θ_max = 0.03333), eight sampled blocks.** Σ_{Y≠X} ‖B_YX‖_F lies in 4.48–4.83, at most 1.9% of H_ref.

The table uses the budget β ≤ 8. Its effect is modest: 2β = 16 against 115·κ² ≈ 145.7.

A certified β needs two pieces:
1. the Wilson curvature terms (the sin θ_p commutator part and the 1 − cos θ_p part), bounded on D3L's pre-cancellation stencil with the κ factors;
2. a bound on the multipliers |λ_f| at admissible backgrounds, together with the constraint second derivatives.

Both are envelope-type statements in the D3L/D3M style.

## 6. Consequence for the localized certificate (review 32)

The four local lemmas give H_aug′ ⪰ [f − g(1 + ε) − e₃]·H_ref′, where the four symbols are:
- f, the patch floor;
- g, the window gluing term;
- ε, the window-weighting correction;
- e₃, the long-range remainder.

At the hardest known field review 32 measured f ≈ 0.78, g ≈ 0.173, ε ≈ 0.31 and e₃ ≈ 0.027–0.06. Over its formulations the bound is about 0.47–0.53. Against ρ = 2/5, a certificate can pay for outward rounding and the uniform-background step out of a margin of 0.07–0.13.

A sample budget whose exact sum is 2/5 is f ≥ 3/4, g ≤ 1/5, ε ≤ 1/3 and e₃ ≤ 1/12: 3/4 − (1/5)(4/3) − 1/12 = 2/5. Each measured value sits inside its component by at least 0.02.

## 7. Still OPEN

- the uniform D3 relative floor at any explicit ρ over all admissible backgrounds;
- the β certificate (§5);
- the multiscale use of a rate of order 1/N per coarse step (already flagged by D3L for its slower rates);
- human review, and all continuum gates.

[Integer checker](../../tests/ym4_vol14d3n_relative_floor_transfer.py) · [frozen receipt](YM4-VOL14D3N-RELATIVE-FLOOR-TRANSFER-20261203.hbp) · [expectations](EXPECTED-YM4-VOL14D3N-RELATIVE-FLOOR-TRANSFER-20261203.hbp) · [D3L note](NOTE-YM4-VOL14D3L-COVARIANT-LOCALITY-20261129.md) · [D3M note](NOTE-YM4-VOL14D3M-FACE-FACTOR-20261129.md) · [D3F note](NOTE-YM4-VOL14D3F-RATIONAL-SHADOW-GLUING-20261126.md) · [review 32](../../reviews/32-CERTIFICATE-BRIEF-LOCALIZED-RELATIVE-FLOOR-2026-12-02.md).
