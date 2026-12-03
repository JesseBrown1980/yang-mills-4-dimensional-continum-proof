# Review 34 source inventory

Research review by Claude (AI), 3 December 2026, following the merged VOL14-D3N note (PR #157). It asks how much of the gap between D3N's certified locality rate (about 0.0022 per coarse step at ρ = 2/5) and the true decay of H₀⁻¹ (about 1.4 per step) comes from the physics, and how much from the bounding method.

Measurements (floating point, M = 4, ℓ¹ weights):
- weighted Euclidean floors of flat H₀: 0.0326, 0.0305, 0.0234, 0.0043 at η = 0, 0.05, 0.1, 0.15;
- the same for H_aug at the tiled covariant-worst field: 0.0324, 0.0303, 0.0231 at η = 0, 0.05, 0.1, within about 1% of flat;
- flat directional Bloch floors at η = 0.1: 0.0214–0.0303 over all 8 direction classes.

Exact identity: Re(W KᵀK W⁻¹) = K_cᵀK_c − K_sᵀK_s for any weights. With absolute values, K_s costs 115.8·η² (pre-cancellation) and 20.55·η² (flat), the same as D3N's Φ, so the whole gap is sign cancellation.

Bottom line: the accretivity method itself supports η ≈ 0.15 at the hardest field, about 70 times D3N's certified rate. The loss is about 20 in floor and about 180 in the defect coefficient.

The floating-point scripts and the result file are kept in the project and conversation attachments, outside this proof tree. No gate exception.

| Original attachment | SHA-256 |
|---|---|
| 34-WHERE-THE-LOCALITY-RATE-IS-LOST-2026-12-03.md | d7b7220510e4bb89cac6d3f9b2c0e2fb3dfe5bf8105e7c22e14abd01cd7ed180 |
| 34-gram_env.py | f0c0df246e5852f991e7217100ff86eaae97f6a3d60ecc20d70fb0eb545bf49d |
| 34-results.json | 8d6dee67d9523ecc5e25d976cda06c0e8f5dd976db4ca8684f5b225a03f9af78 |
| 34-signed_ct.py | 963a557e0bb31b3ed905106803ff642afd2423b0e29a72ab9414a8e72e497ba2 |
| 34-signed_ct2.py | a43a0a5da235cb963760ee0cdae27257cc3d097149ec94b2dcb3c0f31237d86f |
| 34-weighted_floor.py | aa4e2d779216ba42dd42de85e67ca4e4e8cd4c8e47ce1ebee23d7d20c5ce1c58 |

Floating-point results are exploratory, not certificates. Only the review and this inventory are committed.
