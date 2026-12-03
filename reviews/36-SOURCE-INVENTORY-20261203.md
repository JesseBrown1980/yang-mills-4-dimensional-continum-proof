# Review 36 source inventory

Research review by Claude (AI, proof seat), 3 December 2026, following VOL14-D2S (PR #159). It asks whether the flat square certificates survive nonflat backgrounds.

Findings (floating point, M = 4 covariant square pieces, 2880 × 2880 with colour):
- The plaquette split is covariant, so the flat diagonal corrections give an exact identity at every background. Orthogonal block rotations R_X of the corrections are also allowed.
- Background shifts of the pieces are small and second order: about 1.15·θ² (exponent 2.1 from scaling by ½ and ¼), at most about 1.3·10⁻³ at the tiled worst field, 2000 times below an envelope estimate.
- Margins cannot simply be re-sized: m + 4·Σ_p μ_p ≤ 0.0326.
- A robust fit at m = 1/100 holds on 3 of 5 admissible held-out backgrounds and fails on the hardest (gopt_v4, −1.7·10⁻³). The same field passes at half amplitude (θ ≈ 1/54).

Conclusion: on θ ≤ 1/30 flat corrections are marginal. The two levers are a smaller small-field domain (around 1/60) or background-adapted corrections.

The floating-point scripts and the result file are kept in the project and conversation attachments, outside this proof tree. No gate exception.

| Original attachment | SHA-256 |
|---|---|
| 36-SQUARE-CERTIFICATES-AT-BACKGROUNDS-2026-12-03.md | fa074b6ed0098b706e0ed9fa407463fe20fe86b4d303f13585cdebad18e78f90 |
| 36-results.json | 5bdd36b34c3a5de0ef015ff8e9a91e84e09fd6e785afe264b43eeb89abb94f89 |
| 36-robust_sos.py | 3500683cf75b9b39617c93cc73ef559ae6370e0eb065c4b22effb8f9e40d4fd2 |
| 36-sq_bg.py | 99060f6fac63e5c33c154b519446eb40f8d3388bac537cde919ba7cfc72ebf96 |
| 36-sqsos_lbfgs_diag_mu.py | 222271901293135cc2d13eed3a04a5f9d74dfa854acde1ae1167c67fabd2732a |

Floating-point results are exploratory, not certificates. Only the review and this inventory are committed.
