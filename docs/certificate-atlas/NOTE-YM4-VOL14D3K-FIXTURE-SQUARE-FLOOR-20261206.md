# VOL14-D3K — exact weighted square floor of H_ref at the D3F fixtures: Re(W H_ref W⁻¹) ⪰ 1/150 at t = 11/10

**Status:** AI-authored integer certificate (Claude, proof seat, December 6). Local replay of all 240 pieces: PASS, 240/240 pieces in four cells, with the fan-in byte-identical to the expected receipt. The hosted replay is this PR's 24-cell workflow plus fan-in. Independent mathematical review is pending.

**Scope:** the covariant reference operator H_ref at the two D3F rational Abelian fixtures (δ = 1/30 and 1/36). This is the exact fixture check that review 39 (§8.1) and the second cloud seat's track A asked for: it converts the floating-point square certificates of reviews 39 and 42 into an integer certificate at two fields. Nothing here is uniform over backgrounds, and there is no continuum or mass-gap statement.

## 1. Statement

Let U be either D3F fixture, tiled over a periodic coarse torus whose sides are all at least 2 and whose side in direction 1 is even (the fixture's coarse period is (1, 2, 1, 1)). Let H_ref(U) be D3L's covariant curl Gram on the constrained tree-gauge slice, in the coordinates z of the fixed block space Z (x = T_U P z), and let W = t^dist(·, y) with dist the ℓ¹ coarse torus distance from a centre y.

**Theorem (checked).** For t = 11/10, m = 1/150, every such torus and every centre y,

  Re(W H_ref(U) W⁻¹) − m·I ⪰ 0 on Z,

so ‖W H_ref(U)⁻¹ W⁻¹‖ ≤ 150 and the covariance H_ref(U)⁻¹ decays at rate ln(11/10) ≈ 0.095 per coarse step, at both fixtures.

For comparison:
- **D2S (flat field).** Floor 1/80 at the same rate.
- **D3L + D3M (uniform over admissible backgrounds).** Floor above 1/3000 at t = 201/200, a rate of about 0.005 per coarse step.

D3K is the first exact background weighted floor at the faster rate. It holds at two fields only.

## 2. The square split on a background

The proof is review 35's square split, extended to a background as in reviews 39 and 42.

**Plaquette split.** Group the plaquettes of plane p = (i, j) by the block X of their base site. These plaquettes read only links of X, X + e_i and X + e_j. T_U P z differs from z only by uniform shifts on the crossing links of faces. The four faces whose crossing links these plaquettes touch are (X, i), (X, j), (X + e_i, j) and (X + e_j, i). Their constraint rows involve only links of the square {X, X + e_i, X + e_j, X + e_i + e_j}. So the plaquette map k_{X,p} has columns only in the square, and H_ref = Σ_{X,p} k_{X,p}ᵀ k_{X,p} exactly. The face corrections do not interact: no face's row meets another face's crossing links. The checker verifies that every constrained column satisfies all four face constraints.

**Transport.** The columns of block u are transported by the colour rotation Ad(q̂_{u,μ}⁻¹) on the crossing links of face (u, μ), where q̂ is the normalized mean of that face's 27 links. The transport preserves Z, is orthogonal and depends only on the block. With D2S's integer basis B of Z (Euclidean metric G = BᵀB per colour) and diagonal corrections Δ_{p,u} summing to −m·G over the 24 corners of a block,

  Σ_{X,p} τ_X(A_{p,σ}) = (Rot B)ᵀ (Re(W H_ref W⁻¹) − m) (Rot B),
  A_{p,σ} = c_σ ∘ (k̃ᵀ k̃) + blockdiag_u(I₃ ⊗ Δ_{p,u}),  k̃ = k (Rot B),

where c_σ[u, v] = cosh(ln t · σ·(loc_v − loc_u)). Along each axis the ℓ¹ torus distance changes by ±1 or 0, and σ and −σ give the same weights. So five local patterns σ ∈ {(1,1), (1,−1), (1,0), (0,1), (0,0)} cover every square, block and centre. Every A_{p,σ} ⪰ 0 gives the theorem.

**U(1) split.** At an Abelian fixture every ingredient commutes with the U(1) that fixes the background: the curl, the constraint rows, the face right inverse, the transport and the colour-blind corrections. So each piece splits exactly into a neutral real 960 × 960 block and a charged complex Hermitian 960 × 960 block. The charged block is embedded as a real 1920 × 1920 matrix. The neutral–charged cross terms vanish identically.

**Pieces.** There are 2 fixtures × 2 block classes × 6 planes × 5 patterns × 2 sectors = 240 matrices.

## 3. What is computed

- **Links.** D3F's stereographic rationals (D² − n² + 2Dn·I)/(D² + n²), D = 2⁴⁰. On the charged plane the convention is x = ξ·j.
- **Constraint rows.** These are the derivatives of the VOL14-C path average B = V/|V| over the face's 10,473 ordered path pairs, with weight w = 1/(81·n_c²) per path pair:
  - neutral coefficient: w·Re(V̄·pf·sf)/|V|²;
  - charged coefficient: w·V̄·pf·s̄f/|V|²,
  where pf and sf are the path products before and after the varied link. These are the coefficients of `bgH.vol14c_map`, specialized to the Abelian case.
- **Face right inverse.** A face correction is spread uniformly over the face's 27 crossing links. The face norm is the sum of the row over those links, and its ball must exclude 0.
- **No square roots.** The transports are conj(q)²/|q|² and the plaquette phases are G², where G is the left partial product.
- **Corrections.** The Δ_{p,u} come from review 42's five-field refit. They are converted to the basis B (S₀ᵀ Δ S₀ with S₀ = Zbᵀ B) and rounded at scale 2²². The data file holds 23 corners; the 24th is the exact remainder −m·G − Σ (D2S's convention).

