# Review 41 — Adversarial test of review 39's corrections: they do not cover the small-field class

**Status:** AI research review (Claude, proof seat, December 5, 2026). Floating-point numerics. **Not a certificate.** This is the falsification test (track B, step 1) that the second cloud seat asked for before any uniformity lemma is attempted. It records a negative result so that no seat builds on review 39's correction set as if it were uniform.

**Summary.**
- Review 39's correction set (t = 11/10, m = 1/150, one diagonal set shared by all five weight patterns) was tested on eight new fields at single blocks. The fields cover five families: random, smooth, Abelian-smooth, staggered Abelian and staggered non-Abelian. Each was scaled so that its largest fine plaquette angle is exactly 1/30, the D3 tolerance. **All eight fail in the tree gauge of the fluctuation chart.** The smallest square-piece eigenvalue ranges from −2.9·10⁻⁷ to −1.73·10⁻³. Lowering m cannot absorb this: −10⁻³ would need Δm ≈ 0.024, more than m itself.
- **The physics does not change.** H_ref's true weighted floor on the M = 4 torus stays at the flat value at the smooth, staggered and random fields (preconditioned LOBPCG): 0.0326–0.0330 at t = 1 and 0.0243–0.0247 at t = 11/10. So the failure is in the certificate's structure.
- **Two failure modes.** Coarse curvature is measured with VOL14's covariant blocking map, so it is gauge invariant.
  - *Smooth fields beyond the training curvature.* The fields used to fit review 39 are constrained minimizers with coarse plaquette angles up to 0.22–0.24. The smooth θ = 1/30 fields reach 0.35–0.45 and fail. The same smooth field scaled to θ = 1/60 (coarse 0.18) and 1/120 (0.09) passes, at +7.8·10⁻⁵ and +9.2·10⁻⁵ against flat +9.4·10⁻⁵. Between 1/60 and 1/30 the drop jumps by a factor of about 70, so this is a threshold rather than a smooth drift.
  - *Rough fields.* Staggered fields (coarse curvature 0.067) and random fields (0.022) fail even though their coarse curvature is small. They are rough at the lattice scale and are not constrained minimizers. This mode may lie outside the admissible class.
- **The gauge representative matters for the split.** The pieces are covariant only under block-constant (residual) gauge transformations, while H_ref itself is covariant under all of them. The same eight fields in their generated gauge give different results: the random fields pass there and fail in tree gauge, and the smooth fields fail by more there.
- **Consequence.** "Passes every test field" (review 39) holds only within its training family of D3-type minimizers with coarse curvature ≲ 0.24. A uniformity lemma stated in the fine curvature alone is not available for this correction set. The coarse curvature must enter the hypothesis, and the corrections must cover the full coarse-curvature range of the admissible class.

## 1. Setup

Review 39's script `39-sq_torus_block.py` builds the six squares at one base block of any M = 4 field. Each square's corner blocks are transported by their own crossing means, and the script forms all 30 torus pieces A_{p,σ} = C_σ ∘ (k̃ᵀk̃) + blockdiag(I₃ ⊗ D_{p,u}) (6 planes × 5 patterns, 2880 × 2880). The corrections are review 39's joint fit after chunk 3 (`torus_joint_m150_after_c3.npz`: m = 1/150, t = 1.1, margin 10⁻⁴). A piece passes if λ_min ≥ 0. Review 39's single-block value at the flat field is +9.357·10⁻⁵, and at its training fields between +2.45·10⁻⁵ and +6.45·10⁻⁵.

Fields (M = 4, L_f = 12). Each is scaled by bisection on its amplitude ε until max fine plaquette angle = 1/30:
- **random_s0, random_s1:** i.i.d. exp(ε·unit vector) per link (ε ≈ 0.0084);
- **smooth_s0, smooth_s1:** three colour components per direction, each a sine of a random lattice wavevector with |k_i| ≤ 1 (ε ≈ 0.034);
- **abelsmooth_s0:** the same with colour 0 only (ε ≈ 0.032);
- **stag_abel:** direction 0, colour i, alternating along axis 1 (ε = 1/60);
- **stag_abel2:** stag_abel plus direction 2, colour i, along axis 3;
- **stag_nonabel:** D3G's non-Abelian pilot pattern at the fine scale (direction 0 colour i along axis 1, direction 2 colour j along axis 1, direction 3 colour k along axis 0).

The tree-gauge representative is bgH's `canonical_gauge`: block-tree links set to 1, plus a coarse axial residual gauge that the pieces do not see. This is the gauge in which the D3 minimizers, and hence review 39's training fields, are stored.

## 2. Results (block 0, 30 pieces, review 39's set)

