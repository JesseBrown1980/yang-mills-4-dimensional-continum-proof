# Review 39 — Torus mode of the transported rule: one correction set passes every test field at t = 11/10

**Status:** AI research review (Claude, proof seat, December 4–5, 2026). Floating-point numerics. **Not a certificate.** It carries out step 3 of review 38 (torus mode), as agreed with the user.

**Summary.**
- Review 38's transported rule extends to the weighted (torus-mode) square split of review 35 without change. The rule and the weight are both block-diagonal, and the weight is a scalar on each block, so they commute. Residual-gauge covariance carries over: spectra change by about 1.5·10⁻¹⁵ under a random residual gauge.
- One flat set of diagonal corrections, shared by all five weight patterns, keeps every square piece of Re(W H_ref(U) W⁻¹) − m positive at **t = 11/10, m = 1/150**. This holds on all five periodic test fields (480 pieces each) and at single blocks of three non-periodic fields. Three of the periodic fields and all of the non-periodic fields were never used in the fit.
- Lowering m by Δm raises every piece by exactly Δm/24. So these corrections pass on every tested field for **m ≤ 1/137.8**. The flat certificate D2S reaches 1/80. Taking the backgrounds into account costs a factor of about 1.7 in the weighted inverse bound (80 → about 138). The true weighted floor moves by only about 1% (review 34), so the loss lies in the certificate's structure, not in the physics.
- If it can be made uniform and exact, this is the signed background locality bound that review 34 found missing. Its rate is ln(11/10) ≈ 0.095 per coarse step, against 0.0022 for D3N.

## 1. The torus-mode pieces on a background

Review 35 writes the Hermitian part of the weighted flat operator as a sum of square pieces. For the ℓ¹ torus distance from any centre y, a step along axis i changes the distance by σ_i ∈ {±1, 0}, so each square sees one of five patterns (σ_i, σ_j) ∈ {(1,1), (1,−1), (1,0), (0,1), (0,0)}. With review 38's transport, the piece of square (X, p) in pattern σ is

  A_{p,σ}(U) = C_σ ∘ (k̃ᵀk̃) + blockdiag_u (I₃ ⊗ D_{p,u}),  k̃ = k_p(U) · blockdiag_u R_{X_u}(U)ᵀ,

where:
- C_σ[u, v] = cosh(ln t · σ·(loc_v − loc_u)) on the 4 × 4 block pattern of the square;
- k_p(U) is the 243 × 2880 plaquette map of the square in orthonormal Zb coordinates;
- R_X(U) is Ad of X's normalized crossing mean on the crossing links of each face (review 38 §4).

The D_{p,u} are 24 symmetric 240 × 240 corrections that sum to −m·I. They are the same for every square and every pattern.

**Why the identity survives.** R_X depends only on block X. The 24 squares containing X therefore contribute R_Xᵀ(I₃ ⊗ Σ D)R_X = −m·I. The weight W = t^dist(·, y) is a scalar on each block, so it commutes with blockdiag R. Hence, for the field U on the M = 4 torus and every centre y,

  Re(W H_ref(U) W⁻¹) − m·I = Σ_{X, p} τ_X(A_{p, σ(X, p, y)}(U)).

If all 480 pieces of a period-2 field (16 classes × 6 planes × 5 patterns) are PSD, then Re(W H_ref W⁻¹) ⪰ m on that field for every centre, and ‖W H_ref⁻¹ W⁻¹‖ ≤ 1/m.

**Covariance.** Review 38's argument applies piece by piece, because C_σ multiplies whole 720 × 720 blocks and S_X acts within blocks. So A(U^g) = Sᵀ A(U) S.

## 2. Flat torus corrections do not transfer, even transported

Review 35's flat torus-mode corrections (m = 1/80, margin 10⁻⁴), transported, on all 480 pieces:

| field | θ_max | min λ | negative pieces |
|---|---:|---:|---:|
| flat | 0 | +5.3·10⁻⁵ | 0 |
| tiled worst field | 0.0333 | −7.2·10⁻⁴ | 196 |
| gopt_v4 | 0.0333 | −1.71·10⁻³ | 392 |
| gopt_v4_d60 | 0.0167 | −4.5·10⁻⁴ | 184 |

In flat mode (review 38), the transported robust corrections already passed the tiled and gopt_v4_d60 fields with no fitting. In torus mode they fail on all three backgrounds, and by far more than a shift of m can absorb.

