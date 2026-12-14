# Collective Brown sphere formula codebook — CIPC178–184

**2026-12-14. Research certificates, not a promotion of YM4-27S or the continuum mass gap.**
The numerical object is the original CIPC170 recentered field: 5,184 SU(2) gauge links on the periodic 6^4 lattice, 7,776 plaquettes, 64 crossing faces, 3,840 three-coordinate groups. The center/radius field SHA-256 is `47505e47ae3391469f406e5cdc2f612478c92df28668d402dec14c7a598a90c1`. Original archive preservation is [f663446](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/tree/f66344613bd0b7d740273f09c050c79da4b75603/docs/certificate-atlas/checkpoints/2026-12-14); the CIPC177 reference is [61f652a](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/tree/61f652ad97bd72b4169839c34fc957092866e7af/docs/certificate-atlas/checkpoints/2026-12-14). All new records refer to that source, not a replacement field.

## Read this first

The Brown sphere is a coordinate and collective reconstruction architecture; structural connectivity is not physical instantaneous transmission. Signed views are coordinate covariance, not necessarily a symmetry of a fixed gauge field. Exact rational center results are not interval enclosures of the exact nonlinear reference, and modular agreement in one direction pair is not a full Hessian identity check. Formula hypotheses, source order, signs, metric and coordinate registration travel with each certificate.

## Registered formulas