| field | coarse plaquette max | in-block angle median / max (tree gauge) | λ_min, generated gauge | λ_min, tree gauge |
|---|---|---|---|---|
| random_s0 | 0.022 | 0.034 / 0.116 | +9.33·10⁻⁵ | −2.9·10⁻⁷ |
| random_s1 | 0.023 | 0.034 / 0.117 | +9.33·10⁻⁵ | −3.15·10⁻⁴ |
| smooth_s0 | 0.353 | 0.032 / 0.137 | −2.41·10⁻³ | −1.07·10⁻³ |
| smooth_s1 | 0.397 | 0.033 / 0.137 | −2.00·10⁻³ | −5.98·10⁻⁴ |
| abelsmooth_s0 | 0.448 | 0.026 / 0.153 | −1.79·10⁻³ | −7.64·10⁻⁴ |
| stag_abel | 0.067 | 0 / 0.067 | −9.85·10⁻⁵ | −1.53·10⁻³ |
| stag_abel2 | 0.067 | 0.067 / 0.067 | −9.68·10⁻⁴ | −1.52·10⁻³ |
| stag_nonabel | 0.067 | 0.067 / 0.095 | −9.58·10⁻⁴ | −1.73·10⁻³ |
| *training and test fields of review 39 (tree gauge)* | 0.218–0.243 | 0.015–0.022 / 0.056–0.064 | — | +2.45·10⁻⁵ … +9.3·10⁻⁵ |

The coarse plaquette angle is 2·arccos|Re tr P/2| of the plaquette of VOL14's blocked links B(U) (bgH `vol14c_map`). It is gauge invariant: smooth_s0 gives the same value in both gauges. The in-block angle is the angle of the internal non-tree links in tree gauge. The training rows cover gopt_v4, the tiled field, nl_covrand7 and the non-periodic review-27 field.

**Amplitude scaling** (smooth_s0, tree gauge):

| θ_max | coarse max | in-block median / max | λ_min |
|---|---|---|---|
| 1/120 | 0.088 | 0.008 / 0.034 | +9.19·10⁻⁵ |
| 1/60 | 0.176 | 0.016 / 0.068 | +7.76·10⁻⁵ |
| 1/30 | 0.353 | 0.032 / 0.137 | −1.07·10⁻³ |

From flat, the drop is 1.7·10⁻⁶ at 1/120 and 1.6·10⁻⁵ at 1/60, then 1.16·10⁻³ at 1/30. A low mode the fit never saw crosses zero between coarse curvature 0.18 and 0.35.

**True floors.** Preconditioned LOBPCG of Re(W H_ref W⁻¹) on the full torus (review 34's method, W = t^dist from block 0):

| field | t = 1 | t = 11/10 |
|---|---|---|
| smooth_s0 | 0.03301 | 0.02468 |
| stag_abel2 | 0.03264 | 0.02434 |
| random_s0 | 0.03289 | 0.02458 |
| flat (D2S's true value) | 0.03264 | — |

The floors were computed in the generated gauge. The tree-gauge smooth_s0 gives 0.03302 and 0.02470, the same within LOBPCG's tolerance (residual ≤ 7·10⁻⁵), as covariance requires. The certificate's margin is lost while the operator is unchanged.

## 3. What this means for the background-locality programme

1. **Review 39's statement needs its scope.** The fitted set is positive on D3-type minimizers whose coarse curvature is ≲ 0.24 and whose in-block connections are smooth. It is not positive on the small-field class {θ_max ≤ 1/30}. Nothing in review 39's numbers is wrong; the test fields were too alike.
2. **A fine-curvature-only uniformity lemma is ruled out for this set.** At θ_max = 1/30 the pieces move by about 10⁻³, against a flat margin of about 10⁻⁴, and m can buy at most m/24 ≈ 2.8·10⁻⁴. Any lemma must include the coarse curvature, and the in-block smoothness if rough fields are admissible.
3. **Which fields are admissible decides the rough-field mode.** Constrained minimizers are smooth inside blocks. Rough fields like the staggered and random ones do not occur as D3 backgrounds unless the class is larger than the minimizers. Smooth long-wavelength fields are close to minimizers for their own coarse data, so the smooth-field mode is very likely relevant. A minimizer with uniform coarse curvature near 0.4 and θ_max ≤ 1/30 should exist and should behave like smooth_s0.
4. **Remedies, in order of cost.**
   - (a) Refit with smooth high-curvature fields in the training set. This tests whether one shared set can cover coarse curvature up to the class maximum.
   - (b) Corrections that depend on the local coarse curvature (a background-adapted rule, reviews 37–38): D = D₀ + D₁(F_coarse).
   - (c) Choose the gauge representative per block, to minimize the in-block connection, as part of the certificate. The pieces depend on it, and any representative is allowed.

## 4. Next steps

- Refit test (a) on single blocks: training on gopt_v4, the tiled field, smooth_s0 and smooth_s1 in tree gauge at m = 1/150, then evaluate on abelsmooth and the scaled family. If a shared set exists, edge freedom (review 39's step 3) becomes worth pursuing. If not, the rule needs explicit background dependence.
- An adversarial search restricted to constrained minimizers, using coarse data with near-maximal uniform curvature. This needs the M = 4 constrained-minimizer solver used for the training fields.
- The edge-correction fit at m = 1/120 on the two training fields is paused. Without (a), its result would carry the same scope limitation.

## Sources

Reviews 34, 35, 38 and 39; the D3G pilot field pattern. New scripts in this archive:
- `41-gen_fields.py`: the eight sweep fields at θ_max = 1/30;
- `41-wfloor_field.py`: review 34's weighted floor for a field file;
- `41-coarse_curv_cov.py`: gauge-invariant coarse curvature from VOL14's blocked links, and the in-block link angles.

A first attempt measured coarse curvature from crossing-link means. That proxy is not gauge covariant, and its numbers are not used.

`39-sq_torus_block.py` is used unchanged. Results: `41-results.json`.
