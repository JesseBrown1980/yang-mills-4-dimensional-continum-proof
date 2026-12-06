# Review 44 source inventory

Research review by Claude (AI, proof seat), 6 December 2026. This is track B2 of the second cloud seat's plan: the square split of the augmented Hessian H_aug at the two D3F fixtures, in floating point.

Findings (floating point; M = 4 torus for the column build, square-local pieces of 2880 × 2880 split into neutral 960 and charged 1920; t = 11/10; margin 10⁻⁴):
- **Assembly validated.** The plaquette Hessians and the analytic face-multiplier Hessians over the 10,473 path pairs agree with review 12's central-difference H_aug to 7.6·10⁻⁹ relative (link space). The H_ref parts reproduce review 39's block_fit build to 6·10⁻¹⁵. The fixtures are stationary to 1.5·10⁻¹¹.
- **Gradient-attributed multiplier split (exact).** Each square takes the share of each face multiplier that its own plaquettes generate; the shares sum to λ_e to 3·10⁻¹⁶. Sharing faces 1/6 per square leaves negative pieces in planes with no flux.
- **Obstruction.** The charged magnetic-moment term in plane (0,1), linear in the flux (raw −0.0436 at δ = 1/30, −0.0361 at δ = 1/36), lies entirely in the kernel of the square's own curl.
- **Corrections.** Real colour-blind corrections stall at −2.7·10⁻⁴, and real sector-split corrections stall at −1.8·10⁻⁴ (charged). Adding a U(1)-Hermitian imaginary part D_s (odd in the flux) closes the problem. One two-class set, indexed by the block class, trained on δ = 1/30 only, gives:
  - at m = 1/300: every piece ≥ +9.8·10⁻⁵ at both fixtures;
  - at m = 1/150: every piece ≥ +8.3·10⁻⁵ at both fixtures.
- **Meaning.** In floating point, Re(W H_aug W⁻¹) ⪰ 1/150 at t = 11/10 holds at both fixtures, on every torus they tile and for every centre. This is D3K's floor for H_ref, now for H_aug. A uniform-background version needs corrections whose odd part follows the flux.

The floating-point scripts, result file and correction arrays are kept in the project and conversation attachments, outside this proof tree. No gate exception.

| Original attachment | SHA-256 |
|---|---|
| 44-H-AUG-SQUARE-PIECES-AT-THE-D3F-FIXTURES-2026-12-06.md | 2b908084c92655cc523263c131bde2b05d08f1544f367fb47a516121d2d57393 |
| 44-haug_sq.py | 84ffea0dcdec98aacba8561a58e61fb25b6956f167ef16b24aac7ccf2b95dbde |
| 44-fit2.py | 1637b71a6a203f6baae47cb090f49e4e52578f42c89fdb7fb8eacc363eb1c5be |
| 44-fit3.py | 4b04b1c308c6f2417dcbf7bdadc500165a83fb95ecb4af46877aa34ce2461f33 |
| 44-fit4.py | f01ade5a19b5c9b3037b63e124bbb01e2a34211482d6b17d4f309c5ca7e8760a |
| 44-haug_eval.py | 25803a6044ed5c3d25cfa6972af33419303b6058150107bfe5a58472f148526f |
| 44-haug_rel.py | 939a8d21b3c2a4ba1ff7930e43a3aa20f01a190899af818908456400fbffb90d |
| 44-corr_diag.py | 6402c89b1292008cee8fb09c5abaa7345d6fb8861f3fbfe8c27e88fe84f2d1c9 |
| 44-results.json | e8aa9bc94baf3050f148eb2531094f1f174a988048b51d52d3e08165457841b9 |
| two-class corrections, m = 1/300 (npz) | 12b4394f412bdd69d863f138cbcb5a37f6e76f6f9b7d0079145ac479272833b6 |
| two-class corrections, m = 1/150 (npz) | 130c8f246d7e6c23605f3e0d5eb8c576201a60964474a613a3d5ebe52c13f786 |

The colour-blind fit is review 42's `42-block_fit.py` (SHA-256 26bb240148579a8425801e1393abfc175056dfa2b1fddcc4e9c29d720e042bee). The fixtures are D3F's `FIXTURE-YM4-VOL14D3F-RATIONAL-STAGGERED-20261126.txt`, converted to quaternion fields as in the D3K fixture precheck.

Floating-point results are exploratory, not certificates. Only the review and this inventory are committed.
