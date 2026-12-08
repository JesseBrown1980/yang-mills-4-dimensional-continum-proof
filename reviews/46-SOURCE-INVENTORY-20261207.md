# Review 46 source inventory

Research review by Claude (AI, proof seat), 7 December 2026. It covers the augmented Hessian H_aug at the two non-Abelian minimizers gopt_v4 and nl_covrand7, in floating point: the global weighted floor, the user's outward ternary sweep, and which corrections the square split needs.

Findings (floating point; period-2 fields on the 2⁴-block torus, block size 3; t = 11/10; margin 10⁻⁴; square pieces at base blocks 0, 1, 2 only):
- **The operator has room.** The weighted floor of H_aug is 0.032 at t = 1 and 0.025 at t = 11/10 at both minimizers, the flat floor to 1.5 %. The sparse assembly agrees with aug_fast's H_aug to 2.9·10⁻⁸ relative.
- **The outward ternary sweep proves the bound per background.** Block Schur elimination by l1 shells from a centre gives Re(W H_aug W⁻¹) ⪰ 1/150 from all 16 centres at both minimizers, with no fitted corrections (smallest pivot 0.0474).
- **The square split needs edge corrections.** The most general corner corrections stall at −1.54·10⁻³ (m = 1/300, gopt_v4 block 0). Adding edge corrections, zero-sum over the six squares sharing an edge, closes it at +8.5·10⁻⁵.
- **Non-covariant rules do not transfer.** A shared set for both minimizers stalls at −3.9·10⁻⁴. A field-linear rule with colour-mixing shared parts closes both minimizers at block 0 but fails on the D3F fixtures and on other blocks (to −3.9·10⁻²).
- **The gauge-covariant rule transfers but is unfinished.** It has colour-blind shared parts and field-linear colour structure. At iteration 20 (training worst −7.7·10⁻⁴) it gives −5.9·10⁻⁴ on held-out gopt_v4 block 2 and −1.2·10⁻⁴ on the held-out δ = 1/36 fixture. It fails on nl_covrand7 block 2 (−1.0·10⁻²).

The floating-point scripts, result file and correction arrays are kept in the project and conversation attachments, outside this proof tree. No gate exception.

| Original attachment | SHA-256 |
|---|---|
| 46-H-AUG-AT-NON-ABELIAN-MINIMIZERS-2026-12-07.md | 5de1181bd6c7bab9a66ebfb63d2b7eb6afb86c52dcc48e5b6a14ac950b59e2ad |
| 46-fstrength.py | b32a67b86f5f8f101f5e5edb47c50cb77ce1a5a17b0099f58f3778963a6fc262 |
| 46-gfloor2.py | e241f16fa523977dba91798857ab7987f0d4b893546629c4405ea8271bd217ed |
| 46-outward.py | d124d591176df056119845ca11401b1ff33a4766342875ae781709abafdfd182 |
| 46-fit6.py | eba0ae317d0ab84c50f1c237294fce21d627997e845160767dc96115ca6bc26d |
| 46-fit8.py | 02d838dfa62f8f123f2b7e77d09db894f6c764d04cf14ac6981ebc3d52d38bcb |
| 46-fit9.py | 4d48fbdef10cdcd025744fb17ec29394a801e1920518603b03231095191e8b20 |
| 46-fit10.py | d0a573cf333446bb0723a0aa9ff66806aa5d9a522b4cf38dd35a677a0cea99f2 |
| 46-allbases.sh | cfb7493f969cc34bae3614a8721c793162049d5db3380c640a3717b410405efe |
| 46-results.json | 4a69147992dbacb5725f92456a7f9e5bb805777920eb6507cb833a9247b6842d |
| corner + edge corrections, gopt_v4 block 0, m = 1/300 (npz) | eeb32c63d60e57382eaa39685350d67bcbf01ba0a71c867cc879779cbeece553 |
| field-linear rule, block 0 of both minimizers, m = 1/300 (npz) | 8cb9986ea1d78bbdf62a601d60db53212160290f38341c524a2dff2cd022813a |
| gauge-covariant rule at iteration 20, m = 1/300 (npz) | d21f15cf112f3f3cf8b94fb8ecc9acc0882cd67f1b69fe531cdb11181063e6c3 |

The square pieces are built by review 44's `44-haug_sq.py` (build mode, split grad; SHA-256 84ffea0dcdec98aacba8561a58e61fb25b6956f167ef16b24aac7ccf2b95dbde). The minimizers are the period-2 fields gopt_v4 and nl_covrand7_last used in reviews 38–44. The D3F fixtures are converted to quaternion fields as in the D3K fixture precheck.

Floating-point results are exploratory, not certificates. Only the review and this inventory are committed.
