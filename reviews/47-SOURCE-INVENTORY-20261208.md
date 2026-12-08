# Review 47 source inventory

Research review by Claude (AI, proof seat), 8 December 2026. It continues review 46's search for one correction rule that makes every square piece of H_aug positive at every block of every admissible background. Floating point, interim.

Findings (floating point; period-2 minimizers gopt_v4 and nl_covrand7 on the 2⁴-block torus, D3F fixtures; t = 11/10, m = 1/300, margin 10⁻⁴):
- **Why review 46's rule failed at nl_covrand7 block 2.** Almost all of the failure is in plane (1,2): −1.0·10⁻² against −6·10⁻⁴ at block 0. The magnetic part has the same size there. The cause is that the plane's block field points 52° away from block 0's.
- **Field-strength rules memorize.** Quadratic covariant terms (about 39 M coefficients) fit every trained block. Held-out nl_covrand7 blocks 4 and 5 stay at −6.0 and −7.9·10⁻³, against a training worst of −7·10⁻⁴. Two more training blocks move them only to −5.3 and −7.1·10⁻³.
- **A share-driven rule generalizes.** Its odd corrections are linear in each square's face-multiplier shares, with exact zero-sum bookkeeping for any field. The balanced per-slot version (11 M coefficients) has a training worst of −1.16·10⁻³ at 23 iterations. Held out: gopt_v4 blocks 2 and 3 at −1.23 and −0.91·10⁻³, nl_covrand7 block 4 at −1.19·10⁻³, δ = 1/36 at −1.7·10⁻⁴, nl_covrand7 block 5 at −3.1·10⁻³.
- **Not closed.** No version is positive at m = 1/300 yet.

The floating-point scripts, result file and correction arrays are kept in the project and conversation attachments, outside this proof tree. No gate exception.

| Original attachment | SHA-256 |
|---|---|
| 47-SHARE-DRIVEN-CORRECTION-RULE-2026-12-08.md | f07d585b19744825650e26671d40e3990f38389536a0b0c583a768815ca423d8 |
| 47-diag10.py | d3f77fa0356569ad1abcee64ada04e2e23060cb65cde2c1fc4f23cad6ff4b47c |
| 47-fit11.py | b4b33b6ace82877b00c86f8b8a7e02c455a96e53217333bcda66b4d382733d01 |
| 47-sharesprep.py | 948a0bf51b78ec322459c7e5ce16aace341887dd53d1a4026ff12166e50726af |
| 47-sharesprep2.py | c2d173cc37824f7fc404aeb819d694484651b2e4bd73c5a88184ed8c3b458fc0 |
| 47-fit12.py | 5e84bb24b447a7f56af95f5b392e097e8d8ab1543680deabca73c396055fa690 |
| 47-fit13.py | cb87155002a796f20ffaed1a1b7c3b82a04be20fdd142602958e4da32d2e6636 |
| 47-results.json | d38ca10a653799da1996510706e998e45d6e79961944c088cd718cc009aff68b |
| quadratic field-strength rule, eight-set run (npz) | 930d76fce600706b555200fb74d9b5070467e0a0814522d1c8002e9171d005a6 |
| share-driven rule, one coefficient per direction, final state (npz) | 5175140bf43f00bcbd4b0341245b206097c9f2b4afcb604e5a3371565e13bf50 |
| balanced share-driven rule at iteration 23 (npz) | 50c3196a45718a54628a448114c9bb95ad440f8f977da49f7ef35a1c5f2b1b8c |

The square pieces are built by review 44's `44-haug_sq.py` (SHA-256 84ffea0dcdec98aacba8561a58e61fb25b6956f167ef16b24aac7ccf2b95dbde). The block field strengths come from review 46's `46-fstrength.py` (SHA-256 b32a67b86f5f8f101f5e5edb47c50cb77ce1a5a17b0099f58f3778963a6fc262).

Floating-point results are exploratory, not certificates. Only the review and this inventory are committed.
