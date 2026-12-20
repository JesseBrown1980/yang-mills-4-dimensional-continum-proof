# December 16 harmonic research reconciliation

Reviews 52–57 and exact radius-budget refinement: independent signed path census; formal harmonic lower bound C_h >= 10.310612; exact N=32 compensated-grid obstruction; 1,070,640 regenerated integer stencil coefficients; 13/13 local all-colour inequalities at one rational vertex; six reusable inverse enclosures and a continuous angular cube at C_h=11. Inheriting Review 57's local constants, the certified sup-norm angular radius improves from 1/16384 to 1/8267 by exact monotone integer budget search. These are leading-order harmonic and restricted-domain research results, not a background-uniform nonlinear coercivity theorem. Regional binary factors and full regional scripts remain separately supplied, not yet tracked. Full momentum coverage, realizability/finite-angle transfer, non-harmonic control, YM4-27S, YM4-27, Q07/Q08 and Q10 remain OPEN. Original 141 proof nodes unchanged.

## Source-linked records

- [HARMONIC:SIGNED-PATH](../../reviews/52-SIGNED-PATH-REVIEW-AND-CONSTANT-FIELD-SLOPE-2026-12-15.md): HOSTED_REVIEW52_INTEGER_CENSUS_PASS_RESTRICTED_DOMAIN_INHERITED
- [HARMONIC:LOWER-WITNESS](../../reviews/53-HARMONIC-MAGNETIC-SLOPE-2026-12-16.md): HOSTED_EXACT_FORMAL_LOWER_BOUND_10_310612_GLOBAL_UPPER_OPEN
- [HARMONIC:POSITIVE-GRID](../../reviews/54-POSITIVE-FOURIER-GRID-HARMONIC-20261216.md): LOCAL_EXACT_INTERPOLATION_IDENTITY_ONLY
- [HARMONIC:N32-OBSTRUCTION](../../reviews/55-HARMONIC-COMPENSATION-OBSTRUCTION-20261216.md): LOCAL_EXACT_COUNTERCERTIFICATE_COMPENSATED_GRID_ONLY
- [HARMONIC:SOURCE-REPLAY](../../reviews/56-PACKED-HARMONIC-REPLAY-20261216.md): LOCAL_FULL_INTEGER_STENCIL_REPLAY_1070640_ENTRIES_ONE_VERTEX_13_PSD
- [HARMONIC:REGIONAL](../../reviews/57-HARMONIC-REGIONAL-INVERSE-ENVELOPE-20261216.md): LOCAL_ALL_COLOUR_ANGULAR_CUBE_C11_EXTERNAL_FACTORS_REPLAY_PENDING

## Exact radius budget refinement

Review 57 establishes the local floor 99/100 in its fixed congruence and the perturbation bound L r + c2 r^2 + sum K_p(B_p r+91 R_p r^2)^2, with constants in the source. Every coefficient is nonnegative. At r=1/8267 the rational loss is 4623860877439209/4670805151337521 < 99/100; at 1/8266 the sufficient test fails. Monotonicity proves 8267 is the least accepted positive integer denominator for this inherited envelope, not the maximal actual region. Radius expands by 16384/8267; no new momentum derivatives or nonlinear bounds asserted. [Integer checker](../../tests/ym4_region_budget_refine.py) · [receipt](EXPECTED-HARMONIC-RADIUS-REFINEMENT-20261216.hbp). Source SHA256 fdd432e9e007c59d5220f8675d937d51668f9ffb3e6b06651ac5262b4dfd6f85; receipt SHA256 df0e89c440f8a5f826c21170aeedd9830f2a24230eba27034845cf24347df28e. The underlying regional bundle SHA256 8c1bebe5e29516b6c3fdbe1a9b27d2f439e64a326cd077832d1fa56e80430775 was rechecked against its internal manifest locally. External input replay is still separate from hosted CI.

## Lifecycle and next gates

4D PR247 merged at b1194b02835e4aa160d604876c2f7c6b12261194 after 9/9 checks; finite companion PR369 merged at 2a24acd3faa8495e4b07e34594bc88f038aca76d after 4/4 checks. Shared arithmetic blobs of PR248 matched the merged parent exactly; branch histories reconciled without dropping commits. Prior PR248 head 86a4f514ce2920c4f91825c44b78e78efb340341 passed 9/9 hosted checks; fresh checks required for this update. Next: larger regional certificates or varying inverse envelope, full cover, independent D3L/D3M, finite-angle nonlinear and source part, multiscale contraction. No finite spectrum changes, proof-node promotion, or continuum claim.
