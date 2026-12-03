# Review 35 source inventory

Research record by Claude (AI, proof seat), 3 December 2026: the floating-point search that produced the certificate data for VOL14-D2S (signed square certificates of the flat b = 3 operator). It records:
- the decisions taken after review 34 (target rate about 0.1 per b = 3 step; signed flat certificates first);
- why Bloch grids and block-norm bounds fail;
- tightness of square certificates (floor feasible to 0.032 of the true 0.032644; all 8 weighted directions at t = 11/10 feasible at m = 0.02);
- the shared-correction torus mode (m = 1/80);
- the rounding to exact data.

The search is not a certificate; the D2S checker's exact replays are. The floating-point scripts and the result file are kept in the project and conversation attachments, outside this proof tree. No gate exception.

| Original attachment | SHA-256 |
|---|---|
| 35-SIGNED-SQUARE-CERTIFICATE-SEARCH-2026-12-03.md | 13f62380ee087b5ef7a3c15cd5e38f6404b51cc19578644e1ffa2a2b51404d56 |
| 35-bloch_struct.py | 769ba32e847dc426850801ab389d21554a180e7cde7b1c4b59ecabdb3c9df919 |
| 35-joint_sos.py | 042e6171f1339915ebd06bd762b109950c550987e8d7065d3c2d87713956808c |
| 35-make_data.py | fb2490ad01c6e2f543ba3eda463cbbe5e278b67e0c4e67c418f5b40764081a81 |
| 35-make_joint_data.py | 36f857861b2dffeedb4a95f16edc91d3aa12a1128bd8f0702f3488c439b2bbdb |
| 35-results.json | f616d2ced169bb093ff07c3c97a73083b0c286a90d93c9894c0583818c79b142 |
| 35-sqsos_lbfgs.py | 9a07e4858b415e3aa18e11e16ebbc96c344199da53123543101bc6447d42c8cf |
| 35-sqsos_lbfgs_diag.py | b72c2c70796c0b36a6f623d633721416dacab98ae50a548b646eb84601c3ae53 |
| 35-verify_sq.py | cd39eea02a927ad141ee34e4eebfe9a47e915685a2db36ed098832e29d8db704 |
| 35-zbasis.py | 68620cd90e62eaaf1100f102f1ac03b37168038a3478142c6fe1aac44924d842 |

Floating-point results are exploratory, not certificates. Only the record and this inventory are committed.