## 4. Arithmetic and certificate

Every quantity is a complex ball (x, y, r) of Python integers at scale 2^P, P = 80. The ball rules are D3I's §3.
- **Gram.** The Gram Σ_r conj(k_ra)·k_rb of the 81 plaquette rows is formed exactly from the integer midpoints. Its radius is bounded entrywise by R_b·Σ|k_ra| + R_a·Σ|k_rb| + 81·R_a·R_b (+ 81 ulps), with R the column radius.
- **Weights.** The weights c_σ = (t^k + t^−k)/2 are exact rationals.
- **Rounding.** Each piece is rounded to scale 2^Q, Q = 48, with entry radii.
- **Cholesky.** D3I's integer fixed-point Cholesky of A − σI, with σ = 2⁻¹⁴, S = 2³². The residual R = A·S − L·Lᵀ must be diagonally dominant with slack at least S·(row radius + τ), τ = 2⁻¹⁵. By D3I's Lemma (Gershgorin), every symmetric matrix in the enclosure is then ⪰ τ·I.

**Flat self-test.** The same construction at the flat field reproduces D2S's integer plaquette rows, all 6 planes × 81 rows × 960 columns, inside the balls. This checks the curl, the constraint rows, the face right inverse and the basis against an independently written, already reviewed certificate.

## 5. Results

**All 240 pieces are certified.** Every integer matrix passes D3I's fixed-point Cholesky of A − 2⁻¹⁴·I with a diagonally dominant remainder. There are 120 neutral 960 × 960 matrices and 120 real 1920 × 1920 embeddings of the charged blocks. Each digest is pinned in the expected receipt. The local fan-in prints

```
D3K_FAN_IN|pieces=240/240|psd=240/240|fixtures=2|block_classes=2|planes=6|patterns=5|sectors=neutral,charged|flat_selftest=PASS|least_slack_bits=65|json=0
```

