# Review 46 — H_aug at non-Abelian minimizers: the outward sweep proves each background, the square split needs edge corrections, and a uniform rule must be gauge covariant

**Status:** AI research review (Claude, proof seat, December 7, 2026). Floating-point numerics. **Not a certificate.** This follows review 44 and D3O, which carried the square split of H_aug at the two Abelian (staggered) D3F fixtures. Here the backgrounds are the two non-Abelian minimizers gopt_v4 and nl_covrand7 (period-2 fields, block size b = 3). The question is which corrections the split needs on the way to YM4-27S, the background-uniform single step.

**Summary.**
- **The operator has room.** At both non-Abelian minimizers the weighted floor of H_aug is 0.032 at t = 1 and 0.025 at t = 11/10: the flat floor to 1.5 %. The magnetic-moment term costs 0.0004–0.0005.
- **The outward ternary sweep proves the bound per background.** This is the user's construction: block Schur elimination by l1 shells from a centre, each ternary step moving one axis by − or +. It gives Re(W H_aug W⁻¹) ⪰ 1/150 at t = 11/10 from all 16 centres of the 2⁴-block torus at both minimizers, with no fitted corrections. The smallest pivot is 0.0474.
- **The square split needs edge corrections.** The most general corner corrections stall at −1.54·10⁻³ (m = 1/300, gopt_v4 block 0). Adding small edge corrections (zero-sum over the six squares sharing an edge) closes it at +8.5·10⁻⁵.
- **Non-covariant rules do not transfer.**
  - A shared corner-plus-edge set for both minimizers stalls at −3.9·10⁻⁴.
  - A rule linear in the block field strength closes both minimizers at block 0 (+9.7·10⁻⁵). Unchanged, it fails on the D3F fixtures (−1.3 to −2.4·10⁻²) and on other blocks of the same minimizer (to −3.9·10⁻²). Its colour-mixing shared part is tied to one block's frame.
- **The gauge-covariant rule transfers, but is not finished.** It has colour-blind shared parts and field-linear colour structure. After 20 iterations on six training sets (worst −7.7·10⁻⁴), it reaches −5.9·10⁻⁴ on held-out gopt_v4 block 2 and −1.2·10⁻⁴ on the held-out δ = 1/36 fixture. It fails on nl_covrand7 block 2 (−1.0·10⁻²).

## 1. The backgrounds

| field | stationarity max\|∇J\| | largest face multiplier | block field strength \|f\| per plane (max over blocks) |
|---|---|---|---|
| gopt_v4 | 1.9·10⁻⁶ | 1.20 | 0.022 in all six planes |
| nl_covrand7 | 2.2·10⁻⁸ | 1.46 | 0.021 in (0,1), (0,2), (0,3); 0.015, 0.011, 0.015 in (1,2), (1,3), (2,3) |
| D3F δ = 1/30 (reference) | 1.1·10⁻¹¹ | 0.60 | 0.022 in (0,1) only |
| D3F δ = 1/36 (reference) | 1.5·10⁻¹¹ | 0.50 | 0.019 in (0,1) only |

The block field strength f_{Y,q} is the mean over the 81 plaquettes of plane q based in block Y of the plaquette's log vector (angle × axis). Both minimizers are in block tree gauge: tree links ≤ 5·10⁻⁸, other internal links ≤ 0.064, crossing links up to 0.50. So all plaquettes in a block share one colour frame. Every plaquette angle sits at the admissibility bound 0.0666 in every plane.

In review 44's language: the D3F fixtures have flux in one plane and one colour direction, so the magnetic-moment term is U(1)-like. These minimizers have flux of the same size in all six planes, in colour directions that do not commute.

## 2. The global floor: the operator has room

`46-gfloor2.py` assembles H_aug on the whole Mc = 2 torus (11,520 block dofs) as sparse link-space Hessians, with the 64 analytic face Hessians and the face right-inverse multipliers of review 44. It agrees with aug_fast's H_aug on a random vector to 2.9·10⁻⁸ (gopt_v4) and 3.5·10⁻⁹ (nl_covrand7) relative. LOBPCG with the H0⁻¹ preconditioner then gives λ_min(Re(W H W⁻¹)), with W = t^dist(·, block 0) on that torus:

