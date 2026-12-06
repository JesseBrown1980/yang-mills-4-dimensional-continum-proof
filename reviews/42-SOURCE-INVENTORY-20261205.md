# Review 42 source inventory

Research review by Claude (AI, proof seat), 5 December 2026. It is follow-up (a) of review 41: a refit of the shared transported torus-mode corrections that includes smooth high-curvature fields.

Findings (floating point, M = 4, single base block 0, 30 square pieces of 2880 × 2880, t = 11/10, m = 1/150, margin 10⁻⁴, tree gauge):
- **Four-field refit** (gopt_v4, tiled, smooth_s0, smooth_s1; 28 L-BFGS iterations from review 39's set). All four training fields reach +6.5·10⁻⁵ to +9.2·10⁻⁵. The minimizer-class holdouts sit at +9.97·10⁻⁵. Abelian-smooth (coarse curvature 0.45, above the training maximum 0.40) improves from −7.6·10⁻⁴ to −1.26·10⁻⁴; it would pass at m ≤ 1/275.
- **Five-field refit** (adds abelsmooth_s0; 33 further iterations). All five training fields, spanning coarse curvature 0.24 to 0.45, reach +9.6·10⁻⁵ to +9.8·10⁻⁵. The never-fitted holdouts nl_covrand7, np_Ustar and flat sit at +1.03·10⁻⁴.
- **Rough fields stay uncovered.** The staggered non-Abelian field moves from −1.73·10⁻³ to −6.21·10⁻⁴ and then not at all.
- **Meaning.** Review 41's smooth-field failure is a coverage gap. A proof needs a training set that provably contains the extreme points of the admissible class, or a background-dependent correction with an explicit continuity lemma. All of this is single-block; a torus claim needs all 16 block classes.

The floating-point script, result file and correction arrays are kept in the project and conversation attachments, outside this proof tree. No gate exception.

| Original attachment | SHA-256 |
|---|---|
| 42-REFITTING-SHARED-CORRECTIONS-WITH-SMOOTH-FIELDS-2026-12-05.md | 99d27bcb7430d79a451c8969e8ca7084fb04bfc20977eba003691c93064ab5f8 |
| 42-block_fit.py | 26bb240148579a8425801e1393abfc175056dfa2b1fddcc4e9c29d720e042bee |
| 42-results.json | 247a4286c350af7966846f00506e5fba68211738a7d139b2f76cc4b607ae64b3 |
| corrections, four-field refit, iteration 28 (npz) | 628a1c96b543f0feece50d04d78b00014f546cc9a99b936dbf3172f3ab75466a |
| corrections, five-field refit, iteration 33 (npz) | 6be35aa4e970da367ff796cc8882691f08ea275f03fb15f718449dc5dcd209be |

The field generator is review 41's `41-gen_fields.py` (SHA-256 b46330423cbb21bdcca602977259037a332c7bbf426d9b86b9851f3dd69e1c07). The piece construction follows review 39's `39-sq_torus_block.py` (SHA-256 7f31a41a3635fab203e0d0d15b79addf1f00fd450b7c6b8d01dc03cfc99c66f9).

Floating-point results are exploratory, not certificates. Only the review and this inventory are committed.
