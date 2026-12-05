# Review 39 source inventory

Research review by Claude (AI, proof seat), 4–5 December 2026. It carries out step 3 of review 38, as agreed with the user: the torus mode (t = 11/10) of the transported rule.

Findings (floating point, M = 4, square pieces of 2880 × 2880, five weight patterns, one correction set shared by all patterns, m = 1/150, margin 10⁻⁴):
- **The rule extends to torus mode.** The transport and the weight are both block-diagonal, and the weight is a scalar per block, so the exact identity and the residual-gauge covariance carry over. Spectra change by about 1.5·10⁻¹⁵ under a random residual gauge.
- **Flat torus corrections do not transfer.** Review 35's flat torus-mode corrections, transported, fail on every background at m = 1/80: −1.7·10⁻³ on gopt_v4, −7.2·10⁻⁴ on the tiled worst field, −4.5·10⁻⁴ on gopt_v4_d60.
- **One fitted set passes every test field.** Fitted on gopt_v4 and the tiled field, all 480 pieces are positive on five periodic fields: gopt_v4 +2.45·10⁻⁵, tiled +6.45·10⁻⁵, and +9.3·10⁻⁵ on the never-fitted nl_covrand7, gopt_v4_d60 and flat. All 30 pieces are positive at single blocks of the non-periodic review-27 field and of two adversarial fields.
- **Reach.** Lowering m by Δm raises every piece by exactly Δm/24, so the set passes for m ≤ 1/137.8. That is a weighted inverse bound of about 138 at rate ln(11/10), against 80 for the flat D2S certificate and a certified background rate of 0.0022 for D3N.

Next: an exact D2S-style check at a fixture (rounded at about m = 1/170), a uniformity lemma in gauge-invariant local quantities, and resuming the fit at a higher m or with edge-block freedom.

The floating-point scripts and the result file are kept in the project and conversation attachments, outside this proof tree. No gate exception.

| Original attachment | SHA-256 |
|---|---|
| 39-TORUS-MODE-TRANSPORTED-CORRECTIONS-2026-12-05.md | e1cb90e4407ee67b394905d48cb04b3ebe2f31960226fc1c8ba270500a7c0fc5 |
| 39-results.json | 4657359b9f5d48cf432f30810376234331060ccbdcb0d256e58b3b9ebc2563c7 |
| 39-sq_torus_block.py | 7f31a41a3635fab203e0d0d15b79addf1f00fd450b7c6b8d01dc03cfc99c66f9 |
| 39-torus_lbfgs.py | 7b08d489320543721b9a9461aaed91bb64a4596a5b28f4cb2dda745e736b6964 |
| 39-transported_torus.py | de7cc2abb73be9ac05e7b202b103fb8f5e603db2e04e7156b74398bac6af4f08 |

The all-squares file of nl_covrand7 was built with review 38's `38-sq_bg_all.py` (unchanged, SHA-256 ed4d09e2276b738e9c57917e573a320d7091f6fecab065461436f1ac9da2bfcb).

Floating-point results are exploratory, not certificates. Only the review and this inventory are committed.
