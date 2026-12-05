# Review 41 source inventory

Research review by Claude (AI, proof seat), 5 December 2026. It is the adversarial test (track B, step 1) of review 39's transported torus-mode corrections, requested by the second cloud seat before any uniformity lemma.

Findings (floating point, M = 4, single base block, 30 square pieces of 2880 × 2880, review 39's joint set at t = 11/10 and m = 1/150):
- **All eight new fields fail in tree gauge.** The fields are random, smooth, Abelian-smooth, staggered Abelian and staggered non-Abelian, each at max fine plaquette angle 1/30. λ_min ranges from −2.9·10⁻⁷ to −1.73·10⁻³, beyond what lowering m can absorb.
- **H_ref's true weighted floor does not change.** LOBPCG on the full torus gives 0.0326–0.0330 at t = 1 and 0.0243–0.0247 at t = 11/10. The values agree across gauge representatives, so the failure is in the certificate's structure.
- **Two modes.**
  - Smooth fields fail when their gauge-invariant coarse curvature (0.35–0.45) exceeds the training minimizers' (≤ 0.24). The same smooth field passes at θ = 1/60 (coarse 0.18) and 1/120.
  - Rough fields (staggered, random) fail even at small coarse curvature. They are not constrained minimizers.
- **The pieces depend on the gauge representative.** They are covariant only under block-constant gauge transformations.
- **Scope of review 39.** "Passes every test field" holds within the training family only. A uniformity lemma must include the coarse curvature.

Next: refit including smooth high-curvature fields (single blocks); an adversarial search restricted to constrained minimizers. The edge-correction fit on the two training fields is paused.

The floating-point scripts and the result file are kept in the project and conversation attachments, outside this proof tree. No gate exception.

| Original attachment | SHA-256 |
|---|---|
| 41-ADVERSARIAL-TEST-OF-TRANSPORTED-TORUS-CORRECTIONS-2026-12-05.md | ae61319055d40fec975b45f7ef992decc0eaf378e6173b403a90e85d95503d2d |
| 41-results.json | 6267055f13ac5e597f777aeeb9e8913dc35298616b3988d98d3932e2a6116ca1 |
| 41-gen_fields.py | b46330423cbb21bdcca602977259037a332c7bbf426d9b86b9851f3dd69e1c07 |
| 41-wfloor_field.py | 824d0efa224db1edc9dbdce68c68c4d4f1f50d5840dbec794012b10100ec76e6 |
| 41-coarse_curv_cov.py | f07cb38d75073acc6865b6a846a8765d80fd17524d5cc75847a3bd301a82c3c3 |

The single-block evaluator is review 39's `39-sq_torus_block.py`, unchanged (SHA-256 7f31a41a3635fab203e0d0d15b79addf1f00fd450b7c6b8d01dc03cfc99c66f9).

Floating-point results are exploratory, not certificates. Only the review and this inventory are committed.