| ID | Formula / operation | Evidence and scope |
|---|---|---|
| BS178-SUPPORT | A_ij = OR_p(B_ip AND B_jp); B records plaquette group support | 14,745,600 ordered Boolean cells; 3,588,608 structural zero pairs; 3,782,272 possible unordered off-diagonal pairs; one connected component of 3,840 groups. Native hosted PASS, support only. |
| BS179-VIEW | Q = signed permutation of three coordinates, H_view = Q H Q^T, inverse registration Q^T H_view Q = H | 48 views per sphere, 2,304 paired views; 48,384 interval comparisons; unchanged metric-weighted floor 6214490015238/2^40. Native hosted PASS for selected groups 338/339. |
| BS180-CLASS | translation class = (s mod 3, ordered plane); retain individual U_p | All 58,320 within-class Wilson scalar intervals disjoint. Local exact integer diagnostic. |
| BS181-BANK | H_ambient = sum_p E_p^T K_type(U_p) E_p | Parameterized ordered quaternion derivatives, 93,312 gradient and 606,528 Hessian center comparisons; 21/21 reference-point chart intervals inside CIPC177 neighborhood intervals. Local diagnostic; no runtime speedup claim. |
| BS182-J | J = T + R X, T^T R = 0, R^T R = 27 I_192, X = -(DR)^(-1) DT | Exact structural identity; two-prime directional replay across 64 faces. T is the 15,552 by 11,520 Helmert embedding, R repeats one 3-vector on each face's 27 crossings, D is the constraint Jacobian. |
| BS182-METRIC | J^T J = G + 27 X^T X, G = T^T T | PSD metric addition of rank at most 192. |
| BS182-PULLBACK | rank(J^T A J - T^T A T) <= 384 | First-order pullback only. Omission of second-order chart curvature changed 4,320 of 7,776 mixed derivatives in both modular diagnostics. |
| BS183-ADJOINT | (DR)^T lambda = R^T g; B = A - sum_a lambda_a F_a''; h = g - D^T lambda | F original fixed-frame crossing constraints, g and A ambient action gradient/Hessian at reference. Requires F(0)=0, DR invertible and differentiable chart. R^T h = 0. |
| BS183-CURVATURE | K(u,v)_l = (Tu)_l cross (RXv)_l + (Tv)_l cross (RXu)_l at crossings; zero elsewhere; H[u,v] = (Ju)^T B(Jv) + h^T K(u,v) | Complete chain rule with chart curvature; two-prime 64-face checks; retains noncommuting quaternion order. |
| BS183-RANK | N = T^T B R + M + (1/2) X^T R^T B R; u^T M y = sum_l h_l dot ((Tu)_l cross (Ry)_l); H = T^T B T + N X + X^T N^T | rank(H - T^T B T) <= 384. Not rank <=384 relative to the original ambient core T^T A T. |
| BS183-SCHUR | B0 = T^T B T - m G; N_m = N - (27 m/2) X^T; U = [N_m,X^T]; K0 = [[0,I],[I,0]]; H - m J^T J = B0 + U K0 U^T | Conditional positivity test: if B0 is positive definite, the auxiliary K0^(-1)+U^T B0^(-1) U must have 192 positive, 192 negative, zero nullity. Certified core solver and real interval bounds OPEN. |
| BS184-LENS | P(t) = sum_(j=0)^59 c_j t^j mod p; lens k observes t=3k+1,3k+2,3k+3 for k=0..19 | Vandermonde determinant prod_(i<j)(t_j-t_i) nonzero for distinct t modulo p. 20 lenses uniquely recover 60 coefficients; 19-lens null control passed. Original [HyperBEHCS lens implementation](https://github.com/JesseBrown1980/HYPER-BECHS--the-third-set/blob/66dd5664c7d8ce2d0c58cd977bcb2f8c06707fa4/n-lens-v1/n_lens_flashlight_array_v1.py) (blob 201c2017ce2529cd1d9e5e12db44790e6ee4c2a6). |
| BS184-CRT | M = product p_i > 2 C; unique signed integer c in [-C,C] with given residues; c = r if r <= M/2 else r-M | 384 integer payloads (192 rational numerators, 192 denominators); 143 primes, M bit length 4,433, observed bound bit length 4,414. Exact recovery on original rational center, held-out prime 2147480527, no mismatches. The bound was measured from the direct source in this replay, not an a priori certificate for arbitrary fields. |

For BS183, the constraint acceleration in the ambient coordinates is R x_uv + K(u,v). Differentiating F(z)=0 yields D(R x_uv+K)+F''[Ju,Jv]=0; substituting the adjoint equation eliminates the explicit second-order solve from the scalar Hessian form. This is the complete modified-core reduction, not a claim that the original curvature disappears.

For BS184, each 192-element numerator and denominator vector is split into four 60-coordinate blocks, last block padded with 48 explicit zeros. Eight blocks total. The original Vandermonde row formula is used directly, with independent integer modular Newton interpolation. The complete CRT result is checked against exact rational coefficients computed by Cramer's rule on the original face matrices. The 19-lens control polynomial prod_(i=1)^57(t-i) is nonzero but vanishes on those 57 evaluation points. This distinguishes sufficient and insufficient observations.

## Execution and evidence index

- [Native CIPC178/179 hosted source bridge and Brown view acceptance](https://github.com/JesseBrown1980/Gitram-3/actions/runs/49394117635); [QNN source bridge](https://github.com/JesseBrown1980/Gitram-3/actions/runs/49394117428). Planner acceptance pending at the time of registration.
- [CIPC180 field class record](https://github.com/JesseBrown1980/Gitram-3/blob/7c3cb6d09b986ba5aea0cfb79efba57733c2eb0b/migration/CIPC180-BROWN-FIELD-CLASSES.md).
- [CIPC181 bank record](https://github.com/JesseBrown1980/Gitram-3/blob/7c3cb6d09b986ba5aea0cfb79efba57733c2eb0b/migration/CIPC181-OPERATOR-BANK.md).
- [CIPC182 rank record](https://github.com/JesseBrown1980/Gitram-3/blob/7c3cb6d09b986ba5aea0cfb79efba57733c2eb0b/migration/CIPC182-FULL-CHART-COLLECTIVE-RANK.md).
- [CIPC183 adjoint record](https://github.com/JesseBrown1980/Gitram-3/blob/7c3cb6d09b986ba5aea0cfb79efba57733c2eb0b/migration/CIPC183-ADJOINT-COLLECTIVE-REDUCTION.md) and [receipt](https://github.com/JesseBrown1980/Gitram-3/blob/7c3cb6d09b986ba5aea0cfb79efba57733c2eb0b/receipts/CIPC183-ADJOINT-FULL-CHART.hbp).
- [CIPC184 executed receipt](https://github.com/JesseBrown1980/Gitram-3/blob/b11863df2b9cf214243ec506ce74b02fb7bae25a/receipts/CIPC184-LENS-CRT-ADJOINT.hbp) and [archived diagnostic source](https://github.com/JesseBrown1980/Gitram-3/blob/b11863df2b9cf214243ec506ce74b02fb7bae25a/receipts/CIPC184-LOCAL-REPLAY.py.gz.b64.txt). Decode base64 then gzip; script SHA-256 dbd187a591569ce813ebede8045946cbab5b6d1326cda29e2791e776bb680bd6; gzip SHA-256 a6019d3c23c0658b5f30b2b05f5df577a8e693f82bb73d55d5ca4bbf1da52f76; receipt SHA-256 e481be69108742270c4f9e87b216f4c11d52de595bd28bae94a3c51fadbd7913. Run with authenticated FIELD-BALLS.hbp as its sole argument. Local integer diagnostic, four worker processes; native Rust replay not yet run.

## Parallel machine research queue (GitRAM 3)

The first lane inherits Brown sphere + original twenty-lens Vandermonde + exact adjoint + bounded CRT. Other independent lanes: Pascal signed path/covariance and Omega transforms (retain order), Q-PRISM Path 2 exact recovery with denominator/capacity proof, integer JL/Polar/Triple/Zeta candidate screening (not proof), QNN/STEER guidance (not acceptance), HBI/HBP authenticated checkpoints and independent Watcher. The authoritative source is never replaced by a lossy projection. Use [GitRAM 3](https://github.com/JesseBrown1980/Gitram-3)'s checkpoint-first admission with a 20-job budget; no automatic dispatcher exists. Do not restart protected jobs or duplicate accepted checkpoints.

Next mathematics: reconstruct native face adjoint residues independently, derive a source-bound real interval enclosure for lambda and X, carry the modified core B and signed metric through the bordered Schur inertia test, verify neighborhood positivity and only then investigate transfer uniformly over scales. A finite-field residue does not determine real sign. No continuum promotion.

Machine-readable formula status: [COLLECTIVE-FORMULA-REGISTRY.hbp](COLLECTIVE-FORMULA-REGISTRY.hbp).
