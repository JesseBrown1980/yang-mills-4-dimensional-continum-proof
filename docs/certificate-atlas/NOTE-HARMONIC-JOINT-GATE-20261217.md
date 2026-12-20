# Review 85 — all-anchor joint acceptance and adaptive correction controls

2026-12-17. PR274 passed 26/26 hosted workflows and merged at c3caf7e33005b5784698f4c80e73fe22220c7d16. No proof promotion.

## Exact integrated acceptance

A common positive denominator represents all seven raw-character Gram matrices. Verify the 40 block numerators against rational PSD factors, require invariant real entries and correct plane support, and fold the full shared real and all 24 anchored imaginary maps. For anchor bits (s,t), apply diagonal signs from the character labels and conjugate for reversed orientation. This preserves PSD and gives the Walsh multiplier with orientation-adjusted character. Compare the complete sparse dictionaries by integer cross multiplication; a missing key is zero, including offsets outside original support. Independently reconstruct the C=11 target from original signed stencil rows, rotating the four rows for each anchor. Production target census: 383056 real nonzero slots and 2605080 magnetic nonzero slots over 24 maps. Geometry: 405 offsets and 6086448 attainable ordered slots per map. The 40 synthetic rank-one blocks match independently expanded factor targets, but are rejected against the original C=11 target. 27 corruption controls reject wrong denominator, extra off-support coefficient, one changed coefficient per anchor and corrupted PSD factor identity. No actual production feasible factors supplied; dense verification cost remains open. Raw coordinates only; normalized numerical candidates must be converted exactly.

## Matched normal step and adaptive share

For identical sparse r in each mask/parity, compare the optimal residual-norm line minimizations along FF*r and FF*(48 r/m), where m is ordered-pair multiplicity. Exact squared-decrease comparison uses the ratio <r,q>^2/<q,q> with cross multiplication. Multiplicity-preconditioned direction better in all 32 sparse raw-coordinate probes; no production-scale or multi-step speed conclusion.

For shared correction C, residual share s and each plane share (1-s)/6, the minimum eigenvalue over all resulting blocks is concave in s in [0,1]. A finite collection of normalized Rayleigh cuts gives an upper envelope bound on the optimum: maximize their pointwise minimum by enumerating endpoints and pairwise intersections with integer rational comparisons. The exact solver passed 16 known interior optima, 2 endpoint optima and 16 global upper-bound identities for synthetic diagonal pencils. Actual matrices require independent lower bounds (e.g. certified PSD shifts) to close the optimality interval. No optimized production share claimed.

[Joint gate](../../tests/ym4_character_joint_gate.py), [matched step](../../tests/ym4_character_matched_step.py), [adaptive share](../../tests/ym4_character_adaptive_share.py). All three repeated local receipts byte-identical; all three checker blobs and all three expected receipt blobs matched local Git object hashes. Python integer research controls only; not native Rust proof-core integration. Hosted verification pending.

## Numerical and restart status

Verified prior Review84 archive manifest and both original-anchor SHA256 hashes. Concurrent one-thread BLAS runs completed: DR110 final affine minimum -0.004591893482826496, negative norm sum 0.06031719443387167, gap sum 0.2682131874261646, all seven indefinite. Restart SHA256 2a0dab597f7dcbed611421753ff4430708c96d3b33e18986a1bfb98c78883bff. Alternative dual step 0.003 from Review84, minimum -0.01143022774593995, pairing -0.9999999999999953, shifted pairing +29.17580124928147. Worse than historical best -0.009879655718234284; no strict separator. Restart SHA256 fb61500c053ed1494b1fbd1307eeb7e37aee53a595632af034d6574a58d410a3.

Reduced fifth-sweep checkpoint SHA256 3152b0c5bf2a2fde6ed5112e62628f506a911fe0e6f99d687532a9891c48db52 remains recorded, but its bytes are unavailable in the current runtime and library searches. Replay archive contains hashes, not arrays. No sixth sweep, no production adaptive weighting, no matched full-size PCG comparison performed. Recover the authenticated fifth-sweep array or regenerate from available source and earlier authenticated states before resuming.

Review85 replay archive SHA256 4fd3e949c646c5504e3b9123562a703c78518a5485877bc46dd24bedf6f4cd04, embedded manifest and ZIP integrity checked. Original-anchor restart files separate. Numerical scripts remain outside strict integer core. Production joint PSD, global harmonic C=11 and continuum mass gap OPEN.
