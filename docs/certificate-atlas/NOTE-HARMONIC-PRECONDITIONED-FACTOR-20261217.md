# Review 84 — ablation, multiplicity-preconditioned best iterate and sparse rational PSD factors

2026-12-17. PR273 passed 25/25 hosted workflows and merged at 4570c5a72a7ec33f8d206b7ef97b31e5da79d4da. Review83 numerical restart hashes independently matched. No proof promotion.

## Controlled fourth-sweep comparison

Use the same six authenticated pre-shared-repair plane files and reconstruct the residual PSD projection from sweep three. Uniform correction U is obtained from the same Fourier deficit; normal correction C is reconstructed from 14 times the difference between the stored fourth-sweep residual and that projection. Folded difference from the required correction is 1.1102230246251565e-15 for U and 2.220446049250313e-15 for C (numerical). The three counterfactual arms use identical pre-repair matrices; the combined arm is the stored sweep-four diagnostic, not an additional independently completed sweep.

| Method | Worst minimum | Residual minimum |
|---|---:|---:|
| Uniform, equal shares | -0.44884833778184036 | -0.19470888063045136 |
| Uniform, weighted | -0.4627058359029125 | -0.0973544403152256 |
| Normal, equal shares | -0.4166642062020033 | -0.15817264257876687 |
| Normal, weighted | -0.42761508047524255 | -0.07908632128938338 |

Normal correction alone improves the worst minimum most on this input; weighting protects the common residual, but raises the negativity of the worst plane. Combined is a trade-off. No convergence claim.

## Fifth reduced sweep and best-iterate retention

Seed SHA256 becdbf500955b9e785a782bf24c952874fd1a36ef23c62814e6d0db34a8f7eaf. Numerical preconditioned CG on the real invariant normal map uses reciprocal ordered-pair multiplicities on attainable slots and zero on unattainable slots. Keep the coefficient iterate with lowest observed squared residual, including zero iterate; independently recompute that residual, then uniform-repair the remainder. Shares remain 13/84 per magnetic plane and 1/14 for the common residual. This is a heuristic preconditioner; no uniform condition-number or convergence proof. Four squared residual diagnostics: initial 1985.3802609332954, then 983.6249167938574, 464.22618805883934, 575.2630772826311, 771.2354990606784. Best iterate 2 recomputed 464.22618805883934 (76.61776954301872% reduction). Different input than Review83, so no controlled preconditioner speed comparison.

Sweep 5 completes after bounded invocations and restart: all 24 cone blocks, six planes, 16 residual blocks; worst minimum -0.39955720567022135, residual -0.07526297931749036; real/imag folded changes 1.8159952708263205e-14 and 3.1214180545857673e-16 relative to the affine seed, not absolute exact source replay. All 31 stage digest checks pass. Completed checkpoint SHA256 3152b0c5bf2a2fde6ed5112e62628f506a911fe0e6f99d687532a9891c48db52. Exact negative quadratic witness for stored symmetric dyadic residual R2 (dimension 266): denominator 75557863725914323419136, numerator -1600666512087338177688820748605629664, vector norm squared 281474970662804. Integer replay rejects PSD of that block, not SDP feasibility.

## Rational PSD factor acceptance route

For integer Hermitian numerator A and positive denominator a, integer complex factor columns L and nonnegative integer weights w, verify A/a = (L/l) diag(w/d) (L/l)* with positive l,d by integer cross multiplication. Equality of sparse dictionaries after zero cancellation checks absent coefficients as well. This suffices for PSD, including singular cases; a rational Hermitian PSD matrix admits rational LDL factors, but the verifier does not construct them. Synthetic sparse factors cover all 40 actual reduced block dimensions, total dimension 32704, maximum 1272, 32664 factor columns, 97912 matrix nonzeros. Independent banded matrix construction verifies each fixture. Five corruption types per block (changed entry, extra entry in a null row, missing entry, negative weight, wrong denominator) rejected: 200/200. Repeated local receipts identical. Dense factor cost and coefficient growth remain untested; actual indefinite candidates cannot pass this gate. [Checker](../../tests/ym4_character_sparse_psd.py) SHA256 72bd71e82285b0f5918a90203cb520cb2ca81071aca380ea579e324ff4080f69; [receipt](EXPECTED-HARMONIC-SPARSE-PSD-20261217.hbp). Python integer research control only, no native Rust proof-core integration. Hosted acceptance pending.

## Original-anchor parallel searches

DR109 completed from authenticated DR108, relaxation 1.95; final affine diagnostic recomputed independently: minimum -0.004635894035291679, negative norm sum 0.06090551727683088, gap sum 0.2701025584457603. All seven indefinite. SHA256 27ecb7ed3ab648ae662ea1ab3f5f4f77ac34e204bcfe5969f648ccfd4047897d. Alternative dual step 0.004 from authenticated Review83 checkpoint, min -0.011494444860370021, pairing -0.9999999999999976, shifted pairing +29.34533443137686. Not better than historical best -0.009879655718234284, no strict separator. SHA256 d59848eaa47fbb2e060be62628b64d5f53d1e14a3173e1a23e261eb206f176fe.

Replay archive ym4_harmonic_review84_replay.zip SHA256 bc205df27106d2283fac42953955601f1131a1973a7882a8065c9a9075075650. ZIP integrity and embedded manifest checked. Numeric scripts, logs, exact negative witness and stage hashes included; large stage arrays and three final restart files not included. Ablation replay needs Review83 stage arrays or regeneration. No production-sized positive PSD candidate, exact absolute 405-offset acceptance, global harmonic C=11 or continuum mass gap closure.

Next: tune allocation on a common input using a one-dimensional minimum-eigenvalue objective, run a matched preconditioned/unpreconditioned normal comparison and continue best-iterate correction, resume reduced sweep 5 and both independent original-anchor lanes. For feasible candidates, require exact full Fourier equality and PSD factors or exact inertia, then review global inequality implication separately.