| operator | gopt_v4, t = 1 | gopt_v4, t = 11/10 | nl_covrand7, t = 1 | nl_covrand7, t = 11/10 |
|---|---|---|---|---|
| H_aug | 0.032429 | 0.024564 | 0.032446 | 0.024578 |
| H_ref | 0.032902 | 0.025037 | 0.032844 | 0.024943 |
| flat H0 (t = 1) | 0.032644 | | 0.032644 | |

The flat value is the k = (π, π, π, π) Bloch mode of the Mc = 2 torus. At both minimizers the floor is the flat floor to within 1.5 %. The magnetic-moment term lowers it by 0.00047 (gopt_v4) and 0.00040 (nl_covrand7). Every square-split certificate with corner sums −m·I needs m below this floor. The targets are m = 1/150 = 0.0067 and m = 1/300 = 0.0033, a factor of 4 to 7 below it.

**How far the decay goes.** At gopt_v4 the weighted floor of H_aug is 0.0324, 0.0246, 0.0058, −0.0270, −0.0794 at t = 1, 1.10, 1.16, 1.22, 1.28 (H_ref: 0.0329, 0.0250, 0.0062, −0.0265, −0.0788). The accretivity ceiling of this weighted bound is t ≈ 1.17 per block. That is the fastest decay this Combes–Thomas method can certify here, about 15 % per block; the true decay of H_aug⁻¹ may be faster (review 24 measured 0.9–1.4 e-folds per cell for the interface state of H_aug − ½H_ref, a different operator).

