# Review 48 source inventory

Research review by Claude (AI, proof seat), 8 December 2026. It continues review 47: the share-driven correction rule closes at the non-Abelian minimizer gopt_v4, and the weighted H_aug floor there is certified in integers as VOL14-D3P (in this tree).

Findings:
- **Rate (floating point).** At t = 11/10 the balanced share-driven rule is still negative after 51 iterations: −8.7·10⁻⁴. At t = 21/20 it closes its eight training sets: +1.5·10⁻⁵.
- **Two block classes (floating point).** A rule trained only on blocks with x₀ + x₁ even fails every gopt_v4 block with x₀ + x₁ odd, at −3.0·10⁻³ to −1.15·10⁻². Trained on both classes (12 sets), it closes, and 8 of 12 unseen gopt_v4 blocks pass. The rest fail by at most 9.5·10⁻⁵, and nl_covrand7 blocks 4 and 5 by −9·10⁻⁵.
- **Closed at gopt_v4 (floating point).** Trained on all 16 blocks, every block passes; the worst is +3.55·10⁻⁵. Ten of nl_covrand7's sixteen blocks then fail, the worst at −1.48·10⁻³.
- **VOL14-D3P (integer certificate).** At the rational gopt_v4 field, Re(W H W⁻¹) ⪰ 1/300 at t = 21/20 for every centre. All 480 pieces (2880 × 2880) are certified in the hosted 16-cell run. The Cholesky step runs in a single-file Rust 1.81 certifier in i128.

The floating-point scripts, the result file and the rule arrays are kept in the project and conversation attachments, outside this proof tree. The certificate's files are in the tree: `tests/ym4_vol14d3p_*`, `.github/workflows/ym4-vol14d3p-nonabelian-haug-floor.yml` and `docs/certificate-atlas/*VOL14D3P*`. No gate exception.

| Original attachment | SHA-256 |
|---|---|
| 48-SHARE-RULE-CLOSES-AT-GOPT-V4-AND-D3P-2026-12-08.md | 01100ed7c5f6e7bc136232e114d55f5e884c1b2f61e86119a5d3ccc15252d10b |
| 48-make_d3p_data.py | 04f7acfa517643bbbaebabe8a54aaa8d5998c4bdccf8f89ebc40d4dc1b5d4fa8 |
| 48-strip_s.py | 4a2952d5df44e8f5a45d158263c3afc87c216036c8a87bd152ab2adca6156c56 |
| 48-allbases13k.sh | d73536228b072933300ecac54ea7ee8db3c69fba9d50f41b13029e586665f48b |
| 48-cert_piece.py | b2a860297e86838f862a4003e0dab7415960bd0e701c229d0eb31aff89b8af4e |
| 48-rns_chol.py | fb9151a86f4cc58634ae56808b1ae9b0cb8c1d0fe4d9fa1ae3cfa489dd57441e |
| 48-cert_square.py | c914f295216f90592aad2a168b6bc7ea71531cabfe70de4b897e04e588c31399 |
| 48-nab_fast.py | 8dea57fdfcb7c7495eabb5f7491110275ed31709cbaaaaa3a5c6f90b646b94e2 |
| 48-to_chq.py | 06870a7f94d89f022177860be9e0cd0ab40171cb3f18e609bac990103f782938 |
| 48-cmp_sh.py | 5ead19272afe47a55a02e6217fa2cddaa0a75d6ab7201c798f2272e674b00bf9 |
| 48-one_square.py | 85e5d0fdfa13a75552a84bdc7f9f44752c489fa2d9b6c3591de00e22f860d387 |
| 48-results.json | 691c4c3a4ef07616bbfc3df9637d4e6f16b880f7129bb1c0bef1bd46847f04b5 |
| rule at t = 21/20, eight sets (npz) | 306364c132fe5980ce869be8c3023545667b74896503f70aaea27079f9d52363 |
| two-class rule, twelve sets (npz) | 6a7aaed05982e88f2522f497a49edc63b68191a4dacaa392adf90c46d3b80b52 |
| gopt_v4 rule, all 16 blocks, frozen for VOL14-D3P (npz) | 0aa04ae1493e6dbc99f157801fa51659f724d4bdafe67e0d6376d4905288d1f3 |

The training pieces are built by review 44's `44-haug_sq.py` (SHA-256 84ffea0dcdec98aacba8561a58e61fb25b6956f167ef16b24aac7ccf2b95dbde). The shares come from review 47's `47-sharesprep2.py` and the fits from `47-fit13.py`. The integer rule data in the tree (`DATA-YM4-VOL14D3P-RULE-T21-20-20261208.txt.gz`) records the frozen rule's SHA-256 in its header.

Floating-point results are exploratory, not certificates. The certificate is VOL14-D3P's hosted replay.
