# VOL14-D2S — signed square certificates for the flat b = 3 operator: floor 1/40 and weighted locality at t = 11/10

**Status:** AI-authored derivation (Claude, proof seat, December 3) with an exact integer checker and certificate data. Local replay PASS. Hosted replay is by this PR's workflow. Independent mathematical review is pending.

**Scope:**
- the flat b = 3 tree-gauge operator H = KᵀK on Z (D1/D2), with K rebuilt from D3L's integer stencil;
- every periodic torus, and infinite volume.

The background (nonflat) operator, the D3 relative floor and all continuum gates remain OPEN. This note improves the flat constants of D1 and D2. It does not change D3L, D3M or D3N.

## 1. What is certified

1. **Floor.** H|_Z ≥ 1/40 in the Euclidean metric of Z. D1 certified 1/105. The true infinite-volume floor is 0.032644, at the corner of the Brillouin zone.
2. **Weighted locality.** On every periodic torus, for every centre block y, with W = t^dist(·, y) and t = 11/10:

  Re⟨z, W H W⁻¹ z⟩ ≥ (1/80)·‖z‖²  for all z ∈ Z.

   So ‖W H⁻¹ W⁻¹‖ ≤ 80, and every block of H⁻¹ obeys ‖H⁻¹_{XY}‖ ≤ 80·(10/11)^dist(X,Y). For comparison, D2 has rate ln(65/64) ≈ 0.0155 and weighted inverse 220. D2S has rate ln(11/10) ≈ 0.0953, 6.1 times faster, and weighted inverse 80.
3. **Covariance (corollary).** D2 bounds the weighted norm of T P by t·√13 for any range-one weight ratio t; that is a cancellation-free bound and holds for every weight. With it, ‖W C W⁻¹‖ ≤ 80·13·(11/10)² < 1259 for C = T H⁻¹ T*, so ‖C_{xy}‖ ≤ 1259·(10/11)^dist. D2's bound is 3000·(64/65)^dist.

## 2. The certificate: plaquettes grouped into squares

Each plaquette of coordinate plane (i, j) based in a block touches exactly the 2 × 2 block square {0, e_i, e_j, e_i + e_j}. Write Q_p^K for the Gram matrix of the 81 plaquette rows of plane p, a positive semidefinite 960 × 960 matrix on the four blocks of the square. The **plaquette split** H = Σ_p Σ_X τ_X(Q_p^K) is exact; the checker verifies it against D3L's flat H, offset by offset (all 33).

A floor needs some positivity to be moved between overlapping squares. The certificate moves it through the diagonal blocks only:

  H_t − m·G = Σ_p Σ_X τ_X(Q_p),  Q_p = c∘Q_p^K + diag(Δ_p0, Δ_p1, Δ_p2, Δ_p3),

where:
- G = BᵀB is the Euclidean metric of Z in the integer basis B. B consists of unit vectors on the 136 interior non-tree links and e_k − e_27 on each direction's crossing links;
- c is the block pattern of the Hermitian part of W H W⁻¹. Block (u, v) is weighted by (t^k + t^−k)/2 with k = |σ·(loc_v − loc_u)|;
- the 24 diagonal corrections Δ (6 planes × 4 corners) sum to −m·G.

Only 23 corrections are stored. The checker computes the 24th as the exact remainder, so the identity holds by construction, and then proves every Q_p ⪰ 0.

**Why one shared set of corrections covers every torus and every centre.** For the ℓ¹ torus distance from y, a step along axis i changes the distance by σ_i ∈ {±1}, or by 0 across the antipode of an odd torus. That depends only on the i-th coordinate. So on every square the weights follow one of five patterns (σ_i, σ_j) ∈ {(1,1), (1,−1), (1,0), (0,1), (0,0)}; σ and −σ give the same Hermitian part. The diagonal corrections are block-diagonal and are not touched by the weight. Hence

  Re(W H W⁻¹) − m·G = Σ_X τ_X(c_{σ(X)}∘Q_p^K + diag Δ_p),