**The outward ternary sweep (user's construction).** `46-outward.py` assembles A = Re(W H_aug W⁻¹) − m·I densely on the Mc = 2 torus and eliminates it shell by shell outward from the centre block. Each ternary step moves one axis by − or + (the two non-staying moves of the triadic one-bit loop), so shell r is the set of blocks at l1 distance r. Each shell's Schur complement is passed outward, and A ≻ 0 if and only if every shell pivot is positive definite. At t = 11/10, m = 1/150:

| shell (blocks) | gopt_v4 pivot λ_min | nl_covrand7 pivot λ_min |
|---|---|---|
| 0 (1) | 0.3393 | 0.3393 |
| 1 (4) | 0.0968 | 0.0966 |
| 2 (6) | 0.0826 | 0.0825 |
| 3 (4) | 0.0513 | 0.0515 |
| 4 (1) | 0.0479 | 0.0478 |

Every pivot is positive, so in floating point Re(W H_aug W⁻¹) ⪰ 1/150 at both minimizers on this torus, with no fitted corrections. Repeating the sweep from **every one of the 16 centres** gives the same picture: the smallest pivot over all centres is +0.04739 at gopt_v4 (centres 7 and 8; per-centre minima 0.0474–0.0479) and +0.04758 at nl_covrand7 (per-centre minima 0.0476–0.0478). The message passed outward has largest eigenvalue 6.96–7.07 at every shell. It is a non-local object (it depends on the field throughout the eliminated region), which is why this construction certifies one background at a time. On the 2⁴ torus, + and − reach the same block, and a dense sweep on larger tori exceeds this machine's memory beyond about 16 blocks.

Scope of this check: the Mc = 2 torus is the k = 0 sector of the M = 4 tiling; the other Bloch sectors were not computed.

## 3. Corner corrections alone stall

The square pieces are review 44's: G_aug[p] for the six squares at block 0, gradient-attributed multipliers, coarse-link transport, five weight patterns at t = 11/10, margin μ = 10⁻⁴. The raw pieces at gopt_v4 are negative in every plane (−0.042, −0.043, −0.029, −0.043, −0.032, −0.031), and at nl_covrand7 likewise (−0.041 to −0.027).

`46-fit6.py` fits the most general corner corrections: one symmetric 720 × 720 matrix per corner (p, u), all colours coupled, sum −m·I. That contains review 42's colour-blind form and review 44's two-class Hermitian form. At gopt_v4 block 0, m = 1/300, warm-started from the review 44 fit:

| L-BFGS iteration | smallest eigenvalue over the 30 pieces |
|---|---|
| start | −8.87·10⁻³ |
| 12 | −3.50·10⁻³ |
| 21 | −2.46·10⁻³ |
| 31 | −2.07·10⁻³ |
| 51 | −1.59·10⁻³ |
| 54 | −1.54·10⁻³ |

The last 20 iterations gained 5·10⁻⁴. Lowering m to 0 would add only m/24 = 1.4·10⁻⁴ per corner. At the stall every one of the 30 pieces is negative (−2.5·10⁻⁴ to −1.54·10⁻³). The lowest modes spread over all four corners and all three colours. In them the magnetic part is −1.2·10⁻³ to −7.3·10⁻³, and the corrections give back most but not all of it. The worst pattern is (1, −1) in every plane, where the weighting also makes the H_ref part negative (cosh(η(a_w − a_u)) is not a positive kernel).

## 4. Edge corrections close it

**The new freedom.** Each edge (Y, Y + e_μ) of the block lattice lies in six squares: three planes containing μ, two positions each. A correction O on the off-diagonal block (u, w) of a square piece, with O^T at (w, u), cancels in the sum over squares if the six squares sharing the edge use corrections that sum to zero. Inside a weighted piece the edge block carries the factor c_σ[u, w] = cosh(η σ_μ). That factor depends only on the edge and the centre, so it is the same in all six squares, and the identity Σ pieces = Re(W H W⁻¹) − m still holds. Edge corrections contain every re-split of the face multipliers among the six squares, since a face term lives on one edge.

`46-fit8.py` adds 24 general 720 × 720 edge corrections (4 edges × 6 planes, translation-invariant, six-term sums zero per direction) to fit6's corners. It uses review 39's resumable L-BFGS with float32 curvature pairs (scipy's L-BFGS-B ran out of memory at 25 M variables).

At gopt_v4 block 0 (the only block evaluated for this set), m = 1/300, from fit6's stall point:

| iteration | smallest eigenvalue |
|---|---|
| start (edges zero) | −1.544·10⁻³ |
| 5 | −9.63·10⁻⁴ |
| 10 (resumed run) | −1.23·10⁻⁴ |
| 17 | +8.5·10⁻⁶ |
| 25 | **+8.53·10⁻⁵** |

**The edge corrections are small.** Largest entry 2.6·10⁻⁴, Frobenius norm 0.004 to 0.009 per edge, against corner corrections with largest entry 0.20. They are 20–50 % colour-isotropic and 30–70 % colour-antisymmetric. The antisymmetric part leans toward the square's own plane field direction in five of six planes: plane (0,2) has f̂ = (−0.33, 0.60, 0.73) and antisymmetric weights (0.55, 0.89, 1.00) by colour; plane (1,3) has f̂ = (0.91, 0.37, 0.18) and weights (1.00, 0.65, 0.39). The corner corrections are 96 % colour-isotropic.

## 5. Transfer, a shared set, and field-dependent corrections

**The single-field set does not transfer.** The corner-plus-edge set that closes gopt_v4, applied unchanged to nl_covrand7 block 0, gives −3.6·10⁻²: nearly the raw deficit.

**One shared set for both minimizers stalls.** Fitting one translation-invariant corner-plus-edge set to both minimizers jointly (`46-fit8.py`, two fields, 60 pieces), from the gopt_v4 set:

| iteration | smallest eigenvalue (both fields) |
|---|---|
| start | −3.60·10⁻² (nl_covrand7) |
| 7 | −3.30·10⁻³ |
| 23 | −9.07·10⁻⁴ |
| 47 | −4.11·10⁻⁴ (gopt_v4 −3.94·10⁻⁴, nl_covrand7 −4.11·10⁻⁴) |
| 49 | −3.90·10⁻⁴ (no further progress) |

**A rule linear in the block field strength closes both (at block 0).** `46-fit9.py` makes the corrections functions of the field:

- corner (p, u) acting on block Y: D = D_sh[p,u] + Σ_q [f̂_{Y,q}]_× ⊗ C[q,p,u], with C antisymmetric 240 × 240;
- edge (p, k) on blocks (Y, Y + e_μ): O = O_sh[p,k] + Σ_q [f̂_{Y,q}]_× ⊗ E[q,p,k];
- f̂ = f/0.022, the block field strength of §1 in the block's tree-gauge frame, and [v]_× the cross-product matrix on colour.

The constraints are linear and field-independent: Σ D_sh = −m·I, Σ_{p,u} C[q] = 0 for every q, and the six-term edge sums of O_sh and E[q] vanish per direction. So for **every** background the 24 corner corrections at each block sum to −m·I and every edge's six corrections sum to zero, and Σ pieces = Re(W H_aug W⁻¹) − m holds identically. The rule reads only the block's own field.

From the stalled shared set (C = E = 0), trained on block 0 of both minimizers:

| iteration | gopt_v4 | nl_covrand7 |
|---|---|---|
| start | −3.73·10⁻⁴ | −3.90·10⁻⁴ |
| 8 | −1.83·10⁻⁴ | −1.93·10⁻⁴ |
| 13 | −6.88·10⁻⁵ | −4.56·10⁻⁵ |
| 19 | +5.8·10⁻⁶ | +1.84·10⁻⁵ |
| 28 | **+9.67·10⁻⁵** | **+9.78·10⁻⁵** |

The field-linear parts stay small (largest C entry 3.0·10⁻⁵, largest E entry 4.9·10⁻⁵, against shared corrections of order 0.2). Caveat: with six planes of flux at each field, the field-linear part can represent any colour-antisymmetric structure at each field, so with two training fields it can fit each almost separately. Agreement on two fields is not evidence of uniformity by itself.

**Held out: the D3F fixtures fail.** The same rule, unchanged, on the Abelian fixtures (flux in plane (0,1) and colour 0 only):

| fixture | block 0 | block 16 |
|---|---|---|
| δ = 1/30 | −1.82·10⁻² | −2.37·10⁻² |
| δ = 1/36 | −1.30·10⁻² | −1.91·10⁻² |

That is about half of the fixtures' raw deficit (−0.044, −0.036). A rule trained only on six-plane flux does not cover one-plane flux.

**Held out: other blocks of the same minimizer fail too.** The rule was trained at block 0 only. Unchanged, at other base blocks of gopt_v4:

| base block | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| smallest eigenvalue | −2.55·10⁻² | −1.80·10⁻³ | −2.54·10⁻² | −3.84·10⁻² | −3.88·10⁻² |

The cause is structural. The shared parts D_sh, O_sh of fit9 are general 720 × 720 matrices that mix colours, so they are tied to block 0's colour frame. A rule meant for every block of every background must commute with a colour rotation of the block: its field-independent part must be kron(I₃, A), and colour structure may enter only through the field.

**The gauge-covariant rule (`46-fit10.py`).** The same form, with the field-independent parts restricted to D_sh = kron(I₃, A[p,u]) and O_sh = kron(I₃, B[p,k]), with A, B 240 × 240. The constraints are those of fit9. The warm start is fit9's set projected onto its colour trace. Training: blocks 0 and 1 of both minimizers and both classes of the δ = 1/30 fixture (six sets, 180 pieces), m = 1/300:

| L-BFGS iteration | gopt_v4 b0 / b1 | nl_covrand7 b0 / b1 | δ = 1/30, both classes |
|---|---|---|---|
| start (projection) | −1.81 / −1.77·10⁻² | −1.18 / −1.15·10⁻² | −2.06·10⁻² |
| 4 | −3.10 / −2.74·10⁻³ | −4.91 / −3.55·10⁻³ | −3.81·10⁻³ |
| 13 | −1.29 / −0.59·10⁻³ | −1.45 / −1.51·10⁻³ | −9.7·10⁻⁴ |
| 20 | −5.5 / −3.8·10⁻⁴ | −7.7 / −7.5·10⁻⁴ | −4.7·10⁻⁴ |

Two signs of covariance appear at once. Blocks 0 and 1 of each minimizer, which the fit9 rule treated very differently, track each other. The two fixture classes give identical values at every iteration, as flux reversal requires.

**Held out, at iteration 20** (rule unchanged):

| held-out set | smallest eigenvalue |
|---|---|
| gopt_v4 block 2 | −5.9·10⁻⁴ (at training level) |
| δ = 1/36, blocks 0 and 16 | **−1.16·10⁻⁴** (better than the trained δ = 1/30) |
| nl_covrand7 block 2 | −1.0·10⁻² (fails) |

This is the first rule in this review that carries over to data it was not trained on, including the held-out fixture, which is a different regime (one-plane Abelian flux). It has not yet closed on its own training set: at the 2-hour box it was still gaining about 6·10⁻⁵ per iteration. nl_covrand7 block 2 fails although its block field strengths are within a few per cent of blocks 0 and 1 (§1 data in `46-results.json`). So the missing ingredient is not in the field-linear terms. The likeliest candidate is the edge transporter: kron(I₃, B) assumes that the transported colour frames of Y and Y + e_μ coincide, while the mean crossing-link rotations differ from block to block (0.005–0.27 rad at these fields). A run with nl_covrand7 block 2 added to training was started from the iteration-20 set and is not reported here.

## 6. What this means

1. **At any single background tried, the bound has room, and the outward sweep proves it without fitting.** At both non-Abelian minimizers the floor is the flat floor to 1.5 %. The user's outward ternary sweep certifies Re(W H_aug W⁻¹) ⪰ 1/150 from every centre of the 2⁴-block torus, with smallest pivot 0.047. That is far above the Cholesky shifts D3K and D3O certify with (2⁻¹⁴ and 2⁻¹⁵). An integer certificate in D3O's format would need the dense 11,520-dimensional elimination in balls: feasible, but it covers one torus size and one field per run.
2. **The square split is lossy at non-Abelian backgrounds, and edge corrections are the missing freedom.** Corner corrections alone, in their most general form, stall at −1.5·10⁻³. Edge corrections close a single field at block 0. They are small, and their colour-antisymmetric part leans toward the plane's field direction. Any certificate in the D3K/D3O family that is meant to cover non-Abelian backgrounds should carry them; their bookkeeping is one exact zero-sum per edge direction.
3. **A uniform rule must be gauge covariant, and covariance is what made held-out transfer appear.** Non-covariant rules (fit9) passed their training data and failed everywhere else, down to −3.9·10⁻² on other blocks of the same field. With colour-blind shared parts and field-linear colour structure, held-out blocks and a held-out fixture land at training level. The rule is not finished: it has not closed its training set, and one held-out block fails. The next ingredient to test is the parallel transporter on edges.
4. **For YM4-27S.** The uniform single step needs a correction rule whose input is a bounded neighbourhood of the field. Nothing in this review establishes one. What it does establish is the shape such a rule must have (corner plus edge terms, gauge covariant, odd parts linear in F), and that the floor it would have to certify is far above the target at both minimizers.
5. **Scope.** Floating point throughout. Two non-Abelian minimizers (period 2, Mc = 2) and the two D3F fixtures. Square pieces at base blocks 0, 1, 2 only. The sweep is on the 2⁴-block torus only (the k = 0 sector of the M = 4 tiling). Nothing here is uniform over backgrounds, and nothing concerns the continuum.

## Sources

Reviews 19, 24, 39, 42, 44, D3K (43), D3O (45); the triadic one-bit loop (Jesse-Daniel-Brown-Triadic-One-Bit-Loop) and RIME Law 4 for the ternary sweep. Scripts: `46-fstrength.py`, `46-gfloor2.py`, `46-outward.py`, `46-fit6.py`, `46-fit8.py`, `46-fit9.py`, `46-fit10.py`, `46-allbases.sh`; the square pieces are built by review 44's `44-haug_sq.py` (build mode, split grad). Results: `46-results.json`.
