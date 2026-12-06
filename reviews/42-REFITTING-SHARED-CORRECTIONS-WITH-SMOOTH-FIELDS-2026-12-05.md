# Review 42 — Refitting the shared corrections with smooth high-curvature fields: coverage is a training-range question

**Status:** AI research review (Claude, proof seat, December 5, 2026). Floating-point numerics. **Not a certificate.** This is follow-up (a) of review 41: can one correction set, shared by all weight patterns, cover both the D3-type minimizers and the smooth θ_max = 1/30 fields that review 41 found failing?

**Summary.**
- **Yes, at a single block, once the training includes the extreme smooth field.** A five-field refit puts all training fields at +9.6·10⁻⁵ to +9.8·10⁻⁵, at the margin 10⁻⁴. The five fields span coarse curvature 0.24 to 0.45. The never-fitted minimizer-class holdouts sit at +1.03·10⁻⁴.
- **Four fields first.** The fit starts from review 39's set and trains on block 0 of gopt_v4, the tiled field, smooth_s0 and smooth_s1 (tree gauge) at t = 11/10, m = 1/150 and margin 10⁻⁴. After 28 L-BFGS iterations all four are positive at +6.5·10⁻⁵ to +9.2·10⁻⁵. The smooth fields started at −1.07·10⁻³ and −5.98·10⁻⁴. Review 39's set could not be made to pass smooth_s0 at any m > 0.
- **Extrapolation from four fields is partial.** The Abelian-smooth field (coarse curvature 0.45, above the training maximum 0.40) improves sixfold, from −7.6·10⁻⁴ to −1.26·10⁻⁴, but stays negative. With the exchange rate Δm/24 it would pass at m ≤ 1/275.
- **Then five.** Adding abelsmooth_s0 to the training set and refitting from the four-field state for 33 iterations gives the result in the first bullet. The run stopped at its 2-hour limit; the objective fell from 2.9·10⁻⁷ to 6.2·10⁻¹¹.
- **Rough fields stay uncovered.** The staggered non-Abelian field improves from −1.73·10⁻³ to −6.21·10⁻⁴ in the four-field fit and does not move in the five-field fit.

## 1. Method

`42-block_fit.py` builds G_p = k̃ᵀk̃ for the six squares at one base block, with the transported torus pieces exactly as in `39-sq_torus_block.py`; the build reproduces review 39's block values to the printed digits. It then runs scipy L-BFGS-B on Σ‖(A_{p,σ} − μ)₋‖²_F over 30 pieces per training field. The gradient is projected so that Σ_{p,u} D_{p,u} = −m·I stays exact, which keeps the identity Σ pieces = Re(W H W⁻¹) − m G. Each evaluation diagonalizes 30 pieces of 2880 × 2880 per field. The table's values are the smallest eigenvalue over the 30 pieces, recomputed by `eval` from the saved corrections.

## 2. Results (block 0)

| field | role | coarse max | review 39's set | refit (4 fields, iter 28) | refit (5 fields, iter 33) |
|---|---|---|---|---|---|
| gopt_v4 | train | 0.243 | +5.92·10⁻⁵ | +7.43·10⁻⁵ | +9.83·10⁻⁵ |
| tiled | train | 0.237 | +6.46·10⁻⁵ | +9.17·10⁻⁵ | +9.77·10⁻⁵ |
| smooth_s0 | train | 0.353 | −1.07·10⁻³ | +6.46·10⁻⁵ | +9.79·10⁻⁵ |
| smooth_s1 | train | 0.397 | −5.98·10⁻⁴ | +7.61·10⁻⁵ | +9.65·10⁻⁵ |
| abelsmooth_s0 | holdout, then train | 0.448 | −7.64·10⁻⁴ | −1.26·10⁻⁴ | +9.79·10⁻⁵ |
| stag_nonabel | holdout (rough) | 0.067 | −1.73·10⁻³ | −6.21·10⁻⁴ | −6.21·10⁻⁴ |
| nl_covrand7 | holdout | 0.232 | — | +9.97·10⁻⁵ | +1.03·10⁻⁴ |
| np_Ustar (review 27) | holdout | 0.218 | — | +9.97·10⁻⁵ | +1.03·10⁻⁴ |
| flat | holdout | 0 | +9.36·10⁻⁵ | +9.97·10⁻⁵ | +1.03·10⁻⁴ |

The three minimizer-class holdouts agree to four digits in both refits, so their minimum sits in a piece that the background barely changes.

## 3. What this means

1. **Review 41's smooth-field failure is a coverage gap, not a structural wall.** At a single block, one shared set covers the minimizers and smooth fields across the whole sampled curvature range, at the full margin. The shared-correction rule is viable again for smooth backgrounds, provided the training spans the admissible range of coarse curvature.
2. **Training must reach the extreme points.** The four-field set extrapolated only partway to curvature 0.45; including that field fixed it within 33 iterations. A proof therefore needs either a training set that provably contains the extreme points of the admissible class, or a continuity lemma with explicit constants that reaches from the training fields to every admissible field. Review 41 measured the piece sensitivity at about 10⁻³ per field at θ = 1/30, against a margin of 10⁻⁴, so the second route needs the corrections to depend on the background, at least through the coarse curvature.
3. **Single block only.** A periodic field has 16 block classes, and every class of every training field has to be included before a torus-wide claim. That costs 16 times more per field.
4. **Rough fields remain outside.** The five-field set leaves stag_nonabel exactly where the four-field set left it. Whether the admissible class contains such fields is the question raised in review 41 §3.3.

## Sources

Reviews 39 and 41. Script: `42-block_fit.py` (build / fit / eval). Results: `42-results.json`.