## 3. Fitting one shared correction set

The method is L-BFGS on Σ ‖(A − μ)₋‖²_F over the fit fields' 480 pieces per field, in the affine set Σ D = −m·I, with μ = 10⁻⁴. Each piece is first tested exactly by a Cholesky factorization of A − μ. Only pieces that fail it go to a partial eigensolver.

| stage | fit fields | m | min λ over fit fields |
|---|---|---|---|
| start (review 35's flat torus-mode corrections, transported) | gopt_v4 | 1/100 | −1.78·10⁻³ |
| after 4 steps | gopt_v4 | 1/100 | −3.5·10⁻⁴ (stalling) |
| re-projected to the lower m | gopt_v4 | 1/150 | −2.1·10⁻⁴ |
| after 17 more steps | gopt_v4 | 1/150 | **+1.6·10⁻⁵** |
| after 10 more steps | gopt_v4 + tiled | 1/150 | **+2.4·10⁻⁵** |

Lowering m from 1/100 to 1/150 lifts every piece by only 1.4·10⁻⁴. The rest of the improvement comes from the fit.

The run needed a resumable optimizer. Background jobs here stop at two hours, and restarting scipy's L-BFGS loses its curvature pairs and re-evaluates the start point (about an hour per restart on two fields). `39-torus_lbfgs.py` stores the iterate, f, g and the last six (s, y) pairs. It also exits before an evaluation that would overrun the time box. On a toy objective of the same squared-negative-part form, it was checked against scipy, including the resume path.

## 4. Results on the periodic fields

Exact smallest eigenvalue of every piece (`eigh`, lowest eigenvalue only), m = 1/150, t = 11/10:

| field | θ_max | role | fit on gopt_v4 only | joint fit (gopt_v4 + tiled) |
|---|---:|---|---:|---:|
| gopt_v4 | 0.0333 | fitted | +1.60·10⁻⁵ | +2.45·10⁻⁵ |
| tiled worst field | 0.0333 | held out, then fitted | −3.94·10⁻⁵ (8 negative) | +6.45·10⁻⁵ |
| nl_covrand7 (covariant-worst field from a random start) | 0.0333 | **never fitted** | +9.56·10⁻⁵ | **+9.33·10⁻⁵** |
| gopt_v4_d60 | 0.0167 | never fitted | +9.57·10⁻⁵ | **+9.34·10⁻⁵** |
| flat | 0 | never fitted | +9.59·10⁻⁵ | **+9.36·10⁻⁵** |

Per pattern, on the joint fit:

| field | (1,1) | (1,−1) | (1,0) | (0,1) | (0,0) |
|---|---:|---:|---:|---:|---:|
| gopt_v4 | 2.45·10⁻⁵ | 5.30·10⁻⁵ | 1.00·10⁻⁴ | 9.42·10⁻⁵ | 1.00·10⁻⁴ |
| tiled | 6.45·10⁻⁵ | 8.90·10⁻⁵ | 1.00·10⁻⁴ | 1.00·10⁻⁴ | 1.00·10⁻⁴ |
| nl_covrand7 | 9.62·10⁻⁵ | 9.33·10⁻⁵ | 1.00·10⁻⁴ | 1.00·10⁻⁴ | 1.00·10⁻⁴ |
| flat | 1.00·10⁻⁴ | 9.36·10⁻⁵ | 1.00·10⁻⁴ | 1.00·10⁻⁴ | 1.00·10⁻⁴ |

The objective only sees pieces below μ. So the fit lowers every pattern that has room to exactly μ and spends the room on the diagonal patterns. The fields that are hard for this rule (gopt_v4, tiled) are hard in (1,1). On the milder fields the minimum is the flat one: plane (2,3), pattern (1,−1), 9.36·10⁻⁵.

## 5. Non-periodic fields and residual gauge (single blocks)

`39-sq_torus_block.py` builds the six squares at one base block of any M = 4 field, from that block's own coarse links. It forms all 30 torus pieces (6 planes × 5 patterns) and, optionally, applies a Haar-random h_X in every block.

| field | block | θ_max | largest coarse-link angle | min λ over 30 pieces |
|---|---:|---:|---:|---:|
| tiled worst field (consistency) | 0 | 0.0333 | 0.250 | 6.456·10⁻⁵ |
| non-periodic review-27 field | 0 | 0.0333 | 0.209 | 9.334·10⁻⁵ |
| same, random residual gauge | 0 | 0.0333 | 3.078 | 9.334·10⁻⁵ (spectra changed by 1.5·10⁻¹⁵) |
| non-periodic review-27 field | 128 | 0.0333 | 0.210 | 9.343·10⁻⁵ |
| adversarial adv_Ustar_30 | 0, 85 | 0.0333 | 0.028 | 9.357·10⁻⁵ |
| adversarial adv_Ustar_36 | 0 | 0.0278 | 0.024 | 9.357·10⁻⁵ |
| flat, random residual gauge | 0 | 0 | 3.119 | 9.357·10⁻⁵ (spectra changed by 1.4·10⁻¹⁵) |

The tiled block-0 plaquette maps agree with the all-squares file to 0 (bit for bit). As in review 38, the adversarial fields have small coarse links, so they mainly show that the transport does no harm. The informative tests are the periodic held-out fields and the gauge check.

## 6. Reading

1. **The transported rule works in torus mode.** One correction set, fitted on two fields, passes every field tested. That includes an independent worst-case field and fields with a very different coarse-link geometry. The exact covariance makes the result a statement about gauge-invariant local data.
2. **What it costs.** Lowering m by Δm raises every piece by exactly Δm/24. So the joint corrections pass on all fields for m ≤ 1/150 + 24 · 2.45·10⁻⁵ = 1/137.8. That is a weighted inverse bound of about 138 at rate ln(11/10), against 80 for the flat D2S certificate.
3. **Where the loss is.** Review 34 measured the true weighted floor at η ≈ 0.1 as 0.0234 (flat) and 0.0231 (H_aug at the tiled field). The square split with shared diagonal corrections captures 0.0125 of the flat value (D2S) and about 0.0073 on backgrounds. The background moves the true floor by about 1% but moves this certificate's reach by about 40%. More freedom in the split is the obvious remedy, for example redistributing the edge blocks among the six squares that share them (review 35 §4).
4. **Rate.** D3N's certified background rate is 0.0022 per coarse step. These numbers support a signed background rate of 0.095, about 43 times faster. That is roughly the order-0.1 rate that review 35 set as the target for a multiscale argument at fixed b = 3.

## 7. Limits

- Floating point throughout. The margins are small: 2.45·10⁻⁵ on gopt_v4 at m = 1/150. An exact certificate needs a rounding margin. Lowering m to 1/170 raises every piece by 3.3·10⁻⁵, which would give at least 5.7·10⁻⁵ on every field tested (D2S's torus file was rounded at a margin of 5.5·10⁻⁵).
- Finitely many fields. All squares of five period-2 fields, and single blocks of three non-periodic fields. The bound is not shown to be uniform over the admissible domain; that is the uniformity lemma of review 38 §6.2.
- The operator is H_ref(U) on Z. The D3 relative floor H_aug ⪰ ρ·H_ref, β, the multiscale use and the continuum remain OPEN.

## 8. Next steps

1. **Exact check at fixtures.** Round the corrections at a lowered m (about 1/170) and run a D2S-style integer check of all 480 transported torus pieces at a fixed field (gopt_v4 or tiled). The transports need rational approximations of the coarse-link rotations, with a small Lipschitz allowance.
2. **Uniformity lemma.** In a residual gauge adapted to the square, bound λ_min(A_{p,σ}(U)) from below by μ_{p,σ} − C·(fine curvature, coarse holonomy, crossing-link spread)², with explicit C.
3. **Raise m.** The optimizer state is saved, so the joint fit can resume at a higher m (1/120) or with edge-block freedom. That freedom would test whether the gap to the true weighted floor is mainly structural.

## Sources

Reviews 34, 35, 36, 37 and 38; the VOL14-D2S note and checker; D3N. Scripts in this archive:
- `39-transported_torus.py`: torus-mode pieces, evaluation, and the scipy L-BFGS fit;
- `39-torus_lbfgs.py`: the resumable L-BFGS used for the joint fit;
- `39-sq_torus_block.py`: single-block torus pieces on any field, with the residual-gauge test and the consistency check against the all-squares file.

The all-squares file of nl_covrand7 was built with `38-sq_bg_all.py` (unchanged; same SHA-256 as in review 38's inventory). Results: `39-results.json`.
