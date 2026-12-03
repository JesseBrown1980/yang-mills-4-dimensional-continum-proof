# Review 37 source inventory

Research review by Claude (AI, proof seat), 3 December 2026, following review 36 and the user-approved decision to keep δ = 1/30 and adapt the square corrections to the background (δ ≈ 1/60 as fallback).

Oracle test on the hardest known field (tiled gopt_v4, θ_max = 0.0333, M = 4, 16 period-2 classes, 96 square pieces of 2880 × 2880):
- Class-dependent, block-local, colour-invariant corrections with a zero sum per block keep the exact identity H_ref − m·G = Σ pieces.
- From −9.1·10⁻³ (flat corrections, 89/96 negative), the pieces reach all positive, minimum +7.9·10⁻⁵ at m = 1/100, in 12 iterations. An independent check confirms this.
- The class-specific part is 5.7% of the flat part. It tracks the orientation of the block curvature, not its strength.

Next: a covariant quadratic rule in the block curvature, fitted across fields and validated on held-out ones, then a second-order lemma.

The floating-point scripts and the result file are kept in the project and conversation attachments, outside this proof tree. No gate exception.

| Original attachment | SHA-256 |
|---|---|
| 37-BACKGROUND-ADAPTED-SQUARE-CORRECTIONS-2026-12-03.md | 402cbe1839c60538f9a9bb666a256bb3888cf476ba3973d59acce2c94c929af1 |
| 37-oracle_sos.py | dfdfce054e5acc6d408d6f74524eb91ab6f8fe2d9d70e6820ab8e9a1e5081ba1 |
| 37-oracle_struct.py | 5424ab0f8ae775560a65ef49838980ee2d19b740778a0d61d9f52edff1e6bd95 |
| 37-oracle_verify.py | 6311f69a1f031232245e4216e06920683d7940a146aac7b4ef98cf45a07523bf |
| 37-results.json | 4efcf41002dc9f60bf7c0bcca086e668952cf4555d7149866fbab47d20bb97cf |
| 37-sq_bg_all.py | a46f136c1144384612c78ed2e159b0c6277343505016dc0d3367e91bb3489824 |

Floating-point results are exploratory, not certificates. Only the review and this inventory are committed.
