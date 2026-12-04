# Review 38 source inventory

Research review by Claude (AI, proof seat), 3–4 December 2026, following review 37 and the user-approved plan: fit a rule for the background-adapted square corrections across fields and validate it on held-out fields.

Findings (floating point, M = 4, square pieces of 2880 × 2880, m = 1/100, margin 10⁻⁴):
- **Correction to review 36.** Testing all 96 squares shows larger failures of the robust flat corrections: −5.0·10⁻³ on the tiled worst field, −9.1·10⁻³ on gopt_v4, and −2.5·10⁻³ on gopt_v4_d60 (θ_max ≈ 1/60). The δ ≈ 1/60 fallback is not supported.
- **Transport rule.** Rotate each block's crossing-link coordinates by Ad of the block's own coarse link (normalized crossing mean). This is orthogonal, preserves Z and keeps the exact identity. One flat correction set fitted in the transported frame on gopt_v4 only gives all pieces ≥ 1.0·10⁻⁴ there, and ≥ 1.11·10⁻⁴ on the held-out fields: tiled, gopt_v4_d60, the non-periodic field, and two adversarial fields.
- **Residual coarse gauge.** Block-constant gauge transformations keep the tree gauge and the plaquette angles, so they map the domain to itself. The transported pieces are exactly covariant: their spectra change by 1.4·10⁻¹⁵ under a random residual gauge. The untransported robust corrections drop to −0.11, and to −0.10 on a pure-gauge background with zero curvature.

Next: an exact D2S-style check of the transported rule at fixed fixtures, a uniformity lemma in gauge-invariant local quantities, and torus mode.

The floating-point scripts and the result file are kept in the project and conversation attachments, outside this proof tree. No gate exception.

| Original attachment | SHA-256 |
|---|---|
| 38-TRANSPORTED-SQUARE-CORRECTIONS-AND-RESIDUAL-GAUGE-2026-12-03.md | 89c1633b1dd2a9a2ab0a7f2645e7f0db29e2c0ee272c40ce7cb4d862d57390d6 |
| 38-coarse_hol.py | 9ea28222df7b257316f1ec20d947c208d4c6981259259fcae64121dfe9429c37 |
| 38-curv_feat.py | d6a534946cceea2ec91e2ddd6d2bb809f8f3dfdc7ebbeb08f6d050629b654ace |
| 38-oracle_sos.py | 8646c5c759756c869f5849a3be9bbfebcaeff50f0e6216c55c060ecede6a7375 |
| 38-oracle_verify.py | 6311f69a1f031232245e4216e06920683d7940a146aac7b4ef98cf45a07523bf |
| 38-results.json | 5425bbfc621414fcf96d6946fc6393813e55efb85f5fc9552af50b5c684a25cb |
| 38-rule2_test.py | 44a26ca01935ef634f3e94c0c2547aa6663f05b2945bc70c59c1256fb74e7d55 |
| 38-rule_test.py | b02b1da6f499d8fb1067d3c54318c9bbe311cd69c0de3f01d9e3d5f2af408f93 |
| 38-sq_bg_all.py | ed4d09e2276b738e9c57917e573a320d7091f6fecab065461436f1ac9da2bfcb |
| 38-sq_bg_gauge.py | 78dc8c003fe4b83fcf404fb138d97b3ec00cd8590c3ce5415440c03fe1684647 |
| 38-sq_bg_transport.py | e1d798190a0953e37e01aee0784ae0c7566becfeb33a3c28b86993bdad2210de |
| 38-transport_feat.py | d4e5aebaaa79746c0d5680efdd04349d97bf2d77d720571c46554f6d492382de |
| 38-transport_rule.py | 004b5511bf35523352fddbe52cc10813fb6383d3a7dd591fbb5650c9e1b224e3 |
| 38-transported_fit.py | 3f31695e96565e106945cfe0d63ddb41ebaa0501c8d7bceefe323488d3358348 |

Floating-point results are exploratory, not certificates. Only the review and this inventory are committed.