**Slack.** The least diagonal-dominance slack is at least 2⁶⁴ at scale 2⁸⁰, that is ≥ 2⁻¹⁶ in every row of every piece. It is the same for all 240 pieces because the design fixes it: the residual diagonal is about σ·S, and the requirement removes S·(τ + row radius) plus the off-diagonal remainder, with τ = σ/2. So the slack does not measure the margin. The margin is the smallest eigenvalue, about 1.06·10⁻⁴ (see the cross-checks), against the shift σ = 6.1·10⁻⁵.

**Enclosures.** The largest radius of a constrained plaquette-row coefficient is 37,763 ulps of 2⁻⁸⁰ (≈ 3.1·10⁻²⁰) at δ = 1/30 and 36,081 ulps (≈ 3.0·10⁻²⁰) at δ = 1/36. After the Gram and the rounding to 2⁻⁴⁸, the largest row radius of a piece is 2880 ulps of 2⁻⁴⁸ (≈ 1.0·10⁻¹¹) in the neutral sector and 5760 ulps (≈ 2.0·10⁻¹¹) in the charged real embedding, at both fixtures. These were measured on the (1,1) pattern, which carries the largest weights. All of them are negligible against τ = 2⁻¹⁵ ≈ 3.1·10⁻⁵.

**Cost.** The local replay ran as four cells of six squares, each about 65 minutes on one core, so about 11 minutes per square. The five charged factorizations of size 1920 dominate. The hosted workflow runs one square per cell.

**Cross-checks (floating point, not part of the certificate):**
- An independent floating-point construction of the same split pieces reproduces review 42's block Gram matrices to 2·10⁻¹⁵.
- The exact midpoints agree with it to 2·10⁻¹⁶.
- The smallest eigenvalue over all pieces, after rounding the corrections, is 1.06·10⁻⁴ (δ = 1/30) and 1.07·10⁻⁴ (δ = 1/36). The Cholesky shift is σ = 6.1·10⁻⁵.

## 6. What this closes and what stays open

**Closed:** review 39's next step 1 and the second seat's "review 39 fixture check". The float square certificates hold exactly at both D3F fixtures, at the full rate ln(11/10), with weighted inverse ≤ 150.

**Open:**
- **Uniformity over admissible backgrounds.** Reviews 41 and 42 show that one shared correction set covers smooth fields only when the training spans the curvature range, and that it misses rough fields. A uniform statement needs a training set that provably contains the extreme points, or background-dependent corrections with an explicit continuity lemma.
- **H_aug.** D3K is about H_ref. Locality of H_aug at the fixtures would combine D3K with D3I (H_aug ⪰ ½·H_ref there) and a bound on the off-block part of H_aug − H_ref (D3N's β). This is not done here.
- **The exact stationary point (D3J), the multiscale step (YM4-27S, YM4-27) and the continuum.**

## Files and replay

- Checker: `tests/ym4_vol14d3k_fixture_square_floor.py`. It imports D2S's basis and plaquette split and D3L's stencil, and uses integers only. Run it as `python3 -E -s -B tests/ym4_vol14d3k_fixture_square_floor.py CELL 24`; there is one square per cell.
- Fan-in: `tests/ym4_vol14d3k_fan_in.py`.
- Workflow: `.github/workflows/ym4-vol14d3k-fixture-square-floor.yml`, with 24 cells, a fan-in and a weekly schedule.
- Corrections: `DATA-YM4-VOL14D3K-CORRECTIONS-T11-10-20261206.txt.gz`, SHA-256 459231003fbc2a71a0842fd2a4275a9d25b8981c1d2cfc2000877db5ca89c5c6. It was produced outside the proof tree from review 42's correction file, and nothing in it is trusted beyond the exact checks.
- Expected receipt: `EXPECTED-YM4-VOL14D3K-FIXTURE-SQUARE-FLOOR-20261206.hbp`. It pins all 240 integer matrix digests and least slacks.
- Fixtures: `FIXTURE-YM4-VOL14D3F-RATIONAL-STAGGERED-20261126.txt`, unchanged.