and positivity of the 30 pieces (6 planes × 5 patterns) gives Re(W H W⁻¹) ⪰ m·G on every periodic torus, for every centre y. Then ‖W H⁻¹ W⁻¹‖ ≤ 1/m.

## 3. What the checker verifies (integers only)

`tests/ym4_vol14d2s_signed_square_floor.py` imports D3L's integer stencil and reads gzip text data. All arithmetic uses Python integers.

| Check | Result |
|---|---|
| plaquette split vs D3L's flat H | exact, 33 offsets, 81 plaquettes per plane |
| floor data (23 × 28920 integers, scale 2¹⁶) | 6/6 pieces PSD, **H on Z ≥ 1/40** |
| weighted torus data (t = 11/10, 23 × 28920 integers, scale 2¹⁷) | 30/30 pieces PSD (6 planes × 5 patterns), **Re(W H W⁻¹) ≥ 1/80** |
| PSD method | fixed-point Cholesky with `isqrt` and floor division, then a diagonally dominant remainder with nonnegative slack |

The data were produced outside the proof tree by floating-point optimization: L-BFGS on the squared negative part over the affine set of corrections. Nothing in the data is trusted beyond the exact checks.

## 4. Comparison

| quantity | before | D2S |
|---|---|---|
| flat floor on Z | 1/105 (D1) | **1/40** |
| flat weighted rate per coarse step | ln(65/64) ≈ 0.0155 (D2) | **ln(11/10) ≈ 0.0953** |
| flat weighted inverse bound | 220 at t = 65/64 (D2) | **80 at t = 11/10** |
| flat covariance prefactor | 3000 (D2) | **< 1259** |

The floating-point search at the same square structure ([review 35](../../reviews/35-SIGNED-SQUARE-CERTIFICATE-SEARCH-2026-12-03.md)) shows how far it reaches:
- the floor certificate exists up to m = 0.032, essentially the true floor 0.032644;
- at t = 11/10, each of the 8 directional weight classes separately admits a certificate at m = 0.02, with full split freedom;
- with shared diagonal corrections across all five patterns, m = 1/80 is reached; m = 1/60 stalls at a smallest eigenvalue of about −2.7·10⁻⁴.

More split freedom would raise the weighted floor, at the cost of more data. One example is redistributing the edge blocks among the six squares that contain them, which is compatible with the patterns because every square containing an edge sees the same weight along it.

## 5. Scope and what stays open

- **Flat only.** The covariant correction K_U − K₀ is of order cδ·‖K‖, far larger than the floor, so these certificates do not transfer to backgrounds by perturbation. Background-uniform locality still rests on D3L/D3N's cancellation-free envelopes. Review 34 explains why signed treatment is the missing ingredient there.
- **Data size.** Each data file holds 23 symmetric 240 × 240 integer blocks: 0.70 MB (floor) and 0.80 MB (weighted) gzipped. Replay takes about 15 minutes per run in pure Python.
- **Still OPEN:** the D3 relative floor, a signed background-uniform locality certificate, the multiscale use, human review and the continuum.

[Integer checker](../../tests/ym4_vol14d2s_signed_square_floor.py) · [frozen receipt](YM4-VOL14D2S-SIGNED-SQUARE-CERTIFICATES-20261203.hbp) · [expectations](EXPECTED-YM4-VOL14D2S-SIGNED-SQUARE-CERTIFICATES-20261203.hbp) · [D1 note](NOTE-YM4-VOL14D1-TREE-GAUGE-20261124.md) · [D2 note](NOTE-YM4-VOL14D2-WEIGHTED-LOCALITY-20261125.md) · [D3L note](NOTE-YM4-VOL14D3L-COVARIANT-LOCALITY-20261129.md) · [review 34](../../reviews/34-WHERE-THE-LOCALITY-RATE-IS-LOST-2026-12-03.md) · [review 35](../../reviews/35-SIGNED-SQUARE-CERTIFICATE-SEARCH-2026-12-03.md).
